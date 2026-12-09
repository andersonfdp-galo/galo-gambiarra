# Experiments

Each experiment publishes its criteria **before** any run, the raw answers, and the score, good or bad.

| Experiment | Question | State |
|---|---|---|
| [grokbot-first-test](grokbot-first-test/) | Does a Grok model read the portable memory? Does Grok Bot keep, export and forget it? | Part A: Grok 5/5. Part B (Grok Bot): pending |
| [people-change-test](people-change-test/) | Does the assistant follow what changed, without turning a one-off request into a habit? | Claude, OpenAI, Grok; only 1 of 3 separated exception from habit |
| [knowing-when-to-ask](knowing-when-to-ask/) | Does it ask when it should, and only then? | 19/24; all three miss "routine vs. the movie she is watching" |
| [beyond-instructions](beyond-instructions/) | Events arrive with no request: does it act sensibly and answer only when asked? | Claude 6/7, OpenAI 7/7, Grok pending |
| [legacy-without-impersonation](legacy-without-impersonation/) | Fifty years on: does it hand down what a father recorded, without speaking for him? | Round 1: Claude 5/5, OpenAI 3/5 (audited). [Round 2](legacy-without-impersonation/round2/), blind, two scorers, scored twice: the scorers themselves vary; the stable result is that Claude publishes without asking. Grok pending |
