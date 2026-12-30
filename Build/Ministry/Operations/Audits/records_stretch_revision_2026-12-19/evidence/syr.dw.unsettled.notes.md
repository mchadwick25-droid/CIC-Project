# Notes: syr.dw.unsettled

## Removed body commentary
Verbatim from the current record body:

> The final sentence's evaluative turn stays inside the world's own raza/shrara logic and imports no modern frame. No internal divergence is invented. syr.dw.decides dates the synod 'at the very end of our years'; this record says 'after our own time'.

(The last sentence was already stale: the record's text says "at the very end of our years".)

## Held claims
- None held for want of a readable source. The two unvendored sources (Koltun-Fromm, GEDSH) are dropped; their claims are either re-sourced from vendored primary text (the one-sided dispute: Aphrahat XXI, XVII, XXII.25; the contested primacy: Aphrahat XIV.25 and the 410 Canon XXI) or not voiced (Papa, see syr.term.catholicos notes).

## False limits corrected / untested limits dropped
- "We hold no word from anyone among us who was troubled by that." Not shown false, but not testable from what I could read (the vendored Syriac corpus was not read whole). Dropped per the brief.
- tensions "no internal voice of dissent from the harshness survives": same; reworded as a guard ("Any voice among us that objected ... would have to come from our own writings. We do not invent one.").
- "only at the very end of our years did a royal synod give the Persian church one head": the "only ... one head" part overreaches the 410 acts themselves, which say the king had already made Isaac head (SYN 16759-16760) and call him catholicos; and later tellers give earlier heads (Sozomen II.9, Bar Hebraeus on Papa). The draft says what the 410 canon does (first seat, head of all the bishops) and that the same canon records bishops seizing authority (SYN 17641-17656).

## Changes forced outside spoken fields
- `sources`: Koltun-Fromm and GEDSH dropped. Kept aphrahat-select with precise loci. Added existing vendored source records: ephrem-nisibene-hymns, aphrahat-demonstrations-parisot, ephrem-prose-refutations. Added the Synodicon Orientale under the PROPOSED id `syr.source.synodicon-orientale-chabot` (see below); if that record is not created, the two 410 sentences must be held.
- `relations`, `retrieval`: unchanged. No `claim_guards` key.
- `use_note.status`: reviewed -> provisional. `use_note.years` kept 315-410; the earliest dated claim now voiced is 344 and nothing pins 315 (it came from the GEDSH primacy material). The lead may prefer 344-410.

## Confidence
- citation_specificity: B -> A. Every voiced claim read this session at a precise locus.
- verification_state: verified-via-authority -> verified-direct. No authority is leaned on; all claims checked in vendored text (conditional on the Synodicon source record being created).
- evidentiary_weight: load-bearing -> load-bearing (unchanged; sole grounding of F6-I with the quote record).
- formation_confidence: Widely Accepted -> Documented. Each sentence stands on the community's own writings (Aphrahat, Ephrem) or the 410 acts. divergence_note stays null (gate met by verified-direct). "In 344" converts the letter's own date (PAR 42450-42454, 42551).

## New source record needed
Same as syr.term.catholicos:
- File: `cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt`
- Edition (header lines 1, 3, 4): "Synodicon orientale ou Recueil de synodes nestoriens, publié, traduit et annoté par J. B. Chabot, d'après le ms. syriaque 332 de la Bibliothèque nationale et le ms. K. VI, 4 du Musée Borgia, à Rome (Notices et extraits ... tome trente-septième)"; "Paris: Imprimerie nationale; Librairie C. Klincksieck"; "1902".
- Rights (header line 5): "Rights: Public Domain (pd-us-by-date: published 1902); the item record carries no rights field"
- Lines used here: 16153-16172 (preamble: eleventh year of Yazdgird, peace restored), 17637-17656 and 17716-17720 (Canon XXI). Window: 410, the last year of the window.
- Suggested id: `syr.source.synodicon-orientale-chabot`.

## Agreement with syr.dw.decides (read, not edited)
records/syr/doctrinal_witness/syr.dw.decides.md says: "And only at the very end of our years did a synod under the king's protection give the Persian church a settled order." and positions "no settled way of deciding disputes stood over the whole church until the synod at the end of our years".
- Timing: AGREE. Both place the synod at the very end of the window under royal protection (draft: "In 410, at the very end of our years, a synod met under King Yazdgird's peace").
- Degree: PARTLY DISAGREE. decides says the synod gave "a settled order". The draft (from SYN Canon XXI) says it set Seleucia-Ctesiphon first and named its bishop head of all the bishops, and that the same canon records bishops each seizing authority. "Settled order" claims more than the canon shows; the 424 synod (outside the window) shows the head still contested. decides' locus for this rests on Bar Hebraeus's Isaac entry and Socrates VII.8, not on the synod's own acts.
- 344 letter: AGREE in substance (decides: the sage "drafted a letter in the name of assembled bishops and clergy ... in the year 344 to the church of Seleucia and Ctesiphon ... warns its leaders against pride, envy and quarreling"; PAR XIV.1, XIV.13, XIV.25, XIV.50 bear this out).
- Not checked by me: decides' "They say the persecution left the chief seat empty for about twenty years. Some count it longer." (cited to Bar Hebraeus's editors' note) and "one of them sat at the great council of Nicaea".
- Parallel-paths framing: decides' "There were teachers whose word carried because their teaching held" and position "teaching authority ran alongside office" repeat the scheme this draft and the authority-lived draft drop.

## Consistency across the three drafts
- Bishops: all three say bishops led and were loved (Nisibene Hymns), and that rank troubled the clergy in 344 (PAR XIV.25).
- The vow: authority-lived and unsettled say the vowed men and women had a calling/honor of their own (Dem VI); neither makes the vow a path to authority.
- 410: catholicos and unsettled say the synod of 410 set Seleucia-Ctesiphon first and called its bishop head of all the bishops (and catholicos); authority-lived does not voice 410 beyond its not_for guard.

## Sibling records repeating a changed claim (not edited)
- records/syr/demonstration/syr.demo.unsettled.md, lines 37-40: "Office, vow, and teaching ran side by side for as long as our own writings run. In the end a royal synod gave the Persian church one head. We had not settled it ourselves." / "Our argument with the Jews was real and local, and we saved only our own side of it. We still hold page after page of bitterness, with no answering voice kept. We hold no word from anyone of our own who was troubled by that. Our polemic flattened neighbors into nothing more than demons'"
- records/syr/demonstration/syr.demo.someone-like-me.md, line 30 locus "the anti-Jewish material: real, local, one-sided, no answering voice preserved" and line 50: "We saved only our own side of it. No answering voice was kept. We hold no word from anyone of our own who was troubled by that."
- records/syr/voice_craft/syr.voice.craft.md, line 54: "against the Jews, kept in some of our own letters, stands entirely one-sided. No answering voice from them was kept"
- records/syr/doctrinal_witness/syr.dw.decides.md (see above).

## Open questions for the project lead
- Is "We tell these things plainly." acceptable as the closing line? It carries no historical claim; the old causal clause ("We love our own, and so") was cut as an added link.
- The 410 acts call their assembly the first held "in the land of the Persians" (SYN 16088-16089), while Bar Hebraeus tells of eastern bishops convening against Papa nine years after Nicaea (BH3 1864-1865). I did not voice either "first". Do you want the record to mention that our tellers disagree?
