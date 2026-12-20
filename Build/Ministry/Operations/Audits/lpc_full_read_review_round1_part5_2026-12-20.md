# lpc full-read fix pass: independent review, round 1, part 5

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-lpc`, HEAD `81991cc6e1acc831fda00c280ae6e1fece18f4af`, base `ff184f9a2bf3c43d60c46791778be095ee7ca48b`.
Set: seven changed term records. The unchanged list for this part is empty.

VERDICT: REVISE (5 blocking, 5 non-blocking; 1 date to restore)

| Record | Sentences changed (spoken or card fields) | Result |
|---|---|---|
| lpc.term.preaching | 3 (informational 2; translational and meant_here 1 each, same sentence) | Pass |
| lpc.term.reconciliation-penitential-discipline | 5 (informational 3; translational and meant_here 1; evidential and divergence_note 1) plus one not_for line removed | Revise (finding 1; non-blocking 8, 9) |
| lpc.term.schism | 2 (informational) | Revise (finding 3) |
| lpc.term.suffrage | 3 (informational 2; translational and meant_here 1 set of three sentences) | Revise (finding 4; non-blocking 7, 10) |
| lpc.term.the-lapsed | 3 (informational 2; translational and meant_here 1) | Revise (finding 2) |
| lpc.term.the-one-episcopate | 3 (informational 2; translational and meant_here 1) | Pass with non-blocking (finding 6) |
| lpc.term.the-people | 3 (informational 2; translational and meant_here 1) | Revise (finding 5) |

Front matter, all seven: confidence marks unchanged (only divergence_note text changed, in reconciliation). `use_note.status` is provisional in all seven. Body is empty in all seven. `use_note.means` is one sentence in all seven. `not_for` has two or three lines in each. No record-talk word from the brief's list appears in means, plain_meaning, quick_meaning, informational, translational, heard_today or meant_here of any of the seven (scripted search, case-insensitive). No quote records in this set.

## Findings

### 1. BLOCKING. lpc.term.reconciliation-penitential-discipline, senses.informational and sources[0].locus

Record words (informational): "The one who fell must plead the cause before the bishop, the confessors and the whole people, and it is that same church that takes the person back."
Record words (locus): "Epistle IX 4 -- the lapsed are to 'plead their cause both before me and before the confessors themselves and before the whole people'".

Source: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 29816-29828 (Epistle IX 4): "let those certain ones among you who are rash and incautious and boastful, and who do not regard man, at least fear God, knowing that, if they shall persevere still in the same course, I shall use that power of admonition which the Lord bids me use; so that they may meanwhile be withheld from offering, and have to plead their cause both before me and before the confessors themselves and before the whole people". The letter's heading (line 29709) is "To the Clergy, Concerning Certain Presbyters Who Had Rashly Granted Peace to the Lapsed".

Why: the ones who must plead their cause are the rash presbyters, who are "withheld from offering". They are not the lapsed. The sentence and the locus both give the words to the wrong people. The quoted span itself is exact; the attribution is wrong.

A true passage for the same point exists. Epistle XI ("To the People"), lines 29984-29988: "The blessed martyrs have written to me about certain persons, requesting that their wishes may be examined into. When ... we shall begin to return to the Church, then the wishes of each one shall be looked into in your presence, and with your judgment." And lines 30022-30026: "I, with many of my co-bishops ... and in the presence of the confessors, and with your opinion also, may be able to examine the letters and the wishes of the blessed martyrs."

Minimal fix (informational): "The case of each one who fell is looked into before the bishop and the confessors, in front of the whole people and with their judgment. It is that same church that takes the person back."
Minimal fix (locus): replace the Epistle IX 4 entry with "Epistle XI 2-3 -- the wishes of each one 'looked into in your presence, and with your judgment', with co-bishops and 'in the presence of the confessors'; cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 29984-29988 and 30022-30026".

Same misreading outside this set (not counted here): lpc.force.recurring-contest-failed-member, sources[0].locus, "offenders to plead before the bishop, the confessors and the whole people", and the fixer's notes for lpc.demo.road-back-examined, which cite line 29827 for the congregation receiving the person back. The coordinator should check both.

### 2. BLOCKING. lpc.term.the-lapsed, senses.informational

Record words: "Many brethren who stood murmur against taking them back as if nothing was weighed."

Source: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 35064-35077 (Epistle LIV 15): "when those evil and perverse men return from schism, you would see what labour is mine to persuade patience to our brethren ... For as they rejoice and are glad when those who are endurable and less guilty return, so, on the other hand, they murmur and are dissatisfied as often as the incorrigible and violent, and those who are contaminated either by adulteries or by sacrifices, and who, in addition to this, are proud besides, so return to the Church ... Scarcely do I persuade the people".

Why: in the passage the brethren rejoice when the less guilty return. They murmur only at the return of the proud and unrepentant, here men coming back from schism. "Them" in the record means the fallen as a whole. So the sentence sets the brethren against taking the fallen back in general, which the passage does not say and partly denies.

Minimal fix: "Many brethren murmur when the proud and unrepentant among them come back as if nothing was weighed. Our bishop can scarcely persuade them to receive such men."

### 3. BLOCKING. lpc.term.schism, senses.informational

Record words: "Against it our bishops hold firmly to unity, for the episcopate is one."

Source: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 42284-42291 (De Unitate 5): "this unity we ought firmly to hold and assert, especially those of us that are bishops who preside in the Church, that we may also prove the episcopate itself to be one and undivided. ... The episcopate is one, each part of which is held by each one for the whole."

Why: the passage gives a purpose link: bishops hold unity so that they may prove the episcopate one. The record's "for" gives the reverse link: they hold unity because the episcopate is one. The fixer's own notes name this very direction as the fault in the old sentence ("De Unitate runs it the other way, bishops hold unity to prove the episcopate one"), and the rewrite brings it back.

Minimal fix: "Against it our bishops hold firmly to unity, to show that the episcopate is one."

### 4. BLOCKING. lpc.term.suffrage, senses.translational and senses.meant_here (card-page fields)

Record words: "A faction may work against it, but it cannot stop it."

Source: the only faction in the record's passages is the one in Epistle XXXIX, cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 32369-32373: "the malignity and treachery of certain of the presbyters ... retaining that ancient venom against my episcopate, that is, against your suffrage and God's judgment, they renew their old attack upon me".

Why: one case, where the faction did not stop Cyprian's election, is turned into a rule that no faction can ever stop the people's choice. That is a new universal. The old wording ("can oppose without stopping it") claimed less.

Minimal fix: "A faction worked against Cyprian's election, but it did not stop it."

### 5. BLOCKING. lpc.term.the-people, senses.translational and senses.meant_here (card-page fields)

Record words: "Its voice works within our custom, with the nearby bishops gathered, and it can still be refused."

Source: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 37556-37561 (Epistle LXVII 5): "that for the proper celebration of ordinations all the neighbouring bishops of the same province should assemble with that people for which a prelate is ordained. And the bishop should be chosen in the presence of the people". Against the wider claim: cic/texts/possidius_vita-augustini_weiskotten1919.txt, lines 1803-1817 (Possidius IV): Valerius "exhorted them to provide and ordain a presbyter ... So they laid hands on him and, as is the custom in such cases, brought him to the bishop to be ordained". The record's own Hippo episode (Letter CXXVI 1, cic/texts/npnf101_augustine-confessions-letters.xml, lines 44486-44507) is also a demand for a presbyter.

Why: Epistle LXVII 5 sets the custom for choosing a bishop. The record states it of the people's voice in general, in a record whose years run to 430 and whose own example is a presbyter's call made with no gathering of nearby bishops. The scope is widened past the passage.

Minimal fix: "When a bishop is chosen, its voice works within our custom, with the nearby bishops gathered. It can still be refused."

### 6. NON-BLOCKING. lpc.term.the-one-episcopate, senses.informational

Record words: "Separation is serious because the office is one".

Cited passages: De Unitate 5, lines 42294-42305 (the Church one as the sun's rays; "break a branch from a tree,--when broken, it will not be able to bud") and De Unitate 6, lines 42318-42322. Both speak of the Church's oneness, not of the episcopate's.

Why: the sentence is fair, but its cited passages do not tie the gravity of separation to the one office. A vendored passage does: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 33984-33994 (Epistle LI 24): "although there is one Church, divided by Christ throughout the whole world into many members, and also one episcopate diffused through a harmonious multitude of many bishops; in spite of God's tradition ... is endeavouring to make a human church".

Minimal fix: add to the lpc.source.cyprian-epistles sources (new source entry): "Epistle LI 24 -- 'one episcopate diffused through a harmonious multitude of many bishops', against one who 'is endeavouring to make a human church'; cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 33984-33994".

### 7. NON-BLOCKING. lpc.term.suffrage, senses.informational ("deacon" removed)

Old words: "A deacon who knew him reports the same thing from outside:". New words: "Pontius, who knew him and went with him into exile, reports the same thing from outside:".

The new words are true (Pontius 12, lines 28055-28057: "the condescension of his love had chosen me among his household companions to a voluntary exile"). But the fixer's reason for the removal is not right. The office does not rest on the editor's heading alone. Jerome attests it: cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, line 40833 (Lives of Illustrious Men, ch. LXVIII): "Pontius, ... deacon of Cyprian, sharing his exile until the day of his death". No lpc source record covers that volume (searched records/lpc/source for "npnf203", "Jerome", "illustrious"), so this is not an over-removal under the brief's test. Consistency: lpc.figure.pontius still names him "Pontius, our bishop's own deacon" (line 25) and its bridge_line begins "Our bishop's own deacon." The world now tells the same man two ways.
Minimal fix: none needed in this record. For the project lead: decide whether to add a source record for Jerome's Lives, which would let "deacon" stand.

### 8. NON-BLOCKING. lpc.term.reconciliation-penitential-discipline, use_note.not_for (line removed)

Removed line: "a claim that we have the reconciled believer's own account".

Why removal went too far: the counter-case the fixer gives is the Roman confessors' return from schism (Epistle XLIX, lines 33286-33294; Epistle XLV 2, lines 33016-33025). They were not lapsed, and the passages show no time of penance for them (Epistle XLV, lines 33003-33006, "on both sides being forgiven"). This term's subject is the lapsed. For a lapsed believer reconciled through this discipline, the old guard holds: the fixer's own search for lpc.term.the-lapsed (Epistles I-LXXXII and De Lapsis) found no letter written by a lapsed person, and lpc.term.the-lapsed keeps its matching guard. The fixer's notes say a narrower guard would need that search; it was done in the sibling record.
Minimal fix: restore a narrowed line: "a claim that we have the own account of a lapsed believer who walked this road back".

### 9. NON-BLOCKING. lpc.term.reconciliation-penitential-discipline, senses.informational

Record words: "The road itself was older: our rules of discipline already set a time of penance, public confession and the laying on of hands."

Source: Epistle IX 2, lines 29767-29772: "although in smaller sins sinners may do penance for a set time, and according to the rules of discipline come to public confession, and by imposition of the hand of the bishop and clergy receive the right of communion".

Why: the passage limits the older rules to "smaller sins". The record drops that limit, so a reader may take the road for apostasy as already set. lpc.term.the-lapsed, changed in the same pass from the same passage, keeps the limit ("Our rules of penance already served for smaller sins").
Minimal fix: "The road itself was older: for smaller sins, our rules of discipline already set a time of penance, public confession and the laying on of hands."

### 10. NON-BLOCKING. lpc.term.suffrage, senses.translational and senses.meant_here

Record words: "We mean the people's acclaim, and it truly puts a man in office."

Why: alone, this reads as the people's voice being enough. The record's own means says "with God's judgment", its not_for guards "a claim that Augustine's episcopate came by the people's choice alone", and Epistle LXVII 5 (lines 37567-37569) joins "the suffrage of the whole brotherhood" to "the sentence of the bishops".
Minimal fix: "We mean the people's acclaim. With God's judgment and the bishops, it truly puts a man in office."

## Dates to restore

1. lpc.term.the-people, senses.informational. Old words: "At Hippo in 411 the people wanted a particular wealthy man made their presbyter". Removed because the year rests only on the NPNF editor's heading "(a.d. 411.)" (cic/texts/npnf101_augustine-confessions-letters.xml, line 44463, above Letter CXXVI). No vendored text contradicts it. Restore until the project lead rules.

No other AD year or span was removed or changed in these seven records (checked each diff).

## Rulings on the fixers' unsettled items

- lpc.term.preaching, evidential count "119 occurrences of 'preach'": not a spoken field. Policy; see For the project lead.
- lpc.term.preaching, third locus (Cyprian treatises "originally preached or read") with no passage: no kept sentence depends on it. Not a spoken sentence; no ruling needed.
- lpc.term.schism, informational not in engine/m1/spoken_fields.py: confirmed. The term's voiced fields are plain_meaning and quick_meaning; translational, heard_today and meant_here are card-page. Policy only.
- lpc.term.schism, evidential count of 103: unspoken. Policy.
- lpc.term.suffrage, evidential and the locus "Letters XXXI and CCXIII carry Augustine's own accounts": unspoken fields. The fixer's reading that Letter CCXIII concerns Eraclius is not checked further here. For the project lead.
- lpc.term.reconciliation-penitential-discipline, evidential counts: unspoken. Policy.
- lpc.term.reconciliation-penitential-discipline, Epistles XLV and XLIX are a return from schism, not lapse: the evidential and divergence_note sentences are fair as worded, because they name the speakers as "the Roman confessors who left Novatian" (Epistle XLIX, lines 33284-33294; Epistle XLV 2, lines 33016-33025). The removed not_for line should come back in narrowed form (finding 8).
- lpc.term.the-lapsed, evidential "survives" and counts: unspoken. Policy.
- lpc.term.the-lapsed, search covered Cyprian files only: the record's years are 246-258, so the not_for line stands on the fixer's search of the Cyprian files. Supported for those years.
- lpc.term.the-one-episcopate, evidential "It is widely accepted that the sentence used here is common to both forms" with no vendored passage: unspoken. Policy.
- lpc.term.the-people, plebs counts: unspoken. Policy.

## Second read of unchanged records

The unchanged list for this part (/home/claude/work/p2/assign/lpc_R5_unchanged.txt) is empty. No unchanged record was read.

## For the project lead

- Whether evidential and divergence_note text (unspoken build talk with counts like 119, 103, 31 and phrases like "widely accepted") is to be cleaned in a later pass. The fixer left it in all seven records.
- Whether to add a source record for Jerome's Lives of Illustrious Men (npnf203), which names Pontius "deacon of Cyprian". It would let lpc.term.suffrage say "deacon" again and keep lpc.figure.pontius as it is.
- Whether the Roman confessors' return from schism (Epistles XLV, XLIX) should be named in the penitential-discipline term at all (the fixer's own question).
- The Epistle IX 4 misreading in finding 1 also appears in lpc.force.recurring-contest-failed-member (locus) and in the notes for lpc.demo.road-back-examined. Those are outside this part.

## What was searched

- Each record's diff, base to HEAD, and each record read whole in the working tree.
- The fixer's notes for all seven records in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/lpc/.
- cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml: Epistle IX (lines 29709-29832), Epistle XI (29954-30030), Epistle XIII 2 (30134-30146), Epistle XVI (30374-30392), Epistle XXII (30752-30864), Epistle XXXIX (32366-32375), Epistle XLV (33003-33030), Epistle XLIX (33280-33302), Epistle LI 24 (33980-33996), Epistle LIV 15 (35060-35082), Epistle LXVII 5 (37550-37572), Epistle LXVIII 8 (37925-37940), Pontius 5 and 12 (27815-27842, 28050-28058), De Unitate 4-6 (42270-42322), De Lapsis 15 (44020-44028), Council of 256 preface (56860-56880). Grep for "one episcopate", "Church in the bishop", "episcopate is one".
- cic/texts/npnf106_augustine-sermon-mount-harmony-gospels-homilies.xml: Sermon I.1 (9396-9402), Sermon XXXII heading and section 15 (14157-14162, 14316-14319), Sermon LXXXII 1 (20036-20046).
- cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml: On Christian Doctrine IV.29 (55683-55700).
- cic/texts/possidius_vita-augustini_weiskotten1919.txt: chapters IV and VIII (1800-1826, 2122-2148).
- cic/texts/npnf101_augustine-confessions-letters.xml: grep for "411" (editor headings at 44183, 44275, 44463).
- All cic/texts files: grep for "Pontius" with "deacon" (found anf05 editor text and npnf203 line 40833).
- records/lpc: grep for "plead"; records/lpc/source for npnf203 or Jerome's Lives (none); lpc.figure.pontius names and bridge_line.
- engine/m1/spoken_fields.py: roles of term fields.
- Front-matter checks by a local script (status, body, means sentence count, not_for count, record-talk words).


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 6e31db8d), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Each year or span under "Dates to restore" was put back as it stood before the pass; whether such dates may be voiced is the project lead's open question and is carried in the world's Open Gaps entry OG-181. Each record's notes file in `records_full_read_2026-12-20/lpc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items under "For the project lead" were left as they are and are carried in OG-181. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
