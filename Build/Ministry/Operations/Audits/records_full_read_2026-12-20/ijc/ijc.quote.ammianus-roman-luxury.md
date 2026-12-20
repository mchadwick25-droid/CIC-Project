Sentences read: 9 | supported+fair: 5 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 2 | changed: 3 | held: 1

# ijc.quote.ammianus-roman-luxury

The quotation `text` was checked against cic/texts/ammianus-marcellinus_roman-history_yonge1862.txt, lines 23191-23207 (Res Gestae XXVII.3.14-15). It agrees apart from the OCR artifacts that the `divergence_note` discloses ("1 do not deny", "vastuess", "east", "sober-mirfded"). It was not touched. `modern_rendering` is faithful and reorders without adding.

## Changes
1. `modern_lens_note`. OLD: "'The everlasting Deity' is Ammianus's own pagan-philosophical language for the divine, not a Christian usage - he writes this as an outsider, not as a believer conceding a point." NEW: "'The everlasting Deity' is Ammianus's own way of naming the divine. He writes about Christians as an outsider. Elsewhere he says a man is a deacon, as the Christians call him, and that synods are what they call their meetings. He is not a believer conceding a point." Class: "pagan-philosophical language, not a Christian usage" rests on an editor's judgment. The file's own editor says "it is even uncertain whether he was a Christian or a Pagan; though the general belief is, that he adhered to the religion of the ancient Romans" (lines 750-752, translator's preface). The outsider claim stands on Ammianus's own words:
   - XIV.9.7, lines 2387-2394: "a deacon, as the Christians call him".
   - XXI.16.18, lines 14735-14744: "synods, as they call the meetings".
   These loci were added to the existing `sources` locus, after the quoted lines.
2. `use_note.means`. OLD: "The pagan historian Ammianus judges ..." NEW: "The historian Ammianus, writing from outside the church, judges ...". Same reason; the rest is unchanged and supported by lines 23191-23207.
3. `use_note.not_for[0]`. OLD: "...rather than a hostile outsider's verdict". NEW: "...rather than a critical outsider's verdict". Class: stretch. The verdict criticizes Rome's clergy but praises "some of the priests in the provinces" (lines 23200-23207). The editor also says he did not "speak disrespectfully of Christians" (lines 752-754).
4. `use_note.status`: changed from reviewed to provisional.

## Checked and left as it is
- `use_note.means`: "fought over for its wealth and luxury" and "contrasts it with plainer, abstemious provincial clergy" are a fair summary of XXVII.3.14-15.
- `not_for[1]`: left as it is.

## Held claims
- "pagan-philosophical language for the divine, not a Christian usage". No passage by Ammianus with a source record supports it; only the preface's "general belief" does.

## Confidence
None.

## Removed body (verbatim)
```
Text verified verbatim against the vendored file, a
raw djvu OCR scan, with one mechanical correction against a visible
scan artifact: "1 do not deny" corrected to "I do not deny" (a capital
I misread as the numeral 1 by the OCR layer - checked directly against
the scan itself, not assumed; "1 5." similarly closed to "15."). A
rare non-Christian, contemporary outside verdict in this world's own
record: immediately after naming the 366 election's death toll (Res
Gestae XXVII.3.12-13, ijc.quote.ammianus-sicininus-massacre), Ammianus
names what he judges was actually at stake - wealth, carriages, and
banquets "surpassing even royal banquets" - and contrasts it,
approvingly, with the plainer provincial clergy. This is a licensed
quotation of that remark (see ijc.source.ammianus-marcellinus); other
records in this world reference the remark's existence without quoting
it directly. Register: etic and
hostile-to-Christian-ambition, not this world's own self-account -
carried as such, not smoothed into agreement with it.
```
The old body held no sentence that only cites the passage, so the body is empty. The quote checker resolves the file from the source record's `edition` (gate quote-verbatim: 0; this record is verified-via-authority and skipped by that gate anyway).

## Not settled
- `speaker_or_author` (not to be changed) still says "a pagan historian's outside verdict on the 366 election's stakes". "Pagan" rests on the editor's "general belief" (lines 750-752), and "366" on the standard chronology.
- Dates: `use_note.years` 378-391 rests on the standard chronology. Left as it is.

## Round 1 review fixes
Review: `ijc_full_read_review_round1_part12_2026-12-20.md`.

- Finding 1 (blocking), applied in other words. `sources[0].locus`: OLD "Res Gestae XXVII.3.14-15 (cic/texts/ammianus-marcellinus_roman-history_yonge1862.txt, lines 23191-23207); lens note: XIV.9.7, lines 2387-2394, and XXI.16.18, lines 14735-14744". NEW "Res Gestae XXVII.3.14-15 (cic/texts/ammianus-marcellinus_roman-history_yonge1862.txt, lines 23191-23207); XXVII.3.13, line 23185". The clause citing XIV.9.7 and XXI.16.18 is removed; those passages lie outside `ijc.source.ammianus-marcellinus` (`work`: "Res Gestae, Book 27.3"; `claim_guards` names 21.16.18 as not ours to draw on). `modern_lens_note`: OLD "Elsewhere he says a man is a deacon, as the Christians call him, and that synods are what they call their meetings." NEW "He tells his readers that the Basilica of Sicininus is a church of the Christians." Passage: cic/texts/ammianus-marcellinus_roman-history_yonge1862.txt, XXVII.3.13, lines 23184-23185: "in the Basilica of Sicininus, which is a Christian church." The reviewer's "is a Christian church" scored FRE 58.1 for the whole note, below the floor; "a church of the Christians" says the same and scores FK 7.4, FRE 60.2.
- Finding 2, applied as worded. `use_note.means`: OLD "... and contrasts it with plainer, abstemious provincial clergy." NEW "... and contrasts it with some plainer, abstemious priests in the provinces." Passage: lines 23200-23201: "they were to live in imitation of some of the priests in the provinces". (This `means` sentence scored FK 15.5 before and after; the records and regate gates pass it.)
- Finding 4, left for the project lead: `speaker_or_author` still says "pagan"; the field is frozen in this pass.

### Possible widening for the project lead
- cic/texts/ammianus-marcellinus_roman-history_yonge1862.txt, XIV.9.7, lines 2387-2394: Ammianus calls a man "a deacon, as the Christians call him".
- Same file, XXI.16.18, lines 14735-14744: priests going "to and fro to different synods, as they call the meetings".
Both are outside the source record's Book 27.3 scope.

Status stays provisional. No date changed. License line unchanged.
