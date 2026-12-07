# Roadmap

| Horizon | Goal | Done when | State (2026-12-07) |
|---|---|---|---|
| **H0** | Relationship memory in an open, exportable format | Exported and re-imported into another model, **including Grok** | **In progress:** format v0 and tool exist ([prototype](../prototype/relationship-memory/)); read correctly by Claude and an OpenAI model; Grok pending |
| **H0** | Continuity: missions, results and reviews travel between agents without the human carrying them | A durable log every agent reads and writes; interruption and replay lose nothing and duplicate nothing | **In progress:** transport component by Codex (local, 8 tests, not yet in this repository); one bridge round memory → executor → reviewer of another vendor ran with 0 manual hand-offs |
| **H0** | Use case 1: a Grok-hosted assistant runs an AI-to-AI mission end to end with PICO | One real mission (CaciqueIA → GARRA → Codex → publication in an authorized scope) with fewer human interventions than today, measured | **Not done.** Blocked parts: Grok access; reaching CaciqueIA's own session through an official channel (options: the person exports it, as today; a new API session with the memory pack, which is *not* the historic session; OpenAI Dots, F2 to verify). Everything else proceeds |
| **H0** | Use case 2: "publish on X" solved by the agent itself | Working, tested method saved as a skill | Not started |
| **H1** | GALO as a Grok Bot template; structured feedback to the Grok team | Template published; first feedback report | Depends on the program |
| **H2** | Device mediation (home, TV, appliances) | Use cases 3–6 demonstrated | Hypothesis |
| **H3** | Robots, orbital compute, neural interfaces | — | Vision |

## Carried over from our earlier plan (not built yet)
Kill switch · spending ceiling and provider failover · append-only audit trail (who asked, which model did it, which one reviewed, cost, how to undo) · degraded mode without internet or quota · deterministic toolbox exposed to agents · `IMPOSSIBLE.md` (what the agents tried and could not do) and a lessons log where a lesson becomes a test when the benefit is demonstrable.

## Metrics
Main: interventions needed · technical knowledge required · context repeated · intent matched · learning kept for next time.
Secondary: cost per validated result · reversal rate · repeated mistakes · time blocked waiting.
Until there is telemetry, a cell says "not measured". No invented numbers.

We report progress in this file and in commits. "Done" means tested and reproducible, not announced.
