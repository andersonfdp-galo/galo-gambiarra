# Prototype

Only code that runs and has been tested goes here.

| Component | State |
|---|---|
| [relationship-memory](relationship-memory/) | Format v0.5 (history, validity windows, exceptions that name their habit, open holds) and tool exist, 50 tests pass; a v0.2 pack was answered 5/5 by Claude, an OpenAI model and Grok on 2026-12-07 (v0.5 not yet retested on models) |
| [knowledge-estate](knowledge-estate/) | Proposal 0.2: an entry for knowledge that comes from a person (certainty, basis, failed attempts, reasoning, limits, unknowns, terms) and a checker for recovered copies and transfers. 70 unit tests on a fictional gardener; one reconstruction run with models from two vendors under a protocol published in advance, by the author's report (0 of 4 passed as scored) ([results](knowledge-estate/runs/RESULTS.md)) |
| [telegram-rose](telegram-rose/) | Rose on Telegram: owner-only (private chat, sender checked), restricted entries never leave, offline queue and outbox, Keychain token, launchd supervisor. 14 tests against a fake Telegram server; one real-model demo. A real bot needs the owner to create it in @BotFather |
| [commitments](commitments/) | Standing commitments with an authority, a scope and a history: date reminders in the owner's time zone, and a watcher that saves GitHub issues and comments as untrusted data (sha256, versions, local notices and investigation tasks; no model calls). 13 tests against a fake GitHub server. Built by Codex, reviewed by GARRA |
| [galo-memory plugin](../plugins/galo-memory/) | Grok Build / Claude Code plugin. 7 tests; independent security review by another vendor, findings fixed; not run in Grok Build |
| continuity transport (Codex) | Exists outside this repository, 8 tests; to be added by its author |

Next target: use case 1 (H0). See the [roadmap](../roadmap/ROADMAP.md).
