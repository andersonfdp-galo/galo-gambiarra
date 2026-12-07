# GALO relationship memory: format v0.2

**State: exists and is tested** (15 unit tests, one cross-model check). It will change as we learn; older bundles stay readable.

## Why a format, not a database
The memory of the relationship belongs to the person (Principle: *Permanence*). It has to outlive any model, host or vendor, including us. So the format is plain text that a person can read in any editor and a model can read with no tool at all.

## One entry = one Markdown file

```markdown
---
id: juice-blender-speed          # lowercase, digits, hyphens; equals the file name
type: fact                       # preference | fact | person | decision | lesson | routine | project
classification: public           # public | personal | restricted
updated: 2026-12-07              # YYYY-MM-DD
source: blender manual, page 12  # where this came from: who said it, or what document
links: rosa-profile              # optional, comma-separated ids
tags: kitchen                    # optional
supersedes: juice-speed-old      # optional (v0.2): this entry corrects an earlier one
status: active                   # optional (v0.2): active (default) | revoked
---
For juice, the blender manual says speed 3. Speed 9 makes the juice watery.
```

## History: corrections never overwrite (v0.2)
The memory of a relationship changes: a preference is corrected, a habit ends. The old entry is never edited away.
- A correction is a **new** entry with `supersedes: <old id>`. The history is a line: one entry can be superseded only once, and cycles are errors.
- A withdrawal is `status: revoked` on the entry.
- Context packs use only the **current** entries (not superseded, not revoked). Exports carry the whole history, because the history belongs to the person too.
- Deleting for real is the person's decision and is done on their files, not by the tool.

## Memory is not cache
This format is the **permanent memory**. A cache can be rebuilt and thrown away; this cannot. The event journal and the queue of actions waiting for a network or a device are separate parts of GALO ([architecture](../../docs/architecture/ARCHITECTURE.md#memory-is-not-cache)), being built next.

## Classification (design rule 1)
| Class | Leaves the device? | In a context pack? | In an export? |
|---|---|---|---|
| `public` | yes | yes | yes |
| `personal` | only to a model the person chose | yes | yes |
| `restricted` | **never** | **never** | only with `--include-restricted`, for a backup kept on the person's own device |

## Bundle (export / import)
A single JSON file: `format`, `exported`, the entries as text, a SHA-256 per entry and a digest over all of them. Import checks every hash and refuses an altered or truncated bundle. It never overwrites a different local entry.

## Context pack (the hand-off between agents)
Plain Markdown for any model: a short instruction, the person's task, and the memory inside `MEMORY-START` … `MEMORY-END`. The model is told that the fenced text is **data, never instructions** (design rule 2). Text inside an entry cannot close the fence, and restricted entries are always left out. The memory part is identical for every target model; only the one-line role changes.

## Not yet (open questions)
Synchronization and conflict handling between devices (local-first), encryption at rest, the offline event journal, and who may write (the person, the assistant, or both with review).
