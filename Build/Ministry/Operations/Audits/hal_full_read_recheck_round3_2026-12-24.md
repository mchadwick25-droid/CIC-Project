# hal full-read fix pass: independent review, round 3

Reviewer: independent Opus review, round 3 (final targeted recheck)

Diff judged: `git diff e86e399c 1f1b3adf -- records/hal` (17 records). Branch `claude/records-full-read-hal`, HEAD `1f1b3adf`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking)

All six round 2 blocking findings are fixed. All the non-blocking findings are fixed too. I count ten of those in the round 2 files, not the nine the brief names (part 1 has two, part 2 one, part 3 one, part 4 one, part 5 two, part 6 two, part 9 one).

"J" is `cic/texts/npnf206_jerome-principal-works.xml`. "R" is `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`. "S" is `cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`.

## Round 2 findings

| Part | Record | Severity | Fixed? | Checked against |
|---|---|---|---|---|
| 1, finding 1 | hal.dw.empire, `text` | non-blocking | Yes. "men who put on chains for show" | J 6355-6358 "when you see them loaded with chains and wearing their hair long like women"; J 6365-6366 "feign a sad mien and pretend to make long fasts while at night they feast in secret" |
| 1, finding 2 | hal.dw.believe, `text` | non-blocking | Yes. The oath is in the dream and the zeal comes after | J 6499-6503 "Accordingly I made oath ... Dismissed, then, on taking this oath, I returned to the upper world"; J 6510-6511 "thenceforth I read the books of God with a zeal greater" |
| 2, finding 1 | hal.dw.was-jesus-god, `text` | non-blocking | Yes. "that faith" points back to the faith of the church | R 52880-52881 "You confess a Trinity in one Godhead. The whole world now confesses this" |
| 3, finding 1 | hal.term.hebraica-veritas, prefaces locus | non-blocking | Yes. The range holds both quotes | J 47200 "the expenditure of much time and energy"; J 47205-47206 "a certain Hebrew who encouraged me" |
| 4, finding 1 | hal.term.pelagianism, `quick_meaning` | non-blocking | Yes. No stated cause is left, and it matches `plain_meaning` and `use_note.means` | J 28470-28474; J 28598-28600 "completely destroyed by the onslaughts of the heretics" |
| 5, finding 1 | hal.term.propositum, five fields | BLOCKING | Yes, in every field where it stood | J 12474-12477, note on "vows": "Propositum." The limit now speaks of Eustochium alone. J 5488-5489 "draw from your monastic vow not pride but fear" gives no Latin |
| 5, finding 2 | hal.term.virginitas, `senses.translational` | non-blocking | Yes. Rufinus is named. See finding 1 below for one loose word | R 50531-50536, 50742-50745 |
| 5, finding 3 | hal.term.xenodochium, `senses.informational` | non-blocking | Yes | J 21471-21472 "I may die a beggar not leaving a penny to my daughter"; J 20992-20994 |
| 6, finding 1 | hal.gravity.patronage-authority, `description` | non-blocking | Yes. The parish is now the visitor's own reason | S 2889-2892 "rules the church of this place; for it is a parish of the bishop who has possession of Jerusalem" |
| 6, finding 2 | hal.gravity.hebraica-veritas, `manifestations[1]` | non-blocking | Yes. Jerome is named | Wording only |
| 9, finding 1 | hal.story.day-at-monastery, `absent_detail` | non-blocking | Yes. "any other member" leaves room for the visitor's sketch of Jerome | S 2960-2962 "always at his books ... perpetually either reading or writing something" |
| 10, finding 1 | hal.story.marcella-standing, `telling` | BLOCKING | Yes, in other words | J 26168-26170 "to learn the answers to those objections which might, as she saw, be made to my statements" |
| 10, finding 2 | hal.story.rome-crisis, `absent_detail` and locus | BLOCKING | Yes, in other words | R 55456-55463 "If you can produce against me a single record of the Bishop of Rome or of any other church" |
| 11, finding 1 | hal.demo.hell, `exchange[1].text` and locus | BLOCKING | Yes, both | J 43867-43868 "the wounds of sin and wickedness, like faults in general, admit of healing"; J 43888-43890 "the sinner who believes in God, and who will be judged by the law, and will not perish" |
| 11, note | hal.dw.hell, `text` | note | Yes. See finding 2 below on the locus label | J 43887-43890 |
| 12, note | hal.limit.martyrdom, locus | note | Left, as the brief says. The ranges are not wrong | Not reopened |
| 17, finding 1 | hal.quote.they-have-left-untold-the-name, `modern_lens_note` | BLOCKING | Yes. "Only" is gone, and nothing is built on the unregistered text | J 28470-28471 "ravages, murders, fires"; J 28481-28482 "their relations murdered and dead" |
| 17, finding 2 | hal.core.hieronymian, `thin_topics[1].note` | BLOCKING | Yes. The absolute limit is now a soft one that covers lay believers | J 41070-41073; J 42350-42353 |

## The known departures from the reviewers' words

- marcella-standing `telling`, "to learn how to answer what could be said against his answers": true. "Against his answers" stands for "to my statements" and, just before, "my explanations". It now agrees with the record's `text`.
- rome-crisis, "one church document against him": true. "The documents of the church" is at R 55460, two lines above the dare. "Jerome tells of no church court that judged him" is true to Ep. 45 sec. 2 (J 8605-8634), which has an accuser who took back his charge, and to Apology III.22. It agrees with `not_for[0]` and with `narrative_tier_justification`.
- propositum `plain_meaning`, without "Latin": true, and clear from the entry's own headword. The six places that tell the limit agree.
- dw.hell, new sentence: true. It leaves out "will be judged by the law", but the text opens with "real judgment and real punishment", so nothing is hidden.
- virginitas, "Rufinus says that many took offense at it": the count is sound ("a great many people, and almost every one was offended"). See finding 1.
- dw.empire, "put on chains for show": a fair reading of the pretense at J 6365-6366.

## Findings

### 1. hal.term.virginitas, `senses.translational`. NON-BLOCKING. Wording pointer only.
Words: "marriage was honored as good and virginity as better. We argued for that order in public. Rufinus says that many took offense at it."
Passage: R 50531-50536, "when I had sent my books against Jovinian to Rome, and when some persons understood them in a different sense ... They were read by a great many people, and almost every one was offended by them". R 50743-50744, "men were already reading them and finding fault with them".
Why: a hearer may take "it" as the order itself, good and better. Rufinus says that readers took offense at the books. The record's own `senses.evidential` has this right ("had taken offense at them"). The sentence can be read truly, since the books are where the order was argued, so it does not block.
Minimal fix: "We argued for that order in public. Rufinus says that many took offense at Jerome's books on it."

### 2. hal.dw.hell, `sources[1].locus`. NON-BLOCKING. Citation pointer only.
Words: "Book I secs. 28, 33 (mercy blended with God's threatenings; no one to prohibit God's mercy before the day of judgment; penitence a copy of the grace of baptism)".
Passage: J 43888-43890, "Under the law is the sinner who believes in God, and who will be judged by the law, and will not perish."
Why: the new spoken sentence rests on sec. 28, which the locus cites, so nothing is wrong. The label names the ground of each other sentence but not of this one. `hal.demo.hell` got the clause in this round.
Minimal fix: after "before the day of judgment" add "; the sinner who believes in God will not perish".

## Other checks on the diff

- Every changed line range was printed: J 43887-43890, J 47197-47206 and R 55456-55463. Each holds its cited words. All three are in works the records already cite.
- No `sources` entry was added or removed. No record has two entries for one source. Every entry has a locus and a license.
- Only the fields listed in the notes changed. All 17 records load.
- Each changed field was read whole. No new sentence works against its neighbors.
- No new ranking, universal, cause or scheme was added. No archivist wording and no "modern" stands in a sentence this round wrote. None of the 15 shared matters is told another way.

## Notes, not findings

- For the build thread: the marcella-standing `telling` is recorded audio. Its words changed, so the recording no longer matches the text until it is made again.
- For the project lead, a point I could not check here: from memory, and not from any vendored text, the Latin of Ep. 22 sec. 3 (J 5488, "your monastic vow") reads "de proposito". If so, Jerome did use the word to Eustochium. The sentence "We cannot show" is true of the vendored English and no vendored text I found contradicts it. The Latin letter is not in `cic/texts/`. It would be worth looking up, since it could turn this limit into a plain statement.

## What was searched

- The world file, matters 1 to 15 of the fix brief, and the round 2 rules. Round 2 files: parts 1 to 6, 9, 10, 11 and 17 for their findings; parts 7, 8, 12 and 13; the verdict and finding lines of parts 14, 15 and 16.
- The whole records diff, and the "Round 2 review fixes" section of all 17 notes files.
- Whole records: propositum, virginitas, xenodochium, pelagianism, hebraica-veritas (term and gravity), patronage-authority, dw.hell, demo.hell, dw.empire, rome-crisis, marcella-standing, day-at-monastery, they-have-left-untold-the-name and the core record. For dw.believe and dw.was-jesus-god, the changed `text` field.
- J: Ep. 22 secs. 2-3, 28 and 30; Ep. 45 secs. 2-3 and 6; Ep. 54 sec. 6; Ep. 108 secs. 6 and 15; Ep. 127 sec. 7; Epp. 137, 138 and 139; Against John of Jerusalem secs. 13 and 42; Against the Pelagians I.28 and I.33; the Hebrew Questions, Job and Daniel prefaces. The cited lines were printed, not every section whole.
- R: Rufinus II.5, II.38 and II.44; Jerome's Apology II.4 and III.22. S: Dialogue I.8-9. npnf105, On the Proceedings of Pelagius ch. 66, read only as a check.
- `records/hal` searched for the old wordings ("men in chains", "her heirs", "against his answers", "After that dream", "does not say whether", "no text of ours tells", "told only in", "this Latin word"): none is left in a spoken field where it was at fault. "Men in chains" stands only in the dw.empire locus label, which is unspoken.
- `cic/texts` searched for "propositum" and for the Latin of Ep. 22 sec. 3: the second is not there.
- The world gate script, read-only, for the eleven checks the fix brief names: 0 lines each.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 3 is the last round the build cycle allows; no fourth round was run. It found every round 2 finding fixed in every field where it stood and returned PASS WITH NON-BLOCKING: no blocking finding, and two pointers, one of wording and one of citation. Both were applied as the reviewer worded them: `hal.term.virginitas`, `senses.translational`, now says "Rufinus says that many took offense at Jerome's books on it", and the Against the Pelagians locus of `hal.dw.hell` now names the ground of the sentence added in round 2. Neither is a change of substance, so they start no new round.

These two changes are the build thread's own and no reviewer has seen them; they are put to the project lead in the pull request and in Open Gaps entry OG-42. The reviewer's two notes are carried there too: the recorded telling of `hal.story.marcella-standing` now differs further from its audio, and whether the Latin of Ep. 22 uses "propositum" to Eustochium is worth looking up, since no Latin text of the letter is vendored.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
