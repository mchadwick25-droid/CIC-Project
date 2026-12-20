# witt full-read fix pass: independent review, round 1, part 7

Reviewer: independent Opus review, round 1

World: witt. Repo HEAD 7cca0c00df0539b6450ec254e977fdf3efa2886a against base 538bd05ad0c4b133c8554269f5e8aa4555c1009a. Set: 12 changed term records, 0 unchanged records.

VERDICT: REVISE. 3 blocking findings (the first covers 8 records), 5 non-blocking findings, 0 dates to restore.

Plain summary. The fixer's rewrites hold up well against the vendored texts. Every new or changed sentence I checked stands on the lines the notes give, and the large corrections (letter and spirit, merit, martyr, images, indulgence) are right and needed. The blocking items are small and mostly gate items the fixer saw and left: record-talk words ("Attested", "read this pass", "documented", "in our library", "confirmed") in eight `senses.evidential` fields, the word "modern" and "unattested" in the household record's spoken fields, and one new ranking word ("first") added in must-and-free.

## Table

| Record | Sentences changed (per notes) | Result |
|---|---|---|
| witt.term.household | 6 | REVISE: finding 2; non-blocking 4 |
| witt.term.hymn | 10 | PASS |
| witt.term.images | 5 | REVISE: finding 1; non-blocking 7 |
| witt.term.indulgence | 6 | PASS |
| witt.term.insurrection | 4 | REVISE: finding 1; non-blocking 6 |
| witt.term.justification | 3 | REVISE: finding 1; non-blocking 5 |
| witt.term.law-and-gospel | 6 | REVISE: finding 1 |
| witt.term.letter-and-spirit | 9 | REVISE: finding 1; non-blocking 8 |
| witt.term.marriage | 5 | REVISE: finding 1 |
| witt.term.martyr | 7 | PASS |
| witt.term.merit | 5 | REVISE: finding 1 |
| witt.term.must-and-free | 8 | REVISE: findings 1 and 3 |

## Findings

### 1. BLOCKING. Record-talk words in `senses.evidential` (8 records)

The brief makes `senses.evidential` a spoken field here and names "Attested" and "this pass" as build talk. The fixer kept them in images and marriage on the ground that "the gates pass"; that is not the standard this pass sets. Present text and a plain rewording for each:

- witt.term.images, `senses.evidential`: "Attested at both voices -- the Third and Fourth Sermons and the Apology, read this pass." Fix: "Both our voices say this: the Third and Fourth Sermons and the Apology."
- witt.term.justification, `senses.evidential`: "Attested throughout the confessional voice's own Article IV, and in the founder's own words to Erasmus -- both voices, weighted toward the Apology's technical development." Fix: "Our confession says this all through its Article IV, and our founder says it to Erasmus. The Apology works it out most fully."
- witt.term.law-and-gospel, `senses.evidential`: "Attested at every register we speak in, 1520 through 1531, from the founder's own treatises through the household catechism to the confession's own rule of reading." Fix: "We say this in every kind of writing we have, 1520 through 1531: our founder's treatises, the household catechism, and our confession's rule of reading." (Years kept as they stand.)
- witt.term.letter-and-spirit, `senses.evidential`: "Attested at a single work, a single register -- disclosed rather than claimed broader." Fix: "We say this in one work only, the answer to Emser." (Fixer's search of every luther_ and melanchthon_ file for "letter killeth" and "letter and the spirit" supports "one work".)
- witt.term.marriage, `senses.evidential`: "Attested at every register we use -- catechesis, exhortation, table, confession; documented only from the father's side, no woman's own voice on this term is in our library." Fix: "We speak of it in our catechisms, our exhortations, at table, and in our confession. We speak of it only from the husband's side. We give no woman's own words on marriage."
- witt.term.merit, `senses.evidential`: "Attested in the founding Theses, the confession, the Apology's own naming of the schools' Latin, and our hymnody." Fix: "We say this in the Theses, in our confession, in the Apology where it names the schools' Latin, and in our hymns."
- witt.term.must-and-free, `senses.evidential`: "Attested at all eight of the 1522 sermons and both confessional documents; the pairing's exact phrasing is single-register (the Sermons), the underlying liberty both voices." Fix: "We say this in the 1522 sermons and in both our confessional writings. The words 'must' and 'free' as a pair come from the sermons. The liberty behind them belongs to both our voices."
- witt.term.insurrection, `senses.evidential`: "Luther-only, cross-register, period-bound to 1521-22 -- confirmed; the 1531 Apology retrospect names Muentzer but is not this vocabulary." Fix: "Only our founder speaks this way, in 1521 and 1522. Our Apology later names Muentzer, but it does not use this language." (Apology line 10005 names Muentzer; checked.)

### 2. BLOCKING. witt.term.household: "modern" and "unattested" in spoken fields

- `senses.translational` (unchanged field in a changed record): "Do not hear 'household' as the modern nuclear family ... prescribed as the place where every Christian is formed -- stated as a duty, unattested as any actual house's practice." Two gate words: "modern" (a word the brief names as a gate failure in emic spoken fields) and "unattested" (record-talk).
- `false_friend` first line: "'household' heard as the modern nuclear family". Same word.
- Fix, translational: "Do not hear 'household' as parents and children alone, and do not hear the father's weekly examination as abuse. We mean a house of kin and servants under one head, who answers to God. Our books set it down as the place where every Christian is formed. We say it as a duty, not as what every house did." Fix, false_friend: "'household' heard as parents and children alone, without servants" (this matches the record's own `not_for` line "'household' as a family of parents and children alone, without servants").

### 3. BLOCKING. witt.term.must-and-free `plain_meaning`: new ranking "first"

- New words: "Some things are a 'must' that never bends, and faith is the first of them."
- Passage: cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 14790-14792: "The 'must' is that which necessity requires, and which must ever be unyielding; as, for instance, the faith". The sermon gives faith as an instance. It does not rank it first among the musts. The rewrite added a ranking. The record's own new `use_note.means` says "such as faith", which is the right reading.
- Fix: "Some things are a 'must' that never bends, such as faith."

### 4. NON-BLOCKING. witt.term.household `sources` locus line numbers

- New locus: "Augsburg Confession, Article XVI -- the Gospel 'does not destroy the State or the family' (melanchthon_augsburg-confession, lines 419-422)".
- The words stand at cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 423-425: "Meanwhile, it does not / destroy the State or the family, but very much requires that they be / preserved as ordinances of God". Lines 419-422 are the condemnations of the Anabaptists and of those who place perfection in forsaking civil offices. The notes give the same wrong lines.
- Fix: change the locus to "lines 423-425". The quoted words match.

### 5. NON-BLOCKING. witt.term.justification `senses.translational`: settles what the world's contested record holds open

- New words: "Our Apology ties the two together. To be made just is to receive the remission of sins, and so to be accounted just."
- The content stands on the Apology: cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 1082-1089: "And because 'to be justified' means that out of unjust men just men are made, or born again, it means also that they are pronounced or accounted just. For Scripture speaks in both ways ... faith alone makes of an unjust, a just man, i.e., receives remission of sins." Not wrong.
- But "and so" reads as an order between the two wordings, made first and accounted following. The world's contested record (records/witt/contested_claim/witt.contested.justification-accounted-and-made.md, `concedes`) says: "What cannot be settled from this record is which wording, if either, is fundamental and which derivative", and its `not_for` bars "either reading of 'accounted' and 'made' as the settled confessional position". The old sentence ("Our own texts leave open exactly how the two relate") was too broad, but the new one leans the other way.
- Fix: let the Apology speak: "Our Apology holds the two together. It says that to be justified means that unjust men are made just, and 'it means also that they are pronounced or accounted just. For Scripture speaks in both ways.'"

### 6. NON-BLOCKING. witt.term.insurrection: one fix made in two fields, not in three others

- The fixer changed "refusal of force" to "refusal to rise by force" in `senses.personal` and `senses.translational`, because the same Earnest Exhortation tells princes to "oppose the evil with all the power of their sword" (cic/texts/luther_works-v3-selected_various1930.txt, lines 10958-10959) and refuses only insurrection ("no insurrection is ever right, no matter how good the cause", lines 10976-10977).
- Left as before: `plain_meaning` "Still, we refused violence and trusted God"; `quick_meaning` "a refusal of violence"; `use_note.means` "restrained by refusing violence". In context these read as the common man's violence, so they are not wrong, but the record now says it two ways.
- Fix: `plain_meaning` "Still, we refused to rise by force and trusted God to watch over his own Word." `quick_meaning` "Our 1522 stance: sympathy for real grievance, but no rising by force." `use_note.means` "... restrained by refusing to rise by force and trusting God to guard his Word, bound to that year."

### 7. NON-BLOCKING. witt.term.images `senses.informational`: quoted span recast

- Record (unchanged field): "'Images are unnecessary, and we are free to have them or not, although it would be much better if we did not have them. I am not partial to them'".
- Text: cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 15062-15065: "concerning them also it is true that they are unnecessary, and we are free to have them or not, although it would be much better if we did not have them. I am not partial to them." The opening three words inside the quotation marks ("Images are unnecessary") are not the text's words. The fixer saw this and left it.
- Fix: "Images, we say, 'are unnecessary, and we are free to have them or not, although it would be much better if we did not have them. I am not partial to them'".

### 8. NON-BLOCKING. witt.term.letter-and-spirit `use_note.not_for` routing line now overlaps the record's own meaning

- The record now means (rightly) "law and grace, two kinds of preaching" (Answer to Emser, cic/texts/luther_works-v3-selected_various1930.txt, lines 18143-18147: "declares that there are two kinds of preaching or ministries"). The kept `not_for` line reads "Law and Gospel as two kinds of speech". A reader of the use note may now find the record barring the very thing it says.
- Fix: "the Law and Gospel distinction in general, rather than this reading of Paul's words".

## Dates to restore

None. I read every hunk of the 12 diffs. No AD year or span was removed or changed. Years kept as they were include 1517, 1520, 1529, 1530 (indulgence), 1522 and 1521-22 (insurrection, images, must-and-free), 1529 (must-and-free), 1520 through 1531 (law-and-gospel), and every `use_note.years`. In hymn, "decades on" became "some forty years on", which is Walter's own phrase ("Some forty years ago", cic/texts/luther_hymns_bacon-allen.txt, line 752); not an editor's date.

## Rulings on the fixers' unsettled items

- household: lower-case quotation "the simple way a father should present them to his household" against the title-case heading (cic/texts/luther_small-catechism_smith1994.txt, line 51). Ruling: supported. Case only; words match.
- household, hymn, indulgence, insurrection, justification, law-and-gospel, letter-and-spirit, marriage, martyr, merit, must-and-free, images: "dates left as they are". Ruling: policy item, carried below unchanged.
- images: `senses.personal` "the 1522 crisis's own test case". Ruling: date item, left for the project lead. The content ("test case") is fair: the Third and Fourth Sermons (lines 15028-15206) take images as a chief case of liberty made law.
- images: `senses.evidential` keeps "Attested" and "read this pass". Ruling: build talk in a spoken field. See finding 1 for the rewording.
- indulgence: "by 1530" against the Triglotta heading's 1531 for the Apology. Ruling: fair. The 1531 is an editor's heading, not an ancient text, so nothing contradicts it; it stays under the dates rule.
- insurrection: whether to name the Admonition to Peace, which holds the same sympathy and refusal (cic/texts/luther_works-v4-selected_various1931.txt, lines 10650-10654 "they, too, are fair and just"; 11112-11118 "I have never drawn sword"). Ruling: scope question; carried below.
- justification: `false_friend` first line keeps the scare-quoted words 'declared righteous but not changed'. Ruling: fair. The quotation marks frame a misreading to avoid; the line attributes the words to no text.
- justification: the Bondage of the Will locus ("the 'grand hinge' remark") points to free will. Ruling: the locus is not spoken; no spoken sentence rests on it. Fair as it stands; a better locus would help. Carried below.
- letter-and-spirit: the Philadelphia general introduction source now carries no sentence. Ruling: not a spoken matter; carried below.
- marriage: `senses.evidential` keeps "Attested". Ruling: build talk in a spoken field. See finding 1. The limit inside it ("no woman's own voice on this term") is true: the Table Talk's woman speakers are Katharina on prayer (cic/texts/luther_table-talk_bell1886.txt, lines 3146-3148) and the Eisleben matron on faith in dearth (lines 2831-2845); neither speaks of marriage.
- martyr: the hymn heading says "in the year 1522" and Bacon's bracket gives 1523. Ruling: no spoken field states a year; nothing to change.

## Second read of unchanged records

The unchanged list for this set is empty, so no record was read under this heading.

## Consistency

- Household and marriage both now say the house is where the catechism "is meant to be taught". Consistent with each other and with the Large Catechism (cic/texts/luther_large-catechism_bente-dau1921.txt, lines 240-242).
- "A father is a priest in his own house": removed from household. I searched luther_works v1-v4 and v6, both catechisms, the Table Talk and the Letters for priest or bishop within 80 characters of house, family or children; no passage ties the priesthood to the father's office. The removal is warranted. No other witt record carries the phrase (search of records/witt).
- Martyr accounts: the martyr record now holds the Brussels two (Hymn V and Currie lines 8296-8335), Henry von Zutphen (Currie lines 9358-9360) and "others". Leonhard Kaiser is also in Currie (lines 11140-11147, "About Leonhardt Kaiser's death"), so "others ... such as Henry of Zutphen" is true. This matches witt.demo.true-priests-by-no-ordination line 49 ("such as Henry of Zutphen and Leonhard Kaiser").
- Woman's words: marriage keeps its limit to this term; true (see rulings).
- Letter-and-spirit and law-and-gospel: letter-and-spirit now speaks of the two ministries of the Old and New Testament; law-and-gospel now bars hearing the pairing as "the books of the Old Testament against those of the New". Not a contradiction: the Emser passage speaks of ministries, and law-and-gospel bars only a split by books. See finding 8 for the routing line.
- Marburg, the Confutation's text and the visitation do not arise in this set.

## For the project lead

- Dates: whether AD years resting only on editors' dating may be voiced. Every such year in these 12 records stands as before.
- witt.term.insurrection: whether the record should name the 1525 Admonition to Peace, which carries the same sympathy and refusal of rising, or keep its scope to 1521-22 alone.
- witt.term.justification: whether to replace the Bondage of the Will locus with a passage on justification.
- witt.term.letter-and-spirit: whether to keep the Philadelphia general introduction in `sources` now that no sentence rests on it.

## For the build thread: same fault elsewhere

- Stale quotation of the old martyr evidential words, now removed from witt.term.martyr as a false limit and a ranking: witt.dw.true-priests-of-gods-own-making, `sources` locus, line 31: "'a single hymn, a single register... the weakest evidentiary base of any term we hold'"; witt.demo.true-priests-by-no-ordination, `sources` locus, lines 26-27: the same words.
- witt.voice.craft line 37 (guard): "We do not compare a person's trouble to our one martyr story." The Letters hold more martyr stories (Zutphen, Kaiser). "our one martyr-song" (line 36 and witt.dw.true-priests-of-gods-own-making line 69) is true and is not this fault.
- Same unproven ranking as the old martyr line: witt.term.transubstantiation `senses.evidential`, line 41: "A single work, single register -- the weakest evidentiary base of any term in our lexicon." (also `divergence_note`, line 15). It also carries record-talk.
- "Attested" and like words in `senses.evidential` very likely stand in other witt term records outside this set; I checked only these 12.

## What was searched

- Diffs: `git diff 538bd05a..7cca0c00` for each of the 12 paths, read whole; each record read whole in the working tree; each notes file read whole.
- Passages opened and read against every changed sentence: Large Catechism (bente-dau1921) lines 236-250, 1690-1718, 3803-3808, 4238-4297; Small Catechism (smith1994) headings by grep "simple way" and "how you should teach"; Augsburg Confession (anon-pg275) lines 414-428, 710-716, 762-767; Apology (bente-dau1921) lines 568-590, 866-870, 1076-1095, 1422-1427, 2054-2063, 3872-3879, 5065-5070, 6363-6378, 7585-7587, 8509-8516, 8683-8688; luther_works-v1 lines 350-387, 1158-1314; luther_works-v2 lines 6484-6500, 11780-11822, 13178-13186, 14786-14800, 14925-14936, 15028-15036, 15060-15066, 15105-15117, 15142-15147, 15164-15167, 15200-15210, sermon headers 14827, 14964, 15133; luther_works-v3 lines 10955-10980, 17756-17762, 17785-17826, 17902-17912, 17972-17986, 18080-18104, 18140-18150, 18208-18245, 18276-18284; luther_works-v4 lines 10650-10655, 11110-11119; luther_hymns_bacon-allen lines 120-136, 552-600, 740-790, 855-868, 1005-1020, 3655-3672; luther_table-talk_bell1886 lines 270-280, 2828-2845, 3010-3016, 3143-3152; Currie lines 8294-8336, 9355-9362, 11138-11150.
- Searches: "family" and "household" in the Augsburg Confession and Apology; "catechi" in both; priest or bishop near house, family, children in luther_works v1-v4 and v6, both catechisms, Table Talk and Letters; "melod" in the hymns file; "kaiser", "zutphen", "martyr" in Currie; "matron", "Eisleben", "Kate", "my wife" in the Table Talk; the visitation instructions' source record (unvendored); record-talk words across the 12 records; "priest in his own house", "measured entirely by the weak", "namely, of Christ alone", "one martyr", "martyrology", "weakest" across records/witt.
- Front matter: no confidence tier changed in any diff; `use_note.status` is provisional in all 12; bodies are empty in all 12; `use_note.means` is one sentence in each; `not_for` has 2 to 4 lines in each. None of the six build-thread gate edits falls in this set.
- Not checked: the fixer's claim that luther_hymns_bacon-allen.txt holds 72 numbered hymn headings (not spoken); the Secular Authority line 12240-12241 quotation in law-and-gospel and the Thesis 58 line in merit (both unchanged, notes report a match; not reopened).

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
