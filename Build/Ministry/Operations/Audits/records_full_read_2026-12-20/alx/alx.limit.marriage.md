Sentences read: 10 | supported+fair: 7 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 3 | rests on unvendored/editor: 0 | changed: 3 | held: 0

# alx.limit.marriage

## Changes

1. Field `statement`. OLD: "We cannot honestly give you its detail. We can tell you the heart of it: marriage was honored, the body was not despised, and the home was a place of formation. The detail we must leave in his book." NEW: "We have that book only in Latin, not in English. So we give you its heart and leave its detail in his book. Marriage was honored, the body was not despised, and the home was a place of formation." Class: FALSE LIMIT. The whole of Stromateis III sits in the world's vendored ANF volume, in Latin: cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 35134-37083 (Book III, editors' note at line 35140, "the Editors have deemed it best to give the whole of this book in Latin"; Caput I opens at line 35156). Its detail can be read, so "we cannot honestly give you its detail" denies a text the world holds. The true limit is that the book is there only in Latin. The record keeps its scope (the heart only).
2. Field `use_note.means`. OLD: "Clement's fullest treatment of marriage, Stromateis III, cannot be given here in detail, so only its heart is given: marriage honored, the body not despised." NEW: "We have Clement's book on marriage only in Latin, so we give just its heart: marriage was honored, and the body was not scorned." Class: FALSE LIMIT (same passage). Worded to pass the readability gate.
3. Field `why_sources_cannot_answer`: added that the ANF Latin of the whole book is in the vendored volume (lines 35134-37083) and carries the heart given (III.17-18), and that its detail is not voiced in English.
4. `sources`: added two loci for the heart, kept the old one.
5. `use_note.status` reviewed to provisional.

## Checked and left as it is

- "Clement wrote a whole book defending marriage against those who despised it, the third of his Stromateis." The chapter headings of Book III (anf02 lines 35156-36964) are all on marriage and continence; Caput XVIII heading (line 36964): "Duas Extremas Opiniones Esse Vitandas: Primam Illorum Qui Creatoris Odio a Nuptiis Abstinent". Supported.
- "Marriage was honored": III.17, lines 36930-36931, "sancta\nest autem generatio" (verbatim, line break as in file); line 36950, "Potest ergo honestum ac moderatum matrimonium illius quoque ligni esse particeps". Supported.
- "the body was not despised": III.17, lines 36953-36955, "annon Servator noster, sicut animam, ita etiam corpus cumvit ab affectionibus? Neque vero si esset caro inimica animæ" (verbatim OCR; "cumvit" stands for curavit). Supported.
- "the home was a place of formation": Stromateis VII.12 (English), anf02 lines 51753-51758, "disciplined by marriage, procreation of children, and care for the house ... in his solicitude for the house has been inseparable from God's love"; III.18 (Latin), lines 37041-37043, the bishop "qui domui recte præsit" and "domum autem Dominicam “imius mulieris” constituat conjugium" (verbatim OCR; "imius" stands for unius). Fair synthesis.
- `not_for` lines: sound. The first line keeps the voice from detailing Book III, which matches the record's chosen scope.

## Held claims

None.

## Confidence

None.

## Removed body (verbatim)

```
The G1 gap flowing to its designed destination: an honest_limit as
data, in voice, FK-checked. The cell is substantively covered for its
money/poverty questions (clement-possessions); this limit answers the
marriage question inside it. Also nearest material for the F6
identity-collision divorce cells at step 5.
```

## Not settled

- `why_sources_cannot_answer` says "the modern translations are in copyright"; that cannot be shown from the vendored texts. The field is stripped at compile and the sentence is about the project's library, so it was left.
- The ANF Latin of Book III is itself a Latin rendering of Clement's Greek; the volume does not name the Latin translator. Whether the voice may draw detail from it (as the world already does from Rufinus's Latin of Origen) is the project lead's call; this record now says only that the book is there in Latin.
- The editors' bracketed summary of Book III (line 35140 note) and the "Elucidations" (from line 37084) are editor's words and were not used.

## Round 1 review fixes

Review: alx_full_read_review_round1_part16_2026-12-20.md. No body text in the record; no date touched. use_note.status already provisional.

- Finding 2 (statement), applied in other words. OLD: "We have that book only in Latin, not in English." NEW: "We have that book here only in a later Latin form." Why other words: the reviewer's "Clement wrote it in Greek" has no passage in a vendored ancient text that says so in words; I did not add it. "later Latin form" stands on the editors' note (anf02 line 35140, Book III: "After much consideration, the Editors have deemed it best to give the whole of this book in Latin") and on the Greek words the Latin leaves untranslated (anf02 lines 35438-35441: "animæ σῆμα ... σημαίνει"). "not in English" (project-library talk) is gone. Locus of the first Stromateis entry extended with these lines.
- Finding 2 (use_note.means), applied in other words. OLD: "We have Clement's book on marriage only in Latin, so we give just its heart: marriage was honored, and the body was not scorned." NEW: "We have Clement's book on marriage only in a later Latin form, so we give its heart: marriage was good and the body was not scorned." Why: the reviewer's wording scored FK 11.98 / FRE 57.2, failing the gate; this scores FK 9.98 / FRE 69.8. "good" rests on III.17, anf02 line 36950: "Potest ergo honestum ac moderatum matrimonium illius quoque ligni esse particeps".
- Same fault elsewhere (b), nearest_material: declined. The field lists record ids. The only record carrying Stromateis II.23 and Origen's Commentary on Matthew XIV.23-24 is alx.demo.marriage-ending, a demonstration that itself cites this limit as a source; and this record's sources do not name Origen's Commentary on Matthew. The reviewer marked it "not a fault". not_for line 3 already guards against presenting the gap as absence of any teaching on marriage.
- Left for the lead: whether the voice may draw detail from the ANF Latin of Stromateis III.

## Round 2 and round 3 recheck fixes

Applied by the build thread, 2026-12-20.

- Round 2 part 16, non-blocking: `use_note.means` gained "here" ("We have Clement's book on marriage here only in a later Latin form"); the locus note on Greek words was reworded. Round 3: the locus now says the Latin "keeps some Greek words of Clement's text in Greek" (anf02 lines 35438-35441).
