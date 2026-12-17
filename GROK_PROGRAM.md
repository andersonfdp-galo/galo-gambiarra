# GALO GAMBIARRA and the Grok for Builders program

**In one sentence:** the person's knowledge and memory stay in files the person holds, and Grok is the first place where we plan to put an assistant to work on them.

GALO GAMBIARRA is open-source research on personal knowledge sovereignty: what happens to everything a person knows that the internet has never known ([README](README.md), [RESEARCH.md](RESEARCH.md)). Three parts, with different states:

| Part | Role | State |
|---|---|---|
| **The knowledge estate** | What the person knows, with its basis, failures, limits, doubts and terms. The core: it should outlive any model and any assistant, GALO included | Proposal 0.2, [tested on one fictional record](prototype/knowledge-estate/) |
| **The assistant** | How a person reaches it without becoming a technologist. An interface, and replaceable | Vision; individual pieces run ([what runs today](README.md#what-runs-today)) |
| **Grok (Grok Bot, Grok Build)** | The first planned deployment target for that assistant | The Grok model read an earlier version (v0.2) of our portable memory 5/5 through Grok in X; the current v0.5 has not been retested; Grok Bot and Grok Build not tested yet |

## Why Grok first

1. **Sufficiency, not supremacy.** Our research question for the assistant is: *what is the minimum AI capability that meaningfully changes an ordinary person's life?* We don't need Grok to win every benchmark (Claude and GPT lead in several). We think it is already more than enough to be the bridge, and we intend to show it experimentally.
2. **A persistent agent.** Grok Bot runs as an agent with its own cloud computer, coordinates with other bots and can be shared as a template. Those are the building blocks a lifelong assistant needs. *(Officially documented, see [research/SOURCES.md](research/SOURCES.md). We have not tested GALO on Grok Bot yet.)*
3. **The competitive paradox.** We intend to let the assistant call Claude, Codex or Gemini when they are better for a task (not built yet; today our agents of several vendors cooperate through PICO, with a person in the loop). Our hypothesis is that the platform a person chooses to work through can gain even when another model does the work, and even if the person can take their complete records elsewhere. (Complete portability is the goal; our own tests still record losses.) Being chosen by someone who is free to go is a stronger position than holding their data.
4. **An ecosystem that reaches people.** Connectivity, vehicles, energy, robots and new interfaces are all aimed at mass adoption. Mass adoption needs a mediator that speaks human. See [the vision](docs/vision/ECOSYSTEM.md).

This is a deployment choice, not a dependency: the formats, the checker and the tests use only the Python standard library and run without Grok or any other model.

## A two-way opportunity

| For us | For the Grok ecosystem |
|---|---|
| Access and compute to build in the open | A use case aimed at people who are **not** interested in AI |
| A channel with the Grok team | Real-world, reproducible feedback on agent behavior |
| Early access to agent features | A Grok Bot template others can install |
| Visibility for open work | A front door for the wider ecosystem: devices, vehicles, robots |
| A first real host on which to test whether a person's records survive outside our own machine | Evidence, favourable or not, on whether Grok Bot can work on records that belong to the person and hand them back intact |

The AI market is much larger than the market of people interested in AI. Most people won't configure agents, plugins or routines. They will talk to someone who knows them. If that someone runs on Grok, then every other product (a car, a robot, a home) can reach people through it.

## What we will test (H0 → H1)

1. **Knowledge that comes back whole.** Can Grok Bot receive a person's record, work with it and return it with the failed attempts, the doubts and the person's terms still there? Our checker already compares copies; it catches structural losses, and the person judges the meaning.
2. **Permanence.** Can the memory of the relationship be exported and survive a change of model, without locking the human in?
3. **Sufficiency.** Can Grok, with Grok Bot's persistence, understand imprecise human requests well enough to act? We will measure **human effort avoided**: interventions needed, technical knowledge required, context repeated, intent matched, learning kept.
4. **Mediation between AIs.** The first real case: the owner of this project carries knowledge by hand between ChatGPT, Claude Code and Codex. Can a Grok-hosted assistant take a plain request and run the whole mission (plan, review, publish) with [PICO](https://github.com/andersonfdp-galo/pico-protocol)?
5. **The first gambiarra.** Give the agent a need ("publish on X") without a recipe, and let it find or build the solution, test it and deliver.

The first thing we would do with program access is run the [ready-made Grok Bot test](experiments/grokbot-first-test/) (memory understanding, persistence across threads, export, forgetting) and publish the results, good or bad. The test of the knowledge estate on Grok Bot (item 1) still has to be written, with its criteria published before any run.

## What we will give back
- Structured, reproducible reports of what worked and what didn't, with evidence.
- Open templates, prompts and code under Apache-2.0 / CC BY 4.0.
- An honest account of limits. We know Grok is not the leader in every benchmark; the point is whether it is **enough**.

## What we have so far (updated 2026-12-17)
- **Knowledge estate, proposal 0.2:** a record and a checker for copies and transfers, on one fictional gardener. In one small reconstruction run by models from two vendors (Grok was not one of them), 0 of 4 passed the original protocol; after normalization, 2 of 2 whole records passed the historical checker and 0 of 2 compressed ones did ([results](prototype/knowledge-estate/runs/RESULTS.md)).
- **Relationship memory** in an open format. A v0.2 pack was read correctly by Claude, an OpenAI model and **Grok: 5/5 on the same test** (first run, 2026-12-07, Grok in X; [evidence](prototype/relationship-memory/evidence/2026-12-07_grok_x/)). The current format, v0.5, has not been retested on them. Grok Bot: not yet tested.
- **The galo-memory plugin** for Grok Build and Claude Code ([plugin](plugins/galo-memory/)), reviewed by another vendor's agent; version 0.3.1 was [submitted to the xAI plugin marketplace](https://github.com/xai-org/plugin-marketplace/pull/2599) on 2026-12-10: open, no reply yet, and not yet run in Grok Build.
- **Continuity between agents of two vendors** with the full review loop: one human request, no messages carried by hand, an independent reviewer whose points the executor incorporated before delivery.
- **Offline continuity** designed in from the start (local-first, cloud-enhanced), not built yet: connectivity, Starlink included, widens what the assistant can do; it never decides whether the assistant exists.
- Sources checked against primary documents ([research/SOURCES.md](research/SOURCES.md)).

## Status
Application submitted on 2026-12-05; no reply yet. Applying does not mean acceptance, and nothing here implies a partnership. **This project goes ahead whatever the answer.** H0 needs no approval.

*The previous version of this page, written when the assistant was the subject of the project, is [kept in the history](docs/history/2026-12-17_before-estate-framing_GROK_PROGRAM.md).*
