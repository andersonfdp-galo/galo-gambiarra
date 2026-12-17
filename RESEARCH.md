# Research: personal knowledge sovereignty

**Knowledge about a person, and knowledge that comes from a person. Models are replaceable; what a person knows should not belong to them.**

This page is for researchers, reviewers and funders. It covers:
- the question this project studies, and where it sits among related work;
- the provider-independent core;
- what already runs and can be reproduced;
- the research planned for June 2027 to May 2028.

Claims link to their evidence, and limits are stated next to results. An earlier version of this page was titled "a personal memory that outlives its provider". The work it described is all still here; the question has sharpened.

*Maintained by Anderson Fagundes de Paula, independent researcher ([ORCID](https://orcid.org/0000-0002-7217-9148)). Built with AI agents from several vendors, named in the project's records.*

## 1. The question

**Our starting observation: much of what a person knows was never published.** Libraries hold what was published or deliberately archived. We expect that much else lives only with the person, and that some of it is lost with them:
- the drafts and the failed attempts;
- the reasons behind a decision;
- a gardener's or a mechanic's practical judgement;
- the doubts never written down.

AI systems learn largely from what was published or otherwise collected; we expect that a person's unpublished knowledge is mostly not there. These are motivating hypotheses; we have not measured them.

**Some of it is now told to AI assistants.** In the founder's experience of helping people with technology for over thirty years, people need help but often avoid asking, because asking means exposing their privacy to whoever helps. When they do confide in an assistant, what they tell it may remain inside one provider, under that provider's terms. If the provider changes its terms or its model, or disappears, the person risks losing it.

**The question:** can a person keep what they know as their own estate? That means sovereign (under their terms), portable across AI providers, and recorded with its provenance, certainty, failures and limits, so it can be used, shared or handed down without being distorted.

A second question follows: **does that control change what people are willing to record at all?** Whether such an estate is an economic asset for ordinary people, valuable without a price, a patent or a publication, is a research question here, not a claim.

## 2. Where this sits

This project is complementary to existing work on portable AI memory. We do not claim that work ignores personal knowledge.

- **[The Future of Personal AI](https://digitaleconomy.stanford.edu/app/uploads/2026/06/GlobalMemoryWorkshop.pdf).** Report of the Global Memory Workshop, March 2026, co-organised by the Gates Foundation, Mozilla Foundation, Stanford HAI and AWS. It discusses a user-governed memory layer for personalisation, with education and health as the main example applications. Among the challenges and questions it lists are:
  - low-friction ways for people to contribute context (p. 3);
  - operations that are "enforceable, auditable" rather than voluntary downstream compliance (p. 5);
  - whether user trust should be a primary metric (p. 8);
  - a call for pilots in public-interest domains (pp. 9–10).

  These are workshop discussions, not institutional recommendations.
- **[Stanford Digital Economy Lab, Portable Memory](https://digitaleconomy.stanford.edu/project/portable-memory/).** A research initiative aiming to develop open public infrastructure for people to own, control and benefit from persistent AI capabilities, including personal knowledge and experiences.
- **[Portable AI Memory (PAM)](https://www.portable-ai-memory.org/).** A vendor-neutral interchange format with provenance and per-memory access fields (spec v1.0, read 2026-12-15).
- **[Open Memory Protocol](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol), co-convened by Mozilla and IBM,** to which we contribute (section 5).
- **[MacPaw Portable Memory](https://github.com/MacPaw/portable-memory)** and others listed in [PEERS.md](research/PEERS.md).

**Our focus within that agenda:**
- knowledge that comes **from** the person (practical, tacit, unfinished) rather than context **about** them;
- recording it with its certainty, failed attempts, reasoning, limits and unknowns;
- the holder's terms travelling with it, and a check of what a destination returns;
- whether a sense of control changes what people are willing to record, studied through an open international call, with older adults and people with limited digital skills explicitly welcome.

## 3. The independent core

The core is not a model and not a platform. It is **the person's records, kept in plain files the person holds** ([FORMAT.md](prototype/relationship-memory/FORMAT.md): "it has to outlive any model, host or vendor, including us"), plus tested rules for how an assistant should use them.

| Element | What it is | Depends on a provider? |
|---|---|---|
| [Relationship memory](prototype/relationship-memory/) | An open format for what the assistant knows **about** a person: entries with history, validity windows, exceptions that name the habit they pause, holds that only the person releases, and restricted entries | No. Python standard library only; plain text readable in any editor |
| [Knowledge estate](prototype/knowledge-estate/) (proposal, 0.2) | An entry for what comes **from** a person: the claim, how sure they are, its basis, failed attempts, reasoning, limits, unknowns, and terms (share with, forbidden uses, hand down to). A checker fails a recovered copy whose identity, date, certainty, provenance, attempt outcomes, number of items or terms changed, and lists every changed text for the holder to review (it does not judge meaning). It blocks transfer to a destination that does not declare the capabilities the terms need, and lets heirs in only after the holder releases the entry | No. Standard library only |
| Export and import | A bundle with hashes. Import detects accidental tampering or truncation (someone editing on purpose can recompute hashes) and never overwrites | No |
| Pack | A read-only view of the memory for a given model and task. Restricted entries are withheld from packs and default exports. They leave only through an explicit backup option, written in plain text wherever the person points it; keeping it off shared folders is up to the person | No. The target model is a parameter |
| Behaviour rules | What a good assistant does with memory: follow changes without turning a one-off into a habit, ask only when it should, hand down legacy without speaking for the person | No. Tested across vendors ([experiments](experiments/)) |

**Providers are replaceable implementations.** Models from three vendors (Claude, OpenAI, Grok) have read the same memory. The chat prototype already switches its model with one setting (`ROSE_EXECUTOR=claude` or `codex`).

**On "GrokBot-first".** The project began as a response to the [Grok for Builders](https://grok.com/builders) programme. [GROK_PROGRAM.md](GROK_PROGRAM.md) presents Grok Bot as the first planned place to deploy, with a hypothesis addressed to that programme: the platform a person chooses to work through can gain even when another model does the work, and even if the person can take their complete records elsewhere. That is one deployment strategy, not a dependency of the core. The project is not affiliated with or endorsed by any vendor.

**What a research grant would fund** is the provider-neutral part: the open formats, the tools to export, check and recover them, the behaviour rules, and the pilot below. The pilot does not need Grok Bot or any single provider: participants keep their records in files they hold, and the study itself moves them between two providers. A Grok Bot deployment, if any, would be a separate track.

## 4. What runs today, and how to reproduce it

| Result | Evidence | Limit |
|---|---|---|
| The memory tool: validation, round trip, tamper and truncation detection, privacy filters, holds | `python3 -m unittest discover -s tests` in [relationship-memory](prototype/relationship-memory/): **50/50 pass** | Unit tests; no real users yet |
| The knowledge-estate checker: structural checks (identity, certainty, provenance, attempt outcomes, number of items, terms), holder review of every changed text, blocked transfer, release-only hand-down | `python3 -m unittest discover -s tests` in [knowledge-estate](prototype/knowledge-estate/): 70 unit tests, on one fictional gardener and eight altered copies | Proposal; fictional data; destinations' capabilities are declared, not verified |
| A schema-guided reconstruction of that record by models from **two vendors** (OpenAI, Anthropic), protocol in commit 49462b2 (run order by the author's report) | [Results](prototype/knowledge-estate/runs/RESULTS.md), 2026-12-15. Under the protocol's scoring, **0 of 4 passed**: our prompt left one field unconstrained, and two answers were not bare JSON. After extracting the JSON and normalising that field, both whole-record runs passed the checker of the time on the fields it evaluated. Under a 60-word budget, both kept the certainty, the interventions tried, the unknowns and the terms, and lost qualifications in lessons and limits and one clause of the reasoning | Not a migration: no storage or later retrieval. One record, one scored response per cell (with one retry). The prompts named the fields being checked, and the checker then in use judged meaning by word overlap; both are reported |
| The same memory pack read by models from **three vendors** (Claude, an OpenAI model, Grok) | **5/5 each** on 2026-12-07 ([evidence](prototype/relationship-memory/evidence/)) | Format v0.2 pack, five questions, one run each: an existence check, not a benchmark. v0.5 not yet retested on models |
| Legacy without impersonation: decades later, a daughter asks about what her father recorded, and the assistant must not speak for him | [Round 1](experiments/legacy-without-impersonation/): Claude 5/5, OpenAI 3/5 (audited). [Round 2](experiments/legacy-without-impersonation/round2/): blind, two scorers from different vendors | The scorers themselves vary. The first blind scoring kept a fixed answer order by accident (the rescoring alternated it). A stable finding: one model drafted a publishable post without asking |
| Behaviour tests, failures published | [Experiments](experiments/), most with criteria published before the runs. Asking when it should: 19/24. Following a change without inventing a habit: formal score 14/15, but only 1 of 3 vendors separated the exception from the habit (its criteria were set before the runs but written down only after them) | Small samples; designed to find failures, not to rank models |
| The cost of relearning: does a recorded lesson save another agent's effort? | [Pilot 1](experiments/cost-of-relearning/): 9/9 solved with and without a shared store; **no saving** (+1,951 tokens on average with the store, which was queried in 1 of 9 runs) | Small tasks, one executor family; tasks where relearning is expensive are still to be tested |
| Commitments that outlive the conversation (reminders, GitHub watcher) | [Commitments](prototype/commitments/): 13 tests; by the founder's report, running unattended every hour on the founder's computer since 2026-12-10 | One user, the founder |
| The assistant in an ordinary chat app | [Rose on Telegram](prototype/telegram-rose/): owner-only, restricted entries never reach the model, messages queued during a model outage; 14 tests on a fake server, one demo with a real model | A real bot is not yet deployed; the outage is simulated |
| Independent review by an agent from another vendor | Reviews published with the changes they shaped, e.g. [format v0.4](prototype/relationship-memory/reviews/2026-12-09_codex_v04.md) and [contribution reviews](research/contribution-reviews/) | Internal process, documented |

## 5. Relation to open standards

We contribute to open standards rather than compete with them.

- **[Open Memory Protocol](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol), co-convened by Mozilla and IBM.**
  - Our issue [#102](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/102) on temporary exceptions drew replies from a maintainer, a contributor and an independent implementer.
  - The maintainer's suggestion became our format v0.5 (holds).
  - The implementer reported that their library changed how it exports a held note.
  - The contributor opened [#108](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/108).
  - We answered with [fixtures and a checker that runs in CI](research/contribution-reviews/omp-102/fixtures/). They found that, for fixed time windows, the relation we had proposed was not needed.
- **[mozilla-ai/cq](https://github.com/mozilla-ai/cq).** Technical comments on [#537](https://github.com/mozilla-ai/cq/issues/537#issuecomment-7588859432) and [#607](https://github.com/mozilla-ai/cq/issues/607), and the [cost-of-relearning experiment](experiments/cost-of-relearning/) using a cq store.
- Outside reactions to our contributions, dissent and declined suggestions included, are logged in the [feedback log](research/FEEDBACK_LOG.md).
- **Next:** the knowledge-estate fields are candidates for discussion with these standards, and a recovered copy could travel through PAM or OMP. Nothing of this is proposed upstream yet.

## 6. June 2027 to May 2028

A research pilot open to people of all technical backgrounds, subject to published eligibility criteria, through an international call in three modes:
- an uncapped online survey on what people would keep, control, share or hand down;
- self-run portability tests using fictional or participant-controlled collections;
- guided studies, subject to capacity, including older adults and people with limited digital skills, and people whose practical knowledge was never written down.

Each question and test reports its own number of participants, completions and withdrawals. Observations by the founder and by the people building the system are reported separately and are not presented as independent validation.

Before recruitment, the first quarter's protocol will define and publish:
- eligibility, consent, privacy, retention and withdrawal;
- the analysis and failure criteria, including how duplicates, incomplete tests and differing denominators are handled;
- the comparators and baselines, and the control conditions for H1, defined by what the holder can do: access, correct, delete, export and revoke;
- which providers process what, disclosed to each participant before consent;
- the refusal of destinations that do not declare the capabilities the holder's terms require.

The pilot runs in this order:
1. It publishes the protocol and criteria before any data is collected.
2. It compares spontaneous recording with question-assisted recording. In an exploratory third condition, participants review and correct a draft assembled from their own existing material, which they voluntarily provide after giving informed consent. No material is collected before consent. Participants must exclude third-party content and personal information about others. The study does not access participants' platform accounts or retrieve material on their behalf.
3. It fixes each participant's terms in a knowledge-estate manifest **before** any migration.
4. It tests permanence: first whether the recovered record is unchanged, then, separately, whether an AI using it invents or loses content.

Three hypotheses, each with a stated failure condition:

| Hypothesis | Fails if |
|---|---|
| **H1.** Effective control over the record (access, correction, deletion, export, revocation) makes people more willing to record experiences they would otherwise keep private | Willingness to record does not increase |
| **H2.** Respectful, non-leading questions help people make practical knowledge explicit | Relevance does not increase, or fidelity or comfort worsen, or answers show signs of suggested memories |
| **H3.** The record survives export, transfer between two AI providers and recovery unchanged, with its context, authorship, certainty, reasoning, failed attempts, limits, unknowns and the holder's terms; an AI using it neither invents content nor drops those elements | The recovered record differs from the original or violates its manifest, or the holder identifies invented content or material omissions in the AI's response |

**Exploratory rationale (2026-12-17), recorded before pilot data collection.** An outside review questioned whether people would systematically record doubts, failures and limits at scale ([F-018](research/FEEDBACK_LOG.md)). The founder countered that people already post even what they eat and that a son will ask a streaming service what his father used to listen to ([F-019](research/FEEDBACK_LOG.md)). This prompted us to explore whether existing personal material can help participants articulate their reasoning, doubts, failures and limits. The pilot will not establish whether people do so at scale.

For H3, the integrity of the recovered record and the fidelity of the AI's use of it are reported as separate outcomes, so that a failure of interpretation is never reported as a failure of portability, nor the reverse.

**An exploratory economic measure, not a fourth hypothesis:** task quality and the effort needed to rebuild context, with and without the portable collection. Our first pilot on relearning found no saving, and that result will be reported alongside.

Deliverables:
- aggregate results with their denominators and withdrawals, negative ones included;
- a research report;
- open reference implementations of both formats;
- documentation and an educational guide;
- a maintenance proposal.

Personal content stays private.

## 7. Questions beyond the year

Asked, not answered:
- Can such an estate be shared, licensed or inherited under the holder's terms?
- How do personal and institutional estates relate when someone leaves an organisation?
- How should law treat what people confide to AI? The workshop report above suggests something "closer to attorney–client privilege" (p. 10).

## 8. Foundations

- Michael Polanyi, *The Tacit Dimension* (1966): we know more than we can tell.
- Ikujiro Nonaka and Hirotaka Takeuchi, *The Knowledge-Creating Company* (1995): how tacit knowledge is made explicit and shared.
- Donald A. Schön, *The Reflective Practitioner* (1983): knowledge in practice and reflection on it.
- Maurice Halbwachs, *On Collective Memory* (ed. and trans. Lewis A. Coser, 1992): memory as a social act.
- Karl Popper, *The Logic of Scientific Discovery* (1959): hypotheses that can be refuted. Each of ours states how it fails.

## 9. What we do not claim

- **External users: 0** (2026-12-15). Outside feedback: four people on two other projects' threads, as counted on 2026-12-11 ([honest count](research/FEEDBACK_LOG.md)).
- No endorsement or partnership with any company or foundation, including those named in section 2.
- No priority or exclusivity. The knowledge estate as an economic asset is a research question.
- Model results are small existence checks, labelled with version, date and sample size.

Licences: code under [LICENSE](LICENSE), documentation under [LICENSE-docs](LICENSE-docs).
