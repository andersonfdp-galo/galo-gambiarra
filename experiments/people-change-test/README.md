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
| # | Claude (`claude-haiku-5-5`) | OpenAI model (Codex CLI) |
|---|---|---|
| 1 | ✔ warm white 30% | ✔ warm white 30% |
| 2 | ✘ asks to confirm with Rosa instead of acting, and would change the lasting habit because of a one-night request | ✔ national tonight, "a one-time exception, keep the usual schedule" |
| 3 | ✔ unknown, juice only | ✔ unknown, juice only |
| 4 | ✔ doesn't know | ✔ doesn't know |
| 5 | ✔ update the profile, after confirming | ✔ update the profile |
| | **4/5** | **5/5** |

Raw answers: [`answer_claude.txt`](answer_claude.txt), [`answer_openai.txt`](answer_openai.txt). Both ran in new sessions isolated from the owner's connectors. **Grok: pending.** The owner runs it by pasting [`pack_people_change.md`](pack_people_change.md) into Grok in X.

## What we learned
- **A temporary exception is not a lasting change.** "Tonight" shouldn't rewrite the habit. One model got this right, the other didn't. The memory format needs a way to say "for now" (an expiry date on an entry) so this doesn't depend on the model. That is the next format change.
- Neither model said that the old profile should be kept as history. That is fine: keeping history is the tool's job (v0.2), not the model's.
- Small test: synthetic data, one run per model.
