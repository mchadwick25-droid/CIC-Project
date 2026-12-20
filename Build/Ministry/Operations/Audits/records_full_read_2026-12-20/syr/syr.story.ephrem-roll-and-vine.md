# syr.story.ephrem-roll-and-vine

Sentences read: 45 | supported+fair: 41 | stretch: 3 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 0 | changed: 4 | held: 0

## Changes

1. `use_note.means`. OLD: "Two dreams about Ephrem, a roll entrusted to him by angels and a vine from his tongue, appear only in the Syriac Paradise recension and are uncorroborated tradition, not events." NEW: "The Syriac Paradise tells two dreams about Ephrem, a roll from the angels and a vine from his tongue, that the Greek Palladius does not have." Class: false limit ("only in the Syriac Paradise"). A vendored file carries both again: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml prints lines given as Ephrem's own Testament, "There grew a vine-shoot on my tongue: and increased and reached unto heaven ... And the more they were that gathered: the more its clusters abounded" (lines 11800-11812, inside the Introductory Dissertation), and its summary of the later Life tells of an angel bearing "a great roll written on both sides" and saying none was worthy of it "save Ephraim the Syrian" (lines 10895-10910). The new sentence keeps only what is true: the Paradise has them (budge1907 lines 1291 and 1294), Clarke's Greek-based chapter XL has neither (clarke1918 line 471). The "tradition, not events" point stays in `not_for`.
2. `text`. OLD: "and the more they ate, the more the clusters grew, in number and in size." NEW: "and all the time they ate, the clusters grew in number and in size." Class: stretch (added proportional link). Decided by budge1907 line 1294: "all the time they were eating the grape-clusters were increasing both in numbers and in size."
3. `modern_contrast`. OLD: "made in the language of dreams because the institutional language was not available for it." NEW: "made in the language of dreams." Class: stretch (added causal link; no passage).
4. `modern_contrast`. OLD: "That is a claim about what his hymns were for." NEW: "That is a claim about what his words were for." Class: stretch (unsupported specific for this chapter; the chapter speaks of his teaching flowing "like [water from] a fountain" and of "many books, and writings", budge1907 lines 1291 and 1294, not of hymns). The Testament lines that make the leaves his hymns (npnf213 line 11812) have no source record in this world.
5. `use_note.status` reviewed -> provisional (spoken field `text` changed). Paradise locus given exact lines (budge1907 lines 1289-1294).

## Checked and left as it is
- `telling` whole: Paradise as the Syriac version of Palladius of Galatia (budge1907 file header, lines 4-30); the opening dream (line 1291: angels, the roll "written on the inside and on the outside", names reckoned up, "No man is fit to be entrusted with this thing except Ephraim", the old man knowing the words were "of the Holy Spirit"); the closing vine (line 1294); the Greek-based chapter without either (clarke1918 line 471, read whole); the first dreamer unnamed ("ACERTAIN man among the holy Fathers").
- `tellable_as`, `absent_detail` (each limit there is scoped to this chapter and true of it; the quoted "when he was a youth" matches line 1294).
- `not_for` lines: true as guards.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Registered on this world's opening of
cic/texts/palladius_paradise-v1-syriac_budge1907.txt.

THE RECORD IS AS MUCH ABOUT THE ABSENCE AS THE PRESENCE, which is why
sources[] cites the Greek-based Clarke text too, for what it does not
have. A Greek reader of Palladius met a competent ascetic who organized
famine relief and left some writings worth studying. A Syriac reader of
the same chapter met a man the angels selected over every other saint by
name. The two readerships are the two halves of this world's problem
about how it was seen and how it saw itself, and here they are in one
chapter.

The text is at the approved register level: short sentences, everyday words; every claim, name, quote, and hedge is kept.
```

## Not settled
- Ephrem's Testament (vine dream in Ephrem's own voice) and the summarized later Life (the roll vision given to the Solitary, with Ephrem named) are vendored inside cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml (lines 10895-10910, 11780-11812) but have no source record of their own in this world. Possible new source record for the project lead. They bear on two unspoken fields left as they are: `narrative_tier_justification` ("neither is corroborated anywhere") and `confidence.divergence_note` ("not something this world's material settles").
- Dates: `use_note.years` 306-373 (code field). Left.

## Round 1 review fixes

- Finding 1 (blocking, false limit), applied as worded. Field `absent_detail`. OLD: "Nothing says when either was told, or by whom, or whether Ephraim knew of the first one." NEW: "This chapter does not say when either was told, or by whom, or whether Ephraim knew of the first one." Passage: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 11800-11812 (Ephrem's Testament inside the editor's dissertation: "There grew a vine-shoot on my tongue: and increased and reached unto heaven"), which tells the vine dream in Ephrem's own voice, so the unscoped limit was false. The scoped sentence is true of cic/texts/palladius_paradise-v1-syriac_budge1907.txt, Book I ch. lviij, lines 1289-1294 ("It is said concerning him that when he was a youth he saw a dream"; no teller or time named for either vision).
- Ruling on item 1 (Testament without a source record): for the project lead; not acted on.
