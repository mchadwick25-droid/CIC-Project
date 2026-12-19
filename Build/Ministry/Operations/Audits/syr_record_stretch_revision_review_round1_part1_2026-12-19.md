Review round 1, syr record stretch revision, 2026-12-19, reviewer: independent Opus subagent

Verdict: REVISE (5 blocking)

Scope: branch `claude/records-stretch-revision`, commit 28da8c69. Records: `records/syr/term/syr.term.qyama.md`, `records/syr/gravity/syr.gravity.covenant-life.md`, `records/syr/doctrinal_witness/syr.dw.authority-lived.md`, `records/syr/term/syr.term.catholicos.md`, `records/syr/doctrinal_witness/syr.dw.unsettled.md`, and the new `records/syr/source/syr.source.synodicon-orientale-chabot.md`. Opened: every cited line range in `cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml`, `aphrahat_demonstrations-2-7_hallock1932.txt`, `aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt`, `synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt` (header, intro lines 1640-1700, French of the synod of Isaac 16074-17925, Dadisho 18895-18990), `npnf202_socrates-sozomen-ecclesiastical-histories.xml`, `barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt`, `ephraim_prose-refutations_mitchell1912-1921.txt`, plus `patrologia-syriaca_pars1-t2-...1907.txt` for limit searches; division headings checked above each range; `git diff origin/main` stat; drafter notes for qyama and catholicos.

## Findings

1. syr.term.qyama, `quick_meaning`
   Record: "They were bound by a vow to fasting and prayer."
   Source: Parisot Dem. VI.4, lines 17563-17566: "si quis voto [ob]ligatus, aut continentiam professus, solitariam vitam amplexus fuerit, mulieremque velit, voto et ipsam obstrictam, secum habitare"; NPNF 25835-25837: "a woman, bound by monastic vow like himself". Fasting and prayer appear separately, as what the vowed do (VI.2, 25803-25805) and what becomes them (VI.8, 25964-25965: "zealous in fasting and prayer").
   BLOCKING. The passage ties the vow to continence and the solitary life; naming fasting and prayer as the object of the vow adds a link no text makes.
   Fix: "The covenant: men and women of our church who chose not to marry. They kept a vow, and gave themselves to fasting and prayer."

2. syr.term.qyama, `senses.translational` and the Nisibene VI.26 locus
   Record: "In Ephrem's lament the stricken land cries for "my virgins with their fasts."" Locus: "the stricken land cries for my virgins with their fasts".
   Source: npnf213 lines 14365-14368, Nisibene Hymn VI.26 (heading at 14263): "My elder daughters and my younger, lo! they cry before Thee; the damsels with their voices, they that are aged with their tears; my virgins with their fasts, my chaste ones with their sackcloth!"
   BLOCKING. In the hymn the virgins are among those who cry to God, with their fasts as their plea; the city does not cry for them. The record inverts who is crying.
   Fix (text): "In Ephrem's lament the stricken city says that "my virgins with their fasts" cry out to God." Locus: "Nisibene Hymn VI.26 (the city's daughters cry to God: my virgins with their fasts; ...)".

3. syr.term.qyama, `senses.evidential`
   Record: "Our later tellers count monks and holy virgins among those "who served the churches" and died under Sapor."
   Source: npnf202 lines 29143-29145, Sozomen HE II.13 (chapter heading "Martyrdom of St. Acepsimas and of his Companions"): "presbyters, deacons, monks, holy virgins, and others who served the churches". Sozomen is a Greek church historian; syr.term.catholicos voices the same kind of source as "A Greek history".
   BLOCKING. "Our" makes a Greek outsider's history the community's own telling (misattribution), and it is told differently in the sibling record.
   Fix: "A later Greek history counts monks and holy virgins among those "who served the churches" and died under Sapor."

4. syr.dw.unsettled, `positions[0]` and `use_note.means`
   Record: "rank among our bishops was a sore point, from the sage's letter of 344 to the synod of 410"; "Rank among our bishops stayed in dispute up to the synod of 410."
   Source: Parisot Dem. XIV.25, lines 36243-36248: "cum sanctam manuum impositionem homines a nobis accipiunt ... nec nostro tempore cito reperitur vir qui roget: Quis timet Deum? sed magis: Quis est in ordinatione antiquior?" and 36279-36281 "Fratres nostri superbiunt titulis"; Chabot, Synod of Isaac, Canon XXI, lines 17637-17647: the trouble in "certains pays" (Beit Laphat and Karka) where "chacun d'eux s'applique à ravir l'autorité à son profit".
   BLOCKING. The texts show two moments, 344 and 410, not a dispute that "stayed" open across 66 years; and the 344 letter speaks of the clergy and of those receiving ordination, not of bishops alone. The record's own `text` says it right ("Rank among the clergy was a sore point").
   Fix: positions[0] "rank among our clergy was a sore point in the sage's letter of 344, and again at the synod of 410". use_note.means: "We name what we never settled. Rank among our clergy was a sore point in 344 and again in 410. Our polemic against the Jews and our rival teachers was one-sided and scornful."

5. syr.source.synodicon-orientale-chabot, `confidence.divergence_note`
   Record: "They survive only as copied into the Synodicon, a collection the edition's own header dates to the ninth century".
   Source: the file header (lines 1-9) is the project's vendoring header ("Creator: ... as compiled in the ninth-century Synodicon"), not Chabot's. Chabot's own introduction, lines 1662-1675: "Elle a dû être réunie à la fin du [VIII] siècle, dans les premières années du patriarcat de Timothée I (780-823) ... C'est donc entre l'an 775 ... et l'an 790 que le recueil a été compilé."
   BLOCKING. The note attributes the date to the edition and gives the wrong century; the edition dates the compilation to 775-790.
   Fix: "They survive only as copied into the Synodicon, a collection Chabot's introduction dates to between 775 and 790. They are read here in Chabot's French ..." (rest unchanged). Also correct the header's "ninth-century" in a later vendoring pass, or leave it and do not cite it.

6. syr.term.qyama, `plain_meaning`, `use_note.means` (and syr.gravity.covenant-life "vowed way of life")
   Record: "They were bound by a vow."; "They were bound by a vow, as Aphrahat tells it."
   Source: VI.4 (above) speaks conditionally of one case ("si quis voto ... aut continentiam professus"): a man under a vow or a profession of continence, and a woman "voto et ipsam obstrictam". Hallock VII.20, line 57: "everyone who has offered himself and put on arms".
   NON-BLOCKING. Who is bound in VI.4 is the solitary man and the woman he would keep, both under vow; Aphrahat also allows "or professed continence". Stating it of the whole group is a fair synthesis but slightly wider than the passage.
   Fix (optional): "They bound themselves to this life by a vow."

7. syr.term.qyama, `world_word`
   Record: "qyama (bnay qyama / bnat qyama)".
   Source: searched all syr-world vendored files for qyama/qeyama/kyama/bnay/bnai/bnat/bnath: only Chabot's note to the 410 preamble (line ~16176: "Le mot [Syriac] «fœdus» parait désigner ici tout le clergé y compris les moines") and Burkitt's essay in Mitchell, line 2767 ("the Bnai Kyama"). No vendored text shows "bnat qyama". Aphrahat's women are "virgins" (NPNF 25845, 25931; Hallock 57).
   NON-BLOCKING (label field, not spoken). Fix: "qyama (bnay qyama)", or mark bnat qyama as a later name.

8. syr.term.qyama, `senses.informational`
   Record: "The preachers of the church spoke to those who chose this life before baptism."
   Source: Hallock line 57: "to warn all (who are in) the covenant of God before baptism, and to those who choose for themselves virginity and holiness".
   NON-BLOCKING. The sentence can be read as "chose this life before baptism". Fix: "Before baptism, the preachers of the church warned those who chose this life."

9. syr.term.qyama, `confidence.formation_confidence`
   Record: "Widely Accepted". Drafter's notes: "formation_confidence: Widely Accepted -> Documented"; syr.gravity.covenant-life, on the same ground, carries "Documented".
   NON-BLOCKING. The record does not carry the value its author reports and its sibling uses. Fix: "Documented".

10. syr.term.catholicos, `plain_meaning` (limit)
    Record: "Our sage and our poet never use the word."
    Source/search: "catholic" across npnf213 (Aphrahat and Ephrem text, lines ~13700-28700: no hit; hits at 12489, 13202, 13333-13547 are Gwynn's introductions), Hallock (0), Parisot Latin I-XXII (hits only in Parisot's preface, lines 105-1024), Mitchell's Prose Refutations (hits only in Burkitt's essay and the series list). The vendored Ephrem is a selection of his work.
    NON-BLOCKING. Not contradicted by any vendored text, but "never" covers writings the library does not hold. Fix: "In the writings we keep from our sage and our poet, the word does not appear."

11. syr.term.catholicos, loci for the 410 title
    Record locus: "title and preamble ... lines 16074-16084 and 16153-16172"; "the king's word read to the bishops ... lines 16752-16768".
    Source: 16074-16084 is the compiler's transcription heading ("AVEC L'AIDE DU DIEU VIVANT NOUS TRANSCRIVONS ... MAR ISAAC, CATHOLICOS"), and 16153 is the heading "PREMIER SYNODE QUI EST CELUI DE MAR ISAAC, CATHOLICOS"; the acts' own preamble is 16155-16172 ("Mar Isaac, évêque de Séleucie et Ctésiphon, catholicos et archevêque de tout l'Orient"). 16752-16768 is the speech of the king's officials, Kosrau-Yezdegerd and Mihr-Shabur, conveying his edict (16684-16687), not a royal word read out. The strongest in-acts witnesses are not cited: Canon XII body, lines 17188-17190 ("nous avons reçu ordre de Yezdegerd ... d'obéir ... à l'évêque, catholicos, archevêque, métropolitain de Séleucie et Ctésiphon"), Canon I, 16945, and Isaac's signature, 17859 ("Moi, Isaac, évêque, catholicos"). The spoken text ("The acts of the synod of 410 call Isaac catholicos") stands on the preamble.
    NON-BLOCKING. Fix: drop 16074-16084 from the locus; describe 16752-16768 as "the king's officials, conveying his edict"; add a Canon XII locus (17186-17192). The catholicos record also voices "our sage wrote" for Dem. XIV but cites no locus for authorship; add Dem. XXII.25 (npnf213 28540-28541, the Exhortation listed among his own discourses).

12. syr.term.catholicos, `senses.evidential`
    Record: "Much later chronicles call Papa catholicos. They tell of bishops who brought charges against him. They do not agree whether he was deposed."
    Source: only Bar Hebraeus is cited, lines 1675 ("Interfuit Papas catholicus synodo") and 1864-1884 ("Referunt quidam eum ... depositum fuisse ...; alii contra dicunt eum minime depositum fuisse").
    NON-BLOCKING. One chronicle reports the disagreement among tellers; the plural and "they do not agree" are not shown. Fix: "A chronicle written much later calls Papa catholicos. It tells of bishops who brought charges against him. It says tellers differ on whether he was deposed."

13. syr.term.catholicos, `senses.informational`
    Record: "The title of the head of the Persian church, the bishop of Seleucia and Ctesiphon."
    Source: Chabot, 410 preamble, lines 16236-16237: "Porphyrius, évêque, catholicos d'Antioche".
    NON-BLOCKING. The same acts also give the title to the bishop of Antioch. Fix (optional): add "The same acts also call the bishop of Antioch catholicos."

14. syr.dw.unsettled, `text`
    Record: "It set the seat of Seleucia and Ctesiphon first and named its bishop head of all the bishops. Yet that same synod spoke of bishops who each tried to seize authority for himself."
    Source: Canon XXI, 17643-17647: "chacun d'eux s'applique à ravir l'autorité à son profit ... C'est pourquoi il est nécessaire que nous distinguions et fassions connaître les sièges l'un après l'autre."
    NON-BLOCKING. The canon gives the trouble as the reason for ranking the seats; "Yet" sets them against each other. Fix: "The same canon says why. In some lands, bishops each tried to seize authority for himself."

15. syr.dw.authority-lived, `text`
    Record: "The sage also wrote a letter in the name of bishops, priests and deacons gathered together. It went to the church of Seleucia and Ctesiphon in the year 344."
    Source: Parisot XIV.1, lines 33095-33111: "Consilium cepimus omnes nos dum congregati sumus, scribendi epistolam hanc ad fratres nostros universos, ecclesiae filios, in variis regionibus degentes, [nos] episcopi, presbyteri, diaconi, totaque ecclesia Dei ... episcopis, et presbyteris et diaconis ... Seleuciae et Ctesiphonte et per varia loca existenti". Authorship: npnf213 XXII.25, 28540-28541: "And after the Sabbath, I have written an Exhortation, on account of the dissension which happened in our days" (the fourteenth in his list). Date: Parisot XIV.50, 42450-42454 and 42551: "mense februario, anno ... sexcentesimo quinquagesimo quinto, et anno Saporis regis Persidis trigesimo quinto"; npnf213 note 1208: "Sc., in the years 337 and 344".
    NON-BLOCKING. Authorship and 344 are shown. The senders include "the whole church of God", and the letter is addressed to brothers in various regions as well as at Seleucia and Ctesiphon; "went to" asserts delivery. Fix: "The sage also wrote a letter in the name of bishops, priests, deacons and the whole church, gathered together. It was written in 344 to the church of Seleucia and Ctesiphon and beyond."

## Checked and found sound

- syr.term.qyama: 12 loci opened, all lines and divisions right (Hallock VII.20/VII.25; NPNF VI.1, VI.2, VI.4, VI.6-7, VIII.23, X.9, XXII.25; Parisot VI.8; Nisibene XXI.5 within the Abraham hymns XVII-XXI per the contents list, line ~13716; Sozomen II.13). Quotes matched character for character: "choose to become solitaries, sons of a covenant, and religious" (line 62), "my beloved solitaries, who do not take wives", "the virgins who do not marry", "a wall to the consecrated virgins", "To a royal husband am I betrothed, and Him do I serve", "who served the churches". Parisot VI.8 "monachos, foederis filios, caelibes ac sanctos" supports "sons of the covenant, with solitaries, virgins and saints". "about 337" rests on XXII.25 (648 AG) and the NPNF note. "No monastery ... no desert": searched NPNF Aphrahat, Hallock and Parisot Latin for monaster/convent/desert/wilderness/deserto/eremo/coenob/solitudin; hits are only biblical figures. Choir claim_guard holds: the only vendored statements are Gwynn's 1898 introduction (npnf213 11252-11254) and Sozomen on Harmonius (npnf202 32086-32088), neither in-window nor about Ephrem leading women's choirs.
- syr.gravity.covenant-life: 9 loci opened; quotes matched ("shall cause all the solitaries to rejoice", "O solitary one, thou type exact of the Only-Begotten", Pearl Hymn II heading at 21862); the Christ-not-the-vowed caveat is right. No blocking finding.
- syr.dw.authority-lived: 11 loci opened; Nisibene XIII.1, 17, 20, XIV.1, XV.7-9, XVI.14, 21, XVII.4, 6, 11 and Dem. X.1-6 say what is claimed (headings at 14690, 14790, 14923, 15009, 15116; X shepherd passages at relative lines 4, 20, 57, 90, 117). XIV.25 Latin supports "senior in ordination, not who feared God" and the woe on "primas cathedras". "The sage's own writings never name his rank": searched Parisot I-XXII for episcop (only XIV.1, where "[nos] episcopi, presbyteri, diaconi, totaque ecclesia Dei" is a collective "we") and npnf213 Aphrahat for bishop/presbyter/priest; holds. Note for the voice: a later scribe's incipit in ms. C of Dem. XXIII (patrologia t2, line 307) calls him "Iacobus, episcopus sancti Matthaei"; that is a copyist's heading, not his writing, and the record's not_for already guards it.
- syr.term.catholicos: 8 loci opened; preamble, Canon XXI (17637-17656: the Beit Laphat and Karka trouble; 17716-17720: "Le premier et principal siège ... le chef de tous les évêques"), Parisot XIV.1/25/50, Sozomen II.9 ("archbishop of Seleucia and Ctesiphon", 28886), Bar Hebraeus III.10 all verified. "In our own writings, this title first appears in 410": searched every syr-world vendored file for catholic*/katholik; in-window texts give no earlier use; the divergence note states the later collection. Note: the 424 synod of Dadisho (18950) also calls Papa catholicos; it is outside the window and consistent with "later tellers".
- syr.dw.unsettled: 9 loci opened. Dem. XXI.1-3 (Demonstration XXI "Of Persecution", div heading above 27415): "a man, who is called wise amongst the Jews", "he was blaspheming", "it was very contemptible in my eyes" match the record's paraphrase. XXII.25-26: "according to the thought of all the Church" matches. Prose Refutations: line 403 is the title of Discourse II "AGAINST MANI AND MARCION AND BARDAISAN"; 662 "Satan, their father" (of Bardaisan, Marcion and Mani, Discourse III, heading 581); 904-909 "the Sons of the Serpent" in Discourse IV (heading 768) under the editor's sidenote "Why the Manichaeans can charm serpents" (903); 1045 "preachers of Error" (Discourse V, heading 952). 410 preamble ("En la 11e année du règne de Yezdegerd ... après que la paix et la tranquillité furent rétablies") verified.
- Cross-record consistency: the 344 letter is dated 344 and tied to Seleucia and Ctesiphon in authority-lived, catholicos and unsettled; the 410 synod is told the same way in catholicos and unsettled (Canon XXI first seat and seizing authority). Inconsistent points are findings 3, 4 and 9. All six bodies are empty; use_note.status is provisional in all five records.
- syr.source.synodicon-orientale-chabot: edition, series, volume 37, date 1902, rights and file line 16074 / Canon XXI 17637-17720 match the file; only the divergence note's dating is wrong (finding 5).

## Disposition

Written by the build thread after the review, 2026-12-20. The five blocking findings are substantial, so the revised records go to a round 2 recheck.

- Findings 1 to 5 (blocking): applied as the reviewer worded them. The Nisibene VI.26 locus now reads "the daughters of the city cry to God, my virgins with their fasts".
- Finding 6: not applied. It is marked optional, and the reviewer judged the general "bound by a vow" a fair synthesis.
- Findings 7, 8, 10, 12, 13, 15: applied as worded.
- Finding 9: not applied. This pass holds or lowers confidence marks and raises none; raising syr.term.qyama to Documented is left for the project lead.
- Finding 11: applied. The compiler's heading (16074-16084) is no longer cited; the preamble locus starts at 16155 and adds 16236-16237; the 16752-16768 locus is described as the king's officers speaking; a Canon XII locus (17186-17192) and a Demonstration XXII.25 locus (npnf213 28538-28542) are added.
- Finding 14: applied, worded "The same canon gives the reason." The records gate rejects a sentence that ends on "why".

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
