# Commitments

| What | State |
| --- | --- |
| JSON commitments, authority, state and history | Exists |
| Date reminders in the owner's time zone | Exists |
| GitHub issue and comment watcher, local inbox, notices and investigation tasks | Exists |
| Scheduler, repeating date triggers and other channels | Not yet |
| Sending notices or running investigations automatically | Not yet |
| Independent GARRA review (K7) | Round 1: 5 findings fixed (one invalid record no longer stops the cycle). Live read-only run on 2026-12-10 against the three public repos: 0 issues, 0 comments, nothing written but the cursor |

From the repository root, with Python 3.10+ on macOS or Linux and the system
IANA time zone database:

```sh
python3 prototype/commitments/commitments.py add /tmp/galo-commitments prototype/commitments/examples/COMP-001.json
python3 prototype/commitments/commitments.py list /tmp/galo-commitments
python3 prototype/commitments/commitments.py run-once /tmp/galo-commitments
python3 -m unittest discover -s prototype/commitments/tests -v
```

Use the same `add` command with the COMP-002 or COMP-003 file for the reminders.
Use `pause DIR ID`, `resume DIR ID` or `revoke DIR ID` to change state.
Revocation is final. Records are trusted local input. Their authority names the
grantor and scope, with an optional `expires_at`. The end condition is
`manual` or `on_delivery`, with an optional `at` cutoff. Cutoffs take an ISO
timestamp with an offset. A date reminder completes on delivery.

Each `run-once` is one cycle. For GitHub, set the initial `since` in the input
file before adding it. Public reads work without credentials. An optional
`GITHUB_TOKEN` is read from the environment for api.github.com requests.
If a fetch fails, the cycle defers that commitment. The next cycle uses its
saved cursor. The cursor advances after durable local delivery. An interrupted
delivery resumes from the staged batch. Use a local filesystem with advisory
locks and hard links, and let the CLI manage the directory.
An unreadable or invalid record or an unexpected trigger error is reported by
filename. The cycle processes the other records before exiting with status 1.
Unexpected trigger errors add a `failed` history event.

An INBOX item starts with a JSON header and a blank line. The remaining bytes
are the exact UTF-8 GitHub body, whose SHA-256 appears in the header. GitHub
null bodies have zero bytes. Copies with identical title and body from the same
author retain only the metadata from the first saved copy, including its URL. This can merge
independent identical comments. Changes to a known item's title or body get a
new file. Notices and tasks are local files in `NOTICES` and `TASKS`. Task text
from GitHub is fenced as untrusted data. The suspicious flag uses a heuristic.

The GitHub REST endpoints expose current content, so edits or deletions between
polls may be invisible. The GitHub cursor uses the local clock with a two-minute
overlap. Clock skew beyond two minutes can cause the watcher to miss items.
Pagination during concurrent updates can also miss items. The `heads` map grows
with every distinct item seen. The watcher collects pull request conversation
comments through the repository issue-comments feed and skips pull request
entries in the repository issues feed.
The watcher makes GET requests and uses zero model calls.

Assinado: CODEX_GPT  
Data: 2026-12-10  
Missão de referência: Componente de compromissos GALO GAMBIARRA  
Natureza: Execução
