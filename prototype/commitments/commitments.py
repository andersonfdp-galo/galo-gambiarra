"""Command line for a local directory of trusted commitment records."""
import argparse
import sys
from pathlib import Path
from zoneinfo import ZoneInfoNotFoundError

from core import (
    change_state, journal, json_bytes, load, locked, read_record, record_path,
    run_once, utc_now, validate, write,
)
from date_trigger import DateTrigger
from github_trigger import GitHub, GitHubIssues


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for name in ("add", "list", "pause", "resume", "revoke", "run-once"):
        command = commands.add_parser(name)
        command.add_argument("dir", type=Path)
        if name == "add":
            command.add_argument("file", type=Path, help="trusted JSON commitment")
        if name in ("pause", "resume", "revoke"):
            command.add_argument("id")
    args = parser.parse_args(argv)
    triggers = {"date": DateTrigger(), "github_issues": GitHubIssues(GitHub())}
    try:
        if args.action == "run-once":
            failures = []
            for identifier in run_once(args.dir, triggers, failures=failures):
                print(f"{identifier}: trigger deferred until the next cycle")
            if failures:
                for filename in failures:
                    print(f"Failed commitment file: {ascii(filename)}", file=sys.stderr)
                parser.exit(1)
            return
        with locked(args.dir):
            if args.action == "add":
                record = load(args.file)
                path = record_path(args.dir, record["id"])
                if path.exists():
                    raise ValueError("commitment already exists")
                record.setdefault("state", "active")
                record.setdefault("progress", {})
                record.setdefault("history", [])
                validate(record, triggers)
                journal(record, utc_now(), "added")
                write(path, json_bytes(record))
            elif args.action == "list":
                for path in sorted(args.dir.glob("*.json")):
                    record = read_record(path, triggers)
                    print(record["id"], record["state"], record["trigger"]["kind"])
            else:
                path = record_path(args.dir, args.id)
                record = read_record(path, triggers)
                change_state(record, args.action, utc_now())
                write(path, json_bytes(record))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, ZoneInfoNotFoundError):
        parser.exit(1, "Could not complete operation. Check the record, state and directory.\n")


if __name__ == "__main__":
    main()
