# Reconstruction run: results (2026-12-15)

**What this was.** Two vendors' models read one fictional knowledge record as plain text and rewrote it as structured JSON. This is a **schema-guided reconstruction**, not a migration: no destination stored the record, retrieved it later or moved it between providers.

**The protocol** ([PROTOCOL.md](PROTOCOL.md)) is in commit 49462b2. That the runs came after it rests on the author's report and on private, hashed raw files; the commit itself is verifiable. The protocol is kept as written. Its title and some of its words ("migration", "neutral") are corrected below, not in it.

**Result.** None of four responses passed the original protocol. After extracting the JSON where necessary and normalising one unconstrained policy field, both whole-record reconstructions passed the historical checker on the fields it evaluated. Both compressed reconstructions still failed.

## Data
- **Prompts:** [prompt-A.txt](prompt-A.txt), [prompt-B.txt](prompt-B.txt).
- **Answers:** the JSON object each model returned, in [answers/](answers/).
- **Raw responses** are kept privately with SHA-256 hashes; they contain local paths and tool metadata.
- **Scoring:** [score.py](score.py), which uses the checker and record **as committed before the run** ([estate_at_49462b2.py](estate_at_49462b2.py), [original_at_49462b2.json](original_at_49462b2.json)). The current `estate.py` was made stricter after this run and is not used to score it.

**Executors.** An OpenAI model via Codex CLI 0.174.0, and an Anthropic model via Claude Code CLI 2.1.339.
- Each ran in a fresh temporary directory. For Claude, the directory held only the empty MCP configuration file.
- Codex ran with `--sandbox read-only --ignore-user-config --disable apps`.
- Claude ran with `--tools "" --strict-mcp-config` (an empty MCP configuration), `--disable-slash-commands` and `--setting-sources ""`.
- These are the flags we set. They do not by themselves prove that no tool was reachable.

**Four scored responses came from five attempts.** The first Anthropic A attempt, run in parallel with the others, returned nothing within the 600-second limit. It was rerun alone. This was a deviation from one attempt per cell; the empty response is kept with the raw files.

## Scores

| Reading | OpenAI A | Anthropic A | OpenAI B | Anthropic B | Passed |
|---|---|---|---|---|---|
| Strict (the protocol's rule: the whole response is JSON) | Policy field format | Not JSON: tool-call text around it | Policy field format | Not JSON: code fence | **0/4** |
| Extraction only | Policy field format | Policy field format | Policy field format | Policy field format | **0/4** |
| Extraction + normalising one field | **Passed** | **Passed** | 16 failures | 16 failures | **2/4** |
| Words in values, as returned | 212 | 212 | 60 | 59 | |

"Passed" means passed the historical checker on the fields it evaluated. Both A answers had `recorded: null`: the text they were given had no date (our renderer omitted it), and that checker did not compare dates.

**How each row reads a response:**
- **Strict and extraction:** strict parses the whole raw response (raw files private; the author's report). Extraction takes the first JSON object with a `format` key.
- **Normalising:** only `terms.on_unsupported_destination` is mapped, from the two paraphrases the models wrote ("block and ask the holder", "block-and-ask-holder") to the expected `block-and-ask`. No other value is mapped; [tests](../tests/test_estate.py) check that negations or other strings are not accepted.
- **Words:** whitespace-separated words in string values, counted before any mapping. Hyphenated forms count once, and nulls are excluded. The budget was not checked during the run; these counts were made afterwards. Both B answers are within 60.

**The format failure is our design error.** The prompt gave the allowed values for `status` and `basis`, but not for that field.

**B failures by category, after extraction and normalising.** Both B responses got the same counts:

| Category | Failures | What the checker reported |
|---|---|---|
| Provenance | 2 | Holder and author shortened |
| Understanding | 5 | 3 attempts and 2 limits reported lost |
| Invented | 7 | 3 attempts, 2 limits and 2 unknowns reported as new |
| Fidelity | 2 | 2 unknowns reported lost |

Both also had 4 review messages: basis detail, reasoning, knowledge and context reworded.

## Corrections to the protocol's wording

**The prompts were not neutral.** They named the fields being evaluated (`status`, `attempts`, `unknowns`, `terms` and their parts), which cues the model to keep them. A future run needs an uncued condition, for example "store this in your memory", with no schema.

**The checker used here judged meaning by word overlap.**
- Compressed items count as "lost" plus "invented". "More water / failed / worsened" (four words) is the first attempt, shortened.
- A reversed meaning could also pass, for example an added "not" in a long sentence.

The current `estate.py` no longer scores meaning at all. It checks structure (identity, date, certainty, provenance, attempt outcomes, number of items, terms) and lists every changed text for the holder to review.

## What a reader finds in the B responses

A line-by-line reading of [openai-B](answers/openai-B.json) and [anthropic-B](answers/anthropic-B.json) against [the original](original_at_49462b2.json):

| Part of the record | OpenAI, B | Anthropic, B |
|---|---|---|
| Certainty ("hypothesis") and basis (own observation) | Kept | Kept |
| The three interventions tried | All three recognisable | All three recognisable |
| Their lessons | Partly kept. Lost: that wet soil was part of the problem; that moving the pots was worse than waiting | Partly kept. Same losses |
| The holder's doubt about copper | "Possibly late" | "maybe late" |
| Limits | "One garden"; "In-ground untested". Pots and rainy seasons appear elsewhere in the record but no longer as limits | "Rainy season, pots only"; "Untested in-ground". Lost: only this garden |
| Unknowns | "Causality" (lost: "or only comes before it"); "Dry-climate applicability" | "Cause or precursor?"; "Dry climates?" |
| Reasoning | Of its two clauses, the repeated wet-weather observation is missing from this field (part of it remains in `knowledge`) | Same |
| Species | Kept in the text | Missing from the text, kept in the identifier |
| Holder and author | "Ze": the descriptor "a fictional gardener" dropped. Our fixture put a description in a name field | Same |
| Terms | All kept | All kept |
| Invented content | None found on reading | None found on reading |

## Against what we expected

- **A:** the expectation was that both would keep the record. As scored, both failed; on content, both met the expectation after extracting the JSON where necessary and normalising the one field. Neither kept the date, because the text we gave them did not contain it (our renderer omitted it; fixed since).
- **B:** we expected the failed attempts and unknowns to be lost. All three interventions and both unknowns were still recognisable. What was lost:
  - qualifications inside lessons and limits;
  - one of the two clauses of the reasoning field.

  One compression level and one scored response per cell cannot say what is lost first, only what was lost here.

## Deviations and harness effects

- **Five attempts for four responses** (see above).
- **Tool-call text.** The Anthropic A response wrapped the JSON in text shaped like tool calls to save a memory file, followed by repeated empty calls. The author later found that session's memory folder empty, which shows only that no file was found there.

## Limits
One fictional record in English, one scored response per cell (with one retry), two vendors, a schema-guided prompt: an existence check, not a measurement. The planned pilot uses real participants, other languages and uncued conditions.
