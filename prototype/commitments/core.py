"""Portable commitment records and the trigger-independent cycle."""
import base64
import fcntl
import json
import os
import re
import tempfile
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path


class RetryLater(Exception):
    """The trigger could not finish this cycle."""


@dataclass
class Result:
    files: dict[Path, bytes] = field(default_factory=dict)
    progress: dict | None = None
    outcome: str | None = None


def utc_now():
    return datetime.now(timezone.utc)


def instant(value):
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.utcoffset() is None:
        raise ValueError("timestamp requires a UTC offset")
    return parsed.astimezone(timezone.utc)


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=True, indent=2) + "\n").encode()


def sync_directory(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def write(path, data, *, immutable=False):
    path.parent.mkdir(exist_ok=True)
    # Persist the directory entry before committing progress elsewhere.
    sync_directory(path.parent.parent)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        staging = Path(stream.name)
        try:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
            if immutable:
                try:
                    os.link(staging, path)
                except FileExistsError:
                    pass
            else:
                os.replace(staging, path)
            sync_directory(path.parent)
        finally:
            staging.unlink(missing_ok=True)


@contextmanager
def locked(directory):
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def load(path):
    return json.loads(path.read_bytes())


def record_path(directory, identifier):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", identifier):
        raise ValueError("invalid commitment ID")
    return directory / (identifier + ".json")


def validate(record, triggers):
    for key in ("what", "why"):
        if not isinstance(record[key], str) or not record[key].strip():
            raise ValueError("what and why are required")
    authority = record["authority"]
    if not all(isinstance(authority[key], str) and authority[key].strip()
               for key in ("granted_by", "scope")):
        raise ValueError("an authority and scope are required")
    for value in (authority.get("expires_at"), record["end"].get("at")):
        if value is not None:
            instant(value)
    if record["end"]["kind"] not in ("manual", "on_delivery"):
        raise ValueError("invalid end condition")
    if record["state"] not in ("active", "paused", "revoked", "done"):
        raise ValueError("invalid state")
    if not isinstance(record["history"], list) or not isinstance(record["progress"], dict):
        raise ValueError("invalid history or progress")
    triggers[record["trigger"]["kind"]].validate(record["trigger"])


def read_record(path, triggers):
    record = load(path)
    if record_path(path.parent, record["id"]) != path:
        raise ValueError("record ID does not match its filename")
    validate(record, triggers)
    return record


def journal(record, now, event, **details):
    record["history"].append({"at": now.isoformat(), "event": event, **details})


def expired(record, now):
    deadlines = (record["authority"].get("expires_at"), record["end"].get("at"))
    return any(now >= instant(value) for value in deadlines if value is not None)


def change_state(record, action, now):
    target, allowed = {
        "pause": ("paused", {"active"}),
        "resume": ("active", {"paused"}),
        "revoke": ("revoked", {"active", "paused"}),
    }[action]
    if record["state"] not in allowed or (action == "resume" and expired(record, now)):
        raise ValueError("transition not allowed")
    record["state"] = target
    journal(record, now, target)


def stage(path, result):
    write(path, json_bytes({
        "files": [[str(name), base64.b64encode(data).decode("ascii")]
                  for name, data in result.files.items()],
        "progress": result.progress, "outcome": result.outcome,
    }))


def recover(path):
    pending = load(path)
    return Result(
        {Path(name): base64.b64decode(data) for name, data in pending["files"]},
        pending["progress"], pending["outcome"],
    )


def discard(path):
    path.unlink()
    sync_directory(path.parent)


def run_once(directory, triggers, clock=utc_now, *, failures=None):
    """Return deferred IDs and optionally collect failed record filenames."""
    deferred = []
    if failures is None:
        failures = []
    with locked(directory):
        for path in sorted(directory.glob("*.json")):
            try:
                record = read_record(path, triggers)
            except Exception:
                failures.append(path.name)
                continue
            now = clock()
            pending = directory / (".pending-" + record["id"])
            if record["state"] not in ("active", "paused"):
                if pending.exists():
                    discard(pending)
                continue
            if expired(record, now):
                record["state"] = "done"
                journal(record, now, "expired")
                write(path, json_bytes(record))
                continue
            if record["state"] == "paused":
                continue
            if pending.exists():
                result = recover(pending)
                if result.progress is not None and result.progress == record["progress"]:
                    discard(pending)
                    continue
            else:
                try:
                    result = triggers[record["trigger"]["kind"]].poll(record, now)
                except RetryLater:
                    deferred.append(record["id"])
                    continue
                except Exception:
                    journal(record, now, "failed")
                    write(path, json_bytes(record))
                    failures.append(path.name)
                    continue
            now = clock()
            if expired(record, now):
                record["state"] = "done"
                journal(record, now, "expired")
                write(path, json_bytes(record))
                continue
            if result.files and not pending.exists():
                stage(pending, result)
            for relative_path, data in result.files.items():
                write(directory / relative_path, data, immutable=True)
            if result.progress is not None:
                record["progress"] = result.progress
            if result.outcome is not None:
                journal(record, now, "delivered", outcome=result.outcome)
                if record["end"]["kind"] == "on_delivery":
                    record["state"] = "done"
            if result.progress is not None or result.outcome is not None:
                write(path, json_bytes(record))
            if pending.exists():
                discard(pending)
    return deferred
