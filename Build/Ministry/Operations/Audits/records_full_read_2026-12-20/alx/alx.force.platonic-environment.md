Sentences read: 11 | supported+fair: 5 | stretch: 3 | unsupported: 2 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 6 | held: 2

# alx.force.platonic-environment

## Changes

1. Field `description`, paragraph 1, sentence 1.
   OLD: "When our teaching began, the serious philosophy around it was Middle Platonism."
   NEW: "When our teaching began, Plato was much read in the philosophy around it."
   Class: stretch (ranking "the serious philosophy", and a later scholars' category no vendored text uses).
   Passage: Eusebius, Church History VI.19.8 (Porphyry quoted; div "Circumstances Related of Origen."), cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, line 35050: "For he was continually studying Plato, and he busied himself with the writings of Numenius and Cronius". Origen, Contra Celsum VII.42, cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml, line 59333: "Celsus next refers us to Plato as to a more effective teacher of theological truth".

2. Field `description`, paragraph 1, sentence 2.
   OLD: "Its voices were Numenius, Albinus, and Ammonius Saccas, the shared Alexandrian teacher."
   NEW: "As Porphyry tells it, Origen was always studying Plato and the writings of Numenius. He was a hearer of Ammonius, a teacher of philosophy."
   Class: unsupported specifics (Albinus the Platonist appears in no vendored ancient text; "Saccas" and Ammonius as teacher "shared" with Plotinus appear only in the npnf201 editor's note at lines 34999-35013; "Alexandrian" is not in Porphyry's words).
   Passages: Eusebius VI.19.6 and 8, npnf201 lines 34990-34994 ("this man, having been a hearer of Ammonius, who had attained the greatest proficiency in philosophy of any in our day") and line 35050 as above.

3. Field `description`, paragraph 1, sentence 3.
   OLD: "It gave an account of the soul's graduated ascent."
   NEW: "Celsus held up Plato's way. Wise men seek the Maker by careful steps, he said, though he cannot be made known to all."
   Class: stretch (general account with no passage; rewritten to the Platonist voice the vendored text gives).
   Passage: Contra Celsum VII.42 (Book VII, div "Chapter XLII"), anf04 lines 59335-59347: "It is a hard matter to find out the Maker and Father of this universe; and after having found Him, it is impossible to make Him known to all" ... "they endeavour either by synthesis ... or by analysis ... or finally by analogy".

4. Field `description`, paragraph 2.
   OLD: "The same current grew into Plotinian Neoplatonism. That became the school's ongoing rival."
   NEW: "Later tellers speak of teachers who explained Plato and Plotinus together. Porphyry met Origen when he was young, and he later wrote books against us."
   Class: first sentence stretch (development story; "Neoplatonism" a later scholars' name); second sentence unsupported (no vendored text calls this current the school's rival). Rewritten to the milder form the texts carry.
   Passages: Socrates, Church History VII.15 (div "Of Hypatia the Female Philosopher."), cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 19550-19551: "Having succeeded to the school of Plato and Plotinus, she explained the principles of philosophy to her auditors"; II.35, line 8376: "who expound the writings of Plato and Plotinus". Eusebius VI.19.2 and 5, npnf201 lines 34959-34960 ("Porphyry, who lived in Sicily in our own times and wrote books against us") and line 34985 ("a man whom I met when I was young").

5. Field `manifestations`, second line.
   OLD: "Origen and Ammonius Saccas in the same city's schools (Porphyry's notice, via HE VI.19)"
   NEW: "Origen a hearer of Ammonius in philosophy (Porphyry's notice, via HE VI.19)"
   Class: unsupported specifics ("Saccas" editor only; "the same city's schools" not in Porphyry's words).
   Passage: Eusebius VI.19.6 as above.

Sources: three loci added (Eusebius VI.19.2-8; Contra Celsum VII.42; Socrates II.35 and VII.15).

## Checked and left as it is

- "The school formed itself alongside that account and against it.": Stromata I.5 (philosophy a schoolmaster to Christ, anf02 lines 27890-27894) and Contra Celsum VII.42 (Plato's words "noble and admirable", yet the Word made flesh reveals to all). Fair.
- "Here were others who took the soul's ascent with full seriousness. They were close enough to be fellow-seekers. Yet their ascent had no Word made flesh at its end.": Contra Celsum VII.42, anf04 lines 59355-59360: "These words of Plato are noble and admirable; but see if Scripture does not give us an example of a regard for mankind still greater in God the Word, who was 'in the beginning with God,' and 'who was made flesh'"; Contra Celsum VI.68 (lines 57151-57166, the Word made flesh leading souls upward). Fair.
- Manifestation 1, philosophy as preparation (Stromata I.5, anf02 lines 27880-27894): supported.

## Held claims

- "Albinus" as a voice of the philosophy around the school. Searched all thirteen vendored files named by records/alx/source/*.md for "Albinus": only the Roman procurator (npnf201), and unrelated hits elsewhere. Needed: a vendored text naming the Platonist Albinus.
- "That became the school's ongoing rival." Searched all vendored files for "Plotinus", "Porphyry", "Neoplaton": no ancient text calls this current the school's rival; the milder form (Porphyry wrote books against us) was kept.

## Confidence

None.

## Removed body (verbatim)

```
Cell 1A. The chronological correction from the prior build's review is
preserved: Middle Platonism is the INITIATING substrate; Plotinian
Neoplatonism is the maturation that becomes the ONGOING challenge.
```

## Not settled

- `name` reads "The Middle Platonist Philosophical Environment"; "Middle Platonist" is a later scholars' category. Name may not be changed.
- The relation precondition-for alx.force.neoplatonic-challenge stays (relations out of scope); the description no longer itself calls Neoplatonism the school's rival.

## Round 1 review fixes

Review: alx_full_read_review_round1_part2_2026-12-20.md.

- Finding 7 (non-blocking), `description`, paragraph 2. Applied as worded (first clause). OLD: "Porphyry met Origen when he was young, and he later wrote books against us." NEW: "Porphyry met Origen when Porphyry was young, and he later wrote books against us." Passage: Eusebius VI.19.5, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 34984-34985: "a man whom I met when I was young".
- Rulings on "Middle Platonist" in `name` and the relation to neoplatonic-challenge: for the lead; not acted on.
- Body: already empty.
