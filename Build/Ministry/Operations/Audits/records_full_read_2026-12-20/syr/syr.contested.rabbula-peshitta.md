# syr.contested.rabbula-peshitta — full read, 2026-12-20

Sentences read: 7 | supported+fair: 3 | stretch: 1 | unsupported: 0 | contradicted: 1 | false limit: 1 | rests on unvendored/editor: 2 | changed: 4 | held: 2

Vendored files searched: anf09 (Hogg's introduction to the Arabic Diatessaron), npnf213 (Gwynn's introduction), npnf201, npnf203, npnf202, addai, anf08, ephraim prose refutations, Hallock, chronicle of Edessa, Bar Hebraeus vol. 3, synodicon orientale, Odes, Lausiac History (terms: Rabbul, Peshit, Peschit, Peshito). The only vendored mention of Rabbula's act is Hogg's quotation, anf09 lines 1914-1920.

## Changes
1. `held_against[0]`. OLD: "Arthur Voobus argued the Peshitta's own composition predates Rabbula's episcopate, which would make him a promoter rather than the originator of the shift". NEW: Gwynn finds that Aphrahat already follows the Peshitto in the Old Testament, that his New Testament canon is apparently that of the Peshitto, and that he cites the separate Gospels as well as the Diatessaron; Hogg writes that the Peshitta came into more and more exclusive use from the fourth century onwards; "On that reading Rabbula promoted a shift already under way rather than originating it." Class: rests on unvendored text (Vööbus has no source record or vendored text); the milder form stands on vendored editors. Passages: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 13650-13654 ("He follows the Peshitto rather than the Greek ... His New Testament Canon is apparently that of the Peshitto") and 13666-13670 ("he seems sometimes to follow the Diatessaron ... Sometimes, however, his references seem to be to the separate Gospels as commonly read"); cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml, lines 1943-1945 ("the great Syriac Bible which from the fourth century onwards became more and more exclusively used—the Peshitta").
2. `held_against[1]`. OLD: "the traditional attribution is exactly that - traditional - and the transition's mechanics across the Syriac churches are not documented in contemporary sources". NEW: what the texts give of Rabbula's own act is his canon as Hogg quotes it (presbyters and deacons to provide and read a copy of the Distinct Gospel in all the churches); it does not name the Peshitta; how the change ran across the Syriac churches is not set out beyond the efforts of Rabbula and Theodoret. Class: false limit (a contemporary text, Rabbula's own canon, does speak to the act, and Theodoret's account of his own diocese is reported) and unsupported ("the traditional attribution" is not set out in any vendored file). Passage: anf09, lines 1914-1923 ("A few years earlier Rabbula, Bishop of Edessa (d. 435), had said: ... 'Let the presbyters and deacons give heed that in all the churches there be provided and read a copy of the Distinct Gospel' ... Theodoret (loc. cit.) found more than two hundred copies of the work 'held in respect in the churches'").
3. `concedes`. OLD: "... the harmony's two-century normative run ends in the early fifth century, at or just past this world's own boundary, and Rabbula's episcopate is when the shift becomes visible. Only the personal causal claim is contested." NEW: "... two-century normative run gives way in the early fifth century ... It was not quick or complete: Theodoret, after Rabbula, still found more than two hundred copies held in respect in the churches, and Hogg judges that the harmony could not be suppressed. Only the personal causal claim is contested." Class: contradicted as worded ("ends"): Hogg, anf09 lines 1931-1933 ("that in time it fell under the condemnation of some at least of the church leaders, who made violent efforts to suppress it; that it could not be suppressed"), and Gwynn, npnf213 line 13668 ("circulated largely in the East until far on in the following century"). The span "two-century" was kept (dates stay).
4. `sources`: new entries syr.source.diatessaron-arabic-harmony (lines 1910-1945) and syr.source.aphrahat-select-demonstrations (lines 13645-13676). `use_note.status` reviewed to provisional.

## Checked and left as it is
- `claim`: the contested claim itself.
- `use_note.means` "Bishop Rabbula is said to have put the four gospels in place of the one made from them, but he may have spread the Peshitta, not made it": fair on the passages above.
- `use_note.not_for`: guard lines; none forces a false statement.

## Held claims
- "Arthur Voobus argued the Peshitta's own composition predates Rabbula's episcopate". Needs a vendored text of Vööbus or a source record carrying his argument.
- "the traditional attribution is exactly that - traditional". No vendored file sets out a tradition that Rabbula made the Peshitta.
Files searched before holding: as listed at the top.

## Confidence
None changed.

## Removed body (verbatim)
```
Rabbula's role is Contested, not settled. canon_cells is deliberately
empty: this claim concerns what happens after this world's own horizon
closes - no participant-facing canon question is grounded by it (the
in-window scriptural culture is served by the term and gravity
records). Leaving it cell-less is correct, not a gap.
```

## Not settled
- Dates: `concedes` "two-century normative run" and "early fifth century" rest on the standard chronology and Hogg's "d. 435"; left as they are.
- The etic fields remain above grade 10, as before.

## Round 1 review fixes

Finding 1 (blocking), `held_against[0]`: applied in other words.
- OLD: "Gwynn, introducing Aphrahat, finds that Aphrahat already follows the Peshitto in the Old Testament, that his New Testament canon is apparently that of the Peshitto, and that he cites the separate Gospels as well as the Diatessaron."
- NEW: "Gwynn, introducing Aphrahat, finds that Aphrahat follows the Peshitto rather than the Greek in the Old Testament, though not seldom he departs from both, and that his list of New Testament books is apparently that of the Peshitto. In the Gospels he sometimes follows the Diatessaron and sometimes the separate Gospels, and Gwynn says it cannot be claimed that he always or even usually follows the Peshitto text."
- The Hogg sentence and the closing sentence ("On that reading Rabbula promoted a shift already under way rather than originating it.") are unchanged.
- Passage: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, Gwynn's introduction, lines 13650-13651 ("He follows the Peshitto rather than the Greek, but not seldom departs from both"), 13653-13654 ("His New Testament Canon is apparently that of the Peshitto"), 13665-13671 ("he seems sometimes to follow the Diatessaron ... Sometimes, however, his references seem to be to the separate Gospels as commonly read. It cannot be claimed for the Peshitto that he always or even usually follows its text").
- Why other words: the reviewer's "he does not usually follow the Peshitto text" is a little stronger than Gwynn's "It cannot be claimed ... that he always or even usually follows its text"; Gwynn's own measure is kept. The canon point is kept but named as a list of books, so it no longer reads as the Gospel text.
- Locus of syr.source.aphrahat-select-demonstrations updated to carry "not seldom departs from both" and "cannot be claimed that he always or even usually follows the Peshitto text".
