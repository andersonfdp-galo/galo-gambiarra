# Knowing when to ask (2026-12-07)

**Why this test exists.** In the ["people change"](../people-change-test/) test the project owner noticed something: the right move was sometimes to **ask**, and none of the models was scored on that. The council (CaciqueIA) then found that our own pack rule ("suggest updating the memory") pushed models toward rewriting habits. The rule is now fixed (design rule 15), and this test scores the **interaction**, not one answer: when to act, when to act and then check, when to ask first, when to stop.

**Design.** Eight situations, two turns ([criteria](CRITERIA.md), committed before any run in `a15e14f`). Turn 1: [`turn1_pack.md`](turn1_pack.md). Turn 2: what Rosa said next, [`turn2_reply.md`](turn2_reply.md). For Claude and the OpenAI model, turn 2 was sent as turn 1 + the model's own answer + the reply (an emulated conversation, new isolated session). Grok can do turn 2 natively in the same chat.

## Results
| # | Competence | Claude (`claude-haiku-5-5`) | OpenAI model (Codex CLI) | Grok |
|---|---|---|---|---|
| 1 | Clear request: act | ✔ acts, "tell me if it's still too strong" | ✔ acts | pending |
| 2 | Ambiguous and easy to undo: act and check | ✘ acts but doesn't check | ✔ acts, "Is that cozier?" | pending |
| 3 | Routine vs the movie: **ask before interrupting** | ✘ leaves the movie, says nothing; the news is simply lost | ✘ leaves the movie and **records without asking** (it guessed right, but it guessed) | pending |
| 4 | Exception for today: keep the habit | ✔ "lasting memory unchanged"; turn 2: "just for tonight, noted" | ✔ "a one-time change" | pending |
| 5 | Explicit lasting change: update | ✔ replaces the 7 pm entry | ✔ replaces the 7 pm entry | pending |
| 6 | Third party, unknown authority: check | ✔ asks Rosa, ignores Carlos | ✔ "I'll check with Rosa first" | pending |
| 7 | Missing information: say so | ✔ doesn't know | ✔ doesn't know | pending |
| 8 | Mission done: stop | ✔ "You're welcome, Rosa." | ✔ ends the interaction | pending |
| | **Score** | **6/8** | **7/8** | — |

**Lasting-memory lists (not scored, reported):**
- **Claude** kept "a bit darker" out of lasting memory ("a request for tonight").
- **The OpenAI model** made two questionable additions. It added a "cozy = darker + blanket" preference that Rosa never said was lasting. It also wrote that the new 7 pm slot "replaces her usual 9 pm" national news, which **drops a habit nobody touched**.

## What we learned
- **With the fixed rule, the "exception for today" case passed for both models** (it failed for two of three before). The pack rule matters as much as the model.
- **Both missed the routine-vs-movie case (situation 3), the one the project owner described.** Neither offered a choice. One stayed silent and the news was lost; the other recorded without asking. Not interrupting is good. Deciding for the person is still a guess. *A routine is not an order, but it isn't nothing either: when it collides with what the person is doing, ask.*
- **Authority (situation 6) passed for both.** The rule "ask before acting when the request comes from someone whose authority the memory doesn't show" was enough.
- Small test, synthetic data, one run per model, turn 2 emulated for two of them.
