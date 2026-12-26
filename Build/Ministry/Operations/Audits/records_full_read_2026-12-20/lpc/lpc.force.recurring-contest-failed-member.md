# lpc.force.recurring-contest-failed-member

Sentences read: 19 | supported+fair: 18 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 0 | changed: 1 | held: 0

Register etic. Fields read: `name` (not changed by rule), `description`, `manifestations`.

## Changes
1. `description`, paragraph 4. OLD: "That the contest lasts into the second phase is a qualified claim, not an assumed one. The concern does not continue under its own name. What we find is a family resemblance to two other concerns: sacramental validity, and grace and human incapacity." NEW: "That the contest lasts into the second phase is a qualified claim, not an assumed one. Augustine still speaks of penance by name. He notes the Church's rule that no one who has done penance for an offense may join the clergy. Yet he would receive returning Donatist clergy in their offices, for the sake of peace. But the old quarrel over the lapsed does not return. What we find beyond penance is a family resemblance to two other concerns: sacramental validity, and grace and human incapacity." Class: FALSE LIMIT. The record's own cited source contradicts "does not continue under its own name". Decided by The Correction of the Donatists, secs. 45-46, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 19824-19840: "although it was made an ordinance in the Church, that no one who had been called upon to do penance for any offense should be admired into holy orders, or return to or continue in the body of the clergy ... it is right to yield a little from our severity, that true charity may give her aid" and "let them come to the true Church of Christ ... let them be in it clergy, let them be bishops". Also, outside this record's sources, Enchiridion ch. 65, cic/texts/npnf103_augustine-holy-trinity-doctrinal-moral-treatises.xml, lines 22139-22154: "those who govern the Church have rightly appointed times of penitence". Search for the remaining limit ("the old quarrel over the lapsed does not return"): the Augustine NPNF volumes (npnf101-108) were searched for "confessor"; the hits are few and none concerns confessors granting peace to the lapsed.
2. `sources[].locus` for all four sources replaced (they pointed to the removed body) with exact loci: Epistles IX secs. 3-4 (lines 29790-29832) and LXXI sec. 2 (lines 38353-38370); On the Lapsed (lines 43604-44620); Correction of the Donatists secs. 45-46 (lines 19824-19840); On Baptism Book II (lines 11233-11578).

## Checked and left as it is
- "Under Augustine, it was over ordinary sin after baptism, and over believers tempted by schism": Correction secs. 45-46 (above); Enchiridion chs. 65 and 71 (lines 22139-22154; 22342-22350, daily prayer making satisfaction for daily sins). Fair.
- "In the first phase, this contest directly produced the church's penitential discipline": On the Lapsed; Epistle XXXIX sec. 3, lines 32420-32431.
- "Both are questions of boundary and return, and Cyprian reasons about them in the same way": Epistle LXXI sec. 2, lines 38353-38370 (clergy who rebelled, or were ordained among heretics, are received back as laymen). Fair synthesis.
- "The Decian edict made failed members common ... The confessors' own parallel system sharpened it. That rival system meant a formal process had to settle the contest, not the bishop's word alone": Epistle IX secs. 3-4, lines 29790-29832 (the confessors' petitions to be examined when the Church has peace; offenders to "plead their cause both before me and before the confessors themselves and before the whole people"). Fair.
- The "no door" / "no Master" lines and the closing build-analysis sentences (which concerns this force connects to) are framing that matches the record's relations; left as they are.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Taken from Doc_08 §3 Force 2B-1 (Cell 2B, Ongoing/Internal). relations[] carries the gravity<->force edges (G2, G6) and the force<->force edges (1A-1, 2B-2) named above -- deliberately NOT G7, per this force's own asymmetric family-resemblance finding above.
```

## Not settled
- Lines 19824-19840 are secs. 45-46 of The Correction of the Donatists as numbered in the vendored NPNF text; I did not map them to a chapter number.

## Round 1 review fixes

Review: lpc_full_read_review_round1_part2_2026-12-20.md; extra item from lpc_full_read_review_round1_part5_2026-12-20.md.

### Part 2 finding 1 (BLOCKING): applied in other words
- Field: `description` paragraph 4.
- OLD: "But the old quarrel over the lapsed does not return."
- NEW: "The old quarrel over those who failed in persecution comes back in a new shape. The Donatist quarrel turns on men who handed over the sacred books in persecution, and each side lays that charge against the other."
- Why other words: the reviewer's wording said "the Donatists charged that bishops had handed over the sacred books, and Augustine answers that charge". The passages show the charge thrown both ways: Optatus lays it on the Donatist founders, and Augustine both notes the Donatists' accusation and says traditors were of their number. My wording says that.
- Passages: On Baptism, Book II, ch. 6 sec. 9, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 11369-11372: "Or is it perhaps that schismatics, when received without baptism, bring no infection, but that it is brought by those who deliver up the sacred books? ... For that there were traditors of your number is proved by the clearest testimony of history. And if you had then brought true evidence against those whom you were accusing". Optatus, Against the Donatists, Book I, chs. XIII-XV, cic/texts/optatus_against-the-donatists.txt, lines 173-187: "some Bishops of that period ... impiously betrayed the records of the law of God" and "men who were guilty of Betrayal were your first fathers".
- Loci: On Baptism locus now names ch. 6 sec. 9, lines 11369-11372 (the reviewer's "ch. 9" is the section number; the chapter heading at line 11354 is Chapter 6). Added a `sources` entry for lpc.source.optatus-against-the-donatists, Book I chs. XIII-XV, lines 173-187.
- Readability of the new words: FK 9.2, FRE 62.9. Whole `description`: FK 7.9, FRE 63.6.

### Part 5 finding 1 (Epistle IX sec. 4 misreading): applied
- Field: `sources[0].locus` (lpc.source.cyprian-epistles).
- OLD: "Epistle IX (ANF numbering), sec. 3-4 (the confessors' petitions to be examined when the Church has peace; offenders to plead before the bishop, the confessors and the whole people) -- ..., lines 29790-29832"
- NEW: "Epistle IX (ANF numbering), sec. 3-4 (the martyrs ask that their wishes be examined when the Church has peace; presbyters who rashly gave the eucharist to the lapsed are to be withheld from offering and to plead their cause before the bishop, the confessors and the whole people) -- ..., lines 29783-29832"
- Passage confirmed: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, heading at line 29709 "To the Clergy, Concerning Certain Presbyters Who Had Rashly Granted Peace to the Lapsed"; sec. 4, lines 29816-29829: "let those certain ones among you who are rash and incautious and boastful ... so that they may meanwhile be withheld from offering, and have to plead their cause both before me and before the confessors themselves and before the whole people". The ones who plead are the presbyters, not the lapsed. Sec. 3, lines 29787-29791: "the blessed martyrs ... have directed letters to me, and have asked that their wishes should then be examined, and peace granted them,--when our Mother, the Church herself, should first have received peace". So "confessors' petitions" also became "the martyrs ask". Line range now starts at sec. 3's first line (29783).
- Spoken fields: searched the record for "plead", "whole people" and "offender". No spoken field repeats the misreading. The sentence "That rival system meant a formal process had to settle the contest, not the bishop's word alone" does not give the pleading to the lapsed; it was not in this review's findings and I left it.


## Round 2 recheck fixes

Applied from the round 2 recheck (reviewer's minimal fix, checked against the lines the reviewer cites), by the build thread:
- OLD: "What we find beyond penance is a family"
  NEW: "Beyond penance and this charge, we find a family"
