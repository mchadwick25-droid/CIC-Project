missed_sources: 5
row_faults: 8

# Research check: Potamiaena, her mother Marcella and the soldier Basilides

Checked 2026-12-15 by a fresh Opus hand, against `Research.md` as it stood that day. `python checks/check_record.py --research <folder>` printed "the record is in step", with no `look` lines.

## How it was checked

- **Every row, not only twelve.** Each quoted fragment in R1-R40 and in Quotes offered was matched by script against its vendored file at the cited lines. Every fragment is found, copied exactly. Only R1 has a fragment outside its cited lines (row fault 1). The Greek and Latin of S1 and S2 were then read whole (Schwartz 866-956, 1600-1660, 1690-1830), with Schwartz's notes. So were Clarke 185, 197 and 205-211, Budge 831-839, Ruinart 19040-19175, Evetts 9836-9862, Jerome 43446-43460, the Synaxaristes 22655-22710, and McGiffert 32949-33006.
- **My own sweep.** I searched the whole Library (`cic/texts/`) by these forms: Potamiaena, Potamiæna, Potamiana, Potamiena, Potamienne, Potamiäna, Ποταμίαινα and every Ποταμι- form, ΠΟΤΑΜΙΑΙΝΗ. I also searched Basilides beside soldier, miles, carnifex, speculator and στρατ-; Marcella and Μαρκέλλα beside her name; Herais, Leonides and Aquila. I opened the martyr collections (Acta Sanctorum volumes held, Ruinart, Knopf-Krüger), the synaxaria (Coptic-Arabic PO 1, 11, 16; Ethiopic in Budge; Nikodemos), and the chronicles (Michael the Syrian, John of Nikiu, Jerome, Prosper, Bede, Theophanes). I also opened Photius, Nicephorus (PG 147), Pamphilus/Huet (PG 17), van Braght and Chemnitz.
- **The census.** I read `cic-website/data/world-census.json` directly (see Census, below).

## Missed sources

1. **The Acts of the Forty-Five Martyrs of Nicopolis in Armenia.** These are in the Acta Sanctorum July volume, `acta-sanctorum_julii-tomus-3-lat-grc_palme1868.txt`. The Latin is at lines 11512-11523 and 11665-11690. The Greek is at about 11580-11650 (garbled OCR). In these Acts, the martyr Leontius encourages his companions in prison. He tells them "ea quae accepi a viro, magistro nostro, qui veniebat ex Aegypto, et audisse se aiebat a S. Antonio asceta" (11513-11515). Then comes the story: "Temporibus Maximiani persecutoris fuit puella quaedam Alexandriae, alicujus e divitibus, istic degentibus, ancilla. Nomen ipsi erat Potamiena. Cogebatur a suo Domino ad concubitum. Illa dixit: Ancilla Christi sum, non scortor." (11517-11521). It runs through her answer to the prefect, her plea "Per caput imperatoris … ne jubeas simul et semel me projici in lebetem, sed paulatim demitti", and her death "simul atque pix ad collum pervenit" (11676-11685). Leontius draws his lesson from it: "Videtis, quod mulier, quae erat sola et ancilla … tam magna patientia tyrannum confuderit" (11688-11690). The Bollandists' introduction dates these martyrs under Licinius, about 319 (10709-10712, 10805-10806). It judges the Acts to be later and dramatized (10807-10828).
   - **What it adds:** a second chain back to Antony, through an unnamed teacher from Egypt rather than Isidore. It gives words of hers that no other version has ("I am Christ's slave; I do not play the harlot"). It also shows the story used, very early in its life, as an example told to martyrs.
   - **A fault in the sweep:** the research file's sweep says this volume "treats a second, later Potamiaena and cites the June volume for this one". That is wrong. The "Potamiena juniore" of line 11713 is the Bollandists' modern judgment. The Acts themselves tell the Palladius version of her.
2. **The Syriac Paradise (S4), part of the passage it already quotes, with no row.** Budge 835 reads: "And as they were dipping her little by little into the cauldron, for a very short space of time, immediately the pitch reached her neck it became cold; thus she delivered her soul unto God, and she was crowned with a good martyrdom."
   - **What it adds:** a wonder that only the Syriac version carries (the pitch going cold). It must stay in that witness's voice. Ruinart's note 4 (19160-19163) reports a version where the pitch cooled and the bystanders were confirmed in faith. That note is modern and only leads to this passage; it is not a source.
3. **Thieleman van Braght, Martyrs Mirror (1660).** The file is `van-braght_martyrs-mirror_sohm-elkhart1886.txt`, lines 16722-16775. Van Braght does not simply retell Eusebius. He deliberately leaves her out: "Marcella was the mother of Potamiena (of whom the ancients speak in such commendatory terms, as having also laid down her life for the faith; but whom we pass over, on account of certain remarks which she addressed to Basilides, her executioner.)" (16739-16743). He keeps Marcella, whom he makes a disciple of Origen burned alive, and Basilides "who, from an executioner became a Christian" (16751-16775).
   - **What it adds:** a later writer, named for what he did with the text (`standard/rigor.md`). An Anabaptist martyrology cut her out because of her promise to pray for Basilides. The sweep set this aside as "a retelling of Eusebius". That misdescribes it.
4. **Martin Chemnitz, Examen Concilii Tridentini.** The file is `chemnitz-martin_examen-concilii-tridentini-lat_preuss1861.txt`, lines 119199-119232. Chemnitz cites Eusebius VI.5 as the place where the opinion that the saints pray for the living "mox apparitionibus seu spectris stabiliri coepit". He quotes her promise and Basilides's vision.
   - **What it adds:** a second later writer answering the same text, on the same point (whether the saints pray for the living). Together with item 3, this shows what later writers did with her promise. The sweep set Chemnitz aside as "modern". He wrote about 1566-1573, and rigor.md draws the line by use, not by date.
5. **Parts of S1 that bear on the persecution theme but have no row.** The file treats this theme as part of the story (R1-R5):
   - VI.2.3: "As the flame of persecution had been kindled greatly, and multitudes had gained the crown of martyrdom". This is npnf201 32536-32540; Schwartz 955-956 reads "εἰς μέγα δὴ οὖν τῆς τοῦ διωγμοῦ πυρκαϊᾶς ἀφϑείσης καὶ μυρίων ὅσων τοῖς κατὰ τὸ μαρτύριον ἀναδουμένων στεφάνοις".
   - VI.3.1: "there was no one at Alexandria to give instruction in the faith, as all were driven away by the threat of persecution" (npnf201 32672-32673).
   - VI.3.5: the crowd's rage against Origen, "bands of soldiers around the house where he abode" (npnf201 32776).

   The core table marks VI.2 beyond R2 and R40 as "Origen's own story, no bearing". These lines speak of the persecution itself.

## Sides missed

- **Outsiders and opponents.** No outsider or opponent account is held. The judge Aquila, the crowd and the fellow soldiers appear only through Christian tellers. The "lopsided" paragraph says she left no words of her own. It should also say once that the other side has no voice in the record.
- **Later writers.** The file lists those who carried the story on. It lacks those who cut it or argued over it (items 3 and 4), and the Nicopolis Acts' use of it as an example to martyrs (item 1).

## Row faults

1. **R1.** It cites Schwartz 866-870, but its third Greek fragment, "Θηβαΐδος ἁπάσης αὐτόϑι ὥσπερ ἐπὶ μέγιστον ἀϑλητῶν ϑεοῦ", stands at line 871. The range should be 866-871 or wider.
2. **R5.** It cites Schwartz 1607-1614, but its rendering begins with Plutarch and the first Serenus "by fire". Those come before line 1607, on the preceding page of Schwartz. The range does not hold the whole rendering.
3. **R7, Contested, a wrong witness and a missing variant.** Schwartz's note reads "ἐραστὰσ ATERM Σarm ἀρετὰσ BD | πρὸς ἐραστὰς > A" (1646-1647). The siglum after ">" is Λ, Rufinus's Latin, which the OCR prints as A. Manuscript A is among those that read ἐραστάς, so it cannot also be the one that leaves the words out. Rufinus does lack them: "pro virginitate et pudicitia" (1705). So "one (A) leaves the words out" should read "Rufinus's Latin leaves them out". Also, the note at 1647-1648 ("xai γὰρ --- ἐπήνϑει ATERMΣarm > BDΛ") shows that B, D and Rufinus omit the whole parenthesis about the bloom of her body. The row renders that parenthesis without saying so.
4. **R20, and S2's column and What came of them.** Rufinus's "etenim in nostram usque memoriam ab incolis loci perennis virtutum Potamienae fama celebratur" (1703-1704) renders Eusebius's "εἰς ἔτι νῦν παρὰ τοῖς ἐπιχωρίοις ᾄδεται" (1616-1617). The file uses it as Rufinus's own witness that her fame was still celebrated at Alexandria about 400. The row's place and time ("its memory about 400"), S2's "Written where" column, and the first row of What came of them all treat it that way. Rufinus may mean it, but the line is a translation of Eusebius's "even now". Every place that uses it should say so.
5. **R33.** The rendering's last sentence, "And at that time a great company of holy men and women were made perfect in the church of Alexandria", drops two parts of Budge 835:
   - Budge's gloss "(i.e., they suffered martyrdom)". The quoted words alone do not say whether "made perfect" means martyrdom.
   - The clause "and they became worthy of that land which the meek inherit".

   The row also does not note what Clarke shows. In the Greek line this sentence opens chapter IV, on Didymus: "VERY many indeed of the men and women who reached perfection in the Church of Alexandria were worthy (to inherit) the land of the meek" (Clarke 211). There it speaks of people who reached perfection, not of martyrs who died with her. As rendered, a planner could tell of many martyrs dying with her. No old source in the Palladius line says that.
6. **R34, Contested, incomplete.**
   - The Latin printed by Ruinart (S5) also reads "tempore Maximini persecutoris" (19108). So two of the three Palladius versions held read Maximinus, not one.
   - In the Syriac, "in the days of Emperor Maximinus" stands in the clause about Isidore hearing the story from Antony "where he lived with him in the desert" (831). It does not stand in the story of her death. The row should say that the date attaches to the chain of tellers there.
7. **R38.** It cites Jerome 43452-43456, but the rendering's "passed on by a glorious martyr's death" needs "rii morte transfertur" at 43457.
8. **R39.** It says the Synaxaristes "keeps Palladius's version of her", but it differs at the end. She prays while burning and lives "until her head was covered" (ἕως οὗ ἐσκεπάσθη ἡ κεφαλή, 22696-22699), not her neck. All the bystanders marvel at Christ's power (22699-22703). Its "three hours" agrees with Ruinart's Latin, not with Clarke's one hour. The row should say how it differs. Its Home column reads "card", where every other later telling reads "this story"; that should be checked too.

## Other findings for the mending hand (not counted above)

- **Do not say has a gap.** The tree holds two other men named Basilides at Alexandria. One is the second-century Gnostic teacher, in `valentinian-and-other-gnostic-christianities` in the census. The other is Basilides, bishop of the Pentapolis, to whom Dionysius wrote. He appears in this home's own brief (`alexandria-catechetical.brief.txt` line 37) and card. A row should guard against merging the soldier with either.
- **Writers named aloud is incomplete.**
  - It has no line for the ancient Syriac and Armenian versions of Eusebius. They carry the differing readings in R9 (brothel-keepers), R16 (tortures) and R17 (three days before). If the plan uses any of these, the witness must be credited. `standard/witness-aloud.md` forbids naming it by role alone ("the translator").
  - Rufinus's condition is too narrow. He must also be named if the plan uses her words in direct speech (R23), her noble birth (R21), Basilides as executioner (R20, R22), or the Scripture saying (R25).
  - Item 1 above, if added, needs its own line.
- **The home reasoning holds, but one ground is weak.** Her death has no year, so it may fall in 203 or later, inside `origen`'s window (203-253). The sound ground is `kinds/home.md`: the happening is shared by three people, and no source puts Origen in it. The other exclusions (valentinian, apocryphal, clement) and the choice of `alexandria-catechetical` (150-400; Alexandria, Egypt) are right.
- **Not held, confirmed.** No Greek Palladius, no Syriac or Armenian Eusebius, and no Acta Sanctorum June volume for her. The Junii tomus V held does not name her. No Coptic or Ethiopic synaxarium entry is held; the Ethiopic Basilides entries are Basilides of Antioch. Nicephorus PG 147 does not name her. Michael the Syrian (Chabot I, 191) lists Origen's disciples from Eusebius without her.
- **The shelf run is still owed.** `shelf_leads.py` was not run, because the index is not built. The file says so.

## Census

Each claim was verified in `cic-website/data/world-census.json`:

- `alexandria-catechetical`: start 150, end 400, region "Alexandria, Egypt".
- `voices[5]`: "Potamiaena, a young woman the church remembered by name for her courage under execution, is typical of what survives: her story, never her own words." The file quotes it correctly. The census's "young woman" gives an age the record does not; Eusebius and Palladius say only κόρη, "maiden". The file's Do not say already covers "a young girl".
- `timeline[1]` ("About 202", "Persecution under Severus, and Origen's first pupils"), line 16: "Potamiaena, celebrated for her courage, is tortured and put to death by fire with her mother, Marcella. Basilides, whom Eusebius counts seventh of Origen's pupils to die, led her to her death." The file quotes it correctly. Lines 14-15 hold the five pupils and Herais, as the file says.
- No other entry and no census story names Potamiaena. The other windows are as the file states: valentinian 120-300, apocryphal 180-447, clement 190-212, origen 203-253. The corpus map for `alexandria-catechetical` holds 92 works in 39 files, and has Lausiac History only for chapter IV, as the file says. The Card-Handover row R42 and the Waiting-List entry exist.

## Rows tested and found sound

R2-R4, R6, R8, R10-R19, R21-R32, R35-R37 and R40. Each is copied exactly at its lines, with a rendering that keeps every clause. The confidence tags are in the five-level vocabulary. The Contested rows R9, R16, R17, R21, R26, R27, R30, R35 and R37 each say how the sources differ, and their apparatus readings match Schwartz's notes (1653, 1782, 1783). The six quotes offered match their printed English and their Greek.
