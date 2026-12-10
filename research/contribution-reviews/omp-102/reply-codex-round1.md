# Codex review, round 1, of our reply to Sruly Rosenblat (2026-12-10)

Codex CLI (OpenAI), read-only, isolated. Text as written.

The draft acknowledges `temporarily_overrides` and offers a useful implementation report. Before posting, fix the release semantics and directly address #70’s tombstone proposal.

1. **Address the maintainer’s identifier-level point.** The opening covers multiple exceptions but skips why the link should target the habit’s identifier. Add that targeting the identifier would let the exception keep applying across revisions of the habit. Present that as proposed OMP behavior. `FORMAT.md` documents a target entry ID, and its OMP mapping is unimplemented.

2. **Correct when a hold applies and how it ends.** Replace “paused on every date” with “paused from the hold’s effective start, with no scheduled end.” In the prototype, release means removing `hold` and setting `valid_until` to the **last included day**, or revoking the hold. Scope the claim about revisions to the proposed OMP mapping. The prototype permits a replacement entry, while its format also describes revocation. Explain that changing the hold’s window leaves the habit’s own validity unchanged, and keep the caveat about OMP revision rules.

3. **Cut the implied equivalence between an undated override and `supersedes`.** `FORMAT.md` rejects an override with neither `valid_until` nor `hold`. The useful design point is narrower: “We require an explicit `awaiting-approval` marker for an open-ended pause.”

4. **Answer #70 directly and scope the filtering claim.** #70 asks how a receiver distinguishes a held note from one that was never published. The prototype’s silent omission leaves that ambiguity unresolved. Say so, then ask under what visibility rules a receiver may get a reason-bearing tombstone. Limit the observation about suppressing a habit when its hold is restricted to **packs and current exports**. Filtered history exports do not preserve that pause.

5. **Trim the close.** Cut “today,” the six-round review aside, and the proposed directory names. Keep the pinned format link and the offer of JSON fixtures with expected reads. If attribution is required, shorten the footer. “The maintainer’s approval” is ambiguous on someone else’s repository.

VERDICT: NOT READY