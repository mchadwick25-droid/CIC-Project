# hal full-read fix pass: independent review, round 2, part 10

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-hal`, HEAD `78df7a85`, base `3a71d46a`, round 1 state `79918c49`.
Set: the eight story records in `hal_H10.txt`.

VERDICT: REVISE. 2 blocking findings, 0 non-blocking findings. All eight round 1 findings are fixed in the fields they named. Both new findings stand in sentences this round did not touch. No date is missing.

Files: npnf206 = `cic/texts/npnf206_jerome-principal-works.xml`; npnf203 = `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`; npnf101 = `cic/texts/npnf101_augustine-confessions-letters.xml`.

## Round 1 items

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking), "drove" in tellable_as and means | hal.story.rome-crisis | Yes, both fields. "Writings" for "letters" is right, since the port comes from the Apology | npnf203 55428-55434; npnf206 8695-8698 |
| Finding 2 (blocking), "the clergy's deference" | hal.story.marcella-standing | Yes, as worded | npnf206 26177-26188 |
| Finding 3, the port of Rome | hal.story.rome-crisis | Yes in text, with a sources entry. The telling names no port, which is true | npnf203 55428-55434 |
| Finding 4, the desert fathers at Nitria | hal.story.journey-to-bethlehem | Yes, in modern_contrast, absent_detail and locus | npnf206 21386-21396 |
| Finding 5, "Book I sec. 2" | hal.story.rufinus-rupture | Yes, now sec. 1 | npnf203: chapter 1 opens at 51018, section 2 at 51100; words at 51077-51079 |
| Finding 6, letters to Marcella | hal.story.marcella-standing | Yes, as worded. Seventeen divisions titled "To Marcella." | npnf206 6971 to 14174 |
| Finding 7, the congregation's tumult | hal.story.translating-a-book | Yes, in other words. The fixer is right that Augustine reports the case; he does not ask about it | npnf101 32540-32558 |
| Finding 8, "Neither man conceded" | hal.story.oea-gourd | Yes, in other words. "Unyielding" came out too, rightly | npnf101 35700-35704, 35743-35751 |
| Ruling, Ep. 82 as support | hal.story.oea-gourd | Yes, in the existing locus; Ep. 82 is in the source record's list | npnf101 35743-35751 |
| Ruling, "the old pope" | hal.story.rome-crisis | Yes in text. The telling is unchanged. See "For the project lead", item 1: the ruling itself was mistaken | npnf203 41382-41386 |
| Part 12's note on Marcella's aim | hal.story.marcella-standing | Partly: text fixed, telling not (finding 1 below) | npnf206 26166-26170 |
| Parts 6 and 8 on "drove" | hal.story.rome-crisis | Yes, same as finding 1 of round 1 | as above |
| Part 6 on "more than a dozen" | hal.story.marcella-standing | No change needed; true as worded | the seventeen divisions |
| Rulings found fair (as her community wrote it down; cave-town; both defenses) | three records | No change needed | round 1 file |
| Dates to restore | all eight | None were listed. `git diff 3a71d46a 78df7a85` shows no year or span removed; "in 410" and "in 385" stand | the diffs |

## Findings

### 1. hal.story.marcella-standing, `telling`. BLOCKING (shared matter 4; sentence not touched this round)
Words: "Her aim, he said, was to learn what could be said against his answers."
Passage: Ep. 127 sec. 7, npnf206 lines 26166-26170: "nor would she at once acquiesce in my explanations but on the contrary would dispute them; not, however, for argument's sake but to learn the answers to those objections which might, as she saw, be made to my statements."
Why: the sentence reports what Jerome said, and he did not say this. She already saw the objections. What she wanted was the answers to them. The telling makes her aim the case against him. This round corrected the same words in the record's `text`, so the record now tells her aim two ways. The shared shape gives "the answers to those objections".
Note on severity: part 12 of round 1 rated like wording in another record non-blocking, and the fixer left the telling for that reason. I rate it blocking because this round's brief makes an untrue telling of a shared matter blocking, and the words "he said" put the claim in Jerome's mouth.
Minimal fix (fewest words): "Her aim, he said, was to learn how to answer what could be said against him."

### 2. hal.story.rome-crisis, `absent_detail`. BLOCKING (a false limit; outside the diff)
Words: "Jerome does not say whether any church court judged his conduct."
Passage: Apology III.22, npnf203 lines 55456-55463, the same section this round added to the record's sources: "As to what judgment was formed of me at Rome, or what was written afterwards, you are quite welcome to speak out ... for I am not to be tried by your words ... but by the documents of the church ... If you can produce against me a single record of the Bishop of Rome or of any other church, I will confess myself to be chargeable with all the iniquities which I find assigned to you."
Why: Jerome does speak to this. He raises the judgment formed of him at Rome and dares Rufinus to show one church record against him. He does not describe a hearing, so the old words can be defended on a narrow reading. But a hearer is told he is silent on the point, and he is not. The fixer saw the passage and passed the question on; no round 1 item had named it.
Minimal fix: "Jerome tells of no church court that judged him. He later dared Rufinus to show one church record against him." The `not_for` line on a formal proceeding stays as it is. The locus may add "his dare to show a church record against him, lines 55456-55463".

## New and changed sentences, and loci

- journey-to-bethlehem: "names the famous fathers in passing and says she entered every cell" is fair to "Was there any cell that she did not enter?" (npnf206 21395-21396). Locus lines right.
- marcella-standing: the new `text` sentence on her aim is true (26168-26170). `tellable_as` and the letters locus are true.
- oea-gourd: "Neither man gave way on the word" is true of both letters (npnf101 33991-34003; 35743-35751).
- rome-crisis: "on a ship at the port of Rome" joins Ep. 45 sec. 6 to Apology III.22; both tell the same sailing. New entry: registered whole (div vi.xii), lines right, license as in the other hal entries, no duplicate.
- rufinus-rupture: locus label right; the other two ranges in it (51455-51458; 54554-54558) hold the cited words.
- translating-a-book: the three new sentences are true to npnf101 32540-32558. New entry: Epp. 71 and 75 are registered; both line ranges are right; license as in the other hal entries; no duplicate.
- marcella-death and paula-epitaph were not changed this round. Both were read whole.

## Shared matters checked in spoken fields

- 1, leaving Rome: rome-crisis agrees. "Driven out" stands only as the hearer's mistake in `modern_contrast`.
- 2, Blaesilla: fasting is the crowd's charge everywhere; no cause is given for the departure.
- 4, Marcella: agrees but for finding 1.
- 5, the sack: "barbarians" and "after a few days" in marcella-death; neither Goths nor Alaric is voiced.
- 6, Paula and the Hebrew teacher: paula-epitaph, journey-to-bethlehem and translating-a-book agree.
- 8, Oea: "erupted", "uproar" and "tumult"; no riot; nobody gives away every point.
- 9, Rufinus: "friends for many years" agrees; no student days.
- 14, limits: no archivist wording in a sentence this round wrote.
- 15, the letters to Marcella: "more than a dozen of them were written to her" does not say that all answer questions.
- Matters 3, 7, 10, 11, 12 and 13 are not told in this set.

## For the project lead

1. "The old pope" in the recorded telling of rome-crisis is TRUE and needs no new recording. Jerome's own De Viris Illustribus, chapter 103, says Damasus "died in the reign of the Emperor Theodosius at the age of almost eighty" (npnf203 lines 41382-41386; registered by `hal.source.jerome-de-viris`, div v.iii). Round 1 and the fix brief said no passage gives his age; that was a missed passage. The text's "the pope" is also true, so nothing is wrong there. "Old" may be put back in the text if wanted, with that source cited.
2. The rome-crisis telling could name "the port of Rome" as the text now does. True as it is.
3. Left by rule: marcella-standing `retrieval.retrieve_when` "among the Roman clergy".
4. The paula-epitaph telling opens "Paula's voice was not kept"; round 1 already put this to you.

## What was searched

- `git diff 79918c49 78df7a85` and `git diff 3a71d46a 78df7a85` for the eight records; each record read whole; the "Round 1 review fixes" section of each notes file; every mention of the eight ids in the other round 1 files.
- Printed by line: npnf206 7778-7806, 8085-8120, 8596-8645, 8690-8700, 13308-13318, 20966-21000, 21384-21406, 25950-25962, 26155-26190, 26312-26380, 47030-47040; npnf203 41378-41388, 51016-51022, 51070-51102, 51450-51460, 54550-54560, 55380-55475; npnf101 32536-32562, 32945-32995, 33960-34005, 35696-35706, 35730-35755.
- npnf203 searched for "Damasus" and "eighty"; hal records searched for "objections", "said against", "church court", "proceeding" and "old pope".
- Source records read for scope: augustine-letters, jerome-apology-rufinus, jerome-de-viris. License lines for the first two compared across all hal records.
- Not run: the gates and tests, which the build thread runs.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
