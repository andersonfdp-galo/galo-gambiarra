#!/usr/bin/env python3
"""Rose on Telegram: the person talks to their assistant in an ordinary chat app.

No terminal and no prompts for the person: they just write. The bot reads the person's
GALO memory (through the context pack: restricted entries never leave), asks an isolated
model, and answers. Standard library only.

    TELEGRAM_BOT_TOKEN=...           token from @BotFather (the owner's own bot)
    GALO_MEMORY_DIR=/path/to/memory  the person's memory folder
    ROSE_ALLOWED_CHAT_IDS=123,456    only these chats may use the memory (design rule 15: authority)
    ROSE_EXECUTOR=claude|codex|echo  which model answers (echo = offline test double)
    ROSE_STATE=~/.rose/state.json    recent turns and the offline queue (never inside the memory)
    python3 -I -B rose_bot.py [--once]

Not yet: writing lasting memory from chat, voice, groups. SPDX-License-Identifier: Apache-2.0
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "relationship-memory"))
import galo_memory as gm  # noqa: E402

TURNS_KEPT = 6
OFFLINE_REPLY = ("I can't reach my thinking right now. I kept your message and I'll answer "
                 "as soon as I'm back.")
REFUSAL = "Sorry, I only work for the person who set me up."


class Telegram:
    def __init__(self, token: str, base: str = "https://api.telegram.org"):
        self._url = f"{base.rstrip('/')}/bot{token}/"   # never printed: it contains the token

    def call(self, method: str, payload: dict, timeout: int = 40) -> dict:
        req = urllib.request.Request(self._url + method, data=json.dumps(payload).encode(),
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode())
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            raise ConnectionError(f"Telegram {method} failed: {type(exc).__name__}") from None


def ask_model(executor: str, prompt: str) -> str:
    """Executors get text in, text out (design rule 10). Raises ConnectionError when unreachable."""
    if executor == "echo":
        n = prompt.count("\n### ")
        last = prompt.split("## Message\n", 1)[-1].split("\n\n", 1)[0].strip() if "## Message\n" in prompt else ""
        return f"ECHO [{n} memory entries] {last}"
    try:
        if executor == "claude":
            cmd = ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", "", "--strict-mcp-config",
                   "--mcp-config", '{"mcpServers":{}}', "--disable-slash-commands", "--setting-sources", ""]
            out = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=300).stdout.strip()
        elif executor == "codex":
            with tempfile.TemporaryDirectory() as d:
                last = Path(d) / "last.txt"
                subprocess.run(["codex", "exec", "--skip-git-repo-check", "--sandbox", "read-only",
                                "--ignore-user-config", "--disable", "apps", "-C", d,
                                "--output-last-message", str(last), "-"],
                               input=prompt, capture_output=True, text=True, timeout=600)
                out = last.read_text().strip() if last.exists() else ""
        else:
            raise ValueError(f"unknown executor {executor!r}")
    except (OSError, subprocess.TimeoutExpired):
        raise ConnectionError("model unreachable") from None
    if not out:
        raise ConnectionError("model returned nothing")
    return out


def build_prompt(memory_dir: Path, history: list[dict], text: str, today: str) -> str:
    convo = "\n".join(f"{t['who']}: {t['text']}" for t in history[-TURNS_KEPT:])
    task = (f"You are chatting on Telegram with the person this memory belongs to. Today is {today}; "
            "reckon time from this date. Reply in the person's language, briefly, as in a chat. "
            "You cannot act on devices yet: say what you would do, or ask.\n\n"
            + (f"## Recent conversation\n{convo}\n\n" if convo else "")
            + f"## Message\n{text}")
    return gm.make_pack(gm.load_source(memory_dir), "generic", task)


def load_state(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"offset": 0, "chats": {}, "pending": []}


def save_state(path: Path, state: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(path)


def answer(tg: Telegram, cfg: dict, state: dict, chat: str, text: str, retry: bool = False) -> None:
    history = state["chats"].setdefault(chat, [])
    try:
        reply = ask_model(cfg["executor"], build_prompt(cfg["memory"], history, text, cfg["today"]()))
    except ConnectionError:
        state["pending"].append({"chat": chat, "text": text})   # offline is a reduced mode (rule 11)
        if not retry:                                            # tell the person once, not every retry
            tg.call("sendMessage", {"chat_id": int(chat), "text": OFFLINE_REPLY})
        return
    history += [{"who": "Person", "text": text}, {"who": "Assistant", "text": reply}]
    del history[:-2 * TURNS_KEPT]
    tg.call("sendMessage", {"chat_id": int(chat), "text": reply})


def run_once(tg: Telegram, cfg: dict, state: dict, poll_timeout: int = 30) -> None:
    pending, state["pending"] = state["pending"], []
    for p in pending:                                    # catch up first, in order, once each
        answer(tg, cfg, state, p["chat"], p["text"], retry=True)
    res = tg.call("getUpdates", {"offset": state["offset"], "timeout": poll_timeout}, timeout=poll_timeout + 10)
    for upd in res.get("result", []):
        state["offset"] = max(state["offset"], upd["update_id"] + 1)
        msg = upd.get("message") or {}
        chat, text = str(msg.get("chat", {}).get("id", "")), msg.get("text")
        if not chat or not text:
            continue
        if chat not in cfg["allowed"]:
            tg.call("sendMessage", {"chat_id": int(chat), "text": REFUSAL})  # never touches the memory
            continue
        answer(tg, cfg, state, chat, text)


def config_from_env() -> dict:
    allowed = {c.strip() for c in os.environ.get("ROSE_ALLOWED_CHAT_IDS", "").split(",") if c.strip()}
    if not allowed:
        raise SystemExit("ROSE_ALLOWED_CHAT_IDS is required: the memory answers only its owner")
    return {"memory": Path(os.environ["GALO_MEMORY_DIR"]), "allowed": allowed,
            "executor": os.environ.get("ROSE_EXECUTOR", "claude"),
            "state": Path(os.environ.get("ROSE_STATE", "~/.rose/state.json")).expanduser(),
            "today": lambda: date.today().isoformat()}


def main(argv: list[str]) -> int:
    cfg = config_from_env()
    tg = Telegram(os.environ["TELEGRAM_BOT_TOKEN"], os.environ.get("TELEGRAM_API_BASE", "https://api.telegram.org"))
    state = load_state(cfg["state"])
    while True:
        try:
            run_once(tg, cfg, state, poll_timeout=1 if "--once" in argv else 30)
        except ConnectionError as exc:
            print(f"offline: {exc}", file=sys.stderr)   # no network: keep the queue, try again
            time.sleep(5)
        save_state(cfg["state"], state)
        if "--once" in argv:
            return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
