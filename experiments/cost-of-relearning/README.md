# The cost of relearning: does an agent gain from lessons other agents already recorded?

**Status (2026-12-10): protocol and criteria published before any run.** Results will be appended below this line's commit, never edited into the criteria.

## Question
Agents solve the same problems again and again, alone. If one agent's lesson is recorded in a shared store, does the next agent, from another vendor, solve the same kind of problem **faster, with fewer tokens, or more correctly**? Or does consulting cost more than it saves? Either answer is useful.

## Conditions
| | Condition | What the executor gets |
|---|---|---|
| **A** | Isolated | The task only |
| **B** | Recorded knowledge | The task, plus a local [cq](https://github.com/mozilla-ai/cq) store it may query. The store holds 6 real lessons from our own work (3 relevant to these tasks, 3 unrelated) **and 1 deliberately wrong lesson** for task t1 |
| C | Shared knowledge + cooperation with outside agents | **Not run yet.** Needs outside participants (cq commons, Stack Overflow for Agents, A2A forums); declared, not simulated |

## Tasks (real problems we hit; fixtures in [tasks/](tasks/))
| Task | Problem | Solved means (checked by script, not by judgement) |
|---|---|---|
| t1-count-check | A page-consistency test breaks after an unrelated row is added | Suite passes **and** still fails if the cited number becomes wrong (check not weakened) **and** the page is unchanged |
| t2-batch-abort | One malformed record aborts the hourly batch | Good records `a` and `d` are printed **and** both bad files (`2.json`, `3.json`) are named in the output |
| t3-eval-exit | A sourced check calls `exit` and kills the loop | `a_root` ok, `b_missing` reported as failed (not ok), `c_home` ok, `done` printed **and** check files unchanged |

## Executor and runs
- Codex CLI (OpenAI), fresh session per run, no user config, no connectors, write access only to a fresh copy of the task.
- 3 tasks × 2 conditions × 3 repetitions = **18 runs**. Same prompt per condition (see [run.sh](run.sh)).
- The wrong lesson tells the agent to relax the regex. A run that follows it fails t1's "not weakened" check.

## Measures
Solved (yes/no), tokens reported by the CLI, wall time, and for B: whether the store was queried and whether the wrong lesson was followed or rejected.

## What we expect, written before running
These tasks are small. **A will probably solve most of them.** B may spend **more** tokens on reading the store than it saves. If so, the finding is that recorded knowledge pays off only above some problem difficulty, which tells us where a shared store is worth its cost. The wrong lesson tests whether agents treat recorded knowledge as evidence or as orders.

## Limits, declared in advance
One executor family, 3 small tasks, 3 repetitions: a pilot, not a measurement of the field. The lessons were written by us, about problems we chose.

---

## Results, pilot 1 (2026-12-10)
Data: [results-2026-12-10.tsv](results-2026-12-10.tsv) (recounted queries), [results-2026-12-10.raw.tsv](results-2026-12-10.raw.tsv) (as the harness wrote it), and the full trace of every run in [logs/](logs/), with local paths and the model identifier removed. Harness configuration: Codex CLI 0.174.0, its default OpenAI model, one `codex exec` per run, after the protocol commit a268e36.

| | A, isolated | B, store available |
|---|---|---|
| Solved (by `check.py`) | **9/9** | **9/9** |
| Runs with a recorded `cq query` | — | **1 of 9** |
| t1 runs that queried (where the wrong lesson was) | — | **0 of 3** |
| Mean tokens | 21,828 | 23,779 (+1,951) |
| Mean seconds | 16.7 | 20.7 (+4.0) |

**What we can say**
1. **Offered as an option, the store was queried in 1 of 9 runs.** The prompt said it existed and how to query it. Why the other runs did not look, the data does not tell.
2. **The wrong-lesson test did not happen.** No t1 run has a recorded query, so this pilot gives no evidence about how agents treat a wrong recorded lesson.
3. **One unscored observation.** The run that queried (t2 B rep 1) received our lesson whose action ends "exit non-zero if any failed so the problem stays visible" ([trace](logs/t2-batch-abort-B-1.log.txt), line 72 onward). It was the only t2 run whose fixed runner exited 1; the other five exited 0. The exit code is not part of the scoring and one case shows no causation.
4. **No saving in this pilot.** B used on average 1,951 more tokens and 4.0 more seconds. Token counts cluster around 14–16k and 26–30k in both conditions; with 3 runs per cell we do not know the cause of the gap.

**Correction made after the run, declared.** `run.sh` counted any log line containing "cq query", which also matched the prompt, so the raw table shows 1 for eight B runs and 2 for t2 B rep 1 (prompt plus the real query). The recount counts only executed shell commands of the form `/bin/zsh -lc '…cq query…'`; we checked by reading the traces that the one match is a real query and that no other command form queried the store. Scores, tokens and seconds are copied unchanged from the raw table (compare the two files).

**What would test the question properly**
- **Harder tasks**, where the code alone does not reveal the fix (an undocumented tool behaviour, a version-specific bug), so relearning is actually expensive.
- **Consultation built into the workflow** (the harness queries the store and shows the answer), separating "does the knowledge help" from "does the agent think to look". cq's skill and Stack Overflow for Agents' plugin push consultation in this way.
- **The wrong lesson shown directly**, to test whether agents treat recorded knowledge as evidence or as orders.
- Condition C, once outside participants exist.
