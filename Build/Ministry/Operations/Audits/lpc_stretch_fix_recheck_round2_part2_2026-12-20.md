# lpc stretch fix recheck, round 2, part 2 (14 lpc records)

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: PASS WITH NON-BLOCKING. 0 blocking, 1 non-blocking. All 3 round 1 blocking findings, all 7 round 1 non-blocking findings and the one faulty ruling are fixed in every field where the fault stood.

Branch `claude/records-stretch-fix-2`, HEAD `421dbfb5`, diffed against `70f8654a`. Read-only. Line numbers are for the files named, as they stand at HEAD. Four of the 14 records (grant-me-chastity-but-not-yet, judged-on-the-life-lived-here, the-pattern-we-are-modelled-on, violence-commanded-not-cruel) have no diff in this range; round 1 passed them clean and they had no fix to make.

## Round 1 findings and rulings

| id | record | fixed? | checked against |
|---|---|---|---|
| F1 (blocking) | lpc.witness.tradition-tested-by-apostolic-warrant, `sources` | yes | npnf104 11394 ("Chapter 7.—10."), 11408 ("11."), 11416 ("12.  Cease, then"), 11417 ("And this custom, coming, I suppose, from apostolical tradition"); anf05 39103 ("2. He forbade"), 39271 ("8."), 39316 (9.), 39344 ("10."), 39108-39120, 39325-39331 |
| F2 (blocking) | lpc.term.communion, `senses.informational` | yes, in other words | npnf104 10820 ("the authority of the blessed martyr Cyprian"); no date for On Baptism is stated |
| F3 / Ruling 1 (blocking) | lpc.term.the-flock, `senses.translational`, `senses.meant_here`, `false_friend[1]`, Sermon I locus | yes, all four places | npnf106 9398-9401 ("the day of the public shows ... has dispersed many from hence"), 9407 ("into His fold"); grep of the record finds no "knows which" or "did not come" left |
| F4 (non-blocking) | lpc.witness.days-before-the-sun, `tensions[0]`, `text` | yes, in other words; optional point applied | npnf102 20419-20433; 22596-22598; 22684-22688 ("since He / began to be"); CSEL40 32545-32547 ("ab institutione hominis") |
| F5 (non-blocking) | lpc.witness.no-salvation-outside-the-church, `tensions[0]` | yes | anf05 42316-42320; notes now record the Testimonies hits |
| F6 (non-blocking) | lpc.witness.peace-for-the-dying-penitent, `positions`, `text`, `not_for`, `tensions[0]`, new locus | yes, in other words | anf05 34236-34312 (Ep. LIII superscription and sections 1-2); Hartel 8628-8637, 8679-8682 |
| F7 (non-blocking) | lpc.witness.scripture-above-councils, `positions[1]`, `text`, new locus | yes | npnf104 12115-12118 (IV.5.8), 13132-13141 (V.23.31) |
| F8 (non-blocking) | lpc.witness.the-only-son-and-the-trinity, `tensions[0]` | yes | prosper 54389-54395 (year block "a. 437", entry 1327) |
| F9 (non-blocking) | lpc.term.communion, `senses.informational` | yes | wording only; the "so" link is gone |
| F10 (non-blocking) | compel-them-to-come-in, certificates-letters-of-peace, communion, the-flock, `senses` | yes for every phrase named | wording only; anf05 56858-56871 for communion's new "in Cyprian's own words" |
| Ruling 2 | lpc.witness.no-salvation-outside-the-church (Gehenna quotation) | ruled fair; no change needed | not reopened |

## New and changed sentences, checked

- days-before-the-sun. "He also read evening as a figure for knowing created things, and morning as the creature turning to praise and love its Maker." npnf102 20429-20433: "the knowledge of created things contemplated by themselves is, so to speak, more colorless ... Therefore evening is a more suitable figure than night; and yet, as I said, morning returns when the creature returns to the praise and love of the Creator." True. "not 6,000 years had yet passed since man was made": npnf102 22685-22688, City of God XII.12, "came into being so lately that, according to Scripture, less than 6000 years have elapsed since He began to be", in the chapter on "the Creation of Man"; the Latin of the XII.10 passage reads "ab institutione hominis". True. New locus: Book XII, Chapter 12 is right (div3 id iv.XII.12 at 22678), and "began to be" matches line 22688.
- no-salvation-outside-the-church. "of those who leave the Church": anf05 42316-42320, "nor can he who forsakes the Church of Christ attain to the rewards of Christ." True, and it now agrees with the record's own claim_guard.
- peace-for-the-dying-penitent. "In another letter, sent by Cyprian and many other bishops, they wrote of what they had decided before. The lapsed were to do a long and full penance. But if sickness pressed, they were to receive peace at the point of death." anf05 34251-34258 lists Cyprian and forty other bishops "to Cornelius their brother"; 34274-34279: "We had indeed decided some time ago ... should undergo a long and full repentance; and if the risk of sickness should be urgent, should receive peace on the very point of death." Hartel 8632-8636 matches ("agerent diu paenitentiam plenam et si periculum infirmitatis urgueret, pacem sub ictu mortis acciperent"). True. The fixer was right not to call it a synod or tie it to Ep. LII's council: "Synod" comes only from the editor's Argument (34241-34243). The narrowed `not_for` ("dated, placed or named") is true: Ep. LIII gives no date, place or name. "These letters do not tell us how the two fit together" is true: Ep. LIII names no certificate in 34236-34312.
- scripture-above-councils. "Augustine agreed that truth comes before custom. But he held that the custom Cyprian opposed had truth on its side." npnf104 12118: "This is clearly true, since reason and truth are to be preferred to custom. But when truth supports custom, nothing should be more strongly maintained."; 13141: "but the custom, which is opposed to Cyprian, may be supposed to have had its origin in apostolic tradition". Fair synthesis of the two. New locus: IV.5.8 opens at 12115 (div4 v.iv.vi.v), V.23.31 at 13132 (div4 v.iv.vii.xxiii); both right. The paragraph still reads in order: "he wrote" still points to Cyprian.
- the-only-son-and-the-trinity. "some years later" is true: the siege is tied to Augustine's death in the 430 block, and entry 1327 stands under "a. 437".
- tradition-tested-by-apostolic-warrant. Both loci now right (see table). No spoken field changed.
- communion. "After Cyprian died a martyr, one bishop argues at book length that Cyprian's ruling was wrong". npnf104 10820, in On Baptism I, Augustine's own words: "the authority of the blessed martyr Cyprian". This shows only that he writes after the martyrdom, which is all the sentence claims. True. "a century" and "the first one's" are gone (grep). "in Cyprian's own words": anf05 56858-56871 opens "Cyprian said:" and carries "judging no man, nor rejecting any one from the right of communion, if he should think differently from us." The quotation matches. "shows the second phase in deed": unchanged claim.
- the-flock. New wording in three places and the widened locus. "has dispersed many from hence" matches line 9401. "notices when many of you stay away" is true to it. The evidential rewording ("The image is thickest in Cyprian's own words") stands on the same field's count and changes no claim.
- certificates-letters-of-peace and compel-them-to-come-in. Rewording only; no claim, figure or quotation changed. Quoted spans in the certificates field ("we have granted peace", "in your estimation") are unchanged from round 1.

No new ranking, universal, staged scheme, causal link or contrast link was added. No confidence mark was raised.

## Findings

### 1. NON-BLOCKING. lpc.witness.peace-for-the-dying-penitent, `positions[2]` and `text`
- Record, `positions[2]`: "In another letter, sent by Cyprian and many other bishops, they wrote of what they had decided before."
- Record, `text`: "In another letter he spoke of a council. It had decided that penitents in peril of sickness should be assisted and have peace granted to them. In another letter, sent by Cyprian and many other bishops, they wrote of what they had decided before."
- Source: anf05 34251-34279, as above. The content is true.
- Why it could be stronger: if a position is voiced alone, "another letter" has nothing before it to be "another" to, since positions[0] and positions[1] name no letter. In `text`, two sentences in a row open with "In another letter", which can read as the same letter twice.
- Minimal fix: In `positions[2]`: "Cyprian and many other bishops wrote a joint letter about what they had decided before." In `text`: "A third letter was sent by Cyprian and many other bishops. In it they wrote of what they had decided before."

## What was searched

- Brief: /home/claude/work/p2/REVIEW_R2.md. Round 1 review: lpc_stretch_fix_review_round1_part2_2026-12-20.md.
- Diffs: `git diff --stat` and `git diff 70f8654a 421dbfb5` for all 14 records. Ten have changes; four have none.
- Notes: the "Round 1 review fixes" section of each changed record's file in `records_stretch_fix_2026-12-20/`.
- Whole-record reads after the fixes: peace-for-the-dying-penitent, scripture-above-councils, days-before-the-sun (use_note, positions, tensions, text), and the changed fields of the others.
- Passages in `cic/texts/`: npnf102 20415-20440, 22590-22600, 22676-22690; CSEL40 32540-32550; anf05 34236-34312, 39103, 39108-39120, 39271, 39316, 39325-39331, 39344, 56855-56871; Hartel Cyprian 8628-8637, 8679-8682; npnf104 10820, 11394-11417, 12100-12120, 13125-13145; npnf106 9396-9408; prosper 54389-54395.
- Division checks: npnf104 On Baptism II.7 paragraphs 10 (11394), 11 (11408), 12 (11416); IV.5.8 (12115); V.23.31 (13132). anf05 Ep. LXXIII paragraphs 2, 8, 9, 10. npnf102 City of God XII.12 (22678).
- Greps: the-flock and communion records for "know", "did not come", "stay away", "century", "first one"; npnf104 for "blessed martyr Cyprian", "This is clearly true", "the custom, which is opposed to Cyprian", "Cease, then, to bring"; npnf106 for "dispersed many from hence", "into His fold"; anf05 for "judging no man".
- Not reopened: the three items round 1 put to the project lead (the "century and a half" span, "the council of 256", and whether `senses.evidential` is voiced). Remaining process words in `senses.evidential` fields that round 1 did not name were left for that ruling.
- Not checked: reading grade by a grader (none was run).

## Disposition

Written by the build thread after the recheck, 2026-12-20. No blocking finding. The one non-blocking finding is wording only and was applied as the reviewer worded it in both fields, with no further review round. The fourteen records stand at Cleared review.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
