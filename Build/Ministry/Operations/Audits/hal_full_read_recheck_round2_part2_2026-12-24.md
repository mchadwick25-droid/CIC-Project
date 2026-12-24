# hal full-read fix pass: independent review, round 2 (targeted recheck), part 2

Reviewer: independent Opus review, round 2 (targeted recheck)

State judged: `78df7a85`. Fix round: `79918c49..78df7a85`. Base of the pass: `3a71d46a`. Records: eight doctrinal-witness records, all changed by the first pass. The fix round changed four of them: hal.dw.practices, hal.dw.record, hal.dw.suffering, hal.dw.was-jesus-god.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking)

Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` unless a file is named. "npnf203" is `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`.

## Round 1 items

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (the Nicene faith) | hal.dw.was-jesus-god | Yes, in other words. `positions[0]`, `use_note.means` and a new `sources` entry | npnf203 lines 41268-41269: "When he would not condemn the Nicene faith as represented by Athanasius". npnf203 lines 52880-52881: "You confess a Trinity in one Godhead. The whole world now confesses this". Keeping "The Trinity" beside "the Nicene faith" is right: both passages stand. |
| Finding 2 (the copyists) | hal.dw.practices | Yes, in other words. `text` and locus | Lines 47123-47124: "You give me comfort by the supplies you send me; you support my secretaries and copyists". The fixer's "supported" and "secretaries and copyists" are closer to this than round 1's "paid for Jerome's copyists". |
| Finding 3 (locus for "read in the churches") | hal.dw.record | Yes, locus only, as asked | Lines 46632-46633: "the copies of the Scriptures which are now scattered throughout the whole world". Inside the cited 46631-46656. |
| Date to restore 1 ("born after the great council") | hal.dw.was-jesus-god | Yes. "We were born after the great council." stands again. "had settled that" stays out, as round 1's own wording had it | No vendored ancient text I opened contradicts it. It agrees with hal.dw.authority ("after Nicaea"). See finding 1 below on the word "it" in the next sentence. |
| Faulty rulings | none | n/a | Round 1 part 2 ruled no sentence faulty. |
| Part 7, matter 5 and "same fault elsewhere" (God's sentence on Rome taken out) | hal.dw.practices | Yes, in every field: `text`, `positions[2]`, `tensions[0]`, `use_note.means`, `not_for[2]`, locus | Lines 26266-26268: "he might not seek to turn away by his prayers the sentence of God passed once for all. For the words of the Lord to Jeremiah concerning Israel applied equally to Rome". |
| The same matter 5 | hal.dw.suffering | Yes: `text`, `tensions[0]`, locus. "a proud city" stays out | Same lines. |
| Part 11 (says the removal was right) | hal.dw.practices, hal.dw.suffering | Declined, and rightly | Part 11 did not weigh Ep. 127 sec. 10. The lines above settle it. |
| Part 1, matter 12 (the same council clause) | hal.dw.was-jesus-god | Yes, same fix as the date above | As above. |
| Parts 1 and 7 ("partly burned") | hal.dw.suffering | Already gone; still gone | No "burn" in the record. |
| Part 15 (names the record as free of a fault) | hal.dw.jesus | No change needed | Read whole. |

No other finding, in any part's file, names a fault in hal.dw.jesus, hal.dw.marriage-ending, hal.dw.one-church or hal.dw.sin-grace. No year or span was removed from any of the eight records between `3a71d46a` and `78df7a85`. "416" stands in hal.dw.suffering `means` and `not_for[1]`.

## New or changed sentences, checked one by one

- hal.dw.practices, "Gifts from friends also supported Jerome's secretaries and copyists." True (47123-47124, Jerome's own lines, not the headnote on 47115-47117). The passage is inside div vii.iii, which `hal.source.vulgate-prefaces` registers.
- hal.dw.practices, "Jerome read it as God's sentence on Rome, passed once for all." True, and given as Jerome's reading. `positions[2]` and `means` say the same.
- hal.dw.practices, `tensions[0]`: the letter "reads Rome's fall as God's sentence", "mourns the city with sobs" and "does not reconcile them". True. Sec. 10 as above; sec. 12, lines 26320-26321: "My voice sticks in my throat; and, as I dictate, sobs choke my utterance." I read secs. 10, 12, 13 and the start of 14. None of them joins the two.
- hal.dw.practices, `not_for[2]`: "a claim that reading Rome's fall as God's sentence kept us from mourning it". A true guard. The old guard, which denied the reading, is gone.
- hal.dw.suffering, "God's sentence on Rome" among "Our answers", and "the letter that names God's sentence on Rome cannot stop mourning Rome". True. `text` agrees with hal.demo.suffering ("God's sentence on the city"), and the tension says the reading stands in a letter.
- hal.dw.was-jesus-god, `positions[0]`, `means` and the council clause: true (table above).

Loci added or changed, all printed: Ep. 127 sec. 10 at 26263-26269 and 26266-26268 (the cited words stand on 26267-26268); 47123-47124; 46631-46656; npnf203 41269 (heading "Chapter XCV.", div v.iii, registered by `hal.source.jerome-de-viris`). Every range is right and lies in its registered division. The one new entry carries `public-domain`, as the other hal entries for that source do. No duplicate or malformed entry in any of the eight records.

## Matters several records tell (spoken fields)

| Matter | Records | Result |
|---|---|---|
| 2. Blaesilla | hal.dw.suffering | "the crowd said fasting had killed her": the crowd's charge (8110-8112). Not tied to Jerome's leaving. Agrees. |
| 3. The attack | hal.dw.suffering | The women "told of ravages, murders, and fires" (28468-28470, "have deplored to me the ravages, murders, fires and outrages"). "our own house", "its goods were destroyed by the heretics" (Ep. 139, 28599-28600). No letter, no monastery burned, no Pelagius. Agrees. |
| 4. Marcella | hal.dw.suffering | Told only as beaten by soldiers, "or so Jerome was told" (26354-26358). Agrees. |
| 5. The sack | hal.dw.practices, hal.dw.suffering | God's sentence is back in both. No "Goths", "Alaric" or "proud city". Agrees. |
| 6. Paula and gifts | hal.dw.practices | The copyists sentence agrees. Nothing here tells her debt or years. |
| 7. Bethlehem's people | hal.dw.practices, hal.dw.one-church | "Jerome's secretaries and copyists" agrees. No claim that none of the men is named. |
| 10. The dream | hal.dw.practices | "the scholar who swore off his beloved books" stands on "Accordingly I made oath" (6499-6500). No place, no year, no enemies. Agrees. |
| 11. Nicaea | hal.dw.was-jesus-god | Agrees with hal.dw.authority. See finding 1 for one unclear word. |
| 12. Names | hal.dw.suffering, hal.dw.sin-grace | "Paula the younger" kept. No "Pelagius". Agrees. |
| 14. Limits in our own words | all eight | No banned archivist phrase in a spoken field. |

Matters 1, 8, 9, 13 and 15 are not told in these eight records. No hostile teller is voiced. None of the eight is a recorded telling.

## Findings

1. NON-BLOCKING. hal.dw.was-jesus-god, `text`: "We were born after the great council. In our day the whole world confessed it, and we never treated it as negotiable." Before the restoration, "it" pointed back to "the faith of the church". Now the nearest noun is "the great council", so a listener may hear that the whole world confessed the council. Jerome's words are about the Trinity: npnf203 lines 52880-52881, "You confess a Trinity in one Godhead. The whole world now confesses this". The sense can still be worked out from the sentence before, and the wording is round 1's own, so nothing here is untrue. Minimal fix: "We were born after the great council. In our day the whole world confessed that faith, and we never treated it as negotiable."

## For the project lead

- `use_note.years` in the eight records rests on the editor's dating; left by rule. Nothing new to add to round 1's list.

## What was searched

- The diffs `79918c49..78df7a85` and `3a71d46a..78df7a85` for all eight records; each record read whole at `78df7a85`; the "Round 1 review fixes" section of all eight notes files; every line in the other parts' round 1 files that names one of the eight ids.
- Passages opened: Ep. 127 secs. 10, 12, 13 and the start of 14; Ep. 39 secs. 2 and 6; Ep. 22 sec. 30 (the oath); Epp. 137 and 139; the prefaces to the Gospels, to Daniel, to Proverbs, and to Ezekiel i and iii; De Viris Illustribus XCV; Jerome's Apology II.4 and I.30; Letter LXXII sec. 1; Sulpitius I.8.
- All hal records for "God's sentence", "judgment on", "Nicaea", "Nicene" and "great council".
- The spoken fields of the eight records, by script, for the horizon words, years after 420, "Goths", "Alaric", "Ostia", "Pelagius", "Aventine", "August", "secretary", "burned", "driven". One hit: "driven out of Rome" in hal.dw.suffering is the crowd's threat against the monks (8113-8114), which is true.
- The gate checks horizon, quote-verbatim, quote-locus, reading-card, schema-validation, use-note-shape, no-build-attribution and voice-perspective, through `m1_world.py`: 0 findings each for hal.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
