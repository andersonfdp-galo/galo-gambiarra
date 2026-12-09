#!/usr/bin/env python3
"""Rose on Telegram: the person talks to their assistant in an ordinary chat app.

No terminal and no prompts for the person: they just write. The bot reads the person's
GALO memory (through the context pack: restricted entries never leave), asks an isolated
model, and answers. Standard library only.

    TELEGRAM_BOT_TOKEN=...           token from @BotFather; if unset, read from the macOS Keychain
                                     (service "galo-rose-telegram"), stored there by rose_setup.py
    GALO_MEMORY_DIR=/path/to/memory  the person's memory folder
    ROSE_ALLOWED_CHAT_IDS=123,456    only these chats may use the memory (design rule 15: authority)
    ROSE_EXECUTOR=claude|codex|echo  which model answers (echo = offline test double)
    ROSE_STATE=~/.rose/state.json    recent turns and the offline queue (never inside the memory)
    python3 -I -B rose_bot.py [--once]

Only private chats, and only when the sender is the allowed person. Not yet: writing lasting
memory from chat, voice, groups. SPDX-License-Identifier: Apache-2.0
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
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "relationship-memory"))
import galo_memory as gm  # noqa: E402

TURNS_KEPT = 6
KEYCHAIN_SERVICE = "galo-rose-telegram"
MESSAGES = {   # fixed texts, in the person's language (Telegram sends language_code)
    "en": {"offline": "I can't reach my thinking right now. I kept your message and I'll answer as soon as I'm back.",
           "refusal": "Sorry, I only work for the person who set me up."},
    "pt": {"offline": "Agora não consigo pensar direito: fiquei sem conexão. Guardei sua mensagem e respondo assim que voltar.",
           "refusal": "Desculpe, eu só atendo a pessoa que me configurou."},
    "es": {"offline": "Ahora no puedo pensar: me quedé sin conexión. Guardé tu mensaje y respondo en cuanto vuelva.",
           "refusal": "Lo siento, solo atiendo a la persona que me configuró."},
}
OFFLINE_REPLY, REFUSAL = MESSAGES["en"]["offline"], MESSAGES["en"]["refusal"]


def say(key: str, lang: str | None) -> str:
    return MESSAGES.get((lang or "en").split("-")[0].lower(), MESSAGES["en"])[key]


def now_text() -> str:
    """Date, hour and UTC offset of the machine running Rose (the person's place, for a home device)."""
    n = datetime.now().astimezone()
    return n.strftime("%Y-%m-%d %H:%M, %A (UTC%z)")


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
    hour = ("If no hour is given above, don't assume the time of day (no 'good afternoon'). "
            if ":" not in today else "")
    task = (f"You are chatting on Telegram with the person this memory belongs to. Today is {today}; "
            "reckon time from this date. " + hour + "Reply in the person's language, briefly, as in a chat. "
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
    """Owner-only file (0600 in a 0700 folder): it holds recent turns and queued messages."""
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=1)
    os.chmod(tmp, 0o600)
    tmp.replace(path)


def send(tg: Telegram, state: dict, chat: str, text: str) -> bool:
    """Send, or keep it in the outbox to send later: a written answer is never lost."""
    try:
        tg.call("sendMessage", {"chat_id": int(chat), "text": text})
        return True
    except ConnectionError:
        state.setdefault("outbox", []).append({"chat": chat, "text": text})
        return False


def answer(tg: Telegram, cfg: dict, state: dict, chat: str, text: str, retry: bool = False,
           lang: str | None = None) -> bool:
    """Returns False when the model is unreachable (the message is queued)."""
    history = state["chats"].setdefault(chat, [])
    try:
        reply = ask_model(cfg["executor"], build_prompt(cfg["memory"], history, text, cfg["today"]()))
    except ConnectionError:
        state["pending"].append({"chat": chat, "text": text, "lang": lang})  # reduced mode (rule 11)
        if not retry:                                            # tell the person once, not every retry
            send(tg, state, chat, say("offline", lang))
        return False
    history += [{"who": "Person", "text": text}, {"who": "Assistant", "text": reply}]
    del history[:-2 * TURNS_KEPT]
    send(tg, state, chat, reply)
    return True


def authorized(msg: dict, allowed: set[str]) -> bool:
    """A private chat whose sender is the allowed person; groups and channels never read the memory."""
    chat = msg.get("chat", {})
    sender = str((msg.get("from") or {}).get("id", ""))
    return chat.get("type") == "private" and sender == str(chat.get("id")) and sender in allowed


def run_once(tg: Telegram, cfg: dict, state: dict, poll_timeout: int = 30) -> None:
    save = cfg.get("save", lambda: None)
    outbox, state["outbox"] = state.get("outbox", []), []
    for o in outbox:                                     # answers already written go out first
        send(tg, state, o["chat"], o["text"])
    pending, state["pending"] = state["pending"], []
    for i, p in enumerate(pending):                      # catch up in order, once each
        if not answer(tg, cfg, state, p["chat"], p["text"], retry=True, lang=p.get("lang")):
            state["pending"] += pending[i + 1:]          # still offline: don't hold up new messages
            break
    save()
    res = tg.call("getUpdates", {"offset": state["offset"], "timeout": poll_timeout}, timeout=poll_timeout + 10)
    for upd in res.get("result", []):
        state["offset"] = max(state["offset"], upd["update_id"] + 1)
        msg = upd.get("message") or {}
        chat, text = str(msg.get("chat", {}).get("id", "")), msg.get("text")
        lang = (msg.get("from") or {}).get("language_code")
        if chat and text:
            if not authorized(msg, cfg["allowed"]):
                send(tg, state, chat, say("refusal", lang))   # never touches the memory
            elif state["pending"]:                            # offline: keep order, don't call the model
                state["pending"].append({"chat": chat, "text": text, "lang": lang})
            else:
                answer(tg, cfg, state, chat, text, lang=lang)
        save()                                           # each update is handled at most once


def config_from_env() -> dict:
    allowed = {c.strip() for c in os.environ.get("ROSE_ALLOWED_CHAT_IDS", "").split(",") if c.strip()}
    if not allowed:
        raise SystemExit("ROSE_ALLOWED_CHAT_IDS is required: the memory answers only its owner")
    return {"memory": Path(os.environ["GALO_MEMORY_DIR"]), "allowed": allowed,
            "executor": os.environ.get("ROSE_EXECUTOR", "claude"),
            "state": Path(os.environ.get("ROSE_STATE", "~/.rose/state.json")).expanduser(),
            "today": now_text}


def token_from_env_or_keychain() -> str:
    tok = os.environ.get("TELEGRAM_BOT_TOKEN")
    if tok:
        return tok
    r = subprocess.run(["security", "find-generic-password", "-s", KEYCHAIN_SERVICE, "-w"],
                       capture_output=True, text=True)
    if r.returncode != 0 or not r.stdout.strip():
        raise SystemExit("No token: run rose_setup.py once (it stores the token in the Keychain)")
    return r.stdout.strip()


def main(argv: list[str]) -> int:
    cfg = config_from_env()
    tg = Telegram(token_from_env_or_keychain(), os.environ.get("TELEGRAM_API_BASE", "https://api.telegram.org"))
    state = load_state(cfg["state"])
    cfg["save"] = lambda: save_state(cfg["state"], state)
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
