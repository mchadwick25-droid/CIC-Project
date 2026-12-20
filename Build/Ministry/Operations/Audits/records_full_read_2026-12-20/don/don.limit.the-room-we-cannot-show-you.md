# don.limit.the-room-we-cannot-show-you

Sentences read: 27 | supported+fair: 26 | stretch: 0 | unsupported: 0 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 1 | held: 0

## Changes
1. `statement`. OLD: "What they have is our enemies' books, one court transcript, three martyr texts, one book on reading scripture, and the emperor's law." NEW: "What they have is our enemies' books, a few court records, three martyr texts, one book on reading scripture, and the emperor's law." Class: contradicted (count). The world's texts hold more than one court record: the hearing that cleared Felix of Aptungi (Optatus, Appendix I, cic/texts/optatus_against-the-donatists.txt, line 5468, "ACTA PURGATIONIS FELICIS EPISCOPI AUTUMNITANI"), the proceedings before Zenophilus (same file, lines 5943-5946, "THE PROCEEDINGS BEFORE ZENOPHILUS ... after Victor the Grammarian had been brought in and sworn"), and the acts of the 411 conference (cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt).
2. `sources`: new entry `don.source.optatus-appendix-of-documents` (vendored, not on the no-new-cite list; license public-domain copied from the existing entries for that source), locus lines 5468 and 5943-5946.
3. `use_note.status`: reviewed to provisional.

## Checked and left as it is
- "We cannot show you the room where we met." Set wording (OG-66), left.
- "We do not describe a church building of ours in Numidia: no site, no plan, no floor.": a statement of the voice's own horizon; see Not settled.
- "One is on two pillars near Bagai, where someone cut two words twice over: Deo laudes.": CIL VIII Suppl., cic/texts/cil8-supplementum-numidiae_cagnat-schmidt1894.txt, lines 3865-3874 (no. 17732, "in pilis duabus rep. ... prope Bagai. Nunc ... Khenchela"; "DEO LAVDES (bis)"; the editors' note that Deo laudes was the Donatists' sign). OCR garbled but readable. Supported.
- "Three more inscriptions elsewhere carry those words too.": no. 17368, line 4563-4566 ("DEO LAVDES"); no. 18669, lines 24474-24477 ("DEO LAVDES DICAMVS"); no. 20482, lines 56884-56889 ("DEO LAVDES SVPER AQVAS"). Supported.
- "It is enough to show we were there and what we shouted.": set wording (OG-71). "Shouted" stands on Answer to Petilian II.65 (sec. 146), npnf104 line 17124: "the cry of 'Praises be to God,' proceeding from your armed men".
- "And if you ask how anyone knows our daily life at all, the answer is that mostly they do not.": fair.
- "three martyr texts": Passio Donati, Passio Marculi and the Passio of Isaac and Maximian (cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 229, 874, 1368). The Abitinian acts are carried as a contested transmission, so three is fair. `don.limit.no-ordinary-day-survives` says "four short martyr texts" in its why field, counting the Abitinian acts; the spoken counts do not clash.
- `use_note` and `not_for`: true.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Closes F5-E as a declared absence rather than a strained witness, on the
same pattern as `cappadocian.limit.no-stones-to-show` and for a stronger
reason: this world's own `world_core` names basilica archaeology in
`thin_topics` and again in `thinness`, and the relevant source record
carries no edition at all.

The `statement` is deliberately not a general apology. It states exactly
what material evidence exists (four inscriptions, one of them the
primary witness on two pillars near Bagai) and exactly what that evidence
cannot do, so a reader can measure the limit rather than take it on
trust. The Deo laudes stones are this world's strongest single anchor -
the one stratum that "was never textual to begin with" - and burying them
inside a limit record would understate what is actually held.

Both variants of the cell are answered in one voice. Exactly one
honest_limit claims F5-E; no substantive record carries it.
```

## Not settled
- "We do not describe a church building of ours in Numidia": a horizon sentence (FULL_ADD, fourth world). Vendored texts do describe a basilica held by our people in Numidia: Letter 185 sec. 27, npnf104 lines 19638-19645 (the basilica of the Calvianensian estate near Bagai, its altar and a tower), and Contra Cresconium III.43 (Petschenig file, lines 48674-48700). Both are hostile accounts of a single attack, not a plan or a floor. Left as it is for the project lead.
- `don.source.numidian-basilica-archaeology` and `don.source.duval-loca-sanctorum-africae` (unvendored) entries stand under the world's waiver count; left as they are.

## Round 1 review fixes
- Finding 4 (non-blocking), `statement`: applied as worded. OLD: "a few court records" NEW: "the written acts of a few court hearings". Passage: cic/texts/optatus_against-the-donatists.txt line 5468 "ACTA PURGATIONIS FELICIS" and lines 5943-5946 (the proceedings before Zenophilus). The change removes "records" used as evidence. Statement grades FK 3.7 / FRE 90.0.
- Ruling "We do not describe a church building of ours in Numidia": FAIR; left.
- Finding 8 concerns this record's "three martyr texts" only as the reference point; the fix was made in don.limit.no-ordinary-day-survives.
