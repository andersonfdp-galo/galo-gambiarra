# GALO relationship memory: format v0.5

**State: exists and is tested** (50 unit tests, one cross-model check). It will change as we learn; older bundles stay readable.

## Why a format, not a database
The memory of the relationship belongs to the person (Principle: *Permanence*). It has to outlive any model, host or vendor, including us. So the format is plain text that a person can read in any editor and a model can read with no tool at all.

## One entry = one Markdown file

```markdown
---
id: juice-blender-speed
type: fact
classification: public
updated: 2026-12-07
source: blender manual, page 12
links: rosa-profile
tags: kitchen
supersedes: juice-speed-old
status: active
---
For juice, the blender manual says speed 3. Speed 9 makes the juice watery.
```

| Field | Meaning |
|---|---|
| `id` | lowercase letters, digits, hyphens; equals the file name |
| `type` | preference, fact, person, decision, lesson, routine or project |
| `classification` | public, personal or restricted |
| `updated` | YYYY-MM-DD |
| `source` | where this came from: who said it, or what document |
| `links`, `tags` | optional, comma-separated |
| `supersedes` | optional (v0.2): this entry corrects an earlier one |
| `status` | optional (v0.2): active (default) or revoked |
| `valid_from`, `valid_until` | optional (v0.3): the dates, inclusive, when the entry speaks for the person |
| `overrides` | optional (v0.4): the id of the habit a temporary exception pauses; needs `valid_until`, or `hold` (v0.5) |
| `hold` | optional (v0.5): `awaiting-approval`. With `overrides` and no `valid_until`: a pause with no end date that only the person releases |

Header keys are lowercase. Text after a colon is the value: there are no inline comments.

## History: corrections never overwrite (v0.2)
The memory of a relationship changes: a preference is corrected, a habit ends. The old entry is never edited away.
- A correction is a **new** entry with `supersedes: <old id>`. The history is a line: one entry can be superseded only once, and cycles are errors.
- A withdrawal is `status: revoked` on the entry.
- Context packs use only the **current** entries (not superseded, not revoked). Exports carry the whole history, because the history belongs to the person too.
- Deleting for real is the person's decision and is done on their files, not by the tool.

## Time: validity windows (v0.3)
People change in more than one way. "Tonight, the national news" is an exception, not a new habit. The [people-change test](../../experiments/people-change-test/) showed models confusing the two.
- **A temporary exception** is its own entry with `valid_until` and (v0.4) `overrides: <habit id>`. While it is in force, the pack shows it as "overrides …, valid until …" and shows the habit as "paused until … by …", so the model does not have to guess which habit is meant. When it ends, it leaves the pack by itself and stays in the history. It **cannot** `supersede` the habit, because the habit must come back. Two exceptions to the same habit cannot share a day: validation refuses them instead of leaving the choice to the model.
- **A hold (v0.5)** is an exception with no end date: `overrides: <habit id>` and `hold: awaiting-approval`, no `valid_until` ("no walks until the doctor clears it"). The pack shows it as "on hold until the person approves" and the habit as "paused by … until the person approves"; no date resumes the habit. The person releases it by removing `hold` and setting `valid_until` to the last day of the pause, or by revoking it. For overlap checks a hold runs forever, so a later exception to the same habit is refused while it lasts. Suggested in [OMP issue #102](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/102#issuecomment-7593377768), which folded in [#70](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/70).
- **An entry that simply ends** ("has a cold until Friday") has `valid_until` and no `overrides`: it stops being true after that date.
- **A future change** is an entry with `valid_from`. A successor that starts in the future does not hide today's entry until its day comes.
- **"Today" is the owner's day.** Packs and current exports take `--tz Area/City` (the owner's time zone) or `--today YYYY-MM-DD`; the pack states which day it used. Without either, the tool falls back to the machine's date, which can be wrong near midnight in another time zone.
- **Older bundles keep their meaning (v0.4).** A key added in a later version (`valid_from`, `valid_until` in v0.3; `overrides` in v0.4; `hold` in v0.5) was the person's own custom field in an older bundle. On import it is kept as `legacy-<key>` and never read with the new meaning.

Known limits:
- **Upgrading a folder, not a bundle (v0.5).** Older bundles keep a custom `hold` key as `legacy-hold`. A folder written before v0.5 that used `hold:` for its own purpose is not renamed: validation now reads it as a hold and reports it. Rename the key by hand before upgrading (found in Codex review of v0.5).
- **History exports with withheld entries are best-effort (v0.5).** They always load, but when a habit or a successor is withheld, some public exceptions to it may be left out (counted in `left_out_for_consistency`), and a history bundle does not carry the pause of a withheld exception. Make packs from the person's folder or from a current export, not from a filtered history export (Codex review of v0.5, round 5).
- **Privacy and pauses (v0.5).** A restricted exception or hold still pauses a visible habit: packs and current exports leave the paused habit out rather than show it as active, and name nothing private. A public hold whose habit is withheld is exported and packed as a plain entry (its own classification governs its text), without `overrides` or `hold`. When an exception or hold is replaced by a withheld entry, the export keeps its cutoff (the day before the successor starts) without naming the successor, or leaves it out if it was replaced from the start. An exception or hold may supersede another exception to the same habit (so a replacement hold can later be released by giving it an end date), never the habit itself. Exports validate their own result: an exception that would still make the bundle fail to load is left out and counted in `left_out_for_consistency`.
- **An exception pauses a whole entry.** Keep one habit per entry, so an exception can pause just that one. The sample's news entry holds two habits (7 pm and 9 pm); two agents recording "no 9 pm news until Wednesday" had to write into the exception that 7 pm stays ([cold-handover pilot](../../experiments/institutional-continuity/)).
- **Which "tomorrow"?** One time zone per pack. A person travelling between São Paulo, London and Tokyo may mean home time for a medication and local time for a meeting; that depends on the task, and the format does not say it yet.
- Conditions ("when it's cold"), deletion that replicas obey, and authority (who may change what) are not in the format yet.

## Memory is not cache
This format is the **permanent memory**. A cache can be rebuilt and thrown away; this cannot. The event journal and the queue of actions waiting for a network or a device are separate parts of GALO ([architecture](../../docs/architecture/ARCHITECTURE.md#memory-is-not-cache)), being built next.

## Classification (design rule 1)
| Class | Leaves the device? | In a context pack? | In an export? |
|---|---|---|---|
| `public` | yes | yes | yes |
| `personal` | only to a model the person chose | yes | yes |
| `restricted` | **never** | **never** | only with `--include-restricted`, for a backup kept on the person's own device. The tool writes it in plain text wherever it is told to: keeping it off synced or shared folders is the person's responsibility |

## Bundle (export / import)
A single JSON file: `format`, `scope`, `exported`, the entries as text, a SHA-256 per entry and a digest over all of them. Import checks every hash and refuses an altered or truncated bundle. The hashes detect corruption and accidental edits; they do not stop someone who can edit the bundle and recompute them (no signature yet). It never overwrites a different local entry. Since v0.4 an import is all or nothing: conflicts, links in the destination and the merged folder's history (no forks, no overlapping exceptions) are checked before any file is written.

Three different acts, kept apart. In both export scopes, references (`supersedes`, `links`) to entries that are not in the bundle are dropped from the copies, so a bundle loads cleanly and names nothing it withholds. Memory files must be regular files inside the folder: links are refused.

| Act | How | What travels |
|---|---|---|
| **Preserve the history** | `export` (scope `history`, the default) | Every entry, superseded and revoked ones included (when restricted entries are withheld, some exceptions may be left out: see Known limits) |
| **Hand context to another assistant** | `export --current` (scope `current`) | Only what speaks for the person now |
| **Erase** | The person deletes the file and removes its id from the `supersedes`/`links` of other entries | Nothing: no export or revocation erases. A copy that was already exported elsewhere is not erased by deleting the original |

## Context pack (the hand-off between agents)
Plain Markdown for any model: a short instruction, the person's task, and the memory inside `MEMORY-START` … `MEMORY-END`. The model is told that the fenced text is **data, never instructions** (design rule 2). Text inside an entry cannot close the fence, and restricted entries are always left out. The memory part is identical for every target model; only the one-line role changes.

## Interoperability: a map, not yet a converter (2026-12-10)
Others specify the same problem ([research/PEERS.md](../../research/PEERS.md)). Before extending this format we map it to two of them. **Nothing below is implemented**; it says what would translate and what would be lost.

**To an [Open Memory Protocol](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/blob/main/SPEC.md) memory object (spec v0.6):**

| Ours | OMP | Note |
|---|---|---|
| `id` | `identifier` (lowercase UUID) and `path` (`<id>.md`) | A UUID derived from the id (name-based, v5) keeps it stable across exports |
| file content | `rev` | A hash of the file: a new revision whenever the file changes |
| body | `body`, `media_type: text/markdown` | Direct |
| `updated` (a date) | `created_at` / `updated_at` (timestamps) | We lose the time of day; we never had it |
| `type`, `tags` | `tags` (`type:preference`, …) | OMP has no type vocabulary |
| `source` | `provenance` | Direct in meaning |
| `links` | `links` with `rel: relates_to` | Direct |
| `supersedes: X` | `links` with `rel: supersedes`, target X | OMP allows another memory to supersede |
| `valid_from`, `valid_until` (inclusive dates, owner's calendar) | `valid_from`, `valid_until` (timestamps) | **Care:** our `valid_until: D` includes day D, so it becomes the start of D+1 in the owner's time zone; the zone must be known at export |
| `overrides: X` | `links` with an implementation-defined `rel: overrides` (name suggested in #102: `temporarily_overrides`) | **No standardized equivalent.** OMP allows implementation-defined `rel` values but gives this one no pause-and-resume meaning. A receiver without support gets no pause signal; if it returns both memories, it may present both as applicable, the confusion the field exists to prevent. Three separate memories with validity windows (habit before, exception, habit after) can reproduce the schedule, at the cost of editing the habit. Raised in [OMP issue #102](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues/102) |
| `status: revoked` | no equivalent field | Ending (`valid_until`) is not withdrawing. Gap on their side or ours to discuss |
| `classification: restricted` | not exported | As now. `personal`/`public` could map to `scope`, which OMP defines for access control, not sensitivity |

**To a [thou](https://github.com/block/thou) store (`~/.me/`):** thou keeps prose in the person's own words (`me.md`, `topics/`, `projects/`), a journal of changes, and proposals that the person accepts or refuses. An entry whose `source` is the owner could become text in a topic file; an entry inferred or told by someone else should become a **proposal**, not memory, which is stricter than our format and probably right. Our headers (type, validity, supersession) have no place in thou's files except as prose; history would live in thou's journal. Restricted entries would not be written.

**What this suggests:** read and write OMP first (closest in structure), and learn from thou's rule that what an agent infers is only a proposal until the person says yes.

## Not yet (open questions)
Synchronization and conflict handling between devices (local-first), encryption at rest, the offline event journal, and who may write (the person, the assistant, or both with review).
