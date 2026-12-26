Sentences read: 6 | supported+fair: 3 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 2 | changed: 2 | held: 1

# alx.figure.didymus

Read whole. Searched every vendored file named by this world's source records for "Didymus" with "school", "catechet", "head", "teacher", "master".

## Changes
- `bridge_line` sentence 1: OLD "A blind teacher of Alexandria, remembered as heading the school."; NEW "A blind teacher of Alexandria." Class: RESTS ON A TEXT WITHOUT A SOURCE RECORD. The headship is not in Palladius IV (cic/texts/palladius_lausiac-history_clarke1918.txt, line 211), Jerome 109, or Socrates IV.25 (cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 13797-13852). It is in Sozomen III.15 (same npnf202 file, line 31950: "an ecclesiastical writer and president of the school of sacred learning in Alexandria"), but Sozomen has no source record in this world, and the npnf203 editor's note at line 44086 is an editor's. Held.
- `bridge_line` sentence 3: OLD "He was among the last great voices of that tradition."; NEW "Later tellers say he was held a great bulwark of the true faith against the Arians." Class: STRETCH (ranking plus an unsupported "last", a development story no source sets out). Decided by Socrates IV.25 (npnf202, lines 13848-13852): "Didymus was then regarded as the great bulwark of the true faith, answering the Arians". Voiced as later tellers because Socrates writes after the community's own time. Added `sources` entry Socrates IV.25 lines 13804-13852.

## Checked and left as it is
- "He took in Scripture through hearing and memory.": Socrates IV.25 (lines 13806-13822) "what he could not learn by seeing, he was enabled to acquire through the sense of hearing ... he so treasured up in his mind these branches"; "so well acquainted with the Divine oracles". Fair.
- `dates.born` and `dates.died`: Palladius IV "He was 85 years old when he died" (line 211). Supported.

## Held claims
- "remembered as heading the school" (bridge_line). Searched: anf02, anf04, anf06, anf08, anf09, npnf201, npnf202 (Socrates part), npnf203 (Jerome, On Illustrious Men), npnf204, npnf214, palladius_lausiac-history, palladius_paradise-v1-syriac, origen Philocalia and Romans. Needed: a source record for Sozomen's Ecclesiastical History (III.15, npnf202 line 31950).

## Confidence
None.

## Removed body (verbatim)
```
Three independent testimonia (Palladius eyewitness; Jerome, who studied
under him briefly, pre-quarrel; Socrates later) replace the prior
build's UNVERIFIED encyclopedia dating - exactly the repair the corpus
scrub predicted, re-verified here by direct read. HIS OWN WORKS are the
world's sharpest source absence (Tura papyri, 1941; no PD English can
exist): the late-horizon teaching
tradition speaks through testimonia about its teacher, not through him.
That absence is honest_limit material wherever a canon cell leans on it.
Posthumous note, out-of-horizon: his 553-era condemnation-by-association
does not exist for this world's voice.

floruit and bridge_line attribute the school-headship/tenure claim to
"later tradition" rather than to the three primary loci cited, since none
of them makes that claim directly. Palladius Lausiac IV calls him "the
blind author" and describes four visits over ten years, with no
school/tenure claim; Jerome De Viris 109 lists his works and his age ("has
already passed his eighty-third year"), no school/tenure claim; Socrates
HE IV.25 is a full chapter (npnf202 lines 13797-13852: his blinding in
childhood, his mastery of grammar, rhetoric, dialectics, arithmetic, and
music, his three books on the Trinity, his commentaries on Origen's De
Principiis, and Antony's "gnats and flies" saying to him) - substantial,
but likewise with no school/tenure claim anywhere in it. The only vendored
text calling Didymus "head of the catechetical school" is an NPNF editor's
introductory note (npnf203, line ~44086: "He was a pupil both of Didymus,
then head of the catechetical school"), not a primary source, and it is
not cited by this record. This keeps the record honest about what its
sources establish (his blindness, his interpretive gifts, his lifespan)
versus what is traditional/editorial.
```

## Not settled
- Possible new source record for the lead: Sozomen, Ecclesiastical History, in cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml (III.15 at line 31946 calls Didymus "president of the school of sacred learning in Alexandria"). With it, the held clause could return as later tellers' word.
- `dates.floruit` still says "remembered by later tradition as heading the catechetical school in its final line" and "until his death in 398". It is a dates field, so not changed; the same Sozomen source would carry the headship.
- Dates: `born` "c. 309-313" and `died` "c. 398" rest on arithmetic from Jerome's writing date and Palladius's age; left under the dates rule.

## Round 1 review fixes

Review: alx_full_read_review_round1_part9_2026-12-20.md.

- Finding 3 (non-blocking): the headship clause in `dates.floruit` rests on Sozomen III.15 (npnf202 lines 31953-31954), which has no alx source record. The fix is a `dates` field change or a new source record; both are the lead's. Not applied; record unchanged in this round.
