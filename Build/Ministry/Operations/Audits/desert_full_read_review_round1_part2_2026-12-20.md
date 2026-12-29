# Desert full-read fix pass: independent review, round 1, part 2

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`. Read-only review; this file is the only file written.

VERDICT: REVISE (3 blocking, 4 non-blocking; 0 dates to restore)

## Records reviewed

| Record | Changes (per notes) | Result |
|---|---|---|
| desert.dw.marriage-ending | 5 | Pass with one non-blocking finding (4) |
| desert.dw.melitian-power | 9 | Pass with one non-blocking finding (5) |
| desert.dw.never-settled | 6 | REVISE: blocking finding 1; non-blocking finding 6 |
| desert.dw.only-true-religion | 2 | Pass |
| desert.dw.someone-like-me | 2 | Pass |
| desert.dw.strangest | 3 | Pass |
| desert.dw.the-heart-and-the-spirit | 7 | REVISE: blocking finding 3 |
| desert.dw.writings | 10 | REVISE: blocking finding 2; non-blocking finding 7 |

All eight: no confidence mark raised; `use_note.status` is `provisional`; body empty; `use_note.means` one sentence; `not_for` three lines or fewer; no record-talk words in `text`, `positions` or `tensions` (scanned for source, record, survives, evidence, attested, documented, preserved, reach us, modern, corpus, registered, library, what we kept, has come down). No AD year or span in a spoken field was removed or changed; every `use_note.years` is unchanged.

## Findings

### 1. BLOCKING. desert.dw.never-settled, `text` (and `sources` locus for the Pachomian corpus)

Words: "He loved his brothers, and in his Rule he calls them his children." Locus: "the closing address to the brothers as his children (line 250)".

Passage: `cic/texts/pachomius_rules-ethiopic_schodde1885.txt`, line 250: "Blessed are ye, my children." Line 250 falls in PART III, which begins at line 208 ("PART III. And again a third ordinance."). The file's own header, lines 34-50, gives Schodde's note: Part III "is really no collection of rules at all, but only a kind of symbolical homily", dated late, and "PART III MAY NOT BE ATTRIBUTED TO PACHOMIUS and must be cited as the late Ethiopic homily it is." "My children" appears nowhere in Parts I or II (searched the file for "children": only lines 174 and 250).

Why: the record voices a late homily's words as Pachomius's own words in "his Rule". That is misattribution.

The first half of the sentence stands. Part I itself says it, line 170: "this man was a great lover of men and a lover of brethren." Palladius XXXII.1 (line 399) says it too: "exceedingly devoted both to his fellow-men and his brethren."

Minimal fix: "He loved men, and he loved his brothers." In the locus, replace the line 250 clause with "Part I: a great lover of men and a lover of brethren (line 170)".

### 2. BLOCKING. desert.dw.writings, `tensions[0]`

Words: "a contrast with the learned, line-by-line reading of teachers like Origen. For us it was a matter of how to live, not simply an absence of learning".

Passage: `cic/texts/palladius_lausiac-history_clarke1918.txt`, ch. XI.4, line 251, of Ammonius, one of the desert's own elders: "Having learned by heart the Old and New Testaments and (passages) in the writings of the famous authors Origen, Didymus, Pierius and Stephen, he could repeat 6,000,000 (lines), as the fathers of the desert testify." Palladius has a source record in this world (desert.source.palladius-lausiac-history). The record's own new `text` also says "some of our elders taught its deeper senses", which rests on Cassian, Conference XIV.8 (`npnf211`, lines 38874-38890): the "historical interpretation and the spiritual sense", in "tropological, allegorical, anagogical" kinds.

Why: the rewrite added a new contrast link that sets "us" against Origen's learned reading. A vendored passage with a source record has a desert elder learning Origen by heart. The record's own text also has elders teaching the deeper senses. So the tension is contradicted in part, and it does not fit the record's own text.

Minimal fix: "Most of our use of Scripture was plain and practical. Yet some of us, like Ammonius, learned Origen's writings by heart. For us it was a matter of how to live, not simply an absence of learning." Add the locus to the Palladius entry: "ch. XI.4, Ammonius learned the Testaments and passages of Origen, Didymus, Pierius and Stephen by heart (line 251)". Drop the Origen Commentary on Matthew entry if it is no longer used.

### 3. BLOCKING. desert.dw.the-heart-and-the-spirit, `sources` (front matter)

Diff: the new entry `desert.source.evagrius-praktikos` (locus "Praktikos 64 ... Praktikos 43") was put between the Macarian locus and the existing `license: public-domain` line. The license key now sits under the Evagrius entry, and the Macarian Homilies entry has none.

Passage: `records/desert/source/desert.source.evagrius-praktikos.md`, `rights_status`: "The vendored Praktikos is NOT [public domain]: Dysinger's English is a modern translation, a derivative work in which he holds copyright, carried here under the Guide to Evagrius Ponticus's own CC BY 4.0 licence ... attribution must travel with anything quoted."

Why: the record now states that a CC BY translation is public domain. That is wrong, and it drops the attribution condition. The Mason Homilies entry lost the license it had.

Minimal fix: move `license: public-domain` back under the `desert.source.macarian-homilies` entry. Give the Evagrius entry its true terms, or no license line, as the project's rule for CC BY sources says.

### 4. NON-BLOCKING. desert.dw.marriage-ending, `text` and `positions[2]`

Words: "In time Antony even sent him a man with a demon that Antony said was beyond his own power." and "was later sent a case Antony said was beyond his own power".

Passage: `palladius_lausiac-history_clarke1918.txt`, XXII.10, line 357: "So Antony went off and led them to Paul, and said to him: 'Father Paul, cast out this demon from the man'". Also XXII.9: "So Paul dwelt there one year and was counted worthy of grace over demons and diseases. Among other cases, a demoniac was once brought to Antony".

Why: Antony did not send the man. He took him to Paul himself. The words "this is Paul's business" and "beyond his own power" are right.

Minimal fix: "In time Antony himself brought him a man with a demon, and said it was beyond his own power." In positions[2]: "was later brought a case Antony said was beyond his own power".

### 5. NON-BLOCKING. desert.dw.melitian-power, `sources` (front matter)

Diff: the new entry `desert.source.bell-jews-christians-egypt` was put between the Vita entry and the existing `license: public-domain` line. The license now attaches to Bell, and the Athanasius Vita entry has none. The fixer's notes (change 6) say the opposite: "No license field given for Bell, since its source record says it is public domain in the United States only."

Why: the record and its notes disagree. The Vita entry lost a true license. Bell's `rights_status` says "public domain in the United States by publication date ... NOT yet public domain in a life+70 jurisdiction", so a bare "public-domain" overstates it. Every spoken sentence in this record checks out against its passages (Vita SS68, lines 32908-32911; SS89, lines 33449-33454; SS91, line 33500; Bell, P.Lond. 1914, lines 4684-4711; P.Lond. 1913, lines 3898-3922).

Minimal fix: move `license: public-domain` back under the Vita entry, and leave the Bell entry without one, as the notes say.

### 6. NON-BLOCKING. desert.dw.never-settled, `text`

Words: "One of our tellers says the two were joined in Egypt: no one was set over the brothers until he had first learned by obedience."

Passage: `npnf211_sulpitius-severus-vincent-lerins-cassian.xml`, Institutes II.3, lines 17083-17087: "no one is chosen to be set over a congregation of brethren before that he who is to be placed in authority has learnt by obedience what he ought to enjoin ... and has discovered from the rules of the Elders what he ought to teach to his juniors."

Why: the second half is supported. "The two were joined" is the fixer's framing, and Cassian does not say it. It also sits uneasily beside "neither one gave way to the other" two sentences earlier. It is not wrong, but it adds a link.

Minimal fix: "One of our tellers says that in Egypt no one was set over the brothers until he had first learned by obedience."

### 7. NON-BLOCKING. desert.dw.writings, `text` and `positions[2]` (over-shrink)

Old: "A smaller circle among us went further. They collected verses into a weapon, to speak back to a tempting thought the moment it arose". New: only Evagrius, "One of our teachers, Evagrius, went further."

Passage: Cassian, Conference X.10 (Abbot Isaac), `npnf211`, line 36317 (chapter head "Of the method of continual prayer") and lines 36343-36404. A single verse is taught for use against every thought, again and again: "I must at once say: 'O God, make speed to save me'" (line 36384). desert.source.cassian-conferences is a source record in this world.

Why: narrowing the plural "circle" to one named man was fair for the collected book. But the use of a verse spoken back against thoughts was taught more widely, and a mapped passage says so. The record is now thinner than its sources.

Minimal fix: add after the Evagrius sentences: "Abbot Isaac, as Cassian tells it, gave us one verse to say against every thought: O God, make speed to save me." Add the Conference X.10 locus to the cassian-conferences entry.

## Consistency

- Paul the Simple is told the same way in desert.dw.marriage-ending and desert.dw.someone-like-me: refused only for his age, then received, tested, and found to have a perfect soul, and his plain background was no bar. These agree with each other and with XXII.1-9.
- Evagrius is "our teacher Evagrius" in desert.dw.the-heart-and-the-spirit and "One of our teachers, Evagrius" in desert.dw.writings. These agree.
- desert.dw.strangest now tells the martyrdom link as Athanasius's words about Antony alone (Vita 47, lines 32396-32401: "was there daily a martyr to his conscience"). This follows OG-51.
- desert.dw.never-settled cites the Budge sayings by chapter (Chapter VII, Of Obedience). This fits the collection's arrangement by subject.
- desert.dw.melitian-power now gives a Melitian voice (Callistus's letter, P.Lond. 1914). That conflicts with desert.core.desert `thin_topics[2]`, "We do not give you a Melitian monk's own voice", which a fixer left as a horizon statement (see "same fault elsewhere").
- desert.dw.the-heart-and-the-spirit holds the Messalian line, as the world list says. I searched every vendored file this world's source records name. No ancient text in them ties the Homilies to the Messalian condemnation; only Mason's Introduction and Additional Note do. The hold is warranted.

## Dates to restore

None. No AD year or span was removed or changed in any of the eight records. Every `use_note.years` value is the same as at base.

## Rulings on the fixers' unsettled items

- desert.dw.the-heart-and-the-spirit, "We cannot say where they were written." (spoken): FAIR. The only place-related words are the Bodleian title, which the editor reports (Mason, lines 32-34 and 600-607): "First Epistle of our holy father Macarius the Egyptian to the Abbot Symeon of Mesopotamia of Syria". That names the addressee, not where they were written. No vendored ancient text says where. No change.
- Every other "Not settled" item in the eight notes files is a policy matter (dates resting on standard chronology; source record kind for desert.source.nepheros-archive; unvoiced divergence_notes; a possible new source record). These are listed below for the project lead, unchanged.

## Second read of unchanged records

None. The unchanged list (`desert_R2_unchanged.txt`) is empty.

## For the project lead

- Dates (left as they stood, per the fixers' brief): `use_note.years` in all eight records rest on standard chronology: marriage-ending and someone-like-me {419, 420}; melitian-power {330, 360}; never-settled {320, 430}; only-true-religion {313, 356}; strangest {269, 313}; the-heart-and-the-spirit {380, 430}; writings {270, 430}.
- Source record kind: desert.dw.melitian-power keeps its desert.source.nepheros-archive entry (kind unvendored) under the waiver. No such entry was added or removed in this set.
- Unvoiced divergence_notes in desert.dw.never-settled and desert.dw.writings still call the Apophthegmata bounded Inferential/Thin "per desert.source.apophthegmata-patrum's own unconditional bound", though that source record now says `kind: vendored` (Budge). The fixers left them, since they are not spoken.
- Possible new source record: Theodoret, Ecclesiastical History IV.10, on the Messalians (`npnf203`, line 13626). It would not by itself tie the Homilies to the Messalians.

## For the build thread: same fault elsewhere

- desert.core.desert, `thin_topics[2]`: "We do not give you a Melitian monk's own voice". It is contradicted by Bell, P.Lond. 1914 (Callistus's letter, lines 4686-4763), which desert.dw.melitian-power now voices. The desert.core.desert fixer flagged this in its notes.
- desert.source.bell-jews-christians-egypt, `work`: it calls the Pageus deputy appointment "P.Lond. 1918". The vendored file's running heads put that document under [1913] (lines 3675, 3793 and 3925 read "[1913] THE MELETIAN SCHISM"). desert.dw.melitian-power's locus correctly says P.Lond. 1913.
- Check whether any other record whose sources were edited in this pass shows the same license slip as findings 3 and 5. When a new `sources` entry was put just above an existing `license:` line, the license moved to the new entry.

## What was searched

- Diffs base to HEAD for all eight records; each record read whole in the working tree; each notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/desert/`.
- Palladius (`palladius_lausiac-history_clarke1918.txt`): lines 251, 331-337, 347, 355-357, 399, 405 (and a search of "by heart" and "seventy").
- Athanasius (`npnf204_athanasius-select-works-letters.xml`): Vita SS2-3 (31228-31300), SS47 (32380-32401), SS68 (32904-32912), SS79-80 (33130-33156), SS81 (33185-33202), SS89 (33445-33456), SS91 (33496-33510). Also every "Meletian/Melitian" line in the file. The Festal Letters lines 61704, 65556, 67486, 69374 and 71561 were checked for the "nothing we wrote tells of active persecution" limit. None tells of our side beating or driving them out. Line 65556 tells of Meletians "driven away" from the emperor's court "as calumniators", which is not persecution.
- Bell (`bell_jews-christians-egypt-meletian-papyri_1924.txt`): lines 3800-3925 (P.Lond. 1913) and 4675-4715 (P.Lond. 1914); the running heads.
- Ethiopic Rules (`pachomius_rules-ethiopic_schodde1885.txt`): header 1-130, Parts I-III (166-250), a search for "children".
- Budge sayings (`anan-isho_paradise-v2-sayings_budge1907.txt`): lines 98, 538-560, 1444, 1622.
- Cassian (`npnf211`): Institutes II.3 (17055-17090), Conference X.10 (36317-36404), Conference XIV.8 (38870-38892).
- Sozomen III.14 (`npnf202`, 31704-31712, 31748-31753); Socrates IV.23 (`npnf202`, 13536-13546).
- Evagrius Praktikos (`evagrius_praktikos_dysinger.txt`): 42, 43, 64 (lines 346-358, 441-444).
- Macarian Homilies (`macarius_fifty-spiritual-homilies_mason1921.txt`): header 28-36, 598-608, 2335-2344, 5055-5071, 6318-6325.
- Origen, Commentary on Matthew ch. 30 (`anf09`, 36203-36226).
- All of `cic/texts/` for "messal", "euchit" and "euchet". Among this world's mapped files, only the Mason edition (editor's notes) mentions it.
- Source records: kind, edition and rights for every source cited by the eight records.
- `records/desert/` for "my children", "line 250", Origen and Callistus, to look for the same fault elsewhere.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
