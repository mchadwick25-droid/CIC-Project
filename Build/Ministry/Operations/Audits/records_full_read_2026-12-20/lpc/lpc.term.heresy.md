# lpc.term.heresy

Sentences read: 27 | supported+fair: 19 | stretch: 5 | unsupported: 2 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 9 | held: 0

Read in full against the vendored texts on 2026-12-20. Limits tested by grep over the vendored files named below.

## Changes
- plain_meaning. OLD: "a century and a half apart." NEW: "first with Cyprian and later with Augustine." Class: unsupported specific (interval rests only on editors' dates). Passage: On Baptism V.22, the more perfect way "made manifest, by a plenary Council many years afterwards" (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 13125).
- senses.informational. OLD: "The other answer came a century and a half later". NEW: "The other answer came later". Same class and passage.
- senses.informational. OLD: "The question does not go away between the two answers -- it gets harder, because by the second time it is not one convert at the door but an entire rival hierarchy holding the same towns." NEW: "By the second time it is not one convert at the door. In Augustine's own town two congregations stand divided, and he hopes they may become one." Class: stretch (development story; Augustine says a plenary Council settled the custom in between, V.17 line 12997) and unsupported scale ("entire rival hierarchy", "the same towns"). Passages: Letter XXXIII 4, letters to be "read to the two congregations, in order that they may yet come to be no longer divided, but one" (cic/texts/npnf101_augustine-confessions-letters.xml, lines 26105-26107); Letter XXXIV, "my special charge does not extend beyond the Church of Hippo ... as it affects Proculeianus and myself" (lines 26277-26280). New sources entry (lpc.source.augustine-general-correspondence).
- senses.informational. OLD: "This is the question on which communion is tested hardest, and the one that makes the boundary of the church concrete rather than notional." NEW: "The question tests communion and asks where the edge of the church lies." Class: stretch (ranking).
- senses.translational and meant_here. OLD: "argued at book length by both sides" / "Our two most respected figures answer it". NEW: "argued at length by both sides" / "Cyprian and Augustine answer it". Class: stretch (Cyprian's side is letters and a council, not a book; ranking). false_friend changed the same way for consistency.
- quick_meaning. OLD: "the sharpest question". NEW: "the hard question". Class: stretch (ranking).
- use_note.status: reviewed to provisional.

## Checked and left as it is
- use_note.means and the two answers: supported. Council of 256, "heretics who come to the Church must be baptized and sanctified by the baptism of the Church" (cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 56862-56864); On Baptism I, "it is not indeed rightly given, but yet it is given ... by reconciliation to unity, that begins to be profitably possessed which was possessed to no profit in exclusion from unity" (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 10827-10829).
- "defended against Rome at real cost": Epistle LXXIII, to Pompey, against the letter of Stephen (cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 39049-39065, 39265). Fair.
- "treating him as unquestionably inside the church": supported; On Baptism V.17, the Church "whose root he never left" (line 12997).
- "a rival consecration's validity decides whether the rival's own bishops are bishops at all": fair; On Baptism I, the ordained who depart keep "the sacrament of conferring baptism" (lines 10827-10830).
- evidential count "687 occurrences of 'baptism'": checked, 687 in the treatise with markup stripped (lines 10756-15291).

## Held claims
None.

## Confidence
none changed.

## Removed body (verbatim)
```
Re-derived from Doc_06 SS2.1 (lpclex006, Tier 1, G6 Primary -- 'the question on which communion is tested hardest') and Lexicon-Chunks/lpclex006_heresy.md. CT tag not applied, confirming rather than re-deriving Doc_03's own judgment that this in-world disagreement is not a live scholarly contest in Article 26's sense. Relations: eight terms per this term's own Related-Terms line.
```

## Not settled
- None.

## Round 1 review fixes
- Finding 1 (over-shrink), senses.informational. Old: "In Augustine's own town two congregations stand divided, and he hopes they may become one. The question tests communion..." New: adds after "one." the sentence "The other side has its own bishops and councils, in Hippo and in other towns." Applied as worded. Passages: cic/texts/npnf101_augustine-confessions-letters.xml, Letter XXXIV, lines 26275-26277: "that I should rather go to Constantina, ... because in that town his party was more numerous; or that I should go to Milevis, because there, as they say, they are soon to hold a council"; Letter XXXIV 6, lines 26287-26288 (of Proculeianus in Hippo): "him, who calls himself a bishop of so many years’ standing"; cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, The Correction of the Donatists 7 (30), line 19664: "the conference and disputation which took place between us and their bishops at Carthage". Loci added: Letter XXXIV lines 26275-26277 and 26287-26288 on the general-correspondence source entry; new source entry lpc.source.augustine-correction-of-the-donatists, line 19664.
- Date 5, plain_meaning. Old (pass): "first with Cyprian and later with Augustine." New (restored from ff184f9a): "a century and a half apart."
- Date 6, senses.informational. Old (pass): "The other answer came later, from a man arguing against that very ruling." New (restored from ff184f9a): "The other answer came a century and a half later, from a man arguing against that very ruling."
- No vendored ancient text contradicts either span; whether such spans may be voiced is left for the project lead.


## Round 2 recheck fixes

Applied from the round 2 recheck (reviewer's minimal fix, checked against the lines the reviewer cites), by the build thread:
- OLD: "The other side has its own bishops and councils, in Hippo and in other towns."
  NEW: "The other side has its own bishop in Hippo. It has its own bishops and councils in other towns too."
- OLD: "lines 26287-26288"
  NEW: "lines 26287-26289"
