# Desert full-read fix pass: independent review, round 1, part 10

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`. Read-only review. Changed records: 4. Unchanged records: 2 (both read).

VERDICT: REVISE (2 blocking, 7 non-blocking; 0 dates to restore)

| Record | Sentences changed (spoken fields) | Result |
|---|---|---|
| desert.story.kellia-day | 3 (`text` 2, `absent_detail` 1 removed) plus `not_for` line, sources | REVISE (finding 1) |
| desert.story.pachomius-founding | 3 (`text` 2, `absent_detail` 1 removed) plus `not_for` line, sources | PASS WITH NON-BLOCKING (finding 3) |
| desert.story.sarapion-anthropomorphite | 4 (`text` 2, `telling` 1, `absent_detail` 1) plus `not_for` line | PASS WITH NON-BLOCKING (finding 4) |
| desert.story.virgin-who-hid-athanasius | 6 (`absent_detail` 2, `modern_contrast` 2, `means`, `not_for`) plus unvoiced fields | PASS WITH NON-BLOCKING (findings 5, 6, 7) |

## Findings

### 1. BLOCKING. desert.story.kellia-day, `text` (line 50) and `sources` (cassian-institutes entry, line 26-27)

Record words (`text`): "Each week, on Saturday and Sunday, we left the cell and went to the church for the synaxis: a vigil, worship, and a meal eaten together."

New locus: "III.8 - the weekly vigil (lines 18270-18300); III.12 - dinner and supper on Saturday and Sunday (lines 18468-18512)".

Why: the fixer grounds the weekly vigil and the shared meal of an Egyptian settlement on two chapters that Cassian sets in another place. Institutes Book III opens (npnf211_sulpitius-severus-vincent-lerins-cassian.xml, line 17781): "now we must speak of the services of Tierce, Sext, and None, according to the rule of the monasteries of Palestine and Mesopotamia". Line 17849: "And so in the monasteries of Palestine and Mesopotamia and all the East". Only III.2 is about "the Egyptians". III.8 (lines 18270-18300) speaks of vigils "arranged by the elders in the monasteries", and III.9 (lines 18348-18366) places the weekly vigil "throughout the whole of the East". III.12 (lines 18468-18512) also says the Saturday and Sunday supper is not for all: "nor are they all obliged to come to it, but it is only for strangers who have come to see the brethren, and those whom bodily weakness or their own inclination invites to it." So the locus misattributes the place, and "a vigil" at the weekly church gathering of the cells is left with no Egyptian passage. I searched the Syriac sayings (anan-isho_paradise-v2-sayings_budge1907.txt) and both Palladius files for Sabbath with night, vigil, watch, church and assembled. The nearest is sec. 105 (line 268), Arsenius praying alone "on the night of the Sabbath which would end in the dawn of Sunday", which is one man in his own abode, not a gathering.

What the Egyptian passages do give: Cassian III.2 (lines 17794-17816), "on Saturday and Sunday, when they meet together at the third hour for the purpose of Holy Communion"; Sozomen VI.31 (npnf202, lines 39708-39716), of Cellia, "They assemble together on the first and last days of each week"; Budge sec. 103 (line 262), "a brother in the Cells ... when the brethren were assembled in the evening he used to flee to his cell in order that he might eat nothing in the church"; Budge sec. 85 (line 226), "a congregation on the Sabbath, or on Sunday" with cups of wine.

Minimal fix. `text`: "Each week, on Saturday and Sunday, we left the cell and went to the church. We gathered for Communion and ate a meal together." `sources`: drop III.8 and III.12 from the Cassian locus; add a desert.source.sozomen-historia-ecclesiastica entry (VI.31, lines 39708-39716) and Budge sec. 103 (line 262) to the apophthegmata locus. If the vigil is kept, it needs an Egyptian passage, which I did not find.

### 2. BLOCKING. desert.story.sarah-answer (unchanged), `absent_detail` (line 38) and `telling` (line 37)

Record words (`absent_detail`): "This is one of a small number of sayings we keep under the name of an amma - genuinely thin material, not evidence of a fuller teaching that was left out. ... whether it was said on one occasion or came down detached from any, we cannot say." (`telling`): "A few sayings are kept under her name."

Why: the project lead's ruling of 2026-12-16 (WORLD_desert.md) says limit lines say what we tell, not what we hold or what survives, and the voice never speaks of its evidence as an archivist would. "sayings we keep", "not evidence of a fuller teaching that was left out", "came down detached" and "kept under her name" are archivist wording in emic spoken fields, and "evidence" is a record-talk word. The facts are true: Budge vol. 2 gives six sayings of Mother Sarah (lines 604, 620, 926, 1210, 1524, 2438), and sec. 525 (line 2438), "Mother Sarah used to say to her brethren, 'It is I who am a man, and ye who are women'", has no occasion.

Minimal fix. `absent_detail`: "We tell only a few sayings of an amma, and this is one of them. She speaks it to her brethren, with no visit or challenge around it. Whether she said it once, on one day, we cannot say." `telling`: "We tell a few of her sayings."

### 3. NON-BLOCKING. desert.story.pachomius-founding, `text` (line 45 field) and `divergence_note` (line 14)

Record words: "Palladius found the community numbering some seven thousand men across its houses, thirteen hundred in the first and greatest - a witness's own rough count, not a precise census."

This is supported (palladius_lausiac-history_clarke1918.txt, line 405: "amounting to 7000 men ... the first and great monastery ... has 1300 members"), and Sozomen III.14 gives the same two figures (npnf202, lines 31755-31760: "they reached to the number of seven thousand men. But the community on the island of Tabenna ... consisted of about thirteen hundred"). But Palladius also gives another figure in the same book: ch. VII (line 227), Arsisius "knew Pachomius of Tabennisi, a prophet and archimandrite over 3000 men". The rough-count caution is right; the `divergence_note` could say why. Fix (`divergence_note`, add): "Palladius also calls Pachomius archimandrite over 3000 men (ch. VII, line 227)."

### 4. NON-BLOCKING. desert.story.sarapion-anthropomorphite, `absent_detail` (line 60)

Record words: "or whether he was still at Scete the following year when Theophilus reversed course and the community's own learned monks were driven out."

The new Socrates entry supports Theophilus turning the simpler monks against Dioscorus and his brothers, but Socrates places the attack at Nitria, not Scete (npnf202, VI.7, lines 17563-17693): "went to Nitria where the monasteries are ... and armed the monks against Dioscorus and his brethren; who being in danger of losing their lives, made their escape with great difficulty." "the community's own learned monks", in a record set at Scete, reads as Scete's. Fix: "when Theophilus turned against the learned monks of Nitria and they were driven out."

### 5. NON-BLOCKING. desert.story.virgin-who-hid-athanasius, `absent_detail` (line 92)

Record words: "The Syriac also names the emperor Constantine where the Greek has Constantius."

The Syriac (palladius_paradise-v1-syriac_budge1907.txt, line 1119) first says "in the days of the Emperor Constantine the Less (i.e., Constantius)", then "until the death of Constantine". The Syriac's first name, "Constantine the Less", already points to Constantius; only the later mentions drop "the Less". The sentence as written suggests the Syriac means the elder Constantine. Fix: "The Syriac calls the emperor Constantine the Less, and later just Constantine, where the Greek has Constantius."

### 6. NON-BLOCKING. desert.story.virgin-who-hid-athanasius, `modern_contrast` (line 97, changed field)

Record words: "The story also takes things for granted about her, and the assumptions are the evidence".

"evidence" is a record-talk word, and this field was changed in this pass. Whether `modern_contrast` is spoken is open (see "For the project lead"). Fix: "The story also takes things for granted about her, and those things tell us the most".

### 7. NON-BLOCKING. desert.story.virgin-who-hid-athanasius, `divergence_note` (line 16, unvoiced)

Record words: "Sozomen (V.6) tells the same story, by his editor's note after Palladius."

The editor's note in Sozomen V.6 (npnf202, line 35621 area) is a bare cross-reference, "Pallad. H. I. 136; cf. Soc. iii. 4", not a statement that Sozomen drew on Palladius. The same chapter's heading reads "Athanasius, after having been Seven Years concealed in the House of a Wise and Beautiful Virgin", a third figure the note does not mention. Fix: "Sozomen (V.6) tells the same story later; his editor's note points to Palladius. Sozomen's chapter heading gives seven years."

### 8. NON-BLOCKING. desert.story.moses-leaking-jug (unchanged), `telling` (line 39)

Record words: "\"Come. All the people are waiting for you.\"", "\"What does this mean, father?\"", "\"my sins, running down behind me. I cannot see them.\""

Budge sec. 542 (anan-isho_paradise-v2-sayings_budge1907.txt, line 1160): "Come, for all the people are expecting thee"; "What meaneth this, O father?"; "[The sands are] my sins which are running down behind me and I cannot see them". These quoted spans of 3+ words do not match. The fixer of desert.story.sarapion-anthropomorphite made the same kind of quote indirect in this pass, so the two records now handle it two ways. Fix: make them indirect. "They sent the priest of the church to tell him that all the people were waiting for him." "Those who met him asked what it meant. He said the sand was his sins, running down behind him where he could not see them."

### 9. NON-BLOCKING. desert.story.sarah-answer (unchanged), `telling` (line 37) and `sources`

Record words: "In our speech, steadfast courage was called manly, and weakness womanly."

Fair, but its ground is not in `sources`. Palladius, Lausiac History ch. XLI (line 474), "certain women with manly qualities ... lest any should pretend that women are too feeble to practise virtue perfectly". Fix: add a desert.source.palladius-lausiac-history entry, ch. XLI, line 474.

### Checked and found sound (changed records)

- kellia-day: "the Psalms were recited constantly, or nearly so, alongside manual work" (Cassian III.2, lines 17808-17810, "meditation on the Psalms ... is never entirely omitted", among the Egyptians); "a dwelling of two or three rooms, sometimes with one room kept for prayer" (Palladius line 231, Amoun "made himself two round cells"; line 421, John of Lycopolis "three cells ... the third where he prayed"), fair under "a settlement like Kellia"; "Not every cell held one person living entirely alone" (line 225, "allowed to live alone, or with another, or with a number of others"). The removed limit "No passage we have supports a general note about spare or limited meals" was a false limit (Budge sec. 527, line 2442, "the small quantity of food which they ate"); removal right. The held "each with its own attached place of prayer" rests only on desert.source.kellia-excavations (kind unvendored); hold right. Front matter: status provisional, body empty, `means` one sentence, two `not_for` lines.
- pachomius-founding: "Pachomius lived at Tabennisi in the Thebaid" (line 399, "TABENNISI is a place, so-called, in the Thebaid, in which there lived a certain Pachomius"). The removed brother John, the nine and two houses, and the "several tellings of the Lives" line are held as the world brief directs; no vendored file with a desert source record names them (see "For the project lead" on Amélineau). Removing the desert.source.pachomian-corpus entry is sound; that record says `kind: vendored`, so it is not one of the waived unvendored-kind entries. Front matter sound.
- sarapion-anthropomorphite: "the opposite of what many simple monks believed" (Conference X.2, npnf211 lines 35962-36000, "with such bitterness owing to their simplicity and error"; Socrates VI.7, "Very many of the more simple ascetics asserted that God is corporeal"); "He used to picture God in a human shape when he prayed" (X.3, "which he used to set before himself in prayer"); the indirect cry in `telling` against X.3 ("Alas! wretched man that I am! they have taken away my God from me, and I have now none to lay hold of; and whom to worship and address I know not"); "Cassian does not tell what became of Sarapion afterward" is true (Sarapion appears in X.3-4 only). Front matter sound.
- virgin-who-hid-athanasius: "Athanasius' own writings do not mention it; Sozomen tells it later" (Sozomen V.6, lines 35621-35666); "the Greek telling of the same book says six years, as long as Constantius lived" (Clarke ch. LXIII, line 591, "she hid that most holy man for six years, as long as Constantius lived"); "a virgin in Alexandria" and "those who loved him" (Syriac line 1119, "he made an apology to those who truly loved him"; Clarke line 591, "his defence to his near friends"); `means` "a story Sozomen also tells". Front matter sound.

### Consistency

- kellia-day now says "on Saturday and Sunday"; desert.term.synaxis (not in my set) still says "came together from Saturday into Sunday" and "the weekly Saturday-to-Sunday gathering ... for vigil, worship, and a shared meal". The fixer called the "turn from Saturday to Sunday" wording a stretch here. The two records now tell the weekly gathering two ways.
- Quoted speech: sarapion's fixer made a non-matching quote indirect; moses-leaking-jug keeps modernized quotes (finding 8).
- The four changed records and the two unchanged records do not tell any one event against each other otherwise. None of them touches the eight thoughts, discretion, Origen's books, the Melitians, the Macarian homilies, Kellia's excavations as fact, Syncletica or Theodora. kellia-day keeps the martyrdom link out. pachomius-founding follows the brief: the Pachomian numbers now come from Palladius and Sozomen only, and "nine houses for men and two for women" and "brother John" are held. Neither record breaks OG-42, OG-50, OG-51, OG-58 or OG-60.

## Dates to restore

None. pachomius-founding kept "346" (moved into the kept sentence, not removed). sarapion-anthropomorphite kept "In the year 399", "In 399" and "the following year". In virgin-who-hid-athanasius the old `divergence_note` sentence "Athanasius' hidden years under Constantius were about six, not thirty" was replaced, but with the Greek text's own "six years" (Clarke line 591), not removed for resting on an editor's dating. `use_note.years` unchanged in all four.

## Rulings on the fixers' unsettled items

- kellia-day, `modern_contrast`: "This world's own record frames the same rhythm ... (desert.gravity.manual-labor)". Fair as content (Cassian X.24, lines 24215-24245, Paul burned his work "for the sake of purifying his heart"), but "record" as evidence and a record id are record-talk. If the field is spoken: "Our way framed the same rhythm as formation, not efficiency. The work was a discipline as much as a living."
- kellia-day, the desert.source.kellia-excavations entry (kind unvendored): a source-record kind matter; left for the build thread. No spoken sentence now rests on it.
- pachomius-founding, dates ("346", "decades after"): kept per the dates rule; not ruled.
- sarapion-anthropomorphite, dates ("399", "the following year"): kept per the dates rule; not ruled.
- virgin-who-hid-athanasius, `use_note.years` (388 to 420): unvoiced; kept per the dates rule.
- virgin-who-hid-athanasius, whether the voice may give the Greek's six years: policy, passed to the project lead unchanged. Note that `absent_detail` now voices both "thirty years" and "six years" while `not_for` says not to repeat the thirty years and the `divergence_note` says no record may count the years.
- virgin-who-hid-athanasius, `modern_contrast` "the assumptions are the evidence": wording fault, not a factual one; ruled in finding 6.
- moses-leaking-jug, modernized quotes in `telling`: not exact; make indirect (finding 8).
- sarah-answer, the manly and womanly sentence: fair, from Palladius ch. XLI (line 474); add the locus (finding 9).

## Second read of unchanged records

The set has two unchanged records; I read both, sentence by sentence.

- desert.story.moses-leaking-jug: every sentence of `text`, `telling`, `absent_detail`, `modern_contrast`, `means` and `not_for` against Budge sec. 542 (line 1160). Content sound; "gathered to judge him" is fair from "have come this day to judge". One wording fault: finding 8.
- desert.story.sarah-answer: every sentence against Budge sec. 525 (line 2438) and the other Sarah sayings (lines 604, 620, 926, 1210, 1524). "one of a few women our teaching tradition remembers by name" is fair (in Budge vol. 2 only Sarah is named as a mother; line 470, "Mother Sarâ", is likely the same woman). Findings 2 and 9.

## For the build thread: same fault elsewhere

- desert.term.synaxis: `senses.informational` "They kept vigil, worshiped at the church, and shared a meal", `use_note.means` "for vigil, worship, and a shared meal", and its Cassian locus "III.9 (the weekly Vigil as the Sabbath dawns throughout the East)" offered for Egypt. Same place problem as finding 1 (Institutes III is set in Palestine, Mesopotamia and the East, lines 17781, 17849).
- desert.source.pachomian-corpus `edition` says "LIVES - still no vendored edition", but `cic/texts/amelineau_histoire-de-saint-pakhome-annales-guimet-17_leroux1889.txt` is vendored (REGISTRY.yaml line 26482: the Bohairic Life with French, and the Arabic Life with French). No desert source record maps it.

## For the project lead

- Amélineau's French of the Coptic and Arabic Lives of Pachomius is vendored but mapped to no desert source record. It names Pachomius's brother: line 21541, "Lorsque Jean, le frère aîné de Pakhôme, apprit que Pakhôme était dans"; and lines 6068-6070, "Mais Jean fut troublé, il s'enfuit vers le rivage en criant à son frère ... Jean, penses-tu". If it is mapped, the held "brother John" in pachomius-founding could return on its ground. Under this pass's rule it is not an over-removal, because no desert source record names the file.
- virgin-who-hid-athanasius: may the voice give the Greek's six years, and does reporting that the tellings give thirty and six break the standing "No record may ... count the years"?
- Is `modern_contrast` spoken? Findings 6 and the kellia and sarapion `modern_contrast` lines ("This world's own record") turn on it.

## What was searched

- Diffs base to HEAD for the four changed records; all six records read whole in the working tree; the six notes files.
- Palladius, Lausiac History (Clarke): lines 225, 227, 231, 397-405, 421, 474, 589-591.
- Palladius, Syriac (Budge vol. 1): line 1119; grep for Sabbath with night, vigil, watch.
- Syriac sayings (Budge vol. 2): lines 164, 198, 226, 262, 268, 470, 604, 620, 926, 1160, 1210, 1500, 1524, 2438, 2442, 2810; grep for Sabbath with night, vigil, watch, church, assembled; grep for Mother and Amma.
- Cassian (npnf211): Institutes III.1-III.3 (lines 17781, 17794-17816, 17849), III.8 (18270-18300), III.9 (18348-18366), III.12 (18468-18512), X.24 (24215-24245); Conference X.2-4 (35962-36085).
- Socrates and Sozomen (npnf202): Socrates VI.7 (17563-17693); Sozomen III.14 (31740-31762), V.6 (35621-35666), VI.31 (39700-39716); grep for virgin, concealed himself, hid himself.
- Amélineau, Histoire de saint Pakhôme: grep for Jean and frère; REGISTRY.yaml entry.
- Source records: `kind` and `edition` of cassian-institutes, cassian-conferences, sozomen, socrates, palladius-lausiac-history, palladius-paradise-syriac, apophthegmata-patrum, kellia-excavations, pachomian-corpus. desert.term.synaxis read for consistency.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
