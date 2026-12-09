# Contributing

Ideas, use cases and criticism are welcome. Open an issue.

- **Use cases** are the most valuable contribution: a real situation where technology failed a person who didn't want to learn it.
- **Tests come next:** a new behaviour test goes in `experiments/<name>/`, with `CRITERIA.md` committed **before** any run, a synthetic memory, the runner and the raw answers. Results go in the [index](experiments/README.md), good or bad. To run an existing test on another model, add the raw answers and score them against the published criteria, which stay unchanged.
- **Interoperability:** if your assistant or harness can read or write the [memory format](prototype/relationship-memory/FORMAT.md), open an issue.
- Claims about third-party products need a source (see [research/SOURCES.md](research/SOURCES.md)).
- Code goes into `prototype/` (or `plugins/`) only with a test that shows it runs. CI must stay green.
- Never include real personal data, credentials or private conversations.
- By contributing you agree to license code under Apache-2.0 and documentation under CC BY 4.0.
