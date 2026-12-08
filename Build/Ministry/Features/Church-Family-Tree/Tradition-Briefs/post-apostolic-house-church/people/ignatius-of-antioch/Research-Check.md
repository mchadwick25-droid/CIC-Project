missed_sources: 11
row_faults: 13

# Research check: Ignatius of Antioch

`python checks/check_record.py --research <folder>` prints only "the record is in step": no `look` lines. Every quoted string is found at its cited lines. The faults below are faults of reading and rendering, which the script cannot see.

## The special test: what is held of the letters

- **Greek of the letters.** The file is right: no edition is held. Only quotations survive, as the "Not held" list says. It misses two: the whole of Romans 5 in the Greek footnote of Migne's Jerome (`jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt` 51373-51395, not only 51383-51387), and Ephesians 19 in a Greek fragment of Origen (missed source 4).
- **Syriac.** The file is right: only the printed English (anf01 8959-9503) is held.
- **Latin.** The file is wrong. "The old Latin version of the letters. Not held" is false for the letter to the Romans. Ruinart prints it whole, twice (missed sources 1, 2). Gildas and Jerome quote Romans 5 in Latin (missed sources 3, 6). The searches failed because the Latin reads "Frumentum sum Dei", not "frumentum Dei", and "Meum desiderium crucifixum est" or "Meus amor crucifixus est", not "amor meus crucifixus".
- **S1 and S2 are real vendored text.** Every own-words row (R1-R85, R130, R131) is copied from `anf01_apostolic-fathers-justin-irenaeus.xml`. That is the printed English of the shorter Greek and of the Syriac, and I checked six of these rows at their lines (below). The labels "Shorter Greek form" and "Syriac version" name the form translated, and each label says "in the printed English". No row claims to copy Greek or Syriac. The only Greek of his own words in rows (R64, R102) comes from Theodoret and Athanasius, as the rows say.

## Missed sources

1. **The old Latin version of Romans, whole** (Ussher's text, in Ruinart). `ruinart_acta-martyrum-sincera-lat-grc_ratisbon1859.txt` 6057-6206. Heading at 6057-6059: "EPISTOLA AD ROMANOS, / Ex eodem Usserio." Lines 6109-6110: "Non suasionis opus, sed magnitudinis est Christia- / nus; quando utique oditur a mundo." Lines 6151-6152: "Meum desiderium / crucifixum est; et non est in me ignis amans aliquam aquam". Line 6115: "Frumentum? sum Dei: et per dentes bestiarum molar, ut mundus". Line 6205: "Scripsi autem vobis haec, in ea quae ante IX. Kalendas Septembris." **Adds:** his own words in an old Latin, the original that quotes 1, 2 and 6 must be rendered from (`standard/rigor.md`, Quotes). It is also a third witness on R44/R84: the old Latin agrees with the Syriac ("great when the world hates it").
2. **A second Latin of Romans, inside the Greek acts in Ruinart's Latin** (Colbert manuscript). Same file, 6266-7400. The acts were set aside, but the letter carried inside them was not seen. Line 6800: "silentii tantum, sed magnitudinis poster." (the Greek form of R44). Lines 6809-6810: "Deum consequi licet. Frumentum sum / Dei, et per ferarum dentes molor, ut". Lines 6842-6844: "A Syria Romam usque terra ma- / rique, noctu et interdiu cum bestiis / pugno, decem leopardis vinctus, quae". Lines 7103-7104: "Meus amor / crucifixus est, nec est in me ignis". **Adds:** a second Latin witness to his words. On R44/R84 it sides with the shorter Greek. The Greek column itself is lost in the OCR.
3. **Jerome, Lives 16, in Latin: his quotations of the letters** (S11 is used, but these parts have no row). `jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt` 51353-51356: "nium dicens : « Ego vero et post resurrectionem * in / carne eum vidi ", et credo quia sit. Et quando / venit ad Petrum, et ad eos qui cum Petro erant, / dixit eis : Ecce palpate me, ei videte, quia, non. sum". Lines 51361-51364: "« De Syria? usque ad Romam pugno ad bestias, / in mari et in terra, nocte dieque ligatus cum / decem leopardis !?, hoc est militibus, qui me / custodiunt". The Latin of Romans 5 runs on to 51420. **Adds:** a Latin of Smyrnaeans 3 and Romans 5, the original for R63 and quote 1. The note at 51373-51395 gives all of Romans 5 in Greek, which is the original for R47's last clauses ("Πῦρ καὶ σταυρὸς, θη- / ρίων τε συστάσεις").
4. **Origen, Homily 6 on Luke, in Greek** (S5 is used in Jerome's Latin only). `origen_commentarii-in-evangelium-matthaei-tomus5-lat_lommatzsch1835.txt` 7191-7196: "Καλῶς ἐν μιᾷ τῶν μάρτυρός / τινος ἐπιστολῶν γέγραπται" — τὸν ᾿Ιγνάτιον λέγω, τὸν / μετὰ τὸν μακάριον Πέτρον τῆς ᾿Αντιοχείας δεύτερον / ἐπίσχοπον, τὸν ἐν τῷ διωγμῷ ἐν Ῥώμῃ ϑηρίοις: μαχη- / σάμενον —' καὶ ἔλαϑε τὸν ἄρχογτα τοῦ ῥδῶνορι τού-- / του ἡ παρϑενία Magías." **Adds:** Origen's own Greek beside Jerome's Latin (R98), and a Greek witness to Ephesians 19 that the "Not held" list leaves out.
5. **Severus of Antioch, Select Letters I.57.** `severus-of-antioch_select-letters-book6-part1_brooks1903.txt` 6705-6716: "Ignatius also the great bishop and / martyr, who fed the church of the Antiochenes after / Peter the captain of the apostles, and, because he was / full of the Holy Spirit, was called "the God-clad," / says in his letter to the men of Smyrna, " Shun / divisions, as the beginning of evils." ' Further also / in another letter of his to those at Philadelphia he says / thus : "If anyone follows a man who makes a schism, / he does not inherit the kingdom of God."". It goes on to quote Ephesians 5 (6716-6720). **Adds:** a sixth-century Syrian later writer who uses his words on unity in a church quarrel. This is a second use of the kind shown for Athanasius and Theodoret, and it carries another reading of "Theophorus" ("God-clad").
6. **Gildas, On the Ruin of Britain 74** (in Mommsen's Chronica minora III). `bede_chronica-maiora-in-chronica-minora-3-mgh-aa-13-lat_mommsen1898.txt` 5317: "Quis  vestrum,  ut  sanctus  martyr  Ignatius  Antiochiae  ul-bis  episcopus," and 5366: "post  adinirabiles  in  Ciiristd  actus  ob  tcstimonium  oius  leonum  molis  Romae  confraotus". Lines 5371-5373 quote Romans 5 in Latin: "'a  Syria  usque  Romam  cum  bestiis  terra  raarique  depugno  die  ac  nocte". **Adds:** a sixth-century British witness (lions, at Rome), and a Latin form of Romans 5 that differs from Ussher's ("o salutares bestias ... quando venient?").
7. **Barhebraeus, Ecclesiastical Chronicle I** (Antioch's bishops). `barhebraeus_chronicon-ecclesiasticum-vol1-lat_abbeloos-lamy1872.txt` 3885-3898: ". Z. Post Evodium, lonktwi igneus*." (the editor's note at 3868-3869 gives the Syriac name, "the fiery one") … "autem : » triticum Dei sum, mox bes-" … "sti*. . Vidit ille angelos alternis" … "Romam pervenisset, jussu Trajani ob- / jectus e.st feris ; obiit ergo et devora-". **Adds:** the Syriac church's own name for him, and a late Syriac witness to the wheat line, the angels' singing and the death at Rome.
8. **Elias of Nisibis, Chronography.** `elias-of-nisibis_opus-chronologicum-lat_brooks-chabot-csco1910.txt` 4261-4262: "io  sunt;  *et  eo  Ignatius  episcopus  Ant[io]chiae  martyrizatus  est  et / stetit  post  eum  Heron." This is under "Annus 421", the Greek era. **Adds:** an eleventh-century Syriac witness to the death and to Heron as successor. It is a third voice against Michael the Syrian's Cornelius (R97, R126), and it gives a year for the Dates table.
9. **Photius, Library.** `photius_library-v1_freese1920.txt` 1797-1799: "inspired Ignatius 2 is referred to? for Dionysius flourished in / the time of the Apostles, whereas Ignatius suffered martyrdom / during the reign of Trajan". Line 10197: "is said that the God-inspired Ignatius first introduced antiphons,". Lines 11763-11765: "The author also says that he sent the letters of the God- / inspired Ignatius to them, asking to be informed if they had / heard anything of him." **Adds:** a ninth-century reader who shows his letters still read, quoted and argued over. The singing by turns is a second witness to R112.
10. **The Ethiopic Synaxarium, 24 Takhshash.** `ethiopian-synaxarium_book-of-saints-ethiopian-church-v2-takhshash-yakatit_budge1928.txt` 5578-5676. Lines 5581-5582: "in preaching, and he went with him to many cities; and after / this, JOHN made him Archbishop of Antioch". Line 5655: "soul desireth that these lions shall chew me up like grain, for". **Adds:** an opposing account. John made him bishop, Trajan tried him at Rome, he was tortured, and the lions left his body. It belongs among the Contested rows on who made him bishop (R103, R105, R113, R114, R123) and on his death.
11. **Bede, Greater Chronicle 309.** Same Mommsen file, 23385-23386: "309  Et   Ignatius    Antiochiae    episcopus    Romam   perdiictus  nier.  2123. / hestiis  tradifur." **Adds:** a second witness, copying Jerome's Chronicle (R101), that carried the Chronicle's entry into the Latin West. It is minor, a "What came of him" row.

## Sides missed

- **Their own voice:** held, but in English only, where a Latin of Romans is held (missed sources 1-3, 6).
- **Opponents':** none survives. The file should say so in a line: he names no opponent, and nothing they wrote is held.
- **Outsiders':** no writer outside the church names him in any held source. The file does not say so.
- **Later writers':** the Syriac and Ethiopic churches are thin. Severus, Barhebraeus, Elias and the Synaxarium are missing. So is Severus's use of his words in a sixth-century quarrel, a use beside Athanasius and Theodoret (What came of them, "His words on Christ were used ...", which should widen to his words on unity).

## Twelve rows tested (and two more)

| Row | Copied exactly? | Confidence right? | Rendering keeps every clause? | Fault |
|---|---|---|---|---|
| R1 | yes (anf01 7083-7090) | yes | yes | — |
| R17 | yes (4969-4976) | yes | no: it adds "flee them as wild beasts", which is not in the quoted words | **fault** |
| R39 | yes (6671-6676) | yes | yes, with the translators' note | — |
| R47 | yes (7090-7112) | yes | no: it adds "Fire, cross, beasts, the breaking of my bones", which is not in the quote. Quote the clause (7107-7112) or drop it | **fault** |
| R49 | yes (7187-7213) | yes | no: it drops "the heavenly bread, the bread of life" | **fault** |
| R57 | yes (7754-7772) | yes; the reading is Contested, with the note | yes | — |
| R80 | yes (8854-8876) | yes | yes; the bracket is noted | — |
| R84 (with R44) | yes (9369-9377) | Contested, but it says only that the Greek and the Syriac differ. The held old Latin agrees with the Syriac (Ruinart 6109-6110), and the Colbert Latin with the Greek (6800). The row must name all four | yes | **fault** |
| R88 | yes (3619-3624) | yes; the Latin "are" is noted | yes | — |
| R98 | yes (Origen 7168-7172) | yes | yes; but the Greek at 7191-7196 is missed (missed source 4) | — |
| R111 | yes (npnf203 39826-39831; PL23 51421-51428) | yes | no: "the world's bread" follows the printed English, which takes "panis mundus" (pure bread) as "bread of the world". Render from the Latin: "that I may be found pure bread" | **fault** |
| R122 | yes (Malalas 19870-19872, 19898-19899) | yes | yes | — |
| R125 | yes (Guidi 7059-7060, 10472-10476) | yes | no: "post eum tertius fuit Eros" means "after him Eros was the third" (third bishop), not "the third after him" | **fault** |
| R127 | yes (Horologion 15536-15552) | yes | yes in substance | — |

Other row faults:

- **R4:** "what it means is Contested, R118, R127". R118 is the Polycarp and John row. The meaning of the name is in R115 (and Severus's "God-clad", missed source 5). **fault**
- **Quote 1** (Romans 5): "The original" gives only the Greek footnote. The Latin is held (Ruinart 6125-6127, 6842-6846; Jerome 51361-51364; Gildas 5371-5373), and the full Greek runs to 51395. **fault**
- **Quote 2** (the wheat): the original column omits the Latin of the letter (Ruinart 6115, 6809-6810). **fault**
- **Quote 6** (Romans 7): "not held: no Greek or Latin of Romans 7". This is false: Ruinart 6151-6152 ("Meum desiderium / crucifixum est") and 7103-7104 ("Meus amor / crucifixus est"). Render from these. The Do-not-say line on "my love" (R49, R85) should note that the old Latin reads "desiderium", "desire". **fault**

## Each Contested row

Most say how the sources differ (R44, R57, R63, R84, R88, R90, R96, R97, R100, R103, R105, R106, R109, R110, R113-R117, R122, R123, R125, R126). Three do not:

- **R99:** "the year is Contested". It does not say which years the sources give against it (Jerome's eleventh year of Trajan, R111; the Martyrdom's ninth, R117; the Horologion's 107 or 109, R127; Elias's year 421 of the Greeks, missed source 8). **fault**
- **R118:** "Contested (the tie to John)". It does not say that his own letters are silent on it, and that only the Chronicle names him a hearer (R100). **fault**
- **R119:** "Contested: a later account". It does not say how the accounts of his death differ: beside the temple here; the theater in Chrysostom (R108); lions in Jerome (R111); Antioch in Malalas (R122). **fault**
