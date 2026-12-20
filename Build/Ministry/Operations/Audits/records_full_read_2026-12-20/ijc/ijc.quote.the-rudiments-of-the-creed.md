Sentences read: 6 | supported+fair: 3 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 3 | held: 0

## Changes
1. `modern_lens_note`, OLD: "He is saying that a man who has not taken in the Creed is not equipped to read the Testaments at all, and the sequence he has in mind is baptismal rather than academic: 'every one who is to be born again' professes the confession before being baptized, so it is the first thing anyone learns and the frame every later reading happens inside." NEW: "He is saying that a man who has not taken in the Creed is not equipped to read the Testaments at all. The sequence he has in mind is baptismal rather than academic. The Creed is what 'every one who is to be born again' professes, so it comes before the new birth, and Leo calls it the rudiments." Class: STRETCH ("the first thing anyone learns", "the frame every later reading happens inside": ranking and universal) and RESTS ON EDITOR ("before being baptized" stands in the editor's note 249, not in Leo's words). Passages: Letter XXVIII sec. 1, cic/texts/npnf212_leo-great-gregory-great.xml, lines 5140-5151, "who has not even grasped the rudiments of the Creed? And that which, throughout the world, is professed by the mouth of every one who is to be born again"; Letter XVI, lines 4136-4141, where Leo joins being born again to baptism ("sought not the remedy of being born again, desired to be baptized").
2. `modern_lens_note`, OLD: "Asked whether the Bible was the only authority, this world would not have recognized the question: scripture and the confession were not two authorities to rank, they were a text and the mind you had to bring to it." NEW: "Asked whether the Bible was the only authority, Leo does not set scripture and the Creed against each other here. He faults Eutyches for neglecting both. He treats the Creed as what a man must take in before he can learn from the Testaments." Class: STRETCH (universal counterfactual for the whole world). Passages: Letter XXVIII sec. 1, lines 5135-5139 (recourse "not to the prophets' utterances, not to the Apostles' letters, nor to the injunctions of the Gospel"), and sec. 2, lines 5156-5165 ("not wishing to gain the light of knowledge by researches through the length and breadth of the Holy Scriptures, he might at least have listened attentively to that general and uniform confession").
3. `use_note.status`: reviewed to provisional.
4. `sources`: added a second entry for ijc.source.leo-letters (Letter XXVIII secs. 1-2, lines 5135-5165; Letter XVI, lines 4136-4141). License `public-domain` copied from the existing entry. The quoted lines stay first in the first locus.

## Checked and left as it is
- `text` matches the file at lines 5140-5151 (editor's note 249 stripped; the space before the comma is the file's own).
- `modern_rendering` faithful.
- `modern_lens_note` first two sentences; the quoted span "the length and breadth of the Holy Scriptures" matches the file across the page break at lines 5158-5161.
- `use_note.means`, "every baptismal candidate": fair on Leo's own joining of new birth and baptism (Letter XVI, lines 4138-4139).
- `not_for` lines: supported.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Opened for F2-T, served by ijc.term.tomus alone. The instrument ruled this NEEDS READING
and was wrong: the record's locus is 'Ep. XXVIII (npnf212 line 5099)', which names a letter AND a line
number. The classifier's specific-locus pattern had no case for 'Ep.' and none for a bare line
reference, so it read one of the most precise loci in the corpus as vague.

The text carries the source's own space before the comma ("again ,").
No wording is changed.
```

## Not settled
- Not settled: dates. `use_note.years` 449 rests on the standard chronology; left as it is.

## Round 1 review fixes

Review: `Build/Ministry/Operations/Audits/ijc_full_read_review_round1_part16_2026-12-20.md`.

- Finding 1 (blocking), applied as worded, and the pass's second `ijc.source.leo-letters` entry folded into the first (a record cites one source once). `sources`: OLD two entries, the second reading "Letter XXVIII (the Tome), secs. 1-2 (...; cic/texts/npnf212_leo-great-gregory-great.xml, lines 5135-5165); Letter XVI (being born again joined to baptism; lines 4136-4141)". NEW one entry: "Letter XXVIII (the Tome), sec. 1 (cic/texts/npnf212_leo-great-gregory-great.xml, lines 5140-5151); secs. 1-2 (Eutyches turns not to the prophets, the Apostles' letters or the Gospel; he would not search the Scriptures, nor listen to the confession of the whole body of the faithful; lines 5135-5165)". Quoted lines stay first; the first entry's license line is kept as it was. Removed clause: "Letter XVI (being born again joined to baptism; lines 4136-4141)". Scope: `records/ijc/source/ijc.source.leo-letters.md`, `work:` names Ep. 28, 104-106, the Chalcedon-era correspondence, Ep. LIX and Ep. IV ch. II; not Letter XVI. No spoken sentence rested on it.
- Finding 4, applied as worded. `modern_lens_note`: OLD "so it comes before the new birth, and Leo calls it the rudiments." NEW "so it comes before the new birth. Leo speaks of the rudiments of the Creed." Passage: npnf212 lines 5141-5142, "who has not even grasped the rudiments of the Creed?" Readability: FK 5.5, FRE 80.8.

### Possible widening for the project lead
- Leo, Letter XVI (to the Sicilian bishops): `cic/texts/npnf212_leo-great-gregory-great.xml`, lines 4136-4141; joins being born again to baptism ("sought not the remedy of being born again, desired to be baptized").

### Left for the lead
- `use_note.years` (449) and `divergence_note`, unchanged.

Gates: `records ijc` PASS; `regate ijc --base origin/main` PASS; m1_world checks (horizon, quote-verbatim, quote-locus, reading-card, schema-validation, retrieval-negatives-structured, witness-quotation-verbatim, narratability) 0 failures. PyYAML loads.
