# lpc.witness.scripture-above-councils

Record: records/lpc/doctrinal_witness/lpc.witness.scripture-above-councils.md. Report lead: Build/Ministry/Operations/Audits/records_stretch_reach_check_2026-12-19/.

## 1. Changes
- `text`. OLD: "Cyprian, arguing a different dispute a century and a half earlier, held a kindred conviction." NEW: "Augustine wrote this against people who held up Cyprian's letters. Cyprian had argued the other side of this same dispute, over the baptism of heretics. Yet he too would not let custom stand against truth." Class: contradicted (different dispute) plus unsupported specific (a century and a half). Passages: cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 11301, On Baptism II.3.4: "You are wont, indeed, to bring up against us the letters of Cyprian, his opinion, his Council"; line 13135, V.23: "Cyprian writes also to Pompeius about this selfsame matter"; cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, line 39049, the div title of Ep. LXXIII: "To Pompey, Against the Epistle of Stephen About the Baptism of Heretics." Neither locus gives a date, so the span of years is dropped.
- `positions[1]`. OLD: "Cyprian said something with the same shape, a century and a half before." NEW: "Cyprian stood on the other side of this same dispute, over the baptism of heretics. Augustine wrote those words against people who held up Cyprian's letters." Class: unsupported specific and contradicted framing; same passages.
- `tensions[0]`. OLD: "Our bishops and councils exercised real, binding authority in their own right, over real disputes." NEW: "Our bishops and councils held real authority over real disputes. Yet a later council could correct an earlier one, and scripture could not be corrected that way." Class: stretch (added claim). Passage: npnf104 lines 11301-11310: bishops' letters "liable to be refuted ... by the authority of Councils", provincial councils "must yield ... to the authority of plenary Councils", and "even of the plenary Councils, the earlier are often corrected by those which follow them".
- `text`, last sentence. OLD: "Our bishops and councils held real authority of their own, over real disputes among us." NEW: "Our bishops and councils held real authority over disputes among us." Class: same stretch ("of their own").
- `use_note.not_for`. OLD: "a claim that bishops and councils had no binding authority" NEW: "a claim that bishops and councils had no authority" (drops the unsupported "binding"). OLD: "a claim that the two bishops argued the same dispute" NEW: "a claim that the two bishops stood on the same side of the baptism dispute". Class: the old guard forced the contradicted claim.
- `sources[0].locus` (On Baptism II.3.4): now says the chapter is written against those who bring up Cyprian's letters and council on baptism. `sources[1].locus` (Ep. 73): now names the letter, SS2 (lines 39108-39120, "Whence is that tradition? Whether does it descend from the authority of the Lord and of the Gospel, or does it come from the commands and the epistles of the apostles?", which carries "tested against the Lord's own word" in `positions[1]`) and SS9, line 39328 "custom without truth is the antiquity of error", with exact lines.
- `use_note.status`: reviewed to provisional.
- Agreement with lpc.witness.tradition-tested-by-apostolic-warrant: both records now say one dispute, the baptism of heretics, with Cyprian and Augustine on opposite sides, Augustine later, and no year span.

## 2. Checked and left as it is
- `positions[0]` (canon confined within its own limits; letters corrected by a wiser voice, by councils, by later councils): npnf104 lines 11301-11310.
- `use_note.means` ("custom with no truth is just old error"; "Scripture above all bishops and their meetings"): line 39328 and lines 11301-11310.
- Opening of `text`, "Scripture stood above our bishops' own writings, but it was not our only authority": councils carry authority in the same passage, lines 11301-11310.

## 3. Held claims
- "a century and a half" (in two fields): no date in either cited passage. A dated passage in a vendored lpc text would be needed to restore it.

## 4. Confidence
None. The report called `verified-direct` overstated because the framing contradicted the passage; with the framing corrected, every claim stands on the passages named, so the mark is now true and is kept.

## 5. Removed body (verbatim)
```
Grounded directly in On Baptism II.3.4 and Cyprian, Epistle 73, SS9 -- both verified against the vendored XML at the line numbers above. Answers F2-T's first question (whether scripture stood above our bishops' own authority) directly, qualified rather than flatly affirmed: On Baptism V.23 elsewhere accepts unwritten, universally-held custom as carrying real apostolic authority too, so scripture is not this world's only authority in an unqualified sense. Together with lpc.witness.days-before-the-sun, this fully answers F2-T.
```

## 6. Not settled
None.

## Round 1 review fixes

Review: lpc_stretch_fix_review_round1_part2_2026-12-20.md.

- F7 (non-blocking), applied as worded, in `positions[1]` and `text`, inserted right after "Custom without truth, he wrote, is only the old age of error.": "Augustine agreed that truth comes before custom. But he held that the custom Cyprian opposed had truth on its side." Class: one-sided summary.
  - Passage: cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, On Baptism IV.5.8, lines 12115-12118, after quoting Cyprian against custom: "This is clearly true, since reason and truth are to be preferred to custom. But when truth supports custom, nothing should be more strongly maintained."; On Baptism V.23, line 13141: "but the custom, which is opposed to Cyprian, may be supposed to have had its origin in apostolic tradition".
  - New source entry: Book IV, Chapter 5, SS8 and Book V, Chapter 23, lines 12115-12118 and 13141.
