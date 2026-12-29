Sentences read: 16 | supported+fair: 14 | stretch: 1 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

# syr.gravity.persecution-endurance

## Changes
1. Field `description`. OLD: "We never blur the two sides." NEW: sentence removed; the two sentences before it ("This holds for the Persian side only. Roman-side Edessa did not suffer as Persia did.") already say the distinction. Class: stretch (a universal "never" about the community's own practice, resting on no passage; a voice rule put in the community's mouth). No passage is needed for the removal; the distinction it guarded stays and stands on Sozomen II.14 (cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 29190-29196, "the martyrs who suffered in Persia during the reign of Sapor ... sixteen thousand") against Theodoret IV.14-15 (cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 13921-13926 and 13976-14001, Barses sent to Aradus; "eighty of them were arrested, and exiled to Thrace").
2. Field `manifestations[2]`. OLD: "the martyr memory: Simeon and his clergy, the named bishops, the years without a head". NEW: "the martyr memory: Simeon and his clergy, the named bishops, the time when the bishops set no head over themselves". Class: unsupported specific (plural "years"; the only duration, "annos circiter viginti", is in the Abbeloos-Lamy editors' footnote citing the Acts, not in Bar Hebraeus's text). Passage: Bar Hebraeus, Chronicon Ecclesiasticum vol. III, entry 13 (Barbaschemin), cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt, lines 2473-2487: "Turn episcopi caput sibi constituere practermiserunt, eo quod illi quos adhuc constituerant omnes occisi fuissent." Locus added to `sources`. The editors' note with the twenty years is at lines 2504-2516.

## Checked and left as it is
- "On the Persian side, faith takes the shape of endurance." Fair synthesis of Aphrahat XXI.23 ("in our days these things happened to us also ... many confess and are slain", cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, Demonstration XXI, lines 27985-27992) with Sozomen II.9-14.
- "Aphrahat writes his later Demonstrations while Shapur II persecutes the church." Aphrahat XXII.25 dates the last twelve, the Persecuted among them, "in the thirty-fifth year of the Persian King" (npnf213, lines 28550-28561); XXI.23 says the persecution is happening "in our days". Sozomen II.9-10 and II.14 name Sapor as the persecuting king (npnf202, lines 28868-28999 and 29190-29196). Fair synthesis. See Not settled for the numeral "II".
- Sozomen II.14 care over the martyrs' names: supported (npnf202, lines 29190-29196), voiced as later tellers.
- "To hold fast under a hostile king is itself a way the faith forms people." Fair synthesis of XXI (litany of the persecuted, XXI.22) and Usthazanes' wish that many "became imitators of his fortitude" (Sozomen II.9, npnf202, lines 28962-28978).
- Roman-side sentences on Valens, Barses and the eighty: supported, Theodoret IV.14-15 at the lines above, voiced as later tellers.
- `manifestations[0]` Demonstration V reads the gathered host through Daniel's visions (npnf213, lines 25018-25060 and 25123-25138): supported.
- `manifestations[1]` XXI composed under persecution: supported (XXI.23).
- `manifestations[2]` Simeon and his clergy (Sozomen II.10, npnf202, lines 28983-28999, "bishops, presbyters, and other clergy"); the named bishops (Sozomen II.13, npnf202, lines 29145-29150): supported.
- `use_note.means` and the three `not_for` lines: consistent with the above; left.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
No body text.

## Not settled
- Dates: `description` "Shapur II" and `use_note.means` "Shapur II's persecution". The king is named Sapor by Sozomen II.9-14; the regnal numeral "II" and the years 337-350 in `use_note.years` rest on the standard chronology and the NPNF editor's note to Aphrahat XXII.25 ("in the years 337 and 344", npnf213, line 28561). Left as is per the addendum.

## Round 1 review fixes

Date to restore 1 and finding 3 (non-blocking), applied together in other words. Field `manifestations[2]`.
OLD (after the pass): "the martyr memory: Simeon and his clergy, the named bishops, the time when the bishops set no head over themselves"
NEW: "the martyr memory: Simeon and his clergy, the named bishops, the years without a head, when the bishops set no head over themselves until after Julian died"
Why other words: the dates rule puts the span "the years without a head" back exactly as it stood at aeb86dcd; the reviewer's finding 3 wording drops that span. I restored the span and kept the pass's sound clause and the reviewer's "until after Julian died", so both the date rule and finding 3 are met.
Passage: cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt, lines 2485-2488 ("Turn episcopi caput sibi constituere practermiserunt, eo quod illi quos adhuc constituerant omnes occisi fuissent") and lines 2577-2588 ("Cum autem impius Julianus ... interiisset ... jussitque dirutas in Perside ecclesias restitui. Turn episcopi congregati Tamuzam elegerunt atque catholicum ordinarunt"). Matches syr.gravity.authority-ambiguity, `manifestations` ("until after Julian died").
Locus: the Bar Hebraeus entry now reads entries 13-14, lines 2473-2487 and 2577-2588.
Not settled (dates): "the years without a head" (plural years) is the span the project lead is to rule on; Bar Hebraeus carries the gap from Barbaschemin's death to after Julian's death, but gives no count; the count "annos circiter viginti" is the Abbeloos-Lamy editors' footnote.
`manifestations` is not a spoken field for gravity records (engine/m1/spoken_fields.py), so it is not readability-graded.

Ruling 1: "Aphrahat writes his later Demonstrations while Shapur persecutes the church" is supported (tomus II, lines 8112-8122, "trigesimus sextus Saporis, regis Persae, qui persecutionem excitavit"). The numeral "II" and `years` are the dates question, left for the project lead. No change.
