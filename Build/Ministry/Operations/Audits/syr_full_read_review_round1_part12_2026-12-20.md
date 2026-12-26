# Syriac world, full-read fix pass: review round 1, part 12

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-syr`, HEAD `db7a083a2f9438d62af45883f0d5cc57f0918f46`, base `aeb86dcdc943a4d5455c239d1f830b43865761d9`.
Set: the five honest-limit records, `syr.voice.craft` and `syr.core.syriac` (changed). No records were listed as read and left unchanged.

VERDICT: REVISE. 3 blocking findings, 6 non-blocking findings, 0 dates to restore.

| Record | Sentences changed (per notes) | Result |
|---|---|---|
| syr.limit.f5-enslaved | 6 | Pass with non-blocking (findings 6, 7) |
| syr.limit.f5-women-own-words | 1 (review field only) | Pass |
| syr.limit.marriage | 4 | Pass |
| syr.limit.ritual-sequence | 5 | Revise (finding 1) |
| syr.limit.what-must-one-do | 5 | Pass |
| syr.voice.craft | 10 | Pass with non-blocking (findings 5, 8, 9) |
| syr.core.syriac | 6 | Revise (findings 2, 3, 4) |

## Findings

### 1. BLOCKING. syr.limit.ritual-sequence, `statement`: a false limit on "who stood where"

Record words: "Beyond such pieces, no text of ours tells how a whole morning went: who stood where, and what was said in what order."

The Synod of 410 is inside this world's years (world core: "They close with the Synod of Seleucia-Ctesiphon in 410"), and it has a source record (`syr.source.synodicon-orientale-chabot`). Its Canon XV says where the clergy stand during the Sunday service. `cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt`:
- lines 17279-17285: "Le dimanche, en présence de l'évêque, il fera la proclamation dans la chaire de proclamation des diacres, il lira l'évangile ... il fera asseoir les prêtres sur leurs sièges, et il se tiendra lui-méme à la tête des diacres, à son rang, quand l'évêque siégera sur son trône. Dans le temps de l'office, il placera aux portes les sous-diacres ... il fera donner les livres aux lecteurs."
- lines 17351-17357: priests are to be "sur les sièges au moment de la prière, où devant l'autel au moment de loblation"; each deacon is to be "parmi le peuple, au rang des diacres", and goes up to the pulpit to read when the archdeacon tells him.
- line 17258 (Canon XIII): "loblation pure et sainte sera offerte dans toutes les églises sur un seul autel".

This is the very detail the sentence says no text gives. The fixer's search terms were English only ("baptism, baptize, seal, chrism, oblation, service, ordinance, reading"), so the French Chabot was not reached. The claim "no book of our own that lays out an order of worship from first to last" still stands: the canons give places and duties, not a full sequence.

Minimal fix: "Beyond such pieces, no text of ours tells how a whole morning went from first to last. Only at the very end of our years did the synod of 410 say where the clergy took their places. The archdeacon read the Gospel and stood at the head of the deacons. The priests sat in their seats, and the subdeacons kept the doors." Add the synod (lines 17275-17290, 17351-17357) to `sources` and `why_sources_cannot_answer`. Change not_for line 1 to "a claim that tells a whole service step by step, from first to last".

### 2. BLOCKING. syr.core.syriac, `thinness`: the 373-410 limit is still false

Record words: "For the years 373-410 we hold little more than the city chronicle's short notices of bishops, churches built and a few events."

The record's own source locus cites the Chronicle's "Arian expulsion and return". Entries 31 and 33 date it to Elul 684 and Canun 689, which is 373 to 378 (`cic/texts/chronicle-of-edessa_cowper.txt`, lines 105 and 109). Later tellers with syr source records tell that same time at length:
- Theodoret HE IV.14-15, `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 13916-14055. The title reads "Of the persecution which took place at Edessa, and of Eulogius and Protogenes, presbyters of Edessa". It tells how "The whole population had abandoned the city, and were assembled in front of the town" (line 13948), how Eulogius and Protogenes "were relegated to Antinone" (line 14011), and how Protogenes taught there.
- Socrates HE IV.18, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 13194-13261: "Events at Edessa: Constancy of the Devout Citizens, and Courage of a Pious Woman".
- Sozomen HE VI.18, same file, lines 38426-38482.
- Socrates HE VII.8, same file, lines 19126 onward: Maruthas' embassy to the Persian king.
- The acts of the 410 synod (Chabot lines 16074-17690).

The world's own `syr.gravity.persecution-endurance` already cites Theodoret IV.14-15 for this. "Little more than the chronicle's short notices" is contradicted. The `thin_topics` note ("thin on daily life") can stay.

Minimal fix: "For the years 373-410 we hold the city chronicle's short notices of bishops, churches built and a few events. Later tellers add how the people of Edessa held firm when the emperor drove out their bishop, and how their priests were sent into exile. They also tell of the envoy who helped open the way to the synod of 410."

### 3. BLOCKING. syr.core.syriac, `cautions` 1: Ephrem's charge is misstated

Record words: "Our poet charges that he taught the body returns to its dust, and that it was souls our Lord raised up."

`cic/texts/ephraim_prose-refutations_mitchell1912-1921.txt`, line 1940: "BARDAISAN, lo, declares--that even without the sin of Adam--the Body would turn to its dust". The charge is that bodily death is natural and not the result of Adam's sin. Every Christian in this world held that the body returns to its dust, so the shortened sentence names no charge at all. Ephrem's real point is lost. (Line 2122 on souls is rendered correctly.)

Minimal fix: "Our poet charges that he taught the body would return to its dust even if Adam had not sinned, and that it was souls our Lord raised up."

### 4. NON-BLOCKING. syr.core.syriac, `thinness`: "twenty-three" was over-removed

Old words: "Aphrahat's twenty-three Demonstrations come next." New words: "Aphrahat's Demonstrations come next."

The fixer said the twenty-third rests on a file "which no syr source record names". That is not so. `records/syr/source/syr.source.aphrahat-demonstrations-parisot.md`, lines 57-63, says: "Demonstration XXIII (De acino) is not in this file. It is in cic/texts/patrologia-syriaca_pars1-t2-aphrahat-dem23-bardesanes-liber-legum-regionum-syr-lat_parisot-nau-kmosko1907.txt". That file has "Aphraatis Demonstratio XXIII." (line 215) and "DEMONSTRATIO XXIII / DE ACINO" (lines 247-250). `syr.figure.aphrahat` (`dates.floruit`) also gives "23 dated August 345". The two records in this world now disagree. XXII.25's twenty-two alphabetic discourses do not conflict with a later twenty-third.

Fix: restore "Aphrahat's twenty-three Demonstrations come next."

### 5. NON-BLOCKING. syr.voice.craft, `voice_and_stance`: the record contradicts itself on whose poet Ephrem is

Line 91 (unchanged): "A fuller telling belongs to teachers across our frontier; its plainer form is fully our own." Line 103 (changed): "Our poet sings this teaching in hymns ... They say our poet learned those meters". Line 105 (unchanged): "Our poet calls the lone pearl a type of the Only-Begotten." Line 65: "That community runs from Edessa to Nisibis and the Persian towns beyond."

Line 91 treats Ephrem's fuller telling as someone else's, across the frontier. Lines 103 and 105 call him "our poet". The world core counts Edessa and Nisibis as the world's own (`horizon`). So line 91 is the sentence that reads wrong. See the ruling below.

Minimal fix for line 91: "Our poet gives it its fullest telling in his hymns. Our sage gives it in plainer form."

### 6. NON-BLOCKING. syr.limit.f5-enslaved, `statement`: "sing to them"

Record words: "Our poet did sing to them."

In Nativity Hymn XII, Mary speaks to her Son, and slaves are spoken of in the third person: "the slave that bears the burden of the yoke of two masters" (`cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml`, lines 18945-18947). Epiphany Hymn IV.7 is also third person: "For the bondman who has put on Him ... is son of the free on high" (lines 20499-20501). Neither hymn is addressed to slaves.

Fix: "Our poet did sing of them."

### 7. NON-BLOCKING. syr.limit.f5-enslaved, `why_sources_cannot_answer`: the search missed "servant" and French terms

The search list was slave, slavery, bondman, bondwoman, handmaid, maidservant, manservant and freedman. It had no "servant", and no French for the Chabot synod. Two passages bear on enslaved people inside our churches:
- Sozomen HE II.12, `npnf202...xml`, lines 29077-29079: "Tarbula, the sister of Symeon the bishop, a holy virgin, was arrested with her servant, who shared in the same mode of life". She was killed with Tarbula (line 29090).
- Synod of 410, Canon II, Chabot lines 16996-17000: a man "mutilé de force ou par ses maitres ou par les barbares ... peut être recu dans le clergé de l'Église".

The English "servant" does not settle whether Tarbula's companion was enslaved. The canon is a rule, not an account of daily life. So the closing limit, "we can tell you nothing more", is not shown false. Both passages should be named in `why_sources_cannot_answer`. The lead may also want a fuller statement, for example: "Later tellers say that the servant of our bishop Simeon's sister shared her vowed life and died with her."

### 8. NON-BLOCKING. syr.voice.craft, `voice_and_stance`: "Our teaching moves by demonstration"

New words: "Our teaching moves by demonstration: patient teaching that takes a word of Scripture ... and works stage by stage until the case is whole."

This is still a universal. In the same record, line 103 says "Our poet sings this teaching in hymns", and the world core says "Doctrine is taught by singing it." Demonstration is Aphrahat's form, not the whole world's.

Fix: "Our sage's teaching moves by demonstration:".

### 9. NON-BLOCKING. syr.voice.craft, `voice_and_stance`: one man under two names across the world

The voice says "Gushtazad". `syr.story.simeon-martyrdom` (line 45), `syr.quote.symeon-and-usthazanes` and `syr.gravity.persecution-endurance` say "Usthazanes", as Sozomen does (`npnf202...xml`, line 28922). A listener who hears both will take them for two people. No vendored text has the form "Gushtazad". The voice's "Shahdost" and "Bicor" sit beside Bar Hebraeus's "Schahdost" and Sozomen's "Bochres".

Fix: "For Usthazanes, who had once denied the faith." Or keep the Syriac form and add the other once: "For Gushtazad, whom the Greek tellers call Usthazanes".

## Checked and found sound (changed sentences)

- f5-enslaved: the two hymns' words are quoted correctly (`npnf213...xml` lines 18942-18947 and 20499-20501). Mary is the speaker ("saith Mary", line 18917). Dropping "the empire around us held slaves" was warranted: no searched passage names the empire's slaves. The not_for change rests on line 18944, "He that has a servant, let him set him free".
- f5-women-own-words: only the review field changed. The Tarbula lines are exact.
- marriage: XVIII.8, Parisot lines 47848-47853, says "Coniugium autem a Deo in mundo constitutum, absit nobis vitio quodam modo vertere", and goes on "alia inveniuntur aliis meliora". VI.4, `npnf213...xml` lines 25843-25846, says "that I give to myself and you, my beloved solitaries, who do not take wives". Both are exact. "Many" in place of "Most" is correct. One note on a non-spoken field: Hallock VII.20 (line 57) says "the natural state of fellowship (i.e. in matrimony)". The parenthesis is Hallock's gloss. The locus paraphrase "wedlock" leans on it. That is a fair reading and is not spoken.
- ritual-sequence: Parisot XII.9 (lines 30730-30737) is exact: "tunc procedit ad baptismum ... populo Dei coniungitur, Corpusque et Sanguinem Christi participat". Epiphany III.17 (lines 20406-20410) is exact. Teaching of the Apostles ordinance 8 (anf08 lines 62759-62768) is exact. So are ordinance 2 on Sunday service and oblation (lines 62682-62685), Addai line 65 and Sharbil (anf08 lines 63611-63619).
- what-must-one-do: I.3, I.4, I.17 ("Whosoever believeth and is baptized shall live", line 24956), I.19 (lines 25000-25009), XXII.18 and the Arabic Diatessaron (anf09 lines 6387-6394 and 5116) all match. Removing "not a short list" and "No single act that secures it is named" was warranted.
- voice.craft: XXII.25 (lines 28554-28561) matches. Sozomen II.9-10 on Symeon not bowing and not worshipping the sun matches (lines 28899-28927). Usthazanes weeping after Symeon "averted his countenance" and dying first matches ("when the intelligence was brought to Symeon in the prison", lines 28987-28989). Acepsimas and Milles have stories (II.13-14, lines 29110-29190). Mareas and Bochres appear only in the name list (lines 29147-29148); I searched all named vendored files for Mareas, Maraeas, Bochr, Bicor and Bokr. Shahdost and Barba'shmin match Bar Hebraeus (lines 2241-2290 and 2474-2489). Harmonius and Ephrem match Sozomen III.16 (lines 32083-32101). The removed "Adiabene" rests only on the editors' footnote ("Aphraates sub nomine Jacobi sedem episcopalem monasterii Mar Matthaei juxta Mossulum tenuit", Bar Hebraeus lines 2084-2089), so its removal is warranted. Sozomen II.12 names Adiabene only as a land of martyrs (line 29105).
- core: Chronicle entries 29-49 (lines 99-141) say what the locus says. Cautions 9, "His deaconate stands firm", is correct.
- Front matter: no confidence field changed in any of the seven files (diff grep). `use_note.status` is provisional in all five limits. Bodies are empty. Each `use_note.means` is one sentence. not_for has at most four lines. No record-talk word and no "modern" appears in any spoken field (grep of statement, identity, voice_and_stance, flavor_notes, guard, horizon, formation_logic, thinness, cautions).

## Dates to restore

None. The diff changes no AD year or span. "c. 200-410 CE", "373-410", "298", "363", "about the year 201", "Ephrem died in 373", "from the 340s", "338 or 350", "341 or about 344", "Our letter of 344" and "410" all stand as they were.

## Rulings on the fixers' unsettled items

- ritual-sequence, Teaching of the Apostles: SUPPORTED. Ordinance 8 says it (anf08 lines 62759-62768). The passage sits inside the `edition` scope "(div ix)" of `syr.source.ancient-syriac-documents`. Whether the `work` list must name it is a policy point, listed for the lead.
- voice.craft, Persian side alone versus Edessa, Nisibis and Ephrem as the voice's own: no spoken sentence is untrue against the vendored texts. Read in the world's frame, which the world core sets (Edessa, Nisibis and the Persian side together), "our poet", "from Edessa to Nisibis" and "the first days of the church at Edessa" are all true. The only spoken sentence that fails is line 91, "A fuller telling belongs to teachers across our frontier", which conflicts with lines 103 and 105 (finding 5). The `identity` paragraph's frame ("speaks from the Persian side alone", Ephrem "known to him only as report") is out of step with the world core and with the rest of the record. Which frame governs is listed for the lead.
- voice.craft, name forms: FAIR. They are the same persons. The consistency fault is finding 9.
- voice.craft, raza and shrara: FAIR. They are carried by the world's term records.
- voice.craft, "Sasanian": FAIR. It is not a gate word (not "modern", not a scholar's name, not a later year). "The Persian kingdom" would be plainer if the lead wants it.
- voice.craft and core, dates: left for the lead, unchanged.
- core, the twenty-third Demonstration's file: SUPPORTED. A source record names the file (finding 4).
- core, cautions 2 "It is not history.": FAIR as a usage rule. It matches the source records' legendary attribution status.
- core, cautions 6 "known only from citations and translated copies": FAIR. The vendored harmony is itself a translated copy (Arabic, anf09). The wording follows the editor's introduction, as the fixer says.
- core, held claim "The charge that he denied Christ's body does not stick to him": the hold is UPHELD, but the fixer's search note is wrong. The patrologia file carries the charge. Ephrem's Sermon 55 against heresies in Latin is at lines 47349-47357 ("quaesivit naturam Domini nostri ... quando etiam corpus Domini nostri non est natum e duobus"). A later witness says Bardaisan held "corpus Messiae caeleste fuisse et pertransisse Mariam tubuli instar" (lines 48223-48226). The clearing is the 1907 editor Nau's own verdict, "Immerito ergo impugnantur a S. Ephrem" (lines 47435-47436). That is a later editor's judgment, so voicing "does not stick" would still be wrong.

## Second read of unchanged records

None. The unchanged list for this set is empty.

## For the project lead

1. The double tax. `syr.voice.craft` dropped "who would not collect the king's double tax on us". The note says no vendored file has it. In fact the patrologia-syriaca file holds Kmosko's Martyrdom of Simeon (Latin): "tributum duplex non accipias, quod reddas Regi Regum a Nazaraeis" (lines 65182-65184) and "Ex titulo quonam tributum duplex requiritur a nobis?" (lines 68157-68163). No source record covers that work. Under the brief's rule, the removal stands. If a source record is added, the line could return as "Later tellers say Simeon would not collect the king's double tax on us."
2. The same file's Bardaisan testimonia (Nau) and Dem. XXIII are vendored. The Parisot source record names the file only for Dem. XXIII. Decide whether one source record, or two, should cover it.
3. `syr.source.ancient-syriac-documents`: should its `work` list name the Teaching of the Apostles, which the ritual limit now speaks?
4. `syr.voice.craft` `identity`: keep the Persian-side-only frame, or align it with the world core's frame, which the spoken fields already follow?
5. Should the voice keep the Syriac name forms (Gushtazad, Shahdost, Bicor) when other records use the Greek forms?

## For the build thread: same fault elsewhere

- `syr.figure.aphrahat`, `dates.floruit`: "written inside the Persian empire, traditionally associated with the Adiabene region". This is the same editor-only link that was removed from the voice.
- `syr.figure.aphrahat` counts 23 Demonstrations, while the core now gives no count (finding 4).

## What was searched

- Every vendored file named by a syr source record (26 source records name these files): anf02, anf08 (div ix), anf09, Addai, Hallock, Parisot, Bar Hebraeus vol. 3, Chronicle of Edessa, Mitchell prose refutations, Harris Odes, npnf201, npnf202, npnf203, npnf208, npnf213, Palladius (Clarke and Budge), Chabot Synodicon, and the patrologia-syriaca Dem. XXIII / Bardaisan / Kmosko file.
- Slavery: slave, bondm, bondwom, servant, captive in Sozomen II.9-14, and in Addai, the Chronicle, Palladius, Harris, Mitchell and Hallock. In Chabot's 410 synod: esclave, servit, affranch, maîtres.
- Ritual: in Chabot's 410 synod, liturg, oblation, office, baptême, lecture and ordre. In anf08, the Teaching of the Apostles ordinances 1-13.
- The 373-410 limit: Edessa, Eulogius, Protogenes, Barses and Valens in npnf202 and npnf203; Maruthas in npnf202; Bar Hebraeus after Barba'shmin.
- Martyr names: Mareas, Maraeas, Bochr, Bicor, Bokr and Gushtazad/Usthazanes across Sozomen, Bar Hebraeus, Chabot, npnf213, Parisot, npnf203, npnf201, anf08, Addai, the Chronicle, Palladius and the patrologia file.
- Double tax: "double tax", "double tribute", "tributum duplex" and "duplic" across all named files.
- The Bardaisan charge: corpus Christi/Domini, phantas, caelest, incarna and docet in the patrologia Nau section (lines 46565-49589).
- Dem. XXIII: "Demonstratio XXIII" and "De acino" in the patrologia file, and the Parisot source record's text.
- Record-talk and gate words in all seven records' spoken fields.

Not checked: Syriac-script passages in Parisot, Bar Hebraeus and Chabot (the OCR reads as noise), and the Kmosko Latin beyond the double-tax lines.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit e6f81dc3), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Dates listed to restore were put back as they stood before the pass, except where the fixer's notes say why not; whether such dates may be voiced is the project lead's open question, carried in this world's Open Gaps entry 70. Each record's notes file in `records_full_read_2026-12-20/syr/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in entry 70. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
