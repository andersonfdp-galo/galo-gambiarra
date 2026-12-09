# Prototype

Only code that runs and has been tested goes here.

| Component | State |
|---|---|
| [relationship-memory](relationship-memory/) | Format v0.2 (history) and tool exist, 23 tests pass; the same pack answered 5/5 by Claude, an OpenAI model and Grok |
| [telegram-rose](telegram-rose/) | Rose on Telegram: owner-only, restricted entries never leave, offline queue. 6 tests against a fake Telegram server; one real-model demo. A real bot needs the owner's token |
| [galo-memory plugin](../plugins/galo-memory/) | Grok Build / Claude Code plugin. 7 tests; independent security review by another vendor, findings fixed; not run in Grok Build |
| continuity transport (Codex) | Exists outside this repository, 8 tests; to be added by its author |

Next target: use case 1 (H0). See the [roadmap](../roadmap/ROADMAP.md).
