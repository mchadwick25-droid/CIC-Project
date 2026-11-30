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

## Revision for Mark's leadership direction

Mark at Stop 2: "the elders, are fine, but you didnt talk about bishops and deacons, I want you representing the sources view on leadership, not an assumption of elders". Then: "lets drop the 675 cap, it is a target". K31 still holds: the sources' words, credited, and no ruling on how the offices related or which governed. The other Stop 2 questions (order, greeting, prayer, gloss, ending link) are not touched.

### What changed in `brief.txt`

| Paragraph | Old | New |
|---|---|---|
| 2 | "…a guest in its city, and had its own elders, senior leaders acting together." | "…a guest in its city, and the churches' writings name bishops, a word meaning overseers, along with deacons and leaders called elders." The cut Beat 1 line returns, sourced. The narrator's claim that each church had elders acting together is gone. |
| 3 | (none) | "Each church was to appoint its own bishops and deacons, gentle men who did not love money." |
| 6 | "removed some of its elders." | "removed some of its leaders." The letter calls the office "the episcopate" (oversight) and the leaders "presbyters", so the narrator picks neither word. |
| 6 | (none) | "It says the apostles appointed bishops and deacons, and it calls Corinth's leaders elders." |
| 6 | "Elders appointed with the whole church's consent…" | "Men appointed with the whole church's consent…" The letter says "those appointed". |
| 7 | "…the widows and orphans. He is to read them himself with the elders who preside, and his book tells…" | "…the widows and orphans, and to read them himself with the elders who preside. In another, the church is a tower whose square white stones are apostles, bishops, teachers and deacons. His book tells…" |
| 8 | (none) | "He urged Smyrna's people to submit to the bishop, the elders and the deacons." |
| 8 | "Polycarp and the elders with him urged the elders at Philippi to visit…" | "Polycarp and the elders with him told the young men at Philippi to submit to the elders and deacons, and urged those elders to visit…" |

Justin is unchanged: "the one who presides" and the deacons were already there. Ignatius calling Polycarp bishop and Polycarp writing "and the elders with him" now stand beside each other, with Ignatius's three titles and Polycarp's two, and nothing said about the difference.

### Each source line checked (re-read in the file today)

- Didache 15, anf07 13112-13114: "Appoint, therefore, for yourselves, bishops and deacons worthy of the Lord, men meek, and not lovers of money, and truthful and proved". "Gentle" is the plain word for "meek". The manual names no elders; the brief says nothing about that.
- 1 Clement 42, anf01 1855-1862: the apostles "appointed the first-fruits … to be bishops and deacons of those who should afterwards believe". The editor's gloss "Or, 'overseers'" (anf01 1862-1863) supports "a word meaning overseers"; it clarifies the word only.
- 1 Clement 44, anf01 1916-1943: strife "on account of the office of the episcopate"; "those appointed by them, or afterwards by other eminent men, with the consent of the whole Church, and who have blamelessly served … cannot be justly dismissed"; "Blessed are those presbyters who…"; "ye have removed some men of excellent behaviour from the ministry".
- 1 Clement 47, anf01 2054-2055: "sedition against its presbyters". Also ch. 57, anf01 2336: "submit yourselves to the presbyters". These hold "it calls Corinth's leaders elders".
- Justin, anf01 16502-16522: "the president" (the one who presides) and "a portion is sent by the deacons". Not changed.
- Hermas, anf02 1025-1026: "along with the presbyters who preside over the Church". anf02 1160-1161: "The tower which you see building is myself, the Church". anf02 1219-1223: "Those square white stones which fitted exactly into each other, are apostles, bishops, teachers, and deacons". "Whose square white stones" names only those stones, not every stone in the tower.
- Ignatius to Polycarp, anf01 8534-8536: addressed "to Polycarp, Bishop of the Church of the Smyrnæans" (shorter version). anf01 8764-8767: "Give ye heed to the bishop … My soul be for theirs that are submissive to the bishop, to the presbyters, and to the deacons". Smyrna 8, anf01 8274-8277: "See that ye all follow the bishop … and the presbytery as ye would the apostles; and reverence the deacons". "Urged … to submit" stands on these two lines. Smyrna's people are meant because the letter to Polycarp turns to address them ("ye").
- Polycarp, anf01 3232-3234: "Polycarp, and the presbyters with him, to the Church of God sojourning at Philippi". anf01 3388-3393: "let the young men also be blameless … being subject to the presbyters and deacons, as unto God and Christ". anf01 3403-3405: the presbyters' duties (already in the brief). His letter names no bishop; the brief says nothing about that.

### Cut

Nothing was cut. The cap was dropped, so the revision adds what the sources need. One sentence was joined (Hermas's Grapte and elders lines). The other cut lines (the Smyrna household greeting, Rome's prayer) were not restored, since they are open Stop 2 questions. I chose Ignatius's "submit" line over his Smyrna greeting to the bishop, presbytery and deacons (anf01 8474-8477) for that reason.

### Word count and scores

- **751 words** (`wc -w`). That is **76 over the 675 target**. The leadership thread is now about 150 words of the brief, against K31's earlier 70 for elders alone.
- `engine/m1/fk.py`, with names of people and places left out: grade 8.05, Reading Ease 70.0 as is. Corrected so that a closing quote mark does not count as a sentence (38 sentences): **grade 8.24, Reading Ease 69.5**. With names left in: grade 8.77, Reading Ease 66.6. All of these are inside the limits. Two of the new sentences were joined into longer ones to keep the grade above 8, since four short additions had pulled it to 7.87.
- Sentences past 25 words: the opening prayer (30) and Justin's (33), as before; "Each church called itself…" (30), Hermas's Grapte sentence (30), and the Polycarp sentence (35, over the kit's 30 target).
- `tools/check_brief_craft.py`: 0 to look at. `tools/check_spelling.py`: 0 British spellings.

### For the reviewer and Mark

1. **K13 (told once).** Ignatius's "submit to the bishop, the elders and the deacons" touches the teaching on unity around the bishop that `ignatius-of-antioch` holds. It is given as one credited sentence of his words, with no more, because Mark asked for each source's view on leadership.
2. **"Men appointed."** "Men" follows Didache 15 ("men meek") and the letter's "other approved men" (anf01 1930); the ch. 44 sentence itself says "those appointed".
3. **Not told:** that 1 Clement 44 calls the removed men's office "the episcopate". The brief gives the letter's two terms (bishops and deacons; elders) without it. If it goes in, it belongs in Beat 4's letter sentence, credited.

## Revision after formal review

Mark's decisions A to E, applied by the Opus reviser on 2026-11-30. Each change, old and new, with its source lines: `grade/post-apostolic-house-church/Revision.md`.

- **Applied:** the review's changes 2 to 5 word for word (ending, Pliny, Justin, the split); the order kept with the bridge "Now go back in time." before the Rome paragraph, and a story-only bar 13 exception in `Outline.md` quoting K10; Ignatius's household greeting to Smyrna; Rome's prayer, with "fill the hungry" quoted and the rest paraphrased; a gloss for "buy afflicted souls" from Hermas's own next words ("spend your wealth … upon such lands").
- **Words:** 827 (`wc -w`), about 5 minutes 30 seconds. Was 751. The essence is complete at word 125.
- **Scores:** `profile_readability` passes (grade 8.5, names out 8.1, reading ease names out 70.1). `engine/m1/fk.py` with the closing-quote miscount corrected: persons left out, grade 8.33, Reading Ease 68.8; persons and places left out, 8.04 and 70.0. Uncorrected, persons and places out gives 7.88, the same artefact as before.
- **Could not settle:**
  1. Justin's sentence is now 41 words: a 25-word narrator clause, then his quote. It is the review's exact wording, so it stands; `check_brief_craft.py` flags it. A split would be a new change for the final check.
  2. The bridge holds the turn, and the next sentence keeps the sourced date. Mark's example put the date in the bridge, which would have repeated it or rewritten the next sentence.
  3. Beat 6 in `Outline.md` still says the household greeting is "held for Mark's open Stop 2 questions; not in the brief". Not edited, since only A and B allow outline changes.
  4. The review cites anf01 13968 for Justin; the English runs 13966-13969. The Greek is at grc 72-73, as the review gives it.

## Revision for "make the leadership thread show people acting"

Mark, 2026-11-30, after the formal grade. Applied by the Opus reviser. Each change, old and new, with its source lines: `grade/post-apostolic-house-church/Revision.md`, first section.

- **Changed:** the paragraph 2 list of offices is replaced by Hermas's hospitable bishops, credited to "one book of visions from Rome" (anf02 4946-4953, C12); Rome's letter now has the apostles "preaching through countries and cities" appointing bishops and deacons (anf01 1856-1860), and Corinth having "risen against its elders, as it calls those leaders", putting out men who served with honor (anf01 2053-2055, 1941-1943); Hermas's tower stones now "served God's chosen ones with purity and reverence" (anf02 1219-1223); Justin's 41-word sentence split before his quote, Quote 3 unchanged. The other leadership lines already showed people acting and are unchanged.
- **Words:** 882 (`wc -w`), about 5 minutes 53 seconds. Was 827. The essence is complete at word 138.
- **Scores:** `profile_readability` passes (grade 8.5, names out 8.1, reading ease names out 70.3, longest sentence 30). `engine/m1/fk.py` with the closing-quote miscount corrected (46 sentences): persons left out, grade 8.29, Reading Ease 69.1; persons and places left out, 8.01 and 70.1; names in, 8.64 and 67.3. Uncorrected, persons and places out gives 7.86, the same artefact as before.
- `tools/check_brief_craft.py`: 0 to look at. `tools/check_spelling.py`: 0.

## Structural pass (Mark: "do the structural pass and re-run the grade")

Mark, 2026-11-30, after the second grade and the listener panel. Applied by the Opus reviser. Each change, old and new, with its source lines, and the order change as a list: `grade/post-apostolic-house-church/Revision.md`. The 882-word brief before this pass is `brief.v2.txt`.

- **Changed:** the beats now run forward in time: opening, who they were, the manual, Rome's letter, Hermas, Ignatius and Polycarp, Pliny and Justin (still partners, K22), and the Dionysius ending. "Now go back in time." is removed, and the outline's bar 13 exception is retired in its header, quoting Mark. Hermas and the Shepherd are introduced once, at the bishops line in paragraph 2; his later paragraph opens "In one vision, Hermas is told". Review 2's three blocking changes are applied word for word, and Clement leaves the brief (change order 1 in `Outline.md`). The opening's overstatement is replaced: "churches were scattered from Antioch in Syria, through Asia Minor and Greece, to Rome." The outline's beats are renumbered and moved, with five Do not say lines added (review 2's three, Hermas told once, and the overstatement) and three updated (the time-word line and the two Clement lines).
- **Words:** 864 (`wc -w`), about 5 minutes 46 seconds. Was 882. The essence is complete at word 146.
- **Scores:** `profile_readability` passes (grade 8.7, names out 8.4, reading ease names out 69.2, longest sentence 31). `engine/m1/fk.py`, 45 sentences: persons left out, grade 8.54, Reading Ease 68.0; persons and places left out, 8.44 and 68.8; names in, 8.72 and 66.7. No closing-quote miscount remains, because the brief no longer ends on a quote.
- `tools/check_brief_craft.py`: 0 to look at. `tools/check_spelling.py`: 0.
- **Could not settle:**
  1. **Hermas's place.** Mark's order puts Hermas between Rome's letter ("near the end of the first century") and Ignatius. No word dates him, but a listener may still take the order itself as a date. The outline bars only time words, so this passes, and I note it for the grade.
  2. **Essence timing.** Introducing Hermas in paragraph 2 moves the end of the essence from word 138 to 146. That is still inside bar 11's "about 150", but close to it.
  3. **Clement.** His removal from Names is a change order for Mark to confirm. With it, the brief quotes four short phrases instead of five. The three quotes stand.
  4. **The Pliny and Justin time entry** is still the emperors they wrote to ("wrote to the emperor Trajan", "to the emperor Antoninus Pius"), as Setting gives it. I added no "second century", since Setting does not list it.
  5. The panel's other points (Pliny's verdict and executions, "guest", "servers", "gentle men", "it reports") and review 2's optional notes were not taken, because they fall outside the ordered changes.
