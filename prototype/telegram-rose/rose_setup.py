#!/usr/bin/env python3
"""One-time setup of Rose on Telegram, so the person never handles an API, a token file or an env var.

    python3 -I -B rose_setup.py MEMORY_DIR

1. You create the bot in Telegram: talk to @BotFather, send /newbot, pick a name. Telegram requires
   a person here, and only you can do it.
2. This script opens the macOS Keychain prompt; paste the token there. It goes straight into the
   Keychain: not into this script, a file, a chat with any model, or the repository.
3. Send any message to your new bot. The script shows who wrote and asks you to confirm it is you;
   that chat becomes the only one allowed to use your memory.
4. It writes a launchd agent (~/Library/LaunchAgents) so Rose starts at login and restarts after a crash.
   It prints the command to load it; nothing is started without you.

SPDX-License-Identifier: Apache-2.0
"""
from __future__ import annotations

import plistlib
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rose_bot  # noqa: E402

LABEL = "org.galo-gambiarra.rose"


def keychain_store() -> None:
    print("Paste the token from @BotFather at the Keychain prompt (it won't be shown).")
    # `-w` as the last argument makes `security` prompt on the terminal: the token never passes through Python.
    r = subprocess.run(["security", "add-generic-password", "-U", "-s", rose_bot.KEYCHAIN_SERVICE,
                        "-a", "rose", "-w"])
    if r.returncode != 0:
        raise SystemExit("The Keychain did not store the token.")


def find_owner(tg: rose_bot.Telegram) -> str:
    me = tg.call("getMe", {}).get("result") or {}
    print(f"Your bot is @{me.get('username', '?')}. Send it any message from your Telegram now.")
    offset = 0
    for _ in range(20):                         # about ten minutes
        for upd in tg.call("getUpdates", {"offset": offset, "timeout": 30}, timeout=40).get("result", []):
            offset = upd["update_id"] + 1
            msg = upd.get("message") or {}
            chat, frm = msg.get("chat", {}), msg.get("from") or {}
            if chat.get("type") != "private":
                continue
            who = " ".join(x for x in (frm.get("first_name"), frm.get("last_name")) if x)
            if input(f"Message from {who} (@{frm.get('username', '-')}). Is this you? [y/N] ").strip().lower() == "y":
                tg.call("getUpdates", {"offset": offset, "timeout": 0})   # don't answer the setup message later
                return str(chat["id"])
        time.sleep(1)
    raise SystemExit("No message arrived. Run the setup again when ready.")


def write_agent(memory: Path, chat_id: str, executor: str = "claude") -> Path:
    plist = Path.home() / "Library" / "LaunchAgents" / f"{LABEL}.plist"
    logs = Path.home() / ".rose"
    logs.mkdir(mode=0o700, exist_ok=True)
    data = {
        "Label": LABEL,
        "ProgramArguments": [sys.executable, "-I", "-B", str(HERE / "rose_bot.py")],
        "EnvironmentVariables": {"GALO_MEMORY_DIR": str(memory), "ROSE_ALLOWED_CHAT_IDS": chat_id,
                                 "ROSE_EXECUTOR": executor, "PATH": "/usr/local/bin:/opt/homebrew/bin:/usr/bin:/bin"},
        "RunAtLoad": True,
        "KeepAlive": True,              # restarted by the system after a crash or a reboot
        "ThrottleInterval": 30,
        "StandardErrorPath": str(logs / "rose.err.log"),
        "StandardOutPath": str(logs / "rose.out.log"),
    }                                   # no token here: rose_bot reads it from the Keychain
    plist.parent.mkdir(parents=True, exist_ok=True)
    with open(plist, "wb") as f:
        plistlib.dump(data, f)
    return plist


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    memory = Path(argv[0]).expanduser().resolve()
    rose_bot.gm.load_source(memory)             # fails early if the memory doesn't validate
    keychain_store()
    tg = rose_bot.Telegram(rose_bot.token_from_env_or_keychain())
    chat_id = find_owner(tg)
    plist = write_agent(memory, chat_id)
    print(f"Ready. To start Rose now and at every login:\n  launchctl bootstrap gui/$(id -u) '{plist}'\n"
          f"To stop: launchctl bootout gui/$(id -u)/{LABEL}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
