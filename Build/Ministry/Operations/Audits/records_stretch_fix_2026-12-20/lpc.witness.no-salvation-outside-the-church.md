# lpc.witness.no-salvation-outside-the-church

Record: records/lpc/doctrinal_witness/lpc.witness.no-salvation-outside-the-church.md. Report lead: Build/Ministry/Operations/Audits/records_stretch_reach_check_2026-12-19/.

## 1. Changes
- `tensions[0]`. OLD: "He did not write of people who never heard of Christ." NEW: "In these words he speaks of heretics, and of a pagan who heard and would not believe. He does not speak here of people who never heard of Christ." Class: uncheckable limit over the whole Cyprian corpus, narrowed to what can be shown. Passages: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 38899-38919 (Ep. LXXII.21, on heretics), 42317-42323 (On the Unity 6), 46246-46253 and 46296-46303 (To Demetrianus 24-25, a pagan who will not believe). Search done: grep of the Cyprian span of anf05 (lines 28000-50000) for "never heard", "not heard", "have not heard", "had not heard", "never known" and "ignoran"; no hit speaks of people who never heard of Christ (line 39878 is in Firmilian's letter, on the Jews' zeal). That search is not a full read of every Cyprian work, so the limit is now stated only for the words this record gives, which is demonstrable.
- `use_note.status`: reviewed to provisional.

## 2. Checked and left as it is
- All quoted words in `positions` and `text` match anf05 at the cited lines (report confirms; spot-checked).
- `claim_guards[0]` already limits itself to the three cited works; left.
- `use_note.not_for[0]` ("a claim that Cyprian wrote about people who never heard of Christ") names a claim this record cannot support; it does not force the speaker to deny a source. Left.

## 3. Held claims
None.

## 4. Confidence
None.

## 5. Removed body (verbatim)
```
Grounded directly in Cyprian, Epistle LXXII to Jubaianus, section 21 (ANF numbering; Oxford and Hartel 73), and On the Unity of the Church, section 6, and To Demetrianus, sections 24 and 25 -- verified against the vendored files at the lines above. The quoted phrases are the ANF English word for word. An ANF editor's bracketed note after "out of the Church," in Epistle LXXII, which says the maxim "has been terribly misunderstood and cruelly abused," is not Cyprian's and is left out. On the Unity of the Church section 6 lies outside sections 4 and 5, the passage whose two recensions are the subject of lpc.contested.de-unitate-recensions. The sources give no date for either passage in this record. To Demetrianus is addressed to a pagan; its two passages are quoted whole, and the sentences after section 24, on bodies kept in infinite tortures, are left out. The Latin of Epistle LXXII is OCR text with misreads.
```

## 6. Not settled
- A quoted span in `tensions[0]` and `text`, "an ever-burning Gehenna will burn up the condemned.", differs in case from the file ("An ever-burning Gehenna"). Pre-existing, outside the report's findings; left unchanged.

## Round 1 review fixes

Review: lpc_stretch_fix_review_round1_part2_2026-12-20.md.

- F5 (non-blocking), applied as worded, `tensions[0]`. OLD "In these words he speaks of heretics, and of a pagan who heard and would not believe." NEW "In these words he speaks of heretics, of those who leave the Church, and of a pagan who heard and would not believe." Class: incomplete summary. Passage: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, On the Unity 6, lines 42316-42320: "Whoever is separated from the Church and is joined to an adulteress, is separated from the promises of the Church; nor can he who forsakes the Church of Christ attain to the rewards of Christ." Now matches the record's own claim_guard ("heretics and those who split from the Church").
- F5 note on the limit search: the reviewer's grep also found Cyprian's Testimonies I.21 quoting Isaiah on nations "which have not heard my name" (anf05 lines 51209 and 51218, under the heading "That the Gentiles should rather believe in Christ", line 51099). That is about the nations coming to faith, not about the fate of those who never heard, so the limit "He does not speak here of people who never heard of Christ" stands for the cited words.
- Ruling 2 (Gehenna quotation): ruled FAIR; no change.
