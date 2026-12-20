Sentences read: 20 | supported+fair: 16 | stretch: 1 | unsupported: 1 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 1 | changed: 3 | held: 0

# syr.term.tahwyata

## Changes
1. `plain_meaning` s4. OLD: "Many follow the Syriac alphabet, one letter per piece, so the alphabet holds the argument in memory." NEW: "Many follow the Syriac alphabet, one letter per piece." Class: stretch (added purpose link; Aphrahat gives no reason). Passages: XXII.25, cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 28554-28556 ("These twenty-two discourses have I written according to the twenty-two letters of the alphabet"); X (end), lines 27076-27081 ("From Olaph to Yud I have written for thee, each letter after its fellow").
2. `senses.evidential` s2. OLD: "Ten of the twenty-three exist in public-domain English; the rest are quotable only through modern copyrighted translations, consulted but never voiced verbatim." NEW: "Ten of the twenty-three exist in public-domain English, and the first twenty-two can all be read in Parisot's public-domain Latin; beyond these, modern copyrighted translations are consulted but never voiced verbatim." Class: false limit (Parisot's 1894 Latin of I-XXII is vendored and public domain: cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt, De Fide at line 4435 through De Morte et Novissimis Temporibus at line 56692; source record syr.source.aphrahat-demonstrations-parisot, rights_status public-domain). The ten English: npnf213 I, V, VI, VIII, X, XVII, XXI, XXII and Hallock II, VII.
3. `senses.personal`. OLD: "Aphrahat wrote these for his own community under pressure - practical teaching on faith, love, penance, and endurance, sent as letters to people he knew." NEW: "Aphrahat wrote these for his own community under pressure: practical teaching on faith, love, penance, and endurance. He wrote them for a friend and for the brethren of the Church in many places." Class: unsupported specific ("to people he knew"). Passages: I.1, npnf213, line 24590 ("I have received thy letter, my beloved"); XXII.25, lines 28516-28520 ("These memorials I have written for our brethren and beloved, the children of the Church of God, that when these come into their hands in various places").
`use_note.status` reviewed to provisional. Loci added for Aphrahat I.1, VI, X, XXII.25-26 and Parisot.

## Checked and left as it is
- `plain_meaning` s1 "Aphrahat's own name for his writings: the Demonstrations": XXII.25 "Fasting, in its demonstration", "a demonstration about The Persecuted" (lines 28526-28553); Hallock VII ends "The demonstration concerning penitents is completed" (cic/texts/aphrahat_demonstrations-2-7_hallock1932.txt, line 65). Supported.
- s2 step by step, reasoned showing: fair (XXII.26, "if any man shall speak and demonstrate to me").
- s3 "He also called them letters": VI (end), line 26371, "when thou hast read this epistle"; I.1. Supported.
- `quick_meaning`, `senses.informational` (alphabetic acrostic of the first twenty-two: supported), `senses.translational`, `false_friend`, `not_for` lines: left.
- `senses.evidential` s1 "the rare early Christian corpus that dates itself": Aphrahat dates the first ten and the last twelve himself (XXII.25, lines 28556-28561); "rare" is a comparison, in an unvoiced field; left.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Re-derived from syrlex003 (Tier 2). The Valavanolickal edition-date
open flag (2005 vs 2011) is carried in the legacy chunk and does not
enter any compiled field here. Canon cells deliberately empty: the
term names a corpus rather than answering a participant-facing canon
question; the Demonstrations themselves serve cells through quote,
doctrinal_witness, and story records.
```

## Not settled
- Dates and the count tied to them: `senses.informational` "twenty-three treatises", `senses.evidential` "(1-10 in 336/337; 11-22 in 344; 23 in August 345)" and "Ten of the twenty-three", `use_note.means` "twenty-three ... between 336 and 345", `use_note.years`. Aphrahat himself speaks of twenty-two discourses (XXII.25); a twenty-third and its August 345 date appear only in editors' notes (npnf213 introduction, line 13276; Parisot's preface, line 2640; the Parisot file header says XXIII is in tomus II, not vendored). The AD years rest on the NPNF note at line 28561. Left as is per the addendum; for the project lead.
- The Syriac word tahwyata occurs in no vendored file (the Parisot Syriac pages are OCR noise); the English and Latin give "demonstration" and "Demonstratio".
- The record is marked `citation_specificity: A` / `verified-direct`; every kept sentence was found except the twenty-third piece noted above.

## Round 1 review fixes

Finding 2 (blocking), applied as worded. Field `senses.evidential`.
OLD: "Ten of the twenty-three exist in public-domain English, and the first twenty-two can all be read in Parisot's public-domain Latin; beyond these, modern copyrighted translations are consulted but never voiced verbatim."
NEW: "Ten of the twenty-three exist in public-domain English, and all twenty-three can be read in Parisot's public-domain Latin. Modern copyrighted translations are consulted but never voiced verbatim."
Class: false limit. Passage: cic/texts/patrologia-syriaca_pars1-t2-aphrahat-dem23-bardesanes-liber-legum-regionum-syr-lat_parisot-nau-kmosko1907.txt, line 9 ("Aphrahat, Demonstration 23 (De acino), Syriac with Parisot's Latin"), line 5 ("Rights: Public Domain (pd-us-by-date: published 1907)"), line 247 ("DEMONSTRATIO XXIII"), line 8137 ("Explicit Demonstratio de Acino."). The world's source record syr.source.aphrahat-demonstrations-parisot names this file in its body ("Demonstration XXIII (De acino) is not in this file. It is in cic/texts/patrologia-syriaca_pars1-t2-..."). The earlier notes' statement that tomus II is not vendored was wrong.
Added `sources` entry (syr.source.aphrahat-demonstrations-parisot): Demonstration XXIII in tomus II, lines 247-8137, close at lines 8112-8137 ("Epistolam hane ad te scribebam, amice, in mense Ab, anno sexcentesimo quingquagesimo sexto regni Alexandri ... qui est annus trigesimus sextus Saporis, regis Persae, qui persecutionem excitavit ... postquam capita illa priora viginti duo, singula in litterarum ordine disposita, conscripseram"). The field is not a spoken field (card-only), so no readability gate applies.

Finding 6 (non-blocking), applied as worded. Field `use_note.not_for[2]` (third line).
OLD: "a claim that all twenty-three can be quoted verbatim from public-domain translations"
NEW: "a claim that all twenty-three can be quoted verbatim from public-domain English translations"
Reason: Parisot's Latin is a public-domain translation of all twenty-three (finding 2), so the guard must name English.

Ruling 4: "twenty-three" and "August" (month Ab) now rest on the tomus II colophon above, lines 8112-8127. The AD years 336, 337, 344, 345 stay as they are (dates question, for the project lead).
Ruling 5 (Syriac word tahwyata in no vendored file): policy, left for the project lead.
Ruling 6: with XXIII found, every kept sentence has a vendored line; `citation_specificity: A` / `verified-direct` left as is. The earlier "Not settled" item about XXIII is settled.
