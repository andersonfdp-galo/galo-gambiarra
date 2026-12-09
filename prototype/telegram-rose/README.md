# Rose on Telegram

**For someone who never opens a terminal.** The person writes in an ordinary chat app. Rose reads their GALO memory through the context pack, so restricted entries never leave. She asks an isolated model and answers. The person doesn't need to know which model it is.

| | State |
|---|---|
| Chat loop (long polling, standard library only) | **Exists**, 14 tests against a fake Telegram server on localhost |
| Only the owner can use the memory: private chat **and** sender = the allowed person; groups, channels and anyone else are refused without the memory being read | **Tested** |
| Restricted entries never reach the model; date, hour and UTC offset go in the prompt; without an hour, it must not assume the time of day | **Tested** |
| No model: the message is kept, the person is told once (in their language), and later messages queue in order behind it; one probe per cycle, so an outage never stalls the loop | **Tested** with a simulated outage |
| A written answer that fails to send goes to an outbox and is sent exactly once later; state is saved after each update, so a crash never answers twice | **Tested** |
| State file is owner-only (0600 in a 0700 folder) and keeps only the last 6 turns per chat | **Tested** |
| Token: read from the macOS Keychain; `rose_setup.py` has the person paste it into the Keychain's own prompt, never into a file or a chat with a model | **Written**; the Keychain step needs a real Mac and a real token |
| Supervisor: launchd agent that starts Rose at login and restarts it after a crash, with no token in it | **Tested** (the plist); not loaded on any machine yet |
| Real model answering through a fake Telegram | **Demonstrated once** ([evidence](evidence/2026-12-09_demo_fake_telegram.md)) |
| A real Telegram bot | **Not yet.** Creating the bot in @BotFather needs the owner's Telegram account |
| Writing lasting memory from the chat, voice, devices, acting in the world | **Not yet** ([GALO Actions design](../../docs/architecture/ACTIONS.md)) |

## Set it up (once, about 3 minutes)
```bash
python3 -I -B rose_setup.py /path/to/memory
```
It walks you through: create the bot in @BotFather, paste the token into the Keychain prompt, send your bot a message and confirm it's you, then load the agent with the `launchctl` line it prints.

## Run it by hand
```bash
export TELEGRAM_BOT_TOKEN=...            # optional: otherwise read from the Keychain; never commit it
export GALO_MEMORY_DIR=/path/to/memory
export ROSE_ALLOWED_CHAT_IDS=123456789   # your own chat id
export ROSE_EXECUTOR=claude              # or codex
python3 -I -B rose_bot.py
```
Without a token: `python3 -I -B demo_fake_telegram.py MEMORY_DIR claude "message"`.

**Privacy.** Telegram carries the messages, and the model's vendor receives the pack (never restricted entries). Recent turns, the offline queue and the outbox stay in `~/.rose/state.json` (owner-only) on the machine running the bot, never inside the memory.
