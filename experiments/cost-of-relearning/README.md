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
