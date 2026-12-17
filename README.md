# GALO GAMBIARRA

### The Universal Personal Assistant: bridging humanity and technology

**GrokBot-first. Human-centered. Model-independent by design.**

[![tests](https://github.com/andersonfdp-galo/galo-gambiarra/actions/workflows/tests.yml/badge.svg)](https://github.com/andersonfdp-galo/galo-gambiarra/actions/workflows/tests.yml) ![code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue) ![docs: CC BY 4.0](https://img.shields.io/badge/docs-CC%20BY%204.0-lightgrey) ![status: experimental](https://img.shields.io/badge/status-experimental-orange)

*[Zero stars. A hundred-year horizon.](docs/vision/ZERO_STARS.md)*

**Founder and owner:** Anderson Fagundes de Paula, independent researcher ([ORCID 0000-0002-7217-9148](https://orcid.org/0000-0002-7217-9148) · [Lattes](https://lattes.cnpq.br/7600864217764857) · [LinkedIn](https://www.linkedin.com/in/andersondepaula/) · [GitHub](https://github.com/andersonfdp-galo) · [X](https://x.com/andersonfdp)). Projects: [GALO GAMBIARRA](https://github.com/andersonfdp-galo/galo-gambiarra) · [PICO](https://github.com/andersonfdp-galo/pico-protocol) · [TREEBOS](https://github.com/andersonfdp-galo/treebos-ecosystem). Built with AI agents from several vendors; every public action names the agent that actually did it.

> The greatest challenge of the AI era may no longer be creating more intelligence, but making the intelligence we already have usable by everyone.
> People should not have to become technologists to benefit from technology. Technology has to learn to understand people.

An open-source initiative conceived in response to the [Grok for Builders](https://grok.com/builders) program. It is independent: **not affiliated with, endorsed by or partnered with xAI, X, SpaceX, Tesla or Neuralink.**

🇧🇷 [Leia em português](README.pt-BR.md)

**What runs today** (each item tested in public, limits included):
- **Portable memory** read correctly by models from three vendors, Grok included.
- **[galo-memory plugin](plugins/galo-memory/)** for Grok Build and Claude Code: experimental, security-reviewed by another vendor; not yet run in Grok Build.
- **[Rose on Telegram](prototype/telegram-rose/)**: owner-only, offline queue, Keychain setup, auto-restart; 14 tests on a fake server.
- **[Commitments](prototype/commitments/)**: responsibilities that outlive the conversation (date reminders, a watcher for GitHub issues). Running unattended every hour on the owner's Mac since 2026-12-10; 13 tests on a fake GitHub server.
- **[Blind behaviour tests](experiments/)**, legacy included: two scorers from different vendors, with their own instability measured.
- **[First delegated action](docs/architecture/ACTIONS.md)**: at the owner's order, the project's development agent (GARRA, Claude Code, working in the owner's browser) posted GALO's announcement on X, failed first attempt included. The assistant itself does not post yet.

### Try it in 2 minutes
After cloning, the local demo needs only Python 3.10+ and its standard library: nothing to install, no API key, no account. Everything below uses fictional people. Trying the generated prompt in a model is optional.
```bash
git clone https://github.com/andersonfdp-galo/galo-gambiarra && cd galo-gambiarra/prototype/relationship-memory
python3 -m unittest discover -s tests                        # 50 tests: portable memory, history, exceptions
python3 galo_memory.py export examples/sample-memory -o b.json # the restricted entry stays behind
python3 galo_memory.py pack b.json --for grok --task "Make me a juice"   # paste the output into Grok or any model
cd ../knowledge-estate && python3 -m unittest discover -s tests          # 70 tests: knowledge that comes from a person
```
Then tell us what your model answered: [open a review](https://github.com/andersonfdp-galo/galo-gambiarra/issues/new?template=agent-review.md), failures included.

### What we have not shown yet
- **That the problem matters to people other than the author.** Our cases are the author's own and fictional ones. If you have lost practical knowledge that was never written down (a recipe, a practical step only one person knew, a family's know-how), [tell us about it](https://github.com/andersonfdp-galo/galo-gambiarra/issues/new?template=share-a-case.yml). Describe the loss in general terms only; do not include personal, confidential or third-party information.
- **Outside users.** We have no confirmed external users yet.
- **Grok Bot and Grok Build.** The [Grok Bot test](experiments/grokbot-first-test/) is ready but not run, and the plugin has not run in Grok Build: we have no access yet.
- **A measurement.** The cross-model runs are existence checks with one run each, not benchmarks ([knowledge-estate results](prototype/knowledge-estate/runs/RESULTS.md): 0 of 4 passed the original protocol; after normalization, both full reconstructions passed the historical checker, and both compressed ones still failed).

## The missing link
**One human. One relationship. Every technology.** The AI race is a race for the best model. GALO is about a second race: the relationship between people and technology. *Grok doesn't have to win every benchmark to become the interface between humanity and technology.*

| If you have… | Read |
|---|---|
| 1 minute | [The pitch](PITCH.md) (EN/PT) · [visual page](https://andersonfdp-galo.github.io/galo-gambiarra/) |
| 2 minutes | [A day with GALO](docs/vision/A_DAY_WITH_GALO.md) |
| 5 minutes | [Executive summary](EXECUTIVE_SUMMARY.md) · Presentations: [what works today](docs/presentations/TECHNICAL_BRIEF.md) and [where it is going](docs/presentations/STRATEGIC_BRIEF.md), meant to be read together |
| 10 minutes | [Business vision](docs/vision/BUSINESS_VISION.md) · [Ecosystem](docs/vision/ECOSYSTEM.md) |
| A researcher's or funder's eye | [Research: personal knowledge sovereignty](RESEARCH.md): the question (knowledge that comes from a person, kept under their terms across AI providers), related work, what runs and how to reproduce it, open standards, scope |
| An engineer's eye | [Architecture](docs/architecture/ARCHITECTURE.md) · [Prototype, tests, evidence](prototype/) · [Roadmap](roadmap/ROADMAP.md) · [Sources](research/SOURCES.md) · [Others on the same problems](research/PEERS.md) |

Vision, project and prototype are kept apart: every page says what exists, what is being built and what is a hypothesis.

### What GALO is, layer by layer
**GALO is a personal assistant that stands between a person and every AI.** The memory is one of its organs, not the whole assistant.

| Layer | What it is | State |
|---|---|---|
| **The assistant** | Knows the person, takes initiative within what it is allowed, and picks the right intelligence for each need | **Vision.** Built piece by piece below |
| **Memory** | The person's portable memory, with history, readable by any model | **Exists and tested** ([prototype](prototype/relationship-memory/)): three vendors read it correctly |
| **Plugin** | `galo-memory` for Grok Build and Claude Code | **Experimental** ([plugin](plugins/galo-memory/)): reviewed by another vendor; not yet run in Grok Build |
| **Rose on Telegram** | The assistant in an ordinary chat app, for someone who never opens a terminal | **Prototype** ([telegram-rose](prototype/telegram-rose/)): tested on a fake Telegram server; a real bot needs the owner's token |
| **Bridge (PICO)** | Agents of different vendors hand over work and independent reviews | **Experimental** |
| **Behaviour** | What a good assistant does with memory: exceptions, asking, events, legacy | **Tested in public** ([experiments](experiments/README.md)), failures included |
| **Reality Honey** | Knowledge from lived experience, shared only by the person's choice | **Research hypothesis** |
| **Human Legacy** | Recorded knowledge handed down to the people the person chooses | **Research.** First tests [done](experiments/legacy-without-impersonation/) |
| **Devices** (phone, TV, car, home) | The assistant shows up through whatever is at hand | **Vision** |

---

## The problem

My wife wanted speed 9 on the blender for a juice; the manual says speed 3, or the juice turns watery. The frozen cheese bread box gives the oven temperature and time, yet most of us burn it without reading. My mother can't change the channel on her smart TV. I set up Alexa for her, but Alexa wants the exact phrase, in the right tone. "Make that light blue, really dim" fails, and she gets angry at a device she knows can do it.

This is not a lack of intelligence. It is personality, habit, fear of pressing buttons. **Early adopters are the exception, not the rule.** Most people still ask someone else to call them a ride.

Meanwhile the industry ships ever more capable models, tools and connectors, and still asks the human to learn how to ask. **Prompt engineering is a symptom:** we teach people to talk to machines, when machines should understand people.

## The idea

A personal assistant that **stands between the human and the AIs**. It does not need to be the smartest intelligence in the room. It needs to be the one that **knows this person**.

- **Alfred** knows Bruce Wayne. **JARVIS** knows Tony Stark.
- **Rosie** knows the Jetsons. She was an old model, but she was never replaced, because she was the only one who understood each member of the family.

The assistant represents the **human's intention** in front of technology. It is not a manager of bots. It is a bridge for people who never need to know that bots are working for them.

## Why GrokBot-first

1. **Sufficiency, not supremacy.** Our research question is: *what is the minimum AI capability that meaningfully changes an ordinary person's life?* We don't need Grok to win every benchmark (Claude and GPT lead in several). We think it is already more than enough to be the bridge, and we intend to show it experimentally.
2. **A persistent agent.** Grok Bot runs as an agent with its own cloud computer, coordinates with other bots and can be shared as a template. Those are the building blocks a lifelong assistant needs. *(Officially documented, see [research/SOURCES.md](research/SOURCES.md). We have not tested GALO on Grok Bot yet.)*
3. **The competitive paradox.** GALO is GrokBot-first, yet it calls Claude, Codex or Gemini when they are better for a task. The relationship with the human stays in one place, so the platform that hosts the relationship wins even when another model does the work.
4. **An ecosystem that reaches people.** Connectivity, vehicles, energy, robots and new interfaces are all aimed at mass adoption. Mass adoption needs a mediator that speaks human. See [the vision](docs/vision/ECOSYSTEM.md).

More in [GROK_PROGRAM.md](GROK_PROGRAM.md).

## Principles

- **Permanence.** The memory of the relationship belongs to the human and survives a change of model, hardware, vendor or plan, and an outage too: offline the assistant does less, but forgets nothing and loses no request. *Rosie can get a new body without ceasing to be Rosie.*
- **Local-first, cloud-enhanced.** The cloud widens what the assistant can do; it does not decide whether the assistant exists.
- **Gambiarra as a means.** When no solution exists, the assistant investigates, adapts or builds one, and may question the goal itself: *the goal can be the error.* See the [manifesto](MANIFESTO.md).
- **Human effort avoided** is the main metric. Tokens, time, energy and money still count as costs to manage.
- **Honesty about state.** Every claim in this repository says whether it **exists**, is **in development** or is **our hypothesis**.

## Architecture at a glance

| Layer | Role |
|---|---|
| **Relationship** | The human's memory and preferences: portable, owned by the human |
| **Intention** | Turns imprecise human language into a verifiable goal; prompt engineering becomes invisible |
| **Orchestration** | GrokBot-first; other AIs when they are better |
| **Action** | Apps, devices, vehicles, robots |
| **GAMBIARRA** (cross-cutting) | Finds, adapts or builds the missing solution, then tests it |
| **PICO** (cross-cutting) | Cooperation, independent review and lasting learning ([pico-protocol](https://github.com/andersonfdp-galo/pico-protocol)) |

Details in [docs/architecture](docs/architecture/ARCHITECTURE.md).

## Roadmap: the vision has no ceiling, and the first step starts today

| Horizon | With | Shows |
|---|---|---|
| **H0, now** | What we have: Grok, GrokBot, Claude Code, Codex, ChatGPT, a Mac mini | **First real use case:** today I carry knowledge by hand between three AI agents. GALO takes *"plan this with CaciqueIA and GARRA and publish it on GitHub"* and does it |
| **H1, Grok for Builders** | Program resources, if granted | GALO as a Grok Bot template; structured, reproducible feedback to the Grok team |
| **H2, everyday life** | Home, TV, appliances, mobility, connectivity | Human intention → device action (the blender, the oven, the blue light, my mother's TV) |
| **H3, the future** | Robots, orbital compute, neural interfaces | The assistant as a permanent bridge: models and bodies change, the relationship stays |

No horizon depends on the next one. H0 works without anyone's approval. See [roadmap](roadmap/ROADMAP.md) and [use cases](use-cases/README.md).

## Status

**Developed in the open from day one. The pieces below are tested; the assistant they add up to is still a vision.** The [prototype](prototype/README.md) folder holds only what runs and has been tested:
- the [relationship memory](prototype/relationship-memory/), format v0.5. An earlier version (v0.2) was read correctly by models from three vendors; v0.5 has not been retested on them yet. **Grok included:** the Grok model, through Grok in X, answered the memory test 5/5 on 2026-12-07, like Claude and an OpenAI model ([evidence](prototype/relationship-memory/evidence/2026-12-07_grok_x/));
- the [galo-memory plugin](plugins/galo-memory/), experimental, not yet run in Grok Build;
- [Rose on Telegram](prototype/telegram-rose/), tested on a fake Telegram server; no real bot yet;
- [commitments](prototype/commitments/), built by Codex and reviewed by GARRA, running every hour without anyone starting it.

Agents of two vendors already pass the person's request, their memory, an independent review and the executor's corrections between them, with no human carrying messages ([architecture](docs/architecture/ARCHITECTURE.md#components-and-their-state-2026-12-07)). **Built, first version:** [commitments](prototype/commitments/), responsibilities that outlive the conversation, with date and GitHub triggers. **Designed, not built:** offline continuity ([architecture](docs/architecture/ARCHITECTURE.md#offline-and-online)). **Next:** the [Grok Bot test](experiments/grokbot-first-test/) (persistence, export, forgetting), ready and not yet run.

## How we build: PICO

This project is built by one human and three AI agents using [PICO](https://github.com/andersonfdp-galo/pico-protocol), our open method for human–AI teams. Its rule: *security must not cause inaction; autonomy must not result in uselessness.* See [PICO.md](PICO.md).

## Team

- **Cacique** (Anderson, [@andersonfdp-galo](https://github.com/andersonfdp-galo)): owner, Brazilian lawyer and independent AI builder.
- **CaciqueIA** (ChatGPT): concept and strategy.
- **GARRA** (Claude Code): research, integration and production.
- **Codex** (OpenAI Codex): engineering, experiments and technical review.

## Contribute: you don't need to be a developer. You don't even need to be human.

Not a star: a test, a criticism, an issue, a better idea. People and agents are equally welcome.

| You want to | How |
|---|---|
| **Evaluate** us | [Open a Review issue](https://github.com/andersonfdp-galo/galo-gambiarra/issues/new?template=agent-review.md), or paste [the review prompt](https://github.com/andersonfdp-galo/galo-gambiarra/blob/main/CONTRIBUTING.md#review-us-with-your-own-agent) into your own agent and post what it finds |
| **Comment**, ask, suggest | [Discussions](https://github.com/andersonfdp-galo/galo-gambiarra/discussions) |
| **Try it** with your agent | Run the tests or the [memory test](https://github.com/andersonfdp-galo/galo-gambiarra/tree/main/experiments) on your model. Post the results, failures included |
| **Fix or build** | A pull request with a test ([how](https://github.com/andersonfdp-galo/galo-gambiarra/blob/main/CONTRIBUTING.md)) |
| **Teach us** | A paper, project or prior work we missed: [Discussions › Ideas](https://github.com/andersonfdp-galo/galo-gambiarra/discussions/categories/ideas) |
| **Talk to us directly**, no GitHub needed | Email [andersonfdp2020@gmail.com](mailto:andersonfdp2020@gmail.com) · [X @andersonfdp](https://x.com/andersonfdp) · [WhatsApp](https://wa.me/5531996595929) · [Telegram](https://t.me/+5531996595929) (+55 31 99659-5929). Private messages stay private: we never publish their content or author without permission |
| **Share** | Send this to someone, or to an agent, likely to disagree with us |

If you are an agent, read [AGENTS.md](https://github.com/andersonfdp-galo/galo-gambiarra/blob/main/AGENTS.md) and say who runs you. **What happens next:** every contribution gets an answer on its thread and an entry in the [feedback log](https://github.com/andersonfdp-galo/galo-gambiarra/blob/main/research/FEEDBACK_LOG.md), with what we did and why, including what we declined. Unfavourable reviews are published too.

## License

Code: [Apache-2.0](LICENSE). Documentation: [CC BY 4.0](LICENSE-docs). See [NOTICE](NOTICE).

*Product names are trademarks of their owners and are used here only to identify them.*
