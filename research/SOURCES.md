# Sources and verification status

Evidence grades follow [PICO](https://github.com/andersonfdp-galo/pico-protocol/blob/main/PROTOCOL.md): **F1** document · **F2** public source / third-party information · **F3** inference · **F4** interpretation · **F5** gap.
**F1 proves that a document says something, not that the thing works as described.** Nothing below was tested by this project unless the row says so.

Primary sources were checked independently by Codex on 2026-12-07 (all pages accessed that day); the FCC record was downloaded from fcc.gov and read by both Codex and GARRA.

| Claim used in this repository | Primary source | Grade | Status |
|---|---|---|---|
| Grok for Builders invites developers and open-source maintainers; early access, contact with the team, Ultra subscription for accepted participants | [grok.com/builders](https://grok.com/builders) | F1 | Verified (announcement). Our application (2026-12-05) does **not** mean acceptance |
| Grok Bot: an agent with its own cloud computer, coordination between bots, routines | [Introducing Grok Bot](https://grok.com/news/introducing-grok-bot) | F1 | Officially documented. **GALO integration not tested** |
| Grok Bot marketplace of reusable bots (templates) | [grok.com/marketplace](https://grok.com/marketplace) | F1 | Officially documented |
| Grok Bot 1.0: proactive agents working with tools and teams | [Grok Bot 1.0 page](https://grok.com/news/grok-bot-1-0) dated **2026-11-11**; [official video](https://www.youtube.com/watch?v=VQBtarB3P9o) published **2026-12-03** | F1 | Verified. Two dates, two documents: do not merge them |
| Grok Bot **Template** Rewards Pilot (not "Creator Rewards") | [Help page](https://help.x.com/en/using-x/grok-bot-template-rewards-pilot), [terms](https://legal.x.com/en/grok-bot-template-rewards-terms) | F1 | Verified: by invitation, discretionary rewards, US-only per the page. **No revenue is expected or promised** |
| FCC authorization of a SpaceX constellation of up to 1,000,000 satellites intended as orbital data centers ("Starmind"), 500–1,002 km | [FCC DA 26-1273](https://docs.fcc.gov/public/attachments/DA-26-1273A1.pdf), adopted and released 2026-11-25. Earlier: [DA 26-113](https://docs.fcc.gov/public/attachments/DA-26-113A1.pdf) (2026-02-04) only accepted the application for filing | F1 | Verified. **Granted in part, deferred in part, with conditions.** An authorization is not a deployment, and the document does not link the system to xAI |
| OpenAI "Dots": a persistent personal agent with its own cloud computer; optional access to a local computer through the ChatGPT desktop app (off by default, the computer must stay online); receives memories and recent context from ChatGPT and can create its own; **users cannot view, delete or edit individual dot memories** (deleting the dot is the only way) | [Dots privacy, security and safety FAQ](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs), [Getting started with your dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) (accessed 2026-12-07) | F1 | Documented. Not tested by us. No official way found for a dot to message a specific existing ChatGPT conversation (F5) |
| Local-first software: seven ideals, including offline work, multi-device sync and the user's ultimate ownership of data | Kleppmann, Wiggins, van Hardenberg, McGranaghan, [*Local-first software: you own your data, in spite of the cloud*](https://www.inkandswitch.com/local-first/), Onward! 2019 | F1 | Reference for GALO's offline continuity |
| Connecting automatically to existing chat sessions of other vendors, or exporting a platform's native memory in full | — | F5 | **Gap.** Bots working in groups do not show interoperability with other vendors' sessions. To be tested, not assumed |
| "Most people are not early adopters" | Conceptual statement; **not** a statistic (the "99%" is a figure of speech) | F4 | — |

## How to propose a correction
Open an issue with the claim, the primary source and the date you accessed it. A third-party post can point to a source; it is not the source.
