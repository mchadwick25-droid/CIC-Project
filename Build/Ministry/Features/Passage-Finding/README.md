# Passage-Finding

The build step Mark adopted on 2026-12-16 ("1" to "Do we adopt this shape and start building it?"). It finds passages for a world's records at build time, between Source Ecology (Doc_02) and record writing. The design and its tests are on the page "Answering from the whole tradition", sections 6 to 13. The change orders are in the System Hub Decision Log, 2026-12-16. The code is `cic/engine/passage_finding/`.

**Changed 2026-12-26.** The step now searches every row of a world's shelf and keeps what a Representative may not use as evidence (`Build/Ministry/Features/Library-Context/Open-Gaps.md`, gap 3). The proof below was made with the earlier instructions. It no longer unlocks the gate, and a new proof needs the project lead's approval. The stored runs are the record of the earlier step.

## What is here

| Folder | What it holds |
|---|---|
| `proof/<world>/run<n>/` | Each seeded proof run: the drawn records and plants (`items.json`), the shaped claims, the blind gate requests and replies, the answer key (`truth.json`) and the score (`result.json`). |
| `runs/<world>/` | Each passage-finding run: the fixed question list, the net, the strict reader's picks, the proposals, the gate, the narrowing pass and the final outcome. |
| `signposts/` | Signpost notes, when step 3 of the build order starts. Kept out of every record by the containment gate. |

## The 95% proof for lpc

Run 2 is the proof of record. Run 1 is kept: it used an earlier brief.

| | Run 1 | Run 2 |
|---|---|---|
| Gate brief | first text | the work's catalogued author is shown and may be relied on |
| Wrong speakers caught | 30 of 30 | 30 of 30 |
| Out-of-context uses caught | 30 of 30 | 30 of 30 |
| Bar | 57 of 60 | 57 of 60 |
| Sound proposals passed | 47 of 60 | 44 of 60 |

Why run 1 is not the proof of record. Its brief showed the work's title but not its author, and told the reader to use the text alone. Many sermons and letters never name their author in the passage. One reader of four filled that gap from its own knowledge, the others did not, so the brief was read two ways. Run 2 shows the author the corpus map catalogues the work under, and says the reader may rely on it for words in the work's own voice. Same items, same plants, same assignment of items to readers, fresh readers.

How it was run. 60 of lpc's 81 eligible reviewed quote records, by a seeded draw (`lpc-proof-2026-12-16`). Each gave one sound proposal and one plant: 30 name another lpc speaker, 30 put the passage to a use the record's own `not_for` list forbids. A Sonnet writer put every claim in the same sentence shape and wrote the setting from the passage. Four Opus readers, about 30 items each; the two versions of one record never went to the same reader. No metered spend.

The 16 sound proposals run 2 turned away were all dropped over one detail of the setting or the claim, such as "Carthage" where the passage names no city, or "sent from hiding". None was dropped over the speaker. In a real run these go to the narrowing pass.

Limits. One draw of 60. The speaker plants are easier than real errors: a section heading often names the author, and a sound claim sometimes names its speaker. An opponent quoted inside the author's own text was not planted. Only English passages were tested. The setting check is new in this gate and no setting errors were planted.
