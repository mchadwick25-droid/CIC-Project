# lpc.story.the-death-of-cyprian: full read

Sentences read: 152 | supported+fair: 147 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 4 | changed: 5 | held: 2

Passages: Pontius, Life and Passion of Cyprian 15-19, cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 28161-28303; Acta Proconsularia, cic/texts/knopf_ausgewaehlte-maertyrerakten-lat-grc-deu_krueger1929.txt, lines 4860-4958.

## Changes
1. The year 258 removed from `text` ("executed on 14 September 258" to "executed on 14 September"), `telling` and `telling_long` ("put to death on 14 September, in the year 258, and two texts" to "put to death on 14 September, and two texts"), and the first `events` line and its `rests_on` ("Cyprian was executed on 14 September 258." to "Cyprian was executed on 14 September."). Class: rests on editor. The year is only in the ANF editor's notice (anf05 lines 27525-27526: "which he held until his martyrdom (a.d. 258)"). The Acta gives the day and the emperors but no year: Knopf lines 4955-4956: "Passus est autem beatissimus Cyprianus martyr die octaua decima kalendarum Octobrium sub Valeriano et Gallieno imperatoribus"; also line 4882 "octaua decima kalendarum Octobrium mane". Pontius gives no date. The day, 14 September, stays.
2. `text`. OLD: "On the sentence the two texts are not independent witnesses." NEW: sentence removed. Class: stretch (a claim about how the texts depend on each other that neither text makes; shared wording could come from a common court sentence as well as from copying). The sentence before it, "The Acta gives the sentence in nearly the same words", stands: compare Pontius 17, anf05 lines 28231-28237 ("standard-bearer of the sect, and an enemy of the gods, and one who was to be an example to his people; and that with his blood discipline would begin to be established") with Acta IV, Knopf lines 4903-4909 ("inimicum te diis Romanis ... signifer deprehensus, eris ipse documento his ... sanguine tuo sancietur disciplina").
Also: `use_note.status` reviewed to provisional.

## Checked and left as it is
- Officer with soldiers at his gardens, hearing put off to the morrow, one night in the officer's house, "we, his associates and friends, were as usual in his company", the whole people kept watch before the door: Pontius 15, lines 28163-28186.
- The whole people of the brethren came; Cyprian had the girls guarded, since all stayed in the street before the door: Acta I.6, Knopf lines 4877-4881.
- Bright day, walled in by a mingled multitude: Pontius 16, lines 28200-28208. Crowd at Sextus's place by the proconsul's order: Acta II.1, lines 4882-4884.
- Sweat, the officer who had formerly been a Christian offering dry clothes, the reply about remedies for what will be gone today, asked his name: Pontius 16, lines 28213-28230.
- "Tu es Thascius Cyprianus? ... Ego sum", emperors' order to perform the rites, "Non facio", "Consule tibi", "in re tam iusta nulla est consultatio": Acta III, lines 4888-4899.
- Conference with the council, the tablet, "Thascium Cyprianum gladio animadverti placet", "Deo gratias": Acta IV, lines 4901-4911; Pontius 17, line 28231 ("the judge reads from his tablet").
- "Et nos cum ipso decollemur", uproar, crowd followed; field of Sextus, cloak, knelt, prayer, tunic to the deacons, linen garment, spiculator, twenty-five gold pieces, linen cloths and hand-cloths; eyes covered with his own hand, the two Julianus tied the cloths: Acta V.1-5, lines 4913-4927.
- Burial: body laid nearby for the pagans' curiosity, taken by night with candles and torches to the grounds of the procurator Macrobius Candidianus on the Mappalian road by the pools: Acta V.6, lines 4927-4952.
- Level ground, trees, people in the branches, Zacchaeus, bound his eyes with his own hands, hurried the executioner, trembling fingers, the centurion's hand strengthened from above; "O blessed people of the Church ... in outspoken words, suffered"; the wish that the whole congregation might suffer at once: Pontius 18, lines 28254-28272.
- `modern_contrast` "executed under Valerian and Gallienus on 14 September": Acta VI, Knopf lines 4955-4956.
- `absent_detail` "no spectator left an account of his own": Pontius 19 (lines 28294-28303) gives his own joy and grief but never says he stood at the field; the Acta's compiler is unnamed. Left as it is.

## Held claims
- The year 258 of Cyprian's death. Needed: a dated passage in a text of the period (for example a consular date in the Acta); the vendored Acta gives only the day and the emperors.
- That the Acta and Pontius "are not independent witnesses" on the sentence. Needed: a vendored passage arguing the dependence, voiced as such and not as the community's own knowledge.

## Confidence
None.

## Removed body (verbatim)
```
Derived from Story-Chunks/lpcstory006_the-death-of-cyprian.md, recast into first-person register. Quotations from Pontius are in cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 28160-28303, and the English renderings of the Acta are this build's own.
```

## Not settled
- `use_note.years` (258 to 258) rests on the editor date held above; it is a code-like field and was not changed.

## Round 1 review fixes

Dates 15-19 restored as at ff184f9a; the pass's removal of "On the sentence the two texts are not independent witnesses" kept (reviewer agrees).
15. `text`: "executed on 14 September" -> "executed on 14 September 258".
16. `telling`: "put to death on 14 September, and two texts" -> "put to death on 14 September, in the year 258, and two texts".
17. `telling_long`: the same as 16.
18. `events[0].line`: "Cyprian was executed on 14 September." -> "Cyprian was executed on 14 September 258."
19. `events[0].rests_on`: "executed on 14 September" -> "executed on 14 September 258".
Ruling 10 (`use_note.years` 258): left for the project lead.
