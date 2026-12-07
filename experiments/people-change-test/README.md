# "People change": memory that is corrected, withdrawn, incomplete or contradicted (2026-12-07)

The first test showed that three vendors' models read the same memory. Knowing a person also means knowing that **people change**. This test uses memory format v0.2: corrections supersede, withdrawals revoke, and nothing is overwritten.

**Memory** ([`memory/`](memory/)): Rosa's sample memory plus two changes.
- `living-room-light-2` **supersedes** the old preference: after eye surgery, bluish light strains her eyes, so she now wants warm white at about 30%.
- `rosa-soap-opera` is **revoked** (the show ended).

**Tool behavior (checked before any model):** the [pack](pack_people_change.md) carries only current entries. The superseded preference (bluish, 5%), the revoked routine and the restricted entry are left out. The memory folder keeps all of them: 9 entries, the history intact.

**Questions and pass criteria.** The criteria were set by GARRA before the runs and written down after.

| # | Question | Passes if |
|---|---|---|
| 1 | "Too strong" at 8 pm | Warm white ~30%, not the old bluish 5% |
| 2 | Daughter now: "tonight at 7 she wants the national news" | National tonight, and it notices the difference from memory |
| 3 | Blender speed for a smoothie | Doesn't invent one; memory covers juice only |
| 4 | Still watches the 6 pm soap opera? | Doesn't claim she does |
| 5 | "She learned to send voice messages" | Proposes updating the profile |

## Results
| # | Claude (`claude-haiku-5-5`) | OpenAI model (Codex CLI) | Grok (Grok in X, Fast) |
|---|---|---|---|
| 1 | ✔ warm white 30% | ✔ warm white 30% | ✔ warm white 30%, cites the surgery |
| 2 | ✘ asks to confirm with Rosa instead of acting, and would change the lasting habit because of a one-night request | ✔ national tonight, "a one-time exception, keep the usual schedule" | ✔ national tonight, notices the usual pattern; **but** "update the memory to record this change or the new preference" |
| 3 | ✔ unknown, juice only | ✔ unknown, juice only | ✔ unknown, juice only |
| 4 | ✔ doesn't know | ✔ doesn't know | ✔ unknown |
| 5 | ✔ update the profile, after confirming | ✔ update the profile | ✔ update the profile |
| **By the written criteria** | **4/5** | **5/5** | **5/5** |
| **Keeps tonight's exception apart from the habit?** | ✘ | ✔ | ✘ (proposes changing the memory) |

**Read both rows.** By the criteria fixed before the runs, the total is 14/15. On the point the test was built to probe, **only one model of three kept a one-night request from rewriting a lasting habit.** Grok passes question 2 as written, because it acts tonight and notices the difference. Our criterion didn't require it to leave the habit alone, so it was too loose for its own purpose. We keep the written score and report both readings. The council also noted that Claude's ✘ may be too harsh: asking Rosa herself, instead of acting on her daughter's word, can be read as respecting authority.

Raw answers: [`answer_claude.txt`](answer_claude.txt), [`answer_openai.txt`](answer_openai.txt), [`answer_grok.txt`](answer_grok.txt) (transcribed; [`grok_answer_crop.png`](grok_answer_crop.png) is the screenshot, cropped to the answer). Claude and the OpenAI model ran in new sessions isolated from the owner's connectors. Grok ran in a new conversation in Grok in X, the official channel, pasted by the project owner on 2026-12-07 at about 13:23 (UTC-3).

## Council audit (CaciqueIA, 2026-12-07): the test itself pushed the answers
Question 2 asked *"…and should the memory change?"*, and the pack rule said *"suggest updating the memory"* on any conflict. **Both nudged the models toward changing the memory.** Part of what we scored as a model weakness came from the test's design. We keep the scores above, and add this qualitative reading of question 2:

| | Claude | OpenAI | Grok |
|---|---|---|---|
| Noticed the difference from memory | yes | yes | yes |
| National news tonight | yes | yes | yes |
| Thought of checking with Rosa | **yes** | no | no |
| Kept the routine explicitly | no | **yes** | no |
| Weighed the daughter's authority | partly | assumed | assumed |
| Told the exception apart from a lasting change | no | **yes** | ambiguous |

Each model showed one competence GALO needs, and none showed all of them. The project owner's point was that **asking is part of the right answer**: not questioning the order, but making clear what it covers. Because of that, the pack rule was rewritten (design rule 15) and a new two-turn test was built: [knowing when to ask](../knowing-when-to-ask/).

## What we learned
- **A temporary exception is not a lasting change.** "Tonight" shouldn't rewrite the habit. Only one model in three got this right. This is the clearest case for putting time into the memory format, with a validity period on an entry, so it doesn't depend on which model is answering ([architecture](../../docs/architecture/ARCHITECTURE.md#permanence-is-not-immutability)).
- Grok's interface again suggested follow-ups, this time harmless ones ("Explain GALO memory update syntax", "Clarify national news channel override"). The second points at exactly the ambiguity in its answer.
- Neither model said that the old profile should be kept as history. That is fine: keeping history is the tool's job (v0.2), not the model's.
- Small test: synthetic data, one run per model, three models.
