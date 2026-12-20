# lpc full-read fix pass: independent review, round 2 (targeted recheck), part 2

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-lpc`, HEAD `6e31db8d`, round 1 state `81991cc6`, base of the pass `ff184f9a`.

VERDICT: REVISE (1 blocking, 2 non-blocking)

The round 1 blocking finding is fixed, and so is the extra Epistle IX item. Every date is back. One fix brought in a new fault: in lpc.force.standing-legal-condition-unlicensed-religion, the new "Even after the faith was established" clashes with the next sentence, which still says "Later, the faith went from illegal to established".

## Table of round 1 items

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking) | recurring-contest-failed-member | yes (in other words) | npnf104 lines 11369-11374; Optatus lines 173-187 |
| Finding 2 (non-blocking) | transmission-asymmetric-span-133-year-silence | yes | Optatus lines 177-187 (see finding 3 below on the locus) |
| Finding 3 (non-blocking, no change asked) | transmission-asymmetric-span-133-year-silence | n/a, declined as asked | no change in diff |
| Finding 4 (non-blocking) | plague-of-cyprian | yes | anf05 lines 47024-47056 |
| Finding 5 (non-blocking) | standing-legal-condition-unlicensed-religion | partly: applied, but now clashes with the next sentence (finding 1 below) | Possidius lines 1808-1818; Optatus line 1061 |
| Finding 6 (consistency flag only) | transmission-asymmetric-span-133-year-silence | n/a, declined; no concrete fix asked | no change in diff |
| Extra: part 5 finding 1 (Epistle IX sec. 4) | recurring-contest-failed-member, `sources[0].locus` | yes | anf05 lines 29709, 29783-29832 |
| Rulings | all seven | none found a sentence faulty; no fix due | round 1 rulings section |
| Date 1: council of 256 | organized-carthaginian-church `manifestations[0]` | yes, restored | `git diff ff184f9a 6e31db8d` |
| Date 2: plague of c. 249-262 | plague-of-cyprian `manifestations[0]` | yes, same as base | `git diff ff184f9a 6e31db8d` |
| Date 3: "seven years" | valerianic-persecution `description` p2 | yes, same as base (line 44) | `git diff ff184f9a 6e31db8d` |

lpc.force.vandal-invasion-siege-of-hippo and lpc.force.transmission-institutionally-dominant-side: not touched in this round, and round 1 asked no fix for either. Confirmed with `git diff --name-only 81991cc6 6e31db8d -- records/lpc`.

## Checks on the fixes that pass

- recurring-contest p4, new: "The old quarrel over those who failed in persecution comes back in a new shape. The Donatist quarrel turns on men who handed over the sacred books in persecution, and each side lays that charge against the other." Supported. Optatus, cic/texts/optatus_against-the-donatists.txt, line 179: "some Bishops of that period ... impiously betrayed the records of the law of God"; line 187: "men who were guilty of Betrayal were your first fathers". The charge going the other way is in On Baptism II ch. 6 sec. 9, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 11372: "And if you had then brought true evidence against those whom you were accusing", and line 11374: "from the traditors, as they were never proved to be". So "each side lays that charge against the other" is true to the passages. The fixer's wording is closer to the texts than round 1's.
- recurring-contest new loci: On Baptism "ch. 6 sec. 9, lines 11369-11372". The heading at line 11354 is Chapter 6, and section 9 starts at line 11369. Correct. Optatus "Book I, chs. XIII-XV ... lines 173-187". The headings are at lines 173, 181 and 185. Correct.
- recurring-contest `sources[0].locus` (extra item): "the martyrs ask that their wishes be examined when the Church has peace; presbyters who rashly gave the eucharist to the lapsed are to be withheld from offering and to plead their cause before the bishop, the confessors and the whole people", lines 29783-29832. The letter heading at line 29709 reads "Concerning Certain Presbyters Who Had Rashly Granted Peace to the Lapsed". Section 3 says they "asked that their wishes should then be examined, and peace granted them,--when our Mother, the Church herself, should first have received peace" and that these men "communicate with the lapsed, and offer and give them the eucharist". Section 4 says "withheld from offering, and have to plead their cause both before me and before the confessors themselves and before the whole people". The pleading now sits with the presbyters, as it should. No spoken field of the record repeats the old misreading. I searched for "plead", "whole people" and "offender".
- plague p2: "It struck the righteous and the unrighteous alike. Yet Cyprian taught that their deaths were not the same. He said it searched each heart." On the Mortality ch. 15, anf05 lines 47028-47031: "the righteous die as well as the unrighteous, is no reason for you to suppose that it is a common death for the good and evil alike". Ch. 16, lines 47053-47054: "searches out the righteousness of each one". Supported.
- organized-carthaginian-church `manifestations[0]`: "such as the council of 256 at Carthage that ruled on the baptism of heretics". Base words: "including the council of 256". The year is back. The rest is the pass's wording, which round 1 found sound.
- standing-legal p5 marker "Even after the faith was established": Optatus Book II, line 1061, tells of a time before Augustine's ordination "under a Christian Emperor" when "Pagans were not allowed their sacrilegious rites". The fixer found no passage for it, but this one gives the marker a footing. The fault is in the sentence after it (finding 1).
- No restored date clashes with another, or with a vendored ancient text that I read.

## Findings

### 1. BLOCKING. lpc.force.standing-legal-condition-unlicensed-religion, `description` paragraph 5
Words now: "Even after the faith was established, Augustine wept when the people of Hippo seized him to be ordained a presbyter. Later, the faith went from illegal to established, and that ended exactly this condition."

The first sentence (new in this round) puts establishment before Augustine's ordination. The next sentence says the faith became established "Later", which means after that ordination. The paragraph now gives two orders for the same event, and the second one is wrong. Optatus Book II, line 1061, puts the "Christian Emperor" before Augustine's time. Round 1 asked for the marker only. The fixer added it and left "Later," in place, and the notes say so: "The 'established' marker repeats the record's own next sentence".

Minimal fix: drop "Later," and put the last sentence in the past perfect. "Even after the faith was established, Augustine wept when the people of Hippo seized him to be ordained a presbyter. The move from illegal to established had already ended this condition."

### 2. NON-BLOCKING. lpc.force.recurring-contest-failed-member, `description` paragraph 4
Words: "The old quarrel over those who failed in persecution comes back in a new shape. ... What we find beyond penance is a family resemblance to two other concerns ... So the later link is a resemblance, not a direct connection."

The new sentences say the old quarrel comes back. Straight after, the record says that what lies "beyond penance" is only a resemblance. A listener may not know whether the traditor charge counts as a return or as a resemblance. Paragraph 1 and `manifestations` still give Augustine's contest only as "ordinary sin after baptism" and "believers tempted by schism". Nothing in it is untrue, but the paragraph should say how the pieces fit.

Minimal fix: change "What we find beyond penance is" to "Beyond penance and this charge, we find".

### 3. NON-BLOCKING. lpc.force.transmission-asymmetric-span-133-year-silence, `sources` (On Baptism entry)
New sentence in `description` paragraph 5: "The charge that bishops handed over the sacred books in persecution runs through the Donatist quarrel."

The sentence is supported by the Optatus entry, whose locus now names it (Optatus lines 179 and 187). The fixer's notes also cite On Baptism II ch. 6 sec. 9, lines 11369-11372, but this record's On Baptism locus still names only ch. 3, lines 11297-11304. The record in finding 2 got the wider locus, and this one did not. "Runs through" needs more than one book to stand on, so the second witness should be named.

Minimal fix: add to the On Baptism locus "ch. 6 sec. 9, the charge against those who delivered up the sacred books, lines 11369-11372".

## What was searched
- `git diff 81991cc6 6e31db8d` for all eight assigned records. Seven force records are listed as changed, but only six changed in this round. Vandal and transmission-institutionally-dominant-side have no diff.
- `git diff ff184f9a 6e31db8d` for the three date items. I also grepped the working tree for "256", "249-262" and "seven years".
- Each changed record read whole at HEAD. Each notes file's "Round 1 review fixes" section read.
- Passages opened: anf05 lines 29705-29835 (Epistle IX), 47024-47058 (On the Mortality 15-16); npnf104 lines 11350-11380 (On Baptism II ch. 6); Optatus lines 148-192 (Book I chs. X-XV), line 99, lines 1055-1062 (Book II); Possidius lines 1808-1818 as cited by round 1.
- Part 5 review finding 1 read in full for the extra item.
- Not checked again: sentences that round 1 found sound and this round did not touch.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix or in closer words (commit e6c9df51); each record's notes file has a section "Round 2 recheck fixes". Parts 2 and 9 held one blocking finding each, so the round 2 fixes across all nine parts went to one round 3 recheck, the last the three-round cap allows: `lpc_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
