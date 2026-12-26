# ijc full-read fix pass: independent review, round 1, part 7

Reviewer: independent Opus review, round 1

Repo branch `claude/records-full-read-ijc`, HEAD `2b2fa4e6`, base `09aa8fc1`.

VERDICT: REVISE (3 blocking, 1 non-blocking; 0 dates to restore)

## Records reviewed

| Record | Sentences changed (spoken and other fields) | Result |
|---|---|---|
| ijc.figure.marcian | 1 (`bridge_line`), plus one locus extended, body emptied | Pass |
| ijc.story.altar-of-victory | 9 (`text` 5, `telling` 2, `tellable_as` 1, `absent_detail` 1), loci extended, status, body emptied | REVISE (finding 1) |
| ijc.story.bees-of-milan | 5 (`text` 1, `absent_detail` 1, `modern_contrast` 1, `narrative_tier_justification` 1, locus), status, body emptied | Pass |
| ijc.story.callinicum-synagogue | 8 (`text` 4, `telling` 3, `absent_detail` 1), `modern_contrast`, `not_for`, one new `sources` entry, status, body emptied | REVISE (finding 2) |

Unchanged records read a second time: ijc.figure.pulcheria (finding 3), ijc.figure.theodosius (finding 4), ijc.figure.valens (no finding).

## Findings

### 1. BLOCKING. ijc.story.altar-of-victory, `absent_detail`, new sentence rests on a passage outside its source record's scope

Exact words (new): "Of the emperor's own deliberation we tell only what Ambrose later wrote. His letters were read before the council, and the emperor heeded them."

Passage the fixer cites: `cic/texts/npnf210_ambrose-select-works-letters.xml`, lines 44294-44300, Ep. LVII.3 (to Eugenius): "My letters were read in the consistory. Count Bauto ... was present, and Rumoridus ... Valentinian at that time listened to my suggestion, and did nothing but what the rule of our faith required." The lines exist and say this.

Scope: `records/ijc/source/ijc.source.ambrose-epistles.md` line 17 states the `work` as "Selected Epistles: Ep. 17-18 ..., Ep. 20 ..., Ep. 21 ..., Ep. 22 ..., Ep. 40-41 ..., Ep. 51 ..., Ep. 61-62 ..., Ep. 63 ...". Ep. 57 is not among them. No other ijc record cites Ep. LVII (searched `records/ijc` for "LVII" and "Ep. 57": the only hit is this record's new locus). So the second sentence is a new positive claim built on a passage outside the source record's stated scope, and the new locus clause "Ep. LVII.2-3 (the two petitions read in the consistory, and Valentinian heeded them, lines 44272-44302)" cites it.

On the limit itself (rule a): the old limit "we know the emperor's own deliberation only as its outcome" is mildly contradicted by Ep. LVII.3 (it names where the letters were read and who was present), so softening the limit was right. Within scope, Ep. XVIII.1 (lines 40926-40933) gives only the outcome: the emperor "did not approve the prayer of the heathen". The new limit sentence is true. Also, "before the council" would be heard as a church council in this world; the passage says "consistory", the emperor's own council.

Minimal fix: keep a softened limit and drop the new positive sentence. Reword to: "Of the emperor's own deliberation we tell little beyond its outcome." Take the Ep. LVII.2-3 clause out of the `ijc.source.ambrose-epistles` locus, or keep it only as the ground of that limit. List Ep. LVII.2-3 for the project lead as a possible widening of `ijc.source.ambrose-epistles`.

### 2. BLOCKING. ijc.story.callinicum-synagogue, `text` and `telling` (recorded), "a small town in the East"

Exact words (new, in both fields): "At Callinicum, a small town in the East, Christians burned the town's synagogue".

The fixer rightly took out "on the eastern frontier" (it rests on the editor's chronology, npnf210 line 1464, "Callinicum in Mesopotamia"). But the new word "small" is an added specific. It rests only on Ambrose's polemical belittling in Ep. XL.13, npnf210 lines 43255-43256: "If you are moved by the burning of a building of no importance (for what could there be in so mean a town?)". The narrator now voices Ambrose's argument as plain fact. Paulinus, whose Life the fixer added as a source in this same record, calls the place "a certain fortified city": `cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt` lines 4159-4160, "in the regions of the East [scan: "Hast"], in a certain fortified city". Ammianus calls it "a strong fortress, and also a great commercial mart": `cic/texts/ammianus-marcellinus_roman-history_yonge1862.txt` lines 17084-17085 (outside the Ammianus source record's scope, Book 27.3, but a vendored text that contradicts "small"). The telling is recorded audio; the brief allows only the fewest words that make a sentence true, and "small" is a new word that is not true on the vendored texts.

Minimal fix (both fields): "At Callinicum, a fortified town in the East," (Paulinus sec. 22), or simply "At Callinicum, a town in the East,". The Paulinus wording would need no new source entry: the record now cites Paulinus sec. 22-23.

### 3. BLOCKING (second read, unchanged record). ijc.figure.pulcheria, `bridge_line`, false limit

Exact words: "She and Justina are the two women we tell of with real power in the church's affairs."

Leo's collection prints Galla Placidia's own letter to Theodosius II, pressing Leo's cause on the faith: `cic/texts/npnf212_leo-great-gregory-great.xml` lines 7204-7240 (Ep. LVI): "For this cause we pray your clemency to oppose such disturbances with the Truth, and to order the Faith of the catholic religion to be preserved without spot". This lies within `ijc.source.leo-letters` (`work`: "with the surrounding Chalcedon-era correspondence"), and this world already tells of her acting: `ijc.limit.f5-ordinary-day` (line 30, "One of them, Galla Placidia, speaks in a letter"), `ijc.force.western-fragmentation` (line 20), `ijc.core.imperial-juridical` (line 26). So "the two women we tell of" is false within the world itself. The editor's lines 7191-7197 also list Licinia Eudoxia's letter on the same matter.

Minimal fix: "She and Justina are among the women we tell of with real power in the church's affairs."

### 4. NON-BLOCKING (second read, unchanged record). ijc.figure.theodosius, `bridge_line`

Exact words: "Two church historians, writing decades on, say the emperor did public penance."

Literally true: Sozomen VII.25 (`cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml` lines 42196-42198, "Theodosius publicly confessed his sin in the church, and during the time set apart for penance, refrained from wearing his imperial ornaments") and Theodoret V.17. But set after Ambrose's own letter, it reads as if the penance rests only on two later historians. Two in-scope witnesses also tell it: Augustine, City of God V.26 (`cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml` lines 11211-11217, "being laid hold of by the discipline of the church, did penance"; within `ijc.source.augustine-city-of-god`, "Book V.24-26"), and Paulinus, Life of Ambrose sec. 24 (Paulinus file lines 4278-4283 and the Latin at 4296-4304, "publicam ... paenitentiam"). This is one of the matters the brief names for consistency (Paulinus also tells the penance).

Possible fix: "Augustine, Ambrose's secretary Paulinus and two church historians, all writing years later, say the emperor did public penance." A `sources` entry for Augustine City of God V.26 and Paulinus sec. 24 would go with it.

## Consistency

- Within the set, no record tells an event against another after the changes. Marcian's new `bridge_line` and Pulcheria's `bridge_line` both rest on Anatolius's letter (npnf214 lines 20321-20352) and agree.
- Bees and Callinicum now both name Paulinus as Ambrose's secretary, with the same license line (`referenced-only`, the value every other ijc entry for `ijc.source.paulinus-vita-ambrosii` carries).
- Callinicum now says Paulinus tells it again; `ijc.demo.hypocrisy` (outside this set) agrees ("his follower Paulinus tells it too") but differs on three other points; see "For the build thread".
- Altar of Victory: no other ijc record names Julian as the restorer of the altar or calls Symmachus "most eloquent" (searched `records/ijc` for "Julian" with "altar" or "Victory", and for "eloquent").

## Checks that passed (changed records)

- ijc.figure.marcian. New `bridge_line` "The emperor who called the council meant all to agree in the right faith." Anatolius's letter, npnf214 lines 20323-20327: "there was need that all should agree in the right faith (for which purpose the most pious emperor had with the greatest pains assembled the holy Synod)". Fair; it is Anatolius's account of the emperor's purpose. Definition's opening, lines 20190-20193, confirmed. Citing Anatolius's letter under `ijc.source.chalcedon-acts` has precedent from before this pass (`ijc.figure.pulcheria`, unchanged locus "printed in Percival's editorial Notes (npnf214 from line 20321)"). "settle everything" removed: right (universal; the world's ruling keeps "settled" off Chalcedon). The record has no `use_note`, as no ijc figure record does (searched). Body empty.
- ijc.story.altar-of-victory. "Julian put it back" removed: right. Only the editor's introduction says it (npnf210 lines 40399-40401, "restored by Julian"); the Memorial's "a late one practised the ceremonies of his ancestors" (line 40705) is glossed "Julian" only by the editor's endnote. "it was later put back" stands on Memorial 5 (line 40728, "Justly did the act of the divine Constantius last but for a short time") and Ep. XVIII.32 (lines 41350-41353, "He commanded it to be removed, he did not command it to be replaced"); Gratian's removal on Memorial 18 (lines 40904-40906). Searched every vendored file of the world's source records for "Victory": no ancient text names Julian as restorer (Paulinus sec. 26, lines 4471-4482, tells Eugenius's later grant, not Julian's). "most eloquent" to "an eloquent voice": right; Ambrose grants eloquence without ranking (Ep. XVIII.2, lines 40936-40949) and Paulinus writes "Symmachus, eloquent as he was" (line 4476); "leading man of the day" is the editor's (line 40375). Telling changes are minimal and true. "survives" removed twice and "our record" removed: right. Status provisional; body empty; `means` one sentence; `not_for` two lines; license lines untouched. New Symmachus loci within the Memorial (in scope).
- ijc.story.bees-of-milan. "as full of speech as any in our record" to "full of words and writings": supported by Paulinus sec. 3, lines 3091-3093 ("the honeycombs of his writings"). The held claim "the same omen is told of other famous men" and its echoes: removal warranted. Searched all vendored files of the world's source records for "swarm of bees", bees with "mouth" or "lips", and "Plato": the only bees-at-the-mouth tale is Lactantius's note on the infant Jupiter (anf07 line 1251), a god's fable, and that text (Divine Institutes) is outside `ijc.source.lactantius-de-mortibus`. Secretary on sec. 42, lines 5446-5447 ("while he was dictating ... and I was taking it down"). Status provisional; body empty; license unchanged.
- ijc.story.callinicum-synagogue, other changes. "the usual remedy" to "a remedy": right (Ep. XL.6, lines 43163-43167). "judged it worse" to "judged it wrong too": right; "worse than heathen" is the editor's summary (line 43063), while Ep. XL.16 (lines 43306-43309) only asks "Shall, then, the burning of the temple of the Valentinians be also avenged?". "It left a burned community with nowhere to turn" removed: warranted; no vendored text of the world tells the community's later course (searched for "Callinic" in every vendored file of the world's source records: npnf210 and Paulinus alone tell the affair). `absent_detail` false limit corrected rightly: Paulinus sec. 22-23 (lines 4155-4174, 4250-4275, "These things, however, were written in a letter which he sent to his sister"). "No teller outside Ambrose's own circle backs his version" is true on that search. `modern_contrast` "to withdraw the rebuilding first ordered" stands on Ep. XLI.27 (lines 43970-43972, "I had indeed decided too harshly about the repairing of the synagogue by the bishop, but that has been rectified"). New Paulinus entry carries `referenced-only`, as do the five other ijc entries for that source. Status provisional; body empty; `not_for` two lines.

## Dates to restore

None. No AD year or span was removed or changed in these four records (diff read field by field: 384, 388, 412-413 and "a generation" all stand).

## Rulings on the fixers' unsettled items

- ijc.figure.marcian, `dates` and `names` years (c. 392, 450-457, 457): dates rule; left as they were. For the project lead.
- ijc.figure.marcian, `dates.floruit` "with Pulcheria convened Chalcedon 451": not a spoken field. Ruling: fair as a summary, but its "with Pulcheria" rests on the editor's summary of Pulcheria's Ep. LXXVII (npnf212 lines 7915-7917, "begs him to assist her husband in arranging for the Synod") and the editor's heading, not on a convening text; the Definition names Marcian and Valentinian (npnf214 lines 20190-20192). If ever voiced, say "Marcian called the council; Pulcheria stood beside him when the bishops laid the Definition on the altar" (Anatolius, lines 20343-20348).
- ijc.story.altar-of-victory, years 384: dates rule; left. For the project lead.
- ijc.story.altar-of-victory, `narrative_tier_justification` "both sides' own documents survive" and "The rare episode": not spoken. No ruling; for the project lead (archivist wording in an unvoiced field).
- ijc.story.altar-of-victory, `absent_detail` "is carried only as far as we wrote of it": fair. "we wrote" is the community's own voice, not archivist talk, and the parenthesis names what is told (Theodoret, Socrates, Sozomen), in line with entries 57-59.
- ijc.story.bees-of-milan, years 412-413, "fifteen to twenty years", "within a generation": dates rule; left. For the project lead.
- ijc.story.callinicum-synagogue, years 388: dates rule; left. For the project lead.
- ijc.story.callinicum-synagogue, Paulinus's cause for the burning (sec. 22, lines 4159-4161): not a spoken sentence now. Leaving it out is right for this pass (new content in a recorded telling).

## Second read of unchanged records

Read: ijc.figure.pulcheria, ijc.figure.theodosius, ijc.figure.valens (the three with limit, ranking or "only" shaped claims; ijc.story.dream-before-battle not read in full).

- ijc.figure.pulcheria: finding 3. Rest of `bridge_line` sound: "most pious and in all respects faithful" matches npnf214 lines 20345-20346 exactly (the phrase ends at line 20346); the Definition on the altar in Euphemia's martyry, lines 20343-20349.
- ijc.figure.theodosius: finding 4. "made the Nicene faith the law of the empire": fair on Sozomen VII.4 (npnf202 lines 40604-40624, the law at Thessalonica, the faith of Damasus and Peter, equal homage to the Three Persons). "His soldiers killed a crowd at Thessalonica": Sozomen VII.25 (lines 42165-42178). "dared not offer the sacrifice": Ep. LI.13 (npnf210 line 44183), sound.
- ijc.figure.valens: no finding. "Under him the Homoian creed ruled again, and bishops loyal to Nicaea went into exile once more": Socrates IV.2 (npnf202 lines 12302-12312, Valens favoring Eudoxius and Acacius, "Melitius he punished with exile") and IV.17 (lines 13186-13192, "ejecting out of almost all the churches of the East those who maintained the 'homoousian' opinion"); Augustine City of God V.26 (lines 11204-11206) agrees.

## For the project lead

- Ep. LVII.2-3 of Ambrose (npnf210 lines 44272-44302): a possible widening of `ijc.source.ambrose-epistles`, whose `work` line lists Ep. 17-18, 20-22, 40-41, 51, 61-63 only. If widened, the altar `absent_detail` sentence of finding 1 could return.
- Ammianus 23 on Callinicum (lines 17084-17085) lies outside `ijc.source.ammianus-marcellinus` (Book 27.3).
- Augustine City of God V.26 and Paulinus sec. 24 on Theodosius's penance: in scope, not yet cited by `ijc.figure.theodosius`.
- Whether a `floruit` line may say Pulcheria convened Chalcedon on the editor's summary of Ep. LXXVII.
- The dates items listed under the rulings above.

## For the build thread: same fault elsewhere

- `ijc.demo.hypocrisy` (changed in this pass by another fixer), representative `text`, line 25, keeps three things the Callinicum fixer corrected: "At Callinicum, on the eastern frontier," (editor's chronology only; use "a fortified town in the East" or "a town in the East"); "He judged it worse that anyone should answer for burning a Valentinian house" (ranking from the editor's summary, npnf210 line 43063); "It left a burned community with no recourse" (no vendored text tells it). The two records now tell the same event two ways.

## What was searched

- Diffs `09aa8fc1..2b2fa4e6` for the four changed records; each record read whole at HEAD; each notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/ijc/`.
- Source records' `work` lines: ambrose-epistles, symmachus-memorial, chalcedon-acts, paulinus-vita-ambrosii, leo-letters, theodoret-he, sozomen-he, socrates-he, augustine-confessions, augustine-city-of-god, ammianus-marcellinus.
- The 18 vendored files named by the world's source records, for: "Victory"; "Julian" with the altar; "swarm of bees", bees with "mouth" or "lips", "Plato"; "Callinic"; "Thessalonica" and "penance" in City of God; "Pulcheria" in Leo's letters.
- `records/ijc` for: "LVII", "Ep. 57", "Placidia", "eloquent", "frontier", "usual remedy", "judged it worse", "nowhere to turn", "any other teller", Paulinus and chalcedon-acts and ambrose-epistles license lines, `use_note` in figure records.
- Passages read at the lines quoted above in npnf210, npnf212, npnf214, npnf202, npnf102, the Paulinus file and the Ammianus file.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
