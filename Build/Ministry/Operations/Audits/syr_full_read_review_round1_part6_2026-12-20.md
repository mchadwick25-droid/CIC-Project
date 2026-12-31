# Review of the syr full-read fix pass, part 6 (round 1)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-syr`, HEAD `db7a083a2f9438d62af45883f0d5cc57f0918f46`, base `aeb86dcdc943a4d5455c239d1f830b43865761d9`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking findings; 2 dates to restore, one of them borderline; 0 faults in the second read)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| syr.gravity.diatessaron-normative | 1 (description, last sentence) | Pass |
| syr.gravity.heresiological-self-definition | description rewritten (3 old sentences into 10), manifestations[2], use_note.means, not_for[0], status | Pass with one non-blocking finding |
| syr.term.ewangeliyon-da-mhallete | 2 (senses.personal, senses.translational) | Pass |
| syr.term.mar | 7 fields (plain_meaning, four senses, quick_meaning, means), status | Pass with one non-blocking finding; one date to restore |
| syr.term.memra | 9 fields (plain_meaning, false_friend, four senses, quick_meaning, means, not_for[0]), status | Pass; one borderline date listed |

Every changed or added sentence was checked against the passage the notes give. Lines exist and say what is claimed. Quoted spans match. Later historians are voiced as later tellers. No confidence mark was raised. Status is provisional on every changed record. Bodies are empty on all five. Each `use_note.means` is one sentence. No `not_for` has more than three lines. No record-talk word, "modern", scholar's name or late year appears in an emic spoken field.

## Findings

### 1. syr.term.mar, senses.evidential (and sources[0]): over-removal of the colophon claim. NON-BLOCKING

Removed words: "a manuscript dated 512 calls the author of the Demonstrations 'Mar Jacob, the Persian sage'."

The fixer held it, saying it "stands only in the NPNF editor's introduction ... and Parisot's preface" and that "the colophon itself would be needed." The colophon itself is quoted, in Latin, in Parisot's description of the codices. That file has a source record here (syr.source.aphrahat-demonstrations-parisot).

- cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt, lines 3744-3747: "fecit et diligenter congessit sibi praestantissimum hunc thesaurum [librorum] Mar Iacobi, Sapientis Persae" (OCR "lacobi").
- Same file, lines 3770-3771: "Scriptum anno octingentesimo vigesimo tertio Graecorum, mense Canun posteriori (ianuario anni 510 post Christum)."
- Same file, line 3627: the second part of the volume was written "triginta et octo post annos" after the first, which line 3607 dates "septembri 474".

So a copyist's own words call the book the treasure of Mar Jacob, the Persian Sage. The year is the Greek year 823. Parisot's own conversion reads 510, though his "thirty-eight years" after 474 gives 512. The record still stands true without the claim. Its "revered teachers" rests now on Mar Ephraim in the Chronicle of Edessa alone. The record's first source entry now carries no kept sentence, and its locus says "per the edition's introduction."

Consistency: syr.figure.aphrahat, line 30, still says "'Mar Jacob, the Persian sage' in a manuscript dated 512". syr.source.aphrahat-select-demonstrations, line 16, says "a 510 CE colophon". The two records give the same colophon two years.

Minimal fix (senses.evidential, add): "A later copyist of Aphrahat's book calls it the treasure of Mar Jacob, the Persian Sage." Point sources[0] at the Parisot file, lines 3744-3747 and 3770-3771. Leave the year out until the lead rules on dates, or keep the old year as the dates rule says (see Dates to restore).

### 2. syr.gravity.heresiological-self-definition, description: "Aphrahat names Marcion and Mani only once, beside Valentinus, when he speaks of fasting that wins no reward. He never names Bardaisan." NON-BLOCKING

Both sentences are true as worded. Searched for Marcion, Manet, Manich, Valentin, Bardes, Bardai in the Parisot Latin of Demonstrations I-XXII, Hallock (Dem. II-VII), the NPNF Aphrahat, and Patrologia Syriaca I.2 (Dem. XXIII). The only names in Aphrahat's own text are at Parisot lines 9996-10002 (Dem. III.9). Every other hit is in an editor's preface or index.

But the sentence tells only of names. In Dem. XXIII.11 Aphrahat argues, without a name, against the teaching of two roots. cic/texts/patrologia-syriaca_pars1-t2-aphrahat-dem23-bardesanes-liber-legum-regionum-syr-lat_parisot-nau-kmosko1907.txt, lines 727-733: "ut in nihilum recideret artificium filiorum maligni, duas radices ponentium, alteram bonam, alteram malam ... haud dubium esset duas naturas creationi operam dedisse." The editor's index (line 44199) reads it so: "principia duo Manetis Aphraates refutat." This file is named by syr.source.aphrahat-demonstrations-parisot. A hearer could take the record to mean Aphrahat let Mani's teaching pass. The record also names Mani "with his two roots" two sentences before.

Minimal fix (add after "He never names Bardaisan."): "In another book he argues, without a name, against those who set up two roots, one good and one evil." Add the Dem. XXIII.11 locus to sources.

## Dates to restore

1. syr.term.mar, senses.evidential. Old words: "a manuscript dated 512 calls the author of the Demonstrations 'Mar Jacob, the Persian sage'." The year went out with the whole claim, held as resting on editors. The claim itself is supported (Finding 1). Note that the vendored Parisot gives "ianuario anni 510" for the same colophon (line 3771), while his count of 38 years after 474 gives 512.
2. Borderline. syr.term.memra, senses.evidential. Old words: "the developed verse-homily genre belongs to the fifth and sixth centuries, after this world's boundary". The span went out with a claim that rests on an unvendored work (Brock) and that is also a staged scheme. Restore only if the lead rules that both the span and the scheme may be voiced from that work.

## Rulings on the fixers' unsettled items

- syr.gravity.diatessaron-normative: none listed.
- syr.gravity.heresiological-self-definition, years 306-373: not a spoken sentence; left under the dates rule. Agreed.
- syr.gravity.heresiological-self-definition, not_for[2] ("rather than Ephrem's construction"): a guard line, not spoken. Policy; passed to the lead unchanged.
- syr.term.ewangeliyon-da-mhallete, senses.translational "The Scriptures largely yes": FAIR. Addai has the people come "to the reading of the Old and New Testament, of the Diatessaron" (cic/texts/addai_doctrine-of-addai.txt, line 65), and the clergy read "in the Old Testament and the New, and the Prophets, and the Acts of the Apostles" (same line). Nothing vendored with a source record here sets a canon against it.
- syr.term.mar, "Mar means 'my lord'" held: SUPPORTED REMOVAL under the standard. Searched every file the world's source records name for a gloss of Mar ("Mar (", "Mar =", "id est", "i.e.", "signif", "my lord", "dominus", "seigneur" near Mar). No gloss found. Policy (a lexicon source) passed to the lead.
- syr.term.mar, the Aphrahat source entry with no kept sentence: the claim it carried is supported by the Parisot colophon. Restore as in Finding 1.
- syr.term.mar, "410" from the Synodicon's dating: left under the dates rule. Agreed.
- syr.term.mar, spelling Marutha: FAIR. It matches syr.figure.marutha; Chabot's French "Marouta" is a transliteration of the same name.
- syr.term.memra, "A memra is a homily" on the NPNF gloss "Homilies (mimre), and Hymns (madrashe)" (npnf213, lines 12568-12569): FAIR as a rendering of the word, so long as it is never voiced as Ephrem's own word or as a claim about form. Whether an editor's gloss may carry a term's meaning is policy; passed to the lead.
- syr.term.memra, the held form claims: the removal of "poem in spoken couplets" was right and is more than warranted. The vendored Mitchell editor describes one of Ephrem's metrical discourses as "a stanza of eight lines of seven syllables each" (cic/texts/ephraim_prose-refutations_mitchell1912-1921.txt, line 2154) and says the Discourse on Virginity is "not in any regular metre" (line 2602). Neither fits "couplets". These are editor's notes and are not voiceable either way.
- syr.term.memra, record now thin; retrieve_when names Narsai and Jacob of Serug: not spoken. Agreed to leave.

## Second read of unchanged records

The unchanged list has two records, so both were read: syr.gravity.authority-ambiguity and syr.term.ihidaya.

syr.gravity.authority-ambiguity: no faulty sentence.
- Dem. XIV.1, "[nos] episcopi, presbyteri, diaconi, totaque ecclesia Dei" writing to Seleucia and Ctesiphon (Parisot, lines 33095-33111): supports the letter sentence and manifestation 1.
- Dem. XIV.25, "Quis timet Deum? sed magis: Quis est in ordinatione antiquior? ... Fratres nostri superbiunt titulis" (Parisot, lines 36245-36247): supports "Rank among our clergy was a sore point" and manifestation 3.
- Bar Hebraeus III, entry 10, "Papas ... catholicus", "convenerunt episcopi orientales, atque multas contra Papam istum ... congessere querelas", and "Referunt quidam eum ... depositum fuisse ... alii contra dicunt" (barhebraeus vol. 3, lines 1668-1680 and 1864-1884): supports the Papa sentence, voiced as later tellers.
- Entries 13-14, "Tum episcopi caput sibi constituere praetermiserunt", then after Julian's death "episcopi congregati Tamuzam elegerunt" (lines 2485-2489 and 2577-2588): supports manifestation 4.
- "his own writings never name his rank": searched the Parisot Latin, Hallock and the NPNF Aphrahat for "episcop" and self-descriptions; hits naming him bishop are in the editor's preface or a scribe's heading only. True.

syr.term.ihidaya: no faulty sentence.
- Dem. VI.4, "my beloved solitaries, who do not take wives", "Woman then ought to dwell with woman, and man to dwell with man", "it becomes him who takes up the yoke of Christ, to preserve his yoke in purity" (npnf213, lines 25835-25853).
- Dem. VI.6, "The Only Begotten Who is from the bosom of His Father shall cause all the solitaries to rejoice" (lines 25929-25930).
- Dem. VII.25, "those who themselves choose to become solitaries, sons of a covenant, and religious" (Hallock, line 62).
- Dem. VIII.23, "the Demonstration concerning Solitaries" (lines 26808-26811), and XXII.25, the sixth book "the exhortation for Monks" in the list (lines 28525-28531). The count of books makes it the sixth. Fair.
- Pearl Hymn II, "O solitary one, thou type exact of the Only-Begotten!" (lines 21879-21880). Quotes match.
- "He names no monastery for them and sends them to no desert": searched Parisot Latin for monaster, coenob, eremo, eremi, solitudin; Hallock and the NPNF Aphrahat for desert, wilderness, monaster, cloister, cell, hermit. Only biblical deserts. True.
- The NPNF English of Dem. VI.4 itself says "a monk or a saint" (line 25836). The record's warning that "monk can mislead" stands; this is the translator's word, not a fault.

## For the project lead

- Ephrem's Hymns against Heresies are vendored: cic/texts/ephraim_opera-syriace-latine-t2-sermones-adversus-haereses-syr-lat_benedictus1740.txt (Syriac and Latin). No source record in this world names the file. The fixer's notes say this text "would be needed" vendored; it is vendored but not linked. Its Latin at lines 116905-116921 has Bardaisan composing odes, bringing in new tunes, taking David as his model, and writing "Psalmos quinquaginta supra centum." With a source record, the held claim that Bardaisan himself made popular hymns (heresiological record) could be voiced in Ephrem's own words. Under the brief this is not an over-removal, since the file has no source record here.
- Whether an editor's lexical gloss may carry a term's meaning ("Mar means my lord", "a memra is a homily"). The memra record keeps one such gloss; the mar record dropped one for want of a vendored gloss.
- heresiological not_for[2] keeps a scholarly frame ("Ephrem's construction") in a guard line.
- The Parisot colophon year: the edition reads Greek year 823 as January 510, but its own "38 years after 474" gives 512. Records in this world give both years (see Finding 1).

## For the build thread: same fault elsewhere

- syr.voice.craft, line 57: "the Gospel as one woven story, not four separate books, as our church read it". The same exclusion the fixer removed from diatessaron-normative and ewangeliyon-da-mhallete.
- syr.core.syriac, formation_logic (line 59): "The Gospel is met as one continuous story, the Diatessaron harmony, not as four separate books." Same exclusion.
- syr.figure.aphrahat, line 30, and syr.source.aphrahat-select-demonstrations, line 16: the colophon given as 512 and as 510. Align with Finding 1.
- syr.figure.jacob-of-nisibis, line 46: "the 512 manuscript's" naming. Same year question.

## What was searched

- Diffs between base and HEAD for all five changed records; each record read whole in the working tree; each notes file read.
- Doctrine of Addai, line 65 (and line 221 editor note); Eusebius IV.29.6 (npnf201, lines 26420-26435, 26476-26480).
- Mitchell, lines 3, 403, 584, 640, 660, 664, 991, 1003, 1011, 1135; also for memr, mimr, metric, metre, meter, couplet (lines 2154, 2354, 2594-2602, 2654, 2680-2690).
- Aphrahat: Parisot Latin for Marcion, Manet, Manich, Valentin, Bardes, Bardai, Mar, sapiens Persa, monaster, coenob, eremo, solitudin; Parisot lines 2596-2615, 2908-2916, 3600-3790, 9988-10010, 33095-33111, 36240-36290. Patrologia Syriaca I.2 for the same names and for principi, radic (lines 715-790, 43313-43330, 44190-44202). Hallock for the same names, solitar, covenant, desert. NPNF213 Aphrahat portion and introduction for the same names and for monaster, cloister, cell, hermit.
- Sozomen III.16 (npnf202, lines 32076-32106).
- Synodicon, Synod of Isaac (lines 16490-16505, 16565-16575, 16680-16690); Chronicle of Edessa, lines 77, 103, 111, 119, 137, 139.
- A gloss of Mar ("my lord", "dominus", "seigneur", "id est", "i.e.") in npnf213, anf08, Parisot, Patrologia Syriaca I.2, Chronicle of Edessa, Mitchell, Addai, Synodicon, Palladius Paradise, Harris Odes, Hallock. None.
- "Mar Ephr", "Mar Aphr", "Mar Afr" in npnf213, Mitchell, npnf202, npnf203, both Palladius files, Chronicle of Edessa, anf08, Synodicon, Parisot. Only the Chronicle (lines 103, 137).
- NPNF213 lines 11170-11270 (editor's quotation of Ephrem on Bardaisan's psalms), 12560-12572, 12750-12760, 13214-13219, 13436-13450, 21874-21882, 22276-22296, 23825-23832, 25835-25853, 25926-25931, 26805-26812, 28520-28562.
- Benedictus 1740 Hymns against Heresies, header and lines 116905-116921.
- Bar Hebraeus vol. 3, lines 1668-1680, 1864-1884, 2485-2489, 2577-2588.
- All syr records for "four books", "not four", "my lord", "Harmonius", "hymnody", "flattens", "universal religion", "Aphrahat never", "512", "couplet", "memr".
- Not checked: the Syriac script in any vendored file (the OCR is unreadable), so whether Ephrem's "discourses" in Mitchell or Ebedjesu's "Homilies" are memre in Syriac could not be seen.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit e6f81dc3), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Dates listed to restore were put back as they stood before the pass, except where the fixer's notes say why not; whether such dates may be voiced is the project lead's open question, carried in this world's Open Gaps entry 70. Each record's notes file in `records_full_read_2026-12-20/syr/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in entry 70. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
