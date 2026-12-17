# The vision: an assistant as the human front door to an ecosystem

> **Earlier formulation (written before 2026-12-17).** This page describes the personal-assistant framing of GALO GAMBIARRA. Since 2026-12-17 the project presents itself as research on personal knowledge sovereignty, with the assistant as the interface and a technological ambition ([README](../../README.md), [RESEARCH.md](../../RESEARCH.md)). Kept unchanged as part of the project's history.

**Read this as a vision, not a product sheet.** Each row states what is **available** today, what is **in development** and what is **our hypothesis**. No integration below exists or has been announced as part of this project. This project is not affiliated with any of these companies. Sources and verification status are in [research/SOURCES.md](../../research/SOURCES.md).

| Piece | What it could bring to a personal assistant | Status of the piece | GALO integration |
|---|---|---|---|
| **Grok** | Reasoning and conversation | Available | H0: **first test passed** (memory test 5/5, 2026-12-07) |
| **Grok Bot** | A persistent agent with its own cloud computer, coordination between bots, routines, a marketplace of templates | Available (officially documented, F1) | H0/H1: planned, **not yet tested** |
| **X** | Communication and distribution; first gambiarra test: "publish on X" without a recipe | Available | H0: planned |
| **Starlink** | Connectivity where there is no infrastructure, reaching people far from cities. It should widen what the assistant can do, never decide whether it exists: GALO is offline-capable | Available | H2: hypothesis |
| **SpaceX orbital compute** | Future compute capacity at planetary scale | Authorized in part and with conditions by the FCC in November 2026 (DA 26-1273); **not deployed** | H3: hypothesis |
| **Tesla** | The car and home energy as everyday interfaces | Available | H2: hypothesis |
| **Optimus** | Physical action: *"wash the dishes"*, asked for by the assistant, not programmed by the human | In development | H3: hypothesis |
| **Neuralink** | New ways for people with disabilities to interact | Research / trials | H3: hypothesis |
| **Everyone else's devices** | Android and iOS phones, TVs of any maker, other car brands, Alexa-type speakers, appliances. **Indispensable:** an assistant that works only inside one ecosystem is a feature, not a universal assistant | Available | H1/H2: hypothesis |

## Why a mediator matters
Every piece above is built for mass adoption. Mass adoption fails at the same point it always has: people who won't read the manual. A robot nobody knows how to instruct, or a car whose features nobody discovers, is value left on the table. The assistant that **understands the person** turns capability into use. It may be the product that sells every other product.

## Others are building personal agents too
OpenAI's Dots (a persistent agent with its own cloud computer and optional access to a local computer, officially documented), voice assistants such as Alexa, and certainly Google are moving the same way. That is a sign the need is real, not a reason to stop. We study them as competitors, possible components and teachers. Our bet is narrower and, we think, harder to copy (these are design theses, not demonstrated superiority):

1. **The relationship belongs to the person,** in an open format that leaves with them ([prototype](../../prototype/relationship-memory/)). A platform's own memory keeps the person on that platform: Dots' documentation, for instance, says users cannot view, delete or edit individual memories.
2. **It keeps working offline** and catches up when the connection returns; it never forgets the person because a network or a plan ran out.
3. **Model-independent by design.** The assistant calls whichever intelligence is best for the task, so a better model elsewhere is an asset, not a threat.
4. **Measured by human effort avoided,** not by benchmark scores.

## What none of this requires
GALO must work **without** any of the H2/H3 pieces. They are where it can grow, not what it depends on.
