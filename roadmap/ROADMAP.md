# Roadmap

> **Earlier formulation (written before 2026-12-17).** This page describes the personal-assistant framing of GALO GAMBIARRA. Since 2026-12-17 the project presents itself as research on personal knowledge sovereignty, with the assistant as the interface and a technological ambition ([README](../README.md), [RESEARCH.md](../RESEARCH.md)). Kept unchanged as part of the project's history.

| Horizon | Goal | Done when | State (2026-12-07) |
|---|---|---|---|
| **H0** | Relationship memory in an open, exportable format | Exported and re-imported into another model, **including Grok** | **In progress:** format v0.5 with history, validity windows and named exceptions, 50 tests ([prototype](../prototype/relationship-memory/)); the same pack read correctly by Claude, an OpenAI model and Grok (via Grok in X, 2026-12-07); Grok Bot test [ready to run](../experiments/grokbot-first-test/), not run (updated 2026-12-09) |
| **H0** | Continuity: missions, results and reviews travel between agents without the human carrying them | A durable log every agent reads and writes; interruption and replay lose nothing and duplicate nothing | **In progress:** transport by Codex (8 tests, not yet in this repository); bridge v1 closes the review loop (review → executor decides → second review → delivery), history kept across missions ([evidence](../prototype/relationship-memory/evidence/2026-12-07_bridge_v1/)) |
| **H0** | Offline continuity (local-first) | A request recorded offline survives closing and reopening the assistant and runs once when the resource returns, without the person repeating it; expired actions are reported, not replayed | Assigned to Codex; not started |
| **H0** | Use case 1: a Grok-hosted assistant runs an AI-to-AI mission end to end with PICO | One real mission (CaciqueIA → GARRA → Codex → publication in an authorized scope) with fewer human interventions than today, measured | **Not done.** Blocked parts: Grok access; reaching CaciqueIA's own session through an official channel (options: the person exports it, as today; a new API session with the memory pack, which is *not* the historic session; OpenAI Dots, F2 to verify). Everything else proceeds |
| **H0** | Use case 2: "publish on X" solved by the agent itself | The agent finds or builds the missing tool, tests it and keeps it, without being taught how. *The assistant is the bridge; the gambiarra builds the bridge when it does not exist* | Not started |
| **H1** | GALO as a Grok Bot template; structured feedback to the Grok team | Template published; first feedback report | Depends on the program |
| **H2** | Device mediation (home, TV, appliances) | Use cases 3–6 demonstrated | Hypothesis |
| **H3** | Robots, orbital compute, neural interfaces | — | Vision |

## Layers of the project
| Layer | Question it answers | State |
|---|---|---|
| Vision | Why the world needs this assistant | Advanced ([pitch](../PITCH.md), [a day with GALO](../docs/vision/A_DAY_WITH_GALO.md)) |
| Strategy | Why Grok and its ecosystem could benefit | Drafted ([executive summary](../EXECUTIVE_SUMMARY.md), [business vision](../docs/vision/BUSINESS_VISION.md)) |
| Project | Architecture, interfaces, memory, sync, business | In progress ([architecture](../docs/architecture/ARCHITECTURE.md)) |
| Prototype | Reproducible working demonstrations | First components exist ([prototype](../prototype/)) |
| Product | Assistant reachable through apps and devices | Future |
| Ecosystem | Open platform for integration, distribution and services | Future |

## Carried over from our earlier plan (not built yet)
Kill switch · spending ceiling and provider failover · append-only audit trail (who asked, which model did it, which one reviewed, cost, how to undo) · deterministic toolbox exposed to agents · `IMPOSSIBLE.md` (what the agents tried and could not do) and a lessons log where a lesson becomes a test when the benefit is demonstrable.

## Metrics
Main: interventions needed · technical knowledge required · context repeated · intent matched · learning kept for next time.
Secondary: cost per validated result · reversal rate · repeated mistakes · time blocked waiting.
Until there is telemetry, a cell says "not measured". No invented numbers.

We report progress in this file and in commits. "Done" means tested and reproducible, not announced.
