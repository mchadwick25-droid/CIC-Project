# Card edits: the grandsons of Jude before the emperor Domitian

The story has no card of its own. Its item is made for `documentedStories` on `post-apostolic-house-church` in `cic-website/data/world-census.json`, which holds none yet. `grandsons-of-jude.card.json` is the item without `text`; the release adds the brief as `text`, one part, final newline removed. The pieces the item cannot hold are changes to the home tradition's existing card (`../../post-apostolic-house-church.card.json`, which the census already carries), listed below with old words, new words and evidence. Row numbers are those of `Research.md`. Nothing in the census was edited.

The home is `post-apostolic-house-church`. Its census window is 70 to 200 and Domitian reigned 81 to 96, so the happening falls inside it. The Palestinian church (`palestinian-church-pre-constantinian`, span 185 to 312) does not hold it by window, and Open-Gaps 532 records that its card years do not match its census window. No held source places the two men in Palestine either (Research, Home).

Checked by reading only: each `printed` string was found at its file and lines by the validator's own folding rule (a read-only comparison, the note-stripping reading included); each `modern` is a quoted span of the brief; every line range in `sources` lies inside its file. `node tools/validate-census.mjs` was not run on a census copy, because this hand writes only inside the story folder. The card check or the release runs it.

## Fields of the item

| Field | Value | Evidence |
|---|---|---|
| title | The grandsons of Jude before the emperor Domitian | the plan's title ("the grandsons of Jude before Domitian"), with the emperor named by his plain role. The brief has no title file for a one-part story. |
| when | in Domitian's reign, 81 to 96; no year is given | Research, Dates: the reign is fixed (Widely Accepted); no held source gives a year for the hearing (R2, R13). The brief says near the end of the first century; the Chronicle sets the order near the end of the reign (R20), and that is a later writer's placing, so the card gives the reign. |
| tier | 1 | see The tier, below. |
| verification | checked directly against the primary text | see Verification, below. One flag. |
| teaser | two sentences, 44 words | stands on R1, R2, R4, R5, R6, R7, R8, R9. The qualifier "said to have been the Lord's brother" is Hegesippus's own (R1). "Denounced" renders the Greek for informed against (R2). The order and the decree are left to the caveat and the lines. |
| caveat | one source; whose words are whose; the order and the Chronicle; the accusers; the motive and the decree; no Roman record; later accounts; the Bruttius report; names, place, year; the Contested relationship; no title and "witnesses" | R1-R14, R19, R20, R22, R23, R25, R26, R31; Research, Not held, Do not say. Every claim is one the brief makes or one the research rates. "No Roman record is held" stands on Research, Not held ("any Roman record of the hearing or of a decree ending a persecution"). The Bruttius sentence stands on Jerome's Latin Chronicle (see Not found). |
| sources | nine | Card-Handover, Sources this brief stands on: S1 (twice, English and Greek), S2, S4; and S3 (Tertullian), S8 (Michael the Syrian), S11 (Origen), S6 (Epiphanius) and S7 (Jerome, Against Helvidius), which the caveat names. Each carries `file` and `lines`. |
| quotationOriginals | two, one for each quoted span of the brief | below |
| modernWorks | McGiffert's English; Routh's Greek; Fotheringham's Latin; Chabot's French | the editions and translation the quotations were rendered from and checked against (`standard/rigor.md`: a tool, never a witness). One line each on what it covers. The year 1890 follows the form the census already uses for this volume; the other three come from the file headers (`cic/texts/` headers: 1846, 1923, 1899). |

### The tier

`kinds/story.md` and the Construction Framework's four tiers (`Build/reference/L4-Templates/Story_Repository_Chunk_Template.md`): 1, a named author's text; 2, a collection; 3, a hagiographic or attributed tradition; 4, a reconstruction. Tier 1 maps to Documented or Widely Accepted; tier 2 to Widely Accepted or Dominant Modern Reconstruction; tier 3 to Contested for the portrait; tier 4 to Inferential-Thin (template, check 5).

I set **1**. The story stands on one named author, Hegesippus, whose Memoirs are lost and survive only in what Eusebius of Caesarea quotes and retells. Every row of the hearing and of what came after is rated Documented in the research, as "what Hegesippus says" (R1-R11, R14, R30). That matches tier 1. It is not tier 2: Eusebius's quoting passes on one author's text, and no collection or community memory is in play. It is not tier 3: the hearing has no wonder and no formation portrait, and Hegesippus reports it as a happening, though Eusebius calls the accusation by heretics "an ancient tradition" (R13), and the card keeps that piece in his voice. It is not tier 4.

What is carried, not lost, in tier 1:
- It is one source at second hand. From the showing of the hands to the release, the words are Eusebius's retelling of Hegesippus, not Hegesippus's own (R7-R10).
- Domitian's order against David's line is Eusebius's word (R13) and the Chronicle's (R20), not Hegesippus's quoted words. Eusebius is a named author and a later one; the order is tier 1 in his text, and the caveat says whose word it is.

**Flag for Mark and the card check.** The strict reading of "a named author's text" could ask whether text that survives only as quotation and retelling is that author's text. I read it as yes, because the named author is Hegesippus and the rows rate Documented as what he says. If the card check reads it the other way, the only alternative the template offers is tier 3, which would mean Contested for the portrait, and the rows do not rate that way. This is Mark's call to confirm.

### Verification

I set "checked directly against the primary text". The Greek of the Hegesippus passages is held (Routh) and was read for the hearing, the answers, the release and the leading of the churches (Source-Check). The brief's two quotations are rendered from it. Against that:
- The Greek of Eusebius, Church History Books I to V, is not held. His own words around the quotations (R13 the order and the accusers, R14 the testimony, R15, R16, R17, R24) were read in McGiffert's English only. The caveat says so.
- Routh's scan is poor, with the columns mixed (Research, Sources held, S1).
- Michael the Syrian is read in Chabot's French; the Syriac is not held.

If the card check judges that the English-only parts are too many for "directly", the value to use is "checked against the primary text in translation". I kept the stronger value because the story's core text, Hegesippus's account, is read in Greek. **Flag for the card check and Mark.**

## The quotes

Each `modern` is the brief's own span, copied from `grandsons-of-jude.brief.txt` (the first span runs across two sentences and is one entry). Each `printed` was found at the English file and lines named (McGiffert's English of Eusebius, in Nicene and Post-Nicene Fathers, second series, volume 1, as printed before 1931).

| modern (the brief) | printed (NPNF 2.1) | printed lines | the Greek, where it stands | reading |
|---|---|---|---|---|
| Then they showed their own hands. The hardness of their bodies, and the calluses that constant work had pressed into their hands, were the proof that they worked the land themselves. | Then they showed their hands, exhibiting the hardness of their bodies and the callousness produced upon their hands by continuous toil as evidence of their own labor. | 16919-16922 | Routh 11897-11917 (Eusebius's indirect retelling, ἐπιδεικνύναι) | minor |
| they came and led every church, as witnesses and as the Lord's own family. | They came, therefore, and took the lead of every church as witnesses and as relatives of the Lord. | 19380-19394 | Routh 12004-12010 (Hegesippus's own words, ἔρχονται οὖν καὶ προηγοῦνται πάσης ἐκκλησίας ὡς μάρτυρες, καὶ ἀπὸ γένους τοῦ Κυρίου) | minor |

**Why no `original` is given.** The validator's `original`, `originalFile` and `originalLines` must go together and the Greek must stand in those lines by its folding rule. Routh's Greek is scanned with other columns and running heads mixed between its lines (for the hands, lines 11897-11917 carry stray marks and the Latin of Valesius's version between the Greek lines). Tested by reading only: short Greek runs inside one line fold into the lines (for example "μαρτύριον τῆς αὐτουργίας τὴν τοῦ" and "προηγοῦνται πάσης ἐκκλησίας ὡς μάρτυρες"), but the full Greek of each span does not. I did not give a partial Greek as if it were the whole. Each `uncertain` note says the rendering is from the Greek in Routh and names the lines. For the release: either an entry in `tools/quote_scan_readings.json` for those lines (the scan reading, read by a person against the page image, which Research asked for) so a full `original` can be set, or leave the Greek out. That is the release's and Mark's call.

**The readings are provisional.** Under `steps/card-check.md` the card check sets each `secondReading`. Both are over six words, so neither can carry "checked at card". I set both "minor", on the source checker's own notes (`Source-Check.md`, My renderings of the quotes):
- The hands: the source checker's rendering is "as proof that they worked with their own hands"; the brief says "worked the land themselves", which narrows the Greek's own labor (αὐτουργία). Every clause is kept.
- They led every church: the Greek's linking word οὖν (so) is dropped and Once released stands in for it. The word own in "the Lord's own family" is the brief's; the Greek is ἀπὸ γένους τοῦ Κυρίου. The source checker called this "same"; I set "minor" because of the added word.

For the release, `tools/quote_renderings.json` needs one listing for each of these two spans, as our own English of a Greek original: the two `modern` strings above, Routh's Greek as the original (file `cic/texts/apologists-fragmentary_reliquiae-sacrae-vol1-lat-grc_routh1846.txt`, lines 11897-11917 and 12004-12010). Its validation needs `original.file` among the files the entry cites, which the item's `sources` give (Routh is source 2).

## Changes to the existing home card

The home card's timeline holds one period for the story, "Under the emperor Domitian" (period index 0 of 23), with one line. It holds in the main. These are the changes to it and the additions, in the order of the card. Where a Scillitan-story period is also listed (`../scillitan-martyrs-180/Card_Edits.md`), both are inserted in the same gap; the order between the Tertullian periods is for the release.

### Changes to existing words

| Where | Old words | New words | Evidence |
|---|---|---|---|
| Period 2 (existing index 0), `witness` | Hegesippus, in the words Eusebius keeps | Hegesippus, as Eusebius quotes and retells him, and Eusebius in his own words | The brief says Eusebius "quotes it and retells it". Eusebius quotes Hegesippus's words on the land (III.20.1-4) and on the leading of the churches (III.32.6), and retells the rest in indirect speech (III.20.5-8; McGiffert's note, `npnf201...xml` 16908-16917). The order and the accusers (R13) and the testimony (R14) are Eusebius's own words. |
| Period 2, line 1, `text` (becomes 2.2, 2.3, 2.6, 2.7, 2.11) | Hegesippus says the grandsons of Jude, said to be the Lord's brother, were still living. They were brought before the emperor Domitian. They owned only thirty-nine acres of land, and they showed their hands, hardened by constant work. Afterward they led the churches, as witnesses and as the Lord's relatives. | the same words, split into the lines below in the record's order, each sentence kept where it holds. "They owned only thirty-nine acres of land" becomes "thirty-nine plethra, a Greek measure of land", and the nine thousand denarii are added with it | The Greek gives the land as thirty-nine plethra and says the nine thousand denarii were its assessed value, not money held (R5, R6; Routh 11881-11897). "Acres" is McGiffert's English. Research, Do not say: "thirty-nine acres" and "they had nine thousand denarii in cash". |
| Period 2, line 1, `note` | Hegesippus wrote after the time of Anicetus, bishop of Rome; Eusebius keeps his words. | Hegesippus wrote after the time of Anicetus, bishop of Rome; Eusebius quotes some of his words and retells the rest. | The first clause holds (Eusebius IV.22.3). "Keeps his words" claims more than the sources give: the hands, the answer on the kingdom, the release and the first leading of the churches are Eusebius's retelling (R7-R10), not Hegesippus's words. |
| Period 2, line 1, `reference` | Eusebius, Church History III.20, `npnf201...xml` lines 16866-16869, 16882-16883, 16905-16906, 16919-16921, 16938 | one reference for each new line, below | The old list is split to the lines it stands under, with the ranges widened to hold each whole sentence. |

Not changed: the period's headline and `when`, and the first sentence of line 1 ("Hegesippus says the grandsons of Jude, said to be the Lord's brother, were still living."), which holds against R1.

### The new periods: order and place

| Period | Where it sits | `when` | headline |
|---|---|---|---|
| 1 | first in the timeline, before the Domitian period | After the fall of Jerusalem in 70 | Vespasian has David's line sought out, and Symeon is chosen to lead the church at Jerusalem |
| 2 (existing) | where it stands | Under the emperor Domitian | The grandsons of Jude stand before the emperor |
| 3 | after "Date unknown" (the Didache) and before "Early in the 2nd century" | Under the emperor Trajan | Symeon, son of Clopas, is accused for the same cause |
| 4 | after "Near the end of the 2nd century" | About a century after Domitian | Tertullian says Domitian soon stopped what he began |
| 5 | after period 4 | In the 3rd century | Africanus tells of the Lord's relatives, and Origen of the dispute over the brothers |
| 6 | after "4th century" | Late in the 4th century | Jerome's Chronicle carries Domitian's order, and Epiphanius and Jerome read the Lord's brothers |
| 7 | after period 6 | The 5th century and later | Later chronicles repeat Domitian's order |
| 8 | after period 7, before "1873 and 1883" | In the 12th century | Michael the Syrian tells the hearing again, with a second reason why Domitian stopped |

Each reference below is a path under `cic/texts/`, as the other lines of the card give them. "NPNF" is `npnf201_eusebius-church-history-life-of-constantine.xml`, "Routh" is `apologists-fragmentary_reliquiae-sacrae-vol1-lat-grc_routh1846.txt`.

### Period 1 (new): after the fall of Jerusalem in 70

No `witness`; each line names its writer.

1.1. when: date unknown. text: Eusebius says that Vespasian, after the conquest of Jerusalem, gave orders that all of David's line be sought out, so that none of the royal race would be left among the Jewish people. In consequence, he says, a most terrible persecution again hung over the Jewish people. reference: Eusebius, Church History III.12, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16550-16555. note: Eusebius does not say whose report he gives. Michael the Syrian tells the same order, with killing, below. (R16)

1.2. when: date unknown. text: Eusebius says it is said that the apostles and disciples of the Lord who were still living came together from all directions with the Lord's relatives, most of whom were still alive, to take counsel on who was worthy to succeed James. They all with one consent pronounced Symeon, son of Clopas, worthy to be bishop of that church. He was a cousin, as they say, of the Saviour. reference: Eusebius, Church History III.11, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16485-16509, 16529-16530. note: Eusebius gives this as a report and names no source for it. Hegesippus's own words on Symeon follow. (R15)

1.3. when: date unknown. text: Hegesippus says that after James the Just had suffered martyrdom, Symeon, son of the Lord's uncle Clopas, was appointed the next bishop. All proposed him as second bishop because he was a cousin of the Lord. reference: Eusebius, Church History IV.22.4, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 24719-24726. (R18)

### Period 2 (existing): under the emperor Domitian

Period `when`: Under the emperor Domitian. Period headline: The grandsons of Jude stand before the emperor. Period `witness`: Hegesippus, as Eusebius quotes and retells him, and Eusebius in his own words (changed above).

2.1 (new). when: date unknown. text: Eusebius says that Domitian had commanded that the descendants of David be put to death. An ancient tradition says, he adds, that some heretics accused the descendants of Jude on the ground that they were of David's line and related to Christ himself. Eusebius then gives Hegesippus's words. reference: Eusebius, Church History III.19, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16845-16857. note: Heretics are people Eusebius held to be false Christians. The order and the accusers are Eusebius's own word, given as an ancient tradition. Hegesippus's own words, below, say only that information was given. The Latin Chronicle gives the order too, with a reason, below. (R13; the plan's "Domitian's order" and "the heretics as accusers")

2.2 (existing, first sentence kept). when: date unknown. text: Hegesippus says the grandsons of Jude, said to be the Lord's brother, were still living. reference: Eusebius, Church History III.20.1, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16867-16869. note: Hegesippus wrote after the time of Anicetus, bishop of Rome; Eusebius quotes some of his words and retells the rest. Brother here means a relative in the Lord's human family. Later writers disagree on what it means, below. (R1; the plan's "Jude's relationship")

2.3 (new, with the old sentence kept). when: date unknown. text: Hegesippus says they were informed against as belonging to David's family. A soldier called the evocatus, one called back to service after his time was done, brought them before the emperor Domitian. reference: Eusebius, Church History III.20.2, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16881-16883; Routh lines 11823-11829. note: The Greek word is the one for a denunciation. Hegesippus names no informer, no place for the hearing and no name for the soldier. Rufinus's Latin reads Revocatus as a man's name, as a note in Routh's edition quotes it (lines 14096-14100); Rufinus's own text is not held. (R2; the plan's "the evocatus")

2.4 (new). when: date unknown. text: Hegesippus says Domitian feared the coming of Christ, as Herod also had feared it. reference: Eusebius, Church History III.20.2, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16895-16896; Routh lines 11833-11865. note: This is Hegesippus's reading of the emperor's motive. Herod is the king who, in the Gospel story of the child Jesus, feared him. (R3)

2.5 (new). when: date unknown. text: Domitian asked them whether they were descendants of David, and they confessed that they were. reference: Eusebius, Church History III.20.3, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16896-16897; Routh lines 11865-11869. (R4)

2.6 (new, with the old words moved and corrected). when: date unknown. text: Domitian then asked how much property they had, or how much money. Both answered that they had only nine thousand denarii, Roman silver coins, half belonging to each. They did not have it in silver. It was the value of a piece of land of only thirty-nine plethra, a Greek measure of land, and from it they paid their taxes and supported themselves by their own labor. reference: Eusebius, Church History III.20.3-4, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16897-16908; Routh lines 11873-11897. note: The printed English says thirty-nine acres. The Greek says plethra, and nine thousand denarii is the land's assessed value, not money they held. These words are Hegesippus's own, as Eusebius quotes them. (R5, R6)

2.7 (new, with the old words moved). when: date unknown. text: Then they showed their hands, hardened by constant work, as the proof of their own labor. reference: Eusebius, Church History III.20.5, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16919-16922; Routh lines 11897-11917. note: From here to the release the words are Eusebius's close retelling of Hegesippus, in indirect speech, not Hegesippus's own quoted words. (R7; the plan's "the Memoirs lost; which words are whose")

2.8 (new). when: date unknown. text: Asked about Christ and his kingdom, of what kind it was and where and when it would appear, they answered that it was not of this world or of the earth but heavenly, a kingdom of angels. It would appear at the end of the age, when he would come in glory to judge the living and the dead and to give to each person according to what they had done. reference: Eusebius, Church History III.20.6, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16924-16930; Routh lines 11917-11937. note: Told in report. No words of the two men survive as their own; Michael the Syrian, below, gives them speech. (R8)

2.9 (new). when: date unknown. text: Domitian did not pass judgment against them. Despising them as of no account, he let them go. reference: Eusebius, Church History III.20.7, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16932-16934; Routh lines 11983-11989. note: The emperor's contempt is Hegesippus's reading, in Eusebius's retelling. In Michael the Syrian's telling the emperor rejoices. (R9)

2.10 (new). when: date unknown. text: Eusebius's retelling adds that Domitian by a decree put a stop to the persecution of the Church. reference: Eusebius, Church History III.20.7, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16934-16935; Routh lines 11989-11998. note: No Roman source we hold tells of such a decree. Why Domitian stopped is told three ways: here, by Tertullian, who says he had something of the human in him, and by Michael the Syrian, who adds a philosopher's word. (R9, R19, R26; the plan's "the decree" and "No Roman account confirms")

2.11 (existing sentence kept, with the leading of the churches added). when: date unknown. text: Afterward they led the churches, as witnesses and as the Lord's relatives. Hegesippus says that when peace was established in every church, they remained until the reign of Trajan, who became emperor in 98. reference: Eusebius, Church History III.20.8 and III.32.6, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16937-16940, 19380-19394; Routh lines 11989-12001, 12004-12010. note: Witnesses is the Greek word that also gives martyrs; here it means people who spoke for Christ before a judge, and these two lived on. The record gives them no title in the churches; it says only that they took the lead of every church. In Eusebius's retelling they ruled the churches because they were witnesses and relatives of the Lord; the leading is also in Hegesippus's own words. (R10, R11; the plan's "no formal title" and "witnesses")

2.12 (new). when: date unknown. text: Eusebius says the same historian tells that others, descended from one of the so-called brothers of the Saviour, whose name was Judas, lived until the same reign, after they had borne testimony before Domitian in behalf of faith in Christ. reference: Eusebius, Church History III.32.5, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 19374-19377. note: These are Eusebius's own words, looking back to the hearing. (R14)

### Period 3 (new): under the emperor Trajan

Period `witness`: Hegesippus, in his own words as Eusebius quotes them, and Eusebius reporting him.

3.1. when: date unknown. text: Hegesippus says the grandsons of Jude remained until the reign of Trajan, and until Symeon, son of Clopas, an uncle of the Lord, was informed against by the heretics and was himself accused for the same cause before the governor Atticus. After being tortured for many days he suffered martyrdom, and all, even the proconsul, marveled that at the age of one hundred and twenty years he could endure so much. Orders were given that he be crucified. reference: Eusebius, Church History III.32.6, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 19394-19410. note: The words give no year for Symeon's death. (R12; the plan's "Symeon")

3.2. when: date unknown. text: Eusebius says the same writer tells that Symeon's accusers also, when search was made for the descendants of David, were arrested as belonging to that family. reference: Eusebius, Church History III.32.4, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 19352-19354. note: These are Eusebius's own words, reporting Hegesippus. (R17)

3.3. when: date unknown. text: Eusebius reports that Hegesippus recorded that the church up to that time had remained a pure and uncorrupted virgin. Any who tried to corrupt the sound teaching of salvation, Hegesippus said, lay hidden in obscure darkness. When the apostles had died and the generation that heard them had passed away, the league of godless error took its rise through the folly of heretical teachers. reference: Eusebius, Church History III.32.7-8, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 19412-19423. note: This is Hegesippus's picture of the church of that age, in Eusebius's report: its teaching kept whole, with no false teaching out in the open. It is told of the whole church, not of the two men. (R30)

### Period 4 (new): about a century after Domitian

Period `witness`: Tertullian of Carthage, in his Apology, and Eusebius, who quotes it.

4.1. when: date unknown. text: Tertullian says Domitian, a man of Nero's type in cruelty, tried his hand at persecution. But as he had something of the human in him, he soon put an end to what he had begun, even restoring again those whom he had banished. reference: Tertullian, Apology 5, cic/texts/anf03_tertullian.xml lines 1841-1844. note: Tertullian gives this reason and not the grandsons' hearing. He wrote at Carthage, to Roman officials. More of this is told under Tertullian. (R19; the plan's "Tertullian's different reason")

4.2. when: date unknown. text: Eusebius quotes Tertullian's lines on Domitian right after the grandsons' account. reference: Eusebius, Church History III.20.9, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16942-16949. note: Eusebius wrote early in the fourth century. He gives Tertullian's lines without comment. (R24)

### Period 5 (new): in the 3rd century

No `witness`; each line names its writer.

5.1. when: date unknown. text: Julius Africanus, a scholar of Palestine writing in the early third century, tells of the Lord's relatives, called desposyni, those who belong to the Master. They came from Nazara and Cochaba, Judean villages, to other parts of the country, and set out the family's genealogy as accurately as possible from the Book of Days. reference: Julius Africanus, Letter to Aristides, cic/texts/anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml lines 13195-13208, 13126-13131. note: Africanus speaks of the Lord's relatives as a group, not of these two men. He weighs them as tellers: whether to magnify their own origin or simply to state the fact, but at all events speaking truth. More of this is told under The Church of Roman Palestine before Constantine. (R21; the plan's "the Lord's family as leaders")

5.2. when: date unknown. text: Origen, in his commentary on Matthew, says that some, basing it on a tradition in the Gospel according to Peter or in the Book of James, hold that the brothers of Jesus were sons of Joseph by a former wife, whom he married before Mary. Those who say so, he says, wish to preserve the honor of Mary in virginity to the end. reference: Origen, Commentary on Matthew X.17, cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml lines 30598-30607. note: Origen reports what some say; he does not give it as his own. The Gospel's list of the brothers names Judas. More of this is told under Origen. confidence: Contested. (R31; the plan's "Jude's relationship")

### Period 6 (new): late in the 4th century

No `witness`; each line names its writer.

6.1. when: date unknown. text: Jerome's Latin Chronicle says Domitian, the second after Nero, persecutes the Christians. In the same years it says Domitian ordered those of David's line killed, so that no one of the Jewish royal line would be left. reference: Eusebius's Chronicle in Jerome's Latin, cic/texts/jerome_eusebii-chronici-canones-lat_fotheringham1923.txt lines 42028-42030, 42041-42045. note: The Chronicle is Eusebius's, turned into Latin and carried on by Jerome. It gives the order with a reason, which Hegesippus's quoted words do not. It is not a second witness apart from Eusebius. More of this is told under Jerome. (R20; the plan's "the Chronicle's reason")

6.2. when: date unknown. text: The Chronicle adds that Bruttius writes that very many Christians suffered martyrdom under Domitian, among them Flavia Domitilla, niece through his sister of the consul Flavius Clemens, who was banished to the island of Pontia because she declared herself a Christian. reference: Eusebius's Chronicle in Jerome's Latin, cic/texts/jerome_eusebii-chronici-canones-lat_fotheringham1923.txt lines 42045-42055; Eusebius, Church History III.18.4, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml lines 16778-16781. note: Bruttius's own writing is not held. Eusebius says that writers far from the Christian religion also mentioned the persecution and the martyrdoms in their histories. (not a research row; see Not found)

6.3. when: date unknown. text: Epiphanius, writing in Cyprus about 375, says the Gospels speak of James and the other sons of Joseph, and not of sons of Mary. Scripture, he says, calls them brothers and names them: James, Joses, Simeon, Judas, Salome and Mary. reference: Epiphanius, Panarion 78, cic/texts/epiphanius_panarion-haer-65-80-pg42-grc-lat_migne1863.txt lines 54180-54188. note: This is one of three readings of the word brother. The Greek is held in a poor scan. More of this is told under Epiphanius of Salamis. confidence: Contested. (R22)

6.4. when: date unknown. text: Jerome, writing at Rome about 383 against Helvidius, says the brothers of the Lord are not sons of Mary but brethren in the sense of kinship, not by nature. Helvidius, whom he answers, held that the same persons are there brethren of the Lord and sons of Mary. reference: Jerome, Against Helvidius, cic/texts/npnf206_jerome-principal-works.xml lines 33683-33685, 33401-33403. note: Three readings stand side by side: Joseph's sons by an earlier wife (Origen's some, Epiphanius), kinsmen (Jerome), and Mary's own sons (Helvidius). Hegesippus says only that Jude is said to have been the Lord's brother according to the flesh. More of this is told under Jerome. confidence: Contested. (R23)

### Period 7 (new): the 5th century and later

No `witness`; each line names its writer.

7.1. when: date unknown. text: A Syriac epitome of Eusebius's Chronicle, in a Latin version, says Domitian persecuted the Christians. It says he ordered all of David's family killed, so that no heir of the Jewish kingdom would remain. reference: Syriac epitome of Eusebius's Chronicle, cic/texts/chronica-minora-pars-prior-versio-lat_guidi1903.txt lines 6986, 6991-6992. note: The date of the epitome is not given. It carries Eusebius's reckoning. (R28)

7.2. when: date unknown. text: Prosper of Aquitaine, in the fifth century, repeats Jerome's words: Domitian ordered those of David's line killed, so that no one of the Jewish royal line would be left. reference: Prosper, Epitome of the Chronicle, entry 532, cic/texts/prosper_chronica-minora-1-lat_mommsen1892.txt lines 48893-48894. note: Prosper copies Jerome; his editor's margin names Jerome. This is not a new witness. (R29)

### Period 8 (new): in the 12th century

Period `witness`: Michael the Syrian, patriarch of Antioch, in his Chronicle, as Chabot's French gives it.

8.1. when: date unknown. text: Michael says Hegesippus tells that Domitian, fearing that the Jewish people would set up their kingship again, ordered all of David's line killed. The children of Judas, the brother of Our Lord, were brought before him as being of David's line. He questioned them about Christ and his kingdom. They answered, in direct speech, that it is not earthly, as he thinks: the one who came was crucified, died, rose again, went up to heaven, and will come again at the end of time. reference: Michael the Syrian, Chronicle VI.3, cic/texts/michael-the-syrian_chronique-tome1-livres-i-vii-fra_chabot1899.txt lines 13310-13319. note: Michael's telling differs from Hegesippus as Eusebius keeps him. Here Hegesippus himself tells the order, the motive is a fear that the Jewish people would restore their kingship, the kingdom is asked about before the property, the men answer in direct speech with a creed, and Judas is the Lord's brother without the words is said to have been. Michael wrote more than a thousand years after the hearing. More of this is told under The Syriac Renaissance. confidence: Contested. (R25)

8.2. when: date unknown. text: In Michael's telling, hearing this, Domitian rejoices and does not blame them. He questions them about their riches, and they show him their hands, hardened by working the land. Then he lets them go and stops the persecution of the churches. reference: Michael the Syrian, Chronicle VI.3, cic/texts/michael-the-syrian_chronique-tome1-livres-i-vii-fra_chabot1899.txt lines 13319-13324, 13392-13395. note: In Eusebius's retelling the emperor despises them as of no account. confidence: Contested. (R25)

8.3. when: date unknown. text: Michael tells that, as the teaching of Christ grew strongly, the philosopher Patrophilus asked his master Ursinus why all peoples believe in a crucified man, since the Christians have no riches and are powerful in word and deed. Hearing this, Domitian was seized with admiration and stopped the persecution. reference: Michael the Syrian, Chronicle VI.3, cic/texts/michael-the-syrian_chronique-tome1-livres-i-vii-fra_chabot1899.txt lines 13276-13287. note: This is a second reason why Domitian stopped. Michael gives no source for it in the lines we hold. confidence: Contested. (R26)

8.4. when: date unknown. text: Michael says that Vespasian ordered all the descendants of David killed wherever they were found. Many Christians were also put to death for Christ, and all of them who were taken were declared to be of David's line. reference: Michael the Syrian, Chronicle VI.3, cic/texts/michael-the-syrian_chronique-tome1-livres-i-vii-fra_chabot1899.txt lines 13305-13306, 13348-13352. note: Eusebius says Vespasian ordered David's line sought out; Michael says killed, and adds the Christians. (R27)

### Open questions: five items added to `uncertain`

After the nine existing items (and after the four the Scillitan story adds, if its release comes first), in this order:

1. Who the two men were, and where. The record gives no names for them, no home, no place for the hearing and no year. The only date is Domitian's reign, 81 to 96. Eusebius places the account after his chapter on the banishment of Flavia Domitilla, which he sets in the fifteenth year of Domitian, and gives it no year of its own. (R2, R13; Research, Dates)
2. What brother means. Hegesippus says Jude is said to have been the Lord's brother according to the flesh. Later writers read the Gospels' brothers of the Lord three ways: as Joseph's sons by an earlier wife, which Origen reports as what some say and Epiphanius holds; as kinsmen, which Jerome holds; and as Mary's own sons, which Helvidius held. (R1, R22, R23, R31)
3. Why the persecution ended. Eusebius's retelling of Hegesippus says Domitian let the grandsons go and by a decree put a stop to the persecution of the Church. No Roman source we hold tells of such a decree. Tertullian says Domitian soon stopped because he had something of the human in him. Michael the Syrian, in the twelfth century, tells of a philosopher's word that moved him to admiration. (R9, R19, R26)
4. Who accused them, and who ordered the search. Hegesippus's own words say only that information was given that they belonged to David's family. Eusebius says an ancient tradition names some heretics as the accusers, and that Domitian had commanded that David's descendants be put to death. The Latin Chronicle gives that order with a reason, and Hegesippus's quoted words do not. Michael the Syrian puts the order in Hegesippus's mouth and makes the emperor fear that the Jewish people would restore their kingship, where Hegesippus has him fear the coming of Christ. (R2, R3, R13, R20, R25)
5. Whose words these are. Hegesippus's five books are lost, and of this story only what Eusebius copied survives. The hands, the answer on the kingdom and the release are Eusebius's close retelling in indirect speech. The leading of the churches is also in Hegesippus's own words. No words of the two men survive as their own, except as the retelling reports them; Michael the Syrian, more than a thousand years later, gives them speech. Whether any Roman writer tells of the persecution is not known to us: the Latin Chronicle says a writer named Bruttius recorded many Christian martyrdoms under Domitian, and that work is not held. (R7-R11, R25; Jerome's Chronicle)

## What the plan sent to the card, and where each piece is placed

| Piece (Card-Handover, Sent to the card by the plan) | Rows | Placed at |
|---|---|---|
| The heretics as accusers ("an ancient tradition", in Eusebius), against Hegesippus's own words that information was given; Domitian's order, whose word it is | R13, R2 | line 2.1; line 2.3 note; open question 4 |
| The Chronicle's reason for the order, in Jerome's Latin | R20 | line 6.1; open question 4 |
| Hegesippus's reading of the emperor's motive: Domitian feared Christ's coming, as Herod had | R3 | line 2.4 |
| The decree ending the persecution, and no Roman source for it | R9 | line 2.10; open question 3; caveat |
| Tertullian's different reason, and Eusebius setting it beside the account | R19, R24 | lines 4.1, 4.2; line 2.10 note; open question 3 |
| The Memoirs lost; which words are Hegesippus's and which are Eusebius's retelling | R1-R11 | line 2.7 note; line 2.11 note; open question 5; caveat |
| Michael the Syrian's telling, with its differences, and his philosopher | R25, R26 | lines 8.1, 8.2, 8.3; open questions 3 and 4 |
| The church a pure virgin until that generation passed | R30 | line 3.3 |
| No names, no place, no year, no Roman record | none | lines 2.3 (place, informer, soldier), 3.1 (no year for Symeon); open question 1; caveat. The two men's names are placed in open question 1 and the caveat only: no line can hold an absence. |
| The evocatus: a soldier called back to service | R2 | line 2.3 |
| Plethra, not acres; nine thousand denarii its value, not money held | R5, R6 | line 2.6 |
| Where Eusebius places the hearing: after the banishment of Flavia Domitilla | R13 | open question 1 |
| "Witnesses" translates the Greek word that also gives "martyrs"; these two lived on | R10, R11, R14 | lines 2.11, 2.12 |

| Piece (Card-Handover, Told elsewhere) | Rows | Its one home | Placed at |
|---|---|---|---|
| The heretics as accusers | R13 | the card | line 2.1 |
| The Chronicle's reason for the order | R20 | the card | line 6.1 |
| Domitian's fear of Christ's coming, as Herod's | R3 | the card | line 2.4 |
| The decree ending the persecution | R9 | the card | line 2.10 |
| Tertullian's reason, and Eusebius setting it beside the account | R19, R24 | the card | lines 4.1, 4.2 |
| The Memoirs lost; which words are Hegesippus's and which Eusebius's retelling | R7-R10 | the card | lines 2.7, 2.11; open question 5 |
| Michael the Syrian's telling, and his philosopher | R25, R26 | the card | lines 8.1, 8.2, 8.3 |
| The church a pure virgin | R30 | the card | line 3.3 |
| The rest of the hunt for David's line: Vespasian's order and the chronicles that carry Domitian's | R16, R27, R28, R29 | the era | lines 1.1, 8.4, 7.1, 7.2. The era is not yet written, so the pieces stand on the card; the era may later take them and leave a pointer. |
| The dispute over what "brother" means | R22, R23, R31 | the teaching segment | lines 5.2, 6.3, 6.4; line 2.2 note; open question 2. The teaching segment is on the waiting list, so the pieces stand on the card. |
| Symeon, son of Clopas: chosen at Jerusalem, accused under Trajan | R12, R15, R17, R18 | Symeon's story | lines 1.2, 1.3, 3.1, 3.2. Symeon's story is on the waiting list. |
| The Lord's relatives from Nazara and Cochaba, as Africanus reports them | R21 | palestinian-church-pre-constantinian | line 5.1, with the pointer |
| The Lord's family as leaders of the first churches | R1, R15, R18 | the churches of Palestine in the first century (waiting list; Mark to rule) | lines 1.2, 1.3, 2.2, 2.11, 2.12 |

Rows told in the brief and also on the card: R1 to R11, R13, R14. Every research row from R1 to R31 stands in at least one line above. Counted: R16 at 1.1; R15 at 1.2; R18 at 1.3; R13 at 2.1; R1 at 2.2; R2 at 2.3; R3 at 2.4; R4 at 2.5; R5, R6 at 2.6; R7 at 2.7; R8 at 2.8; R9 at 2.9, 2.10; R10, R11 at 2.11; R14 at 2.12; R12 at 3.1; R17 at 3.2; R30 at 3.3; R19 at 4.1; R24 at 4.2; R21 at 5.1; R31 at 5.2; R20 at 6.1; R22 at 6.3; R23 at 6.4; R28 at 7.1; R29 at 7.2; R25 at 8.1, 8.2; R26 at 8.3; R27 at 8.4.

Confidence marks follow the research's own rating of each row, set on a line only where the rating is not Documented: lines 5.2, 6.3, 6.4, 8.1, 8.2 and 8.3 carry Contested. R9 is rated Documented (what Hegesippus says), so line 2.10 carries no mark; its doubt is in its note and in open question 3.

## Entry fields

Changes the census entries need because of this story, checked against the census as it now stands. Listed, not made.

1. **`post-apostolic-house-church`: none.** The hearing's place is not given by any held source, so the `region` ("Antioch, Asia Minor, Rome"), `placeLabel` and `modernCountries` stay. `dates`, `start` and `end` (70 to 200) already hold Domitian's reign. `shortDescription`, `why`, `sourcing`, `voices` and `longDescription` do not mention this story and make no claim the item changes.
2. **The tradition's research row R177 and the home's plan** (`Tradition-Briefs/post-apostolic-house-church/Research.md`, `Plan.md`) give the place as Palestine. These are not census fields. No held source places the two men there; the card does not repeat it.
3. **No census gap story exists for this happening** (`stories` holds no entry for Jude's grandsons), so no replacement or retirement is needed, unlike the Scillitan story.
4. Not changed: `briefSources`, `quotationOriginals`, `edges`, `relationsSummary`. The census holds links between traditions as `edges`; none is added, because the pointers to Tertullian, Origen, Jerome, Epiphanius of Salamis, The Syriac Renaissance and The Church of Roman Palestine before Constantine are notes on timeline lines, as the home card's own pointers are. Michael the Syrian has no entry of his own, so his line points to The Syriac Renaissance, whose span holds his writing.

## Not found, not placed, and for Mark

- **Claims with no support found:** none on the existing home card needed this listing except "acres", which the Greek contradicts (corrected above).
- **Not held, so not placed:** the names Zoker and James (Philip of Side); Rufinus's Latin text of Church History III.20 (named only as a note in Routh's edition quotes it); Nicephorus Callistus III.10; Syncellus; Zonaras XI.19; the Syriac of Michael the Syrian; the Greek of Eusebius, Books I to V; any Roman record of the hearing or of a decree (Research, Not held).
- **The persecution and Roman confirmation.** The research swept for the hearing and the decree, and found no Roman source for either. It did not sweep for Roman writers on Domitian's persecution as a whole. Reading Jerome's Chronicle at 42028-42055 for the Bruttius entry, and Eusebius III.18.4 at 16778-16781, I found that both say a writer named Bruttius, and others outside the church, recorded the persecution; Bruttius's work is not held. This is not a research row. I placed it as line 6.2, in the caveat and in open question 5, with the file and lines, rather than state that no Roman writer confirms the persecution. **The card check should test line 6.2 and the caveat sentence, and Mark should say whether another sweep (Suetonius, Dio, Tacitus) is wanted for a firmer statement.**
- **Could not place:** nothing the plan or the handover sent. Every piece has a line.
- **Needs Mark:**
  1. The tier (above): 1 as set, or 3 on a strict reading of "named author's text". The card check tests it.
  2. The verification value: "checked directly against the primary text" as set, or "in translation" because Eusebius's own sentences are read in English only.
  3. The Greek `original` for the two quotations: needs a scan reading for Routh's lines before it can be set (above); otherwise it stays out.
  4. The second readings, set by the card check from the source checker's rendering (not read blind by this hand).
  5. Line 6.2 (Bruttius) and whether to widen the sweep on the persecution (above).
  6. The order of the two Tertullian periods if the Scillitan story's release comes first; and whether the pieces on the era, the teaching segment and Symeon's story stay on this card until those homes exist (placed here for now, as the plan's handover asked).
  7. The caveat is 269 words, longer than the Scillitan caveat. Everything in it is a claim the card check can test, but it may be trimmed.
  8. `Tradition-Briefs/Waiting-List.md`: the waiting-list rows for Symeon, the Lord's family in Palestine and the teaching segment each have a part of their record now on this card; the list may be updated and closed for the record.
