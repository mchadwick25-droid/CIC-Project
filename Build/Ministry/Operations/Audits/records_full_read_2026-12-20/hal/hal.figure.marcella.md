Sentences read: 6 | supported+fair: 2 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 4 | changed: 1 | held: 1

# hal.figure.marcella

Fields read: bridge_line (3 sentences), dates.born, dates.died, dates.floruit.

## Changes
1. bridge_line sentence 1. OLD: "the widow of the Aventine." NEW: "the Roman widow." Class: RESTS ONLY ON AN UNVENDORED OR EDITOR'S TEXT. "Aventine" stands only in the editor's italic headnote to Ep. 24 (cic/texts/npnf206_jerome-principal-works.xml, line 7079, "Marcella's community upon the Aventine") and in Ep. 47 sec. 3 (line 9224, "Marcella, who has her abode upon the Aventine"), a letter no hal source record registers. Ep. 127 (whole letter, 25933-26400) never names the Aventine. Supported replacement: Ep. 127 sec. 1, lines 25963-25964 ("Marcella the glory of her native Rome") and sec. 2 (25971-25973, widowed within seven months).
2. sources: the Ep. 127 locus now names sec. 1 (25963-25964) and sec. 7 (26177-26188).

## Checked and left as it is
- "Her household was already a circle when Jerome came to Rome." Fair synthesis: Ep. 127 sec. 3 (26041, "Her train was always composed of virgins and widows"), sec. 5 (26096-26109, others followed her example; Eustochium trained "in Marcella's cell"), sec. 6 ("lived the ascetic life for many years") all come before sec. 7 "When the needs of the Church at length brought me to Rome" (26157).
- "Jerome later wrote that after he left, people in Rome, priests sometimes among them, took their disputed questions about scripture to her." Supported: sec. 7, lines 26177-26188 ("after my departure from Rome, in case of a dispute arising as to the testimony of scripture on any subject, recourse was had to her ... many of whom (including sometimes priests) questioned her").

## Held claims
- "of the Aventine" (bridge_line). Searched: every vendored file named by `records/hal/source/*.md` (npnf206 all registered divisions, npnf203, npnf101, npnf102 City of God XVIII.42-44, npnf211 Sulpitius, ANF04, ANF07, Palladius Clarke, Paradise Budge, Philocalia). Only the Ep. 24 headnote and unregistered Ep. 47 carry it. Needed: a source record registering Ep. 47 (or the lead's ruling that the place name may stand).

## Confidence
None.

## Removed body (verbatim)
```
The Tensional-gravity figure (hal.gravity.marcella-authority). Key carried
findings: (1) her household PRECEDES Jerome - the world's own beginning is
his convergence with her already-established circle, not the reverse; (2)
her post-385 standing (clergy consultations, disputing Jerome's own answers
'not for argument's sake but to learn') rests on Ep. 127 ALONE, written by
Jerome after her death for partly self-vindicating purposes (Cain) -
Documented that he claims it, Contested how much independent agency it
reflects (hal.contested.marcella-agency); (3) her authority-mode was found
(twice-reviewed, Doc_01 section 4 / Doc_04) to be the same currency as
Jerome's - personal scriptural credibility voluntarily recognized outside
office - held from a materially independent position; the strand-singular
finding rests on this and stays reopenable only on evidence of a
difference in KIND. The dating of her household's transition to a
formation site deliberately resists false precision (no source gives a
year).
```

## Not settled
- Possible widening for the project lead: Ep. 47 sec. 3, cic/texts/npnf206_jerome-principal-works.xml, lines 9222-9224 ("borrow copies of them ... from our holy sister, Marcella, who has her abode upon the Aventine").
- dates.floruit still says "the Aventine household" and "modern reconstruction"; dates.born "modern reconstruction; no source gives a year" (horizon word and record-talk); dates.died "no independent corroboration" (record-talk). `dates` may not be changed by rule.
- Many records outside this set say "Aventine" (listed in the return message); told one way, they would need the same ruling.

## Round 1 review fixes
- Part 8 finding 1 (blocking), declined after opening the passage. The finding says "after my departure from Rome" stands on line 26176 and that line 26188 begins sec. 8. In cic/texts/npnf206_jerome-principal-works.xml `grep -n` and `sed -n` give line 26177: "Consequently after my departure from Rome, in case of a dispute arising"; line 26187: "whom (including sometimes priests) questioned her concerning obscure"; line 26188: "and doubtful points.</p>" (the end of sec. 7); line 26190: "8. I am told that my place with her was immediately". The range 26177-26188 is exact. The proposed 26176-26187 would start one line early and cut off the last words, so the locus stands.
- Shared matter 4 checked: bridge_line names no house as the place of study, says "priests sometimes among them", and does not say "Aventine".
- dates fields ("Aventine", "Roman clergy", "modern reconstruction", "Gothic sack"; also parts 7, 10 and 13): left for the lead.
