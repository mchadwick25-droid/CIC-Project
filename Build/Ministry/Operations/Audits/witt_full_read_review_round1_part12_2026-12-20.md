# Witt full-read review, round 1, part 12 (gravity records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-witt`, HEAD `7cca0c00df0539b6450ec254e977fdf3efa2886a`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 7 non-blocking, 0 dates to restore, 6 changed records read, 0 unchanged records assigned)

| Record | Sentences changed (fields) | Result |
|---|---|---|
| witt.gravity.must-and-free | 5 description sentences; sources locus; status | Pass, 1 non-blocking (finding 1) |
| witt.gravity.promise-and-sign | 4 description passages; 2 sources loci; status | Pass, 1 non-blocking (finding 2) |
| witt.gravity.terrified-and-comforted-conscience | 4 description passages; 3 sources entries; status | Pass, 1 non-blocking (finding 7) |
| witt.gravity.the-word | 5 description passages; 1 not_for line; 3 sources entries; status | Pass, 2 non-blocking (findings 5, 6) |
| witt.gravity.two-governments | 11 description passages; 1 manifestation; 5 sources entries; status | Pass, 2 non-blocking (findings 3, 4) |
| witt.gravity.vows-chastity-and-marriage | 4 description passages (2 removals); 3 sources entries; status | Pass, no finding |

Front matter, all six: no confidence mark changed (no `confidence` lines in the diff); `use_note.status` is `provisional`; the body after the closing `---` is empty (0 bytes in each); `use_note.means` is one sentence; `not_for` has at most four lines (two-governments has four). A search of every spoken field (from `name:` to the end of front matter) for "source(s)", "record(s)", "survives", "reach us", "evidence", "attested", "documented", "preserved", "modern" and "scholar" found no hit.

## Findings

1. NON-BLOCKING. witt.gravity.must-and-free, description: "Karlstadt and Gabriel pushed reform fast while the founder was away." Karlstadt is supported by the founder's letter, cic/texts/luther_letters-of-martin-luther_currie1908.txt lines 7188-7189: "We cannot all be so learned as Carlstadt, therefore we must give in to the weak", and line 7206: "no matter how many Carlstadts approve of it." Gabriel is named only once in the cited sermon passage, and not for pace: cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt lines 14996-14998: "I followed the example of the crowd, according to the preaching of the provost or Dr. Carlstadt, or Gabriel, or Michael." That passage is about priests and nuns who married standing on a clear text, not about going too fast. The letter that best supports the sentence is also not in the record's `sources` (the fixer's notes cite it). Fix: "Karlstadt pushed reform fast while the founder was away, and many followed the preaching of Carlstadt or Gabriel." Add a `witt.source.luther-letters-currie` locus: "Currie 7186-7206: letter to the Wittenbergers, 'We cannot all be so learned as Carlstadt'".

2. NON-BLOCKING. witt.gravity.promise-and-sign, description: "The household catechism gives its last two parts to Baptism and the Supper, and none come to the Supper unless they are first examined." The first clause is right: cic/texts/luther_large-catechism_bente-dau1921.txt line 3760 "Part Fourth." / 3762 "OF BAPTISM." and lines 4031-4033 "[Part Fifth.] OF THE SACRAMENT OF THE ALTAR." The second clause comes from the Confession, not the catechism: cic/texts/melanchthon_augsburg-confession_anon-pg275.txt lines 796-797: "For none are admitted except they be first examined." The Large Catechism's own word on coming to the Supper is that "no one should by any means be coerced or compelled" (LC 4250-4251). Joined in one sentence, the rule reads as the catechism's. Fix: "The household catechism gives its last two parts to Baptism and the Supper. The Confession says that none are admitted to the Supper unless they are first examined."

3. NON-BLOCKING. witt.gravity.two-governments, description: "The founder says the mass should have been changed only after earnest prayer and with 'the aid of the authorities.'" The sermon speaks of abolishing, not changing, and gives no "only": v2 14757-14766: "all those have erred who have consented and helped to abolish the mass--in itself a good undertaking, but not accomplished in an orderly way ... If, beforehand, you had called upon God in earnest prayer, and had obtained the aid of the authorities, one could be certain that it had come from God." The same moment is told more closely in witt.gravity.promise-and-sign ("The founder answered that this needed earnest prayer first, and 'the aid of the authorities.'"). Fix, matching both records: "The founder says that if the mass had been abolished after earnest prayer and with 'the aid of the authorities,' one could be certain it came from God."

4. NON-BLOCKING. witt.gravity.two-governments, description: "It is shown from 1520 to 1531 at the level of Empire and court, and in the household teaching of the Large Catechism. Two later moments bear on it, 1525 and 1555." 1525 falls inside the 1520 to 1531 span the sentence before gives, so "later" misleads for 1525. Fix: "Two moments bear on it, 1525 and, after this span, 1555."

5. NON-BLOCKING. witt.gravity.the-word, description: "Voices from outside the founders take it up too. Karsthans's fictional peasant demands ... The peasants' Twelve Articles of 1525 ask for ... And the founder tells Wittenberg's own congregation that it has 'the pure Word of God' (v2 14744-14745)." Each quotation checks (v4 9958-9960: "The pastor thus chosen should preach to us the Holy Gospel purely and clearly"; v2 14744-14745: "I am sure that you have the pure Word of God"), but the last sentence puts the founder among the voices "from outside the founders." Fix: "Voices from outside the founders take it up too. ... The founder, for his part, tells Wittenberg's own congregation that it has 'the pure Word of God.'"

6. NON-BLOCKING (not changed in this pass; flagged as a consistency check). witt.gravity.the-word, description: "It lasts from 1517 to 1531 and on into the prefaces of 1539 and 1543." The vendored prefaces carry other years: cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt line 250: "SELECTIONS FROM LUTHER'S PREFACES TO HIS WORKS 1539 and 1545", and line 351: "EDITION OF 1545". Both are editor's headings, so under the dates rule the year stays; but the record's "1543" matches no preface heading in the vendored file. The fixer traces it to the print-history record's "Luther's 1543 complaint about corrupted reprints", which is not a preface in this volume. Fix for the lead to approve: "the prefaces of 1539 and 1545", or name what the 1543 text is.

7. NON-BLOCKING, pending the lead's policy ruling. witt.gravity.terrified-and-comforted-conscience, description: "The Apology says 'terrified' 29 times." The count is right only for one English translation: `grep -o -i "terrified"` on cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt gives 29. The Apology was written in Latin and German; the sentence makes a translation's word count the Apology's own. As spoken it is a stretch (an unsupported specific). The sentence before it ("it runs through the Confession and the Apology") is supported: AC 552 "that conflict of the terrified conscience" and AC 583 "consoles and encourages the terrified mind". Fix: "The Apology speaks of terrified consciences again and again."

## Dates to restore

None. All six notes list the AD years and spans that rest on standard dating and leave them as they were. In the diffs, the only dates that are gone go with sentences removed for other reasons: "before thinning out by the 1540s" (terrified-and-comforted-conscience; a false limit against Table Talk lines 2762-2766) and the repeated "legal settlement of 1555" in two-governments' last paragraph (1555 still stands earlier in the same field). Neither was removed for its dating.

## Rulings on the fixers' unsettled items

- witt.gravity.must-and-free, "Wittenberg in March 1522", "1529", "1520 to 1530": dates policy. Goes to the lead; left as is, correctly.
- witt.gravity.promise-and-sign, "1519 to 1531", "1520", "1522", "1530", "1526": dates policy. Goes to the lead.
- witt.gravity.terrified-and-comforted-conscience, "the 1524 hymn": dates policy (Bacon's melody note, cic/texts/luther_hymns_bacon-allen.txt line 1264, "FIRST MELODY, _Wittenberg,_ 1524"). Goes to the lead.
- witt.gravity.terrified-and-comforted-conscience, the count of 29: ruled a stretch as spoken (finding 7). Whether a translation's word count may be voiced at all goes to the lead.
- witt.gravity.the-word, Karsthans ("the divine truth in our language", and the manifestation line): fair. The words are the 1521 pamphlet's, not the editor's. The editor quotes the pamphlet and says it is a dialogue: cic/texts/luther_works-v3-selected_various1930.txt lines 10554-10557: "In the dialogue for the people, Karsthans, the peasant, is made to say, 'Dear Luther, write the divine truth in our language, in German, that we simple laymen also may read it.'" The quoted span matches exactly, and the record labels the speaker a fictional peasant. Whether an in-window pamphlet known only through an editor's quotation may be voiced goes to the lead.
- witt.gravity.the-word, "the prefaces of 1539 and 1543": see finding 6. The other years are dates policy.
- witt.gravity.two-governments, "1520 to 1531", "1521-22", "1523", "1525", "1530", "1555": dates policy. Goes to the lead.
- witt.gravity.vows-chastity-and-marriage, years 1520 to 1546: dates policy. The citation of the general introduction for the absence of On Monastic Vows is not voiced; policy, goes to the lead.

## Held claims checked

- must-and-free, "under the Edict and the imperial force" as the setting of the 1522 pace: no passage found. The one Wartburg letter that names the Edict (Currie 6171-6230, "a terrible Edict") concerns 1521, not the pace of 1522. Removal warranted.
- promise-and-sign, "meaning the territorial princes": the sermon names only the Council that called him (v2 14776-14778, "I was regularly called by the Council to preach in this place"). Removal warranted.
- two-governments, "territorial rather than empire-wide" as an effect of this teaching: the Peace of Augsburg extract has a source record (witt.source.peace-of-augsburg-1555, Kidd file), but no passage links that settlement to the teaching. Removal warranted. "semi-autonomous" and "the only setting in which": replaced from AC 66-69 ("the undersigned Elector and Princes ... called to the aforesaid Diet the same as the other Electors, Princes, and Estates, in obedient compliance with the Imperial mandate"). Warranted.
- vows-chastity-and-marriage, the Teutonic Order made a secular state or hereditary duchy: found only in editors' words (v3 20761-20789; Currie headings such as line 21723 "To Herzog Albrecht of Prussia"; Currie 9336-9337 is an editor's summary on Prussia). Removal warranted.
- vows-chastity-and-marriage, "the world's martyrs were monks" narrowed to "the martyrs it sang of were monks": warranted. The Brussels song supports monks (Bacon 1789: "Their monkish garb from them they take"). Friar Henry stands as a friar only in "The Burning of Friar Henry" (cic/texts/luther_works-v4-selected_various1931.txt line 8527 and after), which has no source record in this world. The letter that has one calls him "the Bremen evangelist" (Currie 9359-9361). Leonhard Kaiser appears only in the Latin de Wette letters (line 6215), with no source record here. So no over-removal.

## Consistency

- The "aid of the authorities" moment is told in promise-and-sign and two-governments in slightly different words. Finding 3 brings them into line.
- Karlstadt's pace: must-and-free ("Karlstadt and Gabriel pushed reform fast") and the-word ("set against Karlstadt's pace") agree.
- Restraint of the Word: the-word ("keeping its right to be preached but not the power to enforce it") and two-governments ("The Word holds only the right to be preached, not the power to enforce") agree. Both stand on v2 14864-14865: "We have the jus verbi, but not the executio."
- Martyr accounts: in this set only vows-chastity-and-marriage speaks of martyrs, and only of those "it sang of." No conflict inside the set.
- Women's words: vows-chastity-and-marriage `not_for` "women's own views on marriage, which we do not hold" is true. Katharina's question (Table Talk 3146-3148) is about prayer, and the Eisleben matron's words (Table Talk 2831-2845) are about faith in a time of want. Neither is about marriage.
- Marburg, the Confutation's text, "a father is a priest in his own house" and the visitation letters do not come up in this set.

## Second read of unchanged records

None was assigned: /home/claude/work/p2/assign/witt_R12_unchanged.txt is empty.

## For the build thread: same fault elsewhere

- witt.force.territorial-princely-force, manifestations line 90: "abolishing the mass rightly would have required 'the aid of the authorities' (v2 14764-14765)". This is the same paraphrase the fixer replaced in two-governments as a misquotation. Only "the aid of the authorities" is in quotation marks, and those words match. The paraphrase still makes it a requirement, where the text gives a condition for certainty (v2 14763-14766).
- witt.force.imperial-frame, name and description lines 49 and 54: "an empire of semi-autonomous princes". The two-governments fixer held "semi-autonomous" as resting on no vendored passage.
- witt.force.internal-radical-force (name, line 64: "Karlstadt and Zwilling's pace"; description, line 68: "while the founder was away at the Wartburg"), witt.story.return-and-the-eight-sermons and witt.force.imperial-force-ongoing still voice "Zwilling" and "the Wartburg". The must-and-free fixer removed both as resting only on the editor. This is a consistency gap, not a fault proved in those records.

## For the project lead

- Dates: every AD year and span in these six records that rests on editors' headings or standard chronology was left as it was, as listed above.
- Whether a translation's word count (the Apology's 29 "terrified") may be voiced (finding 7).
- Whether an in-window pamphlet known only through an editor's quotation (Karsthans) may be voiced.
- Place names and names that rest only on an editor (the Wartburg, "Zwilling"): the must-and-free fixer treated them like editor-only specifics and removed them, while other witt records keep them. This needs one rule across the world. The founder's own word for the place, "my Patmos", is in a vendored letter (Currie 6481, 6504: "in my Patmos. Martin Luther.").

## What was searched

- Brief and both assignment lists; the `git diff` of each of the six records between base and HEAD; each record whole in the working tree; each record's notes file.
- Passages opened and read: luther_works-v2-selected_jacobs-spaeth1916.txt 4588-4600, 14705-14800, 14985-15005; luther_works-v1-selected_jacobs-spaeth1915.txt 250-312, 1200-1216; luther_works-v3-selected_various1930.txt 655-664, 10545-10562; luther_works-v4-selected_various1931.txt 9895-9965 and its contents heading; luther_large-catechism_bente-dau1921.txt 1340-1356, 3755-3764, 4025-4036, 4236-4262; melanchthon_augsburg-confession_anon-pg275.txt 64-70, 409-429, 628-634, 711-716, 757-767, 785-800, 1302-1310, 1552-1570; luther_table-talk_bell1886.txt 2314-2317, 2758-2770, 2828-2845, 3140-3150; luther_hymns_bacon-allen.txt 147-151, 1258-1292, 1785-1792; luther_letters-of-martin-luther_currie1908.txt 7180-7210, 9325-9372, 20718-20728.
- Text searches: "terrified" in the Apology (29) and the Confession; "examin" in the Large Catechism; "Sacrament" and "visit" in the Small Catechism; "Wartburg", "Patmos" in the letters, Table Talk and v2; "Carlstadt" and "Gabriel" in the letters; "Prussia", "Teutonic", "Albrecht", "duchy" in the Table Talk, letters, v4 and v6; "Kaiser", "Keyser", "Leonhard" in all luther_*.txt; "Friar Henry", "Augustinian" in v4; "Eisleben", "matron", "Kate" and wife's words in the Table Talk; "1543", "1545" in v1.
- Source record map: every records/witt/source/*.md file checked for its vendored path.
- Same-fault search across records/witt for "the thing printed", "abolishing the mass rightly would have required", "meaning the territorial princes", "semi-autonomous", "world's martyrs were monks", "Zwilling", "Wartburg".
- Front matter gates: body length after front matter, record-talk words in spoken fields, and confidence lines in the diff, for all six records.
- Not checked: the German and Latin Weimar and de Wette files beyond the one Kaiser search; no record in this set cites them.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
