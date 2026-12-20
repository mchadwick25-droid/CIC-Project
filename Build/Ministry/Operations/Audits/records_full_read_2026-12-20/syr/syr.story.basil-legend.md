# syr.story.basil-legend

Sentences read: 38 | supported+fair: 26 | stretch: 4 | unsupported: 2 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 6 | changed: 8 | held: 2

## Changes

1. `text`. OLD: "But it does not hold up. The praise of a 'Syrian' in Basil's own writings, which the tradition built on, may well be about another man entirely. The meeting is judged legend." NEW: "But Basil's own writings never name Ephrem. They praise only an unnamed Syrian. Jerome, Palladius and Sozomen write of Ephrem, but none of them tells of a meeting." Class: rests only on unvendored scholarship (the mistaken-identity thesis and the claim that the legend was built on Basil's passage; no vendored text says either). Decided by: cic/texts/npnf208_basil-letters-select-works.xml, lines 16726-16737 (Hexaemeron II.6: "that of a Syrian, who was as ignorant in the wisdom of this world as he was versed in the knowledge of the Truth", no name given; the whole file has no "Ephr" except a modern editor's footnote at line 16730); Sozomen III.16, npnf202 lines 32040-32170 (admiration, no meeting); Jerome De viris 115, npnf203 lines 41536-41552 (no meeting); Palladius XL, clarke1918 line 471 (no meeting).
2. `text`. OLD: "Ephrem's fame did reach the Greek church in his own century - the historians record Basil's admiration of him." NEW: "Ephrem's fame did reach the Greek church in his own century. A Greek historian tells of Basil's admiration of him." Class: stretch (plural for one; only Sozomen III.16 tells it; Theodoret IV.26, npnf203 lines 15037-15065, does not mention Basil). Also removed a dash used as sentence punctuation.
3. `text`. OLD: "And his service as a deacon is attested on its own, without any journey." NEW: "And Jerome and Palladius both call him a deacon of the church at Edessa, with no journey told." Class: record-talk ("attested") made concrete. Decided by: Jerome De viris 115 ("Ephraim, deacon of the church at Edessa", npnf203 line 41540); Palladius XL ("Ephraim, the deacon of the Church of Edessa", clarke1918 line 471).
4. `telling`, paragraph 2. OLD: "A later age built a meeting on a passage in Basil's own writings. There Basil credits..." NEW: "In his own writings, Basil credits..." Class: added causal link resting on unvendored scholarship. Held (see below).
5. `telling`, paragraph 3. OLD: "Later tradition took that Syrian to be Ephrem. Basil never names him, and he may well be another man, Eusebius of Emesa. The meeting itself is a later legend." NEW: "Basil never names him. Jerome, Palladius and Sozomen write of Ephrem, but none of them tells of a meeting. The meeting is a story of later tellers." Class: unsupported specific (Eusebius of Emesa) and claims resting only on unvendored scholarship or a modern editor's footnote. Same passages as change 1.
6. `use_note.means`. OLD: "A later Life tells that Basil ordained Ephrem deacon, a legend resting on mistaken identity; only Basil's admiration and Ephrem's diaconate are independently attested." NEW: "A later Life says Basil made Ephrem a deacon, but Jerome and Sozomen tell of no such meeting." Class: rests on unvendored scholarship (mistaken identity); record-talk. Same passages.
7. `modern_contrast`. OLD: "once told the identification is mistaken" / "keeps the legend precisely because it names its own error" / "the wider church's most honored bishop". NEW: "once told that Basil never names his Syrian" / "keeps the legend with its correction attached" / "a great bishop of the wider church". Class: unvendored claim; ranking stretch ("most honored"; Sozomen III.16 calls Basil "the most eloquent man of his age", not most honored).
8. `use_note.status` reviewed -> provisional (spoken fields changed). `sources`: Sozomen locus given exact lines; added loci for syr.source.basil-hexaemeron (npnf208 lines 16726-16737), syr.source.jerome-de-viris (npnf203 lines 41536-41552) and syr.source.palladius-lausiac-history (clarke1918 line 471).

## Checked and left as it is
- "Ephrem's fame reached the Greek church in his own century" and "Sozomen ... writes that Basil greatly admired him and was astonished at his learning": Sozomen III.16, npnf202 lines 32061-32068 ("translated into Greek during his life"; "a great admirer of Ephraim, and was astonished at his erudition").
- "Basil later became bishop of Caesarea in Cappadocia": Sozomen III.16 line 32065 ("subsequently bishop of the metropolis of Cappadocia"); Socrates names "Basil of Cæsarea" (npnf202 lines 13856-13868).
- "Palladius of Galatia": Lausiac History, clarke1918 line 4 (file header) and line 423 ("a stranger who started out from Galatia").
- Basil's unnamed Syrian, worldly wisdom and knowledge of the Truth: npnf208 lines 16726-16732.
- `absent_detail` left: Basil's admiration and the diaconate by Jerome and Palladius are as above.
- Limit test for "Basil's own writings never name Ephrem": searched all of cic/texts/npnf208_basil-letters-select-works.xml for "ephr" (one hit, a modern editor's footnote at line 16730). Limit test for "none of them tells of a meeting": read Sozomen III.16 whole (npnf202 lines 32040-32170), Jerome De viris 115 whole, Palladius XL whole (clarke1918 line 471), the Syriac Paradise ch. lviij (budge1907 lines 1289-1294).

## Held claims
- "A later age built a meeting on a passage in Basil's own writings" and "Later tradition took that Syrian to be Ephrem": no ancient vendored text says the Life drew on Basil's passage. Searched npnf208, npnf202, npnf203, npnf213, clarke1918, budge1907, Bar Hebraeus vol. 3. Only modern editors' notes (npnf208 line 16730; npnf213 lines 11143-11160) discuss who the Syrian was.
- "he may well be another man, Eusebius of Emesa" and "a legend resting on mistaken identity": no vendored file ties Basil's Syrian to Eusebius of Emesa (searched every vendored file named by records/syr/source/*.md for "Emesa"). Needs a source record for the modern scholarship the tier justification names.

## Confidence
None.

## Removed body (verbatim)
```
Re-derived from syrstory008 (Tier 3, mistaken-identity finding
carried at the legacy review's verified confidence). Sozomen III.16's
Basil-admiration notice is the vendored kernel. Never offered
unprompted (retrieval discipline below); canon_cells empty by the
same logic.

The text is at the approved register level: short sentences, everyday words; every claim, name, quote, and hedge is kept.
```

## Not settled
- The legend's own content (vision, journey to Caesarea, no common language, ordination by Basil) rests only on syr.source.ephrem-vita-tradition (unvendored). Kept because the record is declared Tier 3 and every such sentence is attributed to the later Life. A modern editor's summary of the Life is vendored at cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 10968-11131 (Gwynn's Introductory Dissertation); it shows the Life gives Ephrem an interpreter and has him speak Greek after the ordination, which sits a little apart from "no common language ... recognized each other in the Spirit". Not voiceable as an editor's word; listed for the project lead.
- The same dissertation (npnf213 lines 10622-10624, 11143-11160) treats the Basil visit as authentic and the Syrian as Ephrem. This is a modern editor's judgment against the record's Tier 3 "mistaken identity" justification, which itself rests on unvendored scholarship. The `narrative_tier_justification` (not spoken) still names Eusebius of Emesa.
- `tellable_as` fails readability (FK 12.3, FRE 33.7) at the base and is unchanged; the sentence is supported, so it was left.
- Dates: `telling` "a Greek historian of the next century" (Sozomen's century; rests on standard chronology). `use_note.years` 340-373 (code field).

## Round 1 review fixes

- Finding 5 (non-blocking, record-talk), applied in other words. Field `absent_detail`. OLD: "The genuine kernel (Basil's recorded admiration; the diaconate attested by Jerome and Palladius) stands apart from it." NEW: "Apart from it, Sozomen tells of Basil's admiration, and Jerome and Palladius both name Ephrem a deacon of Edessa." The reviewer's "What is true apart from it: ..." put ": " inside a plain YAML scalar and broke parsing, so the opening was reworded; the claims are the reviewer's. Passages: cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, Sozomen III.16, lines 32065-32066 ("Basil ... was a great admirer of Ephraim, and was astonished at his erudition"); cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, Jerome De viris 115, lines 41540-41541 ("Ephraim, deacon of the church at Edessa"); cic/texts/palladius_lausiac-history_clarke1918.txt, ch. XL, line 471 ("Ephraim, the deacon of the Church of Edessa").
- Rulings items 1-4: item 1 judged fair; items 2-3 (Gwynn's view; `tellable_as` readability, FK 12.3 / FRE 33.7, unchanged from base) and the Eusebius of Emesa line in `narrative_tier_justification` are for the project lead; item 4 dates left.
