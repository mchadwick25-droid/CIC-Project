# Final check: the Church of Antioch in the Third Century

**FIX: 12 changes, below, plus the seven `secondReading` verdicts. Two points go to Mark.**

I checked the card against the brief as locked (four parts), `Source-Check.md`, `Card_Edits.md`, the entry's existing card in the census, and the sources at the lines cited. Each card text is a JSON string value, quoted here without its JSON escapes.

The four part files, joined by a blank line, equal `antiochene-church-third-century.brief.txt`. They hold 8, 11, 4 and 10 paragraphs, as `Card_Edits.md` says. Every quote's `modern` is the brief's quoted span, word for word. Every `printed` wording stands at its file and lines. Every Greek `original` stands at its lines, apart from Schwartz's line marks (») that the card leaves out. I set the card, the entry-field changes and the fixes below into a copy of the census, and `node tools/validate-census.mjs` gives 0 errors. Each item the plan sent to the card is on it, at the rows `Card_Edits.md` names. The counts hold: 13 periods, 105 lines, 7 quotes, 10 modern works, 18 brief sources, 20 open questions, 12 connections. Every file `Evidence.md` cites is in `briefSources`.

## secondReading

Each rendering is compared with the source checker's own rendering in `Source-Check.md`.

| Quote (its `modern` begins) | Set | Against |
|---|---|---|
| "Brothers, we welcome Peter" | minor (was same) | the checker's "we refuse, as men who know them" becomes "we know enough to refuse", and "receive ... as Christ" becomes "welcome ... as we welcome Christ" |
| "He stopped the psalms" | minor (was same) | "work" for the checker's "writings"; "had women sing" for "trains women to sing" |
| "adopted sisters" | checked at card (unchanged) | No checker rendering. The Greek at 11910 is συνεισάκτους γυναῖκας, ὡς Ἀντιοχεῖς ὀνομάζουσιν: women brought in to live with them, "as the Antiochenes call them". Salmond's "adopted sisters" (anf06 17418) gives that sense. |
| "We know, dear friends" | same (unchanged) | only synonyms: "dear friends" for "beloved", "pattern" for "example" (both παράδειγμα) |
| "from below" | checked at card (unchanged) | No checker rendering. κάτωθεν at 11907. |
| "The Lord has made my chains light" | minor (was same) | the checker's one sentence is split in two, "most fit by the worth of his faith" moves to the second, and "by God's care" stands for "by divine providence". Its Greek is left off: fix 5. |
| "Lucian, a presbyter of the church" | minor (was same) | the checker's order is changed, the sentence is split in two, and "deeply" is added to "trained" |

Same 1, minor 4, changes meaning 0, checked at card 2.

## Fixes

### 1. `shortDescription` (census rule: it repeats a claim the brief no longer makes; bar 7)

The source check's F3 found that the brief's center made "the Christians of Antioch" the ones who held the standard for a bishop. That standard is the synod's (R42, anf06 17438-17443), and the brief was mended to say so. The card's text brings the old claim back. It also puts the removal "in the 260s". Eusebius puts the meetings through the 260s and the removal in the reign of Aurelian (npnf201 41945-41954; R27).

- File: `antiochene-church-third-century.card.json`
- Old: `From about 190 to about 312, the Christians of Antioch in Syria held to the faith handed down about Christ and expected their bishops to be a pattern of it. In the 260s bishops of nearby cities, with clergy of Antioch among them, put out Antioch's own bishop, Paul of Samosata, and wrote to every church to say why.`
- New: `From about 190 to about 312, the Christians of Antioch in Syria held to the faith handed down to them about Christ. Bishops of nearby cities, with clergy of Antioch among them, held that a bishop must be a pattern for his people, and after years of meetings they put out Antioch's own bishop, Paul of Samosata, and wrote to every church to say why.`

The `shortDescription` row of `Card_Edits.md`, its new-words cell, takes the same new text.

### 2. Timeline, "From about 260", the Anatolius line (bars 4, 7)

Eusebius says only "the synod which was held to consider Paul's case" (npnf201 42930-42940). R75 gives no decade. McGiffert's note takes it for the final synod, under Aurelian, so "the 260s" may put the line on the wrong meeting. No old source dates it.

- File: `antiochene-church-third-century.card.json`, the line whose text begins `Theotecnus, bishop of Caesarea in Palestine, ordains Anatolius`
- Old: `"when": "the 260s",` (on that line only)
- New: `"when": "date unknown, at one of the synods on Paul",`

### 3. Timeline, "About 357 to 362", Athanasius on Zenobia (bar 21; `standard/accessibility.md`: "the Jews" in our own English, on the card too)

The line reports Athanasius in our words, with no quotation marks. His printed English, "a Jewess" and "to the Jews for Synagogues", stays in the source (npnf204 40313-40315).

- File: `antiochene-church-third-century.card.json`
- Old: `Athanasius, writing against the Arians, says Zenobia was a Jewess and a supporter of Paul of Samosata, but did not give up the churches to the Jews for synagogues.`
- New: `Athanasius, writing against the Arians, says Zenobia was Jewish and a supporter of Paul of Samosata, but did not give up the churches to the Jewish people for synagogues.`

### 4. Timeline, "Fifth century", Theodoret on Zenobia (same rule)

- File: `antiochene-church-third-century.card.json`
- Old: `thinking by this to win her favor, since she thought as the Jews did.`
- New: `thinking by this to win her favor, since she thought as the Jewish people did.`

### 5. `quotationOriginals`, Alexander's letter (`steps/card-check.md` step 5: an original held only in a damaged scan)

Alexander's Greek is held only in Schwartz's scan (lines 2380-2391), and the card itself calls it badly broken. The Library holds no other print of the Greek. The two held translations do not confirm the two points where the brief follows the Greek. McGiffert has "has undertaken the bishopric" and "in regard to the true faith is eminently qualified" (npnf201 33602-33606). Rufinus has "virum dignissimum sacerdotium suscepisse" (Schwartz 2460-2461). So the Greek is left off, and the card gives the English alone.

- File: `antiochene-church-third-century.card.json`, the entry whose `modern` begins `The Lord has made my chains light and easy`
- Old (three lines, deleted):

```
   "original": "ἐλαφρὰ μοι καὶ κοῦφα τὰ x ς , , ^ x x - - ) »ὅεσμα ὁ χκύριος ἐποίησεν. κατὰ τὸν χαιρὸν τῆς εἱρχτῆς πυϑομένῳ - AE € - - > , x * , , ^ro aylac ὑμῶν τῶν Árrioyéov ἐχκλησίας κατὰ τὴν ϑείαν προνοιαν > ^ , ^ , 3 23.» Ἁ , d »Ασκληπιάδην τὸν ἐπιτηδειότατον xat ἀξίαν τὴν πίστιν τῆς ἐπιόχο- »πῆς ἐγχεχειρισμένον",
   "originalFile": "cic/texts/eusebius_werke-bd2-2-historia-ecclesiastica-vi-x-rufinus-x-xi-grc-lat_schwartz-mommsen1908.txt",
   "originalLines": "2380-2391",
```

- Old `uncertain`: `The brief's wording is made from Schwartz's Greek, which the scan prints in a badly broken state: stray marks and letters between the lines, and ἐπιτηδειότατον xat ἀξίαν τὴν πίστιν for ἐπιτηδειότατον κατ᾽ ἀξίαν τὴν πίστιν. The Greek speaks of the worth of his faith and of being entrusted with the office of bishop. McGiffert has who in regard to the true faith is eminently qualified and has undertaken the bishopric, so the brief follows the Greek and not the English print.`
- New `uncertain`: `The Greek is held only in a badly broken scan (Schwartz's print, cic/texts/eusebius_werke-bd2-2-historia-ecclesiastica-vi-x-rufinus-x-xi-grc-lat_schwartz-mommsen1908.txt lines 2380-2391), and no other print of it is held, so the English stands alone. The modern wording follows the Greek read through that scan, which speaks of Asclepiades being entrusted with the office of bishop and of the worth of his faith. McGiffert has has undertaken the bishopric and who in regard to the true faith is eminently qualified.`
- Its `secondReading`: `minor` (table above).

The other Greek originals stay. Their scan faults are letter misreadings that the notes name, and McGiffert's English confirms the words.

### 6. `entryFields`, `people[1].year` (bar 30: the edit is not held by its evidence)

The evidence given is that "the 268 or 269 date is an editor's". That is the editor's date for the synod (anf06 17290; Research, Not for the brief). The field is Malchion's own year. Jerome has Malchion flourish "under Claudius and Aurelianus" (npnf203 40911-40912), and R29 dates him "Antioch, 268-275". So 268 is the first year of a held range, and no held source contradicts it. `steps/card.md`: "Correct a statement only where a held source or the brief contradicts it." The old year stays.

- File: `antiochene-church-third-century.card.json`. Delete the line `  "people[1].year": 270,`
- File: `Card_Edits.md`, Entry fields. Delete the row that begins `` | `people[1].year` (Malchion) | 268 | 270 | ``

### 7. `entryFields`, the story's closing sentences (bars 1 and 6)

The card hand rewrote this sentence, so its text must be held. "How Antioch remembered him" joins all three pictures to Antioch. But the scholar is Jerome's (Bethlehem), the confessor is Eusebius's (Caesarea), and the prison eucharist is Philostorgius's (Photius's summary, line 136). Only Chrysostom preached at Antioch. "The most notorious heresy of the next century" is blame in the narrator's voice. "Arius's party" is what Arius's one word and Philostorgius hold (R73, R94).

- File: `antiochene-church-third-century.card.json`, `documentedStories[0].text, closing sentences`
- Old: `All three belong to how Antioch remembered him, and the awkward fact that the most notorious heresy of the next century traced itself to his pupils did not stop the church from keeping his feast.`
- New: `All three belong to how he was remembered, and the fact that Arius's party traced itself to his pupils did not stop the church from keeping his feast.`
- File: `Card_Edits.md`, Entry fields. Replace the row `` | `documentedStories[0].text`, last sentence | "... traced itself to his classroom ..." | "... traced itself to his pupils ..." | Do not say, "Lucian founded a school at Antioch"; R73, R94 | `` with:

```
| `documentedStories[0].text`, last sentence | "All three belong to how Antioch remembered him, and the awkward fact that the most notorious heresy of the next century traced itself to his classroom did not stop the church from keeping his feast." | "All three belong to how he was remembered, and the fact that Arius's party traced itself to his pupils did not stop the church from keeping his feast." | Do not say, "Lucian founded a school at Antioch"; R73, R94; only Chrysostom of the three witnesses preached at Antioch; the blame was the narrator's |
```

### 8. Entry field `floorNote` (bar 3; `standard/rigor.md`, A modern work is a tool)

"A live, unresolved question about where the doctrinal line falls" is a judgment about present scholarship that no old source makes. That is not a claim with no support found. The standard keeps it out of the card and the entry's short texts. It is the same kind of line Mark dropped from Scattered Households' `sourcing` on 2026-12-07.

- File: `antiochene-church-third-century.card.json`. After the `documentedStories[0].caveat` line, add `"floorNote": "The city's church itself is not in question.",` with the commas set so the object stays valid JSON.
- File: `Card_Edits.md`, Entry fields. Add the row:

```
| `floorNote` | "The city's church itself is not in question. But Paul of Samosata's own teaching is a live, unresolved question about where the doctrinal line falls." | "The city's church itself is not in question." | a modern judgment (`standard/rigor.md`); the old sources give Paul's words only as his opponents kept them (R49, R89 to R91) |
```

- File: `Card_Edits.md`, Not found. Delete the bullet that begins `` - `floorNote`: that Paul of Samosata's own teaching ``

### 9. Entry field `documentedStories[0].verification` (bar 22)

The card rewrote the story from the primary lines, and fix 7 mends its last unheld sentence. "Primary text not yet read" is now false. Each sentence stands on a line checked here: Eusebius IX.6 (npnf201 48018-48023), Jerome 77 (npnf203 40995-41001), Arius's letter (npnf203 6063-6064), Philostorgius (Walford, lines 134-138), and Chrysostom on Lucian, preached at his memorial (PG 50 15280, 15435-15445). The census's other value fits.

- File: `antiochene-church-third-century.card.json`. After the `floorNote` line added in fix 8, add `"documentedStories[0].verification": "checked directly against the primary text",`
- File: `Card_Edits.md`, Entry fields. Add the row:

```
| `documentedStories[0].verification` | "from reference summaries; primary text not yet read" | "checked directly against the primary text" | the story's sentences as edited: R59 to R61, R65 to R67, R73, R93, R94 |
```

- File: `Card_Edits.md`, Not found. Delete the bullet that begins `` - `documentedStories[0].verification`: ``

### 10. Entry field `documentedStories[0].modernWorks[0].note` (census rule: what a modern work covers, never what it argues)

"And its limits" states the book's argument.

- File: `antiochene-church-third-century.card.json`. After the line added in fix 9, add `"documentedStories[0].modernWorks[0].note": "On the ‘Lucianist’ connection."`. It is the object's last key, so it takes no comma.
- File: `Card_Edits.md`, Entry fields. Add the row:

```
| `documentedStories[0].modernWorks[0].note` (Williams) | "On the ‘Lucianist’ connection and its limits." | "On the ‘Lucianist’ connection." | `steps/card.md`, Census rules |
```

### 11. `Card_Edits.md`: two `modernWorks` notes changed and not listed (bar 30)

The card changed McGiffert's and Athanasius's notes, and the list does not give them. Both changes are held: the card cites The Martyrs of Palestine, McGiffert's note on ducenarius and History of the Arians 71, and it no longer uses the Gallienus reckoning. Also, the Not found bullet on "spent his life on the text of the Greek Bible" is stale, because the new first sentences of the story drop that claim.

- File: `Card_Edits.md`, Changes to the existing card. After the `modernWorks` row, add:

```
| `modernWorks`, McGiffert and Athanasius notes | McGiffert: "The English of Eusebius's Church History, with the translator's notes (the gloss on secretum, the reckoning of Gallienus's reign, Valesius on letters of communion)."; Athanasius: "Athanasius, On the Councils, in English." | McGiffert: "The English of Eusebius's Church History and Martyrs of Palestine, with the translator's notes (the gloss on secretum and ducenarius, and Valesius on letters of communion)."; Athanasius: "Athanasius, On the Councils and History of the Arians, in English." | the timeline cites The Martyrs of Palestine, the ducenarius note and History of the Arians 71; the Gallienus reckoning is no longer used |
```

- File: `Card_Edits.md`, Not found. Delete the bullet that begins `` - `documentedStories[0].text`: that Lucian "spent his life ``

### 12. American spelling in the brief, which becomes `longDescription` (census rule; `tools/check_spelling.py --enforce` at release)

The text is locked, and these are spelling only. The same fix went into the locked Syriac brief at its card check, and into Alexandria's and the Scattered Households'.

- `antiochene-church-third-century.part1.txt` and `antiochene-church-third-century.brief.txt`: `true to the Saviour's teaching` → `true to the Savior's teaching`
- `antiochene-church-third-century.part2.txt` and `antiochene-church-third-century.brief.txt`: `to win her favour.` → `to win her favor.`
- `antiochene-church-third-century.part3.txt` and `antiochene-church-third-century.brief.txt`: `bishops quarrelling over whether` → `bishops quarreling over whether`
- `antiochene-church-third-century.part4.txt` and `antiochene-church-third-century.brief.txt`: `as a great favour, to let` → `as a great favor, to let`

## Rulings on what the card hand flagged

- **`people[1].year`, 268 to 270.** Not held: fix 6. 268 stays.
- **The story's `verification`.** Stale: fix 9.
- **`voices[4]`, "took the city back from Palmyra in 272".** It stays, as `steps/card.md` sets for a claim with no support found. No research row holds it, and no held old source contradicts it. John Malalas, held at `cic/texts/john-malalas_chronographia-grc-lat_dindorf1831.txt` 21309-21334, has Aurelian come to Antioch and defeat Zenobia, who had wasted the East up to Antioch's borders. He gives no year and does not say she held the city. For Mark, below.
- **`floorNote`, "live, unresolved question".** This is a modern judgment, not an unsupported claim: fix 8.
- **The story's "spent his life on the text of the Greek Bible".** Already gone. The new first sentences replace it with Jerome's own words (R61). The Not found bullet is stale: fix 11.
- **`voices[0]`, "his enemies' minutes".** Held, and it stays. Eusebius says Malchion's discussion with Paul "was taken down by stenographers" and was still extant (npnf201 41977-41983, R28). The sixth-century fragments come from that record, quoted by Paul's opponents: Petrus Diaconus "of the record" (Bardy 16990-16995), Leontius "from the discussion with Malchion" (Bardy 16431-16437), and Justinian from the synod's record (Bardy 15769-15777). The Not found bullet is too cautious, but it changes nothing on the card.
- **"Named" against the Greek "would write to".** Not a finding. The brief's "named" is the research file's own right wording (Do not say, R51), and a listener takes away the same thing: the building went to the side Rome and Italy recognized. The card correctly follows the Greek (οἷς ἂν ... ἐπιστέλλοιεν, Schwartz 12119-12120; Rufinus "scriberent", 12194-12195), and `uncertain` item 6 sets the two prints side by side. The locked text stands.
- **"Adopted sisters" as the Antiochenes' own name.** Not a finding. The Greek says the women are called συνείσακτοι "as the Antiochenes call them" (Schwartz 11910-11911). The brief's quoted span renders their word into English, as a quote is rendered, and the card's note gives the Greek word and its sense. The locked text stands.
- **"Saviour".** Fixed, with three more British spellings the card hand did not list: fix 12.

## For Mark

1. **Malchion's tree year (`people[1].year`).** The held range for Malchion is 268 to 275 (Jerome: under Claudius and Aurelian). Eusebius puts the synod where he acts under Aurelian, so it falls in 270 or later. The field holds one year. Which one is a placing judgment beyond the sources. The card check keeps 268, since no source contradicts it. 270 would place him at the synod Eusebius dates.
2. **Aurelian's voice (`voices[4]`).** "Took the city back from Palmyra in 272" stays under the not-found rule. If you want only what the record holds, a wording would be "Aurelian - emperor from 270 to 275, who settled the dispute by ordering the church's house given to those to whom the bishops of Italy and Rome wrote". Aurelian's reign is Widely Accepted and is on the card. Whether to keep a Widely Accepted date of Roman history that no research row holds is your call.

## Notes (not blocking)

1. The story's `teaser`, unchanged, says "The scholar whose students would later start the Arian controversy". It comes close to the Do not say row "Lucian ... was Arius' teacher at Antioch". It names no place and no teaching, and Arius's own word "fellow-Lucianist" ties him to Lucian, so it is not a finding.
2. The story's closing "The scholar is documented; the confessor is attested; the prisoner-priest is devotion." is a pattern of three and a summing-up (bar 17). That bar is outside the card check's bars 1 to 9 for the card's own text.
3. `uncertain` item 8 says the English leaves "successor" open between office and teaching. The new `legacy` paragraph 3 follows the brief and the research ("had carried on Paul's teaching"). Both are true to the source: the English is literally open, and Alexander's line of teachers (Ebion, Artemas, Paul, Lucian) shows that he means teaching.
4. The census has no field for `connections`. The card carries them, as the montanism check found. That gap is in the engine.
