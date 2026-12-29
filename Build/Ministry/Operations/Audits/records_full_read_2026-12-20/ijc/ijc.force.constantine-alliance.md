Sentences read: 10 | supported+fair: 8 | stretch: 1 | unsupported: 0 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

# ijc.force.constantine-alliance

## Changes
1. Field `description`. OLD: "In the world's own experience: an emperor, once an enemy, now stands with the church - asking its bishops to gather, judge, and settle its disputes, rather than hunting it." NEW: "In the world's own experience, the throne that had hunted the church now stands with it. The emperor asks its bishops to gather, judge, and settle its disputes." Class: CONTRADICTED (open item, entry 52: the old wording makes Constantine a former persecutor). Passage: Lactantius, Of the Manner in Which the Persecutors Died, ch. 24, cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml, line 10339: "Constantine Augustus, having assumed the government, made it his first care to restore the Christians to the exercise of their worship and to their God". The hunting was by the throne under Diocletian and Galerius (ch. 34, Galerius's edict, lines 10480-10498: "many of them were subdued through the fear of danger"). The bishops' gathering and judging: Eusebius, Church History X.5 (letters to Miltiades and on the council in Gaul, from line 50202).
2. Field `description`. OLD: "Nothing before this event made this world possible; everything in it presupposes this event having happened." NEW: "Without this event, this world would not have begun. Everything in it presupposes that this event happened." Class: STRETCH (universal). The old sentence denies any precondition before 312, which the paired force ijc.force.inherited-episcopal-church (a church with bishops already organized, Eusebius HE VIII.2, line 43579: decrees "commanding that all the rulers of the churches" be imprisoned) contradicts.
3. The whole `description` was recast into short sentences to pass the readability gate (old FK 17.9, FRE 23.3; new FK 6.3, FRE 66.4). Every other claim is kept in the same sense: Milvian Bridge (Lactantius 44, lines 10614-10636), toleration at Milan (Lactantius 48, lines 10678-10698), Galerius's edict of 311 as the start of the legal end (Lactantius 34), Milan confirming and extending it (ch. 48: "without regard to any provisos in our former orders"), office hunted then recognized (HE VIII.2; HE X.7, the exemption of the clergy, from line 50864).
4. `sources`: lactantius locus "44; 48" extended with ch. 24 (line 10339) and ch. 34 (lines 10480-10498).

## Checked and left as it is
- Manifestation "the persecution's legal end - toleration and restitution in the agreement's own text": Lactantius 48, lines 10678-10698 (places "restored to the Christians").
- Manifestation "imperial letters and funds flowing to churches": HE X.6, "Copy of an Imperial Epistle in which Money is granted to the Churches", from line 50743.
- Manifestation "the emperor as convener - Nicaea summoned at imperial initiative and expense": supported by Eusebius, Life of Constantine III.6, same file lines 64274-64284 ("he convoked a general council ... allowed some the use of the public means of conveyance"). That passage is not among this record's own sources (see Not settled).
- Searched for "stopped hunting" and "once an enemy" wording across my other seven records: none carry it.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Rebuilt from the reviewed Doc_08 Force 1A-1. Gravity connection per the
inverted table: produces ijc.gravity.church-state-alliance directly
(jointly with 1B-1). Cross-cell connections: with 1B-1 (the alliance is
only formative because a functioning church existed to receive it) and
reshaped, later, by 2A-2 (Western fragmentation changes what the
alliance means for Strand A). canon_cells: F3-E (did Constantine
corrupt the church - the initiating event the question is about).
```

## Not settled
- Dates: `description` keeps "(312)", "(313)", "edict of 311" as they were; they rest on the standard chronology (Lactantius 44 gives 27 October only, ch. 48 the ides of June and the consulship).
- The record is marked `citation_specificity: A` / `verified-direct`; the Nicaea manifestation stands on Life of Constantine III.6 (ijc.source.eusebius-vita-constantini, vendored), which is not in this record's `sources`. I added no entry because the sentence was not changed.

## Round 1 review fixes
Review: `ijc_full_read_review_round1_part5_2026-12-20.md` (findings 2, 3); cross-set: part 6, finding 6.

- Finding 2 (non-blocking), `description`: applied as worded. OLD: "In the world's own experience, the throne that had hunted the church now stands with it." NEW: "The throne of Diocletian and Galerius had hunted the church. Now the emperor stands with it." Passage: Lactantius, Of the Manner in Which the Persecutors Died, ch. 11, cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml, line 10139: "So, during the whole winter, Diocletian and Galerius held councils together"; ch. 15, line 10198: "And now Diocletian raged, not only against his own domestics, but indiscriminately against all". Against Constantine as persecutor: ch. 24, line 10337: "Constantine Augustus, having assumed the government, made it his first care to restore the Christians to the exercise of their worship". Locus clause added to the existing Lactantius entry: "11-15 (Diocletian and Galerius plan and carry out the persecution, lines 10139-10198)". Scope: the source record's `work` reads "esp. ch. 44 ... and ch. 48", a focus, not a limit (as the reviewer ruled for ch. 24 and 34).
- Finding 3a (non-blocking), `manifestations[1]`: applied as worded. OLD: "imperial letters and funds flowing to churches within Eusebius's own record". NEW: "imperial letters and funds flowing to churches, as Eusebius tells it". Archivist wording ("record") removed; claim unchanged, on the existing locus X.5-7.
- Finding 3b (non-blocking), `sources`: applied as worded. NEW entry `ijc.source.eusebius-vita-constantini`, locus "III.6 (Constantine convokes the council at Nicaea and lends the public means of conveyance; cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 64274-64288)", license public-domain (copied: every other ijc entry for that source carries public-domain). Passage, lines 64281-64288: "he convoked a general council ... he allowed some the use of the public means of conveyance". Source record kind vendored; not on the world's no-new-cite list; `work` is the whole Vita Constantini.
- Part 6, finding 6: applied. Lactantius locus "line 10339" corrected to "line 10337", where the sentence "made it his first care to restore the Christians" stands (line 10339 is the editor's footnote).

Possible widening for the project lead: none.
Left for the lead: dates 312, 313, 311 (dates question).
Telling changed: none (force record).
