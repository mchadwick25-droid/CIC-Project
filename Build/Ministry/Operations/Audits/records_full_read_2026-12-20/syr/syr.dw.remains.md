# syr.dw.remains

Sentences read: 14 | supported+fair: 9 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 5 | changed: 5 | held: 5

## Changes

1. Field `text`. OLD: "At Nisibis we built a baptistery where we worshipped. Its own inscription dates it to the years of our bishop and the siege. It is the only building of ours that we can date for you. At Edessa we can show you almost nothing: ..." NEW: "Of our buildings at Edessa we can show you almost nothing: ..." Class: rests only on an unvendored text (syr.source.kayaalp-nisibis-cathedral, consultation-only). See Held claims.
2. Field `positions`. OLD first line: "our baptistery at Nisibis names its own date". NEW: line removed. Class: rests only on unvendored text.
3. Field `tensions`. OLD: "the wider Nisibis cathedral plan is a scholar's reconstruction from partial remains, not a confirmed structure - only the baptistery is cited without qualification". NEW: "the church the flood destroyed at Edessa is told in one chronicle line only, and legend must be sorted from fact". Class: rests only on unvendored text (old); the new line restates what the record already says, from the Chronicle of Edessa, cic/texts/chronicle-of-edessa_cowper.txt, lines 53-59 ("they destroyed the temple of the church of the Christians"; "the scribes of Edessa, recorded this event ... prefects over the archives of Edessa, received and deposited it").
4. Field `use_note.means`. OLD: "We say our baptistery at Nisibis is dated by its own inscription, that Edessa's church is known only from a chronicler's line, and that our texts are what we can show." NEW: "We say Edessa's church is known only from a chronicler's line, and that our texts are what we can show." Class: rests only on unvendored text.

`use_note.status` set from reviewed to provisional because spoken fields changed. The `not_for` line on the Nisibis cathedral plan is kept: it names a claim not to make and asserts nothing.

## Checked and left as it is

- The church the flood destroyed, in a chronicler's line; the chronicle drawn from archives: Chronicle of Edessa, lines 53-59 (above).
- "Our letters date themselves to the year." Aphrahat, Demonstration XXII.25, cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 28556-28561 ("The first ten I wrote in the six hundred and forty-eighth year of the kingdom of Alexander ... these twelve last I wrote in the six hundred and fifty-fifth year"); Demonstration V, line 25141 ("six hundred and forty-eight years").
- "Our hymns were copied into books." Fair: Sozomen III.16, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 32058-32063 (Ephraim's productions "were translated into Greek during his life").
- "At Edessa we can show you almost nothing" and "What is known of us comes from a few things": no vendored text describes a standing building of ours at Edessa; searched the Chronicle of Edessa and the Doctrine of Addai. Kept.
- "legend has to be sorted carefully from fact": fair (the Doctrine of Addai and the Abgar documents carry legend-tier source records).

## Held claims

- "At Nisibis we built a baptistery where we worshipped. Its own inscription dates it to the years of our bishop and the siege. It is the only building of ours that we can date for you." and the matching `positions`, `tensions` and `use_note.means` words. Searched the Nisibene Hymns (npnf213 file, lines 13699-17503: "baptister", "font", "built", "inscri", "temple"), Theodoret II.26 on the siege of Nisibis, the Chronicle of Edessa and Sozomen; none names a Nisibis baptistery or its inscription. Would need a vendored edition of the Nisibis baptistery inscription, or the project lead's ruling that the consultation-only Kayaalp study may carry an emic sentence.

## Confidence

None changed. (The record's B / verified-via-authority marks now rest on the vendored sources that remain.)

## Removed body (verbatim)

```
Kayaalp discipline from Doc_02 SS6: the baptistery is secure; the five-aisled plan is hypothetical. Carried in tensions as a standing bound.
```

## Not settled

- The Nisibis baptistery was this record's one dated building. If the project lead wants it back, the inscription needs a vendored text or a ruling on consultation-only sources. The Kayaalp source entry stays in `sources`, carrying only the `not_for` guard.
- Dates: `years` (201-373) rests on standard chronology; left as it is.

## Round 1 review fixes

Finding 1 (blocking). Applied as worded. `use_note.means`: OLD "We say Edessa's church is known only from a chronicler's line, and that our texts are what we can show." NEW "We say the Edessa church the flood destroyed is known only from one chronicle line, and that our texts are what we can show." Passage: cic/texts/chronicle-of-edessa_cowper.txt, line 67 ("In the year 624, Conon the bishop laid the foundations of the Church of Edessa; and Sha'ad, the bishop who came after him, built and finished the structure"), line 75 ("there was building and enlargement in the church of Edessa"), line 79 ("Abraham became bishop in Edessa, and he built the house (or church) of the Confessors"), line 101 ("was built the great Beth-ma'amuditho (House of Baptizing) of Edessa"). The old rider made the whole Edessa church known from one line, which these entries contradict.

Finding 6 (non-blocking). Applied in other words. `text`, added after the first sentence: "A later city chronicle does date some of them: the church Bishop Conon founded, and the great house of baptism." The reviewer wrote "Our city chronicle"; "A later" used because the chronicle is a later writer reporting on the community (voiced as later tellers per FULL.md item 5), and "built later" dropped as unneeded. Passages: lines 67 and 101 as above. `tensions` (which repeated `positions[0]`): OLD "the church the flood destroyed at Edessa is told in one chronicle line only, and legend must be sorted from fact" NEW "the flood's church at Edessa is told in one chronicle line, other Edessa buildings only by their dates in that chronicle, and legend must be sorted from fact".
- `sources`, Chronicle of Edessa locus: now "the archive-derived civic record (the waters destroyed the temple of the church of the Christians; Conon the bishop laid the foundations of the Church of Edessa; the great House of Baptizing of Edessa was built; cic/texts/chronicle-of-edessa_cowper.txt, lines 53, 67 and 101)". Line 53: "And they destroyed the temple of the church of the Christians."

Not acted on (for the lead): Nisibis baptistery on a consultation-only source; `years`.
No body text. `use_note.status` already provisional.


## Round 2 recheck fixes

Applied from the round 2 recheck (the reviewer's minimal fix, checked against the lines the reviewer cites), by the build thread:
- OLD: "A later city chronicle does date some of them: the church Bishop Conon founded"
  NEW: "That same chronicle does date some others: the church Bishop Conon founded"
- OLD: "A short city chronicle was drawn out of real archives."
  NEW: "That short city chronicle was drawn out of real archives."
