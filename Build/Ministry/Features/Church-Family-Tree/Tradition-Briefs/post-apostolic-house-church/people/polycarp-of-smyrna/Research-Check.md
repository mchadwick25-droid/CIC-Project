```
missed_sources: 19
row_faults: 5
```

# Research check: Polycarp of Smyrna

`python checks/check_record.py --research work/polycarp-of-smyrna` printed "the record is in step" and no `look` lines, so the twelve rows were chosen across the sources by hand.

## 1. Held sources the file misses

Whole sources the file does not use. Paths are under `cic/texts/`.

1. **The old Latin version of the Martyrdom** (Ruinart, `ruinart_acta-martyrum-sincera-lat-grc_ratisbon1859.txt`, which starts at line 8151, "DE MARTYRIO SANCTI POLYCARPI EPISCOPI ET SOCIORUM EJUS"). At ch. 9.3, lines 8392-8393: "ait Polycarpus: Octogesimum jam et sextum annum aetatis ingredior, nomini ejus semper probatus et serviens, numquam ab eo laesus". *What it adds:* a second ancient witness to his answer. It reads the 86 years as his age ("I am entering my eighty-sixth year of age"), where the Greek says years of service. R1 and the Do not say row "He was eighty-six years old" should give both readings and say how they differ.
2. **The Martyrdom of Pionius**, ch. 2 (Latin: Ruinart 20537-20539, "Secundo itaque die sexti mensis, qui dies est quarto Idus Martias, die sabbati majore, natale Polycarpi martyris celebrantes genuinum, Pionium, Sabinam, Asclepiadem, Macedoniam quoque et Lemnum"; Greek: `gebhardt_acta-martyrum-selecta-lat-grc-deu_1902.txt` 5226-5230 and `knopf_ausgewaehlte-maertyrerakten-lat-grc-deu_krueger1929.txt` 3616-3617, poor OCR). The Greek runs: "on the birthday of the blessed martyr Polycarp, in the persecution under Decius, Pionius was seized". *What it adds:* Smyrna was still keeping his day a century later (What came of him; R72). It also gives Pionius's own date, which R79 now rests on "per the editor".
3. **Sozomen, Church History VII.19** (`npnf202_socrates-sozomen-ecclesiastical-histories.xml` 41769-41771): "It appears to me that Victor, bishop of Rome, and Polycarp, bishop of Smyrna, came to a very wise decision on the controversy that had arisen between them." Lines 41776-41783 add that they "agreed to continue in the observance of the festival according to their respective customs, without separation from communion". *What it adds:* a later writer who used the Rome meeting as the rule for peace, and who wrongly puts Victor in Anicetus's place. It belongs in What came of him, and the error belongs in Do not say.
4. **The Martyrdom of Ignatius**, ch. 3 (`anf01_apostolic-fathers-justin-irenaeus.xml` 11542-11555): "hastened to see the holy Polycarp, [formerly] his fellow-disciple, and [now] bishop of Smyrna. For they had both, in old times, been disciples of St. John the Apostle." *What it adds:* a later writer's account of the Smyrna meeting, and one more witness to the claim that he was John's pupil. It is relevant to Do not say.
5. **The later Ignatian letters** (anf01): to the Antiochians, 10159-10160 ("Polycarp, that most worthy bishop, who is also deeply interested in you, salutes you"); to Hero, 10382-10383 ("I hand over to thee the Church of Antioch. I have commended you to Polycarp"); to the Philippians, 10871-10872 ("I salute the holy bishop Polycarp"). *What they add:* later writers who kept Polycarp as Antioch's protector.
6. **Michael the Syrian, Chronicle** (`michael-the-syrian_chronique-tome1-livres-i-vii-fra_chabot1899.txt`). At 11507: "Ignace et Polycarpe le servaient" (they served John at Ephesus). At 14564-14567: "Polycarpe était âgé de 120 ans quand il subit le martyre ; il en avait passé 86 dans l'épiscopat". At 14857-14858: "Polycarpe, évèque d'Éphèse", wrongly placed against Victor. *What it adds:* a later Syriac reading of the 86 years as years spent as bishop, which is a third reading for R1 and Do not say. It also carries on the Marcion story (14117-14122) and the Rome visit (14082-14086).
7. **The Syriac chronicles in Guidi, Chronica minora** (`chronica-minora-pars-prior-versio-lat_guidi1903.txt`). At 10500-10504: "Polycarpus episcopus Smyrnae, qui ab apostolis sanctis ordinationem acceperat. De eo narrat historia : cum apprehendisset eum Traianus iniquus iussit ut igne cremaretur; sed flamma rogi in modum fornicis supra caput eius exstitit". At 10686-10688: "rexit 70 annos". At 7214-7215 he is martyred with Papias, and at 10476 he is John's disciple. *What they add:* a later witness that puts his death under Trajan. Both the Dates table and the Contested rows lack it.
8. **The Latin chronicles after Jerome**: Prosper (`prosper_chronica-minora-1-lat_mommsen1892.txt` 49881, "sub quo Polycarpus Romam veniens multos ab heretico errore"; 50012, "Persecutione orta in Asia Polycarpus") and Bede (`bede_chronica-maiora-in-chronica-minora-3-mgh-aa-13-lat_mommsen1898.txt` 23483, 23496). *What they add:* the Rome visit and his death carried on in the Latin West. They belong in What came of him.
9. **An Armenian legend** (`langlois_collection-historiens-armenie-tomes1-2-fra_1867-1869.txt` 44562-44566): John "le donna à l'évèque Polycarpe son disciple, pour le transporter à Éphèse" (the Baptist's relics). *What it adds:* a late legend. It goes only under Not for the brief, as R96 does.

Passages on him in sources the file already uses, but with no row:

10. **Eusebius, Church History III.36.1** (`npnf201_eusebius-church-history-life-of-constantine.xml` 19680-19684): "Polycarp, a disciple of the apostles, was a man of eminence in Asia, having been entrusted with the episcopate of the church of Smyrna by those who had seen and heard the Lord." This sits outside S8's cited range. *What it adds:* a fourth wording of who made him bishop, which belongs in R44's Contested row.
11. **Eusebius III.36.10** (npnf201 20030-20034): "particularly to Polycarp, who presided over the latter church. And since he knew him well as an apostolic man, he commended to him … the flock at Antioch". *What it adds:* Eusebius's own reading of the tie between Ignatius and Polycarp.
12. **Jerome, Lives 17, the Marcion clause** (`npnf203_theodoret-jerome-gennadius-rufinus.xml` 39845-39849): "There he led back to the faith many of the believers who had been deceived through the persuasion of Marcion and Valentinus, and when Marcion met him by chance and said “Do you know us” he replied, “I know the firstborn of the devil.”" *What it adds:* a second witness for R18 and R19, and the place that R19 cites with no row.
13. **Jerome's Chronicle, the Rome visit** (`jerome_eusebii-chronici-canones-lat_fotheringham1923.txt` 42863-42866): "tenet Anicetus an. xi, sub quo Polycarpus Romam ueniens multos ab heretico errore correxit." *What it adds:* a second witness for R18, inside S10.
14. **Socrates V.22, Smyrna's usage** (npnf202 16252-16255): "continued to communicate with Anicetus bishop of Rome, although he himself, according to the usage of his native Smyrna, kept Easter on the fourteenth day of the moon". *What it adds:* his own church's date for Easter, as Socrates tells it.
15. **Ignatius to Polycarp, ch. 2-6 and 8** (anf01 8591-8798, 8862-8871). S6 cites the whole letter, but only ch. 1 and 7 have rows. Ch. 3, 8649-8651: "Stand firm, as does an anvil which is beaten. It is the part of a noble athlete to be wounded, and yet to conquer." Ch. 2, 8613: "The times call for thee, as pilots do for the winds". Ch. 4: "Let not widows be neglected. Be thou, after the Lord, their protector". Ch. 5, 8735: marriages to be made "with the approval of the bishop". Ch. 8 names the wife of Epitropus and Attalus, and ch. 8 also greets Alce. *What it adds:* the fullest picture of him as bishop from someone who met him.
16. **Ignatius to the Smyrnaeans, ch. 8 and 12-13** (anf01 8274, "See that ye all follow the bishop"; 8471-8473, "Burrhus, whom ye sent with me, together with the Ephesians"; 8508-8511, "I salute the house of Tavias … I salute Alce, my well-beloved, and the incomparable Daphnus, and Eutecnus"). *What it adds:* his church and its people by name.
17. **Polycarp's letter, ch. 1 and ch. 2.1-2** (anf01 3241-3282). The core table marks ch. 1 "no row; greeting", but the chapter does bear on him. At 3242-3246: "ye have … accompanied, as became you, those who were bound in chains, the fitting ornaments of saints". At 3255-3257: "knowing that “by grace ye are saved, not of works,” but by the will of God through Jesus Christ." Ch. 2.1-2 gives faith in "Him who raised up our Lord Jesus Christ from the dead", Christ "comes as the Judge of the living and the dead", and "He who raised Him up from the dead will raise us also". Ch. 10.1 and 10.3 (3506-3522: "despising no one … Teach, therefore, sobriety to all") and ch. 12.1-2 (3573-3593) also have no row. *What it adds:* his own words on grace, the resurrection and the judgment. These belong among the core rows of his one surviving work. The theme "Faith in Christ" has no row on the resurrection.
18. **Polycarp's letter, ch. 14** (anf01 3638-3643): "These things I have written to you by Crescens, whom up to the present time I have recommended unto you … ye will hold his sister in esteem when she comes to you." The file marks it "no row". *What it adds:* the man who carried the letter, and his sister, named by Polycarp himself.
19. **Martyrdom passages with no row** (anf01):
    - ch. 6.2 at 3884-3890: the Irenarch "by name Herod … that they who betrayed him might undergo the punishment of Judas himself".
    - ch. 8.2 at 3941: "Herod, accompanied by his father Nicetes".
    - ch. 12.1 at 4046-4052: "his countenance was full of grace … the proconsul was astonished, and sent his herald to proclaim in the midst of the stadium thrice, “Polycarp has confessed that he is a Christian.”"
    - ch. 15.2 at 4145-4149: "as bread that is baked, or as gold and silver glowing in a furnace. Moreover, we perceived such a sweet odour". Do not say names the sweet smell, but no row holds it.
    - ch. 17.1 at 4179-4190: "the envious, malicious, and wicked one … suggested it to Nicetes, the father of Herod and brother of Alce".
    - ch. 19.2 at 4245-4250: "having through patience overcome the unjust governor, and thus acquired the crown of immortality".
    - ch. 14: the rest of his prayer at the stake (4104-4127). R66 copies only its first clause.

    *What it adds:* the officials' names, the herald's proclamation, and the church's own reading of the wonder and of the fight over his body.

## 2. Sides missed

- **His own voice:** his words on grace and the resurrection (item 17), and the name of his courier (item 18).
- **His opponents:** the proconsul's herald (item 19), and the instigator of the refusal to give up his body, as the church tells it (item 19).
- **Outsiders:** none held beyond the crowd's cries, which already have rows (R5, R49).
- **Later writers:**
  - the Latin passio's reading of the 86 years as his age (item 1);
  - Smyrna still keeping his day about 250 (item 2);
  - Sozomen, the Martyrdom of Ignatius and the later Ignatian letters (items 3-5);
  - the Syriac chronicles, which have him live to 120 or die under Trajan (items 6-7);
  - the Latin chronicles (item 8).

## 3. Names

The file names Herod, Nicetes, Philip, Statius Quadratus, Germanicus, Quintus, Marcus, Evarestus, Gaius, Socrates, Pionius, Valens, Zosimus, Rufus, Anicetus, Victor, Eleutherus, Florinus, Papias, Marcion, Cerinthus and Polycrates.

It never names these people around Polycarp:
- **Alce:** Nicetes's sister, greeted twice by Ignatius (Martyrdom 17.1, anf01 4189-4190; Smyrnaeans 13, 8508; to Polycarp 8).
- **Crescens and his sister** (Philippians 14, 3638-3643).
- **Burrhus:** the deacon Smyrna sent with Ignatius (8471).
- **Daphnus, Eutecnus and the house of Tavias** (8506-8511).
- **Attalus and the wife of Epitropus** (8869-8870).

R58's lines and its rendering say only "the police chief and his father" (Herod and Nicetes, 3941), and R70's quoted lines leave out Nicetes's name.

## 4. Twelve rows tested

R1, R11, R16, R23, R31, R54, R62, R75, R80, R83, R94 and R95 were tested, with R96 also checked.

- **Copied exactly, level right, rendering whole:** R1 (but see item 1), R16, R23, R31, R54, R75 (Gebhardt reads Μαρτίων, so "March or May" holds), R80, R83, R95 and R96.
- **Faults:**
  - **R62:** the rendering "the fire of the coming judgment, kept for the godless" drops the copied clause "and of eternal punishment" (anf01 4036-4037). The Quotes table keeps it.
  - **R94:** the copied line stops at "Also that Polycarp, bishop of Smyrna", which cuts "who afterwards suffered martyrdom under Gordian" from inside its own cited lines (npnf202 16244). The rendering then adds "and Anicetus did so" from beyond those lines (16252). Socrates's reign is also missing from the Dates table and from the Contested reign rows (R80, R89).
  - **R11:** the rendering, "His habit … at hearing false teaching", turns Irenaeus's oath into a report. In the source, Irenaeus swears what Polycarp would have done had he heard Florinus's doctrines ("if that blessed and apostolical presbyter had heard any such thing, he would have cried out", 54588-54590). Only the exclaiming is "as he was wont to do". The rendering also drops "he would have fled from the very spot" (54592-54593), which lies inside the cited lines.

## 5. Rows rated Contested

- **R45, R69, R80, R89:** each says how the sources differ.
- **R44:** gives three wordings of who made him bishop but misses Eusebius III.36.1 (item 10, "by those who had seen and heard the Lord"). It also rests part of its rating on a modern view ("Eusebius's modern editor doubts it"), which is not an old source differing. **Fault.**
- **R79:** says Pionius's Acts date him to Decius "per the editor", but the Acts themselves are held (item 2). The row should cite their lines, not the editor. **Fault.**
- **R16, R75, R77, R85** carry Contested parts that point to rows saying how the sources differ. Clear.
