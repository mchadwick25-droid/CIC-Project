# lpc full-read fix pass: independent review, round 2 (targeted recheck), part 5

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-lpc`, HEAD `6e31db8d`. Round 1 state `81991cc6`. Base of the pass `ff184f9a`.
Records: lpc.term.preaching, lpc.term.reconciliation-penitential-discipline, lpc.term.schism, lpc.term.suffrage, lpc.term.the-lapsed, lpc.term.the-one-episcopate, lpc.term.the-people. The unchanged list for this part is empty.
Round 1 review: Build/Ministry/Operations/Audits/lpc_full_read_review_round1_part5_2026-12-20.md

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking)

All five round 1 blocking findings are fixed in every field where the fault stood. All non-blocking findings with a concrete fix are applied. The one date to restore stands again. The Epistle IX 4 fault in lpc.force.recurring-contest-failed-member and lpc.demo.road-back-examined is checked by other reviewers and is not covered here.

## Round 1 items

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking), informational | reconciliation-penitential-discipline | yes | anf05 Epistle XI, lines 29984-29988 ("the wishes of each one shall be looked into in your presence, and with your judgment"), 30021-30026 ("with many of my co-bishops ... and in the presence of the confessors, and with your opinion also"); no "plead" left in any field (grep of records/lpc/term) |
| Finding 1 (blocking), sources[0].locus | reconciliation-penitential-discipline | yes (see finding 1 below on the section label) | same lines; quoted spans match exactly |
| Finding 2 (blocking), informational | the-lapsed | yes, in other words (see finding 2 below) | anf05 Epistle LIV 15, lines 35063-35075 |
| Finding 2, sources locus (fixer's own change) | the-lapsed | yes | same lines; "Scarcely do I persuade" matches line 35073 |
| Finding 3 (blocking), informational | schism | yes | anf05 De Unitate 5, lines 42284-42288 ("that we may also prove the episcopate itself to be one and undivided") |
| Finding 4 (blocking), translational and meant_here | suffrage | yes | anf05 Epistle XXXIX, lines 32369-32373; Pontius 5, line 27844 ("Some resisted him") |
| Finding 5 (blocking), translational and meant_here | the-people | yes | anf05 Epistle LXVII 5, lines 37556-37561 |
| Finding 6 (non-blocking), new source entry | the-one-episcopate | yes | anf05 Epistle LI 24, section start line 33971; spans at 33987 and 33992 |
| Finding 7 (non-blocking), no fix asked | suffrage | n/a (left for the lead) | not re-raised |
| Finding 8 (non-blocking), not_for restored | reconciliation-penitential-discipline | yes | wording as round 1 gave it, record line 38 |
| Finding 9 (non-blocking), "for smaller sins" | reconciliation-penitential-discipline | yes | anf05 Epistle IX 2, lines 29767-29772 ("in smaller sins sinners may do penance for a set time") |
| Finding 10 (non-blocking), translational and meant_here | suffrage | yes | anf05 Epistle XXXIX, line 32372 ("your suffrage and God's judgment"); Epistle LXVII 5, lines 37567-37569 ("by the suffrage of the whole brotherhood, and by the sentence of the bishops") |
| Ruling: not_for line removed too far | reconciliation-penitential-discipline | yes (same as finding 8) | as above |
| Date 1: "At Hippo in 411" | the-people | yes | `git show ff184f9a` line 68 has "At Hippo in 411 the people wanted a particular"; HEAD line 72 has the same words. No other year in the seven records changed between ff184f9a and 6e31db8d (diff checked per file). |
| lpc.term.preaching | preaching | n/a (passed round 1; untouched this round) | no diff 81991cc6..6e31db8d |

## Findings

### 1. NON-BLOCKING. lpc.term.reconciliation-penitential-discipline, sources[0].locus (section label)

Record words (lines 57-59): "Epistle XI 2-3 -- the wishes of each one 'looked into in your presence, and with your judgment', with co-bishops and 'in the presence of the confessors'; cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 29984-29988 and 30022-30026".

Source: the line numbers and quoted spans are right (line 29987 "wishes of each one shall be looked into in your presence, and with your"; line 30025 "presence of the confessors, and with your opinion also"). But the section marks are: line 29963 "1. Cyprian to his brethren among the people"; line 29992 "2. Yet I hear that certain of the presbyters"; line 30012 "3. Even you, therefore, yourselves, guide". So the first span sits in section 1 and the second in section 3. Section 2 holds neither. The label came from the round 1 reviewer's own fix and was copied as given.

Why: an unspoken locus points to the wrong section. Nothing spoken is wrong.

Minimal fix: change "Epistle XI 2-3" to "Epistle XI 1 and 3".

### 2. NON-BLOCKING. lpc.term.the-lapsed, senses.informational (new sentences)

Record words (lines 95-98): "The fallen ask to be let back in, and some confessors grant them peace at once. Our brethren rejoice when the less guilty come back. They murmur when the violent come back, or those stained by sacrifices who are still proud. Our bishop can scarcely persuade them to receive such men."

Source: anf05_hippolytus-cyprian-caius-novatian.xml, lines 35063-35075 (Epistle LIV 15): "when those evil and perverse men return from schism, you would see what labour is mine to persuade patience to our brethren ... For as they rejoice and are glad when those who are endurable and less guilty return, so, on the other hand, they murmur and are dissatisfied as often as the incorrigible and violent, and those who are contaminated either by adulteries or by sacrifices, and who, in addition to this, are proud besides, so return to the Church ... Scarcely do I persuade the people".

Why: the round 1 fault is gone. The brethren are no longer set against taking the fallen back in general, and the joy at the less guilty is now stated. Each part of the three sentences stands on the passage. Two small gaps remain. First, the passage is about men coming back from schism (Felicissimus's party, named in section 16, line 35082). Set right after "The fallen ask to be let back in", the sentences read as the brethren's response to the lapsed returning straight from their fall. Second, "still proud" adds a sense of lasting pride; the passage says "proud besides", that is, proud in addition to the sin. Neither makes the sentences untrue, since those "contaminated ... by sacrifices" are lapsed, but the setting is narrower than the record shows.

Minimal fix: "When men come back from the schism, our brethren rejoice at the less guilty. They murmur when the violent come back, or those stained by sacrifices who are proud as well. Our bishop can scarcely persuade them to receive such men."

## Checks on the other new or changed sentences (no finding)

- reconciliation-penitential-discipline, informational: "The case of each one who fell is looked into before the bishop and the confessors, in front of the whole people and with their judgment. It is that same church that takes the person back." Epistle XI is addressed "To the People" (line 29958); section 1 puts the looking into "in your presence, and with your judgment" (29987-29988); section 3 adds co-bishops and "the presence of the confessors" (30021-30025). Fair synthesis. The letter speaks of a hearing still to come; the record's present tense is the general custom, which is fair. "for smaller sins" now carries the Epistle IX 2 limit.
- reconciliation-penitential-discipline, not_for: "a claim that we have the own account of a lapsed believer who walked this road back". Wording is the round 1 reviewer's own. It matches the sibling guard in lpc.term.the-lapsed ("a claim that we have a lapsed believer's own account") and that record's divergence_note. No conflict with the divergence_note here, which names the Roman confessors as returning from schism, not lapse.
- schism, informational: "to show that the episcopate is one" gives the purpose link of De Unitate 5. True.
- suffrage, translational and meant_here: "With God's judgment and the bishops, it truly puts a man in office." Stands on Epistle XXXIX (line 32372) and Epistle LXVII 5 (37567-37569). It agrees with the record's means and with its not_for "a claim that Augustine's episcopate came by the people's choice alone". "A faction worked against Cyprian's election, but it did not stop it." Epistle XXXIX names "that ancient venom against my episcopate, that is, against your suffrage" and "their old attack" (32372-32373); Pontius 5 says "Some resisted him" (line 27844). One case, stated as one case. It agrees with plain_meaning ("A rival group opposed him, but the people chose him anyway").
- suffrage, new locus: "Epistle LXVII 5 -- the episcopate conferred 'by the suffrage of the whole brotherhood' and by the sentence of the bishops assembled; ... lines 37556-37570". Quoted span matches line 37567 exactly; "the episcopate was conferred upon him" at line 37570 is paraphrased, not quoted. Right division (section 5 begins line 37556).
- the-people, translational and meant_here: "When a bishop is chosen, its voice works within our custom, with the nearby bishops gathered. It can still be refused." Now limited to a bishop's choice, as Epistle LXVII 5 (37558-37561) has it. "It can still be refused" rests on the record's own Hippo episode, Letter CXXVI 1. True.
- the-one-episcopate, new source entry: quoted spans "one episcopate diffused through a harmonious multitude of many bishops" (line 33987) and "is endeavouring to make a human church" (lines 33992-33993) match exactly. Section 24 begins at line 33971, so the label is right. Epistle LI falls within the record's years 246-258. No spoken field changed.
- the-lapsed, sources locus (Epistle LIV 15): paraphrase of the passage, with the one quote "Scarcely do I persuade the people" exact (line 35073). Right division.

## Whole-record read after the fixes

Each of the six changed records was read whole at HEAD. No sentence now contradicts another field in its record. No modern editor or scholar is voiced in an emic field among the changed sentences. No new ranking, universal, causal link or staged scheme was added.

## What was searched

- `git diff 81991cc6 6e31db8d` and `git diff ff184f9a 6e31db8d` for each of the seven records; `git diff --name-only 81991cc6 6e31db8d -- records/lpc`; `git show ff184f9a:records/lpc/term/lpc.term.the-people.md`.
- Each record read whole at HEAD.
- The fixer's notes, section "Round 1 review fixes", for all seven in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/lpc/.
- cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml: Epistle XI whole (29954-30030) with section marks; Epistle XXXIX (32360-32378); Epistle LI 24 (33971-34017); Epistle LIV 15-16 (35040-35085); Epistle LXVII 5 (37552-37572); Pontius 5 (27815-27845); grep for each quoted span to fix its line.
- Grep of records/lpc/term for the old faulty words ("plead", "murmur", "cannot stop", "for the episcopate is one", "nearby bishops").
- records/lpc/source for lpc.source.cyprian-epistles (exists).


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix or in closer words (commit e6c9df51); each record's notes file has a section "Round 2 recheck fixes". Parts 2 and 9 held one blocking finding each, so the round 2 fixes across all nine parts went to one round 3 recheck, the last the three-round cap allows: `lpc_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
