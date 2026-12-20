# Review of the full-read fix pass, world alx, round 1, part 12 (quote records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-alx`, HEAD `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`, base `6a47f10fec1d786618199a196adf3dbeee11e809`. One commit in range touches the set (ef6f6dd8).

VERDICT: REVISE (1 blocking, 8 non-blocking; 0 dates to restore)

## Table of changed records

| Record | Sentences changed (spoken or front-matter) | Result |
|---|---|---|
| alx.quote.athanasius-fountains | 2 (setting, whose_view), status, 2 locus lines, body emptied | REVISE (finding 1 blocking; findings 2, 3 non-blocking) |
| alx.quote.athanasius-made-god | 3 (modern_lens_note, open, reads_differently_today), status, 2 sources added, body emptied | PASS |
| alx.quote.clement-schoolmaster | 3 (modern_lens_note, whose_view, reads_differently_today), status, 1 source added, body emptied | PASS WITH NON-BLOCKING (finding 7) |
| alx.quote.dionysius-plague | 1 (source_says), status, 1 locus, body emptied | PASS |
| alx.quote.dionysius-too-high-for-me-to-grasp | 2 (modern_lens_note, not_for line 2), status, 1 source added, body emptied | PASS WITH NON-BLOCKING (findings 4, 5) |
| alx.quote.origen-gospel-firstfruits | 4 (modern_lens_note, contributes, open, reads_differently_today), status, 2 locus lines, body emptied | PASS WITH NON-BLOCKING (finding 6) |
| alx.quote.origen-punishment-heals | 1 (setting), status, 1 locus, body emptied | PASS |
| alx.quote.timothy-ordinary-questions | 1 (open), status, 1 locus, body emptied | PASS |

Front matter, all eight: no confidence mark raised; `use_note.status` set to provisional; body empty; `use_note.means` one sentence; `not_for` three or four lines; `text`, `speaker_or_author`, `license` untouched (checked in the diff). Every `text` field was compared with its vendored lines and matches. No record-talk word ("source(s)" alone, "record(s)", "survives", "reach us", "evidence", "attested", "documented", "preserved") remains in an emic spoken field; "reaches us" stands only in dionysius-too-high's `confidence.divergence_note`, which is not spoken. Modern editors are named only in reading-card `historians_conclude` and `open` (Robertson, McGiffert), which the brief allows.

## Findings

### 1. BLOCKING. alx.quote.athanasius-fountains, reading_card.setting and reading_card.whose_view: over-removal of "Egypt's churches"

Old words (diff): setting "Athanasius, bishop of Alexandria, in his Easter letter of 367 to Egypt's churches." whose_view "A bishop drawing the line for all Egypt. ..."
New words: setting "Athanasius, our bishop, in his Easter letter of 367 to his brethren." whose_view "A bishop drawing the line for his brethren. It does not speak for Clement's or Origen's day."

The notes say that the letters went to Egypt's churches "comes only from the editor's introduction ... (lines 62002-62011)". That is not so. Athanasius's own festal letters, in the same vendored work that has the source record alx.source.athanasius-festal-letters, say it in his words:
- cic/texts/npnf204_athanasius-select-works-letters.xml, Letter XIX (heading "(For 347.)", line 68072), lines 68395-68399: "I have also thought it necessary to inform you of the appointment of Bishops, which has taken place in the stead of our blessed fellow-ministers, that ye may know to whom to write, and from whom ye should receive letters. In Syene, therefore, Nilammon ... In Latopolis, Masis ... In Coptos, Psenosiris". These are sees along the Nile in Egypt.
- Same file, letter "To the Beloved Brother, and our fellow Minister Serapion" (line 67470), lines 67502-67505: "for I have written this to each one ... lest, while all the world is fasting, we who are in Egypt should be derided".
- Letter XXXIX's own heading, line 68714: "From the thirty-ninth Letter of Holy Athanasius, Bishop of Alexandria, on the Paschal festival".

So "bishop of Alexandria" and an Easter letter to the churches of Egypt both stand on vendored text with a source record in this world. The rewrite drops a supported claim that matters to `whose_view`: how far the line was drawn. "his brethren" is true but thinner and leaves the reach of the canon list unsaid.

Minimal fix:
- setting: "Athanasius, bishop of Alexandria, in his Easter letter of 367 to the churches of Egypt."
- whose_view: "A bishop drawing the line for the churches of Egypt. It does not speak for Clement's or Origen's day."
- reading_card.sources.setting and .whose_view: add npnf204 lines 68395-68399 (Letter XIX) and 67502-67505 (to Serapion), and line 68714 for the title.

### 2. NON-BLOCKING. alx.quote.athanasius-fountains, reading_card.setting: "our bishop"

"Athanasius, our bishop" is the only card in this set in the first-person community voice. Every other setting here names the bishop in the third person: dionysius-plague "Dionysius, bishop of Alexandria, writing to his churches"; timothy-ordinary-questions "Timothy, bishop of Alexandria"; made-god "Athanasius, near the end of On the Incarnation". The fixer flags this too. Finding 1's wording fixes it.

### 3. NON-BLOCKING. alx.quote.athanasius-fountains, reading_card.sources.historians_conclude: locus out of step

The fixer moved the setting locus to "lines 68714-68721" because the heading starts at 68714 (`<div4 ... title="(For 367.) ...`). The historians_conclude locus still reads "heading '(For 367.)' (lines 68711-68718)". Lines 68711-68713 are the end of the previous letter ("judged…</p>", "</div4>"). Fix: "lines 68714-68720".

### 4. NON-BLOCKING. alx.quote.dionysius-too-high-for-me-to-grasp, modern_lens_note: "just after this passage"

New words: "In the same chapter, just after this passage, Dionysius argues from vocabulary, grammar, and style ..." npnf201 HE VII.25.6, lines 41431-41433: "After this he examines the entire Book of Revelation, and having proved that it is impossible to understand it according to the literal sense, proceeds as follows". A whole examination of the book comes between the quoted words and the style argument, so "just" claims more closeness than the text gives. The fix that turned "precedes" into "comes after" is right (§§7-8, lines 41453-41462; §16 "some other one of those in Asia", line 41555; §26 "solecisms", line 41637). Minimal fix: "In the same chapter, after this passage, Dionysius argues ..."

### 5. NON-BLOCKING. alx.quote.dionysius-too-high-for-me-to-grasp, reading_card.contributes: same claim judged two ways

The fixer struck "because the churches read it" from modern_lens_note as a stretch and put "because many brethren hold it in high esteem" (HE VII.25.4, npnf201 line 41418: "as many brethren hold it in high esteem"). But reading_card.contributes still says "It shows a book's standing resting on the churches' reading", and the notes call that "fair". The record now speaks of the same ground in two ways. Minimal fix: "It shows a book kept because many brethren held it in high esteem."

### 6. NON-BLOCKING. alx.quote.origen-gospel-firstfruits, modern_lens_note "not to date them"; use_note.not_for "consecration"

New words: "miss the offering sense, which Origen uses to rank the books, not to date them." Origen's image does carry a time order: Commentary on John I.4, anf09 lines 20466-20475, "the first fruits are offered after all the fruits (are ripe), but the first growth before them all ... For it was after all the fruits of the prophets who prophesied till the Lord Jesus, that the perfect word shot forth"; I.5, lines 20482-20483, "the unfolding of the first fruits last". He then meets the objection that Acts and the letters came later by ranking (I.5, lines 20483-20490). The point "not earliest" is sound; "not to date them" adds a contrast he does not quite make. Minimal fix: "... miss the offering sense. In his image the first fruits come last, and he uses them to rank the books."
Also: the fixer struck "sanctity" and "consecration sense" as a stretch in modern_lens_note, but use_note.not_for keeps "'firstfruits' as earliest written, when it is an offering term of consecration". Minimal fix: "... when it is an offering term".

### 7. NON-BLOCKING. alx.quote.clement-schoolmaster, reads_differently_today "not a teacher": could be stronger

The new lines are sound. Paedagogus I.7, anf02 lines 19937-19938: "the Instructor, who leads the children"; lines 19986-19988: "Zopyrus was a bought slave, and Sicinnus, the tutor of the children of Themistocles, was a lazy domestic". One wrinkle: I.7 also says instruction is "that of him who leads and teaches" (anf02 line 19956). Clement's own line for "not a teacher" is Paedagogus I.1, anf02 lines 18691-18692: "The Instructor being practical, not theoretical, His aim is thus to improve the soul, not to teach". Add that locus to reading_card.sources.reads_differently_today and to the clement-paidagogos sources entry.

### 8. NON-BLOCKING. alx.quote.dionysius-nepos (unchanged), reading_card.whose_view: "known only through him"

Words: "The refuting bishop speaks; Nepos's book is lost and known only through him." Eusebius also describes the book in his own voice: HE VII.24.1-2, npnf201 lines 41288-41296, "Nepos, a bishop in Egypt, who taught ... he wrote a book on this subject, entitled Refutation of Allegorists." Eusebius may well have drawn this from Dionysius ("Dionysius opposes this in his books on the Promises", line 41301), but no line says so. So "only through him" claims more than the text shows. "Lost" rests on the editor's endnote (lines 41295-41299, "This work of Nepos has entirely perished"); the fixer searched and found no copy, so I let that stand. Minimal fix: "The refuting bishop speaks. Nepos's book is lost; we know it through Dionysius and Eusebius."

### 9. NON-BLOCKING. alx.quote.dionysius-nepos (unchanged), reading_card.sources

`sources.open` cites a build document ("Build/worlds/alx/Doc_02_Source_Ecology.md §3.6"), where the fixers replaced such citations elsewhere in this pass (clement-schoolmaster whose_view). `sources.whose_view` gives "line ~41297"; the endnote is at lines 41295-41298. Fix: open "alx.source.eusebius-historia-ecclesiastica, HE VII.24.3-4, npnf201 lines 41300-41311"; whose_view "npnf201 endnote 2334, lines 41295-41298".

## Checks that passed (changed sentences)

- athanasius-made-god. modern_lens_note: "Elsewhere Athanasius says we are deified by partaking of the Spirit": De Decretis §14, npnf204 lines 27506-27507, "that we partaking of His Spirit, might be deified". "what is given to man by grace is not equal to the Godhead of the Giver": Discourse III §17 (div3 "Discourse III" at line 50362; §17 at the paragraph starting "17. The Arians"), lines 51553-51554, "For what is given to man by grace, this they would make equal to the Godhead of the Giver." Fair. reads_differently_today "deified by grace, sharing in the Spirit": the same two passages, with Discourse I §39 (lines 43645-43682: "adopted and deified through the Word ... He alone is very God ... by nature"). Fair. open "These writings cannot show if it shaped believers who could not read": true limit, no ranking added. Both new sources[] loci verified (section numbers and lines). The removal of "as far as a creature can" was warranted; no vendored line gives it.
- clement-schoolmaster. modern_lens_note and reads_differently_today: see finding 7; quoted spans match. whose_view: Stromateis I.9, anf02 line 28313, "They demand bare faith alone"; VI.10, lines 47240-47241, "the multitude are frightened at the Hellenic philosophy, as children are at masks". "many" for "the multitude" is fair. Removed "he may overstate ordinary comfort with philosophy": warranted; no vendored line supports it and VI.10 runs against it.
- dionysius-plague. source_says "a death that 'seemed to lack nothing of martyrdom'": npnf201 line 41110, "seemed to lack nothing of martyrdom." Exact. Locus 41072-41110 runs from §6 ("6. “But after both", line 41072) to the end of §8. Right.
- dionysius-too-high. not_for "the style argument about who wrote it, which comes after this passage": right (finding 4 lines). modern_lens_note "He also calls its writer holy and inspired": line 41455, "the work of a holy and inspired man". "was not written by the author of the Fourth Gospel" for "I cannot readily admit" plus "I think that he was some other one" (lines 41453-41458, 41555): fair as the thrust of his argument.
- origen-gospel-firstfruits. contributes "ranked first in Origen's reading of the Gospels": right fix. open "Eusebius, a later teller, had only twenty-two of its books": npnf201 HE VI.24.1, lines 36018-36019, "Of his work on the entire Gospel only twenty-two volumes have come down to us." Fair. reads_differently_today: anf09 lines 20466-20470. Exact sense.
- origen-punishment-heals. setting "Later editors say Basil and Gregory made it": anf04 lines 22029-22032 and npnf201 lines 51948-51951 are editors. I searched for a primary text that names both compilers: npnf207 Gregory Nazianzen Letter CXV (lines 47447-47452) has Gregory send "the volume of the Philocalia of Origen", and only the editor's heading (lines 47441-47443) adds "edited by himself and S. Basil". npnf207 has no source record in this world. So the fix is right and nothing was over-removed. Heading locus line 429 checked by the fixer; I did not reopen the Lewis file line.
- timothy-ordinary-questions. open "no woman answers on them in her own words": Questions VI-VII, npnf214 lines 44137-44144, are questions "Proposed to Him" (heading, line 44104), answered by the bishop. True. Locus right.

## Dates to restore

None. The diff changes no AD year or span in any spoken or front-matter field. The only year removed is "about 263" in dionysius-plague's body, which the pass had to empty; the same year stays in use_note.years and in historians_conclude and open.

## Rulings on the fixers' unsettled items

- athanasius-fountains, "our bishop" in setting: content supported (line 68714, "Bishop of Alexandria"); voice out of step with the set. Ruling: fair but replace, per findings 1 and 2.
- athanasius-fountains, dates (367): policy, below.
- athanasius-made-god, Robertson named in historians_conclude: allowed in a reading card's historians_conclude by the brief. Ruling: supported (endnote 347, npnf204 lines 18744-18758, cites 2 Pet. i. 4, Irenaeus, and "Origen ... touches the same thought, but Ath. is here in closer affinity to the idea of Irenæus"). The general horizon question is policy, below.
- athanasius-made-god, dates (318, 296-373): policy, below.
- clement-schoolmaster, dates (180-215): policy, below.
- dionysius-plague, McGiffert in open: allowed in a reading card's open. Ruling: supported (npnf201 lines 41028-41036, "shortly before Easter of the year 263 ... It does not seem to have been a regular festal epistle").
- dionysius-plague, dates (262-263, Easter 263): policy, below.
- dionysius-too-high, McGiffert in historians_conclude: allowed. Not reread beyond the fixer's lines; confidence Inferential-Thin fits an editor's argument.
- dionysius-too-high, dates (248-264, "third century" in modern_lens_note): policy, below.
- origen-gospel-firstfruits, origen-punishment-heals, dates (203-254): policy, below.
- timothy-ordinary-questions, dates ("died 385", "380s", 381-385): policy, below. The heading (line 44104) gives only "One of the CL Fathers Gathered Together at Constantinople", which fits the 380s but gives no year.
- dionysius-nepos, body locus 41310-41318 against sources locus 41312-41318: not spoken. Ruling: both true; 41310-41311 holds the endnote on "I confess that". No change needed.

## Second read of unchanged records

The set has one unchanged record, alx.quote.dionysius-nepos, so I read it whole, sentence by sentence, against npnf201 HE VII.24.1-5, lines 41280-41335. `text` matches lines 41312-41318 from "in many other respects". setting, source_says, historians_conclude (voiced as "says the editor", endnote 2334), contributes, open ("'I confess that' is the translator's", endnote 2335, lines 41310-41311), reads_differently_today, means and not_for are supported or fair. Faults: findings 8 and 9.

## For the project lead

- AD years and spans resting on an editor or the standard dating (367; 318; 296-373; 180-215; 262-263 and Easter 263; 248-264 and "third century"; 203-254; died 385, 380s, 381-385) stay as they are pending your ruling.
- Whether a reading card's historians_conclude or open may name a modern editor (Robertson, McGiffert) when a gate is strict about the horizon. The brief says yes; the fixers ask for a firm rule.
- Whether a reading card's setting may use the community's "our" (finding 2).

## For the build thread: same fault elsewhere

None named in the fixers' notes for this set. Not searched beyond the set.

## What was searched

- `git diff` base..HEAD for each of the eight changed records; `git log` for the range (one commit).
- npnf204 (Athanasius): Letter XXXIX lines 68705-68830; festal letters region 62000-68830 for "Egypt", "to whom to write", "to each one", "my brethren"; De Incarnatione §54 lines 18738-18762; De Decretis §14 lines 27498-27510 and chapter divisions; Discourse III divisions and §17 lines 51545-51558; Discourse I §39 lines 43645-43682.
- anf02 (Clement): Paedagogus I.1 lines 18691-18692; I.7 lines 19930-19995; Stromateis I.9 lines 28308-28318; VI.10 lines 47236-47244.
- npnf201 (Eusebius): HE VII.22 lines 41015-41112; VII.24 lines 41280-41335; VII.25 lines 41386-41470 and grep for lines 41555, 41637; VI.24.1 lines 36012-36024.
- anf09 (Origen, Commentary on John): I.4-I.5 lines 20455-20490; editor's introduction lines 20136-20146.
- npnf214 (Canonical Answers of Timothy): lines 44100-44170.
- Every vendored file in cic/texts for "Philocalia"; npnf207 Letter CXV lines 47436-47456; npnf208 line 1468 noted, not read further.
- records/alx/source/ listing, to confirm which works have a source record in this world (no npnf207 or npnf208 record).
- Emic spoken fields of all nine records for record-talk words, "modern", and modern scholars' names.
- Not checked: the Lewis Philocalia file line numbers (429, 433-436), which I took from the fixer's notes; anf04 and npnf201 Philocalia editor notes; the ANF06 second translation in dionysius-plague. I did not run any checker.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
