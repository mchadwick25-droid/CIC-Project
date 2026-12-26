# lpc full-read fix pass: independent recheck, round 2, part 1 (force records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-lpc`, HEAD `6e31db8d`. Round 1 saw `81991cc6`. Base of the pass `ff184f9a`. Read-only. Round 1 review: `Build/Ministry/Operations/Audits/lpc_full_read_review_round1_part1_2026-12-20.md`. Notes read from `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/lpc/<record-id>.md`, section "Round 1 review fixes".

VERDICT: PASS WITH NON-BLOCKING. 0 blocking, 3 non-blocking. All 3 round 1 blocking findings fixed. All 10 dates restored.

## Table of round 1 items

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | Blocking: dying + certificate, conditions dropped | confessors-claim-to-grant-peace | yes (see finding 1 on a new pronoun slip) | anf05 lines 30223-30227 |
| F2 | Blocking: tears joined to the episcopate | congregational-acclamation-overriding-preference | yes | Possidius lines 1816-1817, 2137-2139 |
| F3 | Blocking: "fullest" ranking | manichaeism-and-pelagian-anthropology | yes | Possidius lines 3003-3004 |
| F4 | Liberal arts stated flat | congregational-acclamation-overriding-preference | yes, other words (see finding 2) | anf05 lines 27669, 27705-27706 |
| F5 | Optional: restore "Decian"; wrong reason in notes | confessors-claim-to-grant-peace | declined in record, notes reason corrected. Outcome true. | npnf102 lines 37345-37348 |
| F6 | Notes misstate dating basis | augustine-engagement-cyprian-conciliar-acts | yes (notes) | npnf104 line 11253 |
| F7 | Notes: "no vendored sermon" | congregational-acclamation-overriding-preference | yes (notes); no record change owed | PL 39 Sermo 355 (per round 1) |
| F8 | "each household" | decian-persecution-libelli-system | yes | anf05 lines 33683-33686 |
| F9 | "its own writers" plural | inherited-latin-theological-vocabulary | yes, other words | Optatus line 139; npnf104 line 5571 |
| D1 | "council of 256" (description) | augustine-engagement-cyprian-conciliar-acts | yes | ff184f9a text |
| D2 | "council of 256" (manifestations) | same | yes | ff184f9a text |
| D3 | "133 years" span only | same | yes; ranking stays out | ff184f9a text |
| D4 | "Roughly two or three years later" | congregational-acclamation-overriding-preference | yes; anchor changed (finding 2) | ff184f9a text |
| D5 | "In 391" | same | yes | ff184f9a text |
| D6 | "A few years later" | same | yes | ff184f9a text |
| D7 | "for most of the century between the two phases" | donatist-schism | yes, span only | ff184f9a text |
| D8 | "a century and a third later" | illegal-to-established-shift | yes, span only | ff184f9a text |
| D9 | "a century and a half afterward" | same | yes | ff184f9a text |
| D10 | "ran through the 410s and 420s" | manichaeism-and-pelagian-anthropology | yes (see finding 3) | ff184f9a text |
| R1-R5 | Rulings put to the lead | various | left for the lead, as the brief rules | n/a |

lpc.force.corpus-outliving-the-world: no change this round. Round 1 passed it. Nothing to recheck.

Restored dates checked for clashes. D8 and D9 measure from Valerian's rescript to two different points: when a bishop "could call on the law", and Augustine's own "recourse to the law". They need not be one span, so I do not count them as a clash. No vendored ancient text gives a year that contradicts 256, 391 or the spans. The year 258 for the council is an editor's proem (ANF), not an ancient text. That stays with the lead's open dates question.

## Findings

### 1. NON-BLOCKING. lpc.force.confessors-claim-to-grant-peace, description (record lines 53-54)
Record words: "Cyprian set its rules while this parallel system was already sending out documents on a large scale. If one of them lay dying, held a martyr's certificate, had confessed, and had received the laying on of hands for repentance, Cyprian let him be received in peace."
Source: `cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml`, Epistle XIV 3, lines 30223-30227: "if any who had received a certificate from the martyrs were departing from this life, having made confession, and received the imposition of hands on them for repentance, they should be remitted to the Lord with the peace promised them by the martyrs."
Why: the content now matches the passage. But "one of them" now follows "documents", so the nearest plural it points to is the documents, not the lapsed. The reader has to go back to the first paragraph to find the right people. Nothing is false.
Fix: "If a lapsed person lay dying, held a martyr's certificate, had confessed, and had received the laying on of hands for repentance, Cyprian let him be received in peace."

### 2. NON-BLOCKING. lpc.force.congregational-acclamation-overriding-preference, description (record lines 55-56)
Record words: "Cyprian was a man of rich eloquence. Before he became a Christian, Pontius says, the liberal arts may have shaped his mind. Roughly two or three years later, while he was still a beginner in the faith, the people of Carthage chose him as their bishop by acclamation."
Source: anf05, Pontius 2, lines 27705-27706: "He may have had pursuits previously, and liberal arts may have imbued his mind while engaged therein". At ff184f9a the restored span followed "who became a Christian in middle life", so "later" counted from his conversion.
Why: the Pontius sentence is now true and hedged as round 1 asked. But "Roughly two or three years later" now follows a sentence about the time before his conversion. Read plainly, it counts from that earlier time. The clause "while he was still a beginner in the faith" pulls the other way. The restored span has lost its anchor.
Fix: "Cyprian was a man of rich eloquence. Pontius says the liberal arts may have shaped his mind before he became a Christian. Roughly two or three years after his conversion, while he was still a beginner in the faith, the people of Carthage chose him as their bishop by acclamation."

### 3. NON-BLOCKING. lpc.force.manichaeism-and-pelagian-anthropology, description (record line 54) and manifestations
Record words: "The controversy over it ran through the 410s and 420s. Augustine labored against it for almost ten years, and it fills a corpus of thirteen works." Manifestation: "the thirteen-work anti-Pelagian corpus, the fruit of almost ten years of labor against the Pelagians".
Source: `cic/texts/possidius_vita-augustini_weiskotten1919.txt`, ch. XVIII, lines 3003-3004: "against these he labored for almost ten years, writing and publishing many books".
Why: the restored date is sound under the dates rule, and Possidius does not contradict it, since a controversy can run longer than one man's labor in it. But the fix round set the two spans side by side with no link. Two decades, then "almost ten years", reads as a clash to a hearer. Saying whose figure the ten years is removes the jolt without changing any claim.
Fix: "The controversy over it ran through the 410s and 420s. Possidius says Augustine labored against it for almost ten years. It fills a corpus of thirteen works."

## Notes on new and changed sentences (no finding)

- confessors: finding 1's wording checked against lines 30223-30227. "Had confessed" fairly renders "having made confession".
- congregational: "Augustine wept when the people seized him to be a presbyter" matches Possidius lines 1813-1817 ("laid hands on him", "while he wept freely"). "Later he at first refused to be made bishop, because his own bishop still lived" matches lines 2137-2139. New Possidius locus: lines 1816-1817 and 2137-2139 exist and say what the locus says; quoted span "while he wept freely" matches line 1817 exactly.
- decian: "The demand reached into households" matches lines 33683-33686.
- donatist: new sentence "The Donatist church was strong for most of the century between the two phases." "Strong" rests on Possidius ch. VII, "the heretics were gaining strength, especially the rebaptizing Donatist party". Those words stand at lines 2061-2062, not 2056-2059 as the notes say. The record's own locus (lines 2055-2062) covers them. The notes' line numbers slip by a few lines; the record is unaffected.
- illegal-to-established: "A century and a third later, a bishop could call on the law against a rival communion." Only the span changed. True on the record's own loci.
- inherited: "had a writer of its own, Tertullian of Carthage. He wrote before Cyprian" matches Optatus line 139 ("by Tertullian of Carthage") and npnf104 line 5571 ("not only after Tertullian, but after Cyprian").
- manichaeism: "much of the world's written teaching" carries no ranking.
- F5 decline: City of God XVIII.52 (npnf102 lines 37345-37348) lists "the seventh by Decius" in others' reckoning but does not tie it to Cyprian or the certificates. The kept sentence, "The persecution made many confessors, and each could press this claim", is true. The outcome is sound. The "Decian" consistency question stays with the lead under ruling 1.
- No modern editor or scholar is voiced in any changed sentence. No dashes as punctuation in the new spoken sentences.

## What was searched

- `git diff 81991cc6 6e31db8d` for each of the nine records, and `git show ff184f9a:` description and manifestations for the five records with dates to restore.
- Full HEAD text of all eight changed records; the "Round 1 review fixes" section of all nine notes files.
- Source lines read: anf05 lines 27700-27712 (Pontius 2), 30221-30228 (Epistle XIV 3), 33681-33687 (Epistle LI 13); Possidius lines 1805-1822 (ch. IV), 2054-2068 (ch. VII), 2130-2145 (ch. VIII), 2990-3010 (ch. XVIII); Optatus lines 137-140 (I.9); npnf104 lines 5569-5572 (Reply to Faustus XIII.4); npnf102 lines 37343-37349 (City of God XVIII.52).
- grep for "large multitude" and "gaining strength" in the Possidius file.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix or in closer words (commit e6c9df51); each record's notes file has a section "Round 2 recheck fixes". Parts 2 and 9 held one blocking finding each, so the round 2 fixes across all nine parts went to one round 3 recheck, the last the three-round cap allows: `lpc_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
