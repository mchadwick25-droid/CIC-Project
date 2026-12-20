# syr sibling stretch fix, round 2 targeted recheck, part 2 (authority, catholicos, persecution, Bardaisan and gospel-harmony cluster)

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: PASS WITH NON-BLOCKING. 0 blocking findings, 3 non-blocking findings (one of them a round 1 finding carried over, not applied).

Branch `claude/records-stretch-fix-2`, HEAD `421dbfb5`, compared with `70f8654a`. Round 1 file: `syr_stretch_fix_review_round1_part2_2026-12-20.md`. All three round 1 blocking findings are fixed in every field where the fault stood. Every ruling that found a sentence faulty is fixed. Every new or changed spoken sentence I checked stands on the passage it cites. One new locus has wrong line numbers.

## Round 1 findings and faulty rulings

| Id | Record (field) | Fixed? | Checked against |
|---|---|---|---|
| B1 | syr.dw.cost-distance (text) | yes, in other words | Sozomen II.9 28883-28892; II.11 29050-29071; II.13 29143-29145 |
| B2 | syr.gravity.authority-ambiguity (description, use_note.means) | yes, in other words | Synodicon Canon XII 17186-17190, Canon XXI 17654-17656, 17716-17720; Parisot XIV.25 36244-36246, XIV.50 42450-42454 |
| B3 | syr.force.authority-ambiguity-condition (description) | yes, as worded | Parisot 36244-36246; Synodicon 17654-17656 |
| N1 | syr.gravity.diatessaron-normative (description) | yes, as worded | Addai line 65 |
| N1 | syr.term.ewangeliyon-da-mhallete (senses.informational) | yes, as worded | Addai line 65 |
| N2 | syr.gravity.persecution-endurance (description) | yes, in other words (Persians kept) | Sozomen II.14 29194-29196 |
| N3 | syr.dw.apostolic (text) | yes, as worded | Addai line 91 |
| N4 | syr.story.edessa-flood-201 (text) | yes, as worded | Cowper lines 53-59 |
| N5 | syr.contested.papa-primacy (held_against[0], 424 locus) | yes, as worded | Bar Hebraeus line 2061; Synodicon 19017-19032 |
| N6 | syr.story.simeon-martyrdom (text) | no, declined | Held on purpose: rests only on Braun, which has no syr source record. Lead question, not a finding |
| N7 | syr.dw.cost-distance (tensions[0]) | yes (see R3) | Sozomen II.13 29143-29158 |
| N7 | syr.story.simeon-martyrdom (modern_contrast) | yes, as worded | record whole |
| N7 | syr.story.edessa-flood-201 (modern_contrast) | yes, in other words | Cowper 59; record whole |
| N7 | syr.term.ewangeliyon-da-mhallete (false_friend[1]) | yes (see R15) | ANF9 2195-2211 |
| N8 | syr.gravity.authority-ambiguity (name); syr.force.authority-ambiguity-condition (name); syr.demo.authority (divergence_note) | no, deferred | See finding 3 |
| N9 | syr.dw.decides (text) | yes, as worded; Theodoret locus added | Theodoret I.7 6244-6253, 6269-6270 |
| N10 | syr.quote.symeon-and-usthazanes (modern_lens_note) | yes, as worded; locus added | Sozomen II.9 28883-28890 |
| R3 | syr.dw.cost-distance (tensions[0]) | yes, split into two sentences | Sozomen II.13 29143-29158 |
| R4 | syr.dw.decides (text) | yes ("restored" for "rebuilt") | Bar Hebraeus 2474-2489, 2570-2588 |
| R4 | syr.force.shapur-persecution (description, manifestations[2]) | yes, in other words | Bar Hebraeus 2474-2489 |
| R5 | syr.force.shapur-persecution (description, manifestations[0]) | yes, in other words | Sozomen II.10 29020-29023; II.11 29050-29054; II.13 29146-29156 |
| R6 | syr.gravity.authority-ambiguity (manifestations[3]) | yes, in other words | Bar Hebraeus 2485-2489, 2577-2588 |
| R10 | syr.gravity.persecution-endurance (description, use_note.means) | yes, as worded | Theodoret IV.14 13921-13926; IV.15 13941-13956, 13976-14001 |
| R13 | syr.story.simeon-martyrdom (telling, absent_detail) | yes (sentence dropped; absent_detail reworded) | Bar Hebraeus editors' note 2300-2304 |
| R14 | syr.term.ewangeliyon-da-mhallete (senses.translational) | yes, as worded | none dates the change (as round 1 found) |
| R15 | syr.term.ewangeliyon-da-mhallete (false_friend[1]) | yes, in other words | ANF9 2195-2211; the record's own evidential sense |

Notes on the fixes made in other words:
- B1. The fixer carried "later tellers" into the second sentence ("They tell how we were then taxed, then hunted"). True to Sozomen: the tax stands at line 28891-28892 ("at first, ground the Christians with excessive taxes") and the hunt at 29054-29056 ("the Magi sought diligently in the cities and villages"). The order taxed then hunted matches the source.
- B2. The fixer also dated "Rank among our clergy was a sore point in 344" and named whose synod it was ("a synod of the bishops of the East"). Canon XII, lines 17188-17189: "nous tous évêques de ces contrées de l'Orient". The 344 date matches XIV.50, lines 42450-42453 ("anno regni Alexandri ... sexcentesimo quinquagesimo quinto"). The 410 acts are voiced as an event, not as our own writings, which agrees with the shelf map's `role: context`. The description, means and the new Synodicon locus now agree with syr.dw.decides and syr.force.authority-ambiguity-condition.
- N2. Keeping the Persians is closer to Sozomen than the round 1 wording. Line 29195: "to the Persians and Syrians and to the inhabitants of Edessa, who have devoted much care to this matter". Fair.
- R4 and R6. "A new head was chosen only after Julian died" holds in Bar Hebraeus: entry 13 ends "Tum episcopi caput sibi constituere praetermiserunt, eo quod illi quos adhuc constituerant omnes occisi fuissent" (2485-2489), and entry 14 begins after Julian's death, "jussitque dirutas in Perside ecclesias restitui. Tum episcopi congregati Tamuzam elegerunt" (2585-2588). No head stands between the two entries.
- R5. The fixer also changed manifestations[1]. "Milles of Susa" became "Milles": Sozomen II.14 says only "ordained bishop over a Persian city" (line 29170). "Roughly 250 clergy" became "a chorepiscopus who died with about two hundred and fifty of his clergy": Sozomen II.13, lines 29154-29156, "Mareabdes, a chorepiscopus, and about two hundred and fifty of his clergy, who had also been captured by the Persians, suffered with him." Both corrections are true to the source. Shahdost is named by Bar Hebraeus (lines 2241, 2272-2284), not by Sozomen; "later tellers name" covers both.
- R13. The fixer chose "the year is not settled" over "Tellers do not agree on the year", because no teller with a syr source record gives a year. That reasoning is sound.
- R15. The fixer dropped the round 1 "only in other tongues", because "only" is a limit that could not be tested. The new line names what the ANF9 copy is. Fair.

## Findings

### 1. NON-BLOCKING. syr.force.shapur-persecution, new `sources` locus for Bar Hebraeus: wrong line numbers for Shahdost
- Record's words: "vol. III, entries 12-13 (Shapur orders Schahdost slain with his companions; Barba'shmin after him, killed at Ledan; ... lines 2344-2353, 2389-2390 and 2478-2489)". The fixer's notes repeat "Shahdost: ... lines 2344-2353 and 2389".
- Source read: `cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt`. Lines 2344-2353 hold only the page header ("BARHEBRÆI CHRONICON ECCLES. SECT. II.", page numbers 39-40) and Syriac script. Entry 12 begins at line 2241 ("12. Post Simeonem Barsaboe Schahdost"). The arrest and killing stand at lines 2272-2282: "comprehensus est catholicus et cum eo homines centum et duodeviginti, presbyteri, fideles et monachi, ac duo Schahdosti fratres, omnesque ob christianae fidei professionem necati sunt". Lines 2389-2390 ("13. Post Schahdostum, Barbaschemin") and 2478-2489 are correct.
- Why: the spoken words are true, and the entry numbers are right. But a checker who opens 2344-2353 finds nothing there. This follows round 1's treatment of a locus error (N5) as non-blocking.
- Minimal fix: in the locus and the notes, change "2344-2353" to "2241 and 2272-2284".

### 2. NON-BLOCKING. syr.gravity.persecution-endurance, `use_note.years` against the new Valens sentences
- Record's words: description "Later tellers say the emperor Valens sent our bishop away. They say eighty of our clergy were sent away too." The record's `use_note.years` is `{from: 337, to: 350}`.
- Source read: `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`. The exile stands in Book IV, ch. 14-15 (lines 13921-13926: Barses "had been relegated by Valens to the island of Aradus"; lines 13999-14001: "eighty of them were arrested, and exiled to Thrace"). Theodoret tells Julian's reign in Book III, before it. Bar Hebraeus places Julian's death after Barba'shmin's (lines 2577-2588).
- Why: the new sentences are true to Theodoret, and the round 1 ruling asked for them. But they tell an event after Julian, so it falls outside the record's own years. The gravity is still the Persian endurance of 337-350, and the Edessa sentences serve as a contrast and a guard. So nothing spoken is wrong. The record is only out of step with its own span. (Valens's reign dates are not in a passage I opened; the "after Julian" order is.)
- Minimal fix: leave the years, and add to `not_for`: "a claim that the Edessa exiles under Valens fall in the years of the Persian persecution". Or ask the lead whether the years should widen.

### 3. NON-BLOCKING, carried over. N8 not applied
- Record's words: syr.gravity.authority-ambiguity `name` "Authority-Structure Ambiguity: Covenant Standing and Episcopal Office"; syr.force.authority-ambiguity-condition `name` "The Persistent Unresolved Plurality of Authority"; syr.demo.authority `confidence.divergence_note` "the condition (unresolved plural authority) is documented".
- What the fixers did: the notes for the gravity and the force say "N8 (name field): left for the lead, as the task message says". The notes for syr.demo.authority have no round 1 section, so the divergence_note part of N8 is untouched with no reason given.
- Why: round 1 put N8 as a non-blocking finding with a concrete fix, not on the lead list. These are labels and a confidence note, not spoken text, so this stays non-blocking. The gravity's own not_for[1] still guards against "rival paths to authority", while its name still sets "Covenant Standing" beside "Episcopal Office".
- Minimal fix: as round 1 gave it, or record in syr.demo.authority's notes that N8 waits on the lead too.

## Records read whole after the fixes
syr.contested.papa-primacy, syr.dw.apostolic, syr.dw.cost-distance, syr.dw.decides, syr.force.authority-ambiguity-condition, syr.force.shapur-persecution, syr.gravity.authority-ambiguity, syr.gravity.diatessaron-normative, syr.gravity.persecution-endurance, syr.quote.symeon-and-usthazanes, syr.story.edessa-flood-201, syr.story.simeon-martyrdom, syr.term.ewangeliyon-da-mhallete. Each now agrees with itself and with its siblings on the three shared points: 410 as an event that set one seat first; the vacancy told only as "no head for a time" with no count; and later histories voiced as later tellers. Changed records with emic voice show `use_note.status: provisional` (syr.quote.symeon-and-usthazanes was moved from reviewed to provisional). The removed bodies of syr.force.shapur-persecution and syr.quote.symeon-and-usthazanes are kept verbatim in their notes.

Not raised, by the brief: items round 1 put to the project lead (Braun's acts, which decide N6; `use_note.years` from 315; the 424 acts in an etic record; "legend"; 201 against 202; the term record; covenant-life; the Diatessaron reading; the Bardaisan readability; "Valgash"). syr.contested.papa-primacy still carries 341, "about twenty years in the Acts of Barba'shmin" and "survives scrutiny" in etic fields this pass did not touch; round 1 found the vacancy wording accurate there. syr.story.simeon-martyrdom still has "the record shows" and "none survives" in retrieval lines this pass did not touch, and `use_note.years` 341-344, which is not spoken.

## What was searched
- Diffs: `git diff 70f8654a 421dbfb5 --stat`, and a word diff for each of the 13 changed records in this set. syr.demo.authority, syr.demo.unsettled, the figure records, syr.contested.bardaisan-nicene-floor and the unchanged round 1 records show no change.
- Notes read: the "Round 1 review fixes" section in the notes for all 13 changed records; the notes for syr.demo.authority (no such section).
- Source passages opened (line ranges): Sozomen (npnf202) 28880-28892, 29005-29026, 29026-29072, 29140-29172, 29190-29200; Bar Hebraeus III 2240-2290, 2300-2330, 2340-2356, 2385-2392, 2474-2492, 2570-2592, and a search for Schahdost; Theodoret (npnf203) 6244-6253, 6268-6271, 13916-13930, 13940-13956, 13970-14003; Synodicon 17184-17192, 17650-17657, 17714-17721, 19017-19036; Parisot 36242-36248, 42448-42456; Addai lines 65, 91, 219-221; Cowper 50-60; ANF9 2195-2211.
- Searches: the 13 changed records for record-talk and for removed claims ("record", "survive", 341, "344-345", "twenty years", "great massacre", "never settled"); `records/syr/source` for a Theodoret source record (present: syr.source.theodoret-historia-ecclesiastica).
- Readability of my proposed wordings and two new sentences was checked with `engine.m1.gates.grade_text` (all FK below 7, FRE above 69). No gate CLI was run, and `engine.m9.cli` was not run. Nothing in the repo was changed except this file.

## Disposition

Written by the build thread after the recheck, 2026-12-20. No blocking finding. Finding 1 was applied: the Bar Hebraeus locus in `syr.force.shapur-persecution` now gives lines 2241 and 2272-2284. Findings 2 and 3 are left for the project lead and listed in the world's Open Gaps entry: the Valens sentences in `syr.gravity.persecution-endurance` are true to Theodoret but fall after that record's own years, and the two `name` fields and one divergence note still carry the three-paths frame. The records in this set stand at Cleared review.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
