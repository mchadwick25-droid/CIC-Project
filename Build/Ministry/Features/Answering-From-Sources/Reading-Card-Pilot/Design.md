# Reading-card pilot: the converged design

**Status: closed 2026-12-15 (Decision-Log entry 87).** Cards are kept for lpc only, as a build-time search aid for record builders: never compiled into a package, offered to a voice or shown to a visitor, held in CI by `tools/check_card_containment.py`. What they may be used for: `Card_Use.md`. Code: `Sandbox/answering-library/curation_cards/`.

Approved to proceed by Mark on 2026-12-14 ("Converged, auto mode"), through the project manager thread. Decision-Log entry 83 records his words. The design page he reviewed is the artifact "Reading-card pilot, draft design".

## The problem it tests

The voice today sees a quote's one-line gist, never the passage or its place in the argument. Only curated records can be offered. From a visitor's own words, plain search finds the cited passage in the top 20 only 2% of the time on lpc (`S1-05_lpc_Retrieval_Bench.md`); the record's own wording gets 39%. lpc has 29 of 130 sub-questions with no record and no usable seed (`Design-Faithful-Build_2026-11-03/Step1_Coverage_Ceiling.md`).

## Scholarship as signpost, never as source

1. **Find.** Take the chapters and sections of the shelf's scholarship that deal with a topic.
2. **Extract.** Read every primary citation in those pages (letter, treatise, section).
3. **Resolve and verify.** Map each citation to our own vendored primary passage, in the right work and division. Guard against the wrong-work fault in multi-work volumes (29 of 213 in November; `engine/m4/source_windows.py`, PR #1512). Then check that the passage holds what it is cited for. A lead that fails is dropped and logged.
4. **Card.** Write a reading card from the primary text and its window.
5. **Widen.** Card the neighboring passages too, so the scholar's choices do not set the limit.

Scholarship is never quoted or voiced. This is consistent with Library-Access-Gate Decision-Log entry 6 (etic only). Only scholarship already vendored on lpc's shelf in its context role may signpost: no buying, no unvendored works, nothing from model memory.

## The passage reading card

A card describes a passage, not a record. It is project-authored and never spoken as source. It is not the V7 `reading_card` record field.

| Field | Written by | Content |
|---|---|---|
| where it sits | code | work, division, vendored file and lines; English counterpart where held |
| who speaks | writer | author, quoted opponent, scripture cited, a voting bishop, a character; and the speaker's stance |
| what it says | writer | 1–2 sentences |
| what it is doing | writer | narrating, arguing, refuting, exhorting, and toward what |
| must not be used for | writer | misreadings it invites |
| questions it bears on | writer | in visitor language |
| read with | code and writer | neighboring passages |
| perspective | writer, analytical layer only | which scholar points here and how they frame it, with author, date and page; pre-1930 work marked "dated" |

Rules: every name, date and number on a card must appear in the passage or its window, checked by script. Keep a length cap. Leave out a line that cannot be traced; never guess. Curated records win: where a record covers a passage, the card is compared with its `use_note` and `not_for`, and any disagreement is logged. Where scholars disagree, a `contested_claim` candidate goes in the report, not a card line.

## The card as revised for round 2 (Decision-Log entry 84)

| Field | Written by | Content |
|---|---|---|
| where, read with | code | work, division, file and lines; the neighboring passages |
| speaker | writer | the speaker as the text names them, with an anchor copied from the text; empty when it names none |
| claims | writer | 1 to 3 short sentences, each with an anchor copied word for word from the passage |
| doing | writer | a mode from a fixed list, toward what, with an anchor |
| not for | writer | 1 to 3 misuses, stated as what the passage does not show |
| questions, plain words | writer | visitor language; search only, never voice-visible |
| perspective | writer | the scholar's framing; build-time only, never indexed |

Writers see only the edition's own title. A script checks anchors, names, numbers and horizon on every field a voice could see. A reader then checks every item against the passage, and unsupported items are deleted.

## Infrastructure

The card is built as the richer successor of the session-written context column in `S1-05_InSystem_Context_Design.md`: packets on disk, replies validated at import, flagged lines kept out of the index, no API call. Code: `Sandbox/answering-library/curation_cards/`. Run output stays in the answering library's gitignored output folder, never in the repository. Reports and the gate's data stay in this folder.

## Stages

| Stage | Scope | Stop rule |
|---|---|---|
| 1 · Gate | "What did they believe about salvation?": every primary passage Benson's and Duchesne's chapters on Cyprian cite for it, plus the window around each | Mark reads 9 card/passage pairs and decides whether stage 2 runs |
| 2 · Cited works | Cyprian's letters and treatises, and Possidius's *Life of Augustine*: about 2,000–4,000 passages | A tier 1 error rate above the line on the 10% re-read stops the stage |
| 3 · Empty questions | The Augustine works the coverage maps list as held but uncarried for lpc's 29 empty sub-questions, capped at about 4,000 passages | Reported, not gated |

## Checks

- Script, on every card: names, dates and numbers against the passage window; length cap; the locus resolves to the same work and division as the passage.
- Independent re-read: an Opus reader checks a random tenth (at least 10) with the V7 error tiers. Tier 1: a false or added fact, or the wrong speaker. Tier 2: the wrong place in the argument, or a misuse not named.
- Mark's eye: 9 card/passage pairs on a page.
- Against curated records: card beside the record's `use_note` and `not_for`; disagreement logged, the record wins.

## Pass lines (for later stages)

| Measure | Pass line |
|---|---|
| Search from visitor words | 30% or more in the top 20 (from 2%) |
| Card accuracy | at least 95% free of tier 1 and 2 errors, tier 1 under 2% |
| Right passage, right place | at least 3 of the top 5 on point; out-of-context readings no higher than lpc's own meaning-fit misread rate |
| New coverage | at least half of the 29 empty sub-questions gain usable, in-context material |

## Who does what

Sonnet subagents draft the cards; an Opus reader re-reads a random tenth. No metered spend: everything runs as in-session subagents. Not decided by the pilot: whether cards reach production, whether the voice sees them, or any fleet build.
