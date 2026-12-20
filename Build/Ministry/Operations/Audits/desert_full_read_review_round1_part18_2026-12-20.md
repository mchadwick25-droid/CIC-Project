# Desert full-read fix pass: independent review, round 1, part 18

Reviewer: independent Opus review, round 1

Date: 2026-12-20. Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 6 non-blocking findings; 0 dates to restore; 9 changed records, 2 unchanged records read)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| desert.quote.the-heart-is-a-deep-gulf | 2 (lens note sentence removed; not_for 3) | Pass |
| desert.quote.the-ladder-from-faith-to-love | 1 (modern_rendering verb) | Pass |
| desert.quote.the-main-share-is-not-our-works | 2 (lens note sentence 2; not_for 2) | Pass, non-blocking finding 3 |
| desert.quote.the-noonday-demon | 1 (means) | Pass |
| desert.quote.the-nous-beholds-its-own-radiance | 3 (lens note sentences 2-3; not_for 1) | Pass, non-blocking finding 2 |
| desert.quote.the-soul-becomes-all-eye | 2 (lens note sentence 3; not_for 4) | Pass |
| desert.quote.the-word-took-a-human-body | 3 (lens note; not_for 1; sources locus) | Pass, non-blocking finding 1 |
| desert.quote.they-have-taken-away-my-god | 1 (not_for 2) | Pass, non-blocking finding 5 |
| desert.quote.three-hundred-acres-to-the-villagers | 3 (lens note sentences 2-3; not_for 2 removed; divergence_note added to) | Pass, non-blocking finding 4 |

In all nine, the diff leaves `text`, `speaker_or_author` and `license` untouched. `use_note.status` is now provisional. The body is empty. `use_note.means` is one sentence. `not_for` has four lines or fewer. No confidence mark was raised, and no AD year or span was changed.

## Findings

1. NON-BLOCKING. desert.quote.the-word-took-a-human-body, `modern_lens_note`, sentence 2: "In this argument it is the purpose for which the Word took a human body." Source: cic/texts/npnf204_athanasius-select-works-letters.xml, lines 33023-33026: "He took a human body for the salvation and well-being of man, that having shared in human birth He might make man partake in the divine and spiritual nature". The text gives two purposes: "for the salvation and well-being of man" and "that ... He might make man partake". "The purpose" makes the second one the only purpose. The fixer removed the old wording ("the reason the Incarnation happened at all") for this same fault, but "the purpose" still points that way. Fix: "In this argument it is one purpose for which the Word took a human body."

2. NON-BLOCKING. desert.quote.the-nous-beholds-its-own-radiance, `modern_lens_note`, sentence 3: "Dreams as a sign of the soul's health come back in ch. 56." Source: cic/texts/evagrius_praktikos_dysinger.txt, line 401 (ch. [56]): "We shall recognise the signs of passionlessness through our [tempting-] thoughts (logismoi) during the day and through our dreams at night And passionlessness is what we shall call the soul's health". The content is supported. But ch. 56 comes before ch. 64 (line 443), so "come back" gets the order wrong. The old words "recurs at ch. 56" had the same slip. Fix: "Dreams as a sign of the soul's health also appear in ch. 56."

3. NON-BLOCKING. desert.quote.the-main-share-is-not-our-works, `modern_lens_note`, sentence 2: "It leaves a part to us, and the same sentence names that part: when we do not always resist, everything is granted to us by God." Source: cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 38591-38594: "But that, when we do not always resist or remain persistently unwilling, everything is granted to us by God, and that the main share in our salvation is to be ascribed not to the merit of our own works but to heavenly grace". The reading is fair. But the words after the colon quote the whole clause, so "everything is granted to us by God" seems to be the part left to us. Our part is only that we do not always resist. Fix: "It leaves a part to us. The same sentence names that part: that we do not always resist or stay unwilling."

4. NON-BLOCKING. desert.quote.three-hundred-acres-to-the-villagers, `use_note.not_for`, removed line: "a pure gift, when one reading of the text makes it a transaction for tax immunity". Source: npnf204, lines 31252-31255, endnote 992: "Or, perhaps, ‘in order that they (the villagers) might have no occasion to trouble himself and his sister,’ i.e. on condition of future immunity from taxes, &c. (so Neander)." The removal is warranted under the pass rules. The reading comes only from the translator's endnote and a modern scholar, and the Vita's own word is "gave" (line 31247). The fixer added the reading to the unvoiced `divergence_note`, so nothing is lost or misleading. But the voice no longer has a guard against presenting the gift as settled beyond the edition's own doubt. See "For the project lead".

5. NON-BLOCKING (consistency inside the record; the pass may not fix it). desert.quote.they-have-taken-away-my-god, `speaker_or_author` (a spoken participant label under engine/m1/spoken_fields.py, the "quote" entry): "Abbot Sarapion of Scete, as Cassian records him - a different named elder from the Abbot Serapion of Conference V (the eight-principal-faults teaching); the surviving text marks the two with different spellings". The fixer's new `not_for` line 2 says "the same man as the Abbot Serapion of Conference V, which Cassian does not say". That guard is correct. npnf211 lines 36013 ("one named Sarapion") and 30105-30106 ("a man named Serapion") show only the translator's spellings. The editor's endnote at lines 30106-30120 leaves the identity questions open ("It is however, doubtful whether this Serapion of Arsinöe is the person"). The speaker label still says "a different named elder" and uses the record-talk word "surviving". Quote records may not change `speaker_or_author`, so this goes to the project lead. Proposed label if he allows a change: "Abbot Sarapion of Scete, as Cassian records him".

6. NON-BLOCKING (unchanged record, unvoiced fields; from the second read). desert.quote.three-kinds-of-monks, `modern_lens_note`: "the word is a slur and he means it as one". The same idea is in `not_for` line 3: "Sarabaites as a fair description rather than a slur". Source: npnf211, lines 42626-42629: "there arose the race of Sarabaites, who owing to the fact that they have broken away from the congregations of the Cœnobites and each look after their own affairs, are rightly named in the Egyptian language Sarabaites". Cassian gives the name as an apt Egyptian name for those who broke away. It is his account of them that is contemptuous (line 42613: "that disgusting and unfaithful kind of monks"), not the word itself. Fix: "Cassian uses the name with contempt and means it that way." In the guard: "Sarabaites as a fair description rather than Cassian's hostile account." The same record's body (unchanged, unvoiced) also makes untrue claims about the record. It says "two colons are rendered as semicolons", but the `text` field keeps both colons. It says the ligature is rendered "oe", but `text` has "Cœnobites". And it says the build's three strands, including the semi-anchoritic Strand C, come "from here", but the passage names cenobites, anchorites and Sarabaites. The fixer's notes flag the colons. The body should be cleared or corrected when the record is next touched.

No other faults. I checked each changed sentence against its passage:
- the-heart-is-a-deep-gulf, not_for 3. Praktikos ch. [50], line 378: "he should observe his [tempting-]thoughts and note [down] their intensification and diminution". Supported. The removed sentence about the file's scan repair was build talk, not a claim about the homily.
- the-ladder-from-faith-to-love, modern_rendering. Line 160: "And [this fear] in turn [is strengthened] by continence". The new verb is exact.
- the-main-share-is-not-our-works, not_for 2. The old line ("which the Conference does not address") was a false limit. Line 38593 ("not to the merit of our own works") and line 38290 (the centurion's faith) show it. The new line is fair. The Prosper claim was rightly held. The editor's list of the twelve propositions ends "(12) ... c. xvii." (lines 15884-15890), so this ch. XVIII sentence is not among them. "Semi-Pelagianism" is the editor's heading note (line 37479).
- the-noonday-demon, means. Line 217: "at about the fourth hour (10 am) of the morning, encircling his soul until about the eighth hour (2 pm)". "To the eighth" is exact. The old "mid-afternoon" was off.
- the-nous-beholds-its-own-radiance. The removed purpose clause ("because the state is easy to claim and hard to have") has no passage. I read chs. 56-67 (lines 401-460) and searched the file for "claim", "proof" and "deceiv". Nothing gives a reason for the signs. The removal is warranted.
- the-soul-becomes-all-eye. Macarius lines 1524-1526: "the soul, that was to receive her Lord, and to become a throne of glory for Him". The new "as the homily itself names her" is supported. The Greek-grammar claim has no vendored support, and the fixer was right to hold it.
- the-word-took-a-human-body, locus. Section 74 begins at line 33013: "these were men who were deemed wise among the Greeks, and they asked him a reason for our faith in Christ. But when they attempted to dispute concerning the preaching of the divine Cross and meant to mock". The new locus is exact. "The outer mountain" belongs to sections 72-73 (lines 32985, 32996) and the editor's division title for 72-79. The fixer was right to remove it from a section 74 locus. not_for 1 is fair. The removed "exchange formula" and de Incarnatione 54.3 rest only on endnote 1121 (line 33026). No source record in this world covers On the Incarnation or 2 Peter (I searched `records/desert/source/` for "incarnation" and "de Incar"), so this is not over-removal.
- they-have-taken-away-my-god, not_for 2. See finding 5. The new line is supported.
- three-hundred-acres-to-the-villagers, lens note. Lines 31246-31251 ("gave the possessions of his forefathers to the villagers—they were three hundred acres, productive and very fair") and line 31229 ("brought up in moderate affluence") support "giving away his family's working estate". Removing "the founding act" removes a ranking, which is right.

Consistency: the Macarian records (heart, all-eye) and the Evagrian records (nous, ladder, noonday) now keep the two teachings apart without an added "sits against" link. The heart record's "thoughts that a monk observes and notes" and the all-eye record's "the same teaching as Evagrius's nous beholding its own radiance" agree. No record in the set tells the eight thoughts, the Syriac collection's arrangement, discretion, the martyrdom link, Pachomian numbers, Kellia, the Melitians, Origen's condemnation or women in Palladius. The Macarian divergence notes keep the Messalian link ("drawn on by the condemned Messalian current") only in the unvoiced `divergence_note`, which fits the held decision. OG-60 is respected: the-word keeps Antony as speaker, and the acres record keeps Athanasius.

## Dates to restore

None. No `use_note.years` value or span in any spoken field changed in the nine diffs.

## Rulings on the fixers' unsettled items

- the-heart-is-a-deep-gulf, years 380-430: policy (dates). Left for the project lead.
- the-ladder-from-faith-to-love, years 385-399: policy (dates).
- the-main-share-is-not-our-works, years 385-429: policy (dates).
- the-noonday-demon, years 385-399: policy (dates).
- the-noonday-demon, lens note's last sentence ("desert.term.penthos and the safety layer's own ground come first"). This is guidance, not a claim about the text, so it is not a source fault. Whether it may stay in that field is a policy question. See "For the project lead".
- the-nous-beholds-its-own-radiance, years 385-399: policy (dates).
- the-soul-becomes-all-eye, years 380-430: policy (dates).
- the-word-took-a-human-body, years 313-356: policy (dates).
- the-word-took-a-human-body, a possible source record for On the Incarnation (in npnf204). This is policy. It would let a later pass tell the 2 Peter and de Incarnatione echo as the work's own words.
- they-have-taken-away-my-god, years 399-399: policy (dates; the year rests on the editor's endnote at line 35967).
- they-have-taken-away-my-god, `speaker_or_author` wording. Ruled: the record-talk word "surviving" is a fault. "A different named elder" is fair only as a remark on the translator's spelling, and as an identity claim it is unsupported. Minimal true wording: "Abbot Sarapion of Scete, as Cassian records him". The field may not change in this pass (finding 5).
- they-have-taken-away-my-god, body emptied whole. Not a spoken matter. Fine.
- three-hundred-acres-to-the-villagers, years 269-275: policy (dates; the Vita gives only "about eighteen or twenty", line 31236).
- three-hundred-acres-to-the-villagers, where the editor's tax reading should live. Policy (finding 4).

## Second read of unchanged records

Only two unchanged records were assigned, so I read both: desert.quote.the-kingdom-is-apatheia and desert.quote.three-kinds-of-monks.

- desert.quote.the-kingdom-is-apatheia. `text` matches lines 174-177 (chs. [2] and [3]) with an ellipsis at the chapter break. modern_rendering is faithful. The lens note's "states of a soul, described in the present" and "not a place or a future reward" are fair, since both chapters define the Kingdoms as apatheia and knowledge. `means` and the three `not_for` lines are supported. The body (unchanged, unvoiced) ranks Evagrius as "the most systematic interior psychology this world produced". That is unvoiced, but see "For the build thread". No spoken fault.
- desert.quote.three-kinds-of-monks. `text` matches npnf211 lines 42461-42470, leaving out the editor's cross-reference. modern_rendering is faithful. `means` is supported. The divergence note's "an anchorite recommending anchoritism" stands on line 42371 ("Abbot Piamun, the senior of all the anchorites") and line 42469 ("in this order we also hope to gain a place"). The lens note's contested training-first claim stands on Cassian's own ch. VI (line 42565, Paul went to the desert "by reason of necessity") and on Vita Antonii section 3. One non-blocking fault (finding 6), plus untrue statements in the body.

## For the project lead

- Spoken-field scope for quote records. engine/m1/spoken_fields.py lists `modern_rendering`, `text`, `speaker_or_author` and `sources` for quotes, plus the shared `use_note.means`. It does not list `modern_lens_note` or `use_note.not_for`. The fixers treated `modern_lens_note` as spoken (heart: "process talk in a spoken field"). If it is spoken, three unchanged lens notes in this set need a look. The ladder record names the translator ("Dysinger's bracket"). The noonday record names a record id and "the safety layer". Several begin "A modern reader". If it is not spoken, the voice's guards and lens notes are free of the record-talk rule.
- Whether an edition's second reading that rests only on a modern editor (the Neander tax reading, finding 4) may stand as a guard in `not_for`, if it is not voiced as the ancient author's word.
- Whether `speaker_or_author` of desert.quote.they-have-taken-away-my-god may be corrected (finding 5).
- Whether to add a source record for Athanasius, On the Incarnation (in npnf204).
- The dates listed under the rulings.

## For the build thread: same fault elsewhere

- The shared Evagrius `divergence_note` in desert.quote.the-ladder-from-faith-to-love, the-noonday-demon, the-nous-beholds-its-own-radiance and the-kingdom-is-apatheia says "his system is the most systematic thing this world produced and the least representative of it". That is a ranking in an unvoiced field. Conference XIV (Abbot Nesteros) is also systematic, so "the most systematic" is open to the same objection the build thread raised against "the only systematic account". It also says the works "were condemned in 553", a year past the window, but in an unvoiced field. Not a spoken fault. Noted for consistency.
- The Macarian `divergence_note` (heart, all-eye) names "the Internet Archive catalogs the volume under Pseudo-Macarius". That is record-talk in an unvoiced field.
- The fixers' notes name no other record outside the set with the same fault.

## What was searched

- The git diff from base to HEAD for each of the nine changed records. Each record was read whole in the working tree, and each fixer's notes file was read in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/desert/.
- cic/texts/macarius_fifty-spiritual-homilies_mason1921.txt, lines 1505-1540, 5185-5191 and 6318-6328.
- cic/texts/evagrius_praktikos_dysinger.txt, lines 155-162, 172-178, 214-218, 374-380, 399-402, 435-445 and 495-498. I also searched the file for "claim" and "deceiv".
- cic/texts/npnf204_athanasius-select-works-letters.xml, lines 31225-31258, 32980-33030 and 33050-33055.
- cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 15780-15892, 30088-30122, 35994-36001, 36005-36055, 37476-37482, 38284-38292, 38584-38596, 42400-42472, 42560-42568, 42610-42632 and 42658-42666. I also searched the file for "Prosper", "Sarapion", "Sarabaites" and "senior of all".
- records/desert/source/, searched for "incarnation", "de Incar" and "npnf204".
- engine/m1/spoken_fields.py, for which quote fields are spoken.
- /home/claude/work/p2/WORLD_desert.md, for OG-42, OG-51, OG-58, OG-60 and the record-talk ruling. None of the nine changed records touches OG-42, OG-51 or OG-58.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
