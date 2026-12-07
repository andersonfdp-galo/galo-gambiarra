# GALO relationship memory: format v0

**State: exists and is tested** (12 unit tests, one cross-model check). Version 0: it will change as we learn.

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
---
For juice, the blender manual says speed 3. Speed 9 makes the juice watery.
```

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

## Not in v0 (open questions)
Conflict resolution between devices, encryption at rest, expiry of old memories, and who may write (the person, the assistant, or both with review).
