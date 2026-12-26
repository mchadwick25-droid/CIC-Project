# hal full-read fix pass: independent review, round 2 (targeted recheck), part 6

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-hal`, HEAD `78df7a85`; round 1 state `79918c49`; base `3a71d46a`.
Set: the eight records in `hal_R6_changed.txt`. The unchanged list is empty. The fix round changed seven of the eight. It did not touch `hal.gravity.controversy-pressure`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking; 0 dates missing)

npnf206 = `cic/texts/npnf206_jerome-principal-works.xml`; npnf101 = `cic/texts/npnf101_augustine-confessions-letters.xml`; npnf203 = `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`; npnf211 = `cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`.

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking) | hal.gravity.epistolary-formation, manifestations[2] | Yes, as worded | Preface to Amos III, npnf206 48128-48139: "Nahum, Micah, Zephaniah, Haggai, I first addressed to Paula and Eustochium ... Habakkuk to Chromatius ... Pammachius ... Malachi for Exsuperius". Preface to Galatians, 47602-47611. No other field held the fault. |
| Finding 2 (blocking) | hal.gravity.epistolary-formation, manifestations[1] | Yes, as worded ("many of them") | Ep. 42 sec. 1, npnf206 8399-8400: "The question you send is short"; Ep. 127 sec. 7, 26165-26168. No other field held the fault. |
| Finding 3 (non-blocking) | hal.force.augustine-dispute, description and locus | Yes, as worded | Ep. 82 sec. 35, npnf101 35736-35742: "my only reason for objecting to the public reading of your translation from the Hebrew in our churches was, lest ... we should trouble by serious cause of offence the flocks of Christ" |
| Finding 4 (non-blocking) | hal.force.jerome-arrival, description | Yes, in other words | Ep. 127 sec. 5, npnf206 26107-26109: "My revered friend Paula was blessed with Marcella's friendship, and it was in Marcella's cell that Eustochium ... was gradually trained"; sec. 7, 26157-26168. The fixer's words keep closer to the passage than the reviewer's. |
| Finding 5 (non-blocking) | hal.force.jerome-arrival, vulgate-prefaces locus | Yes, as worded | npnf206 46343: "Jerome to the most holy Pope Damasus:". Division vii.ii.ii, inside the registered vii.ii-vii.iv. |
| Finding 6 (non-blocking) | hal.gravity.epistolary-formation, augustine-letters locus | Yes, as worded | Ep. 71 secs. 1-2, npnf101 32450-32483: "the remote separation which prevents my mind from having access to yours" |
| Date 1 | hal.gravity.marcella-authority, description, "385" | Yes. Base "after 385"; now "After Jerome left Rome in 385" | `git diff 3a71d46a 78df7a85`. No vendored ancient text contradicts it. |
| Rulings | all eight | No ruling found a sentence faulty beyond the findings above. Items ruled for the lead or the build thread were left. | Notes files, "Round 1 review fixes" |
| Part 4 aside (look at the wording beside patrocinium) | hal.gravity.patronage-authority | Yes, but see finding 1 below | Sulpitius I.8, npnf211 2889-2892 |
| Parts 3, 13 (house, Roman clergy) | hal.gravity.marcella-authority | Yes. No house named; "Some of those who questioned her were priests" | Ep. 127 sec. 7, npnf206 26177-26188: "(including sometimes priests)" |
| Parts 8, 16 (favor, August) | hal.force.clerical-precarity | Stands correctly | Apology III.22, npnf203 55428-55434 |

No other year or span is missing against the base: "393 to 403", "416", "384-385", "384", "December", "August 385", "410" and "quarter-century span" all stand.

## Findings

### 1. hal.gravity.patronage-authority, description. NON-BLOCKING.
Words: "A visitor said that Jerome, a presbyter, ruled the church at Bethlehem, but it was a parish of Jerusalem's bishop."
Passage: npnf211 lines 2889-2892, "The presbyter Jerome rules the church of this place; for it is a parish of the bishop who has possession of Jerusalem."
Both facts are in the passage, so nothing is untrue. But the visitor gives the parish as the reason a presbyter rules there ("for"). The record turns it into a contrast ("but"), and it reads as our correction of him rather than as his own words.
Fix: "A visitor said that Jerome, a presbyter, ruled the church at Bethlehem, since it was a parish of Jerusalem's bishop."

### 2. hal.gravity.hebraica-veritas, manifestations[1]. NON-BLOCKING.
Words: "the prefaces he set before the books he translated. In them he defended his work against live objection."
The claim is sound: Ep. 75 sec. 20, npnf101 33905-33935, "all the introductions to the divine books which I have in my edition prefixed to each"; Vulgate prefaces, npnf206 47012 ("My detractors must") and 47060 ("barking critics"). But the list item never says who "he" is. The one man named in the item just before it is Damasus ("the Damasus-commissioned Gospels revision"), so the line can be misheard.
Fix: "the prefaces Jerome set before the books he translated. In them he defended his work against live objection."

## Matters several records tell (every spoken field of the eight records)

- 1 Leaving Rome: clerical-precarity ("He left Rome in August 385, choosing his own time to sail, as he tells it"), patronage-authority ("he left for the East") and marcella-authority agree with npnf203 55428-55434. No "driven", "protection", "shelter", "secretary" or "Ostia". Damasus is "favor".
- 2 Blaesilla: clerical-precarity gives fasting as what "the crowd at her funeral said" (npnf206 8109-8118). The locus label now does too. No sentence makes her death the cause of the departure.
- 3 The attack: controversy-pressure says "heretics attacked us, and our house lost all its goods" (Ep. 139, npnf206 28597-28600). "Fire" rests on Ep. 137 ("ravages, murders, fires"). No attacker is named. No letter and no monastery is claimed.
- 4 Marcella: marcella-authority and jerome-arrival agree with Ep. 127 secs. 5 and 7. No "Aventine".
- 5 The sack: only "the sack of 410". No Goths and no Alaric.
- 6 Paula: patronage-authority ("ruled the women's monasteries"; friends "paid for Jerome's copyists"; the visitor's word) and hebraica-veritas (Jerome paid his teacher himself) agree with npnf206 21696-21699, 47123-47125, 47034-47036 and npnf211 2889-2892. See finding 1 for one link word.
- 8 Oea and Augustine: hebraica-veritas and augustine-dispute both say "tumult" (npnf101 32540-32558). Augustine "granted the benefit of translating from the Hebrew" (35700-35703). No sentence says he gave way on every point or that the Seventy erred.
- 9 Rufinus: controversy-pressure names only the Apologies and the break over Origen. No "oldest" friendship.
- 14 Limits: no archivist wording stands in a sentence this round wrote.
- 15 Letters and commentaries: "many" stands in both places. The prefaces stand before "the books he translated".
- 7, 10, 11, 12, 13: not told in these eight records.

No recorded telling is in this set.

## For the project lead

- `hal.gravity.marcella-authority` name ("Independent") and divergence_note, and `hal.force.clerical-precarity` name ("Clerical-reputational"), still stand as round 1 listed them. Left by rule.

## What was searched

- `git diff 79918c49 78df7a85` and `git diff 3a71d46a 78df7a85` for all eight records. Each record read whole at HEAD. The "Round 1 review fixes" section of each notes file. Every mention of these ids in the other round 1 part files.
- Ranges printed: npnf206 46343; 46626-46655; 47034-47038; 47119-47125; 47203-47209; 47602-47611; 48126-48145; 8399-8400; 8605-8642; 8695-8698; 8109-8118; 21406-21411; 21691-21699; 26035-26110; 26157-26190; 28468-28482; 28529-28533; 28596-28600. npnf101 32450-32483; 32516-32561; 33905-33935; 35700-35751. npnf203 55428-55434; 55456-55462. npnf211 2889-2900. Every range this round added or changed holds the words it cites.
- Source records for scope: vulgate-prefaces, sulpitius-dialogues, augustine-letters, jerome-marcella-letters. This round added no new `sources` entry in this set. The two lengthened loci (Amos preface, div vii.iv; Origen homilies preface, div vii.ii) are inside the registered divisions.
- Front matter parsed for all eight: no duplicate source, every entry has `source_id` and `locus`, every license is `public-domain`, bodies empty, all manifestations are plain strings.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
