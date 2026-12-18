# Executive summary (5 minutes)

*Independent, open-source project (Apache-2.0). Not affiliated with xAI, X, SpaceX, Tesla or any company named here.*

## The thesis
**What happens to everything a person knows that the internet has never known?** GALO GAMBIARRA is open-source research on personal knowledge sovereignty: how people can record what they know with its basis, failures, limits and doubts, decide who may use it, and pass it on across generations, organisations and AI providers ([RESEARCH.md](RESEARCH.md)). Principle: models should be replaceable; people should stay in control of their knowledge. Hypothesis, not yet measured: much of that knowledge was never published and may be lost with the person. Whether it can be an asset for its holder is a research question.

**The assistant is the way in.** The AI race is a race for the best model. A second race matters at least as much: the race for **the relationship between people and technology**. The model race is won by answering best; the relationship race by understanding the person, staying with them through life, and connecting them to whatever technology helps.

**For the assistant layer, Grok doesn't have to win every benchmark to become the interface between people and technology.** An assistant trusted with the relationship (which belongs to the person) can call any intelligence, including a competitor's, when it is better for the task.

## Who prepares a record?

The person can begin with an account, a question or material they already hold. In the proposed workflow, an authorised helper or assistant can prepare a source-linked draft. The person can correct it, leave a gap unresolved, control reuse or discard it. Someone may recover a decision for their own use today without sharing it with anyone. The [planned pilot](RESEARCH.md#6-june-2027-to-may-2028) compares spontaneous and question-assisted recording and explores drafts assembled from existing material. Much of the raw material often exists already, scattered across a person's photos, messages, records and app histories. More in the [founding document](FOUNDATION.md#origem).

## The problem
A person who wants to find a film should be able to ask for it without knowing which service has it or how to configure an integration. The same problem arises when useful records are scattered across devices.

## The proposed assistant (design goals)
The following capabilities describe our intended design. Current evidence follows in the next section.
1. **Remembers the person.** It keeps an open, portable memory that the person owns. We aim to preserve it across changes of model, device, vendor and plan.
2. **Shows up everywhere.** Phone, computer, TV, car, home devices, whatever is at hand, from any maker.
3. **Keeps working offline.** We aim to keep a limited set of functions available and reconcile changes when the connection returns.
4. **Uses the best intelligence for each task.** It is GrokBot-first and model-independent by design.
5. **Builds the bridge when there isn't one (the gambiarra).** It finds, adapts or builds the missing integration, then tests it.
6. **Reviews before it acts (PICO).** Another agent reviews independently, and the author answers each point.

## What exists today (verifiable in this repository)
| Component | State |
|---|---|
| Knowledge estate: proposed format 0.2 for knowledge that comes from a person (certainty, basis, failed attempts, reasoning, limits, unknowns, terms) and a checker for copies and transfers | **Proposal**: 70 tests, CI; one fictional record; the checker catches structural losses, not meaning. One small reconstruction run: 0/4 on the original protocol, then 2/2 whole and 0/2 compressed records on the historical checker |
| Relationship memory: open format v0.5 with history, validity windows, hash-verified export/import, data classification | **Exists**: 50 tests, CI. An earlier version (v0.2) was read correctly by models from three vendors (Claude, OpenAI, Grok), one run each; v0.5 not yet retested |
| Bridge between agents: request → memory → executor → independent reviewer of another vendor → the executor answers each point → second review → delivery | **Experimental**, several real rounds; 1 human intervention, 0 messages carried by hand |
| Privacy by design: restricted data never leaves; executors see only what the task needs and nothing of the owner's accounts | **Tested**, including a real problem our trials found and fixed |
| Offline continuity (local-first) | **Designed**, not built yet |
| Grok | **First run:** the Grok model answered the memory test 5/5 through Grok in X ([evidence](prototype/relationship-memory/evidence/2026-12-07_grok_x/)) |
| Grok Bot | **Not yet run.** The [test](experiments/grokbot-first-test/) for persistence, export and forgetting is ready |
| Devices, TVs, cars, homes | **Vision** |

## Why Grok and its ecosystem
Several pieces of the convergence are already public:
- Grok runs in Tesla cars with voice commands for navigation, calls, music and climate ([Tesla support](https://www.tesla.com/en_ie/support/grok)).
- Grok Bot offers persistent agents with their own computer, routines and a template marketplace.
- Starlink reaches places with no other infrastructure.
- Grok Build kept OpenAI's models after a December 2026 agreement (Reuters).

What is missing is the layer that ties them to *each person*: a relationship that is permanent, portable and trusted. That layer must also work with devices from other companies. **The more it interoperates, the bigger the market.**

## Business (hypotheses)
Possible revenue: compute plans (free, standard, premium), a marketplace, licensing to device makers, infrastructure, transactions the person asks for, and organizations. Arithmetic, not a forecast: 1 billion users × 5% paying × US$ 5/month ≈ US$ 3 billion/year from subscriptions alone. Trust is the business model: **the person pays for capability, never to be recognised by their own assistant**, and their memory is never the product. Details: [business vision](docs/vision/BUSINESS_VISION.md).

## Now: the next 30 days
The vision is large on purpose. The work is small on purpose. Three fronts, worked on at the same time (none waits for another), each published when done, good or bad:
1. **Grok Bot:** run the [first test](experiments/grokbot-first-test/) (memory, persistence across threads, export, forgetting).
2. **Offline continuity:** a request recorded offline survives closing the assistant and runs once when the connection returns.
3. **Daily use by its own team:** GALO hands work between our three agents every day, measured in human interventions saved.

## What we ask of the Grok for Builders program
Access to Grok Bot to run the first tests and publish them, good or bad, plus contact with the team on persistence, export and integrations. We are not asking for partnership or endorsement.

## Read next
[60-second pitch](PITCH.md) · [A day with GALO](docs/vision/A_DAY_WITH_GALO.md) · [Architecture](docs/architecture/ARCHITECTURE.md) · [Prototype and evidence](prototype/) · [Roadmap](roadmap/ROADMAP.md) · [Sources](research/SOURCES.md)
