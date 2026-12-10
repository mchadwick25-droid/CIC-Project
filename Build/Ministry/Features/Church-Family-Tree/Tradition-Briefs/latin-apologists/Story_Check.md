# Story check: The Morning the Church at Nicomedia Came Down (rewritten)

Checked: the new object under "documentedStories: The Morning the Church at Nicomedia Came Down (rewritten)" in `Census_Entry_Edits.md`, against `Engine/steps/card-check.md` items 1, 6 and 7, `Engine/Bar.md` bars 1 to 9, `Engine/standard/`, `Engine/kinds/story.md`, `Research.md` (R102, R107, R110, R111, R112, R118, R119, R154, S12, S17, Dates, Words to explain, Do not say), and the vendored files at the cited lines.

## Verdict: FIX (one finding)

### FIX 1. Bar 8, a quote not in the research file

The text's one quotation, "These are the triumphs of Goths and Sarmatians.", is verbatim at `cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10174, but no row of `Research.md` carries it. R111 quotes 10174 only for the edict, "A certain person tore down this edict, and cut it in pieces" and "he was not only tortured, but burnt alive". `standard/rigor.md`, Quotes: "Use only the research file's quotes."

- File: `Census_Entry_Edits.md`, the `text` field of the JSON object (line 34), the same sentence in the "Old and new" table (line 91, new value) and in "Each sentence and its source" (line 129, sentence 17).
- Old text: `A man tore the edict down and cut it in pieces, saying in scorn, "These are the triumphs of Goths and Sarmatians."` (in the JSON, the marks are `\"`)
- New text: `A man tore the edict down and cut it in pieces, saying in scorn that these were the triumphs of Goths and Sarmatians.`
- Source line: `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10174: "saying in scorn, “These are the triumphs of Goths and Sarmatians.”"
- Also on line 104 ("Why each change", Form), the sentence "The one quotation in the text is the book's own words, verbatim at ... 10174." no longer holds; it becomes: "The text holds no quotation; the man's scorn is reported in the book's own words without marks, at `anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10174."

The other way to clear it is to add the line to R111's quotes in `Research.md` with a rendering, and keep the marks. That is a research change, not a card change, so the text edit above is the one given.

## Item 1: each sentence held by its cited line

All 22 sentences were read against their lines. Each is held; nothing is added.

- 1-3, 6-10: anf07 10152 and 10161, the feast, the dawn, the prefect and officers, the forced gates, the search, the Scriptures burned, the plunder, the rising ground, the watchtower dispute, Diocletian's fear of fire, the guards and the leveling. 303 is Widely Accepted (Research, Dates). Bithynia: anf07 4487 and S11. The gloss on Terminus is Research, Words to explain.
- 4-5: anf07 9960-9975 (title, "Addressed to Donatus", no author named), 9981 ("my best beloved Donatus", among "the rest of our brethren"), 9981 "tranquillity having been re-established", 10152 "to terminate, as it were, the Christian religion".
- 7: "who ruled under him as Caesar" stands on 10141 ("against Cæsar and Apollo", after "the will of Galerius").
- 11-12: anf07 4487 (R102). "God's church" is R102's own rendering of "the temple of God".
- 13-18, 21-22: anf07 10174, clause by clause. The judgment ("improper, though done with high spirit") and the praise ("admirable patience") are both given as the book's, not the narrator's (bar 6 holds).
- 19-20: npnf201 43830-43838 ("not obscure but very highly honored with distinguished temporal dignities") and 43857-43858 ("two of the sovereigns were in the same city"). "Who wrote in the same years" is held by Research S17 ("Book VIII in the years of the persecution"; "a writer of the same years") and 43431-43433.
- Caveat: Jerome's "one book On persecution" is R119; neither the book (10174, "A certain person") nor Eusebius (43830, "a certain man") names the man. Held.
- Sources: each `quote` is verbatim at its file and lines (10174; 9981; 4487; 43836-43837).

## Item 7: tier and verification

- Tier 1 holds per `kinds/story.md` and the Story Repository template. The scene rests on a book written in the same years and rated Documented for what it says (R110, R111), and the happening is confirmed in named authors of the time: Eusebius, Church History VIII.5, and Lactantius, Divine Institutes V.2. It is no collection (tier 2), no hagiographic or attributed tradition (tier 3), no reconstruction (tier 4). The book's lack of a named author is said aloud in the text and caveat.
- "checked against the primary text in translation" is right: the Library holds the book and Eusebius in English only, and the label is one of the three `tools/validate-census.mjs` allows for a story.

## Census rules (`steps/card.md`)

- No curly quotes, no en or em dashes, no non-ASCII characters in the object (searched).
- No audit file, review or ruling named in the object.
- American spelling: honor, honors, leveled, plundered.
- The one modern work, Barnes, sits in `modernWorks` with a line on what it covers.

## Item 4: whose book, and Do not say

Nothing says or implies that Lactantius wrote On the Deaths of the Persecutors. The text calls it "a book" that "does not name its author", and Lactantius appears only for what his Divine Institutes V.2 says. No other Do not say row is touched.

## Reading level and tells

The record's figures (443 words, 22 sentences, mean 20.1 words, grade 8.3, reading ease 71.5) sit inside grade 8 to 10 and ease 60; not re-run here. Five sentences pass 25 words, each one chain of events. Each sentence carries at most one gloss. No tells found: no moral, callback, dash, "not X but Y" or stock phrasing; the lists of three are the source's own.

## Notes, not blocking

1. Sentences 4-5 step out of the scene to name the book, and 11-12 step out again for Lactantius. Both are needed for the Do not say row and for the tradition's own person, but a reader feels the scene pause twice.
2. Sentence 5 tells why the feast was chosen after the morning has begun; the book gives it first. Moving the clause earlier is a preference, not a fault.
3. The second source item's `quote` ("tranquillity having been re-established throughout the Roman empire") is a citation, not a quote heard in the story, and is verbatim; it is not in a Research row, which is noted only.
