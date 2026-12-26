# alx full-read fix pass: review, round 1, part 1 (doctrinal witness records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-alx`, HEAD `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`, base `6a47f10fec1d786618199a196adf3dbeee11e809`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 6 non-blocking; 0 dates to restore; 0 spoken-sentence rulings needed)

## Changed records

| Record | Changes (spans) | Result |
|---|---|---|
| alx.dw.apostolic | 4 (text x2, positions[2], use_note.means) | Pass, one non-blocking (finding 1) |
| alx.dw.church-failure | 2 (text x2) | Pass, one non-blocking (finding 2) |
| alx.dw.jesus | 1 (tensions[1]) | Pass |
| alx.dw.one-church | 1 (tensions[0]) plus two loci | Pass |
| alx.dw.record | 6 (text x3, positions[2], tensions[0], not_for[1]) | Pass, one non-blocking (finding 3) |
| alx.dw.resurrection | 2 (positions[0], tensions[0]) | Pass |
| alx.dw.suffering | 4 (text, positions[1], tensions[0], not_for[1]) | Pass, one non-blocking (finding 5) |
| alx.dw.was-jesus-god | 1 (tensions[1]) | Pass, one non-blocking (finding 4) |

Every added locus was opened. Each line range exists and says what the locus says. Front matter: no confidence mark changed in any of the eight; `use_note.status` is provisional in all eight; body is empty in all eight; each `means` is one sentence; no `not_for` exceeds three lines. No record-talk word or "modern" remains in any emic spoken field of the eight (grep for source, record, surviv, reach us, evidence, attested, documented, preserved, modern, scholar).

## Findings

1. NON-BLOCKING. alx.dw.apostolic, `text`: "Baptism, the eucharistia of bread and cup, and the scriptures read aloud were our practice, kept by custom." The only passage for "custom" is Clement, Stromata I.1, anf02 lines 27352-27356: "as also some in the dispensation of the Eucharist, according to custom enjoin that each one of the people individually should take his part." There "custom" governs one way of giving out the Eucharist that "some" follow. It does not say baptism and the reading of scripture were kept by custom. The sentence is a fair whole but leans "custom" over all three. Minimal fix: "Baptism, the eucharistia of bread and cup, and the scriptures read aloud were our practice."

2. NON-BLOCKING (over-shrinking). alx.dw.church-failure, `text`: OLD "Our greatest teacher was driven out by his own bishop, not by pagans." NEW "Our teacher Origen was bitterly accused by his own bishop, not by pagans." Removing "greatest" and the direct cause is right. But the record now no longer says that Origen left Alexandria at all, though two vendored texts with source records in this world say so in the community's own and near-contemporary words: Origen, Commentary on John VI.1 (alx.source.origen-comm-john), anf09 lines 24727-24731: "in spite of the obstacles presented by the storm in Alexandria ... We emerged from the storm, we were brought out of Egypt"; Eusebius VI.26, npnf201 lines 36330-36334: "Origen removed from Alexandria to Cæsarea". Jerome, Lives of Illustrious Men 54 (alx.source.jerome-de-viris), npnf203 lines 40537-40538: Demetrius "was so wildly enraged at him that he wrote everywhere to injure his reputation." The story record alx.story.origen-demetrius already tells "Origen wrote later of a storm in Alexandria that drove him out of Egypt." Minimal fix, added after the new sentence: "Origen wrote of a storm in Alexandria that brought him out of Egypt."

3. NON-BLOCKING (consistency inside the record). alx.dw.record, `positions[2]`: "The answer names the known flaws in what we have. Much of Dionysius comes through one historian. It favors the educated. What we have was filtered." After the fixer narrowed the second sentence to Dionysius, "It" now points to Dionysius's writings, which is not what is meant (the point is that the whole body of writings favors the educated; see `text` "The majority who could not write left almost nothing"). Minimal fix: "... Much of Dionysius comes through one historian. What we have favors the educated, and it was filtered."

4. NON-BLOCKING (wording). alx.dw.was-jesus-god, `tensions[1]`: "the translational gap: 'Trinity' as a participant today means it is a later, fuller account that this window only begins". The sentence does not parse; it can be read as saying the participant is the account. Meaning is not wrong. Minimal fix: "the translational gap: when a participant today says 'Trinity', they mean a later, fuller account that this window only begins".

5. NON-BLOCKING (unchanged sentence in a changed record). alx.dw.suffering, `text`: "Every threat and pain and punishment that comes from him, Origen insists, is never inflicted to injure the sufferers but always to do them good". Passage: Philocalia XXVII, origen_philocalia_lewis1911.txt line 436: "And so we think that every threat and pain and punishment, things that come from God, are never inflicted to injure the sufferers, but always to do them good." Origen's verb is "we think"; "insists" adds force the line does not carry. The words themselves match. Minimal fix: "Origen says" in place of "Origen insists".

6. NON-BLOCKING (second read, unchanged record). alx.dw.doubt, `text`: "Origen marked his own searching as discussion, not fixed teaching." Passage: De Principiis I.6.1, anf04 lines 24234-24236: "These subjects, indeed, are treated by us with great solicitude and caution, in the manner rather of an investigation and discussion, than in that of fixed and certain decision." Origen says this of "these subjects" (the end of all things), not of all his searching. Minimal fix: "On some hard questions, Origen marked his searching as discussion, not fixed teaching."

## Dates to restore

None. No AD year or span was removed or changed in any of the eight diffs. The fixers listed the editor-dated items they left: apostolic `not_for` "Athanasius's list of 367"; one-church `text` "after 318"; doubt `tensions` "post-325"; and every `use_note.years` pair. All stand as before.

## Rulings on the fixers' unsettled items

Every "Not settled" item in the nine notes files is a date resting on an editor's or the standard chronology. None is a spoken-sentence question for me to rule on. They are passed on unchanged under "For the project lead".

## Held claims checked

- alx.dw.resurrection, held "they gained nothing from it" (positions[0]). I searched Against Celsus (anf04 lines 35000-64000) for gain, profit, reward and advantage. The one hit, III.9, anf04 lines 42998-43001 ("no one would maintain that they did this for the sake of gain, when sometimes they would not accept even necessary sustenance"), is about later Christian teachers who travel to make converts, not the apostles. I.31 (lines 37299-37308) speaks of "a life of danger", not of gain. The hold is warranted. The new words "They faced danger and death for it" stand on I.31 and II.45 (lines 41037-41039, "at last suffered death for the doctrine of Jesus").
- No other record in the set lists a held claim.

## Removals and rewrites checked as warranted

- apostolic: "general, unobjected practice" (no passage says no one objected; Stromata I.19, anf02 lines 29597-29600, shows heretics who used "bread and water in the oblation, not according to the canon of the Church"). "did not think to show" (no passage). "a gap our writings do not fill" (Stromata I.1, anf02 lines 27496-27499, claims a line "derived directly from the holy apostles, Peter, James, John, and Paul"; Eusebius II.16, npnf201 lines 11850-11853, "they say that this Mark was the first that was sent to Egypt ... and first established churches in Alexandria"). The narrower limit, no rite-by-rite proof, holds: I found no rite-by-rite continuity account in the Clement, Origen, Athanasius or Eusebius files. "Clement says his own teachers kept the teaching they took from the apostles" matches lines 27496-27499. "Later tellers say" is right for Eusebius's "they say".
- church-failure: "When peace came, the community fought bitterly over them. The strict party demanded they stay out." Eusebius VI.43, npnf201 lines 38265-38267, puts the strict party at Rome under "Novatus, a presbyter of the church at Rome ... as if there was no longer for them a hope of salvation." The new words match. "brought the repentant back in, even at the deathbed" stands on VI.42 (lines 38137-38146) and VI.44 (lines 38856-38858).
- record: "to anyone who came" is contradicted by Against Celsus III.51, anf04 lines 44840-44845 (hearers "tested" and "instructed ... in private" and introduced "then, and not before"). The new sentence matches III.50, lines 44816-44818 ("by means of readings, and explanations of the things read, we lead men to the worship of the God of the universe"). "translations made by men with a stake in the outcome" became "only in Latin, from a translator who says he smoothed over what might offend": Rufinus's prologue, anf04 lines 22312-22320, says he follows his predecessor who "so smoothed and corrected" the "stumbling-blocks" that "a Latin reader would meet with nothing which could appear discordant with our belief. His example, therefore, we follow." Fair. "works" in the plural holds: this world also has alx.source.origen-comm-romans, a Latin text. Origen weighing readings matches Commentary on John VI.24, anf09 lines 26428-26432. "public" matches Against Celsus I.7, anf04 lines 36255-36257.
- suffering: "took the father of our teacher Origen" matches Eusebius VI.1, npnf201 lines 32432-32433 ("Leonides, who was called the father of Origen"). The ranking "counted for more than the theory" had no passage; "stood beside" is fair. VII.21 (lines 41004-41006) and VII.22 (lines 41084-41086, 41119-41121) match the plague sentences.
- one-church: added loci match: Stromata VII.17, anf02 lines 52996-52997 and 53000-53002 ("the one Church, which they strive to cut asunder into many sects"; "the ancient and Catholic Church is alone"), 53014-53019 (heresies named from a person, a place, a nation); Apologia contra Arianos 3, npnf204 lines 21993-21995 ("to the Bishops of the Catholic Church everywhere"). The new tension keeps the old limit in emic words.
- jesus, was-jesus-god, resurrection, record, suffering tension and not_for rewordings: wording-rule fixes only; no meaning added or lost, apart from finding 4.

## Consistency

- Inside the set, the eight changed records now name Origen the same way ("our teacher Origen") in church-failure, record and suffering, and use "later, stricter tests" the same way in record and resurrection. The Rufinus point in record agrees with apostolic's `not_for` ("we hold his words in a Latin version").
- church-failure now says Demetrius "bitterly accused" Origen; alx.story.origen-demetrius says the same and adds the storm. No contradiction; see finding 2.
- No two records in the set tell the same matter in different ways. Neither the Didymus matter nor "knowledge for all" appears in these nine records.

## Second read of unchanged records

The unchanged list has one record, alx.dw.doubt, so I read it whole, sentence by sentence.
- Clement on faith as foundation that grows: Stromata V.1, anf02 lines 40931-40933 ("one which admits of growth and perfection; for the common faith lies beneath as a foundation"). Fair.
- "Faith, he said, must not sit idle and alone. It must go with searching.": lines 41136-41140 ("must not be inert and alone, but accompanied with investigation"). Supported.
- Origen on what the apostles said plainly and what they left to lovers of wisdom: De Principiis Preface 3, anf04 lines 22439-22454. Supported.
- "Origen marked his own searching as discussion, not fixed teaching.": see finding 6.
- Hermas and double mind; proofs steady wavering minds: Stromata I.29, anf02 lines 31437-31446. Supported.
- Arsinoe: Eusebius VII.24, npnf201 (my read: lines 41343-41381): "schisms and apostasies of entire churches", "sitting with them from morning till evening for three successive days", Coracion "fully convinced". "Not a condemnation" is fair.
- Tensions and `not_for`: fair. "post-325" is a standard date, left as it is.

## For the build thread: same fault elsewhere

- alx.story.origen-demetrius, `tellable_as`: "the remembered rupture between the city's greatest teacher and its bishop". This is the same ranking ("greatest") the fixers removed from church-failure and record. Fix: "the remembered rupture between our teacher Origen and his bishop".
- alx.dw.was-jesus-god (in this set, not changed for this): the notes say "Arius ... first and highest creature" and "only God can join us to God" stand on Contra Arianos II.19, II.24 and II.70, which has a source record in this world (alx.source.athanasius-contra-arianos) but no entry in this record's `sources`. I did not open those lines. A locus should be added.

## For the project lead

- Dates left as they were, by the fixers' notes: apostolic `not_for` "Athanasius's list of 367"; one-church `text` "after 318"; doubt `tensions` "post-325"; every `use_note.years` pair in the nine records. These wait on your ruling on editor-dated years.
- From the suffering notes, unchanged: De Principiis II.9.8 (anf04 lines 27148-27151) also gives a general account that "the inequality of circumstances preserves the justice of a retribution according to merit." The record's guard against calling particular griefs "deserved" stays fair, because Origen leaves each case to God (lines 27151-27154). Whether the record should say more about that general account is your call.

## What was searched

- The diff of the eight changed records between base and HEAD; each record read whole in the working tree; the nine notes files.
- Every added locus line range, in anf02 (Clement), anf04 (Origen, Rufinus's prologue), anf09 (Origen on John), npnf201 (Eusebius), npnf204 (Athanasius), origen_philocalia_lewis1911.txt.
- Against Celsus, anf04 lines 35000-64000, for gain, profit, reward, advantage (resurrection hold).
- anf09 for "storm" and "out of Egypt"; npnf203 Jerome 54 (lines 40530-40560) for Demetrius and Origen's leaving (finding 2).
- records/alx for "driven out", "greatest teacher", "one historian", "stake in the outcome", "gained nothing" (consistency).
- The eight records for record-talk words and "modern".
- Not checked: the seven reading-card trims and the quoted YAML list item the build thread made. None of them is in this set.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
