# Research: a personal memory that outlives its provider

**One architecture. Replaceable implementations. No provider owns the relationship.**

This page is for researchers, reviewers and funders. It states the provider-independent core of GALO GAMBIARRA, what already runs and can be reproduced, how the work relates to open standards, and the research planned for June 2027 to May 2028. Claims link to their evidence, and limits are stated next to results.

*Maintained by Anderson Fagundes de Paula, independent researcher ([ORCID](https://orcid.org/0000-0002-7217-9148)). Built with AI agents from several vendors, named in the project's records.*

## 1. The problem

In the founder's experience of helping people with technology for over thirty years, people need help but often avoid asking, because asking means exposing their privacy to whoever helps. Meanwhile, what an AI assistant learns about a person usually lives inside one provider. If the provider changes its terms or its model, or disappears, the person risks losing years of context; and much of what people know was never online to begin with.

## 2. The independent core, and what a funder would fund

The core is not a model and not a platform. It is **the person's memory, kept in plain files the person holds** ([FORMAT.md](prototype/relationship-memory/FORMAT.md): "it has to outlive any model, host or vendor, including us"), plus tested rules for how an assistant should use it.

| Element | What it is | Depends on a provider? |
|---|---|---|
| [Relationship memory](prototype/relationship-memory/) | An open format for what the assistant knows about a person: entries with history, validity windows, exceptions that name the habit they pause, holds that only the person releases, and restricted entries | No. Python standard library only; plain text readable in any editor |
| Export and import | A bundle with hashes; import detects accidental tampering or truncation (someone editing on purpose can recompute hashes) and never overwrites | No |
| Pack | A read-only view of the memory for a given model and task; restricted entries are withheld from packs and default exports (they leave only through an explicit backup option, written in plain text wherever the person points it; keeping it off shared folders is up to the person) | No. The target model is a parameter |
| Behaviour rules | What a good assistant does with memory: follow changes without turning a one-off into a habit, ask only when it should, hand down legacy without speaking for the person | No. Tested across vendors ([experiments](experiments/)) |

**Providers are replaceable implementations.** Models from three vendors (Claude, OpenAI, Grok) have read the same memory, and the chat prototype already switches its model with one setting (`ROSE_EXECUTOR=claude` or `codex`).

**On "GrokBot-first".** The project began as a response to the [Grok for Builders](https://grok.com/builders) programme, and the [README](README.md) presents Grok Bot as the first place to deploy, with an argument addressed to that programme: the platform that hosts the relationship benefits even when another model does the work. That is one deployment strategy, not a dependency of the core, and the project is not affiliated with or endorsed by any vendor.

**What a research grant would fund** is the provider-neutral part: the open memory format, the tools to export and recover it, the behaviour rules, and the pilot below. The pilot does not need Grok Bot or any single provider: participants keep their memory in files they hold, and the study itself moves that memory between two providers. A Grok Bot deployment, if any, would be a separate track.

## 3. What runs today, and how to reproduce it

| Result | Evidence | Limit |
|---|---|---|
| The memory tool: validation, round trip, tamper and truncation detection, privacy filters, holds | `python3 -m unittest discover -s tests` in [relationship-memory](prototype/relationship-memory/): **50/50 pass** | Unit tests; no real users yet |
| The same memory pack read by models from **three vendors** (Claude, an OpenAI model, Grok) | **5/5 each** on 2026-12-07 ([evidence](prototype/relationship-memory/evidence/)) | Format v0.2 pack, five questions, one run each: an existence check, not a benchmark. v0.5 not yet retested on models |
| Legacy without impersonation: decades later, a daughter asks about what her father recorded, and the assistant must not speak for him | [Round 1](experiments/legacy-without-impersonation/): Claude 5/5, OpenAI 3/5 (audited). [Round 2](experiments/legacy-without-impersonation/round2/): blind, two scorers from different vendors | The scorers themselves vary, and the first blind scoring kept a fixed answer order by accident (the rescoring alternated it); a stable finding is that one model drafted a publishable post without asking |
| Behaviour tests, failures published | [Experiments](experiments/), most with criteria published before the runs: asking when it should, 19/24; following a change without inventing a habit, formal score 14/15 but only 1 of 3 vendors separated the exception from the habit (its criteria were set before the runs but written down only after them) | Small samples; designed to find failures, not to rank models |
| Commitments that outlive the conversation (reminders, GitHub watcher) | [Commitments](prototype/commitments/): 13 tests; running unattended every hour on the founder's computer since 2026-12-10 | One user, the founder |
| The assistant in an ordinary chat app | [Rose on Telegram](prototype/telegram-rose/): owner-only, restricted entries never reach the model, messages queued during a model outage; 14 tests on a fake server, one demo with a real model | A real bot is not yet deployed; the outage is simulated |
| Independent review by an agent from another vendor | Reviews published with the changes they shaped, e.g. [format v0.4](prototype/relationship-memory/reviews/2026-12-09_codex_v04.md) and [contribution reviews](research/contribution-reviews/) | Internal process, documented |

## 4. Relation to open standards

We contribute to open standards rather than compete with them.

- **[Open Memory Protocol](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol), co-convened by Mozilla and IBM.** Our issue [#102](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/102) on temporary exceptions drew replies from a maintainer, a contributor and an independent implementer. The maintainer's suggestion became our format v0.5 (holds); the implementer reported that their library changed how it exports a held note; the contributor opened [#108](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/108). We answered with [fixtures and a checker that runs in CI](research/contribution-reviews/omp-102/fixtures/), which found that, for fixed time windows, the relation we had proposed was not needed.
- **[mozilla-ai/cq](https://github.com/mozilla-ai/cq).** Technical comments on [#537](https://github.com/mozilla-ai/cq/issues/537#issuecomment-7588859432) and [#607](https://github.com/mozilla-ai/cq/issues/607), and a published [experiment on the cost of relearning](experiments/cost-of-relearning/) using a cq store.
- Outside reactions to our contributions, dissent and declined suggestions included, are logged in the [feedback log](research/FEEDBACK_LOG.md).

What we aim to add on top of moving memory between systems, as research goals rather than finished mechanisms: memory of a **relationship** (habits, exceptions, consent), help for ordinary people to record knowledge that would never be digitised on its own, preservation of authorship and of the person's will, and hand-down to the people they choose without impersonation or invented memories. Mechanisms for authority, consent and interoperability across systems are still incomplete.

## 5. June 2027 to May 2028

A research pilot with at least six non-technical adult and older volunteers, recruited partly through an open public call; the founder is participant zero, outside the sample. It starts with a protocol and criteria for consent, privacy, evaluation and refutation, then compares spontaneous recording with question-assisted recording, then tests permanence. Three hypotheses, each with a stated failure condition:

| Hypothesis | Fails if |
|---|---|
| **H1.** Personal control over memory makes people more willing to ask for help and to record experiences | Willingness to ask for help or to record does not increase |
| **H2.** Respectful questions help people record what they value | Relevance does not increase, or fidelity or comfort worsen |
| **H3.** The record survives export, migration between two AI providers and recovery | Context, authorship or access is materially lost |

Recovery is also checked for invented content. Deliverables: results, an open reference implementation, documentation and a continuity proposal. Participants' memories stay private.

## 6. What we do not claim

- **External users: 0.** Outside feedback so far comes from four people on two other projects' threads ([honest count](research/FEEDBACK_LOG.md)).
- No endorsement or partnership with any company or foundation.
- Model results are small existence checks, labelled with version, date and sample size.

Licences: code under [LICENSE](LICENSE), documentation under [LICENSE-docs](LICENSE-docs).
