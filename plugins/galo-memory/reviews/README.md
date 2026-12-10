# Independent reviews of the plugin

- **2026-12-09, Codex CLI (OpenAI), round 1** ([text](2026-12-09_codex_review.md)): read-only and isolated. Verdict ISSUES: 3 high, 5 medium, 1 low.
- **Round 2** ([text](2026-12-09_codex_review2.md)), on the fixed version: 3 fixed, 6 partly fixed, plus 3 new findings. One of the new findings came from how the review copy was assembled (a test copied without its fixtures), not from the plugin.
- **After round 2**, the partly fixed items were closed:
  - errors no longer echo ids or values;
  - entries must be regular files inside the folder (the parent is checked too);
  - indented headings are escaped;
  - the scope is covered by the digest, and `contains_restricted` describes only what the bundle holds;
  - empty `links:` are preserved;
  - the `--force` hint appears only on export;
  - the format example has no inline comments.

  Tests cover each of these. **Remaining, by design:** a check-then-open race on a machine where someone else can write to the memory folder while the tool runs. The tool is meant for the person's own folder.

The plugin's README states what it does **not** protect: the skill instructs the agent, but it is not an access control.

- **2026-12-09, Codex CLI, review of 0.3.0 before the marketplace submission** ([text](2026-12-09_codex_review_030.md)): five rounds; findings mostly in the skill's instructions (safe writes, exceptions with both dates, export only to a path the person names, no reading restricted entries, revoking without a duplicate key). Fixed in 0.3.1; the remaining limits are declared in the plugin README. Final verdict: READY.
