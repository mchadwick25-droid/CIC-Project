# Review of the don full-read fix pass, part 9 (eight force records)

Reviewer: independent Opus review, round 1

VERDICT: REVISE. 8 changed records read; 5 blocking findings (in 3 records), 4 non-blocking findings, 0 dates to restore, 0 unchanged records (the unchanged list for part 9 is empty).

Branch `claude/records-full-read-don`, diff `bf700a7e..3fa0df13`. Every record was read whole in the working tree, every changed sentence and locus was checked against the passage the notes give, and every new line range was printed.

## Table of changed records

| Record | Sentences or items changed | Result |
|---|---|---|
| don.force.diocletianic-persecution-traditio-demand | 6 spoken sentences, 1 manifestation, 4 source entries (3 new) | REVISE (findings 1, 4, 6, 9) |
| don.force.diocletianic-traditio-demand | 5 spoken sentences, 2 manifestations, 4 source entries (1 new) | REVISE (findings 2, 5, 6) |
| don.force.felix-accusation-majorinus-consecration | 4 spoken sentences, 2 manifestations, 2 loci | PASS WITH NON-BLOCKING (finding 7) |
| don.force.institutional-attrition | 1 manifestation, 1 locus | PASS |
| don.force.macarian-repression | 5 spoken sentences, 1 manifestation, 4 source entries (1 new) | REVISE (finding 3) |
| don.force.martyr-cult-commemoration | 3 spoken sentences, 1 manifestation, 2 source entries (1 new) | PASS |
| don.force.martyr-cult-confessor-memory | 3 spoken sentences, 1 manifestation, 2 new source entries | PASS |
| don.force.maximianist-fracture | 4 spoken sentences, 2 manifestations, 3 loci (1 new entry) | PASS WITH NON-BLOCKING (finding 8) |

Front matter in all eight: no confidence mark raised; `status`, `relations`, `canon_cells`, `name`, `divergence_note` untouched; bodies now empty. Force records carry no `use_note`. No record-talk word ("source", "record", "survives", "evidence", "attested", "documented", "preserved", "modern", "scholar") stands in any changed `name` or `description` (searched with grep). No new quoted span of 8 or more words. Every new `sources` entry carries `license: public-domain`, which is the only value other don entries for those sources carry (passio-donati-sermon 26, passio-isaac-et-maximiani 22, passio-marculi 24, acta-saturnini 8, petschenig csel51-53 3, optatus-against-the-donatists 57). No duplicate `source_id` in any record. No emic record newly cites an unvendored source; the unvendored `don.source.numidian-basilica-archaeology` entry in `don.force.martyr-cult-commemoration` stands as before under the waiver (count unchanged).

## Findings

### 1. BLOCKING. don.force.diocletianic-persecution-traditio-demand, `description`, paragraph 5

Words: "Our teaching on a pure ministry was first pressed through that charge."

Why: "first" is a new priority claim. It says our teaching on a pure ministry began with the traditor charge of 311/312. A vendored text with a source record in this world, inside that record's scope, sets the teaching earlier. Cyprian, Epistle 67 (ANF numbering), `cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml`, lines 37509-37513: "a people obedient to the Lord's precepts, and fearing God, ought to separate themselves from a sinful prelate, and not to associate themselves with the sacrifices of a sacrilegious priest". The source record `don.source.cyprian-epistles` licenses it for exactly this inheritance: "the Cyprianic rigorist tradition -- rebaptism theology, ministerial-purity concerns -- this world's direct doctrinal and institutional inheritance, not an invention at 311/312." The passage the fixer gives (Optatus I.19, lines 213-217) supports the charge being pressed at Caecilian's consecration. It says nothing about when the teaching began.

Minimal fix: "When we parted from Caecilian, we pressed our teaching on a pure ministry through that charge."

### 2. BLOCKING. don.force.diocletianic-traditio-demand, `description`, paragraph 5

Same words, same passages, same reason as finding 1 (this is the emic twin). Minimal fix: the same sentence as in finding 1.

### 3. BLOCKING. don.force.macarian-repression, `description`, paragraph 4

Words: "An earlier persecution, under Leontius and Ursacius, had already brought a text of remembrance: the sermon on the Passio Donati."

Why: "had already" is a new claim that the sermon was written before the Macarian repression. No passage says when the sermon was written. The sermon sets the events at Carthage under Leontius and Ursacius (`cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`, lines 326-328: "Res apud Carthaginem gesta est Caeciliano ... instante, assentiente Leontio comite, duce Ursatio"). Mabillon's note dates the events, not the writing ("Videntur itaque, quae hic referuntur contigisse circa annum 340, aut paulo post, certe antequam Macarius mitteretur in Africam", same file, lines 184-186). The sermon itself keeps the persecution's name in memory "usque in finem" (lines 536-537: "persecutionis etiam Caecilianensis usque in finem memoria prorogatur"), and Mabillon reads this as a later naming ("Nam et postea persecutio ista vocatur Caecilianensis", line 168). The world file records the sermon's dating as Contested with neither date adopted. The old words ("An earlier one, under Leontius and Ursacius, brought the sermon") did not set the order of writing.

Minimal fix: "An earlier persecution, under Leontius and Ursacius, also gave us a text of remembrance: the sermon on the Passio Donati."

### 4. BLOCKING. don.force.diocletianic-persecution-traditio-demand, `sources`, the new `don.source.passio-marculi` entry

Words: "the Macarian persecution told as a dire contest declared on the Church, to force union with the traditores (monumenta-vetera-donatistarum_migne-pl8.txt, lines 956-961)".

Why: the range is off by one line. Line 956 is blank. The words run from line 957 ("eodem ) scilicet Macario et Paulo, execrandum pror-") to line 962 ("cogeretur. Sed Macarius ..."). "cogeretur", the verb that carries "to force", stands on line 962, outside the cited range. The range does not begin in an earlier chapter.

Minimal fix: "lines 957-962".

### 5. BLOCKING. don.force.diocletianic-traditio-demand, `sources`, the new `don.source.passio-marculi` entry

Same locus, same wrong range "lines 956-961", same reason as finding 4. Minimal fix: "lines 957-962".

### 6. NON-BLOCKING. Both Diocletianic records, `description`, paragraph 6 (persecution-traditio-demand) and paragraph 5 (traditio-demand)

Words: "It also taught us to see persecution as a war declared on the church."

Why: the passages bear out the wording of war but not "taught us". The Acta Saturnini says the devil declared war on Christians (`monumenta-vetera-donatistarum-303-340_migne-pl8.txt`, lines 1290-1291: "Temporibus namque Diocletiani et Maximiani bellum diabolus Christianis indixit"). The Passio Marculi says a dire contest was declared on the Church (`monumenta-vetera-donatistarum_migne-pl8.txt`, lines 957-958: "execrandum prorsus ac dirum Ecclesiae certamen indictum est"). "Taught us" adds a causal link from the first persecution to how we later spoke. Also, the Acta Saturnini's own source record marks its transmission as contested (Donatist or Catholic). The sentence is fair in substance, so this is not blocking.

Minimal fix: "We told this persecution as a war declared on the church."

### 7. NON-BLOCKING. don.force.felix-accusation-majorinus-consecration, `description`, paragraph 4

Words: "whose claim over the church we came to refuse."

Why: the passage given is Donatus of Carthage's question in 347 (Optatus III.3, `optatus_against-the-donatists.txt`, line 1904: "'What has the Emperor to do with the Church?'"). After that, we still turned to emperors. Optatus II.16 tells Julian's edict (line 1063). Another record in this set says the 390s were "another time we turned to the state's power". "Came to refuse" can read as a settled refusal ever after. Nothing in it is false, so this is not blocking.

Minimal fix: "whose claim over the church Donatus would later refuse."

### 8. NON-BLOCKING. don.force.maximianist-fracture, `sources`, the new `don.source.petschenig-scripta-contra-donatistas-csel51-53` entry

Words: "Breviculus collationis, third day, ch. IX.18 to X.19 (... lines 64407-64413)".

Why: the cited words ("ibi commemorata est etiam causa Maximianistarum totiens iam illis obiecta", lines 64408-64409) stand inside the range, and the range lies inside IX.18 (which begins at line 64372). But X.19 begins at line 64415, after the range ends. So the chapter label claims more than the lines show.

Minimal fix: "ch. IX.18 (... lines 64407-64413)". Or keep "to X.19" and give "lines 64407-64417".

### 9. NON-BLOCKING. don.force.diocletianic-persecution-traditio-demand, `sources`, the new `don.source.acta-saturnini-abitinian-martyrs` entry

Words: "no share in heaven with those who commune with traditores ... (lines 2211-2213 ...)".

Why: the sentence ends on line 2214. Line 2213 reads "nicaverit, nobiscum partem in regnis. celestibus. von", and "habebit" stands on line 2214.

Minimal fix: "lines 2211-2214".

## Dates to restore

None. The diff changes no AD year and no span in these eight records. "303 to 305", "314", "311 or 312", "about 313", "393", "394", "394 to 398", "347 and 348", "411", "439" and "c. 405-406" all stand as before. `don.force.martyr-cult-confessor-memory` keeps "the twelfth of March" and now names it as Mabillon's (lines 124-125: "Sermo est habitus 4 Idus Martii in solemni et anniversaria commemoratione"). That is a day, not a year, and it is attributed correctly.

## Rulings on the fixers' unsettled items

- don.force.diocletianic-persecution-traditio-demand and don.force.diocletianic-traditio-demand, the years 303-305 and 314: the dates rule applies, so they stay. They are not contradicted: Optatus III gives "the second persecution under Diocletian and Maximian", and the Gesta apud Zenophilum is dated "In the consulate of Diocletian the Eighth, and Maximinian the Seventh" (line 6024).
- Both Diocletianic records, the Acta Saturnini cited as our text: this is a policy question (see For the project lead). The sentences that rest on it are fair in substance.
- don.force.felix-accusation-majorinus-consecration, the years 311/312 and c. 313: the dates rule applies, so they stay. "Aptungi" against "Autumna" (line 207) and "Aptunga" (line 5485): this is a name form, not a spoken claim, so it is fair as the world's form.
- don.force.institutional-attrition, the years 411 and 439: the dates rule applies, so they stay. "Under Vandal and then Byzantine rule" (a manifestation, not a spoken field for a force record; see `engine/m1/spoken_fields.py`, where a force speaks only `name` and `description`) is fair. Gregory's letter of 592 (Turchi Ep. LXXXII, `gregory-great_epistolae-selectae_turchi1907.txt`, lines 11713-11714: "Donatistarum heresim pro peccatis cotidie dilatari") shows the movement alive in Byzantine Africa. The Vandal years are inferred between the law of 412 and that letter.
- don.force.macarian-repression, the years 347 and 348: the dates rule applies, so they stay.
- don.force.martyr-cult-commemoration, the numidian-basilica waiver entry: it stays, under the waiver.
- don.force.martyr-cult-confessor-memory, the twelfth of March: supported as Mabillon's word (lines 124-125), and correctly named as his.
- don.force.maximianist-fracture, "the deacon Maximian": the in-scope texts carry "deacon" only in the NPNF translator's note (`npnf104`, line 10836: "Listening to the complaint of the deacon Maximianus, who had been deposed by Primianus"). The Latin that gives it, Contra Cresconium, is licensed for presence only. This is a policy question, so it goes to the project lead, as the fixer asked.
- don.force.maximianist-fracture, "Cebarsussi" and "Bagai": the same holds. In the in-scope NPNF texts both names stand only in notes (`npnf104`, lines 10836, 10909, 15507, 18844). Augustine's own text gives the facts: the Maximianists "condemned the said Primianus, ordained another bishop in opposition to Primianus" (line 15530), and "a Council of 310 bishops" condemned them (line 18842). The sentences are true in substance. Whether the place names may be voiced is for the project lead.

## Second read of unchanged records

None was possible: `don_R9_unchanged.txt` is empty.

## Matters several records tell (those this set touches)

- Item 1, appeals to imperial power: Optatus bears out more than three. I.22 (lines 255-265) gives the petition for judges from Gaul. I.25 (lines 283-285) says "Yet Donatus thought well to appeal." III.1 (line 1836) says "it was in consequence of his appeal that an attempt was made to enforce unity". II.16 (line 1063) gives Julian's edict. Augustine, Answer to Petilian II.58.131-132 (lines 17028-17035) gives the proconsul's edicts against the Maximianists. `don.force.maximianist-fracture` now reads "another time", which agrees with this. No record in this set still says "three times".
- Item 8, the Maximianists: the in-scope texts bear out condemnation by a council of 310 bishops (line 18842). They also bear out a later return with those whom Felicianus and Praetextatus had baptized, "without being again baptized" (line 15521). On Baptism I.1.2 bears out that neither baptism nor ordination was repeated for Felicianus (lines 10830-10838). No text in scope makes "ordain again" our rule, and no record in this set says it. No text in scope quotes a Cebarsussi sentence, and the record no longer says one is quoted. For "Cebarsussi", "Bagai" and "the deacon", see the rulings above.
- Item 11, the Passio Donati sermon: the sermon's ch. IX (line 541: "anniversalis dies religiosa devotione non immerito celebratur") bears out "we keep the day". Ch. I (lines 247-248: "anniversaria solemnitate leguntur") bears out yearly reading of acts of persecution. The basilica "intra cujus parietes et occisa et sepulta sunt corpora numerosa" (line 535) bears out a place of burial. Both martyr-cult records now tell this one way and do not say the sermon itself was read every year.
- Item 12, how many persecutions: this set tells three (Diocletian; Leontius and Ursacius; Paul and Macarius). That agrees with the sermon (lines 326-328) and with Optatus's list of Leontius, Ursacius, Macarius (lines 1832). No record in this set says "two".

## For the project lead

- Whether "Cebarsussi", "Bagai" and "the deacon" may be voiced when only translators' notes and an out-of-scope Latin text (Contra Cresconium) carry them (`don.force.maximianist-fracture`, `description` paragraph 1 and paragraph 3, `manifestations` 1 and 2).
- Whether the Acta Saturnini, whose source record marks its transmission as contested, may carry sentences voiced as ours (`don.force.diocletianic-traditio-demand`, emic; its etic twin also cites it).
- Possible widening, to confirm: `don.source.petschenig-scripta-contra-donatistas-csel51-53` names the whole of CSEL 51 and 53 in its `work` line with no "only". But its body says it stands behind four works (Contra Cresconium, Contra epistulam Parmeniani, the Psalmus, Contra Gaudentium), and the Breviculus collationis is not among them. This pass cited the Breviculus through it in `don.force.maximianist-fracture` and in `don.contested.bishop-count-411-conference`. I judged the citation inside the `work` line's scope and did not count it as a finding.
- `divergence_note` and `name` were left by rule. `don.force.maximianist-fracture` `name` still reads "(393-398)", and `don.force.macarian-repression` `name` still reads "(347-348)". Both agree with their descriptions; no disagreement to report.

## For the build thread: same fault elsewhere

None from these notes. The fixer reported no fault outside the set. The two new wrong ranges and the two "first pressed" sentences appear only in records of this set (grep of `records/don` for "956-961" and "first pressed through that charge").

## What was searched

- Each record: `git diff bf700a7e 3fa0df13`, the working-tree file, and its notes file under `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/`.
- Source record scope: `grep -n "^work:\|^kind:\|ONLY\|only"` and the bodies of the source records for optatus-appendix-of-documents, optatus-against-the-donatists, acta-saturnini-abitinian-martyrs, passio-marculi, passio-isaac-et-maximiani, passio-donati-sermon, turchi-gregorii-magni-epistolae-selectae, augustine-on-baptism-against-the-donatists, augustine-answer-to-petilian, augustine-contra-cresconium, petschenig (both ids) and cyprian-epistles.
- Lines printed and read:
  - `optatus_against-the-donatists.txt`: 205-229, 250-266, 281-285, 690-698, 1063, 1832-1846, 1898-1904, 5530-5545, 6024-6058, 7330-7338.
  - `monumenta-vetera-donatistarum-303-340_migne-pl8.txt`: 1288-1304, 2209-2214, 2270-2284.
  - `monumenta-vetera-donatistarum_migne-pl8.txt`: 103-130, 140-215, 230-250, 322-330, 533-543, 874-894, 950-963, 1298-1314, 1366-1384, 1490-1512, 1644-1649.
  - `npnf104_augustine-anti-manichaean-anti-donatist.xml`: 10828-10840, 10904-10914, 15504-15531, 17028-17035, 18776-18777, 18842. Also a grep for "Bagai", "Cebars" and "Cabars".
  - `anf05_hippolytus-cyprian-caius-novatian.xml`: 37500-37525.
  - `gregory-great_epistolae-selectae_turchi1907.txt`: 11649-11670, 11700-11716.
  - `augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt`: 64372-64416.
- Spoken fields of a force record: `engine/m1/spoken_fields.py` (`name` and `description` only).
- License values and duplicate entries: grep across `records/don`.
- Record-talk and "modern" words in changed spoken fields: grep of each record's `name` through `description`.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
