# Card edits: the Alexandrian Catechetical tradition

The card is `alexandria-catechetical.card.json`. It sets the entry's own card fields (`shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals`, `modernWorks`), a `connections` list for the Connections section, and `entryFields`, the short texts of the entry that change (listed again below). The brief text and the census were not edited. `secondReading` is left for the card check (`steps/card-check.md`, item 5).

## Changes to the existing card

| Field | Old words | New words | Evidence |
|---|---|---|---|
| `shortDescription` | "In Alexandria, teachers led newcomers to the faith through Scripture, and philosophers came to study with Origen. He taught that Scripture has a plain story and deeper meanings beneath it." | "In Alexandria, from the late second century, teachers led learners to the faith, read Scripture beneath its letter and put Greek learning to Christ's service. Alexandrian Catechetical is the tree's own name: Eusebius calls the teaching a school, and how formal it was is debated." | R10, R39, R51, R52, R88; the brief's center; Do not say, "The Catechetical School" |
| `briefSources` | four files (Eusebius English and Greek, The Instructor, the Philocalia) | eleven files: the sources the brief stands on, from `Card-Handover.md` | Sources this brief stands on |
| `timeline` | 9 periods, about 40 lines, from the earlier text | 8 periods, every row of `Research.md` once or more, in time order; dates as `standard/rigor.md` sets them | R1 to R143; Dates, worded for the brief |
| `timeline`, old line "about \"the first year\" of Commodus" | quoted reckoning in `when` | "about 180" | R9, R10; Dates table: the reckoning stays off the card's prose |
| `timeline`, old line "Origen is in his eighteenth year, about 203" | "about 203" | "about 202", in his eighteenth year | R2, R4; Dates table gives about 202 and no second year |
| `timeline`, old period "From the reign of Severus until Origen leaves" | one period | split: "About 202" and "From about 202 to about 231" | R3 to R8, R22 to R26 |
| `timeline`, old line on Didymus, Sozomen, Socrates | "Sozomen calls Didymus president of the school" kept, with Rufinus, Socrates, Palladius | kept, each as its writer's word | R96 to R99 |
| `timeline`, old line "Achillas ... In Eusebius's own day" | "In Eusebius's own day" | "in the time of the bishop Theonas" | R14 |
| `timeline`, old line on Dionysius under "after war and famine" | placed with the Nepos lines | after the persecutions; the plague line and its costs (R55, R56) stand on their own | R55, R56 |
| `uncertain`, item 2 | "his teaching survives only as Eusebius and Dionysius, his opponents, describe it" | "only as his opponents describe it, in Dionysius's letter as Eusebius keeps it" | R30, R32; Qualifications: Nepos comes from his opponents |
| `uncertain` | three items | nine items: the school, the bee, four accounts of Origen's leaving, Pierius and Achillas, Origen's upbringing, Nepos, Arsinoe, Rufinus's Latin, Dionysius's legend | Qualifications and disputes |
| `quotationOriginals` | Herais; "Faith is taught without letters ... unpolished"; "If the argument won" | the four quotes in the new brief: the Word who urges, trains and teaches; the plague; "plain and divine"; "If the argument convinced us" | Quotes offered; brief parts 1, 2, 3 |
| `sources`, third entry note | "The source of the traditional picture of Alexandria as one continuous school with a succession of appointed heads, the very account modern scholars now question." | "Eusebius's own account of the teachers in order, from Pantaenus on, with letters of Origen and Dionysius." | Do not say: Pantaenus founded the school; Eusebius's word "school" |
| `sources`, fourth entry (Bardy) | listed as a reference | removed from `sources`, moved to `modernWorks` with one line on what it covers | `steps/card.md`, Census rules |

## Entry fields

Each change below is an entry field outside the card. Evidence is the row or the brief.

| Field | Old words | New words | Evidence |
|---|---|---|---|
| `longDescription` | the earlier one-part text | the three part files joined by a blank line (1,816 words) | the brief; `steps/release.md` item 2 |
| `briefParts` | none | `Teachers and hearers in Alexandria` 11, `Festival all life long` 9, `Beneath the letter` 9 | the part files, counted by `checks`; titles file |
| `entry.tile` | "... Around 200, the threat of persecution drove every teacher of the faith out of the city. ... Dionysius also sat for three days with the villages around Arsinoe. There he answered a bishop's book against reading Scripture for hidden meanings ..." | a short telling of the new brief: persecution about 202, Origen's pupils, the three senses of Scripture, the accounts of his leaving, the bishops, the plague, the three days at Arsinoe | R2, R3, R7, R25, R26, R30 to R36, R55; Do not say: "around 200" |
| `voices[0]` | "remembered as a philosopher who had converted from Stoicism" | "reported to have been trained among the Stoics, a school of Greek philosophers" | R11: educated in the Stoic system, "it is reported"; no conversion is told |
| `legacy`, paragraph 3 | "The school ran on. In Eusebius's own day, Achillas ..." | "Eusebius says the teaching ran on. In the time of the bishop Theonas, late in the third century, Achillas ..." | R14; Do not say: the school as a fixed succession |
| `legacy`, paragraph 5 | "remembered the school in two minds"; "bought some of Paul's letters from an old widow, read them, and was baptized" | "remembered its teachers in two minds"; "bought a book of some of Paul's letters from an old widow, was later given all of them by a deacon, and was baptized" | R105 (History of the Patriarchs lines 11716-11735, 11884-11891) |
| `floorNote` | "The rupture of his own lifetime was not over these ideas: his bishop condemned his ordination, not his doctrine." | "The old accounts of his break with his bishop differ, and Eusebius, who admired him, gives a deed of his boyhood and no doctrinal cause." | R43, R103, R110, R111, R112; Do not say: Origen left because of his ordination |
| `entry.aliases[0].note` | "Eusebius's tidy picture of a formal school; historians dispute that it existed." | "Eusebius calls the teaching a school; how formal it was is debated." | R10; Qualifications, first line |
| `entry.aliases[1].note` | "Greek word for the supposed school; whether a formal school existed is disputed." | "Greek word for school; how formal the teaching was is debated." | R10; Qualifications, first line |
| `entry.topics`, "Caring for the sick" | "In the plague of about 260, most believers nursed the sick; many died." | "In the plague after the persecutions, most believers nursed the sick, and many died." | R55, R57; no year is held for the plague |

Not changed because the brief makes no contrary claim: `why`, `summary`, `intro`, `recordHolds`, `sourcing`, `relationsSummary`, `shaped`, `keywords` and the other topic notes.

## Not found

A claim stays where no held source or brief contradicts it. These had no support found among the rows:

- `why` and `legacy`: that the Alexandrian way of reading shaped how much of the church has read the Bible since, and how East and West read it for centuries.
- `legacy`: that Origen set the standard for taking seriously the languages Scripture was written in; that Ambrose and Jerome read him closely; that the tradition may have fed Egypt's monks, and what Athanasius's Life of Antony shows.
- `voices[2]` (Origen): "the first Christian to attempt a systematic account of the faith".
- `voices[4]` (Didymus): that he taught for decades, and that Jerome studied under him.
- `floorNote`: Origen's speculation toward the soul's pre-existence and the restoration of all things; the open controversy about 399 to 400.
- `entry.intro`: that teachers drew on Jewish learning as well as Greek.
- `entry.topics`: Communion received every week (a habit told as always); fasting as training the soul's wanting; the soul's choice and the manipulation argument; Origen's hope of restoration; the church's struggle over restoring the fallen; Clement's fault with rushing toward death; teachers and bishops as two kinds of authority; the faded study with a teacher.
- `sources[1]` (On First Principles): "the first attempt by a Christian writer at a systematic account of the faith", and that some proposals were condemned by a council three centuries on. The council of 553 names Origen (R108), not his proposals.
- `sourcing`: that Clement's fullest treatment of marriage exists only in Greek with no public-domain English. The Library holds Book III of the Stromata only in Latin (R126, R127).

## The plan's items on the card

Eusebius's sources (R5): timeline, "About 202". The word school (R10, R39): timeline, "About 180", and `uncertain` 1. India and the Stoic training (R11, R45): "About 180". The bee as Eusebius's guess (R46, R85): timeline and `uncertain` 2. Ammonius (R77): "From about 202 to about 231". Achillas and Pierius (R14, R81, R82): "Late third century" and `uncertain` 4. Rufinus's Latin (R51, R92): the lines on preface 2 and 3, and `uncertain` 8. The History of the Patriarchs (R103, R104, R105): "From about 202 to about 231", "About 247 to the 260s" and "Fourth century and after". Dionysius alone on Nepos and Coracion (R30 to R36): "About 247 to the 260s" and `uncertain` 6 and 7. The handover's Told elsewhere list is under `connections`, one home each.

## For Mark and the card check

- Potamiaena, her mother Marcella and Basilides (R42) have no home yet. They stay on the timeline as Eusebius's account until Mark rules on the waiting list.
- Pierius and Achillas (R14, R81, R82) stay on the card, as the handover's ruling line allows, until Mark rules.
- `modernWorks` holds one work, Bardy's 1932 study, carried over from the earlier card. No held research row uses it. The card check may confirm its year and place of printing, or drop it.
- `secondReading` is not set on the four quotes. The census check needs it, and it is set at the card check. For the validator run, a copy of the census in the scratchpad carried "same" as a stand-in.
- "Connections" holds the Told elsewhere list, since no census field takes it today. The release hand may build it from `connections`.
