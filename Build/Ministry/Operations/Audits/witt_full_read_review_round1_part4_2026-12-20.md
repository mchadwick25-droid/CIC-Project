# Witt full-read fix pass: independent review, round 1, part 4 (force records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-witt`, HEAD `7cca0c00df0539b6450ec254e977fdf3efa2886a`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`. Read-only; this file is the only write.

VERDICT: REVISE (4 blocking, 8 non-blocking; 0 dates to restore)

## Records reviewed

| Record | Sentences changed (per notes) | Result |
|---|---|---|
| witt.force.papal-force-ongoing | 4 | Pass with non-blocking (finding 8) |
| witt.force.parishes-state-as-reported | 9 | REVISE (finding 1) |
| witt.force.popular-insurrectionary-force | 5 | Pass with non-blocking (finding 11) |
| witt.force.print-as-medium | 6 | Pass with non-blocking (finding 7) |
| witt.force.print-turned-inward | 1 | Pass |
| witt.force.reformed-rival-by-absence | 18 | REVISE (finding 2); non-blocking (finding 10) |
| witt.force.territorial-princely-force | 9 | REVISE (finding 4); non-blocking (findings 5, 6) |
| witt.force.the-turk | 1 | Pass with non-blocking (finding 9) |
| witt.force.transmission-at-the-windows-edge | 19 | REVISE (finding 3); non-blocking (finding 12) |
| witt.force.transmission-within-the-worlds-life | 2 | Pass |

Front matter, all ten: no confidence mark changed (diff shows no change to `confidence` marks, `status`, `register` or `voice`); the body after the closing `---` is empty in all ten; force records carry no `use_note`, so the use_note checks do not apply. No record-talk word ("source(s)", "record(s)", "survives", "evidence", "attested", "documented", "preserved", "library", "modern") remains in any `description`. One modern editor's name remains in a `manifestations` line (finding 4).

## Findings

1. **BLOCKING. witt.force.parishes-state-as-reported, `description`, new words:** "What our founder says of the parishes is his own rebuke and his own testimony. It does not show that our congregations were ignorant, cold, or negligent."
   The second sentence turns a build guard into a spoken denial, in our own voice, of what the founder says. `cic/texts/luther_large-catechism_bente-dau1921.txt` lines 50-51: "we see to our sorrow that many pastors and preachers are very negligent in this". `cic/texts/luther_table-talk_bell1886.txt` lines 3150-3151: "but we, indeed, are ice cold therein, and negligent." The record then quotes both passages. A participant hears the community say its founder's words do not show what his words plainly say. It also conflicts with witt.dw.cold-and-careless-among-us, whose `positions` hold only that the testimony "is not a report from any actual parish". The old guard ("No later record may cite this force ... as evidence") was a rule about use, not a claim about the parishes.
   Minimal fix: "What our founder says of the parishes is his own rebuke and his own testimony. It is not a count of each parish, and we do not use it to judge any one congregation."

2. **BLOCKING. witt.force.reformed-rival-by-absence, `description`, new words:** "We had agreed on nearly all points, he told her, except that the other side held that only the bread and wine are present in the sacrament."
   `cic/texts/luther_letters-of-martin-luther_currie1908.txt` lines 12748-12752: "we have agreed upon nearly all points, except that our opponents maintain that only the bread and wine are present in the sacrament, although admitting Christ's spiritual presence in the elements." The rewrite drops Luther's own qualifier. This record's subject is the rival's position, and the cut makes the other side deny any presence of Christ, which the founder's own report says they did not. The manifestation line ("except the bread and wine", Currie 12748-12752) carries the same cut.
   Minimal fix: "We had agreed on nearly all points, he told her. The other side held that only the bread and wine are present in the sacrament, though they granted that Christ is present in spirit."

3. **BLOCKING. witt.force.transmission-at-the-windows-edge, `description`, new words:** "Other later editors gathered our confessions and catechisms in one English book."
   "English" is an unsupported specific, and a vendored text says otherwise. `cic/texts/luther_small-catechism_smith1994.txt` lines 5-6: "Translated from the German text as printed in Concordia Triglotta (1921)"; lines 39-41: "Translation by Robert E. Smith From the German text, printed in: Triglot Concordia". The book holds the German text, and its own title, "Triglot Concordia" (`cic/texts/luther_large-catechism_bente-dau1921.txt` lines 34-35), names three tongues.
   Minimal fix: "Other later editors gathered our confessions and catechisms in one book."

4. **BLOCKING (gate). witt.force.territorial-princely-force, `manifestations[4]` (unchanged line in a changed record):** '"the Gospel hastens to Prussia" (v3 20802-20803, Luther as quoted by Lambert, editorial)'.
   "Lambert" is the volume's twentieth-century introducer: `cic/texts/luther_works-v3-selected_various1930.txt` line 7, "W. A. Lambert, C. J. Schindel (Translators/Introducers", and line 20863, "W. A. LAMBERT." A modern editor's name in an emic spoken field is a gate failure under this pass's rules. The quoted words themselves are right (v3 20802-20803, "the Gospel hastens to Prussia").
   Minimal fix: "(v3 20802-20803, Luther's letter as later editors quote it)".

5. **NON-BLOCKING. witt.force.territorial-princely-force, `description`, new words:** 'First, earnest prayer and "the aid of the authorities" would have made sure that a change came "from God" (v2 14764-14765).'
   `cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt` lines 14763-14765: "If, beforehand, you had called upon God in earnest prayer, and had obtained the aid of the authorities, one could be certain that it had come from God." The sermon speaks of being able to know where the change came from. "would have made sure that a change came" reads as making it come from God. The fixer rightly put the prayer back, but the verb still shifts the sense.
   Minimal fix: 'First, with earnest prayer and "the aid of the authorities," one could have been certain that the change had come "from God" (v2 14763-14765).'

6. **NON-BLOCKING. witt.force.territorial-princely-force, `description`, last sentence (unchanged, in a changed record):** 'as the "inspecting arm," which Luther's 1527 letters on the visitation show at work.'
   The quoted span "inspecting arm" matches no vendored file. I searched all 16 files that the witt source records name: 0 hits in each. It is build wording, the same class the fixer removed elsewhere ("the medium and the audience" in print-as-medium; "bull's year" in papal-force-ongoing). The description's first paragraph already says "an inspecting arm" without quotation marks.
   Minimal fix: drop the quotation marks: "as its inspecting arm, which Luther's 1527 letters on the visitation show at work."

7. **NON-BLOCKING. witt.force.print-as-medium, `description`, new words:** "Print carries the Word whose authority the world upholds, and it makes the catechism a book in the household (LC 87-89)."
   The cited passage says nothing of the household. `cic/texts/luther_large-catechism_bente-dau1921.txt` lines 85-88 concern pastors who "read through at one time, and then immediately know it, throw the book into a corner". The claim itself is fair. `cic/texts/luther_small-catechism_smith1994.txt` line 51 reads "The Simple Way a Father Should Present Them to His Household", and witt.source.luther-small-catechism is a source record in this world.
   Minimal fix: change the citation to the Small Catechism (line 51) and add witt.source.luther-small-catechism to `sources`, or drop the parenthesis.

8. **NON-BLOCKING. witt.force.papal-force-ongoing, `description`, changed words:** 'Inside this world, the name for this force changes with the kind of writing. ... and the confession, claiming agreement, speaks of "the Church of Rome as known from its writers" (AC 631-633).'
   The fixer marked the old wording as a stretch, and the added "claiming agreement" helps. But the sentence still lists the phrase as one of the "names for this force". `cic/texts/melanchthon_augsburg-confession_anon-pg275.txt` lines 631-633: "there is nothing that varies from the Scriptures, or from the Church Catholic, or from the Church of Rome as known from its writers." The phrase names the church the confession says it agrees with, not the force pressing on it.
   Minimal fix: end the list at the catechism, and add after it: 'The confession, by contrast, claims agreement with "the Church of Rome as known from its writers" (AC 631-633).'

9. **NON-BLOCKING. witt.force.the-turk, `description`, sentence after the change:** "A children's hymn of ours names the pope and the Turk together as the two arch-enemies of Christ and his Church. He also set a war on the Diet's agenda, ..."
   The new sentence is supported (`cic/texts/luther_hymns_bacon-allen.txt` lines 480-481: "A children's song, to be sung against the two arch-enemies of Christ and his Holy Church, the Pope and the Turks"; lines 4374-4375). But "He" in the next sentence once pointed back to "The Turk". It now follows a sentence whose subject is a hymn, and it can be heard as the founder.
   Minimal fix: "The Turk also set a war on the Diet's agenda, ..."

10. **NON-BLOCKING. witt.force.reformed-rival-by-absence, `description`, last paragraph, new words:** "The force pressed on the teaching of promise and sign as well. The same fifteenth article says that God gave the use of the sacrament, like the word, to move weak consciences to faith through the Holy Spirit."
    The article sentence is right (`cic/texts/luther_werke-kritische-gesamtausgabe-bd-30-abt-3-deu-lat_weimar1910.txt`, lines 12476-12479: "Deßgleichen der brauch des Sacraments wie das wort von got dem almechtigen gegeben vnd geordnet sey, damit dj schwachen gewissen zu gleuben zubewegen durch den heilligen gaist"). But it is ground both sides signed, so it does not show the rival pressing on the teaching. Read together, the two sentences add a link that the article does not give.
    Minimal fix: "The force pressed on the teaching of promise and sign as well. Yet both sides signed that God gave the use of the sacrament, like the word, to move weak consciences to faith through the Holy Spirit."

11. **NON-BLOCKING. witt.force.popular-insurrectionary-force, `description`, new words:** "By 1529 the catechism remembers an unnamed riot, and a tragedy averted by prayer:"
    `cic/texts/luther_large-catechism_bente-dau1921.txt` lines 3191-3193: "the counsels, purposes, murder, and riot of our enemies, whereby the devil thought to crush us, together with the Gospel". The riot belongs to "our enemies", who sought to crush the Gospel. In a record about the peasants' rising, "an unnamed riot" still invites the hearer to supply 1525, which the next sentence says we do not do.
    Minimal fix: 'By 1529 the catechism remembers the "murder, and riot of our enemies," checked by prayer:'

12. **NON-BLOCKING. witt.force.transmission-at-the-windows-edge, `description`, new words:** "We do not quote his 1543 treatise."
    The limit is true: no file the witt source records name holds the treatise (fixer's search confirmed; my search for "Jews and their lies" and "von den Juden" found no text of it). But the record names no 1543 treatise anywhere, and two sentences earlier speak of "The 1543 hymnal". A hearer can take "his 1543 treatise" for the hymnal preface.
    Minimal fix: "We do not quote one treatise he wrote in 1543 against the Jews." Or remove the sentence.

### Consistency (no further finding)
- Marburg: only witt.force.reformed-rival-by-absence in this set tells it. It uses Luther's letter to his wife and the signed fifteenth article, and nothing in the set contradicts it.
- The Confutation: witt.force.papal-force-ongoing now says its own Latin and German text is held. This matches witt.dw.a-confession-answered-not-a-vote, line 29 ("though its own Latin and German text is" vendored).
- The visitation: parishes-state, territorial-princely and transmission-within tell it the same way. The visitation began in July 1527, the book was at the printers in March 1528, and we do not tell what the visitors found. Outside the set, witt.dw.cold-and-careless-among-us `positions` says the founder testified "across a decade", while parishes-state says "across two decades". See the ruling below.
- Martyr accounts, the matron of Eisleben, and "a father is a priest in his own house" do not appear in this set.

## Dates to restore

None. No AD year or span was removed or changed for resting on an editor's dating. In witt.force.transmission-at-the-windows-edge the fixer took 1917, 1921 and 1823 out of spoken fields. These years fall after the world's window, so the horizon gate requires their removal. They are not dates to restore. In witt.force.parishes-state-as-reported, "Strauss (1978)" was removed with the scholar's name under the same gate.

## Rulings on the fixers' unsettled items

- papal-force-ongoing, "Roman Confutation of 1530": supported as to the year by the edition's Latin prolegomenon, `corpus-reformatorum_v27-...bindseil1859.txt` lines 12879-12880, "die 3. Aagosti 1530. in Comitiifl pablice recitatae". That is an editor's note. It stays under the dates rule; this is a policy question for the lead.
- papal-force-ongoing, "1522-1531" in `name`: name field; for the lead.
- papal-force-ongoing, LC and TT cited but not in `sources`: not spoken. Build thread may add witt.source.luther-large-catechism and witt.source.luther-selections-from-the-table-talk.
- parishes-state, "the visitation of 1527-28": supported. Currie 10904-10907 (dated July 13, 1527, "The church visitation has begun in earnest") and Currie 11527-11533 (dated March 2, 1528, "The book on the Visitation is not finished").
- parishes-state, "across two decades": not shown by the cited passages. The dated items are 1522 (v2 14676-14688) and 1529 (LC preface). The Table Talk saying (TT 3145-3151) carries no year in the vendored text. As a span it stays under the dates rule; for the lead. If it is to be changed, a true wording is "in the founder's voice, from 1522 to 1529 and at his own table".
- parishes-state, `name` "the internal force G13 documents": build talk in a name field; for the lead.
- popular-insurrectionary, "December 1521 or January 1522", "In 1525": stay under the dates rule. The three 1525 writings are in v4 (headings at lines 118, 140, 147).
- print-as-medium, "in 1539": supported by the edition heading, v1 lines 255-257, "LUTHER'S PREFACE TO THE FIRST PART OF HIS GERMAN WORKS ... EDITION OF 1539". This is fair; it stays.
- print-as-medium, divergence_note: not spoken; build thread.
- territorial-princely, its dates: "1527-28", "July 1527" and "March 1528" are supported by Currie's datelines (10900, 11529). "In 1522" and "March 1523" rest on the v3 introduction (11743-11745); they stay under the dates rule.
- transmission-within, "Klug in 1535": rests on the hymn volume editor's note (`luther_hymns_bacon-allen.txt` lines 710-711, "successive editions of Joseph Klug's hymn-book, Wittenberg, 1535 and 1543"). It stays under the dates rule. The new sentence on the four prefaces is supported (Hy 890-894, 940-943, 1059-1061, 1103-1105).
- transmission-at-the-windows-edge, removed 1917, 1921 and 1823: correct under the horizon gate (see Dates to restore). The `name` field ("the editorial lineages that made this library") is for the lead.
- reformed-rival, `name` ("a force held by located absence"), formation_confidence "Inferential-Thin" and the divergence_note "pending the Marburg Articles": these are now out of step with the description. They are name and confidence fields, so they go to the lead.

## Second read of unchanged records

The UNCHANGED list for this part (`witt_R4_unchanged.txt`) is empty, so there was nothing to read.

## For the project lead

- Kidd No. 96 (Melanchthon's Instructions for the Visitors with Luther's preface, Latin, `kidd_...1911.txt` lines 12051-12120) is cited in two source loci (parishes-state, territorial-princely) as having "no source record in this world". The Kidd file itself has source records in witt (witt.source.leo-bull-exsurge-domine, witt.source.peace-of-augsburg-1555), but not for this document. A new source record would let the visitation be told from the Instructions.
- Name fields that now say what the descriptions no longer say: reformed-rival ("held by located absence"), transmission-at-the-windows-edge ("the editorial lineages that made this library"), parishes-state ("G13 documents").
- Confidence fields now out of date: reformed-rival (Inferential-Thin, "pending the Marburg Articles"); territorial-princely divergence_note ("the visitation itself is an absent input, known only by reference"); transmission-within divergence_note ("the survivorship finding"); parishes-state divergence_note (names Strauss and calls the visitation records "unvendored", which is true of the protocols only). No mark may be raised in this pass; these need a ruling.
- Dates policy: the editor-dated years listed in the rulings above.

## For the build thread: same fault elsewhere

None of the fixers' notes for this set names another record carrying the same fault. One thing seen in passing, outside this set: witt.dw.cold-and-careless-among-us `tensions` has record talk in a spoken list ("the records that could confirm or correct it ... are not held in our library"; "questions this authoring pass leaves for a future pass"). That record belongs to another reviewer's set.

## What was searched

- Diffs base..HEAD for all ten records; each record read whole in the working tree; each fixer's notes file read whole.
- Source record to file map built from all 94 `records/witt/source/*.md` (16 vendored files).
- Lines opened and read: Apology (Bente) 8444-8450; AC 629-634, 763-767, 795-799; CR 27 Confutatio 3640-3672, 12875-12892, 29066-29088; v2 104-111, 10408-10415, 14760-14766, 14928-14936, 15022-15025, 15466-15471; LC 45-97, 2808, 3186-3197, 3530-3541, 4238-4241, 4327; TT 1786-1794, 3083-3084, 3145-3156; Currie 10066-10100, 10735-10738, 10890-10945, 11520-11535, 12490-12528, 12735-12768, 13155-13170, 15938-15941; v3 10550-10592, 10660-10674, 10968-10980, 11030-11040, 11683-11690, 11730-11746, 20780-20806, 20818-20825; v4 118-147 (headings), 12774-12782, 15906-15912; v1 125-175, 253-258, 296-301, 326-331, 363-366, 484-492, 12300-12310; Hy 474-483, 552-572, 708-712, 888-895, 905-913, 938-944, 1057-1095, 1101-1106, 1130-1142, 1236-1252, 4362-4378; WA 30/3 12340-12500, 12600-12645; small catechism 1-51 and household headings; LC file 1-42; Cole 140-160, 198-203.
- Greps over all 16 witt-mapped files: "visitator|visitor|visitation|deplorable|miserable condition"; "turk" with "devil|pope|papist"; "funeral oration|Leichenrede|Leichpredigt|oratio funebris" (no hits, confirming the held funeral-oration claim); "inspecting arm" (0 hits); "bull's year" (0 hits); Apology for married priests put to death (7963, 8353, 8366: our own side's complaint only, which supports removing the "widely accepted" line).
- Records grep for false limits on Marburg, the Confutation, Sacramentarians and the visitation across `records/witt`.
- Spoken fields of the ten records grepped for record-talk words, "modern", modern names and years 18xx and 19xx (one hit: "Lambert", finding 4).
- Not checked: reading grade of the rewritten descriptions (no tool was run); the OCR of Co 16090-16092 was not re-read, since that sentence is unchanged.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
