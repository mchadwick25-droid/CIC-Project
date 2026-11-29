# Card edits: Bardaisan and the Bardaisanites (`bardaisanite-current`, tradition card)

Written to `bardaisanite-current.card.json` (entry fields `shortDescription`, `briefSources`, `timeline`, `uncertain`, `quotationOriginals`, `briefReferences`). Sources: the final brief (`bardaisanite-current.brief.txt`), this folder's `Source_Sheet.md`, `Outline.md`, `Review.md`, `Revision.md` and `Excerpts.md`, the census entry (line 44453), and the held texts. Every cited line was re-opened in `cic/texts/`. The starting card is the old layout: the census entry has no `card` block, so its card-level fields are `sourcing`, `floorNote`, `voices`, `legacy`, `why`, `teaser`, `relationsSummary`, `documentedStories` and `people`. Connections to other entries are left out. No visitor-facing text carries a quotation mark outside the two quoted spans.

Short names: EPH-P = `ephraim_prose-refutations_mitchell1912-1921.txt`; EPH-G = `npnf213_gregory-great-ephraim-syrus-aphrahat.xml`; EPH-B = `ephraim_opera-syriace-latine-t2-sermones-adversus-haereses-syr-lat_benedictus1740.txt`; PS = `patrologia-syriaca_pars1-t2-...-nau-kmosko1907.txt`; EU = `npnf201_eusebius-church-history-life-of-constantine.xml`; SOZ = `npnf202_socrates-sozomen-ecclesiastical-histories.xml`; THD = `npnf203_theodoret-jerome-gennadius-rufinus.xml`; THF = `theodoret_opera-omnia-t4-...-pg83-grc-lat_migne1864.txt`; EPI = `epiphanius_panarion-haer-34-64-gcs-bd2-grc_holl1922.txt`; CHE = `chronicle-of-edessa_cowper.txt`; MS = `michael-the-syrian_chronique-tome1-...-chabot1899.txt`; AUG = `augustine_arian-sermon-collatio-maximinum-pl42-lat_migne1886.txt`; BLC = `anf08_twelve-patriarchs-...-syriac.xml`; ORI = `origen_opera-omnia-t7-pamphilus-apologia-pg17-...-migne1857.txt`.

## 1. In the card file

### New (what the brief brings)

| Field | Old | New | Evidence |
|---|---|---|---|
| `shortDescription` | none | Two sentences: the pupils of Bardaisan kept his name and sang his school's songs; Ephrem answered in prose and song; the story of Rabbula's life says he pulled down their meeting house and baptized them | Brief paragraphs 1, 2, 6, 7, 8; EPI 26327-26328 (Edessa); SOZ 32079-32081 (Osrhoene); SOZ 32094-32103; PS 47808-47812 |
| `quotationOriginals[0]` | none | Q1, "O Teshri, mother of the year, bring forth for us another Teshri." Printed (Mitchell): O TESHRI, Mother of the year, Produce for us another TESHRI. Original: Burkitt's Latin-letter Syriac, 'emma dshaqqa, 'audled lan Teshri hreqa. | EPH-P 2498 (printed); EPH-P 2682-2683 (original); Burkitt's English at 2685-2686 agrees. `secondReading` left off: six words or more, release sets it |
| `quotationOriginals[1]` | none | Q2, "For simple people he mixed poison with sweetness. The sick will not choose healthy food." Printed (Gwynn): He blended for the simple poison with sweetness. The sick will not choose the food of wholesomeness. | EPH-G 11243-11245; Benedictus's Latin confirms (EPH-B 116909-116915; the scan prints long s as f, so it is not carried as `original`). `secondReading` left off |
| `briefSources` | none | 7 old sources the brief draws on: EPH-P, EPH-G, EPH-B, PS, EU, SOZ, CHE | Brief; each file exists and holds the lines cited |
| `briefReferences` | none | 11 items, one per place the brief draws on a held line | Brief; line ranges re-opened |
| `timeline` | none | 5 periods, 26 lines (see section 3) | Each line's own reference |
| `uncertain` | none | 11 items: whose songs; what they taught; the gatherings' songs; where Bardaisan began; when he lived; who wrote the Life; why Rabbula baptized them; when the school ended; a later man of the school; Marinus; who wrote the Book of the Laws of Countries | Items cite their lines. The Father of Life clause (restored in the revision) is item 2 and timeline P3 line 4; Augustine, On Heresies 35, is item 4 and P5 line 1 (AUG 1692-1695, 1713); Huet's note on Marinus is item 10 (ORI 78233-78240) |

### Clearly wrong

None in the card file (it is new).

### The standard

- Timeline dates follow the date rule: "around 200" only for his teaching (Widely Accepted; EPI gives no date); "about 154", "about 412" and "about 435" are worked out from the Chronicle's own years (465, 723, 746) by its translator's rule of taking away 311 (CHE 390), with the Chronicle's reckoning beside each (CHE 34, 49, 145, 161). Rabbula's 723 names no month, so 411 is noted as possible. Everything else is "date unknown" or the writer's century. No modern year appears: not Burkitt's, Nau's or Gwynn's.
- No modern view in the card's own text. Burkitt's naming of the son as Harmonius, his link of the meter to Ephrem's, Nau's judgments (PS 47851-47859, 47818-47819), Gwynn's choir of nuns and Theodoret's editor's "end of the 2nd century" and "155" are not used.
- Readability, on a plain file of the short description, headlines, lines, notes and `uncertain` (`engine.m1.profile_readability`): 2,079 words, grade 8.4 (names out 6.5), reading ease names out 78.3, 16.6 words a sentence, longest 40. Pass.
- Church words are glossed where first met (psalms, meters, Teshri, Syriac, tares).

## 2. Entry fields (for release to apply, each only after the final check passes it)

| Field | Old words | New words | Evidence and kind |
|---|---|---|---|
| `dates` | c. 180-400 | Around 200 to the early 400s | Standard. No held line gives 180 or 400. Start: around 200 is Widely Accepted. End: the Life ends the school at Edessa under Rabbula (PS 47786-47812), bishop from about 412 to about 435 (CHE 145, 161). `start` 180 and `end` 400 only place the entry on the map and are not changed |
| `sourcing` | everything else comes through Ephraim's Prose Refutations, which quote him at length in order to answer him. | everything else comes through Ephrem's Prose Refutations and Hymns against Heresies, which quote him at length in order to answer him, and through Eusebius, Sozomen, Theodoret and the story of Rabbula's life. | Spelling (Mark). Clearly wrong against the brief: the brief draws on Eusebius (EU 26633-26639), Sozomen (SOZ 32079-32103), the hymns (EPH-G 11241-11247; PS 46984-47018, 47350-47353) and the Life (PS 47786-47812), not only the Prose Refutations |
| `floorNote` | Ephraim treats Bardaisan as a heretic | Ephrem treats Bardaisan as a heretic | Spelling (Mark) |
| `floorNote` | the Chronicle of Edessa's own notes call him a promulgator of Valentinus' doctrine | an editor's note to the Chronicle of Edessa, quoting the Syriac Miscellanies, calls him a promulgator of Valentinus' doctrine | Clearly wrong, and Mark's item. CHE 268: the translator's note 6, quoting the Syriac Miscellanies, p. 87; the Chronicle's own entry (CHE 49) says only that he was born |
| `floorNote` | is disputed by every generation that has looked at it | is a question the old sources do not settle | Standard: a modern view stated as the card's own content. Nothing held says every generation has disputed it |
| `relationsSummary` | Bardaisan was Edessa's best-known Christian thinker before Ephraim. A century and a half later, Ephraim fought his followers. He was a near neighbor of Edessa's Syriac church, not a stranger to it. | Ephrem argued against Bardaisan's followers in prose and, Sozomen says, answered their songs with songs in the same meters. The story of Bishop Rabbula's life says he later pulled down their meeting house at Edessa and baptized them. | Standard and Part 1. Dropped: "best-known Christian thinker" and "not a stranger" (modern judgments, no held line), "a century and a half" (not given by an old source), "Ephraim". New: SOZ 32094-32103; PS 47808-47812 |
| `why` | the whole text (Bardaisan "a courtier, philosopher, and baptized member ... Which picture is true is a question the surviving evidence has never settled.") | The Bardaisanites were the pupils of Bardaisan, a Christian teacher of Edessa around the year 200, and the people who kept his name after him. Their songs come down mostly in Ephrem's quotations, from the prose and hymns in which he argued against them. The story of Bishop Rabbula's life says he later pulled down their meeting house at Edessa and baptized them. | Part 1 and the brief (paragraphs 1, 2, 8, 9). Dropped, as the brief does not make them or no held line does: "baptized member of the Edessene church", "courtier", "write better ones", "heretical cosmology of primordial beings" as the entry's summary, and the modern closing sentence |
| `teaser` | Edessa's first Christian philosopher, whose hymns were good enough that Ephraim had to write better ones - and whose orthodoxy has been argued over ever since. | The pupils of Bardaisan, a Christian teacher of Edessa, sang the songs of his school; Ephrem answered them in song, and the story of Bishop Rabbula's life says he pulled down their meeting house and baptized them. | Part 1: "first Christian philosopher" and "argued over ever since" are modern; "write better ones" is not held (SOZ 32094-32103 says Ephrem feared the teaching and set the church's teaching in the same meters). Says no more than the short description |
| `voices[2]` | Ephraim the Syrian - his principal opponent, and the reason most of what he said survives | Ephrem the Syrian - his principal opponent, and the reason most of what he said survives | Spelling (Mark) |
| `people[2].name` | Ephraim the Syrian | Ephrem the Syrian | Spelling (Mark). The `held` row id keeps its file spelling |
| `legacy` | Syriac hymnody as a form owes something to both sides of this argument: Bardaisan and his son Harmonius set the pattern, and Ephraim's decision to answer them in the same form gave the Syriac church the madrasha tradition that shaped its worship for centuries. The Book of the Laws of Countries remains one of the earliest Syriac prose works of any kind. | Sozomen says Ephrem learned the meters of Harmonius, Bardaisan's son, and set the church's teaching in them, and that from then on the Syrians sang Ephrem's songs by the rule of song Harmonius had set. Theodoret says Ephrem kept the music and set it to piety, and that the songs were still used at the festivals of the martyrs.\n\nAt Edessa the community itself ended, the story of Rabbula's life says, when Rabbula pulled down its meeting house, brought its people back to the church and baptized them. Eusebius says Bardaisan's pupils put his works into Greek. | Part 1 and the brief. Dropped: "owes something to both sides" and "shaped its worship for centuries" (modern judgments), "Bardaisan and his son set the pattern" (told as fact where Ephrem and Sozomen differ), "madrasha" (on the outline's Do not say), "one of the earliest ... prose works" (no held line). New: SOZ 32094-32103; THD 15063-15066; PS 47808-47812; EU 26637-26639 |
| `longDescription` | the old text | the final brief, final newline removed | Release |
| `modernWorks` | none | 14 works (below) | Each clarifies an old text or finds one; one line on what it covers; rights: all pre-1931 editions held in `cic/texts/` |
| `documentedStories[0]` (Avida Will Not Ask ...) | as is | **Flagged for Mark, not changed**: it repeats the sibling `bardaisan-of-edessa` opening (Slate_Facts 5.3), says "from reference summaries; primary text not yet read", and carries modern judgments ("the earliest sustained Christian argument for free will in any language", the caveat on Philip, "scholars disagree"). Keep, swap or remove is a cross-world call | Slate_Facts 5.3, 5.5. If kept, move its `sources[3]` to `modernWorks` word for word: `{"title": "Bardaisan of Edessa", "author": "H. J. W. Drijvers", "year": "1966", "publisher": "Van Gorcum", "note": "The standard study."}`; its `note` is an evaluation and should become "A study of Bardaisan." at the next check |
| edge `syriac-edessa-nisibis--bardaisanite-current` | note: "Ephraim the Syrian wrote Prose Refutations"; `sources[0].work`: "Ephraim, Prose Refutations" | "Ephrem the Syrian wrote Prose Refutations"; "Ephrem, Prose Refutations" | Spelling (Mark: the entry and two edges) |
| edge `bardaisanite-current--syriac-edessa-nisibis` | note: "Ephraim complained ... Ephraim answered them"; `sources[0].work`: "Ephraim, Hymns against Heresies 53" | "Ephrem complained ... Ephrem answered them"; "Ephrem, Hymns against Heresies 53" | Spelling (Mark). The source quotes keep their printed "Ephraim" |

`modernWorks` for the entry (14 items, in the order the validator passes them):

```json
[
  {
    "title": "Eusebius: Church History (Nicene and Post-Nicene Fathers, second series, vol. 1)",
    "author": "Arthur Cushman McGiffert (tr.)",
    "year": "1890",
    "note": "The English of Church History IV.30, with the translator's note giving the Greek for pupils."
  },
  {
    "title": "Socrates and Sozomenus: Ecclesiastical Histories (Nicene and Post-Nicene Fathers, second series, vol. 2)",
    "author": "Chester D. Hartranft (tr.)",
    "year": "1890",
    "note": "The English of Sozomen's Church History III.16, on Harmonius and Ephrem."
  },
  {
    "title": "Theodoret, Jerome, Gennadius and Rufinus: Historical Writings (Nicene and Post-Nicene Fathers, second series, vol. 3)",
    "author": "Blomfield Jackson (tr.)",
    "year": "1892",
    "note": "The English of Theodoret's Church History IV.26, on Harmonius's songs and Ephrem."
  },
  {
    "title": "Gregory the Great (II), Ephraim Syrus, Aphrahat (Nicene and Post-Nicene Fathers, second series, vol. 13)",
    "author": "John Gwynn",
    "year": "1898",
    "note": "Gwynn's introduction to Ephrem, with his English of lines from Hymn against Heresies 53."
  },
  {
    "title": "S. Ephraim's Prose Refutations of Mani, Marcion, and Bardaisan",
    "author": "C. W. Mitchell (tr.), with A. A. Bevan and F. C. Burkitt",
    "year": "1912 and 1921",
    "publisher": "Williams and Norgate, London, for the Text and Translation Society",
    "note": "Mitchell's English of the Prose Refutations, with Burkitt's introduction to volume II, whose notes give the Syriac of the Teshri line in Latin letters."
  },
  {
    "title": "Sancti patris nostri Ephraem Syri Opera omnia, tomus secundus",
    "author": "Petrus Benedictus (ed. and Latin tr.)",
    "year": "1740",
    "publisher": "Typographia Pontificia Vaticana, Rome",
    "note": "Ephrem's Hymns against Heresies, Syriac with a Latin translation."
  },
  {
    "title": "Patrologia Syriaca, pars prima, tomus secundus",
    "author": "François Nau (ed. and Latin tr.)",
    "year": "1907",
    "publisher": "Firmin-Didot, Paris",
    "note": "Nau's gathering, in Latin, of the old witnesses on Bardaisan: Ephrem's Hymns 22 and 55, the Life of Rabbula and the passage under Jacob of Edessa's name."
  },
  {
    "title": "Selections from the Syriac, No. 1: The Chronicle of Edessa",
    "author": "B. H. Cowper (tr.)",
    "note": "Cowper's English of the Chronicle of Edessa, with his notes on its dating by the era of the Greeks."
  },
  {
    "title": "Chronique de Michel le Syrien, tome premier",
    "author": "Jean-Baptiste Chabot (ed. and French tr.)",
    "year": "1899",
    "publisher": "Ernest Leroux, Paris",
    "note": "Chabot's French of Michael the Syrian's chronicle, books I to VII."
  },
  {
    "title": "Epiphanius (Ancoratus und Panarion), zweiter Band: Panarion haer. 34-64",
    "author": "Karl Holl (ed.)",
    "year": "1922",
    "publisher": "J. C. Hinrichs, Leipzig",
    "note": "The Greek of Panarion 56, on Bardaisan and the Bardesianists."
  },
  {
    "title": "Patrologiae cursus completus, series Graeca, tomus 83: Theodoretus Cyrensis, Opera omnia, tomus quartus",
    "author": "J.-P. Migne (ed.)",
    "year": "1864",
    "note": "Theodoret's Compendium of Heretical Fables, with a Latin translation, I.22."
  },
  {
    "title": "Patrologiae cursus completus, series Latina, tomus 42",
    "author": "J.-P. Migne (ed.)",
    "year": "1886",
    "note": "Augustine's On Heresies, section 35, in Latin."
  },
  {
    "title": "Patrologiae cursus completus, series Graeca, tomus 17: Origenis opera omnia, tomus VII",
    "author": "J.-P. Migne (ed.)",
    "year": "1857",
    "publisher": "Petit-Montrouge, Paris",
    "note": "Includes Huet's Origeniana; a note there tells of Marinus the Bardaisanite in the dialogue On the Right Faith in God."
  },
  {
    "title": "The Twelve Patriarchs, Excerpts and Epistles, The Clementia, Apocrypha, Decretals, Memoirs of Edessa and Syriac Documents, Remains of the First Age (Ante-Nicene Fathers, vol. 8)",
    "author": "B. P. Pratten (tr.)",
    "note": "The English of the Book of the Laws of Countries."
  }
]
```

## 3. Timeline

Five periods, 26 lines: Around 200 and after (6); Date unknown, the songs (6); The 300s (6); The early 400s (5); Later centuries (3). Every line carries its reference; each note gives a caveat only (a later source, a worked-out year, a hostile witness, Latin only). Left out of the timeline, for the checker to weigh: the Hymn 55 woman's lament and the girl on the knees (uncertain item 3 only; the outline's Leave out); Ephrem's "Beelzebub" line (EPH-P 1205, doubtful reading); Hippolytus's "Orientals" and Marinus as Nau summarizes him (PS 46894-46896); Jerome (the sibling's).

## 4. Not found

- Card file: none of its lines.
- Entry fields left in place, claim not found in a held old source: `floorNote` "links him to Valentinus" as Ephrem's act (Ephrem's Hymn 22 lists Valentinus and Bardaisan as separate stealers of the flock, PS 46997-46999; Eusebius and Augustine give the link, which the card's uncertain item 4 carries); `floorNote` "a baptized member of the Edessene church" (only a late legend, Source_Sheet, Slate_Facts 5.5; Epiphanius says he came out of the church, EPI 26330); `sourcing` "written by his pupil Philip" and "at length" (the lines read do not say who wrote the dialogue, BLC 67908-67913, 68878-68880); `voices[0]` "courtier, philosopher, hymn-writer" ("hymn-writer" is Ephrem's claim against Sozomen's and Theodoret's, uncertain item 1; "courtier" and "philosopher" not found); `voices[1]` "Philip ... wrote" (same); `people[2].year` 363 (no held line).
- Glosses in the brief with no held old line, not touched: "Syriac, a form of Aramaic" (EPH-P 2568 calls only the month names old Aramaic); "Osrhoene, its province" (CHE 113, 183 name cities built in Osrhoene; none says it is Edessa's province); "as many as the Psalms of David" (Ephrem gives 150 and the comparison with David, EPH-G 11245-11247).
- Other entries, not edited: `marcion-marcionism` card names "Bardesanes, an Armenian" (census 37026, 37190), where the tree spells "Bardaisan".

## 5. Conflicts between the card and the census entry

The new `shortDescription`, `timeline` and `uncertain` contradict these standing entry fields until release applies section 2: `dates`, `sourcing`, `floorNote`, `relationsSummary`, `why`, `teaser`, `legacy`, `voices[2]`, `people[2]` and the two edges. `livingEvidence.basis` ("A teacher, his hymns and his book") is left; it does not contradict the card but states the songs as his (uncertain item 1).

## 6. Four faults re-read

Told as fact where sources differ: no (whose songs, what they taught, where he began each credited). Modern view as the record: no. Date or detail on the wrong event: no (Teshri line to the son; Father of Life line to the pupils' saying, never "sang"; Hymn 55's woman only in `uncertain`). Force softened: no (the pulling down, the stones, the baptism, "accursed", Ephrem's poison and tares all kept, each in its witness's voice). American spelling outside printed wording ("meters", "judgment").

## 7. Validation

A census copy outside the repository (`/tmp/claude-0/-home-user-cic-project/ec6cc5dd-26cd-5ad9-ad7c-c4cf62d76f0a/scratchpad/bardaisanite-current/census-copy.json`), with the card fields and the brief merged into the entry, run with `node tools/validate-census.mjs <copy>`: **2 errors, 4 warnings**. The two errors are the two `quotationOriginals[].secondReading` fields, left off on purpose because both quotes are six words or more; release sets them from the final check's blind renderings (`Second_Reading_Requests.md` for ids 1 and 2). The four warnings are the standing shortName warnings. Every `printed` and `original` passed at its lines. Nothing in the repository's census, tools or brief was edited.

## After the length trim

Evidence for every change: `Cuts.md` of this folder (cut 9) and the live brief.

- `briefReferences`, Life of Rabbula, lines 47786-47790 and 47808-47812: "the teaching, the leading men drawn by song, ..." -> "the leading men drawn by song, ...". The brief no longer tells that the teaching flourished; the line range stays because it still holds the leading men drawn by song.
- `quotationOriginals`: unchanged; both quoted spans are still in the brief word for word, one entry each.
- Timeline, `legacy`, `uncertain`, `shortDescription`: unchanged, as `Cuts.md` directs.
