# Rose on Telegram

**For someone who never opens a terminal.** The person writes in an ordinary chat app. Rose reads their GALO memory through the context pack, so restricted entries never leave. She asks an isolated model and answers. The person doesn't need to know which model it is.

| | State |
|---|---|
| Chat loop (long polling, standard library only) | **Exists**, 6 tests against a fake Telegram server on localhost |
| Only the owner's chats can use the memory; anyone else is refused without the memory being read | **Tested** |
| Restricted entries never reach the model; the conversation's date goes in the prompt | **Tested** |
| No model or no network: the message is kept, the person is told once, and it is answered when the connection is back (design rule 11) | **Tested** with a simulated outage |
| The token never appears in errors | **Tested** |
| Real model answering through a fake Telegram | **Demonstrated once** ([evidence](evidence/2026-12-09_demo_fake_telegram.md)) |
| A real Telegram bot | **Not yet.** It needs a token from @BotFather, created by the owner |
| Writing lasting memory from the chat, voice, devices | **Not yet** |

## Run it
```bash
export TELEGRAM_BOT_TOKEN=...            # from @BotFather; never commit it
export GALO_MEMORY_DIR=/path/to/memory
export ROSE_ALLOWED_CHAT_IDS=123456789   # your own chat id
export ROSE_EXECUTOR=claude              # or codex
python3 -I -B rose_bot.py
```
Without a token: `python3 -I -B demo_fake_telegram.py MEMORY_DIR claude "message"`.

**Privacy.** Telegram carries the messages, and the model's vendor receives the pack (never restricted entries). Recent turns and the offline queue stay in `~/.rose/state.json` on the machine running the bot, never inside the memory.
