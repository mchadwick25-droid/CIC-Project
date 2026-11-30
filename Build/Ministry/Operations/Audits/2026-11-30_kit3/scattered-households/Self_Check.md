# Self-check: the Scattered Households brief (Kit 3, writer)

File: `brief.txt`, this folder. Written from `Outline.md` and `Packet.md` only, with each quote checked at its source line. `Brief_Today.txt` was only glanced at; none of its wording is reused.

## Word count

- **674 words** (`wc -w`). The cap is 675. The planned length was about 645.
- The draft is 29 words over the plan. With every Never-cut item in, plus the names the Names field requires, the beats came out at about 760 words. All six Cut-first items are out: none of H3, W13, C15, M1 or B5 is told, and C9's "meet often" is dropped. The draft still ran long, so these further lines were cut. None is on the Never-cut list, and each needs the reviewer's eye:
  - Beat 1: "the letters name bishops and deacons too". Bishops (Ignatius, Polycarp, Dionysius, Soter) and deacons (Justin) still appear by role later.
  - Beat 2: the phrase "two ways, of life and of death" (the brief says "its way of life" only), "love those who hate you" (B2), and "only the baptized share the thanksgiving" (W3). The opening is tied to the manual instead by naming the manual in sentence 1 and calling it "that manual" in Beat 2.
  - Beat 3: the deposit clause of the oath; Justin's "the one who presides urges them", "all stand and pray" and "Amen".
  - Beat 4: Rome's long prayer, "fill the hungry" (B4, K3), and members giving themselves up to prison (the first half of C6). The slavery half is kept.
  - Beat 6: Ignatius's household-by-household greeting to Smyrna (H8; the outline calls it elders thread part 4, which Mark named in the thread); Polycarp sending on Ignatius's letters (H6); "bring back those who wander"; "in northern Greece".
  - **For the reviewer:** whether any of these should come back. If one does, something of the same length must go to stay under 675. The best candidate for a swap is Rome's prayer, in place of a phrase elsewhere.

## Readability

Method: I wrote a scratch script (outside the repo) that scores the brief three ways:
- the project's gate scorer, `engine.m1.fk` (`fk_grade`, `fre_score`), which `engine/m7/turn_readability.py` uses through `grade_text`;
- `engine.m7.readability.measure`;
- a corrected count that uses `engine.m1.fk`'s syllable counter, with each sentence ending at `.`, `!` or `?`, optionally followed by a closing quote mark.

The two project scorers disagree at closing quotes. `engine.m1.fk` counts the lone `"` after `."` as a sentence of its own, so it scores lower. `engine.m7` joins a sentence that ends `."` onto the next one, so it scores higher. "Names left out" means names are deleted from the text before scoring. Persons are left out first; then persons and places.

| Text scored | m1 FK | m1 FRE | m7 FK | m7 FRE | corrected FK | corrected FRE |
|---|---|---|---|---|---|---|
| Person names left out (Kit's method) | **8.24** | **69.45** | **9.75** | **65.50** | **8.45** | **68.88** |
| Person and place names left out | 7.90 | 70.83 | 9.37 | 67.00 | 8.11 | 70.28 |
| As written, names in | 8.69 | 67.04 | 10.25 | 63.00 | 8.91 | 66.47 |

- With person names left out, every scorer gives grade 8 to 10 and Reading Ease of 60 or more.
- With place names left out too, only `engine.m1` falls under 8 (7.90). That comes from its closing-quote artefact; the corrected count gives 8.11.
- With names in, `engine.m7` gives 10.25. The Kit's limits are counted with names left out.
- Sentences: 34 (corrected count). The average is 19.3 words with person names out, and 19.8 as written.
- Two sentences run past 25 words. Each is a narrator's clause of 15 or 16 words, a colon, then a full quoted sentence: the opening prayer (30) and Justin's "we always keep together" (33). Each is heard as an introduction and then a quote. Three more sentences run to exactly 25.
- `tools/check_brief_craft.py`: 0 to look at. `tools/check_spelling.py`: 0 British spellings. `tools/check_tree_overlap.py`: one shared quote (Quote 2), and it is shared only with this same entry, `post-apostolic-house-church`, through its old text.

## Names check (Outline's Names field)

| Person | Role as the brief gives it | Found |
|---|---|---|
| Pliny | "a Roman governor" | yes |
| Trajan | "the emperor Trajan" | yes |
| two slave women | "two slave women … who were called ministrae, servers" | yes |
| Justin | "a Christian", writing "in defense of the Christians" | yes |
| Antoninus Pius | "the emperor Antoninus Pius" | yes |
| the one who presides; deacons | "the one who presides"; "deacons carry a share to the absent" | yes |
| the church of Rome; the church at Corinth | both named in Beat 4 | yes |
| "one or two persons" | in Rome's letter, credited | yes |
| three messengers | "its three messengers", by number only (K30) | yes |
| Hermas | "a Christian at Rome" who recorded his visions in the Shepherd | yes |
| Grapte | "a woman who will teach the widows and orphans", in his vision | yes |
| Ignatius | "bishop of Antioch" | yes |
| Polycarp | "whom he [Ignatius] called bishop of Smyrna"; "Polycarp and the elders with him" | yes |
| Dionysius | "bishop of Corinth" | yes |
| Soter | "bishop of Rome"; "kept this custom and added to it" | yes |
| Eusebius | "the church historian", inside the Dionysius sentence | yes |
| Clement | only as Dionysius names him, "written to us through Clement" | yes |

No one is named who is not in the field. Not named, as the outline directs: Valens, Tavias, Epitropus's wife, Claudius Ephebus, Valerius Bito, Fortunatus, Hegesippus, Irenaeus, Victor, Aristides and Hermas's Clemens.

## Quotes, checked word for word

Every quote and short phrase matches its printed source, checked with markup and footnotes stripped. Each rendering in the brief matches the Outline's rendering character for character, checked by script.

| Quote in the brief | Source file, lines | Printed words | Check |
|---|---|---|---|
| Q1, "This broken bread was scattered over the hills … into your kingdom." | `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 12966–12968 | "Even as this broken bread was scattered over the hills, and was gathered together and became one, so let Thy Church be gathered together from the ends of the earth into Thy kingdom;" | verified |
| Q2, "On a fixed day they used to meet before dawn. They sang a hymn to Christ as to a god, taking turns among themselves." | `mirbt_quellen-zur-geschichte-des-papsttums-3e-aufl-deu-lat_1911.txt` 2790–2791; English `npnf201_eusebius-church-history-life-of-constantine.xml` 19492–19494 | "quod essent sohti [OCR, soliti] stato die ante lucem convenire carmenque Christo quasi deo dicere secum invicem" | verified |
| Q3, "Those of us who have means help all who are in want, and we always keep together." | `justin-martyr_first-apology-grc_rauschen1911.txt` 1756–1757; English `anf01_apostolic-fathers-justin-irenaeus.xml` 16496–16497 | "καὶ οἱ ἔχοντες τοῖς λειπομένοις πᾶσιν ἐπικουροῦμεν, καὶ σύνεσμεν ἀλλήλοις ἀεί." / "And the wealthy among us help the needy; and we always keep together;" | verified (the Greek matches after Unicode normalization; the file uses a different accent code point) |
| "one or two persons" | anf01 2054 | same | verified |
| "buy afflicted souls" | `anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml` 2904 | same | verified |
| "seek out everyone by name" (Outline rendering) | anf01 8690 | "seek after all by name" | verified |
| "written to us through Clement" | npnf201 25117 | same | verified |

The outline says to use about four short phrases at most. Four are in quotation marks. These are told as plain narration, credited, without quotation marks: "blamelessly" (anf01 1933, 1937, 1943), "with the elders who preside" (anf02 1026, "along with the presbyters who preside over the Church"), "the Lord's holy day" (npnf201 25114) and "from the beginning" (npnf201 25098–25099). Each was checked at its line.

Paraphrased lines checked at their source: anf01 519–520 (church of God staying as a guest), 600–610 (envy), 1930–1944 (appointed with consent; "cannot be justly dismissed"), 2258–2266 (sold themselves to slavery to provide food), 2392–2400 (messengers; peace and harmony), 3230–3236 and 3400–3406 (Polycarp and the presbyters; their duties), 8532–8537 (Ignatius addresses Polycarp as bishop), 8678–8700 (widows; by name), 16494–16530 (Justin's Sunday, collection and reason); anf07 12688–12718, 12826–12828, 12912–12916, 13044–13054, 13086–13096; anf02 1008–1026, 2902–2910; mirbt 2786–2798 (oath; "quid esset veri"; ministrae); npnf201 25092–25118.

## Do not say, item by item

| Barred wording | In the brief |
|---|---|
| "deaconesses" for ministrae | not used; "women who were called ministrae, servers" |
| "the Christians called them ministrae" | not used; "who were called" |
| a fate for the two women | none given |
| hymn to Christ "as God" | "as to a god" (inside Q2) |
| Pliny "of Bithynia", any province, "around 112" | none; "a Roman governor", "the emperor Trajan" |
| Pliny's fixed day was Sunday; same church or service | not said. The two are framed "From outside" and "From inside", each credited, and nothing joins them in time or place |
| Pliny's meal was the thanksgiving or a love feast | the meal is not told (Cut-first 2) |
| Pliny's verdict (K23); "very many" (K25) | out |
| "Justin describes how all churches worshipped" / "Christians at Rome" | "Christians from town and country", as he explained |
| "the president", "the bishop" for Justin's leader | "the one who presides" |
| a later doctrine of the bread and cup | none |
| the manual "written in Syria about 100", any date or place | "No one knows who wrote that manual … or when or where". The opening's third sentence places the churches, not the manual |
| "the early church gave thanks over the cup first" | not told |
| "Clement wrote to Corinth"; "Clement, bishop of Rome" | "The church of Rome wrote to it"; Clement only in Dionysius's words |
| "in 96" | "Near the end of the first century" |
| "at Corinth's request" / "Corinth asked Rome" | not said |
| "removed its elders" | "removed some of its elders" |
| envy or "one or two persons" in the narrator's voice | "That letter, the only side that survives, blames envy, and 'one or two persons.'" |
| "Corinth's side is lost" as a sentence of its own | inside the sentence: "the only side that survives" |
| members sold as slaves named, or at Corinth | "Many of Rome's own members, it reports"; no names |
| Rome's dead as Nero's victims; Danaids | M1 not told |
| Rome prayed "for the emperor" | the prayer is not told |
| Hermas's Clemens | left out |
| Grapte "a deaconess" | "a woman who will teach the widows and orphans" |
| any date for Hermas; "Scripture" | none |
| Ignatius in chains, on his way to die | none; "Ignatius, bishop of Antioch", and what he wrote |
| Ignatius on slaves | left out |
| one bishop ruled; same office; no hierarchy | none. Elders are shown in Beats 1, 4, 5 and 6; Ignatius calls Polycarp bishop, and Polycarp acts "and the elders with him", side by side, with no judgment on the offices |
| Polycarp, bishop of Smyrna, as his own letter's words | "whom he [Ignatius] called bishop of Smyrna" |
| "house churches", "in their homes" | none |
| "Corinth read Clement's letter on the Lord's day" | "Corinth had read Rome's letter … as from the earlier letter 'written to us through Clement'" |
| who wrote Rome's newer letter | not named |
| mines "for their faith" | "Christians sent to work in the mines"; no reason |
| Eusebius credited in a sentence of its own | inside the Dionysius sentence |
| a time word joining Beat 3 to 4, or Hermas to Ignatius | none. Beat 4 carries its own time clause; Beats 5 and 6 carry none |
| old or elevated wording ("sojourn", "brethren", "alms", "thy") | none in the narrator's voice. "Thy" appears only in the printed source, not in the rendering |

## Lines not settled

1. **Length and the cuts listed above.** The draft holds the cap only by leaving out Rome's prayer and the Smyrna household greeting. Mark named the greeting in the thread, as part of the elders thread, so whether to swap one back is the reviewer's call, or Mark's.
2. **Beat order (Outline, open point 1).** Pliny and Justin come before Rome's letter, which is dated near the end of the first century, under Mark's K10 ruling. No time word joins them, and the beats read as portrait first, then the letters. Whether this clears bar 13 is left to the reviewer, as the outline says.
3. **Lord's day gloss.** The essence says "gave thanks every Sunday", in plain words. The term "Lord's day" is first heard in Beat 2 with its gloss, "their name for Sunday", so the gloss comes where the term first appears.
4. **"Many of Rome's own members."** This follows the outline's Beat 4. The letter itself says "many among ourselves" (anf01 2260).
5. **Sentence length.** Two sentences pass 25 words, each as a colon followed by a full quoted sentence (see Readability).
6. **Place-names-out score under `engine.m1.fk`** is 7.90. Every other count, with names left out, is between 8 and 10.
7. **Outline open points 3 to 5** are followed as the outline plans them: Corinth's request is not said; Clement is named only in Dionysius's words; the three messengers are given by number.
