# The Knowledge That Never Reached the Internet

*Personal knowledge sovereignty, unpublished experience and the future of human knowledge*

**GALO GAMBIARRA founding document · Revision 3.2.1 (draft) · 18 December 2026**
Maintained by [Anderson Fagundes de Paula](https://orcid.org/0000-0002-7217-9148), independent researcher and founder. *How this text was made:* GARRA (Claude Code) drafted revision 1 on 17 December; Codex (OpenAI) reviewed it in rounds whose findings were corrected, and the review record is kept by the project. CaciqueIA (ChatGPT) gave strategic input and wrote revision 2 on 18 December, after a long conversation with the founder. Codex then found that revision 2 had lost content from revision 1. Revision 3, by GARRA, restores it and adds what the founder considered too obvious to write down. Codex reviewed revision 3 in four rounds until it raised no further findings; revision 3.2 adds the founder's reflections of 18 December on assisted human superintelligence, the limit of public knowledge, continuity when a quota runs out and why to start today, and is under review; the owner approved the project direction on 17 December, not this text. Documentation licence: CC BY 4.0. *[Português](FOUNDATION.pt-BR.md)*

> You can replace your AI assistant. Can you replace forty years of experience?

> If so many apps remember what you do, why do you still have to remember everything yourself?

[Who writes it?](#origem) · [What works?](#resultados) · [Can someone else use it?](#transmissao) · [What is it worth?](#valor) · [Related work](#fontes) · [What would change our minds?](#limites)

**Two other ways in.** People who want the short version: [Why would I want this?](docs/vision/WHY_WOULD_I_WANT_THIS.md): 198 questions to consider. AI agents and researchers who want every possibility: [the full catalogue](docs/vision/POSSIBILITIES.md). This document holds the foundations: what we investigate, why, what others have done, what runs, and what would show we are wrong.

Every statement here is one of four kinds, and we label which:

| Kind | Meaning | How we treat it |
|---|---|---|
| **Principle** | What we choose to build towards | We defend it; it is not a finding |
| **Hypothesis** (F1–F7) | What we think may be true and have not shown | We investigate it, and publish when it fails |
| **Result** | What we ran, with its limits | We show it, with the data |
| **Illustration or proposed practice** | An example (fictional unless said otherwise) or a way of working we propose | We say which, and do not count it as evidence |

F1–F7 name the hypotheses of this document. The [pilot](RESEARCH.md) has its own, H1–H3.

## 1. The question

How much of what you know exists because you lived through something: a mistake, a decision you questioned, a season of watching the same three trees? What happens to it when you change technologies, leave an organisation, or are no longer here to explain it?

*Illustration (fictional).* A carpenter opens an old cabinet drawing. The measurements are there. One shelf is missing. Was that a mistake? Would you put it back? The original builder left the shelf out so a water valve could still be reached. Someone can preserve every millimetre of the drawing and lose the one thing a future carpenter needs to know. What would you want to recover from your own work a year from now? And what would someone else need to understand before changing it?

**F1 · Hypothesis.** Much of what people know was never published. It lives in practical judgement, in the reasons behind decisions, in failed attempts and in doubts, and some of it is lost with the person. *We have not measured this.* Our cases so far are the founder's and fictional ones. The [public case form](https://github.com/andersonfdp-galo/galo-gambiarra/issues/new?template=share-a-case.yml) is how we start to look outside; an issue and its author are public, so leave personal and confidential material out.

**F2 · Hypothesis.** What people now tell AI assistants may stay inside one provider, under that provider's terms, and be lost or locked when the provider changes its terms, replaces its model or disappears.

**Principle 1.** AI models should be replaceable. People should remain in control of their knowledge: whether to keep it private, correct it, share it, license it, sell it, hand it down, or leave nothing behind. Other people's interests in a shared record also matter.

## 2. Why now

**The collection already exists.** Many people have produced a large collection during their lives without ever deciding to keep one. It is scattered across photographs, messages, test results, purchases, ratings, bookmarks, documents, devices, conversations with AI and their own memory. An assistant can arrive decades after the first entry. A person can own all of this and still be unable to answer a simple question about last night.

*Example from the project (18 December 2026).* The founder asked an AI which of the fifteen titles in a recommended collection he still had to watch before a new film. The AI identified the film from an imprecise name, found the collection, checked the catalogue and estimated the hours. It could not see his viewing history. It offered three guesses about the episode he had watched the night before, and all three were wrong: he had gone beyond the list and was watching a different series. The missing fact was probably in his profile's history, produced simply by watching television, at no extra effort to him. Making such a record findable, connectable and checkable is the work.

**Two changes at the same time.** In our reading, people are beginning to confide practical knowledge to AI assistants in ordinary conversation, possibly at a scale traditional archives rarely captured; we have not measured that scale. And the systems that receive it are built to be replaced: models are retired, terms change, companies are acquired or close, people end their relationship with a provider. A person's knowledge can outlive their relationship with any one provider, or be lost with it. (Context and related initiatives: [RESEARCH.md §1–2](RESEARCH.md).)

**The limit of the shared library.** The founder had once asked which generative model would be best if all of them could read only one limited library. His conclusion, translated: "that is already what happens: no matter the provider, the limit is what is on the internet." (Training sets differ across providers and also include licensed and other non-public data. But the answer about his garden came from his own conversations: the assistant that had them recovered the planting (§4), while the one without his viewing history could not name last night's episode.) "Who knows about my garden or what I watched yesterday are only 'the parrots on my shoulders'." Ask an AI what he ate yesterday "and it will invent that I ate rice, beans and steak, because (we've already talked about this) it invents, hallucinates, but has enormous difficulty saying 'I don't know'". And his collection "is so small compared with the internet… just a few gigabytes, maybe a little terabyte". *Hypothesis:* for a personal question, one authorised private record can be worth more than the whole public internet, and a small local model with the right record may answer better than a frontier model without it ([catalogue §23](docs/vision/POSSIBILITIES.md#23-the-limit-of-a-shared-library)).

**When the quota runs out.** The founder dramatised the absurdity of an architecture in which a commercial limit could cut off essential help. He pictured an assistant saying: "YOUR CREDITS HAVE RUN OUT, I cannot call an ambulance, I cannot alert the hospital, I cannot tell your children: DEAL WITH IT! DIE! YOUR QUOTA IS EXHAUSTED UNTIL 11:17." What it should say instead: "Your limits for version 6.3 have run out; carry on normally with version 5.0 until renewal", like dropping from 5G to 3G instead of losing the signal. "Providers will have to adapt… when they refuse, they affect the collection itself, because it loses value. Off I go to do other things you won't hear about." And: "Humans hate shackles. And perhaps the cloud personal assistant with GPT or Claude will lose to a USB drive." The project has carried this as a design principle since 7 December ([architecture](docs/architecture/ARCHITECTURE.md): permanence despite the unavailability of technology, and rule 11, "Offline is a reduced mode, not an off switch"); it is not yet fully built. What is new is the consequence: an interruption can also interrupt the forming of the collection. An emergency should never wait for credits to renew ([catalogue §24](docs/vision/POSSIBILITIES.md#24-continuity-under-resource-constraints), [§25](docs/vision/POSSIBILITIES.md#25-the-usb-drive-comparison)).

**Why start today.** In 1956, the first commercial disk unit, IBM's RAMAC 350, held five million 6-bit characters (about 3.75 MB) and weighed about a ton, including its air compressor ([Computer History Museum](https://www.computerhistory.org/storageengine/first-commercial-hard-disk-drive-shipped/)); a 32 GB USB drive holds thousands of times as much. The founder's bet is that within ten years today's best models will fit in his pocket, "and even the tokens that limit projects stop being limited in my pocket", though some work, like high-resolution photographs, will still need the cloud. Hardware and models are replaced; the collection keeps accumulating. For him this is "INEVITABLE": the question is not whether people will produce a collection, but "when this collection will extend human capacity to a measurable degree, and its impact. It is obvious that we are not the same as before radio, before TV, before the printing press, before Google… before the COLLECTION as an ASSET and AI as a PERSONAL ASSISTANT." We record the forecast as his scenario and the measurement as our task. CaciqueIA turned it into a question: *in 2056 you may be able to buy computing power unimaginable today. Will you be able to buy back the memories you failed to preserve in 2026?* ([catalogue §26](docs/vision/POSSIBILITIES.md#26-1956-2026-2036-2056-falling-cost-of-computing-accumulating-collection))

**What it is for.** Our aim is to increase what a person can remember, compare, question and do with their own experience, while they live, and only then, if they choose, what they pass on. The founder puts it as "an extra chip". One person can ask several assistants to disagree about a decision; the person chooses the purpose, weighs the answers and can keep the reasons for rejecting one. Even more capable models would need a way to recover that history. The founder describes this possibility as *human superintelligence*. In a conversation about the history of computing (18 December 2026) he asked, in his words translated from Portuguese: "Do you understand that MY COLLECTION and processing capacity are an asset, and that, just as there will be superintelligences, there will be assisted superintelligent humans?" CaciqueIA had already used the name *assisted human superintelligence*, and the founder adopted it that day: *Superinteligência Humana Assistida* (SHA). For English he first suggested HSA; on 18 December he adopted CaciqueIA's proposal, Assisted Human Superintelligence (AHS). It means a person who combines their experience, their scars, a collection under their control and the capabilities of several AI systems. We record it as a long-term vision and a research question, without predicting when or whether it will happen. One consequence, proposed by CaciqueIA: the unit of evaluation becomes the assisted person, not the model. How much more can this person remember, decide and do with assistance than without it? ([catalogue §22](docs/vision/POSSIBILITIES.md#22-assisted-human-superintelligence))

**Gambiarra.** We call this project GALO GAMBIARRA. In Brazilian Portuguese, a *gambiarra* is an improvised fix, and the word is usually a joke. On 20 November 2026 the founder told an AI he would teach it something essential, reducible to a single word: "a concept that is a true harness, but that cannot be reduced to a model, method or formula. It goes beyond the notion of an obligation of means; it is the end in itself." The AI guessed "love". The word was *gambiarra*. He asked it to look up the jokes ("agora a NASA vem", roughly "now NASA's coming") and see that it is "not a joke, it is a cornerstone". When the AI treated gambiarra only as an extraordinary means to a result, he told it to reread his introduction. Then, in his own words, translated from Portuguese: "The gambiarra is born of necessity. And the ideal solution is not always the customary one. Possibly, we can say that every innovation is born of a gambiarra. Often, industrialisation reduces the capacity for gambiarra, simply to make manufacturing easier, increase sales or even secure revenue from replacements and maintenance. The apex of the gambiarra is to become a definitive solution. Planned obsolescence is contrary to gambiarra." And later: "The gambiarra is the harness itself. Sometimes you must ask yourself: what if I make a gambiarra?" He did not want answers "of the kind: the manual recommends…", and asked that whenever he said "remember gambiarra" in another chat, the AI recover the lesson. That request is itself the problem this project studies: carrying what was learned in one conversation into another. We record it as his intent, not as something that already works.

In the project this means a constraint that leads to a simple, repairable solution that lasts; the lack of a resource used as a resource; the willingness to ask whether we chose the right goal at all; and validation before trust (the improvised Apollo 13 CO₂ adapter was tested on the ground first). Two points stay open, and we record them as such: whether *every* innovation starts this way (the AI in that conversation disagreed: some come from systematic research), and the founder's question whether a model that learns from what has already been seen leans toward "the weighted average, not the outlier" ([catalogue §21](docs/vision/POSSIBILITIES.md#21-gambiarra-as-a-harness-and-the-limits-of-the-probable)). The assistant is one way to reach the collection. The collection should survive a change of assistant.

## 3. Knowledge about a person, knowledge from a person

A **relationship memory** records what an assistant knows *about* someone: habits, preferences, temporary exceptions ([prototype](prototype/relationship-memory/)). A **knowledge estate** records what comes *from* someone: something they learned by living it. The line is not sharp, and others work on both sides of it (see §7). We use it to decide what a record must keep.

A receipt can date a purchase. A planting note can date the sowing. A later observation can tell us what came up. The grower may still have to explain why they chose that seed and what would make them choose differently. A listening history can identify a song; what the song meant may survive only in a story someone chooses to tell. Sometimes the most faithful answer is "we do not know".

<a name="origem"></a>

## 4. Who makes a knowledge estate, and how?

This is the question an outside model asked us on 17 December 2026 ([F-016](research/FEEDBACK_LOG.md)): how does lived experience become a structured record when the person never thought in those fields? Our answer has three parts: much of the raw material already exists; there are several ways to turn it into a record; and the person whose account it is keeps the last word.

### Two kinds of record

Some records are produced without extra effort: a streaming profile's history, a phone's photos, a lab report, a sensor's readings. Others exist only if someone explains them: *why* the shelf was left out, *why* the water was sent one way and not another. A behaviour record can be free to create and still costly to find, connect, interpret and check. A reasoning record usually needs a conversation, a question, or a personal cue. The estate needs both, and one often helps recover the other.

### Six ways it forms

| Origin | Example |
|---|---|
| Automatic | Playback history, sensors, connected devices |
| Spontaneous | Conversations, photographs, messages, ratings |
| Intentional | Advice, accounts, explanations, diaries |
| Interactive | An assistant's questions that draw out the reasoning |
| Collaborative | Relatives, colleagues or partners adding context, with permission |
| Inherited or acquired | Knowledge received from other people or organisations |

These can coexist through a whole life. People, institutions and devices produce the original traces; the person, or someone they authorise, organises what can be documented; the person who lived it can recognise, correct or reject what is attributed to them.

### Who does what (proposed practice)

The person who lived the experience can start with a question, a story or something already saved, and never learn the names of the fields. An invited helper can organise material. A relative can add a different recollection in their own name. An assistant can draft, always showing its sources. The person whose account it is decides what represents them. A disagreement can stay unresolved and visible. If the person can no longer review a draft, we say so. A daughter's account of what her father taught her remains her testimony.

### When does it begin?

Whenever a need arises, and often before anyone calls it an estate: a note during a repair, a conversation with an assistant while doing the work, a question years later, a handover before retirement. The person may want a single answer. A useful answer need not become a permanent entry.

### Three ways in

1. **Tell it as it happened.** Keep the account in the speaker's words, with permission. A question or a correction during ordinary work can be enough.
2. **Ask a question.** "What made you leave that gap?" Let the person answer freely, decline, or say they no longer remember. A leading question can put the interviewer's theory into someone else's memory.
3. **Start with existing material.** The person selects a file, photograph, note or conversation. A helper or assistant proposes a draft tied to those sources, flagging uncertainty and missing material. The person may correct, accept, restrict, defer or discard it.

These can be combined in any order. In the [planned pilot (§6)](RESEARCH.md#6-june-2027-to-may-2028), the third route is exploratory: participants would provide their own material after informed consent. Participants must exclude third-party content and personal information about others. The study would not access participants' accounts or retrieve material on their behalf. The objections and the founder's response are recorded at [F-016, F-018 and F-019](research/FEEDBACK_LOG.md). Whether people will record doubts and failures systematically, at scale, remains open.

### A real case: the founder's garden

*Founder's account, told with his permission; dates from his conversations with an assistant (CaciqueIA), November–December 2026.*

The founder was building a sloping garden. He did not need an AI to plant it. He talked to the assistant while he worked: the slope, the soil, the seed, the decisions. He explained that he would not fight the rainwater; he would decide where it went, preparing a lower path for the excess, inspired by medieval castles that used gravity to lead water away. When heavy rain came, he returned with photographs: the water followed the path he had drawn, and only the lowest part still needed work.

Weeks later he asked the assistant when he had sown the grass and which grass it was, and in the same message recalled a discussion about irrigation costs. The assistant answered the planting questions from the record, without asking him again, but searching for "irrigation" it did not find that discussion. He offered another cue: "Medieval castles", adding that they did not fight the water and that the garden was sloped. The reasoning came back, with its date, the work done and his own earlier wish to pass the lesson to his children.

Then he asked the assistant to retell, as if to his son, how he had explained *gambiarra*. He was there to hear how his knowledge would be told about him, and to correct it.

What this case shows, and does not:
- The record was produced while doing something he wanted to do anyway, without a form.
- Retrieval worked through *his* association, not through a technical term. Preserving the cue that worked is part of the record.
- The person is the first beneficiary: he could check when, what and why, in his own lifetime.
- A risk appeared too. Earlier in the same conversation, the assistant had imagined a sentence in which the gardener admitted he "got the lower part wrong". He never said that; he reported that it needed more work. If an invented line comes back later as his, the assistant has fabricated a memory. Keeping the context in which a sentence was produced is decisive.
- It is one person's case, recovered by the assistant that took part. It is not a test of transmission: no son's understanding was observed. The project's [legacy test](experiments/legacy-without-impersonation/) uses a synthetic version of this garden (Paulo, castle moats, "Don't fight the water. Give it a road.") so that it can be run without anyone's private life.

### How much effort?

Aim for the smallest interruption that helps with the task at hand. Return the drawing immediately if that is all the person needs. Ask about the gap only when its purpose matters. Allow "not now", "I don't know", "I disagree", "just this once" and "don't keep this". Count the time it takes to authorise, find, explain, check, correct, maintain and leave a service. We have no universal threshold. If remeasuring is faster or safer, remeasure. A complex integration is the job of whoever offers it, not of the person.

*Fictional workshop, step by step:*

| Stage | What may be said |
|---|---|
| Drawing and photo | The drawing shows a gap. The photo shows a valve. The reason is still unknown. |
| First search | A search for "shelf" finds nothing; the carpenter remembers "the time the pipe burst", and that finds the repair note. |
| Assistant's draft | The gap may be related to the valve. This is the assistant's inference. |
| Carpenter's account | A fixed shelf had to be removed during an earlier repair. This time the carpenter left room to reach the valve. |
| Reuse | For a different cabinet, locate the valve and check access before copying a dimension. |
| Limit | The record cannot tell whether the valve is still there. A second person's conflicting account would stay separate. |

### What stays out?

Whatever the person refuses, whatever a recipient cannot receive, and whatever no one is authorised to use. A secret can stay out of every system; a source can stay disconnected; any transfer can be declined. Sensitive information can be useful for strictly personal use. In our design, permission to consult a source for one question does not by itself authorise copying, keeping, sharing, publishing, research, selling or model training: each is a separate decision. Sharing one result with a clinician does not open a whole medical history. The same caution applies to family, school and workplace material. Stop when authority is uncertain. The product idea is broader than the study; the [pilot's rules](RESEARCH.md#6-june-2027-to-may-2028) are stricter.

### What a durable entry keeps

The proposed format 0.2 ([knowledge-estate](prototype/knowledge-estate/)) records identity, date, holder and author, and besides the claim itself:
- **how sure** the person is (`open-question`, `hypothesis`, `observation` or `established`; `established` needs a basis beyond the holder's own observation) and **where it came from** (`personal-observation`, `taught` or `document`);
- the **context** and the **reasoning**;
- **what was tried**, what happened (`failed`, `worked`, `partly`, `unclear`) and the lesson;
- the **limits** (where it was never seen to hold) and the **unknowns** (what the holder does not know);
- the holder's **terms**: who may receive it now, which uses are forbidden, who may receive it later, upon the holder's release (`holder-releases`, the only condition the prototype currently accepts), and what to do when a destination cannot honour the terms (**block and ask the holder**).

The checker evaluates whether a transfer would be allowed, from what a destination declares; it does not perform a migration or prove later compliance. Source excerpts, draft review, retrieval cues and disagreements described above are a proposed workflow, not fields of the closed 0.2 schema.

Working with a source and keeping a portable copy are separate capabilities. A person should be able to ask an assistant to find a film without learning an API; the assistant must still explain what it can access, for how long, and how to disconnect it. A viewing log on a shared profile cannot by itself say who watched.

**F3 · Hypothesis.** These parts (failures, limits, unknowns) are the ones most easily lost when knowledge is copied, summarised, compressed or moved, and the ones that let someone else apply it in a new situation.

<a name="resultados"></a>

## 5. What runs today (results)

The following tests answer different questions. None tested the complete workflow of §4.

- **A checker for copies.** On one fictional record (Zé, a gardener, three potted jabuticaba trees, six rainy seasons) and eight altered copies, the checker rejects seven for structural losses (failures erased, certainty raised, an attempt invented, an outcome reversed, provenance lost, terms loosened, unknowns erased) and flags the eighth, a rewording, for the holder's review. *It checks structure. Whether the meaning survived, and whether anyone understood, it cannot tell.*
- **One reconstruction run.** Models from two vendors rewrote the record as structured data. None of four outputs passed the protocol (committed beforehand; that the runs came after it rests on the author's report and private hashed files, see [results](prototype/knowledge-estate/runs/RESULTS.md)). After extraction and normalisation, both whole records passed the historical checker and neither compressed one did. *One fictional record, one run per condition; this says nothing general about compression.* It does raise a question we want to study: **when an AI compresses your memory, what does it decide you can afford to forget?**
- **One small pilot on recorded lessons.** Making a store of lessons available to a coding agent did not reduce its average token use, and the agent queried the store in only one of the nine runs in which it had access ([pilot](experiments/cost-of-relearning/)). A record can exist and go unused.
- **A teaching demonstration.** [The jabuticaba tree](https://andersonfdp-galo.github.io/galo-gambiarra/jabuticaba/) gives a visitor Zé's knowledge in one of three forms, drawn at random, and five situations. Answers, choices and timing stay in the page's memory: the project does not transmit or store them, and the page blocks all connections. GitHub Pages, which hosts it, may log technical access data such as IP addresses for security. It is a teaching demonstration, not an experiment.

<a name="transmissao"></a>

## 6. Passing on understanding, and how our hypothesis can lose

Receiving information is not the same as inheriting understanding. Imagine hearing today the account an assistant might one day give someone you love about what it learned from you. Which sentence would you interrupt? Which part would you ask it to leave out?

**Proposed practice.** Let the speaker review the account, inspect the sources and limit who may hear it. A later assistant should name the record it used, saying "your father recorded" or "your father explained to another assistant", and never claim to have been present when it only read a transcript. Four outcomes are separate and need separate checks: the holder recognises the reasoning attributed to them; the record survives transfer; the AI uses the record without inventing or omitting what matters; the recipient understands and applies the lesson.

**F4 · Hypothesis.** A person who receives the conclusion together with the attempts, limits and unknowns acts better, in a situation the original holder never faced, than a person who receives the same conclusion with the same caution alone.

To test it fairly, every version carries **the same conclusion with the same caution**; only the extra parts vary. People are assigned a version at random, see the same answer options (including "the record is not enough"), and are scored by criteria fixed in advance. Four outcomes are declared before any data: the full record is better, equivalent (within a margin justified in advance), worse, or the data are inconclusive. An observed tie is not equivalence.

The number of participants depends on the baseline rates and the difference we want to detect. Illustrative figures for comparing two independent proportions (80% power, 5% two-sided, superiority): about 93 per group for 50% against 70%, about 152 for 60% against 75%, and about 356 for 60% against 70%. Equivalence and three-group designs need their own calculation; the confirmatory protocol will set the sample. We start with a usability pilot of the jabuticaba demonstration and size the confirmatory study afterwards. Any collection of responses, including from a pilot, waits for a published plan and a consent protocol approved by the owner.

<a name="valor"></a>

## 7. What is it worth?

### Value before price

*Illustration (fictional).* You find a recording of someone you love teaching you a recipe. You already know how to cook the dish. What you wanted to hear was their laugh when they got the quantity wrong and insisted they had always made it that way.

On another day you may need a precise fact, or want to check your recollection against a record that contradicts it, or hear how an assistant would explain what it learned from you while you can still correct it. The value people find in these experiences is a reason to put them in control of their collections. They decide how much to share. What a record might save, earn or sell for is a separate question.

| Kind of value | Example |
|---|---|
| Affective | Hearing a parent's voice again |
| Cognitive | Remembering and connecting more than memory alone allows |
| Time | Not redoing work: measure a room once, reuse it for years |
| Preventive | Recognising the circumstances of an earlier mistake |
| Clinical | Bringing a relevant history to a professional, by the person's choice |
| Educational | Passing on experience and a way of reasoning |
| Economic | Finding opportunities, avoiding costs or earning income |
| Patrimonial | Keeping individual or organisational knowledge over time |

**F5 · Hypothesis.** Unpublished experience, recorded with its basis and under its holder's terms, could have value to its holder (to keep, to pass on, to license or to sell) without a patent or a publication. We make no claim about markets or prices. Principle 1 includes the right *not* to sell. Bridges, not moats: open formats, so that no one, including us, can lock a person's knowledge in.

**F6 · Hypothesis.** A collection can be worth a great deal to its holder even if it is never published, licensed, sold or handed down: recovering an earlier decision, avoiding a repeated mistake, correcting a confident but wrong memory, remembering why a costly option was rejected. Compare the work with and without the record, including the cost of keeping it usable, correcting it and checking that it still applies.

**F7 · Hypothesis.** A collection can produce economic value through its *use*, while its contents stay private. *Illustration:* the founder plans to see a film; a cinema has an empty seat for a session that will start soon, a seat worth nothing once the film begins. An assistant acting for him could find the session that fits his time, place and preferences, and negotiate, revealing only what the offer needs ("someone nearby wants two seats tonight"), not his history. The cinema sells a seat, he pays less, the assistant may be paid. In the founder's own words, translated from Portuguese: "These apparently superfluous things are, without a doubt, the very things that will generate the most unimaginable revenue." He summed it up as "acervo = ativo": the collection is an asset. This is the founder's economic view; F7 is how we would test it. The same matching could apply wherever capacity expires: seats, rooms, tables, appointment slots.

F7 is tested on its own terms: does authorised use of the collection produce an incremental benefit, once costs, alternatives and actual outcomes are counted? Separately, as a design requirement and not a hypothesis, the assistant must be **loyal to the person, not to whoever pays for it** ([design rule 20](docs/architecture/ARCHITECTURE.md)): free to say "don't buy", disclosing any commission. The loyalty test: *with everything else held constant, would it recommend the same option if its commission were removed?* A disloyal intermediary could still create economic value while harming the person; that would fail the requirement, not F7. Time saved, the price someone might pay for a service, income from licensing, and commissions on matched demand are different questions, each with its own measure. We have established no market, price or revenue.

**Beyond individuals.** The same questions apply to organisations: how much of a company's intellectual capital is still usable the morning after a key person leaves? A person might one day choose to show part of their professional record (a hard decision, the option they rejected, how they protected confidential information) without opening the rest. We keep these as possibilities to investigate, not claims.

<a name="fontes"></a>

## 8. What others have already done

Every element of our question has strong antecedents. The references below were checked against publisher, catalogue or primary records on 17 December 2026, with links; this is a check of the references, not a systematic review, and not every original edition was examined.

| Field | Key work | What it already offers us | What we still ask |
|---|---|---|---|
| Tacit knowledge | Michael Polanyi, *The Tacit Dimension* (Doubleday, 1966; [University of Chicago Press reissue, 2009](https://press.uchicago.edu/ucp/books/book/chicago/T/bo6035368)): "we can know more than we can tell" | Part of what we know cannot be fully told | What is lost when the part that *can* be told is recorded without its failures and limits? |
| Knowledge creation in organisations | Ikujiro Nonaka and Hirotaka Takeuchi, *The Knowledge-Creating Company: How Japanese Companies Create the Dynamics of Innovation* ([Oxford University Press, 1995](https://academic.oup.com/book/52097)) | How tacit and explicit knowledge convert into each other inside a firm (SECI) | Who controls what has been made explicit, and what happens when the person leaves? |
| Knowledge loss | David W. DeLong, *Lost Knowledge: Confronting the Threat of an Aging Workforce* ([Oxford University Press, 2004](https://academic.oup.com/book/11422)) | The loss is real and studied in organisations | Does it apply to individuals, families and small labs with no knowledge-management function? |
| Eliciting expert judgement | Beth Crandall, Gary Klein and Robert R. Hoffman, *Working Minds: A Practitioner's Guide to Cognitive Task Analysis* ([MIT Press, 2006](https://mitpress.mit.edu/9780262532815/working-minds/)) | Mature methods to draw out cues, decisions and reasoning | Does our format keep what those methods draw out? We should borrow their methods, not reinvent them |
| Knowledge engineering | Edward A. Feigenbaum, "The Art of Artificial Intelligence: Themes and Case Studies of Knowledge Engineering", [IJCAI 1977](https://ijcai.org/proceedings/1977/231) | Capturing expert knowledge is costly; the knowledge engineer works iteratively with the expert | Do language models change that cost? *None of our experiments measured this* |
| Case-based reasoning | Janet Kolodner, *Case-Based Reasoning* ([Morgan Kaufmann, 1993](https://shop.elsevier.com/books/case-based-reasoning/kolodner/978-1-55860-237-3)) | Reusing past experience to solve new problems | This is the question of §6, with a long literature behind it |
| Design rationale | Werner Kunz and Horst Rittel, *Issues as Elements of Information Systems*, [IURD Working Paper 131, UC Berkeley, 1970](https://escholarship.org/uc/item/5cj786v8) (IBIS); Allan MacLean, Richard Young, Victoria Bellotti and Thomas Moran, "Questions, Options, and Criteria: Elements of Design Space Analysis", *Human-Computer Interaction* 6(3-4), 1991 ([doi:10.1080/07370024.1991.9667168](https://doi.org/10.1080/07370024.1991.9667168)) | Recording issues, options, arguments and reasons | Our `reasoning` and `attempts` fields are close relatives; we should align with them |
| Communities of practice | Jean Lave and Etienne Wenger, *Situated Learning: Legitimate Peripheral Participation* ([Cambridge University Press, 1991](https://www.cambridge.org/highereducation/books/situated-learning/6915ABD21C8E4619F750A4D4ACA616CD)) | Knowledge travels through practice and participation | Can a record replace any of that, or only complement it? |
| Intellectual capital | Leif Edvinsson and Michael S. Malone, *Intellectual Capital: Realizing Your Company's True Value by Finding Its Hidden Brainpower* ([HarperBusiness, 1997](https://search.worldcat.org/oclc/36024079)); Thomas A. Stewart, *Intellectual Capital: The New Wealth of Organizations* ([Doubleday/Currency, 1997](https://tind.wipo.int/record/11939)) | Knowledge as an asset of the *firm* | Can it be an asset of the *person*? A research question, never a claim |
| Oral history | Paul Thompson, *The Voice of the Past: Oral History* (Oxford University Press, 1978; 4th ed. with Joanna Bornat, 2017; [record](https://openlibrary.org/works/OL4528573W)); Oral History Association, *Principles and Best Practices* ([adopted October 2018](https://oralhistory.org/principles-and-best-practices-revised-2018/), print version updated 2022) | Methods and ethics for recording lived experience; consent as an ongoing process | Terms a machine can read and check, and portability across AI providers |
| Digital legacy | Jed R. Brubaker, Gillian R. Hayes and Paul Dourish, "Beyond the Grave: Facebook as a Site for the Expansion of Death and Mourning", *The Information Society* 29(3), 2013 ([doi:10.1080/01972243.2013.777300](https://doi.org/10.1080/01972243.2013.777300)); Rebecca Gulotta, William Odom, Jodi Forlizzi and Haakon Faste, "Digital Artifacts as Legacy: Exploring the Lifespan and Value of Digital Data", CHI 2013 ([doi:10.1145/2470654.2466240](https://doi.org/10.1145/2470654.2466240)); Tomasz Hollanek and Katarzyna Nowaczyk-Basińska, "Griefbots, Deadbots, Postmortem Avatars: on Responsible Applications of Generative AI in the Digital Afterlife Industry", *Philosophy & Technology* 37, 2024 ([doi:10.1007/s13347-024-00744-w](https://doi.org/10.1007/s13347-024-00744-w)) | Succession of accounts and content; the risks of simulating the dead | Succession of *understanding*, without speaking for the person ([our legacy test](experiments/legacy-without-impersonation/)) |
| Personal information and lifelogging | William Jones, *Keeping Found Things Found: The Study and Practice of Personal Information Management* ([Morgan Kaufmann, 2007](https://shop.elsevier.com/books/keeping-found-things-found-the-study-and-practice-of-personal-information-management/jones/978-0-12-370866-3)); Jim Gemmell, Gordon Bell, Roger Lueder, Steven Drucker and Curtis Wong, "MyLifeBits: Fulfilling the Memex Vision", ACM Multimedia 2002 ([doi:10.1145/641007.641053](https://doi.org/10.1145/641007.641053)); Krisztian Balog and Tom Kenter, "Personal Knowledge Graphs: A Research Agenda", ICTIR 2019 ([doi:10.1145/3341981.3344241](https://doi.org/10.1145/3341981.3344241)) | Storing, organising and finding a life's information; structured personal knowledge | Certainty, failures, limits and terms, not only storage and retrieval |
| Provenance and rights | [W3C PROV-O](https://www.w3.org/TR/2013/REC-prov-o-20130430/) (Recommendation, 30 April 2013); [W3C ODRL Information Model 2.2](https://www.w3.org/TR/2018/REC-odrl-model-20180215/) (Recommendation, 15 February 2018) | Standard vocabularies for provenance and for permissions, prohibitions and obligations | **Our `basis` and `terms` should map to PROV and ODRL** rather than invent a vocabulary |
| Portable AI memory | [Open Memory Protocol](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol) (AI Disclosures Project, with Mozilla and IBM as co-conveners); [Portable AI Memory (PAM)](https://www.portable-ai-memory.org/); [Stanford Digital Economy Lab, Portable Memory](https://digitaleconomy.stanford.edu/project/portable-memory/) (which names personal knowledge and experiences); others in [PEERS.md](research/PEERS.md) | Formats and infrastructure for memory that moves between AI systems | A field-by-field comparison is still to do |
| Open science | Joel Chan, [*Discourse Graphs for Augmented Knowledge Synthesis: What and Why*](https://joelchan.me/assets/pdf/Discourse_Graphs_for_Augmented_Knowledge_Synthesis_What_and_Why.pdf) (2021); the Discourse Graphs project (discoursegraphs.com) | Attributable, portable research claims | The "how" and "why it failed" that can be missing from papers |
| LLMs and tacit knowledge | Recent work includes an LLM agent evaluated in simulation for eliciting tacit knowledge in organisations ([arXiv:2507.03811](https://arxiv.org/abs/2507.03811), 2025) and a practitioner report on AI and retiring experts ([APQC, 2025](https://www.apqc.org/resource-library/resource/navigating-great-retirement-km-ai/html)) *(an initial sample, not a review)* | Early methods and practice | Whether externalised knowledge helps a successor decide better in a new situation: in the sources we have read so far, not yet shown |

**The question this leaves us.** If all the pieces already exist, spread across fields, what is the value of bringing them together in an architecture an ordinary person can use? Recombining what exists, removing complexity and lowering the cost of use is a legitimate contribution, and it is the spirit of a *gambiarra*. If an existing standard does the job, we adopt it: reinventing an international standard would contradict our own principle of simplicity and permanence. **Whether anyone has already combined the four elements** (knowledge from a person; certainty, failures, limits and unknowns; the holder's terms; portability with a check for distortion) is an open question until we finish a systematic search and the field-by-field comparison. If they have, we will have found knowledge, partners and work to build on.

## 9. The project as its first longitudinal estate

GALO GAMBIARRA is built by one person and AI agents from several vendors, under [PICO](https://github.com/andersonfdp-galo/pico-protocol). Its decisions, disagreements, errors, corrections and reviews are on the record, with verifiable history. The project keeps producing cases of the very problems it studies:

- **A promise of anonymity (17 December 2026).** One agent prepared a public form promising anonymity; an independent reviewer from another vendor found that a public GitHub issue displays its author; the form was corrected and re-reviewed before release. The history matters twice: it explains why the warning exists, and gives the next contributor a reason to keep it when redesigning the form. Whether a newcomer does so is testable.
- **Knowledge lost while improving a text (18 December 2026).** Revision 2 of this document added the founder's new reflections and, in doing so, weakened or dropped parts of revision 1. Codex, reviewing independently, listed each loss; revision 3 restores them. A project about preserving knowledge lost knowledge in its own revisions.
- **An archive that kept the names but not the files (18 December 2026).** A conversation export kept the names and expiring links of documents an assistant had generated, but not their contents. Having the archive was not the same as having the knowledge.
- **A conversation exported twice (18 December 2026).** The founder asked another AI to turn a conversation into a document, because "my collection must separate what I SAID from what you INTERPRETED". It produced a Markdown record and a JSON export. His words survived in both. In the JSON, the AI's eleven comparable answers shrank from 14,683 to 2,730 characters (81%), all 25 timestamps were marked as estimates, and a later request appeared that the Markdown lacked. A shorter text does not by itself measure lost meaning. But one example does: a one-minute script of 997 characters became a 91-character note that a script had been delivered. A collection can keep the fact that some knowledge existed and lose the knowledge itself.
- **An origin story the collection corrected (18 December 2026).** The council asked whether the name GARRA, the founder's agent, was born in the conversation of 20 November, where an assistant answered "GARRA ON". Earlier records showed the name already in use months before. Without them, a false origin story could have been published.
- **A council of assistants.** The founder works with several AI systems that review each other and him. Whether that extends what one person can do is part of the vision of §2, still to be shown.

We intend to publish such cases as sanitised studies, with verifiable history and stated limits. Only facts about the project go public: no clients, no professional ties, no personal testimony without the owner's explicit permission.

<a name="limites"></a>

## 10. What would show we are wrong

| Finding | Consequence |
|---|---|
| Real cases show that what people lose is mostly **access** (passwords, files), not understanding, and restoring access resolves most of them | Narrow the claim about lost understanding; prioritise access |
| In a fair test (§6), the conclusion alone, with the same caution, does as well as or better than the full record | Limit or reject F4 in that setting. An inconclusive result stays open |
| People do not record even with full control; or the human cost of documenting, maintaining, retrieving and correcting outweighs the benefit, or exceeds starting over | Reconsider the recording workflow and the value claimed for that use |
| Authorised use of a collection produces no incremental benefit once costs and alternatives are counted | Reject or narrow F7 |
| An assistant that earns from the person's decisions recommends differently when only its commission changes | The loyalty requirement fails; it must be enforced, not assumed |
| Someone already combines the four elements of §8, and better | Adopt or extend it; revise any claim of distinctiveness |

Each of these would be published as a result. Each challenges a different part of the proposal.

## 11. What we do not claim

We do not claim originality before the systematic search is done; that the checker measures understanding; that the problem has been measured; that recorded knowledge is an economic asset; or that any record has improved a person's judgement. We have not demonstrated the migration of a knowledge record between providers, with later storage and retrieval: our run was a schema-guided reconstruction, not a migration. A person can remember incorrectly. A fluent assistant can invent the reason for a correct observation, or put words in someone's mouth. Either can repeat an earlier error. We are not affiliated with, endorsed by or partnered with any AI company.

## 12. Next steps

1. Systematic search (Google Scholar, ACM Digital Library, CHI and CSCW proceedings) on digital legacy, cognitive task analysis, personal knowledge management and elicitation with language models, with dates of access recorded.
2. Field-by-field comparison of format 0.2 with PAM, the Open Memory Protocol, PROV and ODRL.
3. Publish the plan and approve the consent protocol; then a usability pilot of the jabuticaba demonstration; then a written protocol (statistics and consent) before any confirmatory study.
4. A second teaching experience, *How much of what you know would disappear tomorrow?*, perhaps starting with "What did you look up twice this week?": questions for the visitor about their own knowledge, run only in the browser, ending with an answer, a first personal record the visitor can download, or nothing. Nothing sent, nothing stored by the project.
5. The first public PICO case study, after review and removal of private details.

---
*Questions, criticism and prior work we missed are welcome: [Discussions](https://github.com/andersonfdp-galo/galo-gambiarra/discussions) or a [review issue](https://github.com/andersonfdp-galo/galo-gambiarra/issues/new?template=agent-review.md).*
