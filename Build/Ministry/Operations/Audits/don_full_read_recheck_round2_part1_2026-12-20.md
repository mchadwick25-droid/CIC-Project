# don full read, recheck round 2, part 1 (2026-12-20)

Reviewer: independent Opus review, round 2 (targeted recheck)

Scope: the nine doctrinal witness records in `don_N1.txt`. Round 1 review: `don_full_read_review_round1_part1_2026-12-20.md`. Fix round diff: `git diff 3fa0df13 5e6a07e4`. Six records changed in this round (becoming-one-of-us, forgiving-a-man-and-trusting-a-hand, how-we-read-and-heard, hypocrites-and-those-who-left, not-a-death-wish, room-for-dissent). Three did not change (older-than-the-schism, scripture-and-the-african-fathers, silver-and-the-goods-of-the-poor). All nine were read whole and tested against the 20 matters.

VERDICT: PASS. Blocking 0. Non-blocking 0. Round 1 items checked 19 (7 blocking, 6 non-blocking, 1 day-date note, 5 items from other reviewers); every one is fixed or was not owed.

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| B1 | forgiving-a-man-and-trusting-a-hand, `sources` (Letter 185 s. 17 entry) | yes, entry removed; text left | source record `don.source.augustine-correction-of-the-donatists` scope; npnf104 lines 10826-10840 still carry the reception |
| B2 | how-we-read-and-heard, `tensions[2]` | yes, "the yearly reading is told in the sermon's own words" | monumenta lines 233, 248 ("anniversaria solemnitate leguntur"), 541-542 |
| B3 | hypocrites-and-those-who-left, `text` para 2 | yes, in other words (see note 1) | Petschenig lines 2183-2187 |
| B4 | hypocrites-and-those-who-left, `positions[3]` | yes, as worded; also `not_for[2]` | npnf104 line 16262 |
| B5 | room-for-dissent, `text` para 3 | yes, "He did not go over to the other side." | Petschenig lines 2131, 2183-2187 |
| B6 | room-for-dissent, `positions[1]` | yes, as worded | Petschenig lines 2151, 2183-2187 |
| B7 | room-for-dissent, `text` para 4 and passio-isaac locus | yes, text and locus; locus range now 1626-1727 | monumenta lines 1630-1656, 1690-1727 |
| N1 | becoming-one-of-us, migne locus | yes, "acts 153-154" | pl11 lines 121373-121386 ("153" ends at 121373, "154." at 121375, "mei lcrrore succubucrunl omnes" at 121383) |
| N2 | becoming-one-of-us, duplicate On Baptism entry | yes, merged into one entry; Book V locus stays for the lead | field scan: no duplicate source_id in any of the nine |
| N3 | becoming-one-of-us, `positions[4]` | yes, "and of how a town was held" | pl11 lines 121383-121384 |
| N4 | forgiving-a-man-and-trusting-a-hand, `tensions[0]` | yes, "a pastoral saying of ours" | wording only |
| N5 | hypocrites-and-those-who-left, `text` para 2 | yes, as worded | wording only |
| N6 | room-for-dissent, `text` para 2 | yes, "the bishops at Cirta, among them our first leaders" | Optatus I.14, optatus file line 183 |
| Day-date note | how-we-read-and-heard, passio-donati locus ("twelfth of March") | not owed (not counted in round 1; lead's) | monumenta line 229 |
| Dates to restore | all nine | none listed; none owed | `git diff bf700a7e 5e6a07e4`: no year or span lost from a spoken field; "411", "half a century", "early in the third century" stand |
| Part 3, line 138 | room-for-dissent, "did not recant" (lines 78, 100) | yes, gone from both | Petschenig 2183-2187 |
| Part 15, line 165 | room-for-dissent, "did not recant" | yes | as above |
| Part 12, line 101 | room-for-dissent, dream given to "his companion" | yes, now "His companion Isaac had dreamed, before his own end" | monumenta lines 1630-1727 |
| Part 19, line 97 | how-we-read-and-heard, pun "through Mabillon" | yes, no such wording in any field (grep "Mabillon", "pun", "catholica": none) | record read whole |

Note 1 (B3). The fixer wrote "Our bishop wrote to rebuke him. He warned him not to dare preach that the church is spread through the whole world. A council of ours is reported to have condemned him." Petschenig lines 2183-2187: "et Parmenianus quidem primo eum per epistulam uelut corrigendum putauit; postea uero etiam concilio eorum perhibent esse damnatum. epistulae itaque Parmeniani quam scripsit ad Tychonium reprehendens eum, quod ecclesiam praedicaret toto orbe diffusam, et ammonens ne facere auderet". This is matter 2's shape word for word, and it rests on Parmenian's own act, which the source record licenses. It is better than the reviewer's "preach a thing".

## New or changed sentences this round, checked

- becoming-one-of-us `text`: "Our council at Bagai condemned a breakaway party in fierce language, as shipwrecked bodies that cannot find burial. Later we took two of the condemned bishops back into office without baptizing or ordaining either one again." The image stands in the sentence Augustine quotes, npnf104 line 15512-15513 ("Seeing that the shipwrecked members of certain men ... they fail to find so much as burial"). "Later we took" fits matter 8. "Not ordained again" is a fact the texts bear (npnf104 line 10826-10840, "are certainly not ordained again"; Felicianus "a recognized member of their own body"); it is not told as our rule.
- becoming-one-of-us `positions[5]` and `tensions[5]`: "later we took two of its bishops back"; "for taking those two back". Same passages. Sound.
- forgiving-a-man-and-trusting-a-hand `text` para 4 and `positions[2]`: "Our own council at Bagai condemned two bishops in violent words. Later we took them back"; "We restored two bishops a council of ours had condemned". npnf104 line 15514 has Felicianus and Praetextatus drawn back "out of the multitude of bodies lying unburied on the shore", the bodies of the sentence. Matter 8 shape. The On Baptism locus label changed in kind only.
- hypocrites-and-those-who-left `use_note.means`: "Macrobius's letter". Matter 3. Monumenta line 1930 ("beatissimi martyris Macrobi").
- not-a-death-wish `text`: "he told the brothers he was shown a cup, a crown and a palm". Monumenta lines 1105-1108 ("In gaudium praesentium fratrum fideli sermone patefecit. Videbam, inquit, tria haec mihi munera ... poculum ... coronam ... palmam"). Inside the locus range 1040-1121. It reports his vision as his own telling (OG-42, matter 16). No verdict, comfort, crisis wording or new framing was added to this suicide-question record.
- room-for-dissent `text` para 4: "His companion Isaac had dreamed, before his own end, that he fought the emperor himself and was crowned by a bright youth. A third told of being shown a cup, a crown and a palm". Monumenta lines 1630-1634 (the vision shows beforehand what he would suffer), 1679-1680 ("ipsum quoque imperatorem respexit subito venientem"), 1690-1692 ("Juvenis mirae claritudinis visus est triumphare, et coronam ... capiti ejus imponere"), 1726-1727 ("iteravit postmodum faciendo quod viderat"). Matter 3 shape. Marculus line as above.
- Line ranges changed this round: room-for-dissent 1462-1474 and 1626-1727 (cup at 1464-1473, "pridie" at 1465; dream 1630-1727): right. becoming-one-of-us 121373-121386: right.
- No new `sources` entry was added. No license line changed. No "modern", scholar's name, year after 439 or archivist word ("our record", "survives", "evidence") appears in any spoken field written or changed this round.

## Matters several records tell (all nine, spoken fields)

- 2, Tyconius: becoming, how-we-read, hypocrites, room-for-dissent now hold the shape. "did not recant", "would not stop", "kept saying" and "never received back" are gone (grep over the nine: none). Room-for-dissent's "never to preach it again" and how-we-read's "told him to stop preaching" are fair to "ammonens ne facere auderet" (Petschenig 2187).
- 3, Macrobius: hypocrites, not-a-death-wish, room-for-dissent use the name, "the day before", Isaac's dream before his end, the close urging readers to hurry (monumenta 1918-1920).
- 4, money: silver-and-the-goods-of-the-poor says "pieces of money" (optatus file line 6198).
- 8, Maximianists: becoming, forgiving, hypocrites say "later"; none says ordaining again was our rule.
- 11, Passio Donati: becoming has hands stretched out and eyes closed; how-we-read says the accounts were read at the yearly feast, not that this sermon was read every year.
- 14, Silvanus and Purpurius: hypocrites and silver tell the charge and the hushing letters; neither contradicts the shape.
- 15, "dominant church": not told in silver.
- 16, Marculus: becoming, not-a-death-wish and room-for-dissent tell the fast, the vision as his own report, and the cliff; nothing against lines 990, 1005, 1010-1011.
- 1, 5, 6, 7, 9, 10, 12, 13, 17, 18, 19: not touched in a spoken field of this set, or touched in the shape (older-than-the-schism and scripture-and-the-african-fathers tell no matter).
- 20, limits: spoken limits are in the voice's own words throughout.

## For the project lead

- `divergence_note` fields still say things the spoken fields no longer say: becoming-one-of-us "No liturgical text of ours survives"; forgiving-a-man-and-trusting-a-hand "nothing whatever survives from us"; how-we-read-and-heard "The annual reading at the grave is Documented" and "a seventeenth-century editor's note"; hypocrites-and-those-who-left "no woman among us left a text"; older-than-the-schism, scripture-and-the-african-fathers and silver-and-the-goods-of-the-poor carry "survives". Locus labels with "surviving": forgiving (`don.core.donatism` locus), how-we-read (`don.core.donatism` locus). Matter 20, in fields left by rule.
- hypocrites-and-those-who-left: `text` says the Maximianist party "was suppressed with soldiers", while `not_for[3]` bars "a claim about ... the troops ... used on the Maximianists". The fixer noted this and left it. The line rests on Answer to Petilian I.10.11 (npnf104 line 15514, "Optatus Gildonianus advancing with a military force"), which this record does not cite. The sentence predates this pass.
- becoming-one-of-us: the merged On Baptism entry still carries the Book V, ch. 5, s. 6 locus, outside that record's Book I scope (round 1 N2, lead's).
- hypocrites-and-those-who-left voices Augustine's count of "three hundred and ten" as ours (round 1, lead's; matter 8 uses the same number).
- forgiving-a-man-and-trusting-a-hand: Letter 185, section 17 as a possible widening (B1).

## What was searched

- `git diff 3fa0df13 5e6a07e4` and `git diff bf700a7e 5e6a07e4` for all nine records; each record read whole after the fixes; each notes file's "Round 1 review fixes" section.
- `grep -n <id>` over every round 1 review part for the nine ids (hits in parts 3, 12, 15 and 19).
- Lines printed: Petschenig 2125-2190; monumenta 228-250, 538-546, 1085-1130, 1455-1480, 1620-1730; npnf104 10824-10842 and 15512-15516; pl11 121368-121388; optatus file 6196-6200 and "four hundred" hits (6198, 6552, 6572, 6776, 6800).
- Greps over the nine records: "did not recant", "would not stop", "kept saying", "never received back", "night before", "pieces of silver", "only through Optatus", "dominant church", "three times", "bishop Macrobius", "surviv", "our record", "has come down", "evidence", "Mabillon", "pun", "catholica". Duplicate `source_id` and license-line count per record. Removed and added years per record, `bf700a7e..5e6a07e4`.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
