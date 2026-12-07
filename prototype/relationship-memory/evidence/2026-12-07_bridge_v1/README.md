# Bridge v1, 2026-12-07 (experiment)

v1 closes the PICO loop: the person's request (in Portuguese, as a person would say it, read from stdin, not from code) → context pack with the executor's real capabilities → executor (a new Claude session) → independent reviewer (a new session of an OpenAI model via Codex CLI) → the executor decides on each point (incorporate / contest / ask the person) → second review → delivery to the person.

This folder keeps the third real round, `H0-20261207-120050`: *"A Rosa pediu um suco e reclamou que a luz da sala tá forte. Resolve pra ela."*

| Measure | Result |
|---|---|
| Human interventions | 1 (the request) |
| Messages carried by hand between steps | 0 |
| Review rounds | 2: `ISSUES` (2 points) → executor incorporated both → `OK` |
| Decisions left to the person | 0 |
| Transport log | 12 envelopes before this run, 18 after: history kept across missions |

## What the first two rounds taught (and what changed)
- Round 1 and 2 ended with the reviewer still unsatisfied, and v1's first version delivered the answer **without** the open points. Fixed: the reviewer's last word now always reaches the person (architecture rule 12).
- The executor's session could see the owner's own connectors and listed them in its answer. Fixed: executors run with no connectors or plugins (rule 10). Those two rounds stay in the local log only, because they contain that list.
- Executor and reviewer argued about what the executor could do. Fixed: the pack now states the executor's capabilities.

Also tested offline (no model calls): a request that contains restricted memory, or that the person marks as restricted, is **blocked before** anything is sent.

**Limits:** synthetic data, new sessions (not the agents' historic conversations), no Grok, a few rounds. The transport component is Codex's and will be added to this repository by its author; the bridge script stays in the project's working files until then.
