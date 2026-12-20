# Witt full-read review, round 1, part 6 (term records: contrition to grace)

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, HEAD `7cca0c00df0539b6450ec254e977fdf3efa2886a`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`. Set: 12 CHANGED term records; the UNCHANGED list for this part is empty.

VERDICT: REVISE. 12 blocking (11 of them one gate fault, `senses.evidential` record or build talk, one per record), 4 non-blocking. Dates to restore: 0.

The fixers' own rewrites are sound. Every changed sentence I checked stands on the passage the notes give, and every quoted span I checked matches. The blocking items are (a) the `senses.evidential` field, which this brief names as spoken, still carries "Attested", "read this pass" and similar talk in 11 of 12 records, and (b) one `quick_meaning` whose "only" now contradicts its own record and the treatise.

## Table of changed records

| Record | Sentences changed (spoken) | Result |
|---|---|---|
| witt.term.contrition | 1 (`senses.informational`) | Change sound. Blocking: evidential (F1). |
| witt.term.daily | 1 (`senses.personal`) | Change sound. Blocking: evidential (F2). |
| witt.term.death | 1 (`senses.informational`) | Change sound. Blocking: evidential (F3). |
| witt.term.doctrines-of-men | 3 (`plain_meaning`, `senses.informational` quote, `use_note.means`) | Changes sound. Blocking: evidential (F4), `quick_meaning` false limit (F12). Non-blocking F16. |
| witt.term.faith | 3 sentences in `senses.informational`, 1 in `senses.personal` | Changes sound. Evidential clean. Non-blocking F15. |
| witt.term.fasting | 1 (`senses.personal`) | Change sound. Blocking: evidential (F5). Non-blocking F14. |
| witt.term.fear-and-love-god | 3 (`senses.informational` x2, `false_friend`) | Changes sound. Blocking: evidential (F6). Non-blocking F13. |
| witt.term.free-will | 2 (`senses.personal`, `use_note.not_for`) | Changes sound; false limit correctly removed. Blocking: evidential (F7). |
| witt.term.given-for-you | 5 ("two words" in five fields) | Changes sound. Blocking: evidential (F8). |
| witt.term.good-works | 1 (`senses.personal`) | Change sound. Blocking: evidential (F9). |
| witt.term.gospel | 0 (locus and body only) | Sound; status rightly left `reviewed`. Blocking: evidential (F10). |
| witt.term.grace | 1 (`senses.informational`) | Change sound. Blocking: evidential (F11). |

Front matter, all 12: no confidence mark raised (no `confidence` lines in any diff); `use_note.status` is `provisional` in the 11 records whose spoken fields changed, `reviewed` in gospel where none changed; every body is empty; each `use_note.means` is one sentence; `not_for` has at most four lines (faith has four). No "modern", modern scholar's name or post-window year appears in any spoken field.

## Findings

### F1 to F11. BLOCKING. `senses.evidential` carries record or build talk (gate)

The brief names `senses.evidential` as a spoken field for term records. Each fixer's note says the field was left because it is not in `engine/m1/spoken_fields.py`. For this world that is wrong. Each line below holds a gate word ("Attested", "this pass", "library", "OCR-degraded", "witness", "disclosed", "register", "voices"). The rewordings keep each line's own claim and add none.

- F1. witt.term.contrition, `senses.evidential`: "Attested in the founding Theses, the Babylonian Captivity, and the confession and Apology alike." Fix: "Our founding Theses, the Babylonian Captivity, our confession and its Apology all say this."
- F2. witt.term.daily, `senses.evidential`: "Luther-only, single-register (catechesis) -- disclosed rather than claimed as confessional too." Fix: "This is our founder's word, taught in his catechisms."
- F3. witt.term.death, `senses.evidential`: "Attested for death as the terror faith overcomes at both voices; the sleep and burial register is specifically the founder's own." Fix: "Both our founder and our confession speak of death as a terror that faith overcomes. The words of sleep and burial are our founder's own."
- F4. witt.term.doctrines-of-men, `senses.evidential`: "Attested at the treatise's own title and the Apology's defense of Article XV, read entire this pass." Fix: "Our founder's treatise says it in its title, and the Apology says it in defending Article XV."
- F5. witt.term.fasting, `senses.evidential`: "Attested at both catechisms, the confession's own defense of the practice, and the Apology, read this pass." Fix: "Both catechisms, our confession's defense of the practice, and the Apology all say this."
- F6. witt.term.fear-and-love-god, `senses.evidential`: "Attested throughout the Small Catechism's own repeated structure." Fix: "Our Small Catechism repeats these words at the head of each commandment after the first."
- F7. witt.term.free-will, `senses.evidential`: "The one sustained argument in our library, weighted to a single OCR-degraded work; the confession's own statement is the cleaner witness." This is build talk and also a ranking ("The one sustained argument"). Fix: "Our founder argues this at length in his book against Erasmus. Our confession states it briefly in its article on free will." (AC XVIII, cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 450-454, "Article XVIII: Of Free Will.")
- F8. witt.term.given-for-you, `senses.evidential`: "Attested as quotation of the institution words in the Apology, and developed at length in the Large Catechism." Fix: "The Apology quotes these words of institution, and the Large Catechism comes back to them more than once." (Apology lines 5161 and 9182; Large Catechism lines 4136, 4207, 4372-4377; see ruling R2.)
- F9. witt.term.good-works, `senses.evidential`: "Attested in the founder's own treatise and the confession's answer to the standing accusation against us." Fix: "Our founder's treatise on good works says this, and so does our confession where it answers the charge against us."
- F10. witt.term.gospel, `senses.evidential`: "Attested from the founding Theses through the confession's own definition of the Church." Fix: "We say this from our founding Theses to our confession's definition of the Church." (A spoken field then changes; set `use_note.status` to provisional.)
- F11. witt.term.grace, `senses.evidential`: "Attested across the household catechism, the sermons, and our own hymnody." Fix: "Our household catechism, our sermons, and our hymns all speak this way."

witt.term.faith's evidential ("Found in the founder's treatises, sermons, household catechism, and both confessional documents.") passes.

### F12. BLOCKING. witt.term.doctrines-of-men, `quick_meaning`: a false limit against its own record

Words: "Human rules bound on the conscience. Rejected only when they claim to earn grace."

After this pass the record's `plain_meaning` reads "We reject only the ones that claim to earn grace, or that make a free thing a must", `world_word` reads "refused only when made a merit or a 'must'", and `use_note.means` names both grounds. The `quick_meaning` keeps one ground under "only". The treatise the record quotes rejects a rule that makes a must of a free thing, as a ground of its own: cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 15979-15982, "it is wicked to make a necessity and a commandment of that which is free, and to pretend that something does defile and is sin of which Christ Himself says that it is no sin". The field was not changed in this pass, but the fixer's own change to `plain_meaning` makes it contradict the record.

Fix: "Human rules bound on the conscience. Rejected only when they claim to earn grace or make a free thing a must."

### F13. NON-BLOCKING. witt.term.fear-and-love-god: the "every commandment" claim the fixer corrected still stands in other fields

The fixer changed "opens the explanation of every commandment" to "each commandment after the first" and called the old words a stretch. These fields keep the old universal: `world_word` "the formula opening every commandment''s explanation"; `quick_meaning` "The words that open each explanation"; `senses.personal` "This formula came back at every commandment"; `senses.translational` "the First Commandment restated at every single commandment". The fixer's notes list `world_word` and `senses.translational` as "supported". The record now tells the count two ways. Not blocking, because the First Commandment's explanation itself opens "We must fear, love, and trust God more than anything else" (cic/texts/luther_small-catechism_smith1994.txt, line 59), so the words do appear there, and the Large Catechism tells us to "let this declaration run through all the commandments, like a hoop in a wreath" (cic/texts/luther_large-catechism_bente-dau1921.txt, lines 2492-2494).

Fix: `world_word` "'fear and love God' -- the formula opening the explanation of each commandment after the first". `quick_meaning` "The words that open each explanation after the first: fear and love God. They lead back to trust." The personal and translational lines may stay, since the Large Catechism's "run through all the commandments" supports them.

### F14. NON-BLOCKING. witt.term.fasting, `senses.personal`: the old word was supported

The fixer replaced "a free bodily discipline against complacency" with "to curb the flesh" and classed the old words as unsupported ("no passage gives complacency as fasting's purpose"). The same Apology sentence the fixer cites goes on: "in order to curb the flesh, lest satiety may overpower us, and render us secure and indifferent" (cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 6950-6952). "Secure and indifferent" is complacency. The new words are true and closer to the text, so nothing is wrong now. The class in the notes is wrong. Optional fuller wording: "a free bodily discipline to curb the flesh, so we do not grow secure and careless".

### F15. NON-BLOCKING. witt.term.faith, `senses.informational`: "the instance" can still read as a ranking

New words: "In the sermons faith is the instance of a ''must''". The sermon reads "as, for instance, the faith" (cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 14790-14793). "The instance" can be heard as "the one case", which is the singular the fixer meant to remove. Fix: "In the sermons faith is given as an example of a ''must''".

### F16. NON-BLOCKING. witt.term.doctrines-of-men, `senses.personal`: "those who would refuse all order"

Kept words: "from the other side, against those who would refuse all order". The source the fixer added for it says something narrower. The First Sermon rebukes those who pressed changes: "Now do not make a "must" out of what is "free," as you have done" (cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 14796-14797). The Fourth Sermon says of pope and emperor on images that "both were wrong ... They wished to make a "must" out of that which is free" (lines 15067-15071). Neither passage speaks of refusing all order. Fix: "from the other side, against those who would force changes on others".

## Dates to restore

None. No diff in this set removed or changed an AD year or a span. `senses.translational` in witt.term.faith keeps "by 1529"; every `use_note.years` is unchanged.

## Rulings on the fixers' unsettled items

- R1. All 12 records, "`senses.evidential` carries record-talk or build talk ... left as it is". Ruling: for this world the field is spoken. Eleven lines fail the gate (F1 to F11); faith's passes.
- R2. witt.term.given-for-you, evidential "developed at length in the Large Catechism" (fixer: "overstates a single paragraph"). Ruling: fair. The Large Catechism comes back to the words in several places: line 4136 ("given and shed FOR YOU"), line 4207 ("Given and shed for you. As if"), lines 4372-4377 ("put yourself into this YOU"). The gate words still need the F8 rewording.
- R3. witt.term.free-will, quoted spans from the Bondage of the Will against the OCR-degraded file. Ruling: supported. The file reads, apart from OCR noise, "Allow us to be assertors, and to study and delight in assertions" (cic/texts/luther_bondage-of-the-will_cole1823.txt, lines 754-755), "The Holy Spiri t is not a sceptic" (line 757), "two kingdoms in the world mutually miUtatingagainst each other.--That Satan reigns in the one" (lines 14747-14749), "-^n the other kingdom €3mst rei^s" (line 14758). The words are the same.
- R4. All 12 records, `use_note.years` resting on standard chronology. Policy; under "For the project lead".
- R5. witt.term.good-works, "Good Works source locus says the treatise's Decalogue exposition was not read". Not a spoken sentence. No kept sentence I read rests on it. Policy note only.

## Second read of unchanged records

The UNCHANGED list for this part (`witt_R6_unchanged.txt`) is empty. No second read was done.

## For the project lead

- The dates question stands as the brief describes. All 12 records keep `use_note.years` spans that rest on standard dating.
- witt.term.death now follows the vendored English (Bacon), which says "our churches", not "churchyards". This set holds no German text of the 1542 preface, so I could not check the German word against it.
- Several records quote the Small Catechism from cic/texts/luther_small-catechism_smith1994.txt, a 1994 translation. Its licence basis is outside this review.

## For the build thread: same fault elsewhere

- The F1 to F11 evidential fault is likely in other witt term records. Every fixer's note in this set carries the same "left as it is" line, so other parts' records probably do too.

## What was searched

- Read every diff from base to HEAD for the 12 records, each record whole, and each notes file in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/witt/.
- Opened every passage the notes cite for changed sentences: luther_works-v1-selected_jacobs-spaeth1915.txt (1264-1265, 6850-6872); luther_works-v2-selected_jacobs-spaeth1916.txt (8960-8985, 14640-14700, 14785-14800, 15060-15072, 15215-15260, 15700-15726, 15975-15982); luther_works-v3-selected_various1930.txt (10650-10656); luther_large-catechism_bente-dau1921.txt (60-80, 325-340, 2480-2500, 2966-2977, 3912-3922, 4368-4382); luther_small-catechism_smith1994.txt (55-70, 185-190, 305-315, 518-538, 545-592, and every "We must fear" line); luther_hymns_bacon-allen.txt (950-995); luther_bondage-of-the-will_cole1823.txt (750-762, 14745-14762, 15060-15072); melanchthon_augsburg-confession_anon-pg275.txt (340-348, 448-455, 543-553, 572-590, 1228-1236); melanchthon_apology-augsburg-confession_bente-dau1921.txt (655-670, 898-906, 5076-5130, 6685-6693, 6940-6956).
- Searched the Large Catechism and Apology for "for you"; the Apology, works v1 and v2 for "antinom"; the Apology for "curb the flesh"; cic/texts/luther* for "coemeter" and "Schlafh" (no German funeral preface found).
- Grepped the spoken fields of all 12 records for source, record, surviv, reach us, evidence, attested, documented, preserved, modern, library, this pass, OCR.
- Checked engine/m1 for "evidential" (only engine/m1/schemas.py, line 534).

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
