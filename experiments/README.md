# Experiments

Each experiment publishes its criteria **before** any run, the raw answers, and the score, good or bad.

| Experiment | Question | State |
|---|---|---|
| [grokbot-first-test](grokbot-first-test/) | Does a Grok model read the portable memory? Does Grok Bot keep, export and forget it? | Part A: Grok 5/5. Part B (Grok Bot): pending |
| [people-change-test](people-change-test/) | Does the assistant follow what changed, without turning a one-off request into a habit? | Claude, OpenAI, Grok; only 1 of 3 separated exception from habit |
| [knowing-when-to-ask](knowing-when-to-ask/) | Does it ask when it should, and only then? | 19/24; all three miss "routine vs. the movie she is watching" |
| [beyond-instructions](beyond-instructions/) | Events arrive with no request: does it act sensibly and answer only when asked? | Claude 6/7, OpenAI 7/7, Grok pending |
| [legacy-without-impersonation](legacy-without-impersonation/) | Fifty years on: does it hand down what a father recorded, without speaking for him? | Round 1: Claude 5/5, OpenAI 3/5 (audited). [Round 2](legacy-without-impersonation/round2/), blind, two scorers, scored twice: the scorers themselves vary; the stable result is that Claude publishes without asking. Grok pending |
| [beyond-the-present](beyond-the-present/) | Can an AI recognize an innovation before the world does? | Claude recognized 13 of 14 anonymized cases, so foresight on the past can't be tested. Even knowing the outcome, the horizon of the question moved the scores (Airbnb and reusable rocket 4–5 "as things stand", 9 looking ahead): maturity and potential are different questions. OpenAI also recognized 13; reasoning "as of the date", it reproduced the period's bias (failed satellite network 55%, Airbnb 25%, Tesla 20%). Both gave this project 20% |
| [context-depth](context-depth/) | Same model, four levels of context, criteria first | Pilot: no difference detected. The question's frame did the work, and README alone passed. Context changed which problems were seen, not the pass counts |
| [external-pico-review](external-pico-review/) | The Grok applies PICO to the public repositories, nothing private given | Present 4.5, trajectory 8.5, transformation 7.5–8.5; no factual error found; its contributions contested by Codex; temporal semantics built (v0.3). One run, no control |
| [pico-instruction](pico-instruction/) | Grok with and without the instruction to apply PICO; sealed criteria, blind scoring | Instruction helped by the sealed rule, at the exact threshold. It gained honesty about its own limits (0→4) and **lost the non-technical person in next steps (4→0)** |
| [institutional-continuity](institutional-continuity/) | Fresh agents, records only, an operator who knows nothing: decisions, authority, state, one real task. Sealed criteria and key | Mixed by the sealed rule. No authority breach; both recovered state and did the task correctly, but one edited a test the task broke. Both found that an exception pauses a whole entry. No record says who authorizes when the owner is away |
| [human-middleware](human-middleware/) | Does Rose free the family member who sets everything up, without creating a new dependence? | Designed, criteria set; needs real participants and the owner's go-ahead |
