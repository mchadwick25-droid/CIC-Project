# Notes: alx.dw.councils

## Removed body commentary
```
The councils cell, grounded in the world's own decision-practice range.
```

## What changed (summary)
- The staged scheme ("first the teachers, then the bishop, and at the end the council"; "decision migrated"; "Early on ... In the middle years ... At the end") is gone from text, positions and use_note. The record now tells cases the sources tell: Demetrius and Origen (Eusebius VI.3, VI.8), Dionysius answering a charge by letter (De Decretis 25), Dionysius at Arsinoe (Eusebius VII.24), Nicaea (De Decretis 3, 19-20, 25; Ad Afros 1-2), and the emperor's summons and edict as a later account (Socrates I.8).
- "Authority went to proven wisdom" removed (no passage).
- "Our best picture" (ranking) and "the same power with an empire behind it" (added link) replaced by "two pictures", each on its own sources.
- "The churches took Nicaea's authority as their own shared mind" is now Athanasius's claim, attributed to him (Ad Afros 1; De Decretis 25), not the community's flat fact.
- The De Decretis tension now says what De Decretis says the council did and why (guard the handed-down sense against the Arians' evasions); "fenced existing worship" dropped ("worship" is not De Decretis's word). The tension no longer quotes the participant's question in quote marks (at verified-direct every 3+ word quoted span is machine-checked against vendored text).
- "answered by the council's own participant" dropped: no passage read in De Decretis says Athanasius was present at Nicaea (the source record's body asserts it). The tension now names Athanasius without calling him a participant.
- "never resolved which was its true face" (unshowable limit) dropped; replaced by what Athanasius himself said about force (Ad Afros 2).
- New in text: Dionysius's letter to Dionysius of Rome (De Decretis 25) and Coracion giving up the teaching (Eusebius VII.24.9), both located and quoted in evidence.md.
- use_note.not_for: the schema allows at most 4 items. Added "a staged history ..." and dropped "the Nepos exchange in Dionysius's own words", which `retrieval.prefer_instead` already routes to alx.quote.dionysius-nepos. Two other not_for items were reworded for the readability bar with the same meaning.
- sources: "whole work" replaced by precise loci; the Eusebius VI.8 locus no longer carries the McGiffert-note sentence (etic editor matter; the not_for guard keeps the point). Added alx.source.athanasius-ad-afros and alx.source.socrates-historia-ecclesiastica (both existing alx source records). Socrates's own source record limits him to "figure testimonia"; this use (the summons and the edict) goes past that scope. The project lead may want to widen that record's `work` line or keep the emperor claims out.
- retrieval, relations (none), claim_guards (none): unchanged.
- use_note.years: 180-352 -> 180-369. The added Ad Afros claims (the whole world agreed to Nicaea; force blamed on the later synods) are from a letter the alx source record dates c. 369 (the edition's introduction, lines 60434-60436, puts it between 368 and 372). use_note.status -> provisional.

## Counts (text, positions, tensions, use_note.means)
- SUPPORTED: 7 (Demetrius/ordination; Dionysius teacher then bishop; Arsinoe; patient public argument; loved the man, honored truth more; Nicaea bishops from everywhere; not_for guards)
- SUPPORTED by a later account only: 2 (emperor called it; backed with force, narrowed to Arius's exile)
- FAIR SYNTHESIS: 3 (books/letters/lectures as means; "shared mind" as Athanasius's claim; "fenced")
- STRETCH: 9 (staged opener; "early on"; "proven wisdom"; "middle years"; "at the end"; "best picture"; "same power"; positions[0] migration; use_note.means scheme)
- UNSUPPORTED: 1 ("never resolved")
- CONTRADICTED: 0

## Held claims
None held for want of a readable source. Dropped, not held: "Authority went to proven wisdom" (no source states it; it reads as the project's frame from alx.gravity.teacher-bishop-tension).

## False limits corrected
- "the world never resolved which was its true face" (tensions[1]): not a limit any text states; Athanasius does take a side, praising Nicaea and charging his opponents' synods with force (Ad Afros 2, lines 60559-60560 "writing, erasing, and using force"; 60565-60569 "the others were got together by force").

## Confidence
- citation_specificity: B -> A. Every kept claim was read this session at the lines given.
- verification_state: verified-via-authority -> verified-direct. Every remaining claim was checked against vendored text in this pass; quoted spans ("of the essence", "one in essence") match De Decretis 19-20.
- formation_confidence: Widely Accepted -> Documented, with a divergence_note. The cases are documented in vendored texts; the note carries the later-witness status of Socrates and the Athanasius/Socrates fork on who signed.
- evidentiary_weight: load-bearing (unchanged). It is the F1-E councils answer and now rests on direct passages.

## New source record needed
None required by this draft. Option: Eusebius, Life of Constantine III.6-14 (same file as the History, `npnf201_...xml`; header DC.Title "NPNF2-01. Eusebius Pamphilius: Church History, Life of Constantine, Oration in Praise of Constantine"; DC.Rights "Public Domain") would give a contemporary witness that the emperor summoned Nicaea, in place of Socrates. Not used; Socrates quotes VC III word for word at S I.8, lines 2691-2714. Eusebius of Caesarea is not an Alexandrian voice, so it would still be voiced as an outside account.

## Sibling records repeating a changed claim
- records/alx/doctrinal_witness/alx.dw.was-jesus-god.md, use_note.means: "Nicaea's homoousios fenced the worship already given to him rather than voting in a new God." ("worship" is not De Decretis's word.)
- records/alx/term/alx.term.homoousios.md, line 51: "Athanasius, writing decades later, said the opposite: the bishops found no new thing, but fenced what the churches had received." (Fair to De Decretis 25; listed for consistency.)
- records/alx/gravity/alx.gravity.teacher-bishop-tension.md, description: "The teacher's rests on demonstrated wisdom ... At Nicaea the tension tilts toward the office." (Same frame as the removed "Authority went to proven wisdom".)
- records/alx/figure/alx.figure.dionysius.md, bridge_line: "A teacher who became bishop. ... He answered a book against allegory with three days of open, patient argument." (Supported; consistent with this draft.)

## Open questions for the project lead
1. Who signed at Nicaea: Athanasius (De Decretis 3, A lines 26772-26776) says all subscribed, Eusebius and his fellows too; Socrates (I.8, S lines 2950-2969) says Eusebius and Theognis would not sign Arius's deposition and were exiled by edict, recanting later. The draft voices only Arius's exile. Keep it that narrow, or tell both accounts?
2. Socrates's source record scope ("figure testimonia" only) vs this use for the summons and edict.
