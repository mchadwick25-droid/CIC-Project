# Slate facts: batch 15 (era 1), 2026-11-29

Kit Part 3 step 0 ("Slate", `Brief-Kit/Kit.md` line 147). Facts only; no census, card or story file was changed. Census = `cic-website/data/world-census.json`; DL = `Build/Ministry/Features/Church-Family-Tree/Decision-Log.md`; OG = `.../Open-Gaps.md`; G25 = `Build/Ministry/Operations/Audits/2026-11-25_tradition-grades/`.

## Common to all three

- **Live text** = census `longDescription`; the tree page's "Read along" (`cft-website/tree/<slug>.html`, generated) matches it word for word (checked for all three). Audio: `cft-website/audio/tree/<slug>.mp3` (present for all three).
- **Ledger:** `Story-Ledger.md` covers people and major councils only (line 5; `tools/list_story_status.py` line 33 `KINDS`). No tradition has a ledger row or status.
- **Approved before the kit: none of the three.** `Earlier-Approved.yaml` is empty (header only, lines 1-3). The Decision-Log names these slugs only in the pushed-off ruling (DL 5916-5917) and the Danubian ruling (DL 6248-6255); no line approves their wording. Each `reviewStatus` is "AI-checked". Their texts were edited by machine passes (e.g. `2026-11-07_links-era-1/`, `-era-2/`). So each is **new work under the kit**, with no approved wording to keep.
- **Grade conflict for Mark.** `PM-Status.md` line 27 and `Handover_era1_2026-11-28.md` line 31 call all three "D". The only grade file says: Valentinian **B** (rigor B, craft B, "OK to keep"; G25 `Grades.csv` line 336, `Rebuild_Order.csv` line 354); Palestinian **C** (rigor B, craft C, "would benefit"; line 305 / 310); Danubian **D** (rigor C, craft D, "should be redone"; line 268 / 273). No whole-text regrade of these three exists in the repo (`2026-11-28_era1-new-grades/` holds people only). Mark's rule "we are only upgrading things that are d and below this pass" (DL 6478) would leave Valentinian and Palestinian out unless he puts them in. DL 6154 (2026-11-26) counted 17 of 20 era 1 traditions as passing, these two among them. OG 418 (line 4150) holds both "until after era 2's Fs". The era 1 finish plan page that lists batch 15 has no answer yet (`PM-Status.md` line 20).
- **Order among the three:** they share no event except Origen answering Heracleon (Valentinian) while at Caesarea (Palestinian). No outline has to come first.

---

## 1. Valentinian & other Gnostic Christianities (`valentinian-and-other-gnostic-christianities`)

### 1.1 Facts
- Census home: line 37235. Kind: tradition (no `kind` field). Era 1 (37237). Dates "2nd to 4th c.", map 120-300 (37241-37243). Status "Excluded - Doctrinal Floor (C1)", statusWord "Excluded — creedal grounds stated" (37269, 37272).
- Live text: 206 words (37283). Grade B/B (above). Listener note: none.
- Card: **already in the new layout**: `shortDescription` 37337, `briefSources` 37338 (6 works), `timeline` 37370 (6 periods), `uncertain` 37589 (8 items). It was built 2026-11-26 from the census around the old brief (`2026-11-26_era1-cards/Card_Edits_valentinian-and-other-gnostic-christianities.md` line 3; applied, `Applied.md` lines 173-180). It still needs bringing up to the new brief (DL 6470-6474), and its other fields carry the faults listed in Card_Edits lines 181-190: `why` (37280), `voices` (37284-37290), `legacy` (37291), `relationsSummary` (37279), `floorNote` (37278), `teaser`, `people` years.
- Persons told within it: `valentinus` (toldWithin, line 103623).

### 1.2 Direct line (edges in census)
- In: `tertullian-s-voice` argued against (edge line 4648); `post-apostolic-house-church` argued against (4678: Irenaeus, Polycarp turning people from Valentinus); `greek-apologists-second-century` argued against (4721: Justin, Dial. 35). Out: none. `livingEvidence` "ended" (37333).
- Possible census changes the sources support, **for Mark; none made**:
  1. `alexandria-catechetical` → this, "argued against": Clement copies and answers Valentinus (anf02 34289, 39090); Origen answers Heracleon (anf09 19909-29093) and won Ambrose from the school (Valentinus `Outline.md` line 43). No edge.
  2. `roman-church-third-century` → this, "argued against": Hippolytus, Refutation VI (anf05; Wendland held). Hippolytus is toldWithin that entry (107130 area). No edge.
  3. This → `bardaisanite-current` ("gave rise to" or "broke with"): Eusebius says Bardaisan began among the followers of Valentinus and left them. The live `bardaisan-of-edessa` brief already tells this. No edge.
  4. `imperial-juridical-christianity` → this, "argued against": Constantine's edict naming the Valentinians (Life of Constantine III.64-65; already on this card's timeline). No edge.
  5. Optional: `marcion-marcionism` ↔ this. Tertullian (Prescription 30) has them at Rome together and expelled; the census uncertain item 1 cites it. Only if the story tells it.

### 1.3 Overlaps and siblings (proposed one-line jobs)
- **`valentinus`** (person, batch 12, B; ledger line 40; live 639 words, 103619). Shared: the bishopric story (Tertullian, Adv. Val. 4), the heart-as-inn letter, the death sermon, Ptolemy/Heracleon, the 1945 find. *Valentinus = the man and his own words. Tradition = the schools after him (Ptolemy to Flora, Heracleon on John, Marcus's rites, the Italian and Eastern branches), the people in the congregations, and how the bishops answered them.*
- **`irenaeus-of-lyon`** (batch 6; 797 words, 87652). Tells the mosaic-and-fox image and the five books against them, plus the same "eighteen centuries ... 1945" line. *Irenaeus = the answerer. The tradition credits his reports as his and does not retell the fox.*
- **`tertullian-s-voice`** (rebuilt 2026-11-28; 811 words, 35902). Tells "By whose leave, Valentinus, do you turn my springs aside?" and "a swarm of divine beings". *Tertullian's voice stays his. The tradition uses only Adv. Val. 4's "Valentiniani, qui per Valentinum" (they changed but kept the name).*
- **`clement-of-alexandria`** (batch 12; 638 words, 106363). Tells "us, the simple" and that he copied Valentinus's letters to answer them. *The tradition cites Clement for Heracleon and Theodotus only, and leaves the letters to Valentinus.*
- **`greek-apologists-second-century`** (batch 11; 675 words). Tells "They stacked heaven on heaven" (Tertullian) and Justin naming them. *No overlap of job. Keep Justin's naming as one line.*
- **`post-apostolic-house-church`** (677 words). Tells the Roman bishop list and Irenaeus. Its edge (4678) carries Polycarp turning people from Valentinus. *The tradition can use Polycarp's act in one line.*
- **`marcion-of-pontus`** (412 words). Tells "He says this of Valentinus too, who taught at Rome with him". *Side note only.*
- **`bardaisan-of-edessa`** tells his Valentinian start. *One line at most.*
- **`hippolytus-of-rome`**: does not mention Valentinus. Free to use.
- **Reuse list** (quotes already live that this story would want; it must list them or not use them): Valentinus's heart-as-inn passage and the death sermon (`valentinus`); Tertullian Adv. Val. 4, "Valentinus had hoped to be made a bishop ..." and "nusquam iam Valentinus, et tamen Valentiniani" (`valentinus`); the mosaic and fox (`irenaeus-of-lyon`); "By whose leave, Valentinus ..." (`tertullian-s-voice`); "us, the simple" (`clement-of-alexandria`).

### 1.4 The shape flag (OG 456, line 4254: still unruled)
- **Own writings held. Every one comes inside an opponent's book; none comes down on its own:**
  - Valentinus: about six short fragments in Clement, Stromata (ANF English only; Clement's Greek is not held), e.g. anf02 34289-34303 and 39090-39096, plus fragments in Hippolytus, Refutation VI (anf05; Greek in Wendland, e.g. WEN 11938-11942). Listed in the Valentinus Source_Sheet, E6-E12.
  - Ptolemy, Letter to Flora: whole, **Greek only**, inside Epiphanius, Panarion 33 (`epiphanius_ancoratus-panarion-haer-1-33-gcs-bd1-grc_holl1915.txt` lines 34016-34746; corpus-map row line 21, role tradition, "provisional"). No English is held.
  - Heracleon: fragments in Origen's Commentary on John, English (anf09, 48 mentions, lines 19909-29093) and Greek (`origen_commentarii-in-evangelium-joannis-tomus2-grc_lommatzsch1832.txt`, 20 mentions). Neither is in this entry's corpus-map bucket.
- **Not held:** the Nag Hammadi codices, the Gospel of Truth among them (Valentinus `Source_Sheet.md` line 134; Irenaeus III.11.9 gives only the title); the genuine Excerpts of Theodotus (the ANF "Excerpts of Theodotus" is another work; corpus-map lines 31-45, "needs-ruling"). A search for the opening of the Valentinian letter in Panarion 31 found nothing; not checked further.
- **Opponents held:** Irenaeus (anf01, 123 "Valentin" hits), Tertullian (anf03, 136; Latin Kroymann and Oehler), Hippolytus (anf05, 102; Greek Wendland), Clement (anf02, 27), Epiphanius (Holl), Justin, Methodius, Pseudo-Tertullian. The bucket has 14 rows; 13 are "context" and only Flora is "tradition".
- **What the story could rest on.** Every event, date, name, motive and practice (the break, the schools, the rites of Marcus, private teaching, expulsions) rests on opponents only. Own words could carry the "what they believed" beats: Valentinus's fragments, Ptolemy on the Law, Heracleon on John. As a rough share, about four-fifths of what the story says would rest on opponents and about one-fifth on the school's own words. Those words reach us through their opponents' selection.
- **Options for Mark:**
  - (a) Tell it through the opponents, crediting each charge to its witness, as the Valentinus brief did.
  - (b) Tell it through the school's own texts: Flora's letter as the scene, Heracleon as a second voice, with opponents only for frame and dates.
  - (c) One scene: Ptolemy writing to Flora, a Christian woman asking how to read the Law of Moses, framed by what Irenaeus says of Ptolemy's school.
- **Recommendation: (b).** Flora and Heracleon are held and unused on the tree, and the Valentinus brief already took shape (a). Flora needs rendering from Greek (no English held). The Heracleon rows would need adding to the bucket.
- The live text's last line, "For the first time since antiquity, these currents had their own voice", contradicts its own card (`uncertain` item 8, 37589 area: their words "survive only as their opponents copied them").

### 1.5 Other
- **Live-text faults found but never logged in Open-Gaps** (Card_Edits line 181): "a teacher from Alexandria", "around 136", "Theodotus" (no held line), "mostly did not build rival churches", "Around 180", and the 1945 jar sentences (not held).
- **Name spelling:** this entry spells "Irenaeus of Lyons" (voices 37289, people 37325, also 36794). The person entry is "Irenaeus of Lyon" (87652; ledger line 17). The kit's field check would flag this (Kit line 203).
- `voices` call Valentinus "possibly the author of the Gospel of Truth" and Heracleon's commentary "the earliest known". These are modern judgments.

---

## 2. The Church of Roman Palestine before Constantine (`palestinian-church-pre-constantinian`)

### 2.1 Facts
- Census home: line 40629. Kind: tradition. Era 1 (40631). Dates "c. 185-312" (40635-40637). Status "Possible Future World (on record)", statusWord "Possible future tradition — on record" (40657, 40660). `living` true. `livingEvidence` (40791) names the carrier `jerusalem-liturgical-pilgrimage-christianity`, "Inferential-Thin".
- Live text: 196 words (40670). Grade C (rigor B, craft C; 4 blocking). Listener: "Up the road at Jerusalem, Bishop Alexander had built a library of his own" | "a second and third scholar pile in" (G25 Grades.csv line 305).
- Card: **old layout**. It has no `shortDescription`, `timeline`, `briefSources` or `uncertain`. It needs all four, plus `dates` by the date rule (DL 6106). The handover lists it under "Cards not yet in the new layout" (line 38). Batch scope **confirmed**: "with the Palestinian and Danubian cards" (`PM-Status.md` line 27).
- Its 3 `documentedStories` (40680: Apphianus 40682, Africanus and Susanna 40708, Pamphilus and the boy 40734) are each marked "from reference summaries; primary text not yet read". The Africanus story carries modern opinion ("Modern scholarship sides with Africanus ...") and the unheld claim that he designed a library for the emperor.
- Persons told within it: `eusebius-of-caesarea` (108763). `pamphilus-of-caesarea` is told within `alexandria-catechetical` (97984), as is `origen` (88567).

### 2.2 Direct line
- In: `alexandria-catechetical` influenced (edge 2277: Origen to Caesarea about 231). Out: `jerusalem-liturgical-pilgrimage-christianity` continued as, Inferential-Thin (2310); `imperial-juridical-christianity` influenced (2362); `hieronymian-ascetic-literary` influenced (3772); `aquileian-christianity` influenced (6136).
- Possible census changes, **for Mark; none made**:
  1. **The quarrel with Alexandria.** Bishop Demetrius of Alexandria condemned Origen's ordination at Caesarea and the bishops who ordained him (HE 6.8, 6.23; Jerome; the `origen` brief tells it). The census has only "influenced". Choices: an "argued against" edge, or the existing note widened.
  2. **Pamphilus's home.** He lived and died at Caesarea but is told within `alexandria-catechetical` (97984). Move him here, or leave him?
  3. **The Easter synod.** Palestinian bishops met on Easter about 190 (HE 5.23-25). If told, there is no link to `post-apostolic-house-church`, where Polycrates is told.
  4. **What follows Caesarea.** The only "continued as" edge goes to Jerusalem (Inferential-Thin). The see and library of Caesarea after 312 have no edge beyond "influenced".
- **Bucket gap (not a census link):** the corpus-map (`cic/corpus-map/palestinian-church-pre-constantinian.yaml`) has 6 rows, and Martyrs of Palestine is only "context" (line 24). Held but not in it: Eusebius, Church History VI-X in Greek (`eusebius_werke-bd2-2-...schwartz-mommsen1908.txt`); Pamphilus, Apology for Origen in Latin (`pamphilus_apologia-pro-origene-rufinus-lat_lommatzsch1846.txt`; `origen_opera-omnia-t7-pamphilus-apologia-pg17`); Origen's Letter to Africanus (anf04 35133); Jerome, On Illustrious Men 54, 62, 75 (npnf203). The Martyrs of Palestine long Syriac recension (Cureton) is not held. No Search_Log covers this entry; `2026-11-26_og417-era1-three/Search_Log.md` covers only Bardaisan, the Modalists and Danubian.

### 2.3 Overlaps and siblings
- **`eusebius-of-caesarea`** (told within this entry; batch 12; 889 words, 108759). Tells the History's opening, the 303 persecution ("We saw with our own eyes ..."), Pamphilus's death in one line, Nicaea, and Potamo at Tyre. *Eusebius = the historian and bishop after 312. Tradition = the province before Constantine: Alexander's library, Africanus at Emmaus, Origen's school, the martyrs named in the Martyrs of Palestine. Eusebius appears as the witness, not the subject.*
- **`pamphilus-of-caesarea`** (batch 12, B; 666 words, 97980). Tells the library, giving Scriptures away, the Defense, his trial, two years in prison, death with eleven others, and Jerome's 25 volumes. *The tradition gives Pamphilus one beat and leaves the Defense and Jerome's volumes to him. It may tell the day of the twelve from the household side (Porphyry, Seleucus).*
- **`origen`** (batch 12; 983 words, 88563). Tells the ordination at Caesarea, Demetrius's anger, the move, the two brothers at Caesarea, and Decius. *The tradition takes Origen at Caesarea from his hearers' side (Gregory's farewell speech is not on the tree). It leaves the quarrel to Origen.*
- **`alexandria-catechetical`** (628 words, 34084). Tells "When Origen left for Caesarea, about 231, Heraclas took over". *Shared event. One line each, told from either end.*
- **`jerusalem-liturgical-pilgrimage-christianity`** (era 2, 325-450; 212 words). Its live text does not mention Alexander. *No overlap; the continued-as edge is the link.*
- **`aquileian-christianity`, `hieronymian-ascetic-literary`**: era 2 reception only (Rufinus's Latin Eusebius; Jerome at the library). *Not in this window. At most one closing line.*
- **Documented stories** (Apphianus, Africanus, Pamphilus and the boy) sit on this card. *The story may draw on them, but each needs its primary line read first (they are "not yet read").*
- **Reuse list:** "We saw with our own eyes the houses of prayer thrown down ..." and "a lonely and untrodden path" (`eusebius-of-caesarea`); "He handed out the holy Scriptures ...", the money-changers passage and "If it is a joy to own one letter from a martyr ..." (`pamphilus-of-caesarea`); "We came out of the storm; we were brought out of Egypt ..." (`origen`).

### 2.4 Other
- The live text says "the best Christian library in the world" (an ordinary use of "world", but a superlative no held line gives) and calls Africanus's chronicle "the first Christian universal chronicle". Both are judgments to check.

---

## 3. Latin Christianity in the Danubian Provinces (`danubian-latin-christianity`)

### 3.1 Facts
- Census home: line 40959. Kind: tradition. Era 1 (40961). Dates "c. 250-400" (40965-40967). Status "Possible Future World (on record)" (40993). `livingEvidence` group "influence" (41102).
- Live text: 235 words (41006). Grade D (rigor C on the bare statement "deposed at Aquileia in 381 by a council that came up from Italy to do it"; craft D, 7 blocking). Listener: "what Jerome did not say, and did ..." | "the sentence twists on itself" (G25 Grades.csv line 268).
- Card: **old layout** (no `shortDescription`, `timeline`, `briefSources` or `uncertain`). It needs all four plus `dates` by the date rule. Batch scope **confirmed** (`PM-Status.md` line 27; handover line 38). Earlier, 2026-11-26, a card was to be built "from what is held, brief kept as it stands" (`2026-11-26_era1-cards/README.md` line 11); none is in the census.
- One documented story, "Palladius Asks Where the Other Bishops Are" (41017), marked "primary text not yet read", although the Scolia Arriana is held (Kauffmann 1899).
- Library: the corpus-map has 19 rows (`cic/corpus-map/danubian-latin-christianity.yaml`): Victorinus in Latin (CSEL 49) and English (anf07); Jerome, On Illustrious Men 74; the martyr acts of Irenaeus of Sirmium, Pollio, Serenus, Quirinus, and Montanus and Maxima; the Homoian letters (Hilary's Collectanea, row line 88, "tradition"); the Scolia Arriana (line 58, "tradition"); the creeds of Sirmium; Socrates on Photinus; Niceta (Burn, line 120); Paulinus, Carmina 17 and 27 (line 135, "context"); Gennadius 22. Search record: Search_Log lines 37-41, 62-64, 101-114.

### 3.2 Direct line
- Out: `hieronymian-ascetic-literary` influenced (edge 2394: Jerome on Victorinus, DVI 74); `homoian-arian-christianity` gave rise to, Widely Accepted (2426). That edge's note ends with modern opinion: "Today scholars see them as two of the men who did most to shape the Homoian settlement." In: none. The councils list it: Sardica 343, "Condemned" (121398); Ariminum 359, "Gathered" (121659).
- Possible census changes, **for Mark; none made**:
  1. **Aquileia 381.** Palladius and Secundianus are now this entry's voice (ruling 1 below), but the census points the Aquileia edges only at `homoian-arian-christianity` (from `aquileian-christianity` and from `ambrosian-milan-standalone`, both "argued against"). Choices: matching edges to this entry, or leave them.
  2. **The "gave rise to" edge (2426):** drop or source its modern sentence. Its type also needs a look, since the same bishops are now the voice of both entries.
  3. **Niceta as what came of the tradition** (ruling 2). No census entry or edge carries him, and `livingEvidence` (41102) says the entry "names no body that continued". Choices: an influence line, or leave it.
  4. **Ulfila's Goths settled in Moesia**, inside this entry's region (line 40959 area: "Noricum, Dalmatia, Moesia"), are told under `homoian-arian-christianity` and `ulfila`. No change is needed if this story leaves them out.

### 3.3 Overlaps and siblings
- **`homoian-arian-christianity`** (era 2; 254 words, 43772; documented stories "The Moses of the Goths" and "I, Ulfila ..."). Shared: Valens and Ursacius, Ariminum, and the Scolia manuscript. *Homoian = the creed and its empire-wide and Gothic story. Danubian = the same bishops at home in their sees (Sirmium, Mursa, Singidunum, Ratiaria), in their own Latin letters, alongside the martyrs and Victorinus.*
- **`ulfila`** (person, batch 10, not recorded; 679 words). Rests on Auxentius of Durostorum in the same Scolia. *Leave Ulfila to his story. Auxentius may be named only as a later Danubian Homoian bishop.*
- **`aquileian-christianity`** (244 words). Tells "The council condemned two Homoian bishops of the Danube provinces, Palladius and Secundianus" (corrected 2026-11-07). `ambrosian-milan-standalone` / `ambrose-of-milan` do not tell Aquileia in their texts (edge only). *Danubian tells Aquileia from Palladius's side, with Ambrose's minutes as the other side.*
- **Councils `council-of-sardica-343` and `councils-of-ariminum-and-seleucia-359`** (each about 400 words). Each tells the deposition of Valens and Ursacius. *A brief mention, crediting the council.*
- **`hilary-of-poitiers`** (684 words). Tells Ariminum only, not his Collectanea. *Free to quote the letters he kept.*
- **`jerome`** / `hieronymian-ascetic-literary`: neither live text mentions Victorinus. *Free to use DVI 74 (already in this entry's `people`).*
- **Documented story "Palladius Asks ..."** (41017) on this card. *The story's Aquileia scene overlaps it fully. Either it becomes the story's scene or the scene is not told twice.*
- **Reuse list:** "The council condemned two Homoian bishops ..." (`aquileian-christianity`, a sentence, not a quote); "I, Ulfila, bishop and confessor, have always so believed ..." (homoian documented story); Jerome DVI 74, "was not equally familiar with Latin and Greek" (this entry's `people`, 41048 area).

### 3.4 Mark's two rulings (DL 6248-6254; also OG 437, line 4219; Search_Log lines 108-114)
- His words (DL 6252): **"i am not an expert and cant answer these knowledbly, follow the sources".** Under these words:
  - (1) The Homoian bishops "are this entry's own voice, and they also stay in `homoian-arian-christianity` ... a brief gives both sides and carries neither forward" (6253).
  - (2) Niceta: "the brief may tell him at its end, as what came of the Danube church, not inside its window" (6254).
- **Census fields that now conflict:**
  - `floorNote` (41002): "The Homoian bishops who later dominate this region are assessed under Homoian Christianity, not here." This conflicts with ruling 1.
  - `sourcing` (41001): "Victorinus ... the only Danubian Latin Christian writing known to survive". The held Homoian Latin letters and Niceta contradict it.
  - `voices[3]` (41008 area): Palladius is "the last bishop of these provinces whose own argument survives in his own words". This is the same framing as below.
- **OG line 188** (item 30, line 171): "check for the 'last Homoian bishops' framing corrected here". It is **not yet corrected**: documented story text, about line 41022, says "Palladius of Ratiaria and Secundianus of Singidunum were the last Homoian bishops in the Latin provinces along the Danube". The aquileian fix gave the reason: Auxentius of Durostorum, a Homoian bishop on the Danube after 381 (Kauffmann 3397; `2026-11-07_links-era-2/Drafting_Record.json` lines 7605-7612).
- The ledger has no tradition rows, so no ledger entry conflicts.

### 3.5 Other
- The live text has the bare statement graded C ("by a council that came up from Italy to do it"). The Acts list Valerian of Aquileia first (Drafting_Record 7611).
- Spellings: "Victorinus of Pettau" in `people` and `voices`; the map label is "Poetovio" (placeLabel). No person entry exists to match against.
- Status words: both "Possible Future World (on record)" entries show the public statusWord "Possible future tradition"; the internal status key still says "World". Valentinian's statusWord "Excluded — creedal grounds stated" makes the doctrinal-floor exclusion visible on the card.
