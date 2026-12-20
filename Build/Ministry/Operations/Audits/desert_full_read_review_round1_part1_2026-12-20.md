# Desert full-read fix pass: independent review, round 1, part 1

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`. Read-only review. Set: eight changed `doctrinal_witness` records; the unchanged list is empty.

VERDICT: REVISE (1 blocking, 7 non-blocking; 0 dates to restore)

## Records reviewed

| Record | Sentences changed (per notes) | Result |
|---|---|---|
| desert.dw.apostolic | 7 | Pass. OG-42 applied as decided. |
| desert.dw.born-again | 5 | Pass with one non-blocking finding (3). |
| desert.dw.councils | 6 | Pass with one non-blocking finding (4). |
| desert.dw.death-wish | 9 | Pass with two non-blocking findings (5, 6). |
| desert.dw.god | 10 | Pass with one non-blocking finding (7, shared with jesus). |
| desert.dw.grace-and-effort | 7 | REVISE: one blocking finding (1) and one non-blocking (2). |
| desert.dw.jesus | 5 | Pass with one non-blocking finding (7). |
| desert.dw.judgment-and-resurrection | 8 | Pass with one non-blocking finding (8). |

Front matter, all eight: no confidence mark was raised; `use_note.status` is `provisional` in every record; every body is empty; each `use_note.means` is one sentence; no `not_for` has more than three lines; no record-talk word ("source", "record", "survives", "reach us", "evidence", "attested", "documented", "preserved", "modern", "come down to us", "what we kept", "editor", "scholar") occurs in `text`, `positions` or `tensions` of any of the eight. No quote record is in the set.

## Findings

1. **BLOCKING. desert.dw.grace-and-effort, `tensions[0]`.** Words: "this teaching is Cassian's telling of Abbot Chaeremon. Cassian wrote it down for bishops far from Egypt, years after he had lived among the elders". Conference XIII is in Part II of the Conferences (`cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`, Part II division at line 36699; Conference XIII at line 37475). Part II was not written for bishops. Its preface, lines 36720-36725: "yet still you, O holy brothers Honoratus and Eucherius, ... one of you, presiding as he does over a large monastery of the brethren". The same preface, lines 36738-36742, sets Part II apart from the earlier works: the Institutes "for Bishop Castor of blessed memory" and the ten Conferences "at the bidding of Saints Helladius and Leontius the Bishops". The fixer's two cited passages (Institutes Preface, lines 16391-16462; Preface to Conferences I-X, lines 25869-25893) are about those earlier works, not Conference XIII. So the sentence misattributes the dedication. Minimal fix: "this teaching is Cassian's telling of Abbot Chaeremon. Cassian wrote it down in Gaul for the brothers Honoratus and Eucherius, years after he had lived among the elders." Add the Part II preface (lines 36709-36745) to the `desert.source.cassian-conferences` locus.

2. **NON-BLOCKING. desert.dw.grace-and-effort, over-removal of "Gaul" (`tensions[0]`, `use_note.not_for[0]`).** The notes hold "written in Gaul" as resting only on Gibson's introduction. Cassian names Gaul himself in the Part II preface, lines 36729-36730: "that he might leave this province that is frozen as it were with the cold of Gaul". "Far from Egypt" is still true, so nothing is wrong now, but the place was dropped needlessly. The rest of the held matter (the Western controversy, Prosper, the condemnation) is rightly held; no vendored text with a source record in this world carries it. Fix: use "in Gaul" as in finding 1. In `not_for[0]` it may read "the Egyptian elders' own words, when this is Cassian's telling, written years later in Gaul".

3. **NON-BLOCKING. desert.dw.born-again, `positions[2]` against `positions[0]`.** `positions[0]` now names two witnesses: "in Philoromus's reported words and in the homilies under Macarius's name". `positions[2]` was left as "one man used the phrase once. That does not show it was a common or expected way for this world's participants to describe themselves". Read beside `positions[0]`, it now says the phrase was used only once. The Macarian file has it twice in the homilies (`cic/texts/macarius_fifty-spiritual-homilies_mason1921.txt`, line 4633 "that they should be spiritually born again"; line 7472 "an unlearned person is spiritually born again"). Fix: "Philoromus used the phrase once. That does not show it was a common way for us to speak of ourselves."

4. **NON-BLOCKING. desert.dw.councils, `text`.** The summons is now told twice: "The bishops sent for him." and, three sentences later, "Yet the bishops and the brothers sent for him." Both are true (Vita SS69, `cic/texts/npnf204_athanasius-select-works-letters.xml`, lines 32927-32928: "being summoned by the bishops and all the brethren, he descended from the mountain"), but the double telling reads as two events. Fix: make the first one "The bishops and the brothers sent for him." and change the later sentence to "Yet they sent for him."

5. **NON-BLOCKING. desert.dw.death-wish, `positions[0]`.** Words: "Antony's struggle was not a wish to die. He would not give himself up to the judge." The Vita says only "not being willing to give himself up" (SS46, `cic/texts/npnf204_athanasius-select-works-letters.xml`, lines 32366-32368). "To the judge" is a small added specific. The line also leaves out what the same lines stress: "he longed to suffer martyrdom" and, line 32385, "he prayed himself to be a martyr". The `text` carries the longing, so the record as a whole does not mislead. Fix: "Antony longed to suffer martyrdom, but he would not give himself up. He taught us to live as though dying daily, so that we would not sin."

6. **NON-BLOCKING. desert.dw.death-wish, held-claim search.** The notes say a search of all vendored desert files for "martyr" near ascetic struggle found only Vita SS47. That is not so. Cassian, Conference XVIII.7, through Abbot Piamun (`cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`, lines 42696-42698), says monks who keep obedience in the coenobium are "crucified daily to this world and made living martyrs". This does not support the removed causal line ("the same wish that had made martyrdom possible"), so that removal stands. But it is a second, wider telling of the martyr tie, and the record's `positions[2]` ("It is not a rule laid down for every monk") would be richer and safer with it. Fix (optional): add to `text` after the cell sentence: "Abbot Piamun, as Cassian tells it, called monks who keep to obedience living martyrs, crucified daily to this world." Add the locus to `sources`.

7. **NON-BLOCKING. desert.dw.jesus and desert.dw.god, `sources`.** The new `desert.source.evagrius-praktikos` entry in desert.dw.jesus has no `license` line; every other new entry in this pass has one. The god record's Evagrius entry also has none (it had none at base; its locus changed). The source record says Dysinger's English is under CC BY 4.0 and "no record here may call this text public domain" (`records/desert/source/desert.source.evagrius-praktikos.md`, line 28); the term records use `license: cc-by-4.0`. Fix: add `license: cc-by-4.0` to both entries. Also in desert.dw.jesus, the Vita locus now lists SS19 and SS41 twice (once without lines, once with). Fix: keep one entry of each, with lines.

8. **NON-BLOCKING. desert.dw.judgment-and-resurrection, `confidence.divergence_note`.** Words: "both of which remain genuinely thin in this corpus's own voice and are named in this record's own tensions field rather than answered here". The `tensions` field names neither the born-again question nor the tithe, before or after this pass. The fixer flagged it and left it. Unvoiced, but untrue. Fix: "both of which this witness does not answer; see desert.dw.born-again and desert.limit.tithe."

Checked and found sound (changed sentences), with passages read:

- desert.dw.apostolic: Piamun's line matches Conference XVIII.5 (`npnf211...xml`, lines 42489-42540: "those who still maintained the fervour of the apostles ... left their cities"; "continued unbroken for a very long period up to the time of Abbot Paul and Antony"). The Vita lines match SS3 (`npnf204...xml`, lines 31276-31281) and SS11 (lines 31528-31531). "whom many remember as the first among us" matches Jerome, Life of Paul, prologue (`npnf206...xml`, lines 29745-29752: "their opinion is that commonly received"). OG-42 is applied as the world file decides.
- desert.dw.born-again: Palladius ch. XLV (`palladius_lausiac-history_clarke1918.txt`, line 495) and Homilies XII.17 and XXVI.5 (lines 4615-4634, 7464-7473) say what the record says. "He measured his whole life of labor from that time" is fair: "until to-day ... always as the result of my own labours".
- desert.dw.councils: the Paphnutius narrowing to "as monks" rests on Socrates I.8 and I.11 (`npnf202...xml`, lines 2782-2786, 3745-3791). SS70 "All the people, therefore, rejoiced when they heard the anti-Christian heresy anathematised by such a man" (`npnf204...xml`, lines 32950-32952). I searched npnf202 for monks voting or sitting in a synod; none found.
- desert.dw.death-wish: SS19, SS46-47 match. OG-51 is kept: the tie is told of Antony alone.
- desert.dw.god: SS68, SS69, SS72 and Praktikos prologue 8, chs. 1-3, 32 and 64 (`evagrius_praktikos_dysinger.txt`, lines 158-177, 317, 442-443) support the new lines. "He called that seeing contemplation" is supported by ch. 32, line 317 ("spiritual contemplation"; "knowledge of him"), though the bracket in ch. 1 is the translator's.
- desert.dw.grace-and-effort: "Matthew the tax collector while he was given to violence and plunder" matches XIII.11 (lines 37993-37996: "the other for violence and rapine"). The Macarian faith line matches Homily XXXVII.7 (lines 9545-9550).
- desert.dw.jesus: SS41 (lines 32240-32262), SS47, SS72-74 ("although he had not learned letters"; "through an interpreter", line 33015), SS79 and Praktikos prologue 6 (lines 149-152) match.
- desert.dw.judgment-and-resurrection: Homily XV.10 (lines 4997-4998: "all the members are raised up, and not a hair perishes ... and all become light-like") and XXXVI.1 (lines 9372-9373) match. "Antony's teaching sets no timetable for the end" is a true limit: in the Vita the only end-time word is SS69 "a forerunner of Antichrist" (line 32931), which sets no date.

## Dates to restore

None. No AD year or span in `text`, `positions`, `tensions` or `use_note.years` was removed or changed in the eight diffs. The councils notes confirm the editor's date for the Alexandria visit (Vita note 1116) was never voiced.

## Rulings on the fixers' unsettled items

- apostolic, OG-42 applied: supported (Conference XVIII.5, lines 42487-42540; Vita SS3, lines 31276-31281).
- apostolic, `not_for[2]` uses "evidence": a guard line, not spoken. Policy; under the project lead.
- apostolic, death-wish, councils, god, jesus, judgment, readability of unchanged fields: policy; under the project lead.
- born-again, whether "initiated" means baptism: left unsaid is right. No vendored file says (searched Clarke for "initiated": one hit, line 495; Budge vol. 1 and vol. 2 and npnf202 for "Philoromus": none).
- born-again, grace-and-effort, judgment, kind of `desert.source.macarian-homilies`: its own file reads `kind: vendored` and names the vendored Mason file. The new entries are sound as citations; the world file's listing is the point to settle. Under the project lead.
- councils, whether to tell Paphnutius's story: policy; under the project lead.
- death-wish, `divergence_note` "The end of persecution is documented": unvoiced, etic. Fair; no change needed.
- god, Socrates VI.7 on the many unlearned monks: fair to leave out; it is outside the record's question.
- grace-and-effort, `divergence_note` naming the NPNF apparatus and Prosper: unvoiced, etic, true as a description of the edition. Fair.
- grace-and-effort, the dash in the Matthew sentence: old wording; fair to leave, though "plunder. Neither" would remove it.
- judgment, the `divergence_note` about the tensions field: untrue; ruled in finding 8.
- All records, `use_note.years` left as they were: correct under the dates rule.

## Second read of unchanged records

None. The unchanged list (`desert_R1_unchanged.txt`) is empty.

## For the project lead

- OG-51 says Athanasius links the struggle to martyrdom once, for Antony alone. Cassian, Conference XVIII.7 (lines 42696-42698), has Abbot Piamun call obedient coenobites "living martyrs". This is not the succession after persecution that OG-51 is about, but it is a second telling of the martyr tie. Whether `desert.force.martyrdom-unavailable` and the brief's line "the martyrdom link is Athanasius's telling of Antony alone" should name it is yours to decide.
- The world file lists the Macarian homilies among source records marked `kind: unvendored`, but the source record itself reads `kind: vendored`. Three records in this set added entries to it on that basis.
- The readability failures in unchanged fields, the "evidence" word in an apostolic guard line, and whether to tell Paphnutius's story, as the fixers raised them.

## For the build thread: same fault elsewhere

- The Evagrius Praktikos entries without a `license` line also stand in `desert.gravity.spiritual-combat`, `desert.gravity.evagrian-systematization`, `desert.figure.evagrius` and `desert.dw.writings` (found by grep; outside this set, not read further). `desert.dw.the-heart-and-the-spirit` gives it `license: public-domain`, which its source record forbids.

## What was searched

- Diffs base to HEAD for all eight records; each record read whole in the working tree; each notes file read.
- `npnf204_athanasius-select-works-letters.xml`: Vita SS3, SS11, SS19, SS41, SS46-47, SS68-70, SS72-74; grep for "Antichrist", "end of the world", "consummation" over the Vita range.
- `npnf211_sulpitius-severus-vincent-lerins-cassian.xml`: Institutes preface; Conferences I-X preface; Part II preface (lines 36699-36745); Conference XIII.1, XIII.11, XIII.18; Conference XVIII.5 and XVIII.7; grep "martyr" over the Cassian range (lines 14912-46100); grep "Antichrist", "end of the world".
- `npnf206_jerome-principal-works.xml`: Life of Paul prologue.
- `npnf202_socrates-sozomen-ecclesiastical-histories.xml`: Socrates I.8, I.11; grep for monks with "synod", "council", "vote", "subscri"; grep "Philoromus".
- `palladius_lausiac-history_clarke1918.txt`: ch. XLV; grep "initiated", "martyr", "Antichrist".
- `macarius_fifty-spiritual-homilies_mason1921.txt`: Homilies XII.17, XV.10, XXVI.5, XXXVI.1, XXXVII.7; grep "born again".
- `evagrius_praktikos_dysinger.txt`: prologue 6-9, chs. 1-4, 32, 63-65; grep "contempla", "theolog", "knowledge of God".
- `anan-isho_paradise-v2-sayings_budge1907.txt` and `palladius_paradise-v1-syriac_budge1907.txt`: grep "martyr", "Philoromus", "Antichrist".
- `records/desert/source/*.md`: `kind` and `edition` of all source records; `desert.source.evagrius-praktikos` rights line.
- `records/desert`: grep of `desert.source.evagrius-praktikos` entries and their `license` lines.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
