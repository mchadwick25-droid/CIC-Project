# Final check: Alexandrian Catechetical / Christian-Platonist Tradition

**FIX**, seven changes: four to `alexandria-catechetical.card.json` and three to `Card_Edits.md`. With the card changes applied, the card placed on a copy of the census with the brief as `longDescription` passes `node tools/validate-census.mjs` with 0 errors.

## What holds

- Quotes (step 4): all six renderings match the brief word for word. Each printed wording stands at its file and lines (Instructor 18728-18729 and 26369-26372; Eusebius 32671-32673, 41085-41087 and 41368-41369; Philocalia 76). The Greek for the persecution quote stands at Schwartz 1216-1218, and the Greek for the Arsinoe quote at 10734-10735, with the line break joined as its note says.
- Second readings (step 5): Instructor I.1 minor, plague minor, Instructor III.11 minor, Philocalia same, Arsinoe same. These are confirmed. The persecution quote is changed to minor (fix 1). No quote changes meaning.
- Plan items (step 3): every item on the plan's "To the card" list and the handover's "Sent to the card" list is on the card, in `uncertain`, the timeline or the source notes.
- Timeline (step 6): the lines were tested at their cited lines, including the risky ones: Pantaenus and Jerome, Origen's eighteenth year, his martyred pupils, Potamiaena, Porphyry, Demetrius's letter (Schwartz 1937-1942, ὅτε: Demetrius wrote after the ordination), Pamphilus through Photius, Epiphanius, the History of the Patriarchs, the hearing before Aemilianus, Heraclas's rule, the plague, Coracion, Anatolius, Peter, Pierius, Didymus and Athanasius. All hold, apart from the order at the end (fix 2).
- Census rules (step 7): Bardy is in `modernWorks` with a line on what the book covers. The short description says the name is the tree's own. Spelling is American. The census was not edited.

## Fixes

### 1. Persecution quote: second reading (step 5)

The source checker renders the Greek as "No one at Alexandria was set to teach the faith". The brief has "no one left in Alexandria to teach the faith". ἀνακειμένου means someone assigned to the task, while "left" means someone still there. The sense holds, but the wording differs, so the reading is minor, not same.

File: `alexandria-catechetical.card.json`

Old:
```
      "lines": "32671-32673",
      "secondReading": "same",
```
New:
```
      "lines": "32671-32673",
      "secondReading": "minor",
```

### 2. Timeline: last period out of time order (bar 30)

The period "Much later" puts the tenth-century History of the Patriarchs before the council of 553. Its headline also leaves out the council line it carries. The fix puts the 553 line first and widens the headline.

File: `alexandria-catechetical.card.json`

Old:
```
      "headline": "A later Coptic history honors Dionysius and condemns Origen's books",
      "lines": [
        {
          "when": "date unknown",
          "text": "The History of the Patriarchs says Heraclas gave the direction of studies at Alexandria to Dionysius, and tells how Dionysius, a pagan philosopher, read Paul's letters and was baptized. It calls Origen's books full of lies.",
          "reference": "History of the Patriarchs of the Coptic Church of Alexandria, part 1, cic/texts/severus-al-muqaffa_history-patriarchs-coptic-church-v1_evetts1904.txt lines 10942-10943, 11706-11720, 11884-11892",
          "note": "A history compiled long afterward."
        },
        {
          "when": "in 553",
          "text": "At the Second Council of Constantinople, the eleventh anathema condemns anyone who does not condemn Arius, Eunomius, Macedonius, Apollinaris, Nestorius, Eutyches and Origen.",
          "reference": "Second Council of Constantinople, anathema XI, cic/texts/npnf214_seven-ecumenical-councils.xml lines 23853-23860",
          "note": "Whether Origen's name stood in the council's original text is argued in the volume's own notes."
        }
      ]
```
New:
```
      "headline": "A council names Origen among heretics, and a later Coptic history honors Dionysius and condemns Origen's books",
      "lines": [
        {
          "when": "in 553",
          "text": "At the Second Council of Constantinople, the eleventh anathema condemns anyone who does not condemn Arius, Eunomius, Macedonius, Apollinaris, Nestorius, Eutyches and Origen.",
          "reference": "Second Council of Constantinople, anathema XI, cic/texts/npnf214_seven-ecumenical-councils.xml lines 23853-23860",
          "note": "Whether Origen's name stood in the council's original text is argued in the volume's own notes."
        },
        {
          "when": "date unknown",
          "text": "The History of the Patriarchs says Heraclas gave the direction of studies at Alexandria to Dionysius, and tells how Dionysius, a pagan philosopher, read Paul's letters and was baptized. It calls Origen's books full of lies.",
          "reference": "History of the Patriarchs of the Coptic Church of Alexandria, part 1, cic/texts/severus-al-muqaffa_history-patriarchs-coptic-church-v1_evetts1904.txt lines 10942-10943, 11706-11720, 11884-11892",
          "note": "A history compiled long afterward."
        }
      ]
```

### 3. Told elsewhere: two handover pieces dropped without listing (bar 30)

The handover's Told elsewhere list has "Leonides, Origen's father, beheaded" (R58, home `origen`). The card leaves that row out. The handover's later-works row names Porphyry, and the card drops him. `Card_Edits.md` lists neither change. Only the four rows whose home is the card may move to the timeline.

File: `alexandria-catechetical.card.json`

Old:
```
      "piece": "Origen's own life: his father's teaching, his strict living, the books he sold, his note-takers, his Hebrew, his boyhood longing for martyrdom, the act of his youth",
      "id": "origen",
      "name": "Origen"
    },
```
New:
```
      "piece": "Origen's own life: his father's teaching, his strict living, the books he sold, his note-takers, his Hebrew, his boyhood longing for martyrdom, the act of his youth",
      "id": "origen",
      "name": "Origen"
    },
    {
      "piece": "Leonides, Origen's father, beheaded",
      "id": "origen",
      "name": "Origen"
    },
```

Old:
```
"piece": "Origen's later works and critics: Celsus and Origen's answer,
```
New:
```
"piece": "Origen's later works and critics: Porphyry, Celsus and Origen's answer,
```

### 4. Legacy: a Do-not-say wording and a modern judgment (bar 9, bar 3)

"The school ran on" tells, in the card's own voice, a standing school that ran from head to head. The research file's Do not say list bars that (R2, R5, R12, R24). The Achillas quote that follows stays in Eusebius's words. "Whether the tradition also fed Egypt's monks is still argued" is a modern judgment. Research.md, under Not for the brief, sets aside the desert-monasticism link as resting on a modern work. The Life of Antony sentence after it has no row and exists only to serve that argument. The card writer removed "modern scholars now question" and "historians dispute" on the same ground, so this paragraph goes as well.

File: `alexandria-catechetical.card.json`

Old:
```
The school ran on. In Eusebius's own day,
```
New:
```
In Eusebius's own day,
```

Old:
```
\n\nWhether the tradition also fed Egypt's monks is still argued. In his Life of Antony, Athanasius of Alexandria shows the monk as a boy raised at home by Christian parents, a boy who would not be taught to read.\n\nThe church
```
New:
```
\n\nThe church
```

### 5. Card_Edits: legacy and toldElsewhere rows, to match fixes 3 and 4 (bar 30)

File: `Card_Edits.md`

Old:
```
| legacy | Five paragraphs. | Unchanged. | See Not found. |
```
New:
```
| legacy | Five paragraphs. | Four paragraphs. "The school ran on." is dropped, and so is the paragraph on Egypt's monks and the Life of Antony. The rest is unchanged. | "The school ran on" tells a standing school as fact (Do not say; R2, R5, R12, R24). "Still argued" is a modern judgment (Research.md, Not for the brief). For the rest, see Not found. |
```

Old:
```
under Connections: twenty pieces,
```
New:
```
under Connections: twenty-one pieces, Leonides and Porphyry among them,
```

### 6. Card_Edits: one uncertain item changed without listing (bar 30)

The old third item, "The three days.", now reads "The three days at Arsinoe." and adds "including that Coracion gave up the teaching." `Card_Edits.md` says only the first old item was widened.

File: `Card_Edits.md`

Old:
```
The three old ones are kept, the first widened with Eusebius's informants.
```
New:
```
The three old ones are kept, the first widened with Eusebius's informants, the third named for Arsinoe and widened with Coracion (R76).
```

### 7. Card_Edits: Not found list misses claims the card keeps (card.md: "listed as not found")

Two voices claims have no row: Clement "wrote for educated Greeks" and "Jerome studied under" Didymus. The card writer dropped the same "educated Greek readers" claim from the Stromata note because it has no row. The legacy bullet also needs to match fix 4.

File: `Card_Edits.md`

Old:
```
- `voices`: Origen as "the first Christian to attempt a systematic account of the faith"; Didymus's books found near Tura in 1941 and untranslated into English.
```
New:
```
- `voices`: Origen as "the first Christian to attempt a systematic account of the faith"; Clement as writing for educated Greeks; Jerome as Didymus's student; Didymus's books found near Tura in 1941 and untranslated into English.
```

Old:
```
- `legacy`: all five paragraphs (how the East and West read Scripture; Basil, Gregory, Ambrose and Jerome reading Origen; Origen's work on the original languages; the Life of Antony; the later Coptic memory).
```
New:
```
- `legacy`: the four paragraphs left (how the East and West read Scripture; Basil, Gregory, Ambrose and Jerome reading Origen; Origen's work on the original languages; the later Coptic memory).
```

## Notes, not blocking

1. Timeline line [71] says such a death "fell short of martyrdom in nothing". Dionysius says it "seemed to lack nothing of martyrdom" (δοκεῖν). The line is in his voice, so it does not block, but "seemed" could be restored.
2. Bardy's year stays off, as the card writer left it. No held file gives 1932, and `modernWorks` asks only for a line on what the work covers.
3. The Dionysius voice frames the plague quote with "while an epidemic emptied the city", which no row holds word for word. It is unchanged from the old card, and Dionysius's own words follow it.
