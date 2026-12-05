# Card edits: Alexandrian Catechetical / Christian-Platonist Tradition

The card is `alexandria-catechetical.card.json`. For a tradition its fields sit on the entry (shortDescription, briefSources, timeline, uncertain, quotationOriginals, modernWorks, with voices, legacy and sources as before), so the file is one object of those fields. It was checked by placing it on a copy of the census with the brief as `longDescription`: `node tools/validate-census.mjs` gave 0 errors. The census itself is not edited.

Row numbers (R) are those of `Research.md`; lines are in `cic/texts/`.

## Card fields

| Field | Old words | New words | Evidence |
|---|---|---|---|
| shortDescription | In Alexandria, teachers led newcomers to the faith through Scripture, and philosophers came to study with Origen. He taught that Scripture has a plain story and deeper meanings beneath it. | The tree's own name for the Christians of Alexandria whose teachers, from the late second century on, held that Christ trains the whole of life. Clement and Origen speak of teachers and hearers, and Eusebius, a century later, calls it a school. | Brief, center and part 1 (R34, R10). The name is the tree's own: no source uses it, and the aliases are later words. "Philosophers came to study with Origen" is dropped: R12 has pagans coming, R24 has heretics and people trained in Greek learning. The school sentence: R2, R5, R12, R24; the Do not say list. |
| briefSources | Four works (Eusebius in English and Greek, The Instructor, the Philocalia). | Twenty entries: every work in the handover's table of sources the brief stands on (S1 to S40, with Eusebius's Greek added for the two quotations that print it). | Card-Handover, Sources this brief stands on. Each file exists under `cic/texts/`. |
| timeline | Nine periods, 35 lines. | Fourteen periods, 110 lines, in time order, every line with its file and lines. All 35 old lines are kept or merged, with these changes: the count "about 203" for Origen's eighteenth year becomes the record's own phrase; the plague is dated "after the war, in the years of Gallienus; no year given", as the Dates table words it; Eusebius's line on the school is split so each witness is credited on the line; the Pantaenus lines carry both Eusebius's and Jerome's dates. | The plan's rows (list below). The old lines' sources were re-read at the cited lines. |
| uncertain | Three items (one school; Nepos; the three days). | Thirteen items. The three old ones are kept, the first widened with Eusebius's informants. New: who began it; Pantaenus's dates and journey; the Sicilian bee; five accounts of Origen's leaving; Pierius's end; Theognostus; On First Principles in Rufinus's Latin; Clement's Outlines; the 553 text; the plague seen from outside. | The plan's "To the card" list and the handover's Qualifications: R2, R3, R7, R13, R29, R88, R107, R117, R118, R123-R126, R129-R132, R135, R71, R76. |
| quotationOriginals | Three: Herais (VI.4.3), The Instructor III.11, Dionysius at Arsinoe. | Six, one for each quotation in the brief. The Herais quotation is gone, since the brief now only says Origen called her death a baptism by fire. The Instructor and Arsinoe entries are kept with the brief's new renderings ("plain" for rude; "convinced" for won). | Each printed wording stands at its lines (the validator checks it). Greek given for the persecution quotation (Schwartz 1216-1218) and for Arsinoe (10734-10735). |
| sources | Four works. | Three works, notes changed (below). The fourth, Bardy, moves to modernWorks. | R5, R6, R41, R45, R89-R91; R13; R49-R51; R88. |
| modernWorks | None. | Bardy, Aux origines de l'École d'Alexandrie, with a line on what it covers. | Taken from the old `sources` entry. No year is given: the old entry says 1932, which no held source or file here lets me check. |
| voices | Pantaenus "remembered as a philosopher who had converted from Stoicism". | "remembered as a philosopher trained among the Stoics, a school of Greek philosophers". The other five voices unchanged. | R2: Eusebius says he "had been educated in the philosophical system of those called Stoics". Jerome says he was a Stoic philosopher (R129). No source says he converted. |
| legacy | Five paragraphs. | Unchanged. | See Not found. |
| toldElsewhere | None. | The handover's Told elsewhere list, under Connections: twenty pieces, each with its home's id and name, or "No page on the tree yet" where the home is on the waiting list. | Card-Handover, Told elsewhere. The four rows whose home is the card (Pantaenus in charge of the school; Pierius and Achillas; the elders and deacons in the plague; the pagans in the plague) are on the timeline instead. |

### Source notes (sources)

| Work | Old note | New note | Evidence |
|---|---|---|---|
| Clement, Stromata | Clement's case, addressed to educated Greek readers, that philosophy had served as a tutor leading toward Christ. | Clement's notes on his teachers, on philosophy as a guide to Christ, on marriage and on prayer. | R5, R6, R41, R45, R89-R91. "Addressed to educated Greek readers" has no row. |
| Origen, De Principiis | The first attempt by a Christian writer at a systematic account of the faith; some of its speculative proposals were condemned by a church council three centuries after Origen's death. | Origen's account of the teaching handed down from the apostles, of the questions left open, and of Scripture read in layers. Most of it survives in the Latin of Rufinus. | R49, R50, R51, R135; R88 (the council named Origen, and whether his name stood in the text is argued). |
| Eusebius, Church History VI | The source of the traditional picture of Alexandria as one continuous school with a succession of appointed heads, the very account modern scholars now question. | The account of the teachers in order, drawn, Eusebius says, from letters and from people still living who knew Origen. It also keeps long letters of Dionysius. | R13. "Modern scholars now question" is a modern view and goes. |

### Timeline: rows used and rows left off

Every row of `Research.md` is on the timeline except these, each left off with its reason:

- Origen's own life, with its home in `origen`: R17, R19, R20, R27, R59, R108, R109 (his manner of life, the books he sold, his work at night, his note-takers, his boyhood, his longing for martyrdom, his Hebrew), and R28 (his storm in Alexandria).
- Origen's later works and critics: R54 (Caesarea, late in life), R98 (Celsus on Christians at large, not Alexandria), R110 and R137 (no place or year in the held text).
- Palestine, not Alexandria: R55, R56, R57, R96.
- Doctrine in depth, for the teaching segment: R139, R140, R143.
- R13 is the witness named at the head of the period for Eusebius's account of Origen, not a line.

## Entry fields

Changes the entry's own fields need. None is made here.

| Field | Old words | New words | Evidence |
|---|---|---|---|
| `entry.tile` | "from about 180 to the middle of the next century" | "from the late second century into the fourth" | The brief runs from Pantaenus to Athanasius's letter of 367; "about 180" rests on Eusebius's placing alone (R1, R129, R134). |
| `entry.tile` | "and at the end the leader of its teaching said he was convinced." | "and by his own account the leader of its teaching said at the end that he was convinced." | R76: Dionysius's own report of his success, no other witness. |
| `entry.summary` | "Between about 150 and 400 CE" | "From the late second century into the fourth century" | R1, R129; no row dates the tradition's start to 150. |
| `entry.summary` | "the bishop wrote that his own people nursed the dying while others fled." | "the bishop Dionysius wrote that most of his people nursed the sick, and that the pagans around them abandoned theirs." | R69 ("most"), R71 (his own picture, as the brief says). |
| `entry.intro` | "(c. 150–400 CE)" | "(late second to fourth century)" | As the summary. This text speaks for the Representative; only the dates change. |
| `dates` | "c. 180 to 4th c." | "late 2nd c. to 4th c." | R1, R129: the sources differ on when Pantaenus taught. |
| `sourcing` | "school-institution question is live scholarship. One real gap: Clement's fullest treatment of marriage and the body exists only in his own Greek — no public-domain English translation has ever been made of it." | "whether there was one school rests on Eusebius's account, a century later. One real gap: Clement's fullest treatment of marriage and the body, the third book of the Stromata, is held here only in a Latin version, and his Greek is not held." | R2, R5, R12; R89, R90 and Research.md, Not held. The held volume gives the book in Latin. |
| `floorNote` | "The rupture of his own lifetime was not over these ideas: his bishop condemned his ordination, not his doctrine." | "Eusebius, the bishops of Palestine and Pamphilus give reasons for his leaving Alexandria that are not points of doctrine: an act of his youth, preaching as a layman, an ordination without his bishop's leave." | R29, R107, R124. Two later accounts differ (R123, R125), so no single cause is told. |
| `floorNote` | "and a church council formally condemned them three centuries after that." | "and a council in 553 named Origen among condemned heretics, though whether his name stood in the original text is argued." | R88. |
| `aliases` Catechetical School of Alexandria | "Eusebius's tidy picture of a formal school; historians dispute that it existed." | "Eusebius's name for it, with a head in each generation. Clement and Origen speak of teachers and hearers." | R2, R5, R12, R24. "Historians dispute" is a modern view. |
| `aliases` Didaskaleion | "Greek word for the supposed school; whether a formal school existed is disputed." | "The Greek word for school that Eusebius uses of the teaching at Alexandria." | Eusebius VII.32.30, Greek in the volume, lines 43201-43212. |
| `aliases` Alexandrian teaching tradition | "Safer modern label: a remembered line of teachers, not a proven institution." | "A modern label for the line of teachers the sources name: Pantaenus, Clement, Origen, Heraclas and Dionysius." | R2, R10, R30, R31. |
| `entry.topics` Caring for the sick | "In the plague of about 260, most believers nursed the sick; many died." | "In the plague, most believers, Dionysius wrote, nursed the sick, and many died." | R69, R70. Eusebius gives no year (Dates table). |

## Not found

Claims on the card or entry that no row of `Research.md` holds. They stay as they were.

- `legacy`: all five paragraphs (how the East and West read Scripture; Basil, Gregory, Ambrose and Jerome reading Origen; Origen's work on the original languages; the Life of Antony; the later Coptic memory). The Socrates, Gregory and Achillas lines are on the timeline with their sources; the rest has no row.
- `why`: "a method that shaped how much of the church has read the Bible ever since."
- `voices`: Origen as "the first Christian to attempt a systematic account of the faith"; Didymus's books found near Tura in 1941 and untranslated into English.
- `entry.intro`: "Jewish learning".
- `entry.topics`: Communion every week; baptism as a change in body and soul; the Holy Spirit; sin as a wound; heaven, hell and judgment; free will; creeds; the emperor and the state; church councils; Learning and education ("though this faded later"); Heresy ("Gnostic schools and Arian churches"); Persecution ("after bitter struggle"); the Trinity ("clear words came only after Nicaea").
- `floorNote`: Origen's speculation toward the soul's pre-existence and the restoration of all things; the date of nearly a century and a half after his death.
- `start` 150 and `end` 400: census sort years; no row dates the start to 150.
- `relationsSummary` and the edges, including desert monasticism: the edge rests on a modern judgment the research does not use (Research.md, Not for the brief).
- `riverCards[3].influential.traditions[0].years`, "from about 180, in Commodus's first year": Eusebius places Pantaenus after the first year of Commodus, and Jerome later. Outside this entry; named here for the river step.

## For the card check

- `secondReading` is set at the card check. The validator asks for a value, so each is the verdict `Source-Check.md` gave its quotation: minor for the Instructor, plague and Instructor III.11 quotations (an added "us"; "fearlessly" against "without fear"; "plain" for rude), same for the other three. The checker is to confirm or change each.
- The plague quotation prints the English only. The Greek is held at Schwartz 10280-10283, but the scan is too broken by hyphens and stray marks to print and still stand at its lines.
- The persecution quotation's `printed` wording is Eusebius's sentence for what Origen tells in writing; the brief's "as Eusebius gives it" covers that.
