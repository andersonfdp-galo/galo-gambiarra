# Why GALO GAMBIARRA fits the Grok for Builders program

## A two-way opportunity

| For us | For the Grok ecosystem |
|---|---|
| Access and compute to build in the open | A use case aimed at people who are **not** interested in AI |
| A channel with the Grok team | Real-world, reproducible feedback on agent behavior |
| Early access to agent features | A Grok Bot template others can install |
| Visibility for open work | A front door for the wider ecosystem: devices, vehicles, robots |

The AI market is much larger than the market of people interested in AI. Most people won't configure agents, plugins or routines. They will talk to someone who knows them. If that someone runs on Grok, then every other product (a car, a robot, a home) reaches people through it.

## What we will test (H0 → H1)

1. **Sufficiency.** Can Grok, with GrokBot's persistence, understand imprecise human requests well enough to act? We will measure **human effort avoided**: interventions needed, technical knowledge required, context repeated, intent matched, learning kept.
2. **Mediation between AIs.** The first real case: the owner of this project carries knowledge by hand between ChatGPT, Claude Code and Codex. Can a Grok-hosted assistant take a plain request and run the whole mission (plan, review, publish) with [PICO](https://github.com/andersonfdp-galo/pico-protocol)?
3. **Permanence.** Can the memory of the relationship be exported and survive a change of model, without locking the human in?
4. **The first gambiarra.** Give the agent a need ("publish on X") without a recipe, and let it find or build the solution, test it and deliver.

## What we will give back
- Structured, reproducible reports of what worked and what didn't, with evidence.
- Open templates, prompts and code under Apache-2.0 / CC BY 4.0.
- An honest account of limits. We know Grok is not the leader in every benchmark; the point is whether it is **enough**.

## What we have so far (2026-12-07)
- Relationship memory in an open format, read correctly by Claude and an OpenAI model from the same context pack. **Grok: 5/5 on the same test** (first run, 2026-12-07, Grok in X; [evidence](prototype/relationship-memory/evidence/2026-12-07_grok_x/)). Grok Bot: not yet tested.
- Continuity between agents of two vendors with the full review loop: one human request, no messages carried by hand, an independent reviewer whose points the executor incorporated before delivery.
- Offline continuity designed in from the start (local-first, cloud-enhanced): connectivity, Starlink included, widens what the assistant can do; it never decides whether the assistant exists.
- Sources checked against primary documents ([research/SOURCES.md](research/SOURCES.md)).

The first thing we would do with program access is run the [ready-made Grok Bot test](experiments/grokbot-first-test/) (memory understanding, persistence across threads, export, forgetting) and publish the results, good or bad.

## Status
Application submitted on 2026-12-05; no reply yet. Applying does not mean acceptance, and nothing here implies a partnership. **This project goes ahead whatever the answer.** H0 needs no approval.
