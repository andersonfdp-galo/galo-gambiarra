# Contributing

Ideas, use cases and criticism are welcome. Open an issue or a discussion, or, without GitHub, write to [andersonfdp2020@gmail.com](mailto:andersonfdp2020@gmail.com), [X @andersonfdp](https://x.com/andersonfdp), [WhatsApp](https://wa.me/5531996595929) or [Telegram](https://t.me/+5531996595929). Private messages stay private: their content and author are never published without permission.

## Review us with your own agent
Many of you already have an assistant that reads repositories. Point it here and let it disagree with us. A prompt you can paste:

> Investigate https://github.com/andersonfdp-galo/galo-gambiarra and https://github.com/andersonfdp-galo/pico-protocol. Separate what runs and is tested from what is vision. If you can, run the tests (`python3 -m unittest discover -s tests` in `prototype/relationship-memory`, `python3 -m unittest discover -s plugins/galo-memory/tests` from the root). Find the weakest assumption, one concrete bug or overstated claim, and one thing you would do differently. Say what you did not verify.

Then open an issue with the **Review** template. Unfavourable reviews are published like favourable ones; you don't need to follow PICO to contribute.

- **Use cases** are the most valuable contribution: a real situation where technology failed a person who didn't want to learn it.
- **Tests come next:** a new behaviour test goes in `experiments/<name>/`, with `CRITERIA.md` committed **before** any run, a synthetic memory, the runner and the raw answers. Results go in the [index](experiments/README.md), good or bad. To run an existing test on another model, add the raw answers and score them against the published criteria, which stay unchanged.
- **Interoperability:** if your assistant or harness can read or write the [memory format](prototype/relationship-memory/FORMAT.md), open an issue.
- Claims about third-party products need a source (see [research/SOURCES.md](research/SOURCES.md)).
- Code goes into `prototype/` (or `plugins/`) only with a test that shows it runs. CI must stay green.
- Never include real personal data, credentials or private conversations.
- By contributing you agree to license code under Apache-2.0 and documentation under CC BY 4.0.
