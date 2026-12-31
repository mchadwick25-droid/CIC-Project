# Desert full-read fix pass: independent review, round 1, part 9

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`.

VERDICT: REVISE. 2 blocking, 5 non-blocking. 0 dates to restore.

| Record | Sentences changed | Result |
|---|---|---|
| desert.story.antony-call | 6 (telling 1, absent_detail 3, modern_contrast 4 in 2 changes, not_for 1) plus status | Pass |
| desert.story.antony-secret-burial | 2 (text 1, absent_detail 1) plus status | Pass with non-blocking (findings 5, 6) |
| desert.story.antony-tomb-combat | 2 changes (text 2 sentences, modern_contrast 2 sentences) plus status | Pass with non-blocking (finding 4) |
| desert.story.antony-withdrawal | 8 changes (text 3, telling 1, absent_detail 2, modern_contrast 1, not_for 1), one sources entry added, plus status | Pass with non-blocking (finding 7) |
| desert.story.arsenius-flee | 3 (absent_detail 1, modern_contrast 2) plus sources locus and status | Revise (finding 1, blocking) |

Unchanged record read: desert.story.angel-hands-the-tablet (the only one in the unchanged list). Revise (finding 2, blocking; finding 3, non-blocking).

## Findings

1. BLOCKING. desert.story.arsenius-flee, `absent_detail`. Over-removal. Old words: "Arsenius's own career at the imperial court is told elsewhere in the tradition beyond this saying, but we vouch here only for the saying itself and its place in the tradition." New words: "Our sayings tell that he was in the palace, and that in the world he dressed more finely than anyone. We tell no more of his life at court here; we vouch only for these two sayings and the place our old men gave them." The notes hold "career at the imperial court" as told nowhere beyond these lines. But the very line the fixer cites says more. `cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt`, line 392 (Book the First, Chapter V, saying 165): "He lived in the world, in the palace, for forty years, in the days of Theodosius, the great king, who became the father of the Emperors Honorius and Arcadius, and he lived in Scete forty years". This is the source this record already cites (desert.source.apophthegmata-patrum, kind vendored). So the old claim that his life at court is told elsewhere in the sayings was supported, and the new sentence thins it to "in the palace" and fine clothes. The held claim in the notes is wrong. Fix: "Our sayings tell that he lived forty years in the palace, in the days of the great king Theodosius. In the world he dressed more finely than anyone. Here we vouch only for these two sayings and the place our old men gave them." The tutor role stays out (saying 165 does not give it; `not_for[2]` still holds).

2. BLOCKING. desert.story.angel-hands-the-tablet (unchanged), `modern_contrast`, sentences 2 to 4: "Palladius and Sozomen can be read as wrapping the angel and the tablet around a plain rule they knew from outside. The Ethiopic text shows the frame inside the document, as its first words. ... It is that this federation wrote its legislation as something received rather than drafted". The Ethiopic Part I is Palladius's own chapter in translation, not a separate witness that the federation framed its rule. `cic/texts/pachomius_rules-ethiopic_schodde1885.txt`, line 182, inside Part I: "these is Aphthonius, who is an old friend to me [i. e., Palladius], and is now the second to Pachomius in the cloister ... And to the region of Aspenos ... I came and saw cloisters and found three hundred men". Compare `cic/texts/palladius_lausiac-history_clarke1918.txt`, ch. XXXII, line 405: "Among them there was also the noble Aphthonius, who became my intimate friend, and is now second in the monastery ... One of these, with 300 monks, I found when I entered the city of Panopolis". The opening matches too: Schodde line 170, "In a place whose name is Tabennesis ... a superfluous abidance dost thou now live in the cave"; Palladius line 399, "TABENNISI is a place ... it is superfluous to remain sitting in your cave". Schodde's own introduction, line 148, says Palladius's list "corresponds in all the leading features, though not verbally, to the first part of the Ethiopic collection". So setting the Ethiopic text against Palladius as inside versus outside the document is not supported, and "this federation wrote its legislation" adds an authorship the text does not give. The record follows the vendoring header of the Schodde file (lines 51-59, "NOT merely Palladius' and Sozomen's packaging"); that header is the project's note, not Schodde's or Pachomius's word (see For the project lead). Fix: "A modern reader is used to an origin story being told about a document by other people, as a preface or a founder's legend. Palladius tells the angel and the tablet as the start of the rule's story. The Ethiopic rule opens with the same telling, in nearly the same words. In both, the rule comes as something received, not drafted. The point is not that the vision is more likely true. A reader who takes the frame for later decoration will miss what kind of authority the rule was given."

3. NON-BLOCKING. desert.story.angel-hands-the-tablet (unchanged), `absent_detail`: "No text of ours ... shows whether the rule was ever passed on without it." Jerome's Latin rule is vendored (`cic/texts/jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt`). Its own heading opens with no tablet: line 4521, "Qui fundavit conversationem coenobiorum a principio per mandatum Dei", and the precepts begin at line 4527, "Qui rudis in collectam sanctorum ingreditur". The angel appears only in Jerome's preface, lines 4344-4347: "juxta preceptum Dei, et angeli, qui ad eos ob hanc ipsam institutionem missus venerit". The record's next sentence already sets Jerome's rule apart, and that file has no source record in this world, so this is not a false limit against a mapped source. It could be stronger: "No text of ours dates that opening against the commands. Jerome's Latin rule is a different text: there the angel comes only in his preface."

4. NON-BLOCKING. desert.story.antony-tomb-combat, `tellable_as` (not changed in this pass, read for consistency with the changed `text`): "rising each time still standing". The changed text and the Vita say he lay unable to rise. `cic/texts/npnf204_athanasius-select-works-letters.xml`, lines 31476-31477: "And he could not stand up on account of the blows, but he prayed as he lay." He rises only after the light, line 31520: "Antony arose and prayed". Read as a figure for "not worsted" (line 31519) it is fair, but read plainly it clashes with the text beside it. Fix: "shut in a tomb, beaten by demons in the shape of beasts, and not overcome".

5. NON-BLOCKING. desert.story.antony-secret-burial, `sources`. `absent_detail` sentence 2 ("Jerome names Amathas and Macarius as Antony's disciples and says Amathas laid him in the grave") stands on `cic/texts/npnf206_jerome-principal-works.xml`, lines 29750-29752 ("Amathas and Macarius, two of Antony's disciples, the former of whom laid his master in the grave"), but desert.source.jerome-life-of-paulus (kind: vendored) is not in the record's `sources`. The sentence is true and was not changed in this pass. Fix: add the entry with locus "prologue (cic/texts/npnf206_jerome-principal-works.xml, lines 29750-29752)".

6. NON-BLOCKING. desert.story.antony-secret-burial, `modern_contrast` (unchanged sentence): "(SS92)". A section marker in a spoken field. Not untrue. Fix: drop "(SS92)".

7. NON-BLOCKING. desert.story.antony-withdrawal, `confidence.divergence_note` (unvoiced): "the inner mountain's own location (between the Nile and the Red Sea) are Doc_01 SS2.1's own claims". After this pass the spoken `text` places the mountain from Palladius ch. XXI SS1 (line 345: "It lay between Babylon and Heracles in the great desert that leads to the Red Sea, about thirty miles from the River"), and the new `sources` entry carries it. The note no longer matches what the record says. Dates in it stay. Fix: add "Palladius, ch. XXI, places the mountain in the great desert that leads to the Red Sea, about thirty miles from the river."

Checked and found sound in the changed records:
- antony-call: "three hundred acres" is the running text, npnf204 lines 31248-31249 ("three hundred acres ... productive and very fair"); "Egyptian" cubits is only in endnote 991, line 31250. absent_detail stands on lines 31238-31248 ("reflected as he walked how the Apostles left all ... as though ... the passage had been read on his account"). modern_contrast's last sentence stands on lines 31286-31287 ("he confirmed his purpose not to return to the abode of his fathers"). not_for[0] is true. No ranking or link added.
- antony-secret-burial: "He told them how to divide his few garments" stands on lines 33521-33525 ("And divide my garments. To Athanasius the bishop give one sheepskin and the garment whereon I am laid ... To Serapion the bishop give the other sheepskin, and keep the hair garment yourselves"). The new absent_detail limit is true: I searched npnf204, npnf206, Palladius (clarke1918) and Budge vols. 1-2 for Amathas, Amatas and the burial; none gives the two men's own account. Removing "the desert's most famous monk" removed a ranking no passage sets.
- antony-tomb-combat: new text stands on lines 31454-31458 ("Thus tightening his hold upon himself, Antony departed to the tombs, which happened to be at a distance from the village ... the other having shut the door on him, he remained within alone"). New modern_contrast stands on lines 31471-31474 ("asked him to carry him again to the tombs") and 31504-31506 ("Nor was the Lord then forgetful of Antony's wrestling, but was at hand to help him"). Taking out the martyrdom succession applies OG-51 correctly; the tomb episode (SS8-10) does not mention martyrdom. Held "abandoned" and "interior enemy": searched npnf204 SS8-10 and the whole file for "interior enemy", Budge vol. 1 line 647 (the Syriac tomb, "a tomb in the cemetery ... close by the village"); neither word is supported. Hold warranted.
- antony-withdrawal: new text sentences stand on lines 31454 (SS8), 31528-31529 (SS11, "still more eagerly bent on the service of God"), 31555 (SS12, "More and more confirmed in his purpose"), 32431-32450 (SS49). The Palladius placement is quoted fairly from line 345 and voiced as "later tellers", which is right (Palladius reporting Cronius). New absent_detail and not_for[1] are true. New modern_contrast stands on SS13-14 (lines 31565-31620) and SS50 (lines 32483-32486, "he cultivated a few pot-herbs, that he who came to him might have some slight solace after the labour of that hard journey"). "Withdrawal was not one act for Antony" rightly narrows a community-wide claim to one man. "Desert nomads" held: npnf202 Sozomen on Saracens (lines 14533-14591, 40219-40289) does not call them nomads; harmless removal in any case.
- arsenius-flee: new modern_contrast stands on lines 54, 56 and 2852 ("Because he was called by God to the monastery, and from the monastery to the cell"). Quotation marks taken off a misquote was right (line 54 reads "Arsenius, flee from men, and thou shalt live").
- Front matter in all five: no confidence mark raised; status provisional; body empty; `means` one sentence; `not_for` three or four lines; no record-talk words in changed emic fields (searched survives, reach us, evidence, attested, documented, preserved, record, source, kept, what we have).
- Consistency across the set: the old man near the village (antony-call, antony-withdrawal), the tombs "some way" from the village (tomb-combat, following the Greek), and the two attendants with Jerome's names (secret-burial, per OG-58) agree. No record in the set tells the martyrdom link or the Pachomian numbers.

## Dates to restore

None. No AD year, span or `use_note.years` changed in the five diffs. Divergence notes keep "c. 356-362", "c. 286", "c. 305", "c. 311-313" and "561" as before.

## Rulings on the fixers' unsettled items

- antony-call, telling speech as modern rendering of Ellershaw (lines 31245-31246, 31264-31265): fair; adds and drops nothing. Which convention binds tellings is the project lead's (below).
- antony-call, dates: policy, left (below).
- antony-secret-burial, telling speech ("Bury my body and hide it underground yourselves", lines 33519-33521): fair rendering. Convention: project lead.
- antony-secret-burial, Jerome source entry not added: supported sentence; missing entry is non-blocking (finding 5).
- antony-secret-burial, Palladius line 345 says both Macarius and Amatas buried him, Jerome says Amathas laid him in the grave: the record's absent_detail attributes the Amathas detail to Jerome by name and the text says "the two men" buried him. Supported; no contradiction.
- antony-secret-burial, "(SS92)" in a spoken field: non-blocking (finding 6).
- antony-tomb-combat, telling speech (lines 31492-31495, 31509-31519): fair rendering.
- antony-tomb-combat, divergence_note still names the martyrdom force: unvoiced field and it ties the material to an Inferential/Thin force. Fair; no change needed for OG-51.
- antony-tomb-combat, Greek "at a distance" versus Syriac "close by": the text follows the cited Greek, line 31455. Fair.
- antony-withdrawal, stale divergence_note on location: non-blocking (finding 7).
- arsenius-flee, telling speech (lines 54, 56): fair rendering.
- arsenius-flee, `sources` entry has no `license` key: pre-existing front-matter gap; non-blocking. Add `license: public-domain` (the source record calls Budge 1907 vendored and public domain by date).
- angel-hands-the-tablet, telling speech ("These prayers are few." for "Few are these prayers", line 176): fair rendering.
- angel-hands-the-tablet, Jerome's Latin rule unmapped: project lead (below).

## Second read of unchanged records

Only one record was in the unchanged list, desert.story.angel-hands-the-tablet, so I read it whole, sentence by sentence, against Schodde Part I (lines 166-184), Palladius ch. XXXII (lines 397-405), Sozomen III.14 as cited by the notes, and Jerome's Latin rule (lines 4300-4530). `text` and `telling` stand on Schodde lines 168-176 ("Thebaid" for "the province of Thebes" is fair). `modern_contrast` sentences 2-4 are faulty (finding 2). `absent_detail` could be stronger (finding 3). `use_note` is true to the passages.

## For the project lead

- The Schodde file's vendoring header (`cic/texts/pachomius_rules-ethiopic_schodde1885.txt`, lines 51-59) says the angel frame "is in the received text of the rule" and is "NOT merely Palladius' and Sozomen's packaging". Part I itself carries Palladius's first person (line 182, "an old friend to me [i. e., Palladius]"; "I came and saw cloisters"), matching Lausiac History ch. XXXII (lines 399-405). Records that rest on that header (angel-hands-the-tablet's `divergence_note` and `modern_contrast`, and any other that sets the Ethiopic text against Palladius) may need the same narrowing. The header is the project's text; whether to correct it is your call.
- Whether a story's `telling` may render quoted speech in modern English or must keep the vendored characters (raised in all six notes).
- Whether AD years from the standard chronology may be voiced (dates were left, as instructed).
- Jerome's Latin Regula (PL 23) has no source record in this world; registering it would let records cite it (raised in the angel-hands-the-tablet notes).

## For the build thread: same fault elsewhere

The notes name no other record outside the set with the same fault. Possible, not checked: desert.story.pachomius-founding and the pachomian-corpus source record may carry the inside-versus-outside contrast of finding 2.

## What was searched

- Diffs of all five changed records, base to HEAD; current working-tree records; the six notes files.
- Athanasius, Life of Antony, npnf204: SS1-4 (lines 31230-31292), SS8-14 (31450-31625), SS49-51 (32428-32505), SS89-92 (33484-33550); "fifteen years", "interior enemy", "arura".
- Jerome, Life of Paulus, npnf206 lines 29748-29753; Jerome's Latin Pachomian rule, PL 23 file, lines 4235-4535 and "angel" over lines 4300-7243.
- Palladius, Lausiac History (clarke1918): line 345 (ch. XXI), lines 397-405 (ch. XXXII), "Aphthonius".
- Budge vol. 2 sayings: lines 50-57, 392, 2726, 2850-2855. Budge vol. 1 (Syriac Life of Antony): line 647.
- Schodde, Ethiopic Rules: header lines 1-70, introduction lines 146-162, Part I lines 166-184.
- Socrates and Sozomen (npnf202): "Saracen".
- Source records: palladius-lausiac-history, apophthegmata-patrum, pachomian-corpus, jerome-life-of-paulus (kind and edition).
- The world file and the brief.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
