# lpc.term.bishop-of-bishops

Sentences read: 22 | supported+fair: 18 | stretch: 1 | unsupported: 1 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 1 | changed: 3 | held: 0

Read in full against the vendored texts on 2026-12-20. Limits tested by grep over the vendored files named below.

## Changes
- use_note.means. OLD: "stated at the council of 256". NEW: "stated at the council on the baptism of heretics". Class: unsupported specific (date). The vendored ANF heading dates this council a.d. 258 (cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 56835-56839, editor's heading) and the source record notes npnf214 gives 257; no vendored ancient text gives 256. The council's subject is in Cyprian's own opening words: "about baptizing heretics" (cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, The Seventh Council of Carthage, preface, lines 56852-56858).
- senses.informational. OLD: "before the voting begins, at the council that will rule on the sharpest question in the room". NEW: "before each bishop gives his view, at the council on the baptism of heretics". Class: stretch (ranking "sharpest") and slight anachronism (voting). Passage: "It remains, that upon this same matter each of us should bring forward what we think" (cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 56868-56870).
- senses.informational. OLD: "Together with plenary Council, this forms our own conciliar-authority pair, and the two are incompatible." NEW: "Augustine later quotes these words with praise. He calls them holy humility, just before he says that local councils yield to plenary Councils." Class: contradicted. Passage: On Baptism, Against the Donatists II.2-3, Augustine quotes "For no one of us sets himself up as a bishop of bishops" and then writes "Now let the proud and swelling necks of the heretics raise themselves, if they dare, against the holy humility of this address", in the same section that says provincial Councils "must yield ... to the authority of plenary Councils" (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 11291-11303). Augustine presents the two as fitting together, so "incompatible" made the voice deny its own later teacher. Added a sources entry (lpc.source.augustine-on-baptism-against-the-donatists) with this locus.
- use_note.status: reviewed to provisional (spoken fields changed).

## Checked and left as it is
- plain_meaning, quick_meaning, not_for lines: supported by the 256 preface (cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 56870-56884): "neither does any of us set himself up as a bishop of bishops ... can no more be judged by another than he himself can judge another. But let us all wait for the judgment of our Lord Jesus Christ".
- "It underwrites communion's own capacity to survive disagreement": fair; "judging no man, nor rejecting any one from the right of communion, if he should think differently from us" (lines 56870-56871).
- senses.evidential: "presbyters, deacons and a considerable part of the congregation present" is in the preface (cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 56852-56855). The editor's note on Stephen is correctly kept as the editor's (lines 56872-56875).
- translational/meant_here "the episcopate is one undivided office": fair synthesis of Cyprian's own teaching; left as it is.

## Held claims
None.

## Confidence
none changed.

## Removed body (verbatim)
```
Re-derived from Doc_06 SS2.2 (lpclex012, down-tiered to Tier 2 -- no evidence that ordinary believers were formed by this question) and Lexicon-Chunks/lpclex012_bishop-of-bishops.md. AUTHORED call, not chunk-stated: evidentiary_weight set to load-bearing despite Tier 2. The chunk itself never uses the term; this script infers it because the formula is the principal textual ground of the Cyprianic pole of a real, Documented Supporting gravity (the conciliar-authority axis), which Doc_04 SS7 item 2 forbids suppressing -- Tier and evidentiary_weight are independent axes, the same rule don's own script states. Relations: five terms per this term's own Related-Terms line.
```

## Not settled
- The `years` field (256 to 256) and the source record's citation keep the date 256, which no vendored ancient text gives (ANF heading 258, NPNF heading 257). I did not touch the code-like field.
- senses.evidential says the passage was "re-quoted across nine independent review rounds"; that is a claim about the project's process, not about the sources, and I could not check it.
- confidence.divergence_note is not a spoken field and was left.

## Round 1 review fixes
- Date 1, use_note.means. Old (pass): "The term names the rule, stated at the council on the baptism of heretics, that no bishop stands over another and each answers to Christ." New (restored from ff184f9a): "The term names the rule, stated at the council of 256, that no bishop stands over another and each answers to Christ." No vendored ancient text gives a year; the ANF heading (anf05 lines 56835-56839, a.d. 258) and the NPNF heading are editors'. Restored per the dates rule; senses.evidential still says "The 256 Council preface", so the record is consistent. Left for the project lead.
- Ruling (evidential, "nine independent review rounds"). Old: "The 256 Council preface is directly quoted and re-verified at source, and re-quoted across nine independent review rounds." New: "The 256 Council preface is directly quoted and re-verified at source." Applied as worded: a claim about the project's process, borne by no text.
- Ruling on `years` 256 and the source citation: not touched (code-like field and dates policy); left for the project lead.
