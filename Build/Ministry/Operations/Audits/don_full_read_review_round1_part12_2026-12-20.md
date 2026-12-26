# Review of the don full-read fix pass, part 12 (round 1)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-don`, HEAD `3fa0df13`, base `bf700a7e`. Changed records in this part: `don.figure.lucilla`, `don.figure.macrobius`, `don.figure.maximianus-martyr`, `don.figure.mensurius`. Unchanged records in this part: `don.figure.majorinus`, `don.figure.marcellinus`, `don.figure.marculus`, `don.figure.maximian-of-cebarsussi` (all four read a second time).

VERDICT: REVISE. 2 blocking, 3 non-blocking. Dates to restore: 0.

| Record | Sentences changed | Result |
|---|---|---|
| don.figure.lucilla | 1 spoken (bridge_line), 2 loci, body emptied | Pass |
| don.figure.macrobius | 1 spoken (bridge_line), divergence_note, 1 locus, body emptied | 1 blocking (divergence_note), 1 non-blocking |
| don.figure.maximianus-martyr | 2 spoken (bridge_line), divergence_note (2 changes), 1 locus, body emptied | Pass, 1 non-blocking |
| don.figure.mensurius | divergence_note (2 sentences), 1 locus, body emptied | 1 blocking (locus line range) |

## Findings

### 1. BLOCKING. don.figure.mensurius, `sources` (Optatus entry), new locus line range is wrong

Record words: "the summons to the palace and the failure to reach Carthage (cic/texts/optatus_against-the-donatists.txt, lines 200-202)".

What the lines hold (printed with `awk 'NR>=197 && NR<=207'`): line 200 is empty; line 201 is the chapter heading "XVII. Mensurius when summoned to the court entrusted the ornaments of the Church to certain seniors."; line 202 is empty. The cited words stand on line 203: "A rescript came back that unless Mensurius would surrender the deacon Felix, he should be himself sent to the palace. ... he was commanded to return, but was not able to reach Carthage." Line 203 is outside the given range. The fixer's notes cite "lines 200-202" and "line 202" for this same text, so the notes are off by one as well.

Minimal fix: change "lines 200-202" to "lines 201-203".

### 2. BLOCKING. don.figure.macrobius, `confidence.divergence_note`, an editor's heading is called the letter's own

Record words (changed in this pass): "Documented as author and audience - the letter's own heading and close name him and the congregation he is writing to".

What the lines hold, in `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`: the heading that names him, lines 1368 and 1371, "PASSIO MAXIMIANI ET ISAAC DONATISTARUM AUCTORE ... MACROBIO.", is the printed title of Migne's volume, not the manuscript's. The manuscript's own heading, lines 1380-1381, is "Incipit Passio SS, Martyrum Isaac et Maximiani, quie est 7 kal. septembris." It names neither Macrobius nor the congregation. Mabillon's note says the author is known from the end of the text: lines 1509-1511, "Scripserat autem Macrobius hanc epistolam ad plebem Carthaginis, ut ex fine hujus instrumenti constat." Only the close names him and the people of Carthage: lines 1930-1932, "Explicit (8) epistola beatissimi martyris Macrobi ad plebem. Karthaginis de passione martyrum Isaac. et Maximiani." The second version agrees (line 2608, "Explicit epistola beatissimi Martyris Macrobi ad ple-"; its title at line 2197 is again the editor's, "FRAGMENTUM EPISTOLAE MACROBII DONATISTAE").

Why: the sentence voices a later editor's heading as the letter's own. The field is not spoken, but the brief asks that an edited divergence_note be true to the passage.

Minimal fix: "Documented as author and audience. The letter's close names him and the congregation he is writing to, and he writes close in time to what he describes."

### 3. NON-BLOCKING. don.figure.maximianus-martyr, `sources` locus, the name Isaac stands only in the second version

Record words: "Isaac's death in prison and the vision that is his (lines 1626-1630, 1654-1692, 1762-1765)".

At line 1628 the first version's OCR reads "trusis, 1522c statim martyrii consummavit effectum" with no legible name. The name stands in the second version, line 2349: "rem trusis, Isaac statim martyrii consummavit effec-". The claim is true. The locus would be easier to check with "and line 2349" added.

### 4. NON-BLOCKING. don.figure.macrobius, the homonym guard left with the body

The removed body warned: "DO NOT CONFLATE HIM WITH THE MACROBIUS AUGUSTINE MENTIONS." The body had to be emptied, so the removal is by rule. No other record in the world now carries this guard. I searched `records/don` for "not.*macrobius" and "Macrobius.*Hippo" and found none. The bridge_line no longer calls him a bishop, which lowers the risk. The project lead may want the guard put in a field that is kept.

### 5. NON-BLOCKING. Consistency inside the changed records, fields left for the lead

- don.figure.macrobius: the bridge_line now says "The writer of a letter", but `names` (in-world) still says "Macrobius, our bishop, writing to his own people", the scholarly name says "Donatist bishop", and `dates.display` says "bishop over the Carthage congregation he addresses". See the ruling below.
- don.figure.mensurius: divergence_note now says "when he was summoned to the palace", but `dates.display` still says "left the city expecting exile". See the ruling below.

These are the lead's fields by rule. They are listed again under "For the project lead".

## Checks that passed (changed records)

- don.figure.lucilla, bridge_line "A rich woman of Carthage who, it was said, kissed a martyr's bone before communion." Optatus I.16, line 199: "It was said that she kissed a bone of some martyr or other----if he was a martyr----before she received the spiritual Food and Drink." The hedge matches the text and OG-32. The Optatus locus quote "it was said that she kissed a bone of some martyr" matches line 199 word for word. Range 197-199 starts on the I.16 heading (line 197). Correct.
- don.figure.lucilla, Gesta locus "the four hundred pieces of money ... lines 6198, 6576, 6776". Line 6198: "the four hundred pieces of money,40 that were given by the noble woman Lucilla"; line 6576: "'Do you know that the money was received from Lucilla?'"; line 6776: "'Did the people get any of the four hundred pieces of money, the gift of Lucilla?'". All three hold the cited words. The appendix is inside `optatus_against-the-donatists.txt`, as its source record's `edition` line says. (Line 6572, a witness's answer, has "pieces of silver" in this translation; the editor's note at line 6946 gives "folles". "Money" is right; matter 4 below.)
- don.figure.macrobius, bridge_line "The writer of a letter to the church at Carthage about two of their number put to death." Close at lines 1930-1931, "ad plebem Karthaginis". Isaac dies in prison (line 2349; first version line 1628), Maximianus is drowned alive (lines 1742-1743). Supported. The bridge_line no longer gives him an office the letter does not give.
- don.figure.macrobius, new locus "its close urging the readers to hurry after the two, who wait with arms stretched out from heaven (lines 1916-1932)". Lines 1918-1921: "Tendunt ad vos e celo jam brachia, opperientes tempus quo vobis occurrant. Properate graviter, concurrite pertinaciter ... accelerate quantocius". Inside the range.
- don.figure.maximianus-martyr, bridge_line "The day before, the letter says, he saw a crown, red as blood and bright as light, come down into his cup." Lines 1463-1471: "ante diem passionis ostendere. Nam fuerat ei pridie ... convivio ... ecce protinus se corona descendens intra calicis oras infudit ... sic splendido sanguineoque colore diffulgens". "Pridie" is the day before, not the night. The context from line 1437 ("elegit statim robustum de viris fortibus militem Maximianum") makes "ei" Maximianus. Supported, and told as the letter's.
- don.figure.maximianus-martyr, bridge_line "By the letter's account he was still alive when he was thrown into the sea." Lines 1742-1743: "proconsul ... jussit ... vivum pariter cum defuncto, marinis fluctibus mergi". Isaac was already dead (line 2349), so the living one is Maximianus. Supported. The old third sentence (he dreamed he fought the emperor) was contradicted: lines 2348-2353 and 1654-1692 give the combat dream to Isaac ("visionis ejus revelatio ... videbatur sibimet cum ministris Imperatoris habere certamen ... ipsum quoque imperatorem ... coronam ... capiti ejus imponere"). Removing it was right.
- don.figure.maximianus-martyr, divergence_note "The combat vision with the emperor in the letter is Isaac's, not his. Isaac died at once in prison so that his vision would not fail." Lines 2348-2351 (second version): "quibus in carcerem trusis, Isaac statim martyrii consummavit effectum; et, quod plus est, semel omnes carceres et corpus dimisit et mundum, ne in aliquo visionis ejus revelatio falleretur." A fair rendering of the purpose clause. "a named writer addressing a named congregation": supported by the close (lines 1930-1932).
- don.figure.maximianus-martyr, locus ranges 1437-1440, 1465-1474, 1654-1692, 1740-1744, 1762-1765: each printed; the cited words stand inside each; none begins in the item before (all inside the Passio Isaac et Maximiani, which begins at line 1380).
- don.figure.mensurius, divergence_note "the treasury entrusted to the seniors when he was summoned to the palace, the written inventory said to have been left with an old woman, and his failure to reach Carthage again. The schism begins over who replaces him, so he belongs to neither communion". Line 203: "he should be himself sent to the palace ... So he confided them to the care of some of the seniors ... an inventory, which he is said to have given to a certain old woman ... he was commanded to return, but was not able to reach Carthage." Line 205, heading of I.18: "The Consecration of Caecilian as Bishop of Carthage. The cause and the beginning of the Schism." Supported. Dropping "He dies before the schism exists" was right: Optatus does not say he died.
- All four: front matter. No confidence mark raised (`citation_specificity`, `evidentiary_weight`, `formation_confidence` same as at the base). These figure records carry no `use_note`, so no status line applies. Bodies are empty. License lines are untouched, there is one entry per source, and every entry has `source_id` and `locus`. No new source entry. No record-talk word was added to a spoken field ("the letter says" and "by the letter's account" are not on the list). No "modern", scholar's name or year after 439 in a spoken field. No new quoted span of 8 or more words in a spoken field.
- Scope: each new or changed locus cites `don.source.optatus-against-the-donatists`, `don.source.optatus-appendix-of-documents` or `don.source.passio-isaac-et-maximiani`. None of these three source records carries a scope limit, and the passages cited are the works their `work` lines name. No passage outside scope carries a sentence. None of the ten new opponent-text emic citations named in the brief is in this part.

## Dates to restore

None. The diff changes no AD year or span in these four records. The years at "c. 305-320", "320", "347-348", "311 or 312" stand as they were.

## Rulings on the fixers' unsettled items

- don.figure.lucilla, dates "c. 305-320", "the 320 proceedings", "a court six years later": dates rule. No ruling; left for the lead.
- don.figure.macrobius, in-world name "Macrobius, our bishop, writing to his own people" (a spoken name), scholarly "Donatist bishop", dates.display "bishop over the Carthage congregation he addresses": UNSUPPORTED by the letter. I searched lines 1368-1935 and 2197-2610 for "episcop", "sacerdo", "pastor": no hit about him. The only vendored line that calls him a bishop is Mabillon's note, lines 1496-1497: "Hujus auctor Macrobius Donatista et suorum in urbe Roma occultus Episcopus, de quo Gennadius" (an editor reporting Gennadius, who is not vendored, and placing him at Rome). The close calls him "beatissimi martyris Macrobi" (line 1930). Minimal true wording for the in-world name: "Macrobius, writing to his own people". For dates.display: "writer of the letter to the Carthage congregation". These are the lead's fields.
- don.figure.macrobius, dates "347-348", "fl. c. 347/348": editorial (file header lines 13-15; line 1935). Dates rule.
- don.figure.maximianus-martyr, dates.display "a layman of the Carthage congregation": UNSUPPORTED. The letter calls him "militem" (line 1438), a soldier of Christ, and never states his order. Minimal true wording: "a member of the Carthage congregation". Lead's field.
- don.figure.maximianus-martyr, dates "347-348": dates rule.
- don.figure.mensurius, dates.display "left the city expecting exile": UNSUPPORTED, and it disagrees with the record's own corrected divergence_note. Line 203: "he should be himself sent to the palace ... He went away and pleaded his cause; he was commanded to return, but was not able to reach Carthage." Minimal true wording: "summoned to the palace, he left the city and could not reach Carthage again". "dead by 311 or 312" and the scholarly "died away from his see": Optatus gives neither death nor year; dates rule for the year; the death itself is unsupported in the vendored text. Lead's fields.
- don.figure.mensurius, "through the Diocletianic persecution": standard chronology. Dates rule.

## Second read of unchanged records

I read all four unchanged records sentence by sentence.

- don.figure.majorinus. bridge_line "The bishop consecrated against Caecilian, the first man in our line. We remember him mostly for being made a bishop." Optatus line 229: "altar was raised against altar ... Majorinus ... was consecrated Bishop"; I.10 line 153 (per notes): "a Chair which had no existence before Majorinus himself". Fair. dates.display "a member of Lucilla's household": line 229. No finding. Years are dates-rule items.
- don.figure.marcellinus. bridge_line "He agreed that the name Catholic should follow the truth. Then he said the imperial rescript had already awarded it, and he was bound by it." `cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt`, act 94, lines 127523-127529: "Certum est post habitum conflictum eos Catholicos nuncupandos, apud quos veritas fuerit deprehensa. Ego autem etiam in hac parte formam necesse habeo sequi praeceptionis augustae, in qua Catholicos eos appellare dignata est." "Rescript" for "praeceptio augusta" is a fair rendering. No finding. "executed in 413" is not in any vendored text; dates rule.
- don.figure.marculus. bridge_line "A man who, the Passio says, had given up worldly advancement before the persecution found him." Lines 899-903: "statim mundanas literas respuens, forense exercitium et falsam saecularis scientiae dignitatem ... calcavit"; the persecution breaks out at line 934. "It tells that he was shown a cup, a crown and a palm shortly before he was thrown from a cliff." Lines 1108-1112 (the cup, crown, palm), 1124-1128 (the sentence comes before dawn), 1234-1235 ("in praeceps impulit martyrem"). No finding in the spoken fields. On the fixer's unsettled item, the fixer is WRONG that Novapetra is not in the vendored Passio: lines 990 and 1010-1011 read "statim eum secum ad castellum ... Novae-Petrae, quod ardui montis praecipitio et nomine et vicinitate conjunctum est" (the OCR has "Novz-Petrz"). So "killed at a cliff called Novapetra" is FAIR (the fort and the cliff share the name). A truer wording would be "killed at the cliff beside the fort of Nova Petra". "Vegesela" is in no vendored text I searched ("vegesel" in the pl8 file and in records): UNSUPPORTED; lead's field.
- don.figure.maximian-of-cebarsussi. bridge_line "The deacon whose supporters made him a rival primate against Primian in 393." npnf104 line 19493 (Letter 185.17): "ordained as bishop against bishop a certain deacon named Maximianus"; line 15508: "the twelve ordainers of Maximianus, as erecting an altar in opposition to their altar at which Primianus stands". Fair. "A council of three hundred and ten bishops condemned his party, in words about bodies that cannot find burial." Line 18842: "the followers of Maximianus ... condemned by the sentence of a Council of 310 bishops"; line 15875: "in that Council of yours, in which you condemned Maximianus ... 'they have not found so much as burial'". Supported, and both texts are in `don.source.augustine-answer-to-petilian` (no scope limit). "in 393": the year and the place Cebarsussi rest on the NPNF endnote (line 10836, "a synod was convened in 393 at Cabarsussis"); dates rule. On the unsettled item: dates.display "a deacon deposed by Primian" is UNSUPPORTED in Augustine's own words; only the endnote (line 10836, "the deacon Maximianus, who had been deposed by Primianus") gives it. Augustine says he "could not brook the control of his own diocesan" (line 19493). Minimal true wording: "a deacon at odds with Primian, his bishop". Lead's field.

## Matters several records tell (those this part touches)

- 3, Macrobius's letter. The passage bears out the fixers: the combat dream is Isaac's (lines 2348-2353, 1654-1692); the crown in the cup is Maximianus's (lines 1437-1471); "pridie", the day before (line 1465); Isaac died in prison (line 2349); Maximianus was sunk alive (lines 1742-1743). The letter does not call Macrobius a bishop; only Mabillon's note does (lines 1496-1497). Every record in this part now agrees with this except the names and dates fields of don.figure.macrobius (lead's fields, above).
- 4, money not silver. Gesta lines 6198, 6552, 6776, 6800 say "pieces of money"; the editor's note line 6946 gives "folles". Line 6572 has "pieces of silver" in one answer of the translation. don.figure.lucilla now says "money". Agrees.
- 8, the Maximianists. "310 bishops" rests on Augustine's text (line 18842), in scope. "Cebarsussi" and the years 393 and 394 rest only on NPNF endnotes (lines 10836, 10909). "Deposed" rests only on the endnote. Maximian "the deacon" rests on Augustine's text (line 19493).
- 14 and 16 are not told in this part's changed records. On 16, the Passio Marculi itself names the fort of Nova Petra beside the steep cliff (lines 990, 1010-1011); the account that "Novapetra rests only on editors' notes" is wrong.

## For the build thread: same fault elsewhere

- "The night before" for the cup omen still stands in don.story.macrobius-letter (line 72, and the recorded telling at line 103) and don.story.macrobius-letter-isaac-maximianus (line 61). The letter says "pridie" (line 1465). The telling may change "night" to "day" as a one-word fix.
- Macrobius as bishop: don.story.macrobius-letter ("Macrobius, a bishop of ours"; telling "Our bishop Macrobius"; divergence_note "Macrobius names himself") and don.story.macrobius-letter-isaac-maximianus ("A bishop named Macrobius"), as the macrobius notes list.
- don.dw.room-for-dissent line 86 now gives the dream to "his companion"; its locus (line 41) is right. I did not review that record.

## For the project lead

- Whether Macrobius may be called "our bishop" at all (in-world name, scholarly name, dates.display of don.figure.macrobius, and the two story records). The letter does not say it.
- Disagreements between corrected fields and fields kept for the lead: don.figure.mensurius dates.display "expecting exile" and "dead by 311 or 312" against the corrected divergence_note; don.figure.maximianus-martyr dates.display "a layman"; don.figure.maximian-of-cebarsussi dates.display "deposed"; don.figure.marculus dates.display "Vegesela".
- Whether to keep the Macrobius homonym guard (finding 4) in a field that is kept.

## What was searched

- `git diff bf700a7e 3fa0df13` for the four changed records; the whole working-tree text of all eight records; the eight notes files.
- `cic/texts/optatus_against-the-donatists.txt`: lines 197-207, 229, 5929-5946, 6198, 6552, 6570-6578, 6688-6692, 6774-6778, 6800, 6946; grep for "four hundred", "pieces of", "folles", "Lucilla".
- `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`: header lines 1-30; lines 728-736, 895-903, 930-935, 986-1013, 1105-1129, 1230-1237, 1366-1400, 1435-1475, 1490-1515, 1624-1693, 1738-1745, 1757-1766, 1914-1935, 2340-2356; grep for "Macrob", "Incipit", "episcop", "sacerdo", "pastor", "petra", "Nova", "castell", "vegesel".
- `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`: lines 10836, 10909, 15508, 15875, 18842, 19493; grep for "Cebarsus", "Bagai".
- `cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt`: lines 127520-127530.
- Source records: work, edition and scope lines of optatus-against-the-donatists, optatus-appendix-of-documents, passio-isaac-et-maximiani, lucilla-and-the-second-unnamed-woman, augustine-answer-to-petilian, passio-marculi, migne-pl11-collatio-carthaginiensis.
- `records/don` for "Novapetra", "night before", "dream", "emperor", "bishop" beside Macrobius, "deacon Felix", the Macrobius homonym guard, and the license lines carried by optatus-appendix-of-documents entries.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
