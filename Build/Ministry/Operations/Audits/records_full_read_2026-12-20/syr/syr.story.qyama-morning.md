# syr.story.qyama-morning

Sentences read: 32 | supported+fair: 26 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 3 | changed: 6 | held: 3

## Changes
1. Field `text`. OLD: "Doctrine is carried on the tune, stanza answering refrain, until the whole gathering holds the argument by heart." NEW: "Doctrine is carried on the tune, stanza answering refrain." Class: stretch (added effect claim). No vendored passage says the gathering learned the hymns' argument by heart. What stands: Ephrem's hymns carry refrains (Nisibene Hymns, each stanza with "R.", cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml from line 13722), and Sozomen III.16 says Ephrem "composed similar poems in accordance with the doctrines of the Church" on Harmonius's meters (cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 32098-32101).
2. Field `telling`. Same fault, same fix ("The hymn carries the teaching on its tune, stanza answering refrain.").
3. Field `text`. OLD: "The feast this season keeps the Lord's birth and his baptism together, in one observance, as this city then did." NEW: drops ", as this city then did". Class: rests on a later scholar's judgment (Beck's view that Nisibis kept a combined Nativity-Baptism feast, carried only in syr.source.ephrem-epiphany-hymns attribution_status). The one-feast birth-and-baptism keeping itself stands on the Epiphany hymns: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, Hymn II (lines 20137-20160, a hymn "Nearly identical with Hymn XIII. On the Nativity" with the response "To Thee be praise Who in this feast makest all to exult!", singing "His Birth was in the days of the King whose name was Semha") and Hymn X (lines 21133-21160, "His Birth flowed on and was joined to His Baptism").
4. Field `telling`. Same change.
5. Field `absent_detail`. OLD: "The calendar detail (birth and baptism kept together) belongs to pre-363 Nisibis specifically and must not be generalized ..." NEW: "The calendar detail (birth and baptism kept together) must not be generalized to Edessa after the move or to the Persian-side communities." Class: rests on later scholar's judgment (same as 3); the guard against generalizing is kept.
6. Field `text`. OLD: "Pieced together from separate sources," NEW: "Pieced together from separate accounts,". Wording rule (record-talk "sources"); no change of claim.
7. Sources: added syr.source.ephrem-epiphany-hymns with exact lines.

## Checked and left as it is
- Covenanters keep watch, sing psalms and pray; conquer by fasting: Aphrahat Dem. VI.2 (cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 25797-25805, "they are wakeful and vigilant and sing psalms and pray"; "conquer him by fasting"). Men and women unmarried under the vow: Dem. VI.3 (lines 25843-25846, "my beloved solitaries, who do not take wives, and to the virgins who do not marry").
- "before the city was handed to Persia in 363": the cession of Nisibis is told by Socrates (cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, line 11697, "giving up also Nisibis, a city of Mesopotamia"); the year stays per the addendum.
- The harmony read as the Gospel: the Doctrine of Addai has the Diatessaron read in the daily service (cic/texts/addai_doctrine-of-addai.txt, line 65); fair for a declared Tier 4 composite.
- "No single morning like this was written down": true; the record is declared reconstruction.
- use_note.means and not_for: fair (means already names no Nisibis-specific calendar).

## Held claims
- "until the whole gathering holds the argument by heart" (text and telling). Searched: Nisibene Hymns, Nativity and Epiphany hymns, Aphrahat in cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml; Sozomen III.16 and Theodoret IV.26. Would need a passage saying the congregation learned or held the hymns' teaching by heart.
- "as this city then did" (text and telling) and "belongs to pre-363 Nisibis specifically" (absent_detail). Searched: Nativity Hymns (cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml 17505-20027) and Epiphany Hymns (20028-21772) for a place tie, and the whole file for January / same feast; only the editor and the source record's attribution note (Beck) tie the combined feast to Nisibis. Would need an ancient passage placing the combined feast at Nisibis.

## Confidence
None.

## Removed body (verbatim)
No body text.

## Not settled
- Dates: "the years before the city was handed to Persia in 363" (telling), use_note.years 337-363: year from standard chronology; left as they are.
- `tellable_as` fails readability at base (FK 14.4); not changed (not a faulty claim), flagged by regate as pre-existing.

## Round 1 review fixes
- Finding 7 (BLOCKING, `sources` locus for syr.source.ephrem-epiphany-hymns). Applied as worded. OLD: "Hymns II and X: one feast sings of the birth in the days of Augustus, and of the birth joined to the baptism (cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 20137-20160 and 21133-21160)". NEW: "Hymns I-II: in the cycle for the feast of the Epiphany, Hymn I sings the baptism and Hymn II sings the birth 'in this feast'; the cycle's authorship is disputed (cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 20126-20160)". Passages: line 20028, cycle heading "Fifteen Hymns For the Feast of the Epiphany"; line 20130, Hymn I: "The heavens are opened, the waters break forth, the dove is in glory"; lines 20141-20142, Hymn II response: "To Thee be praise Who in this feast makest all to exult!". Hymn X dropped: lines 21157-21160 ("His Birth flowed on and was joined to His Baptism;—and His Baptism again flowed on even to His Death") speak of the course of Christ's life, not of a feast.
- Finding 8 (`absent_detail`, `retrieval.prefer_instead`, `narrative_tier_justification`). Applied as worded, and in the tier justification in my own words.
  - absent_detail OLD: "The calendar detail (birth and baptism kept together) must not be generalized to Edessa after the move or to the Persian-side communities." NEW: "The calendar detail (birth and baptism kept together) is told for this scene only. It must not be told as the practice of every Syriac community."
  - prefer_instead OLD: "post-363 Edessa or the Persian side specifically (the calendar detail does not travel)". NEW: "other places or times (the calendar detail is told for this scene only)".
  - narrative_tier_justification OLD: "the combined Nativity-Epiphany observance: the calendar finding specific to pre-363 Nisibis". NEW: "the combined Nativity-Epiphany observance: the Epiphany hymn cycle, Hymns I-II, whose authorship is disputed". Reason: no vendored hymn text ties the feast to Nisibis (reviewer's search of lines 17505-21772 for Nisibis, Edessa, January); the source record calls the cycle disputed.
- Gate fix (not a finding): `tellable_as` failed readability at the base (FK 14.4, FRE 24.1). OLD: "a typical morning gathering as it would have gone - offered openly as reconstruction, never as a remembered event". NEW: "a typical morning as it might have gone, pieced together and not a day we remember". Same claim; now FK 8.4, FRE 63.7.
- Left for the lead: whether the disputed Epiphany cycle is enough for the Tier 4 calendar detail (review "For the project lead" 3).
