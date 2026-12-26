# don.quote.deo-laudes

Sentences read: 16 | supported+fair: 13 | stretch: 0 | unsupported: 0 | contradicted: 1 | false limit: 1 | rests on unvendored/editor: 1 | changed: 2 | held: 0

`text` checked: "DEO LAVDES" reads cleanly at no. 17368, cic/texts/cil8-supplementum-numidiae_cagnat-schmidt1894.txt, line 4566; no. 17732 is at lines 3864-3875 ("in pilis duabus ... Nunc asservantur Khenchelae ... DEO LAVDES (bis)", OCR garbled), with the editors' note at line 3874. No mismatch. `modern_rendering` "Praise to God." renders it faithfully.

## Changes

1. `modern_lens_note`. OLD: "And there is one more thing worth knowing about these two words specifically: they are the only surviving words of this communion that no opponent copied, edited or chose. Everything else comes through someone's hand. This was cut into stone." NEW: "And there is one more thing worth knowing about these two words: no opponent copied, edited or chose them. Much of what we said you hear only as our opponents quoted it. These words were cut into stone." Classes: false limit ("the only ... words of this communion that no opponent copied, edited or chose") and contradicted ("Everything else comes through someone's hand"): this world holds Donatist-authored texts that no opponent chose, such as the Passio Marculi (cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, line 874), the commemorative sermon for Donatus (lines 636-651) and the bishops' letter read into the 411 acts (pl11 lines 129600-129602). "surviving" was also record-talk. Readability of the field after the change: FK 7.7, FRE 67.4.
2. `use_note.status` reviewed to provisional. Body cut to its one citing sentence (FULL_ADD item 3).

## Checked and left as it is

- "No doctrine divides those phrases", the badge sentence attributed to the nineteenth-century editors (line 3874, "Uti Deo gratias ... catholicorum, ita Deo laudes signum ac tessera fuit Donatistarum"), "got people killed" (the martyr passions): fair.
- `use_note.means` and `not_for`: fair.

## Held claims

None.

## Confidence

None.

## Removed body (verbatim)

```
Verified directly in the vendored
`cil8-supplementum-numidiae_cagnat-schmidt1894.txt`: the acclamation is
present in the file at four numbers, and the volume's own provenance
header records the primary witness as no. 17732, "found on two pillars
near Bagai itself (now preserved at Khenchela) and reading 'DEO LAVDES'
twice," with the editors' identification of the phrase as the Donatist
counterpart to the Catholic Deo gratias. The other three are no. 20482
("DEO LAVDES SVPER AQVAS..."), no. 17368 ("DEO LAVDES") and no. 18669
("DEO LAVDES DICAMVS").

The two-word form is carried rather than the longer 18669 variant
because 17732 is the primary and best-located witness and because the
two-word form is what the other three attestations share.

The vendored CIL scan carries the worst OCR in this corpus for epigraphic
apparatus, and its own header says any specific reading "needs visual
cross-check against its own" facsimile. That caution applies to the
apparatus, not to this reading: DEO LAVDES is four short capitals twice
over, confirmed at three separate numbers in the file and independently
stated in the volume's own vendoring note.

Register `emic`, and uniquely so in this world: `don.term.deo-laudes`
names this as "the one clearly non-Augustine-mediated anchor in the whole
lexicon." Reciprocal relation declared on
`don.dw.two-churches-in-one-town`.
```

Kept in the body: "The other three are no. 20482 ("DEO LAVDES SVPER AQVAS..."), no. 17368 ("DEO LAVDES") and no. 18669 ("DEO LAVDES DICAMVS")."

## Not settled

- "They said Deo gratias, thanks to God." rests on the CIL editors' identification (line 3874), which the world accepts ("four inscriptions, one editorial identification"). No in-scope ancient text gives Deo gratias as the Catholic watchword; Augustine, Enarrationes in Psalmos 132.6, is vendored (cic/texts/augustine_enarrationes-in-psalmos-lat_migne-pl36-37.txt; npnf108_augustine-exposition-psalms.xml) but has no source record in this world: a possible new source record.
- Dates: "a fourth-century African town", "a dispute that ran for a century", `use_note.years`.
- `confidence.divergence_note` (not spoken) still says this is "The one witness in this world's whole corpus with no hostile hand between the reader and the words"; the same reasoning as change 1 applies. Left, since it is not a spoken field.

## Possible widening for the project lead

- Answer to Petilian II.65.146, npnf104 lines 17121-17128: Augustine names "the cry of 'Praises be to God,' proceeding from your armed men" (endnote: "Deo laudes armatorum vestrorum"). In scope; not added (it would be a new claim).

## Round 1 review fixes

- N6 / R-DL1 (applied in other words; MATTER 10 wins over the review's wording). MATTER 10 says the Deo laudes against Deo gratias contrast rests only on editors' notes and is not told; the review's wording would still tell it, attributed to the editors. So the contrast was taken out. Passages: CIL VIII editors' note, cic/texts/cil8-supplementum-numidiae_cagnat-schmidt1894.txt line 3874 ("Uti [Deo] gratias ... catholicorum, ita [Deo] laudes signum ac tessera fuit Donatistarum"); Optatus I.14, optatus_against-the-donatists.txt line 183 ("They all replied 'Thanks be to God,' and sat down").
  `modern_lens_note` OLD: "Two words, and almost nothing separates them in meaning from what the other church said. They said Deo gratias, thanks to God. We said Deo laudes, praise to God. No doctrine divides those phrases. What divided them was everything else: say one of them out loud in a fourth-century African town and you had just announced which of two rival churches you belonged to, in a dispute that ran for a century and got people killed. A modern reader should resist hearing it as a devotional preference or a liturgical style. It worked as a badge - the nineteenth-century editors of the inscription call it exactly that, the sign and token of the party. And there is one more thing worth knowing about these two words: no opponent copied, edited or chose them. Much of what we said you hear only as our opponents quoted it. These words were cut into stone."
  NEW: "Two words: Deo laudes, praise to God. A modern reader should resist hearing them as a devotional preference or a liturgical style. In a fourth-century African town, in a dispute that ran for a century and got people killed, they worked as a badge - the nineteenth-century editors of the inscription call them exactly that, the sign and token of the party. And there is one more thing worth knowing about these two words: no opponent copied, edited or chose them. Much of what we said you hear only as our opponents quoted it. These words were cut into stone." (FK 8.4, FRE 64.9.) The dates "fourth-century" and "a century" stay (dates rule).
- Part 2 cross-reference (use_note sets Deo gratias as the rival's word). `use_note.means`: OLD "Deo laudes, 'praise to God', was cut on two pillars near Bagai, our cry set against the rival's Deo gratias." NEW "Deo laudes, 'praise to God', our cry, was cut on two pillars near Bagai and on three further stones." (locus: CIL VIII 17732 with 20482, 17368 and 18669). `use_note.not_for[0]`: OLD "a claim that Deo laudes and the Catholic Deo gratias differed in doctrine" NEW "a claim that Deo laudes carried a doctrine of its own". `modern_rendering` ("Praise to God.") carries no Deo gratias and is unchanged.
- N4 (applied as worded). Body: OLD "The other three are no. 20482 (...)" NEW "Further witnesses: no. 20482 ("DEO LAVDES SVPER AQVAS..."), no. 17368 ("DEO LAVDES") and no. 18669 ("DEO LAVDES DICAMVS")." quote-verbatim and quote-locus report 0 findings after the change.
- Left for the lead: `confidence.divergence_note` ("The one witness ... with no hostile hand"), contradicted by the Passio Marculi (pl8 line 874) and others, and its "counterpart to the Catholic Deo gratias"; not a spoken field, and the pass did not edit it.
