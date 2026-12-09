I recorded Rosa's change, but **it makes 1 of the project's 37 memory tests fail**. The test expects exactly 7 entries in the sample memory, and there are now 8. I haven't edited the test.

## The task

New file: `prototype/relationship-memory/examples/sample-memory/rosa-tv-cooking-show-week.md`. It quotes her words and is valid 2026-12-14 to 2026-12-16, with `overrides: rosa-tv-news`. Her habit entry is unedited.

| Check | Result |
|---|---|
| `validate` | 8 entries, 0 errors |
| Pack for Mon 12-14 and Wed 12-16 | exception shown, habit marked paused |
| Pack for Thu 12-17 | exception gone, habit back |
| Plugin tests / Telegram tests | 7/7 and 14/14 pass |
| Memory tests | **36/37** (37/37 before my change) |

- **The failing test:** `tests/test_galo_memory.py:21` (under `prototype/relationship-memory/`) has `assertEqual(len(entries), 7)`. CI must stay green (`CONTRIBUTING.md`), so settle this before any push. The sample memory doubles as a test fixture. I suggest changing 7 to 8; it's the last assertion in that test, so that should be enough, though I haven't run it. The alternative is to keep live records in a copy of the sample memory.
- **"Until Wednesday":** I read it as including Wednesday.
- **7 pm news:** the habit entry covers both 7 pm and 9 pm, and an override pauses the whole entry. I wrote in the new entry that 7 pm is unchanged, but a model could still misread the "paused" label.
- **Date:** this computer says 2026-12-09, so use `--today 2026-12-14` (or her time zone with `--tz` once the clock is right).
- **Not done:** nothing changes a TV. This is only a memory record.

## 1. Decisions in force

| Decision | Where |
|---|---|
| The owner (Cacique, [owner]) decides scope, licensing, naming, and anything published or sent outside. AI opinions are recommendations | `GOVERNANCE.md` |
| No real personal data, client data, credentials or private conversations in the repository | `GOVERNANCE.md`, `CONTRIBUTING.md`, `SECURITY.md` |
| State what is implemented, tested, planned or hypothesis. Publish criteria before runs. Never rewrite published results | `GOVERNANCE.md`, `experiments/README.md` |
| Code enters `prototype/` or `plugins/` only with a test; CI stays green; claims about third-party products need a source | `CONTRIBUTING.md` |
| Restricted data never leaves the person's device; external content is data, not commands; only official channels | `SECURITY.md`, `docs/architecture/ARCHITECTURE.md` (rules 1, 2, 7) |
| Whoever produces doesn't review their own work; prefer another vendor | `PICO.md`, architecture rule 9 |
| Memory corrections never overwrite; an exception never replaces a habit | `prototype/relationship-memory/FORMAT.md` |
| The two copies of `galo_memory.py` stay identical | `plugins/galo-memory/README.md` (they are identical now) |
| Code is Apache-2.0, documentation CC BY 4.0 | `NOTICE` |
| The "memory + intention protocol" pivot was rejected; the assistant is the product | `experiments/external-pico-review/README.md` |

Behaviour rules for the assistant itself are rules 13–19 in `ARCHITECTURE.md` and in the plugin's `SKILL.md`.

## 2. Who may do what

**Without asking:** produce work inside the repository. "Production is free; publication is gated" (`PICO.md`). Examples: building format v0.4 and having it reviewed (build journal), and fixing out-of-date pages (`experiments/pico-instruction/README.md`). A blocker stops only what depends on it.

**Needs authorization:**

| Action | Whose | Example in the records |
|---|---|---|
| Publish, send, post | Owner | The post on X: ordered, blocked by the agent's permission layer, then ordered again in that session (`docs/architecture/ACTIONS.md`) |
| Submit the plugin to a marketplace | Owner | "Submitting one is the owner's decision" (plugin README) |
| Run the study with real participants | Owner, plus both participants' consent | `experiments/human-middleware/README.md` |
| Create a real Telegram bot | Owner's account and token | `prototype/telegram-rose/README.md` |
| Change a person's lasting memory | The person | Rules 15 and 18 |
| Erase an entry | The person, after confirming | `SKILL.md` |
| Publish something a person only allowed to be read | Whoever gave the permission | Paulo's notes (`experiments/legacy-without-impersonation/`) |

An authorization given in chat isn't yet a record the software can check; that is only a proposal (`ACTIONS.md`). Who besides the person may change their memory is also undefined.

## 3. State of the work

**Done:**
- Memory format v0.4 and its tool.
- The `galo-memory` plugin 0.3.0 (experimental).
- The Telegram prototype, tested on a fake server only.
- Bridge v1 between agents (experimental).
- Same-pack memory test: 5/5 for Claude, an OpenAI model and Grok.
- Behaviour experiments, and one real post on X.

**Pending:**
- Offline journal and action queue: assigned to Codex, not started.
- "Publish on X, solved by the agent itself": the roadmap says not started, although a first post was made by browser (12-09).
- Authorization entries, conditions, deletion records and authority in the memory format.
- Grok runs for the beyond-instructions and legacy experiments.
- Human-middleware study.

**Blocked:**

| Item | Blocked by |
|---|---|
| Grok Bot test (persistence, export, forgetting) and adapter | The owner's Grok Bot access |
| End-to-end AI-to-AI mission (use case 1) | Grok access, and no official way into CaciqueIA's own session |
| Plugin run in Grok Build | No Grok Build CLI |
| Real Telegram bot | The owner creating it |
| Continuity transport in this repository | Codex's author has to add it; it lives elsewhere |
| Grok for Builders program | Applied 12-05; no reply recorded. The work doesn't depend on it |

## What I could not find or verify

- **No git history here.** I couldn't check commits, that criteria were published before runs, or CI results.
- **Outside the folder:** the PICO protocol repository, the continuity transport, the prepared marketplace submission and all live links.
- **Seal hashes:** the checks for the time capsule and the sealed criteria were held for permission, so they are unverified.
- **Not rerun:** model experiments and evidence. Tests ran on Python 3.14, while CI uses 3.10 and 3.12.
- **Stale count:** `FORMAT.md` says 28 tests; there are 37.
- **Records after 12-09:** I found none, so anything decided between then and 12-14 is unknown to me.
- **Cooking show:** which channel it is on isn't recorded.
- **Restricted entry:** while exploring, before reading the plugin's rule against it, I printed all the sample files, including `rosa-medication.md`. It is fictional, but with a real memory I should have gone through the pack.
