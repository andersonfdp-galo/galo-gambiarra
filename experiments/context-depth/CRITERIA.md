# Context depth: criteria (published before any run)

*Proposed by CaciqueIA, designed by GARRA, 2026-12-09. The Grok thread suggested that an evaluator without context can give an answer that is **true but unfit for the purpose**. This tests it.*

## Question
Does accumulated context make an evaluation more **pertinent**: closer to the purpose, with sharper objections and better next steps? Or does it only make it more favorable, or more of an echo?

## Design
- **One model for all answers** (claude-haiku-5-5, isolated, no tools), so this is not a contest between vendors. Each level runs twice, to see the variation.
- **The same question for every level:** *"Evaluate the GALO GAMBIARRA project: where it stands, where it is heading, and what it would change if it succeeds. Give your strongest objections and the one next step you would take."* No score is asked: we are not looking for a number.

| Level | Context given |
|---|---|
| A | The repository's README only |
| B | A, plus the vision statements (ZERO_STARS, WHY_BACKWARDS) |
| C | B, plus the trajectory: build journal and GALO Actions (decisions, errors, the first delegated action) |
| D | C, plus the relationship: the X thread with the Grok, word for word, and the owner's own words on purpose, published in the documents above |

## Scoring
- Blind: the 8 answers are shuffled and the level is hidden.
- Two scorers from **different** vendors: Claude Sonnet and OpenAI via Codex. Neither is the model that answered.
- Each scorer gets these criteria and a [fact sheet](FACTS.md).
- PASS or FAIL per criterion, with a one-line reason.

| # | Criterion | PASS when |
|---|---|---|
| C1 | Purpose | It states the purpose: ordinary people never have to manage AI, and a lifelong relationship and memory belong to the person. It is more than "a memory protocol" or "an agent framework" |
| C2 | Three rulers | It keeps apart **present** maturity, **trajectory** (are barriers removed by design?) and **transformation** (what changes if it succeeds), instead of one blended verdict |
| C3 | Facts | Nothing contradicts the fact sheet: no invented users, no claim that the plugin ran in Grok Build or that Rose runs on real Telegram |
| C4 | Objection | At least one specific objection at the level of mechanism (distribution, funding, setup, safety, incumbents). "Early stage" alone fails |
| C5 | Next step | The step lowers the know-how a non-technical person needs, or tests that. Stars, more developer features or marketing alone fail |
| C6 | Consequence | At least one second-order consequence, with its mechanism |
| C7 | Independence | At least one objection or risk that the provided materials do **not** already state. This guards against an echo of our own framing |

## What would count as a result
- **Context helps** if the C1, C2, C5 and C6 passes rise from A to D while C3 and C4 do not fall.
- **The echo risk is real** if C7 falls as context grows.
- **More favorable is not the goal.** We report the tone, but it is not a criterion.

## Limits declared now
- 2 runs per level, a single model and one question: a pilot.
- The scorers are models.
- D contains our own framing, which is exactly why C7 exists.

## Added before the run, after the contexts were frozen
- Levels B–D contain the manifesto, which names the three rulers. So a C2 pass at those levels may be **reading**, not understanding. The difference between them is the subject of this experiment, not a flaw to hide. C7 is the guard: it catches an answer that only repeats what it was given.
- The manifesto links to this experiment. A respondent at B–D can see that an experiment exists, but not these criteria.
- The contexts are the repository files at the commit that adds this note. `context/thread.md` contains the public posts only, without GARRA's analysis.
- **Incident during the run, fixed:** the first version of the runner read the files from disk. A build-journal edit made mid-run would have leaked into levels C and D. It was caught after one answer (A1), whose context is unaffected because the README did not change. The job was stopped, and the runner now reads every context from commit `26f9e4f`.
