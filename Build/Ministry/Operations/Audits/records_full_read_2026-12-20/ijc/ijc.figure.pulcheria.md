# ijc.figure.pulcheria

Sentences read: 4 | supported+fair: 4 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 0 | held: 0

Read whole; no change made; body left as it is.

## Changes
None.

## Checked and left as it is
- `bridge_line` 1, "The empress named beside Marcian in Anatolius's letter to Leo." Supported: cic/texts/npnf214_seven-ecumenical-councils.xml, lines 20344-20346, Anatolius's letter (Notes to the Definition of Faith): "at the prayer of our most pious and beloved of Christ Emperor Marcian, and of our most pious and in all respects faithful Empress, our daughter and Augusta Pulcheria".
- `bridge_line` 2, the quotation "most pious and in all respects faithful": matches lines 20345-20346 (a line break falls between "and" and "in"). quote-verbatim gate passes.
- `bridge_line` 3, "The Definition was laid on the altar at Euphemia's shrine." Supported, lines 20341-20349: "entered the martyry of the most holy and triumphant martyr Euphemia ... we placed upon the holy altar the decision which we had written".
- `bridge_line` 4, "She and Justina are the two women we tell of with real power in the church's affairs." A statement of the voice's own horizon, consistent with `ijc.dw.women-authority-cost` and `ijc.demo.woman-authority` ("twice by our own account"). Left as it is under FULL_ADD; see Not settled.
- Leo's letters to Pulcheria are present throughout (cic/texts/npnf212_leo-great-gregory-great.xml, e.g. Letters XXXI line 5741, LXXIX line 8216, XCV line 8586, CV line 9161), supporting the sources entry.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
No body text removed (record unchanged; body left in place).

## Not settled
- Horizon statement, `bridge_line` 4 ("She and Justina are the two women we tell of with real power in the church's affairs"): the Leo volume prints Galla Placidia's own letter to Theodosius II pressing Leo's appeal (cic/texts/npnf212_leo-great-gregory-great.xml, Letter LVI, from line 7199; list of her letters at lines 7189-7197). It is a voice-horizon sentence, so it stays; the project lead may want to know that a third woman acting in church affairs speaks in her own words in a vendored text with a source record (`ijc.source.leo-letters`).
- The record body (left untouched because nothing changed) says "nothing approaching her own testimony survives". The Leo volume lists "From Pulcheria Augusta to Leo" (Letter LXXVII, line 7908) but prints only the editor's summary of it, so the body's claim holds for this edition. Noted only.
- Dates: `names`/`dates` (code-like): "Aelia Pulcheria (399-453), Augusta from 414", "born 399", "died 453", "floruit: Augusta 414; with Marcian from 450 the convening power behind Chalcedon 451". These rest on the standard chronology and editor's matter (npnf212 lines 700-710; npnf214 heading line 18943), not on an ancient text. Left as they are.
- Second `sources` locus: Anatolius's letter is an ancient letter printed inside Percival's editorial Notes; the words are Anatolius's, the placement is the editor's.

## Round 1 review fixes
Review: ijc_full_read_review_round1_part7_2026-12-20.md.

- Finding 3 (blocking, false limit), applied as worded. Field `bridge_line`. Old: "She and Justina are the two women we tell of with real power in the church's affairs." New: "She and Justina are among the women we tell of with real power in the church's affairs." Passage: cic/texts/npnf212_leo-great-gregory-great.xml, lines 7189-7197 (the list of her letters, "From Galla Placidia Augusta to Theodosius") and Ep. LVI from line 7199, where Galla Placidia herself presses Leo's cause before Theodosius on the faith. Within `ijc.source.leo-letters` ("with the surrounding Chalcedon-era correspondence"). This reverses my earlier "Not settled" entry on this line.
- The record was unchanged by the pass, so the body is now cut (below). No `sources` entry changed. No telling.

### Left for the lead
- `names`/`dates` (399-453, Augusta 414, floruit "with Marcian from 450 the convening power behind Chalcedon 451"); the review's ruling on the floruit's "convening" resting on the editor's summary of Ep. LXXVII.
- Second locus (Anatolius's letter inside Percival's Notes): existing, left.

### Removed body (verbatim)
```
The record's second documented female political principal. Leo writes
to her as a real convening power, not a courtesy addressee - the
correspondence is direct evidence of her agency in bringing Chalcedon
about. Carried per Doc_02 SS6: her documented role is mediated through
sources with their own stakes in how it is remembered; nothing
approaching her own testimony survives. Part of the
women-in-their-own-words honest limit.
```
