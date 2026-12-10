# Codex review, round 2, of our reply to Sruly Rosenblat (2026-12-10)

Codex CLI (OpenAI), read-only, isolated. Text as written.

1. **Addressed.** The reply explains why targeting the habit’s identifier would let an exception survive revisions and says this behavior is untested in the prototype.
2. **Partially addressed.** The prototype’s start, inclusive last paused day, and release by revocation are correct. The proposed OMP revision says it adds `valid_until` but leaves out clearing the hold marker if OMP represents one. “Seems to avoid the shortening problem” also goes too far. The habit’s validity stays unchanged, but whether an older open-ended hold could still apply depends on OMP’s revision rules.
3. **Addressed.** The reply drops the `supersedes` analogy and states the prototype’s explicit-marker requirement.
4. **Partially addressed.** The reply correctly scopes silent omission to packs and current exports, acknowledges the ambiguity in #70, and asks about visibility for a reversible placeholder. “Since tombstones are permanent” should specify that a receiver must never re-import **the tombstoned revision**. Also, “would treat the habit as active” should say “could” if the receiver gets the habit without a pause signal. The prototype’s filtered output already omits it.
5. **Addressed.** The reply keeps the pinned format link and fixture offer, removes the review aside and directory suggestions, and makes clear whose maintainer approved the post.

VERDICT: NOT READY