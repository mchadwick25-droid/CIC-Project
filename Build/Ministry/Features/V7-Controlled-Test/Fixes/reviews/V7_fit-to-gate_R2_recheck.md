# V7 fit-to-gate pass: round 2 targeted recheck

Reviewer: Opus. Date: 2026-12-16. Scope: the seven findings in `V7_fit-to-gate_verification.md` and the builder's fixes to them, nothing else.

Cycle reset: the fit-to-gate pass is significant new material after R3 cleared (Library Decision Log ruling, 2026-09-29); the verification file is round 1 of this cycle, this is round 2.

Checks run:

- Each card's reading card was read whole in the working tree. Word counts used the gate's own counter (`engine/m1/gates.py` `reading_card_texts` / `_WORD`).
- On the six changed cards, the `sources` map and the historians_conclude `confidence` match HEAD (checked by script).
- `PYTHONPATH=. python3 -m engine.m10.cli records alx`: PASS.

## Per-finding verdicts

### 1. alx.quote.clement-bee: PASS (117 words)

historians_conclude now reads "Eusebius says Clement names Pantaenus as his teacher elsewhere and, 'it seems to me', means him here; the editor says 'Most likely Pantænus'." This is the reviewer's wording exactly. The grammar is sound, and "here" is restored.

### 2. alx.story.leonides-martyrdom: PASS (120 words)

whose_view now limits the claim to "the household details". historians_conclude reads "201-202", which matches McGiffert's note in npnf201 (line 32457-32458: "the tenth year of Severus (201–202 a.d.)"). Both are the reviewer's wording.

### 3. alx.story.potamiaena: PASS (116 words)

historians_conclude reads "Palladius tells her story differently, and the editor says he cannot judge which details are true." The editor's doubt is tied to Palladius again. This matches McGiffert (npnf201 32942-32943: "We cannot judge as to the exact truth of this and other details related by Palladius").

### 4. alx.quote.clement-schoolmaster: PASS (120 words)

- (a) historians_conclude reads "Clement, the editor says, uses 'justified' loosely, knowing no justification apart from Christ's merits." With "the editor says" set off as a parenthetical, Clement is the grammatical subject. So "knowing…" attaches to Clement. This matches Elucidation VI (anf02 31727-31730): "he has no idea of any justification apart from the merits of Christ: but he uses the term loosely". Both of the editor's claims are kept: the loose use, and that Clement knows no justification apart from Christ's merits. The attribution to the editor is kept too. No claim is lost or changed.
- (b) open: "nearby" is restored. "Justified by philosophy" is at the end of I.4 (anf02 27870-27873), not in the quoted I.5 passage, so "nearby" is accurate.
- (c) source_says: "and 'Perchance' also directly" is restored. This matches anf02 27889-27890 ("of others by consequence, as philosophy. Perchance, too, philosophy was given to the Greeks directly").
- (d) reads_differently_today: "and kept him in line" is restored, word for word.
- setting: "Stromateis I, chapter 'Philosophy the Handmaid of Theology'." The chapter title matches anf02 (Chapter V, "Philosophy the Handmaid of Theology"). Dropping "the" makes the line a terse label, but it is still grammatical and accurate.

### 5. alx.quote.a-doctrine-they-would-not-have-taught: PASS (120 words)

source_says ends "did not invent the rising". The referent is restored, in the reviewer's wording.

### 6. alx.quote.demetrius-accused-him-bitterly: PASS, no change (119 words)

Round 1 said this fix was not required. No claim was lost, so the card stands as it is.

### 7. alx.quote.no-sun-no-moon-no-sky: PASS (119 words)

reads_differently_today reads "he does not call it false, but written to be read on several levels". This is the reviewer's wording, and the grammar is sound.

## Not rechecked

Round 1's "Outside this pass's log" note (the two `shelf_row` fields and the two engine test count changes) is a logging matter. It is not about reading-card wording, and this targeted recheck did not assess it.

Verdict: PASS
