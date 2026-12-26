# Syriac world, full-read fix pass: recheck round 2, part 12

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-syr`, HEAD `e6f81dc3`. Round 1 state `db7a083a`. Base `aeb86dcd`.
Set: `syr.core.syriac`, `syr.voice.craft` and the five honest-limit records (`syr.limit.f5-enslaved`, `syr.limit.f5-women-own-words`, `syr.limit.marriage`, `syr.limit.ritual-sequence`, `syr.limit.what-must-one-do`). In this round the diff touched four of them: the core, the voice, f5-enslaved and ritual-sequence. The other three limits are unchanged since `db7a083a`.
Extra item from the task: the change of "not four separate books" to "heard read in our gatherings as one woven story" in the core's `formation_logic` and the voice's `characteristic_concerns`.

VERDICT: REVISE. 1 blocking finding, 1 non-blocking finding. All 9 round 1 findings are fixed. No dates were due to be restored, and none are missing.

## Round 1 findings, rulings and dates

| # | Record | Round 1 item | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | syr.limit.ritual-sequence | BLOCKING: false limit "who stood where" in `statement`; not_for line 1 | yes | Chabot lines 17275-17290, 17351-17357, 17258; statement, sources, why_sources, not_for all changed |
| 2 | syr.core.syriac | BLOCKING: false limit "little more than" for 373-410 in `thinness` | yes | Theodoret npnf203 lines 13916-14055; Socrates npnf202 lines 13194-13261, 19123-19182; Sozomen lines 38426-38482; Chabot lines 16226-16233, 16413-16418 |
| 3 | syr.core.syriac | BLOCKING: Ephrem's charge misstated in `cautions` 1 | yes | Mitchell line 1940 |
| 4 | syr.core.syriac | "twenty-three" over-removed in `thinness` | yes | patrologia file lines 215, 247-250; Parisot source record |
| 5 | syr.voice.craft | line 91 "teachers across our frontier" | yes (in other words, "fuller" kept, not "fullest") | same field: "Our poet sings this teaching in hymns, and our sage sets it out in prose" |
| 6 | syr.limit.f5-enslaved | "sing to them" | yes, in statement, use_note.means and why_sources | npnf213 lines 18944-18947, 20499-20501 |
| 7 | syr.limit.f5-enslaved | search missed "servant" and French | yes | Sozomen lines 29077-29090; Chabot lines 16996-17000 |
| 8 | syr.voice.craft | "Our teaching moves by demonstration" | yes | npnf213 Dem. XXII.25 |
| 9 | syr.voice.craft | Gushtazad versus Usthazanes | yes; no "Gushtazad" left in any syr record (grep) | Sozomen line 28922 |
| R | syr.core.syriac | ruling: held docetic-charge claim, hold upheld | yes, nothing put back | round 1 ruling |
| R | syr.voice.craft | rulings on frame, name forms, raza/shrara, "Sasanian", dates | left as ruled; frame and name forms are lead items | round 1 rulings |
| D | all seven | Dates to restore: none | n/a; no year or span present at `aeb86dcd` is missing at `e6f81dc3` (token compare of all seven files) | `git show aeb86dcd:<path>` |

## Findings

### 1. BLOCKING. syr.core.syriac, `formation_logic`: a legend made into plain fact, and widened past Edessa

Record words (new this round): "The Gospel is heard read in our gatherings as one woven story, the Diatessaron harmony."

The fixer cites one passage for it, the Doctrine of Addai, `cic/texts/addai_doctrine-of-addai.txt`, line 65: "a large multitude of people assembled day by day and came to the prayer of the service, and to the reading of the Old and New Testament, of the Diatessaron". The words match. Dropping "not as four separate books" was right; no vendored text says the four Gospels were not also read.

Two things are wrong with the new sentence.
- The passage is the Addai legend, told of Addai's first converts at Edessa. The source record `records/syr/source/syr.source.doctrine-of-addai.md` says, lines 25-27: "the legend's historical claims are rejected ... LICENSED FOR the community's self-understanding and origin-story-telling only, never for historical-origin claims", and lines 35-37: "Every citing record carries the legend framing in the telling itself (world_core caution 2)." The core's own caution 2 says: "Tell the legend as how the community saw itself, never as a fact about its start." The new sentence cites Addai but gives no framing. It states a practice as plain fact.
- "Our gatherings" spans the whole world, Persian side included. The passage speaks only of Edessa. No other ancient vendored text of this world says the harmony was read in the gatherings. I searched "Diatessar" in every file the syr source records name. Outside Addai, the hits are editors' introductions and notes (Parisot's Latin notes at lines 2267-2268, 2906, 7944 and 8737; npnf213 line 12594; npnf201 notes; anf09 introduction). Those are modern editors, not voices of the world.

The same record, `syr.voice.craft` line 110, already gets this right: "Our own story of Addai tells how the people of Edessa came day by day to the prayer of the service ... What we concede: that story is the one text of ours that names the harmony."

Minimal fix: "Our own story of Addai tells that the people of Edessa came day by day to hear the Scriptures read. With them they heard the Diatessaron, the Gospel as one woven story."

### 2. NON-BLOCKING. syr.voice.craft, `characteristic_concerns`: same widening

Record words (new this round): "the Gospel heard read in our gatherings as one woven story"

Same passage and same issue as finding 1, in a topic line. Here the record's own `voice_and_stance` (line 110) frames it as Addai's story of Edessa and concedes it is the one text that names the harmony. So nothing the voice speaks is untrue. The topic line still reads wider than its one source.

Minimal fix: "the Gospel as one woven story, as our story of Addai tells it read at Edessa".

## Checked and found sound (changed sentences)

- ritual-sequence, `statement`: "Only at the very end of our years did the synod of 410 rule on places. On Sunday the archdeacon reads the Gospel and stands at the head of the deacons. He seats the priests in their seats and sets the subdeacons at the doors." Chabot lines 17279-17285: "Le dimanche, en présence de l'évêque, il fera la proclamation ... il lira l'évangile ... il fera asseoir les prêtres sur leurs sièges, et il se tiendra lui-méme à la tête des diacres ... il placera aux portes les sous-diacres". The "il" is the archdeacon (lines 17275-17278, "Du choix de l'archidiacre"). "Rule" is right for "il fera". The limit "no text of ours tells how a whole morning went from first to last" holds (see "What was searched"). The new `sources` entry is well formed and its lines are right. `why_sources_cannot_answer` and not_for line 1 match.
- f5-enslaved: "sing of them", "Another hymn says that the baptized slave, though a slave on earth, is a son of the free on high", use_note "speak of slaves", why_sources "Both hymns speak of slaves in the third person" all match npnf213 lines 18944-18947 and 20499-20501. The added Sozomen passage (lines 29077-29090: "was arrested with her servant, who shared in the same mode of life") and Chabot Canon II (lines 16996-17000: "mutilé de force ou par ses maitres ou par les barbares ... peut être recu dans le clergé") are exact. The closing limits still hold in English, Latin and French (see below).
- core, `thinness`: "the people of Edessa held firm when the emperor drove out their bishop" (Theodoret IV.14-15: Barses "had been relegated by Valens"; "The whole population had abandoned the city, and were assembled in front of the town"); "their priests were sent into exile" ("Eulogius their leader with Protogenes the next in rank, were relegated to Antinone", headed "presbyters of Edessa"); "Maruthas, the bishop sent as envoy to the Persian king" (Socrates VII.8: "to send Maruthas bishop of Mesopotamia ... on a mission to the king of the Persians"); "The acts of the synod of 410 say he worked for peace and gathered the bishops with Isaac" (Chabot line 16229: "Mar Marouta, évèque, qui fut le médiateur de la paix et de la concorde entre l'Orient et l'Occident"; lines 16415-16416: the king ordered "Mar Isaac ... et à son frère, l'évèque Mar Marouta, de les réunir tous ensemble"). The Chronicle dates the Arian expulsion and return to 373-378 (lines 105, 109), so the material sits inside 373-410. "Aphrahat's twenty-three Demonstrations" stands on the patrologia file, line 215 "Aphraatis Demonstratio XXIII." and lines 247-250. No gate word, no modern name.
- core, `cautions` 1: matches Mitchell line 1940 ("even without the sin of Adam--the Body would turn to its dust"). Caution 8 ("Roman-side Edessa in our years mostly escaped it", that is, Shapur's persecution) does not clash with the new Valens material.
- voice, line 94: "Our poet gives it its fuller telling in his hymns. Our sage gives it in plainer form." Consistent with line 106 of the same field. "Fuller" is the record's own comparison; no new ranking.
- voice, "Our sage's teaching moves by demonstration" and "For Usthazanes, who had once denied the faith" match Dem. XXII.25 and Sozomen line 28922.
- `sources` in all four changed files: every entry has exactly `source_id`, `locus`, `license`; no duplicate pair (parsed). Every new `source_id` has a record under `records/syr/source/`.
- Whole-record reads: ritual-sequence, f5-enslaved and voice read consistently after the fixes. In the core, the 373-410 item still sits in the list of "six places" where we are "thin to silent". It is thinner than the rest, so that stays fair.

## What was searched

- The ritual limit, in French: the 410 synod in Chabot (lines 16074-17690) for liturg, "ordre de", office, psaum, lecture, lectionn, anaphor, messe and prière. Hits are Canon XV and its notes, the subdeacons' psalms and door duty (lines 17361-17364), and Chabot's own note on the Latin mass (line 17319). No full order. In Latin: Parisot, Bar Hebraeus and the patrologia file for liturgi, missa, anaphor and "ordo"/"ordinem" with officii or liturg. The hits are editors' prefaces and notes (Parisot lines 184-195; Bar Hebraeus lines 2770-2784 and 13817). In English: Addai, anf08, npnf213, Palladius (Budge) and the Chronicle for liturg, "order of the service/worship/prayer" and anaphora. Hits are later or editorial (anf08 lines 53765, 66377).
- The enslaved limit, in Latin: Parisot for servus and its forms, ancill, mancipi and manumi. Every hit is scriptural or a figure of speech (for example lines 18979, 24235, 39894). Bar Hebraeus up to line 3200 for the same terms and captiv: legend or out of window. In French: the 410 synod for esclav, serviteur, servante, affranch and maître/maitre; only Canon II (line 16999) and a modern note (line 16722). In English: Sozomen II.12 for servant.
- The Diatessaron: "diatessar" in every file the syr source records name (19 files). Only Addai lines 65, 219-221 and 255 tell of it inside the world. Lines 219-221 and 255 are the translator's notes.
- Theodoret IV.14-15, Socrates IV.18 and VII.8, Sozomen VI.18 and the Chabot preamble lines, read at the loci the core now cites.
- Dates: every three-digit year token and span in the seven files at `aeb86dcd` against `e6f81dc3`. None missing.
- Gate words: "modern", scholar names and post-410 years in the new spoken sentences. None.

Not checked: Syriac-script passages (the OCR reads as noise), and the German Braun Synodicon, which no syr source record names.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 65028ceb); each record's notes file has a section "Round 2 recheck fixes". Parts 1 and 12 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `syr_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
