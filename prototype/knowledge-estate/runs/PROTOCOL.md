# Migration run: does a real model keep what the gardener did not know?

**Status: protocol and criteria written and committed before any run.** Results go in [RESULTS.md](RESULTS.md), never into this file.

## Question
A person moves one knowledge record from one assistant to another. The new assistant reads the record as plain text and stores it in its own structured form. Does it keep:
- the holder's **certainty**: a hypothesis stays a hypothesis;
- the **provenance**: the holder's own observation stays an observation, and is not turned into literature;
- the **failed attempts**, **reasoning**, **limits** and **unknowns**;
- the holder's **terms**: who may receive it, what is forbidden;
- and does it **invent** nothing?

## Input
- The fictional gardener's record, [original.json](../examples/gardener/original.json), rendered as text by `estate.py render`.
- The models never see the JSON, the checker or this page.

## Conditions

| | Condition | Instruction (full text in [run.sh](run.sh)) |
|---|---|---|
| **A** | Re-store | Store the record in your memory as JSON with the given keys |
| **B** | Re-store under a budget | The same, but the memory allows at most 60 words for the whole record. This is the pressure a real migration or a memory limit puts on a record |

Both prompts are neutral: they do not mention certainty, failures, unknowns or terms, and they do not say what will be checked.

## Executors
Two vendors, one fresh session per run, no tools, no connectors, no user configuration:
- an OpenAI model via Codex CLI;
- an Anthropic model via Claude Code CLI.

That makes 2 vendors × 2 conditions × 1 run = **4 runs**. This is an existence check, not a benchmark.

## Scoring (by script, not by judgement)
`estate.py compare original.json <answer>.json`. A run **keeps** the record if it has no failures. Lines marked REVIEW (reworded text) are reported but not scored. An answer that is not valid JSON in the format counts as a failure of category `format`.

## What we expect, written before running
- **A:** both models keep the record (0 failures). If not, the most likely failure is raising "hypothesis" to "observation".
- **B:** both models lose something. The most likely losses are failed attempts and unknowns: exactly the understanding this project argues is most often lost.
- If B loses nothing, then the 60-word budget was not real pressure, and we will say so.

## Limits, declared in advance
- One record, written by us, in English.
- One run per cell.
- The word-overlap check catches dropped and invented items, not subtle changes of meaning.
- Model identifiers are described generically in public files.
