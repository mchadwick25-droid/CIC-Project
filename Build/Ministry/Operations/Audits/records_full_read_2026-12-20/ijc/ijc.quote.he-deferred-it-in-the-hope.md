Sentences read: 11 | supported+fair: 8 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 2 | changed: 4 | held: 1

Quote `text` checked against cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 67751-67762 (Life of Constantine IV.61, "His Sickness at Helenopolis"): matches. `modern_rendering` renders it faithfully.

## Changes
1. `modern_lens_note`, sentence 1. OLD: "and on this account had not been so much as a catechumen before." NEW: "and by this account had not received the laying on of hands with prayer before." Class: rests on editor's text. Eusebius says only "in which he also now for the first time received the imposition of hands with prayer" (lines 67760-67762); that this made him a catechumen is the NPNF editor's endnote 3358 ("These words seem to prove that the emperor now first became a catechumen", lines 67762-67763), which is never voiced.
2. `modern_lens_note`, sentence 2. OLD: "Deferring baptism was common and rational in a world that treated post-baptismal sin as very hard to undo - it is not hypocrisy, and reading it as such misses what baptism was thought to do." NEW: "Deferring baptism was rational in a world that treated sin after baptism as very hard to undo. It is not hypocrisy, and reading it as such misses what baptism was thought to do." Class: stretch (frequency, "common"). The reasoning stands on IV.61 ("his soul would be purified from them through the efficacy of the mystical words and the salutary waters of baptism") and IV.62 ("I will prescribe to myself from this time such a course of life as befits his service", lines 67811-67814), and on Socrates, Ecclesiastical History V.22 ("At Cæsarea of Cappadocia they exclude from communion those who have sinned after baptism as the Novatians do", cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 16521-16523). Added a `sources` entry for that Socrates passage (license public-domain, copied from other ijc entries for ijc.source.socrates-he). Dash replaced by a full stop.
3. `use_note.not_for` line 3. OLD: "a claim that Constantine was baptized, or even a catechumen, before his final illness". NEW: "a claim that Constantine was baptized, or received the laying on of hands with prayer, before his final illness". Class: rests on editor's note (same as change 1).
4. `confidence.divergence_note` (unvoiced). OLD: "the edition's own note says the passage proves he became a catechumen". NEW: "the edition's own note says the words seem to prove he became a catechumen". Class: stretch against the note's own words (endnote 3358, line 67762).
`use_note.status` set from reviewed to provisional.

## Checked and left as it is
- "The emperor who summoned Nicaea": Life of Constantine III.6, "How he ordered a Council to be held at Nicæa" ("he convoked a general council", lines 64275-64289).
- "was not baptized until he was dying": IV.61-62 (lines 67747-67822).
- `use_note.means`: IV.61 lines 67751-67762.
- not_for lines 1-2: guards, no false statement.

## Held claims
- "common" (deferring baptism was common). Searched the Eusebius, Socrates/Sozomen, Ambrose, Leo, Paulinus and Nicaea-canon files. Socrates IV.30 (Ambrose "then but a catechumen", lines 14260-14261) and V.6 (Theodosius asks for baptism when gravely ill, lines 14945-14946) show other late baptisms, but no passage says it was common. Augustine, Confessions I.11 would speak to it, but ijc's Confessions source record is licensed for Books 8 and 9 only.

## Confidence
None.

## Removed body (verbatim)
```
Opened for F4-T, served by ijc.dw.baptism-threshold alone, which cites this locus and
could not show it. Verified by reading at the file line the record itself names.
```

## Not settled
- Dates: `use_note.years` 337-340 rests on standard chronology; left as it is.

## Round 1 review fixes
Review: `ijc_full_read_review_round1_part14_2026-12-20.md`.

- Finding 4 (non-blocking), applied as worded (add, not swap). New `sources` entry `ijc.source.canons-nicaea`, locus "Canon XI, twelve years of penance for communicants who fell without compulsion and heartily repent (cic/texts/npnf214_seven-ecumenical-councils.xml, lines 4124-4131)", license public-domain (the value other ijc entries for that source carry). Passage, Canon XI (div at line 4122), lines 4124-4131: "As many as were communicants, if they heartily repent, shall pass three years among the hearers; for seven years they shall be prostrators; and for two years they shall communicate with the people in prayers, but without oblation." It grounds the kept sentence "Deferring baptism was rational in a world that treated sin after baptism as very hard to undo." The Socrates V.22 entry stays (true, lines 16521-16523). Inside the source record's scope ("The Creed and Canons of the First Ecumenical Council"). No spoken field changed.

Possible widening for the project lead (from the review): Augustine, Confessions I.11 on deferred baptism lies outside the Confessions record's scope (Book 9 ch. 7 and Book 8 only). Not cited.
Left for the lead: `use_note.years` 337-340; `divergence_note` and `formation_confidence` as they stand.
Gates: as for the set, all pass.
