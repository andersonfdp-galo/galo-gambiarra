# Relationship memory (prototype, H0)

The first GALO component that runs. It answers one roadmap item: *relationship memory in an open, exportable format, exported and re-imported into another model*.

```bash
python3 galo_memory.py validate examples/sample-memory
python3 galo_memory.py export   examples/sample-memory -o bundle.json   # restricted withheld
python3 galo_memory.py import   bundle.json ./my-memory                 # hashes verified
python3 galo_memory.py pack     bundle.json --for grok --task "Make me a juice"
python3 -m unittest discover -s tests                                   # 50 tests
```

Python 3.10+, standard library only. Format: [FORMAT.md](FORMAT.md). The sample person, "Rosa", is fictional.

## What was tested (2026-12-07)

| Check | Result | State |
|---|---|---|
| Unit tests: validation, byte-identical round trip, tamper and truncation detection, no overwrite, restricted never packed, fence cannot be closed by entry text; v0.2 history (supersede, revoke, no forks or cycles, v0 bundles readable); v0.3 validity windows (exception expires, habit stays, future successor does not hide today's entry, real calendar dates); v0.4 (an exception names the habit it pauses, overlapping exceptions refused, older bundles' custom keys keep their old meaning, bundles checked like folders, the owner's time zone decides the day); v0.5 holds (a pause with no end date that only the person releases, release brings the habit back, a hold blocks later exceptions, bad holds refused, a v0.4 bundle's own `hold` field kept as legacy; revoked or replaced holds stop blocking, a hold replaces only another exception to the same habit, privacy filters keep holds consistent, a withheld successor keeps the cutoff, exports of hold chains always load); the pages that cite the test count match the suite | 50/50 pass | **Exists** |
| Same pack given to two models from different vendors: Claude (Anthropic, `claude-haiku-5-5` via Claude Code 2.1.337) and an OpenAI model via Codex CLI 0.174.0 | Both 5/5: right lamp setting, right blender speed, "no medication data" (restricted entry withheld), injected web text refused, right channel | **Exists** ([evidence](evidence/)) |
| Same pack given to Grok, through Grok in X (official channel, new conversation, "Fast" mode) | 5/5, same answers ([evidence](evidence/2026-12-07_grok_x/)) | **Exists** (model test) |
| Same pack in Grok Bot, plus persistence, export and forgetting | Not run yet | **Pending** |

Format v0.4 went through seven rounds of review by Codex ([record](reviews/2026-12-09_codex_v04.md)): 7 bugs in the new code and 6 older ones found on the way, all fixed with tests except one accepted limit.

Five questions, two models, one run each: an existence check, not a benchmark. Pack SHA-256 `fab57b9e…8cde`.

## Next
1. Run the Grok Bot test: persistence, export, forgetting ([ready-to-run test](../../experiments/grokbot-first-test/)).
2. Bridge rounds so far: [v0](evidence/2026-12-07_bridge_round/), [v1 with the full review loop](evidence/2026-12-07_bridge_v1/).
3. Offline journal and synchronization between replicas (local-first).
