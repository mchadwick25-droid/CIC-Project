Sentences read: 28 | supported+fair: 24 | stretch: 1 | unsupported: 2 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 0

# don.story.passio-donati-sermon

## Changes
1. `text`. OLD: "The account we read is not softened." NEW: "The account we read does not hide what was done, though the preacher says he tells only a little of it, briefly and with restraint." Class: CONTRADICTED. Passage: sermon ch. V, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 454-460: "virginum stupra praetereamus, ab illis sacerdotum Dei dissimulo caedes ... ut etiam ipsi intelligant pauca nos de multo consulto decerpere, et ea breviter ac verecunde proferre".
2. `text`. OLD: "A bishop named Honoratus of Sicilibba felt a tribune's sword graze his throat and lived. Others did not. The sermon says they were killed inside the basilica itself" NEW: "A bishop named Honoratus of Sicilibba felt a tribune's sword graze his throat, though it did not go in. The sermon says others were killed inside the basilica itself". Class: UNSUPPORTED SPECIFIC ("and lived"). Passage: ch. VII, lines 526-528: "Honoratum ... episcopi jugulum tribuni gladius etsi non penetravit, tamen compunxit". The sermon does not say he lived; Mabillon reads the later "memoratus episcopus" who died (ch. XII, line 621) as Honoratus (editor's note, lines 743-748), Monceaux reads two bishops (source record). Neither reading is adopted; the new wording says only what ch. VII says.
3. `text`. OLD: "This is what is read aloud to us every twelfth of March: to a congregation that was not there and cannot check every particular, and reads it anyway, because the day itself is how we have chosen to keep faith with what we believe was done to our own." NEW: "This is what is read aloud to us every twelfth of March. The sermon says such accounts are read each year to honor the martyrs and to build up those who believe. The day itself is how we have chosen to keep faith with what we believe was done to our own." Class: UNSUPPORTED ("was not there and cannot check"; ch. XI, lines 567 and 609, speaks of "quod tunc visum est", what was seen then). Passage for the new sentence: ch. I, lines 247-248: "in honorem martyrum et aedificationem credentium anniversaria solemnitate leguntur".
4. `modern_contrast`. OLD: "it was to make the same conviction happen again in the hearing of people who already held it." NEW: "it was to strengthen the faithful who heard it, and to warn the unwary against being deceived." Class: STRETCH (the sermon names other hearers too). Passage: ch. I, lines 290-299: "incautos appellatione nominis Christiani fallacibus decipi ... fideles commemorando corroborantur, et rudes quosque ad tolerantiam tentationum instigant".
5. `sources[0].locus`: exact lines added. `use_note.status`: reviewed to provisional.

## Checked and left as it is
- Leontius count, Ursatius duke, tribune Marcellinus, Caecilian pressing: ch. II, lines 326-329. Basilica turned to a tavern, feasting: ch. III-IV, lines 341-350. Catechumen boy: ch. XI, lines 612-616. Clubs, hands stretched to the Lord: ch. VI, lines 521-523. Every age and sex, eyes closed, in mid-basilica; bodies buried within its walls: ch. VIII, lines 532-535. Guest bishop from Advocata, water and blood, "catholica" hospitality: ch. XII, lines 621-626.
- `absent_detail` limit "no word from anyone else of the deaths it narrates": Optatus III.4 (cic/texts/optatus_against-the-donatists.txt, line 2030) reports the Donatist complaint that "under Leontius and under Ursacius a very large number suffered wrongfully", and III.5 (line 1832) concedes severity by "the makers of unity"; neither tells these deaths in the basilica. Searched the world's vendored files for Ursacius/Ursatius and Leontius. The limit holds as worded.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Compiled from World-Builds/Donatism/Story-Chunks/donstory001_passio-
donati-sermon.md (Doc_09 story index row donstory001, Tier 3), whose
polished narrative text is carried forward rather than re-derived.

TWO AUTHORITIES DISAGREE AND NEITHER IS ADOPTED - don.core.donatism's
own cautions item 5. Mabillon: persecution circa 340, no author named.
Monceaux: 12 March 317, composition circa 320, an eyewitness Donatist
bishop of Carthage as preacher, possibly Donatus, with Monceaux himself
hesitating on literary grounds because the sermon's tone does not
obviously match the haughty eloquence Optatus attributes to Donatus
later. The relation to don.figure.donatus above records that hypothesis
as a hypothesis; it must never be narrated as this text's settled
authorship.

THE DATE. "a.d. IV Idus Martias" gives the twelfth of March by the
ordinary Roman convention, not the fourth, matching what Doc_02 and
the Registry already carry. That date is the one used here.

HOMONYM, FOUND AT THIS STEP AND NOT PREVIOUSLY FLAGGED ANYWHERE IN THIS
WORLD'S DOCUMENTS: the tribune Marcellinus named in this sermon is not
Flavius Marcellinus, the imperial tribune and notary who presided at the
411 Conference roughly a century later. Both are tribunes named
Marcellinus standing beside imperial coercion of this communion, which
is exactly the shape of confusion don.core.donatism's cautions item 7
already warns about for the two Maximians and the two Optatuses. See
don.figure.marcellinus, which carries the distinction.

`don.dw.what-belonging-cost` cites this sermon's chapter XIII
(the kin-searching-the-dead scene, past this record's own quoted material,
which stops at the Advocata bishop's death) for F5-P's family-cost
question. Confirmed directly against `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`
lines 653-700 (a column-interleaved, difficult scan); not otherwise
integrated into this record's own `text` field, which is left as previously
reviewed and disposed.
```

## Not settled
- Dates: `text` "Every year, on the twelfth of March - the fourth of the Ides of March, in the sermon's own reckoning" (the date stands in Mabillon's admonitio and the sermon's heading, lines 124 and 229); `use_note.years` 317-340 (Monceaux and Mabillon). Left as they are.
- "A bishop arriving from Advocata": whether he is Honoratus (Mabillon) or a second bishop (Monceaux) is contested; the text keeps "A bishop", which takes neither side.

## Round 1 review fixes

Review: don_full_read_review_round1_part15_2026-12-20.md, and matter 11 of FIX_FULL_DON.md.

- Finding 4 (blocking), `sources[0].locus`: applied as worded. OLD "(ch. VII, lines 524-530)" NEW "(ch. VII, lines 526-529)". Line 524 "dabantur." ends ch. VI; line 526 begins "VM. Quamquam Honoratum sanctissimi Scilibensis".
- Finding 11 (non-blocking), `text`: applied as worded. OLD "A bishop arriving from Advocata to see what was happening was killed" NEW "A bishop arriving at Carthage as a guest from Advocata was killed". Passage: ch. XII, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 621-622, "memoratus episcopus ex Abvocatensi oppido Carthaginem hospes adveniens". Locus added (ch. XII, lines 621-624).
- Matter 11 (brief; the reviewer called "read aloud every year" true, but the brief says not to say this sermon itself was read aloud every year). Applied in these fields:
  - `tellable_as` OLD "Every twelfth of March we read aloud the story of a day when soldiers took a basilica" NEW "Every twelfth of March we keep the day when soldiers took a basilica".
  - `text` OLD "The account we read does not hide what was done," NEW "The sermon we preached does not hide what was done,".
  - `text` OLD "This is what is read aloud to us every twelfth of March. The sermon says such accounts" NEW "We preached this sermon for that day, which we keep every twelfth of March. The sermon says such accounts".
  - `modern_contrast` OLD "preached at an anniversary, written to be read aloud again the following year and the year after that." NEW "preached for a day kept each year." Also OLD "That is a different kind of evidence, and a real one - but it is not" NEW "That is a different kind of witness, and a real one, but it is not" ("evidence" is record-talk).
  - `use_note.means` OLD "Every twelfth of March the community heard the sermon's account of soldiers seizing a Carthage basilica in the name of unity and killing worshippers inside." NEW "The sermon, preached for our day each twelfth of March, tells how soldiers took a church at Carthage and killed people at prayer."
  - `narrative_tier_justification` (so the claim does not stand only there) OLD "however often it was read aloud." NEW "however often its day was kept."
  Passages: ch. I, lines 247-248, "in honorem martyrum et aedificationem credentium anniversaria solemnitate leguntur" (acts read on the yearly feast); ch. IX, lines 541-543, "Nam et anniversalis dies religiosa devotione non immerito celebratur" (the day kept each year). Locus for ch. IX added.
- The twelfth of March stays everywhere it stood (dates rule).
- Dates restored: none listed.
