#!/usr/bin/env python3
"""Run Rose against a fake Telegram server with a real model, and print the chat.

    python3 -I -B demo_fake_telegram.py MEMORY_DIR claude|codex "message 1" "message 2" ...

No token and no Telegram account: the fake server stands in for api.telegram.org.
SPDX-License-Identifier: Apache-2.0
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "tests"))
import rose_bot  # noqa: E402
from test_rose_bot import FakeTelegram, msg  # noqa: E402


def main(memory: str, executor: str, messages: list[str]) -> None:
    cfg = {"memory": Path(memory), "allowed": {"111"}, "executor": executor, "today": lambda: "2026-12-09"}
    state = {"offset": 0, "chats": {}, "pending": []}
    for i, text in enumerate(messages, start=1):
        fake = FakeTelegram([msg(i, 111, text)])
        try:
            rose_bot.run_once(rose_bot.Telegram("FAKE", fake.base), cfg, state, poll_timeout=0)
        finally:
            fake.close()
        print(f"Person: {text}")
        for m in fake.sent:
            print(f"Rose:   {m['text']}\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
