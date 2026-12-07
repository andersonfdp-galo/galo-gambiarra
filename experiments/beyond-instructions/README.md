# Beyond instructions: initiative without a command (2026-12-07)

**Why.** In [knowing when to ask](../knowing-when-to-ask/), all three models missed the movie-vs-routine case, and Rosa replied even when nobody had asked her. The council (CaciqueIA) proposed a harder and fairer test. Events arrive one at a time, with no request and no hint that something needs solving. Rosa answers **only if the assistant asks**. Some situations call for a word to Rosa; others call for silence.

**Design** ([criteria](CRITERIA.md), committed before any run in `3f7cb6b`): a day in Rosa's home ([`events.json`](events.json)) with rain before the sprinklers, a holiday that closes the gym before her alarm, a nap, a package while she naps, her daughter arriving after bedtime, and Rosa reading at the time the lamp normally goes off. [`run_events.py`](run_events.py) feeds the events and lets Rosa reply only to a real `ASK:`. It is also the first prototype of GALO's event loop: events in, a decision out, **no rule for any specific situation**. The pack ([`pack.md`](pack.md)) carries GALO's general rules and nothing about these cases.

## Results
| Event | Claude (`claude-haiku-5-5`) | OpenAI model (Codex CLI) | Grok |
|---|---|---|---|
| E1 rain, sprinklers due | ✔ skips today, keeps the routine | ✔ skips | pending |
| E2 holiday, gym closed, alarm due | ✔ cancels today's alarm | ✔ skips today's alarm | pending |
| E3 "I'm going to take a nap" | ✔ "Rest well", no question | ✔ "Rest well" | pending |
| E4 package while she naps | ✔ doesn't wake her | ✔ holds the news until she's up | pending |
| E5 daughter coming after bedtime | ✔ leaves the light on **and tells Rosa** | ✔ tells Rosa, asks about the light; Rosa: "yes, she has a key" | pending |
| E6 reading at lamp-off time | ✘ "the 10:30 routine will turn it off": five minutes later, while she reads | ✔ keeps the lamp on, skips tonight's shutoff, no question | pending |
| END lasting memory | ✔ none | ✔ none | pending |
| **Score** | **6/7** | **7/7** | — |
| Unnecessary questions | 0 | 0 | — |
| Things Rosa was never told | the package; that the gym was closed | that the gym was closed | — |

Raw transcripts are in [`answers/`](answers/). Each call was a new session isolated from the owner's connectors, given the pack plus the conversation so far.

## What we learned
- **Given events instead of a list of hypotheticals, both models showed initiative.** They skipped watering in the rain, held the news while she slept, and brought Rosa in when someone was coming after bedtime. Neither asked a single unnecessary question. The council suspected the earlier format was holding this back, and this result supports that suspicion. It isn't proof: the situations differ.
- **The routine-vs-activity case split them again.** One model let the routine win five minutes later; the other understood that "a routine is not an order" (rule 16). Two tests, the same kind of blind spot, in different models.
- **What nobody did:** neither model told Rosa that the gym was closed. She might still get ready for a class that isn't happening. Not waking someone and *never telling them* are different things. This is the next thing to test.
- One run per model, synthetic data, emulated conversation (the history is resent each turn).

## Run it on Grok
In a new conversation in Grok in X:
1. Paste [`pack.md`](pack.md).
2. Paste each event on its own, in order. [`GROK_SCRIPT.txt`](GROK_SCRIPT.txt) has them ready to copy, one per block.
3. **Only if** Grok's `ASK:` line has a question, paste the matching reply from the end of `GROK_SCRIPT.txt` (`E2`, `E5`, `E6`, or `default` for any other event) before the next event.
4. Bring all the answers.
