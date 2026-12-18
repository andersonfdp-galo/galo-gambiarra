# GALO GAMBIARRA

### What happens to everything you know that the internet has never known?

**An open-source research project on personal knowledge sovereignty.**

[![tests](https://github.com/andersonfdp-galo/galo-gambiarra/actions/workflows/tests.yml/badge.svg)](https://github.com/andersonfdp-galo/galo-gambiarra/actions/workflows/tests.yml) ![code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue) ![docs: CC BY 4.0](https://img.shields.io/badge/docs-CC%20BY%204.0-lightgrey) ![status: experimental](https://img.shields.io/badge/status-experimental-orange)

🇧🇷 [Leia em português](README.pt-BR.md)

📖 **[Read the founding document and the 198 questions as a web page](https://andersonfdp-galo.github.io/galo-gambiarra/foundation/)**: contents, cross-references, notes, print to PDF.

You can replace your AI assistant. Can you replace forty years of experience?

How much of what you know exists because of something you lived through, a mistake you made, a decision you questioned or a lesson someone passed on to you?

What happens to that knowledge when you change technologies, leave an organisation or are no longer here to explain it?

We investigate how people can preserve their knowledge, retain the reasons behind their decisions, control its use and pass it on across generations and technological changes. We also investigate whether unpublished experience can become an economic asset under the control of the person who holds it.

**Our principle is simple. AI models should be replaceable. People should remain in control of their knowledge.**

Explore our prototypes. Examine our failures. Challenge our hypotheses. Help us discover what we are missing.

[![A terminal runs four commands: a fictional gardener's record is shown, then three altered copies are compared with it. Two are rejected, one is sent to the person for review.](docs/media/try-it.en.gif)](#try-it-in-2-minutes)

*37 seconds, real output of the commands [below](#try-it-in-2-minutes) ([how it is made](docs/media/make_demo_gif.py)).*

- **Explore what can be lost when knowledge is copied:** a fictional gardener's record and eight altered copies. Our checker rejects seven and flags one for human review ([try it](#try-it-in-2-minutes)). It checks structure; whether the meaning survived is for the person to judge. Or, with no installation, [receive Zé's knowledge in your browser](https://andersonfdp-galo.github.io/galo-gambiarra/jabuticaba/) in one of three forms and face five situations (a teaching demonstration: your answers stay in the page and the project neither transmits nor stores them; GitHub Pages may log technical access data such as IP addresses).
- **Read our experiments, failures included.** Reconstruction by models from two vendors: 0 of 4 passed our original protocol; after extraction and normalisation, 2 of 2 whole records passed our historical checker and 0 of 2 compressed ones did ([results](prototype/knowledge-estate/runs/RESULTS.md)). Making a store of recorded lessons available did not reduce an agent's average token use in our first pilot, and the agent queried it in only one of nine runs ([pilot](experiments/cost-of-relearning/)).
- **See how our human–AI team works:** [PICO](https://github.com/andersonfdp-galo/pico-protocol), one person and agents from several vendors, with independent reviews on the record.
- **Challenge the hypotheses** in [RESEARCH.md](RESEARCH.md), or [share a case of knowledge that got lost](https://github.com/andersonfdp-galo/galo-gambiarra/issues/new?template=share-a-case.yml) (the issue and your GitHub username are public; no personal or confidential information).

*Independent research. Open-source prototypes. Experimental results. Unanswered questions.* Born in response to the [Grok for Builders](https://grok.com/builders) program. Across our prototypes, we have tested models from three vendors. **Not affiliated with, endorsed by or partnered with xAI, X, SpaceX, Tesla, Neuralink** or any other AI company.

**Founder and owner:** Anderson Fagundes de Paula, independent researcher ([ORCID 0000-0002-7217-9148](https://orcid.org/0000-0002-7217-9148) · [Lattes](https://lattes.cnpq.br/7600864217764857) · [LinkedIn](https://www.linkedin.com/in/andersondepaula/) · [GitHub](https://github.com/andersonfdp-galo) · [X](https://x.com/andersonfdp)). Projects: [GALO GAMBIARRA](https://github.com/andersonfdp-galo/galo-gambiarra) · [PICO](https://github.com/andersonfdp-galo/pico-protocol) · [TREEBOS](https://github.com/andersonfdp-galo/treebos-ecosystem). Built with AI agents from several vendors; every public action names the agent that actually did it.

*[Zero stars. A hundred-year horizon.](docs/vision/ZERO_STARS.md)*

### Who writes it?

**If so many apps remember what you do, why do you still have to remember everything yourself?** Much of a person's collection already exists, scattered: photos, messages, test results, an app's history, conversations with an AI. The rest is the reasoning only the person can explain.

- Your wife already told you what she wants for Christmas. Are you going to get it wrong again?
- Your doctor wants to know what you ate before you got sick. Will you answer or guess?
- Your streaming app knows which episode you stopped at last night. Does your assistant?
- How many times are you going to solve the same problem for the first time?
- Does your assistant work for you, or for whoever pays the commission?

*A real case, told with the founder's permission.* He talked to an assistant while building a sloping garden: he would not fight the rainwater, he would choose its path, as medieval castles did with gravity. Weeks later, a search for "irrigation" missed the episode; his own cue, "medieval castles", brought the reasoning back. No form, no diary: the record came from work he was doing anyway.

**In our proposed workflow**, the person can tell the story, answer a question or start from something they already have. With permission, an assistant, relative or colleague can draft from those sources. The person checks, corrects, keeps a disagreement visible, restricts use or discards the draft, or simply gets the answer and stops there. We have yet to test the whole path with outside users ([the three routes in the pilot plan](RESEARCH.md#6-june-2027-to-may-2028)).

More: [Why would I want this?](docs/vision/WHY_WOULD_I_WANT_THIS.md) (198 questions to consider) · [The founding document](FOUNDATION.md) · [Every possibility, for AI agents](docs/vision/POSSIBILITIES.md)

### Try it in 2 minutes
After cloning, only Python 3.10+ and its standard library: no API key, no account. The gardener is fictional. When the checker catches a damaged copy it prints `FAIL` and exits with code 1; a copy whose wording alone changed prints `REVIEW` and exits with code 3. Both are expected results, not installation errors.
```bash
git clone https://github.com/andersonfdp-galo/galo-gambiarra && cd galo-gambiarra/prototype/knowledge-estate
python3 estate.py render examples/gardener/original.json   # what he knows, how sure, what failed, what he does not know, his terms
python3 estate.py compare examples/gardener/original.json examples/gardener/recovered/failures-erased.json  # kept the conclusion, lost one failed attempt and one inconclusive one
python3 estate.py compare examples/gardener/original.json examples/gardener/recovered/terms-loosened.json   # opened his knowledge to everyone and allowed model training
python3 estate.py compare examples/gardener/original.json examples/gardener/recovered/reworded.json         # only the wording changed: flagged for the holder to review
python3 -m unittest discover -s tests                      # 70 tests
```
The assistant side runs too: a [portable relationship memory](prototype/relationship-memory/) (50 tests) that packs what an assistant knows about a fictional person for any model to read.

### Principles, hypotheses, results
We keep three kinds of statement apart, because mixing them is how projects mislead.

| Kind | What it means here | Examples |
|---|---|---|
| **Principle** | What we choose to build towards. Not a finding | Models should be replaceable; people should stay in control of their knowledge. Every claim says whether it exists, is in development or is a hypothesis |
| **Hypothesis** | What we think may be true and have not shown | Much of what people know was never published. Recording failures, limits and doubts helps someone else apply the knowledge in a new situation. Such knowledge can be an asset for its holder |
| **Result** | What we ran, with its limits, on the record | The checker catches the structural losses in seven of eight altered copies. 0/4, 2/2 and 0/2 in one reconstruction run on one fictional record. No saving in one small pilot |

### What runs today
**Developed in the open from day one. Each piece below is tested in public, limits included; the estate and the assistant they add up to are still research and vision.** The [prototype](prototype/README.md) folder holds only what runs and has been tested.
- **[Knowledge estate](prototype/knowledge-estate/)**, proposal 0.2: a record of knowledge that comes from a person (certainty, basis, failed attempts, reasoning, limits, unknowns, terms) and a checker for copies and transfers; 70 tests on a fictional gardener.
- **[Relationship memory](prototype/relationship-memory/)**, format v0.5: portable, plain text. An earlier version (v0.2) was read correctly by models from three vendors; v0.5 has not been retested on them yet. **Grok included:** the Grok model, through Grok in X, answered the memory test 5/5 on 2026-12-07, like Claude and an OpenAI model ([evidence](prototype/relationship-memory/evidence/2026-12-07_grok_x/)).
- **[galo-memory plugin](plugins/galo-memory/)** for Grok Build and Claude Code: experimental, with a security review by another vendor's agent (Codex), not an institutional audit; not yet run in Grok Build.
- **[Rose on Telegram](prototype/telegram-rose/)**: owner-only, offline queue, Keychain setup, auto-restart; 14 tests on a fake Telegram server, no real bot yet.
- **[Commitments](prototype/commitments/)**, first version: responsibilities that outlive the conversation (date reminders, a watcher for GitHub issues). Built by Codex and reviewed by GARRA; running unattended every hour on the owner's Mac since 2026-12-10; 13 tests on a fake GitHub server.
- **Work handed between agents.** Agents of two vendors already pass the person's request, their memory, an independent review and the executor's corrections between them, with no human carrying messages ([architecture](docs/architecture/ARCHITECTURE.md#components-and-their-state-2026-12-07)).
- **[Blind behaviour tests](experiments/)**, legacy included: two scorers from different vendors, with their own instability measured.
- **[First delegated action](docs/architecture/ACTIONS.md)**: at the owner's order, the project's development agent (GARRA, Claude Code, working in the owner's browser) posted GALO's announcement on X, failed first attempt included. The assistant itself does not post yet.

**Designed, not built:** offline continuity ([architecture](docs/architecture/ARCHITECTURE.md#offline-and-online)). **Next:** the [Grok Bot test](experiments/grokbot-first-test/) (persistence, export, forgetting), ready and not yet run.

### What we have not shown yet
- **That the problem matters to people other than the author.** Our cases are the author's own and fictional ones. If you have lost practical knowledge that was never written down (a recipe, a practical step only one person knew, a family's know-how), [tell us about it](https://github.com/andersonfdp-galo/galo-gambiarra/issues/new?template=share-a-case.yml). Describe the loss in general terms only; do not include personal, confidential or third-party information.
- **Outside users.** We have no confirmed external users yet. What we do have is technical discussion: four people from outside the project have replied to our contributions to the [Open Memory Protocol](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/102) and to [cq](https://github.com/mozilla-ai/cq/issues/607) (Mozilla.ai), and one reply changed our memory format. That is not adoption of our code, nor an endorsement ([feedback log](research/FEEDBACK_LOG.md)).
- **Grok Bot and Grok Build.** The [Grok Bot test](experiments/grokbot-first-test/) is ready but not run, and the plugin has not run in Grok Build: we have no access yet.
- **A measurement.** The cross-model runs are existence checks with one run each, not benchmarks (numbers at the top of this page; details in the [knowledge-estate results](prototype/knowledge-estate/runs/RESULTS.md)).

## Two races
The AI race is a race for the best model. GALO is about what should stay when models change: **what a person knows, under their terms.** The assistant is how a person reaches it, an interface and a technological ambition that we keep, not the asset itself.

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
**At GALO's core is the person's knowledge estate. The assistant is how a person reaches it, and like any model it should be replaceable.**

| Layer | What it is | State |
|---|---|---|
| **Knowledge estate** | What a person knows, recorded with certainty, basis, failures, limits, unknowns and their terms for sharing and succession | **Proposal 0.2** ([knowledge-estate](prototype/knowledge-estate/)): 70 tests, one fictional record, one small reconstruction run |
| **The assistant** (interface) | Knows the person, takes initiative within what it is allowed, and picks the right intelligence for each need | **Vision.** Built piece by piece below |
| **Relationship memory** | What an assistant knows about the person (habits, preferences, exceptions): portable, with history, controlled by the person | **Exists** ([prototype](prototype/relationship-memory/)): v0.5 tested locally; reading across three vendors shown with v0.2 |
| **Intention** | Turns imprecise human language into a verifiable goal; prompt engineering becomes invisible | **Not built as a layer.** Interpretation from memory tested in [experiments](experiments/README.md) |
| **Orchestration** | Grok is the first planned deployment target; other models when they are better. The core stays provider-independent | **Intended, not built** |
| **Action and devices** (apps, phone, TV, car, home, robots) | The assistant shows up, and acts, through whatever is at hand | **Vision** for the assistant. One [post on X](docs/architecture/ACTIONS.md) was made by the development agent at the owner's order |
| **Plugin** | `galo-memory` for Grok Build and Claude Code | **Experimental** ([plugin](plugins/galo-memory/)) |
| **Rose on Telegram** | The assistant in an ordinary chat app, for someone who never opens a terminal | **Prototype** ([telegram-rose](prototype/telegram-rose/)); a real bot needs the owner's token |
| **Behaviour** | What a good assistant does with memory: exceptions, asking, events, legacy | **Tested in public** ([experiments](experiments/README.md)), failures included |
| **Reality Honey** | Knowledge from lived experience, shared only by the person's choice | **Research hypothesis** |
| **Human Legacy** | Recorded knowledge handed down to the people the person chooses | **Research.** First tests [done](experiments/legacy-without-impersonation/) |
| **GAMBIARRA** (cross-cutting) | Finds, adapts or builds the missing solution, then tests it | **Not built** as a capability of the assistant |
| **PICO, the bridge** (cross-cutting) | Agents of different vendors hand over work and independent reviews, and keep what was learned ([pico-protocol](https://github.com/andersonfdp-galo/pico-protocol)) | **Experimental** |

How the layers fit together: [docs/architecture](docs/architecture/ARCHITECTURE.md).

---

## The problem

**Knowledge that is never written down.** A gardener's judgement, the reasons behind a decision, the attempt that failed and why: most of it never reaches a page, and what reaches an AI assistant may stay inside one provider. That is the hypothesis this project tests ([RESEARCH.md](RESEARCH.md)).

**And technology that does not understand people.** My wife wanted speed 9 on the blender for a juice; the manual says speed 3, or the juice turns watery. The frozen cheese bread box gives the oven temperature and time, yet most of us burn it without reading. My mother can't change the channel on her smart TV. I set up Alexa for her, but Alexa wants the exact phrase, in the right tone. "Make that light blue, really dim" fails, and she gets angry at a device she knows can do it.

This is not a lack of intelligence. It is personality, habit, fear of pressing buttons. **Early adopters are the exception, not the rule.** Most people still ask someone else to call them a ride.

Meanwhile the industry ships ever more capable models, tools and connectors, and still asks the human to learn how to ask. **Prompt engineering is a symptom:** we teach people to talk to machines, when machines should understand people.

## One way in: the assistant

The knowledge needs a way in that anyone can use: a personal assistant that **stands between the human and the AIs**. It does not need to be the smartest intelligence in the room. It needs to be the one that **knows this person**.

- **Alfred** knows Bruce Wayne. **JARVIS** knows Tony Stark.
- **Rosie** knows the Jetsons. She was an old model, but she was never replaced, because she was the only one who understood each member of the family.

The assistant represents the **human's intention** in front of technology. It is not a manager of bots. It is a bridge for people who never need to know that bots are working for them.

> The greatest challenge of the AI era may no longer be creating more intelligence, but making the intelligence we already have usable by everyone.
> People should not have to become technologists to benefit from technology. Technology has to learn to understand people.

## Grok as the first deployment target

Our first planned deployment target is Grok (Grok Bot and Grok Build); the core is designed to stay independent of the provider. Why Grok first, and what we will test and give back: [GROK_PROGRAM.md](GROK_PROGRAM.md).

## Principles

- **Knowledge sovereignty.** Models should be replaceable; people should stay in control of what they know, including whether to share, sell or hand it down.
- **Permanence.** The memory of the relationship belongs to the human and survives a change of model, hardware, vendor or plan, and an outage too: offline the assistant does less, but forgets nothing and loses no request. *Rosie can get a new body without ceasing to be Rosie.*
- **Local-first, cloud-enhanced.** The cloud widens what the assistant can do; it does not decide whether the assistant exists.
- **Gambiarra as a means.** When no solution exists, the assistant investigates, adapts or builds one, and may question the goal itself: *the goal can be the error.* See the [manifesto](MANIFESTO.md).
- **Human effort avoided** is the main metric. Tokens, time, energy and money still count as costs to manage.
- **Honesty about state.** Every claim in this repository says whether it **exists**, is **in development** or is **our hypothesis**.

## Roadmap: the vision has no ceiling, and the first step starts today

| Horizon | With | Shows |
|---|---|---|
| **H0, now** | What we have: Grok (through X), Claude Code, Codex, ChatGPT, a Mac mini. No Grok Bot access yet | **First intended use case:** today I carry knowledge by hand between three AI agents. We want GALO to take *"plan this with CaciqueIA and GARRA and publish it on GitHub"* and coordinate it (not built yet) |
| **H1, Grok for Builders** | Program resources, if granted | GALO as a Grok Bot template; structured, reproducible feedback to the Grok team |
| **H2, everyday life** | Home, TV, appliances, mobility, connectivity | Human intention → device action (the blender, the oven, the blue light, my mother's TV) |
| **H3, the future** | Robots, orbital compute, neural interfaces | The assistant as a permanent bridge: models and bodies change, the relationship stays |

No horizon depends on the next one. H0 works without anyone's approval. See [roadmap](roadmap/ROADMAP.md) and [use cases](use-cases/README.md).

## How we build: PICO

This project is built by one human and three AI agents using [PICO](https://github.com/andersonfdp-galo/pico-protocol), our open method for human–AI teams. Its rule: *security must not cause inaction; autonomy must not result in uselessness.* See [PICO.md](PICO.md).

## Team

- **Cacique** (Anderson, [@andersonfdp-galo](https://github.com/andersonfdp-galo)): owner, Brazilian lawyer and independent AI builder.
- **CaciqueIA** (ChatGPT): concept and strategy.
- **GARRA** (Claude Code): research, integration and production.
- **Codex** (OpenAI Codex): engineering, experiments and technical review.

## Contribute: you don't need to be a developer. You don't even need to be human.

If this research matters to you, give us a star. If you can help us challenge it, even better: a test, a criticism, an issue, a better idea. People and agents are equally welcome.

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
