missed_sources: 3
row_faults: 6

# Research check: the Scillitan martyrs of Carthage, 180

Run 2026-12-11 by a fresh hand, against `Research.md` as it stands. `python checks/check_record.py --research <folder>` (from `Engine/`) prints only "the record is in step": no `look` lines, so the twelve rows below were chosen across the sources by this hand.

The sweep was my own: the map (`cic/corpus-map/post-apostolic-house-church.yaml`), then the Library by Scillit-/Scilit-/Scyllit-/Squillit-/Σκιλλ-, Speratus in Latin and Greek, Nartzal-/Nartal-/Narzal-, Cittin-, Ischle, Vigellius, and the key phrases of the Acts ("honorem Caesari quasi/tamquam Caesari", "mysterium simplicitatis", "in re tam iusta", "ipsud uolo", "hodie martyres"). The search covered the collections of acts and passions, the conciliar volumes (Mansi), the sermon collections, the liturgical books and the martyr notices in the Acta Sanctorum. `cic/texts/INDEX.sqlite` is not built, so `shelf_leads.py` was not run.

## Missed sources

### 1. Augustine, Sermon 37: a third sermon for their feast, quoting Donata

`Research.md` lists this sermon under Not held: "the Migne text in the Library (`augustine_sermones-1-340-lat_migne-pl38.txt`) is too poor a scan to find it; not used." That is wrong. The sermon is found at once by its incipit, and its text reads cleanly. It is also in Gaume.

- `augustine_sermones-1-340-lat_migne-pl38.txt` 15120 "SERMO  XXXVII  *  (a)."; 15147-15148 "pro  tempore, qn®  Dominus  suggesserit,  dicam.  Dies" … "enim  est  martyrum  :  et  ideo  magis  laudanda  est  ma¬"
- 15178-15181 "qui  de  quacumque  alia  muliere.  Quanquam  et  in  re¬" … "citatione  passionis  martyrum  audivimus  feminas ,  de" … "quibus  decenter  loquamur  :  sed  nec  eas  praetermit¬" … "timus  ,  quando  earum  matrem  laudamus."
- 15901-15906 "Ordinate  in  me  charitatem.  Beata  filia  ejus  in  hoc  or¬" … "dine  constituta,  cujus  inter  exteras  celebramus  hodie" … "passionem,  paulo  anle  audivimus  confessionem,  ordi¬" … "nans,  linguam  suam  :  Honorem,  inquit,  Cxsari" … "quasi  Cxsari,  timorem  autem  Deo.  Os  suum  aperuit" … "attente,  et  ordinem  posuit  lingum  sum."
- The same text is in `augustine_sermones-ad-populum-lat_migne-gaume1841-t5.txt` 15350, 16165-16167.
- Morin gives its manuscript heading, which places it on their feast: `augustine_sermones-post-maurinos-reperti-lat_morin1930.txt` 833-835 "SERMO HABITUS IN NAT. MARTYRUM SCILITANORUM IN BASI-" … "LICA NOVARUM UBI DICITUR : MULIEREM FORTEM QUIS" … "INVENIET PROCUL. Prestavit nobis qui diem istum. Maur. 37." See also 6092-6097, where Morin counts it as one of "tres" sermons on these martyrs that survive.

What it adds:
- a second sermon in which Augustine quotes Donata's answer ("she ordered her tongue");
- a second witness that the passion was read aloud on the feast, "in the reading of the passion of the martyrs we heard of women", and that "a little before, we heard her confession";
- "it is the day of the martyrs".

It strengthens R44 and R45 and the first line of What came of them. It also corrects the Not held entry. Augustine's preaching on the feast then rests on three sermons, not two (R43-R46).

### 2. The Mozarabic office and mass of Saint Speratus and his companions, with a hymn that retells the hearing

The sweep set aside the Mozarabic books on two grounds: Férotin's mass of Speratus and Marina, where Speratus appears only in the title, and the "Scillitana civitas" of the Cucufas mass. Neither reason covers the Breviarium Gothicum. Its office "of Saint Speratus and his companions" holds a hymn that tells the happening.

- `mozarabic-liturgy_breviarium-gothicum-pl86-lat_migne1862.txt` 111259 "10  rttTO  SAMCTl  tPBtATl   KT  fiOOITIM  E#US." (= in festo sancti Sperati et comitum eius), under the July feasts (110131)
- 111276-111279 "Speraii  Sancii  m^rtyris" … "PaUoam  virliktis  inclyiam" … "All6ruis  invicem  choria" … "iJymnis  can&iout  mysiicit."
- 111281-111284 "Iluoc  urbt  praap6ileos  Afric»" … "CarihHigo  servai  M4riyrem :" … "Amplectiique  Occiduos" … "Cbrisio  didktus  P6pulut."
- 111286-111289 "Florci  ejusdem  iumulus" … "Eximiis  virtulibus;" … "lU  ptsti6ois  gl6riam" … "AiiH>lincciit  iiirocola*"
- 111291-111295 "llic  sacris  cum  sod^liboSy" … "•Duin  c6giiur  ad  viciimam«" … "Negftvit,  esse,  (6rlii6r«" … "Thura  libaiida  id6lis." … "Excl^mai  nainque  proilnus :"
- 111303-111307 "Qiristi  miuister  rgo  »iim," … "QiiiisqHe  viddlts  Stkios," … "Ta!es  ad6ssc  cr^Jiie."
- 111309-111312 "llit  dictts  ^r.Tsiil  jm|»i4ts" … "Goiniii6tu8  ir^  insaiiir," … "Ferfre  jnbel  gladio" … "C7lla  pi6nim  Mfirlyriim."

In plain sense: Carthage, the foremost city of Africa, keeps the martyr, and the western peoples hold him dear. His tomb flourishes with great wonders. Brought with his companions to the sacrifice, he refused to offer incense to idols, and cried out at once: "I am a minister of Christ, and believe that the companions you see are such." At this the impious governor, driven to mad anger, ordered the martyrs' necks given to the sword.

The office's prayers name "Speratus and his companions" (111369, 111411). The mass in the Missale Mixtum does the same: `mozarabic-liturgy_missale-mixtum-pl85-lat_migne1862.txt` 80781 "In  fe$to  Sancii  ^  Sperati  :  et  eju$  eomitum,"; 81282 "suffragia  Sanctoroni  Martyrum  Sperati  vel  coniitum"; 81297 "et  exemplo  Martyruin  tuorum  Sperati  vel  comiiQu)". Férotin's listing of the office names the hymn: `ferotin_liber-mozarabicus-sacramentorum-lat-fra_1912.txt` 64705-64708 "Ymnus : Spe-" … "rati sancti martiris".

What it adds:
- a later writer outside Africa: the feast was kept in the Spanish (Mozarabic) rite;
- a retelling in verse, with the hymn's own claims: wonders at the tomb, Speratus as "minister of Christ", a refusal to offer incense, a governor's anger.

The last two belong in Do not say, as the hymn's reading against the older Latin and the Greek (compare R21 and R38-R39). The notes in the Missale Mixtum around 80900-81240 are Lesley's, a modern editor's, and are not for the brief.

### 3. A part of their own source with no core row: Robinson's apparatus to the Latin (S1)

The core table says of Robinson's apparatus (7411-7422, 7490-7497, 7531-7548, 7634-7638, 7664-7675): "R19, R20, R21; the rest are spelling variants, no rows." Opened line by line, the rest are not spelling variants. The manuscripts differ on words that rows quote and render.

- The date, 7416-7417: "1 Praesente bis et Claudiano consulibus] B; In diebus illis presidente bis" … "Claudiano consule A; Presente Claudiano consule C". Robinson's printed date formula comes from manuscript B. Manuscript A names only Claudianus; manuscript C names "Praesens Claudianus" as one consul. Bears on R1 and the Dates table.
- Cittinus, 7537-7538: "om. alium A 8 om. deum A nostrum]-+TIesum" … "Christum A". In manuscript A, Cittinus fears no one "but our Lord Jesus Christ who is in heaven". Bears on R7.
- Additions in B and C to Cittinus, Vestia and the second confession, 7538-7543 and 7635-7637: "caelis}+ ipsum solum timemus (timere studemus C) ex toto corde"; "sum]+nec aliud (aliam C) me esse profiteor"; "sum] + et indesinenter" … "dominum deum meum colo et adoro (et trinitatem deum credo et adoro et colo" … "B) qui fecit caelum et terram, mare et omnia quae in eis sunt BC". The same later layer as R21, and not recorded.
- The answer on deliberating, 7548-7549: "iusta, nulla est commutatio A;" … "bona non est deliberatio BC (Cf. Acta S. Cypriani Ruin. p. 217 in re tam iusta" … "nulla est consultatio)". No one manuscript reads the printed "In re tam iusta nulla est deliberatio". Bears on R11, which is offered as a quote.
- The case and the books, 7549 and 7634: "capsa] B; causa A"; "20 libri] A; uenerandi (-da B) libri legis divinae BC Pauli]+apostoli BC". B and C read "the venerable books of the divine law, and letters of Paul the apostle". Bears on R12.
- Nartzalus and the herald, 7667-7668: "sumus] esse meruimus BC"; "dici iussit] A; iussit duci (+sanctos ut decollarentur C) BC".

What it adds: the Latin manuscripts' own differences on the date, on Cittinus's words, on the books and on Speratus's answer. These need rows, or notes on the rows they touch, as R19-R21 already do for others.

### Leads checked and not counted

- `mansi_sacrorum-conciliorum-collectio-tomus-10-lat_welter-facsimile1901.txt` 95428 "Cefalenfis, ut fupra. Scilitanz, ut fupra." This is a bishop Pariator "of the church of Scilli" among the bishops of Africa whose letter was read at Rome in 649. It shows the town's church in the seventh century, as R48 does for 411. It is not on the martyrs, so it is not counted. A later hand may add it under Names and place if R48 is kept.
- Gregory the Great's "Scyllitanus" (`gregory-great_registrum-epistolarum-t2-pars1-libri-8-9-lat_ewald-hartmann1893.txt` 1976) is Scylacium in Italy. It is not this place.
- `van-braght_martyrs-mirror_sohm-elkhart1886.txt` 16501 repeats Tertullian on Vigellius Saturninus, with "the righteous judgment of God" as van Braght's own words. It is a later retelling of R42, and adds nothing on the martyrs.

## Sides of the record

- **Their own voice:** held (S1, S2). The Latin manuscripts' own differences are under-recorded (missed source 3).
- **Opponents':** only the proconsul's words inside their own record. No account from his side is held, and Not held says so. Tertullian's line on Vigellius Saturninus (R42) is a Christian's, not an opponent's.
- **Outsiders':** none held, and none found in this sweep.
- **Later writers':** held for Carthage and Africa (Tertullian, Augustine, Victor, the Conference of 411, the Passion of Felix, the Latin retellings). Missed: Augustine's third sermon (missed source 1), and the whole later life of the feast outside Africa, in the Spanish rite (missed source 2). What came of them should gain a row for the feast kept in Spain, with its hymn.

## Twelve rows tested

| Row | Copied exactly? | Confidence right? | Rendering keeps every clause? | Fault |
|---|---|---|---|---|
| R1 | yes (7375-7380) | the date formula is B's reading; A and C differ (apparatus 7416-7417), and the row does not say so | yes | **fault** |
| R2 | yes | yes; the Greek difference is noted (R24) | yes | — |
| R5 | yes | yes; the restored "King of kings" is noted (R20) | yes | — |
| R11 | yes | rated Documented with no note, though no manuscript reads the printed words: A "commutatio", B and C "in re tam bona non est deliberatio" (7548-7549). The Greek supports the sense. The row is also offered as a quote | yes | **fault** |
| R14 | yes ("uluere" noted) | yes | yes | — |
| R16 | yes | yes; Generosa's omission in A is noted | yes | — |
| R24 | yes (1476-1480, 1510) | Contested, and it says how they differ | yes | — |
| R31 | yes (1598-1602) | Contested, and it says how they differ | yes | — |
| R33 | yes (1606-1632, 1650-1651) | yes | no. "and the others [the word is unclear in the manuscript]" drops the edition's word. Gebhardt prints Usener's correction "τοὺς ἀφάντους", "those not seen", that is, those not present (1622-1623; note 1630 "28 ἀφαυτοὶς cod., corr. U."). The rendering should give "those not present (an editor's correction of a garbled word)" | **fault** |
| R37 | yes (1673-1674, 1687-1689) | Contested, and it says how they differ | yes | — |
| R42 | yes, in both files | yes; the identification is rated apart | yes | — |
| R48 | the words are exact, but "E diverfoDonatum habeo" stands on line 13062, outside the cited range 13056-13061 | yes | yes | **fault** (cited lines) |

Also opened beside these: R7, R12, R19, R23, R25, R26, R29, R35, R40, R41, R43, R44, R45, R46, R47, R49 and R50. The quoted words are exact in each.

Two of them are faults, both from the apparatus (missed source 3):
- **R7: fault.** It renders Robinson's printed "domnum Deum nostrum" with no note. Manuscript A reads "our Lord Jesus Christ" and omits "alium" and "nos" (7537-7538).
- **R12: fault.** See the Contested test below.

## Rows rated Contested

| Row | Does it say how the sources differ? |
|---|---|
| R12 | **No (fault).** "the Greek and the later Latin differ, R31, R40" points elsewhere without saying how. It also misses the row's own manuscripts: A reads "causa" for "capsa", and B and C read "uenerandi libri legis divinae" and "Pauli apostoli" (7549, 7634) |
| R18 | yes |
| R20 | yes |
| R21 | yes |
| R24 | yes |
| R31 | yes |
| R35 | yes |
| R37 | yes |
| R38 | yes |
| R39 | yes |
| R40 | yes |
| R41 | yes |

## Row faults, in one list

1. R1: the date formula's manuscript differences are not recorded (A: "In diebus illis presidente bis Claudiano consule"; C: "Presente Claudiano consule"). The Dates table's "the consuls the Acts name" needs the same note.
2. R7: manuscript A's "dominum nostrum Iesum Christum" is not recorded.
3. R11: the printed words are an editor's reading. A and B-C differ, and this is not recorded. It is also offered in Quotes.
4. R12: the Contested note does not say how the sources differ, and misses A's "causa" and B-C's "venerable books of the divine law".
5. R33: the rendering drops "τοὺς ἀφάντους" (Usener's correction: "those not present").
6. R48: the quote's last words lie on line 13062, outside the cited 13056-13061.
