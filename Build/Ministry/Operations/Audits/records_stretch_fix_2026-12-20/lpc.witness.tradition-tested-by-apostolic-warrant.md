# lpc.witness.tradition-tested-by-apostolic-warrant

Record: records/lpc/doctrinal_witness/lpc.witness.tradition-tested-by-apostolic-warrant.md. Report lead: Build/Ministry/Operations/Audits/records_stretch_reach_check_2026-12-19/.

## 1. Changes
- `tensions[0]`. OLD: "Augustine argued a related dispute a century and a half later." NEW: "Later, Augustine argued the other side of this same dispute." OLD: "We hold both, from two bishops on opposite sides of two different disputes about what we received from the apostles." NEW: "We hold both, from two bishops on opposite sides of one dispute about what we received from the apostles." Class: contradicted and unsupported specific. Passage: cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 13135-13141, On Baptism V.23: "Cyprian writes also to Pompeius about this selfsame matter ... 'The apostles,' indeed, 'gave no injunctions on the point;' but the custom, which is opposed to Cyprian, may be supposed to have had its origin in apostolic tradition". Cyprian's letter is cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, line 39049, "To Pompey, Against the Epistle of Stephen About the Baptism of Heretics." No date is in either locus.
- `text`. OLD: "Cyprian held that nothing counts as apostolic unless it is written in the Gospel or in the apostles' own letters. Custom alone, however old, is not enough." NEW: "Against the tradition Stephen claimed, Cyprian asked whether it came from the Gospel or from the apostles' own commands and letters. What is written, he held, must be done. Custom alone, however old, was not enough." Class: stretch (universality). Passage: anf05 lines 39108-39118: "Whence is that tradition? Whether does it descend from the authority of the Lord and of the Gospel, or does it come from the commands and the epistles of the apostles? For that those things which are written must be done".
- `text`. OLD: "Augustine took up a related question about 150 years later." NEW: "Later, Augustine took up this same dispute." Class: unsupported specific and understated relation; passage as above (V.23, "this selfsame matter").
- `text`. OLD: "He held that not baptizing again someone baptized among heretics came down from the apostles." NEW: "He supposed that ..." Class: mild overstatement. Passages: npnf104 line 11417, II.7.10, "this custom, coming, I suppose, from apostolical tradition"; line 13141, "may be supposed to have had its origin in apostolic tradition".
- `use_note.means`. OLD: "Cyprian would call a rite the apostles' own only if it was written; Augustine would too if the whole Church kept it in all lands." NEW: "Cyprian would not call Stephen's custom the apostles' own, since it was not written; Augustine would, since the whole Church kept it." Class: stretch (universality; "in all lands" not in the cited lines). Passages: anf05 39108-39118; npnf104 13141, "many things which are observed by the whole Church, and therefore are fairly held to have been enjoined by the apostles".
- `use_note.not_for`. OLD: "a claim that the two bishops argued the same dispute" NEW: "a claim that the two bishops argued different disputes". Class: the old guard forced the contradicted claim.
- `sources`: added two loci in the record's style, On Baptism II.7.10 (npnf104 line 11417) and IV.24.32 (npnf104 line 12632, "what is held by the whole Church ... is rightly held to have been handed down by apostolical authority"), for "In this very dispute ... came down from the apostles" and "Elsewhere he said the same of baptizing infants", which had no locus.
- `use_note.status`: reviewed to provisional.
- Agreement with lpc.witness.scripture-above-councils: both now say one dispute, opposite sides, Augustine later, no year span.

## 2. Checked and left as it is
- `positions[0]`, including "If it is not written there, he would not keep it, however old the custom": the sentence is framed by "Writing against the tradition claimed by Stephen", so it is scoped to that one practice. anf05 lines 39108-39120 and 39325-39331.
- "Elsewhere he said the same of baptizing infants": fair; npnf104 line 12632.
- `use_note.not_for[3]` ("Cyprian's test covered every custom") left; it guards the same fault and its readability is unchanged.

## 3. Held claims
- "about 150 years later" / "a century and a half later": no date in the cited passages.

## 4. Confidence
None. With the framing corrected, the claims stand on the verified passages, so `verified-direct` is now true and kept.

## 5. Removed body (verbatim)
```
Grounded directly in Cyprian, Epistle 73, and Augustine, On Baptism V.23 -- both verified against the vendored XML at the line numbers above. Answers F4-E's own question about how a practice's apostolic origin would be tested, using material this world's own corpus actually contains. This dispute does not itself trace catechesis, preaching, or reconciliation to the apostles by name -- that remains a genuine absence, narrowed in lpc.limit.apostolic-origin-undefended. Within this dispute, Augustine's test traces non-rebaptism itself to the apostles (On Baptism II.7.10, V.23); outside it, infant baptism (IV.24.32); see lpc.witness.baptism-traced-to-the-apostles.
```

## 6. Not settled
None.

## Round 1 review fixes

Review: lpc_stretch_fix_review_round1_part2_2026-12-20.md.

- F1 (blocking), applied as worded, in `sources` only (no spoken field changed).
  - Locus 3 OLD "Book II, Chapter 7, SS10, the custom ..." NEW "Book II, Chapter 7, SS12, the custom ...". Passage: cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 11392 opens "Chapter 7.—</span>10."; line 11408 opens "11."; line 11417 opens "12.  Cease, then, to bring forward against us the authority of Cyprian" and carries "And this custom, coming, I suppose, from apostolical tradition". So line 11417 is On Baptism II.7.12.
  - Locus 1 OLD "Epistle 73, SS8-9" NEW "Epistle 73, SS2 and SS9". Passage: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, line 39103 opens "2. He forbade one coming from any heresy"; lines 39108-39120 carry "Whence is that tradition? Whether does it descend from the authority of the Lord and of the Gospel, or does it come from the commands and the epistles of the apostles?"; SS8 opens at line 39271 and SS9 at 39316, and lines 39325-39331 carry "custom without truth is the antiquity of error". Now agrees with lpc.witness.scripture-above-councils, which labels lines 39108-39120 as SS2.
