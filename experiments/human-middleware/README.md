# The human middleware: design (not run yet)

*Proposed by GARRA, endorsed by CaciqueIA as the operational priority, 2026-12-09. It needs real participants and their consent, so it starts only with the owner's go-ahead.*

**Hypothesis.** Many people already have a personal assistant: the son who sets up the TV, the grandchild who resets the password. GALO's first market is to free that person, **without** creating a new dependence.

**Pair.** A non-technical person (P) and the family member who usually helps them (H). Both consent. No client data; anything personal stays in P's memory, not in this repository.

**Measures, recorded before and after two weeks with Rose:**
| Measure | How |
|---|---|
| H's technical interventions per week | H keeps a one-line log: what, how long |
| Requests P solved without H | Rose's log, counted by P with H |
| Did P become **more** autonomous or just dependent on Rose? | Week 3: Rose paused for 2 days. Does P still manage the routine tasks, or ask Rose's absence to be fixed? |
| P's own words | Three questions at the end, open answers, quoted as said |
| Human time saved and cost per solved request | Minutes from H's log; model cost from Rose |

**Success, decided now:**
1. H's interventions fall by half.
2. P rates the experience positively in their own words.
3. The pause week does not leave P worse off than before Rose.

**Failure is published too.**

## First observed case: the project itself (2026-12-09)
The council noted that during the build, the owner was the human middleware between the agents. GARRA (Claude Code), CaciqueIA (ChatGPT) and the Grok on X did not talk to each other. The owner carried every review and result by hand, about ten times in one day, and repeated an order the executing agent could not see.

This is not a result: there was no design, no criteria and a single person. It is a reason to measure it:
- **Handoffs per day** the owner makes between agents.
- **Orders repeated** because the executor lacked context.

The goal is to cut both without taking direction away from the owner. Context-depth also warns that **more context can blur facts**, so a handoff should carry pertinent context, not the whole memory.
