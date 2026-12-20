Sentences read: 10 | supported+fair: 6 | stretch: 3 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 1 field (4 sentences) | held: 1

Quote `text` checked against cic/texts/npnf101_augustine-confessions-letters.xml, lines 13767-13775 (Confessions IX.7): matches. `modern_rendering` renders it faithfully.

## Changes
`modern_lens_note`. OLD: "A practice with a birthday, which is rare. Congregational hymn-singing is dated here to a specific crisis - a congregation occupying its basilica against imperial troops - and borrowed from the East to keep people from despair through a long occupation. A world asked whether its practices came from the apostles has, in this one case, an honest and different answer: this one started in Milan, in 386, and everyone copied it."
NEW: "A practice with a known beginning. Augustine dates the singing of hymns and psalms at Milan to a specific crisis. The faithful kept guard in their church, ready to die with their bishop. The singing was borrowed from the Eastern Church, to keep the people from wasting away in sorrow through the long watch. A world asked whether its practices came from the apostles has, in this one case, an honest and different answer. This one began at Milan, in 386, after the Eastern manner, and almost all congregations later copied it."
Classes: "which is rare" stretch (frequency); "Congregational hymn-singing is dated here" stretch (the passage dates Milan's practice, taken "after the manner of the Eastern Church"); "against imperial troops" unsupported in this passage; "this one started in Milan" contradicted by "after the manner of the Eastern Church"; "everyone copied it" stretch (Augustine: "many, yea, by almost all of Thy congregations"). Passages: IX.7, lines 13764-13766 ("The pious people kept guard in the church, prepared to die with their bishop, Thy servant") and lines 13770-13775 (the quoted lines). Added a `sources` entry for lines 13764-13766 (same source, license public-domain).
`use_note.status` set from reviewed to provisional.

## Checked and left as it is
- `use_note.means`: lines 13770-13775. Fair.
- not_for lines: guards, no false statement.

## Held claims
- "against imperial troops". Not in Confessions IX.7. Ambrose's letters (npnf210) may tell of soldiers at the basilica, but I did not add that new witness to a quote record.

## Confidence
None.

## Removed body (verbatim)
```
Opened for F4-E and F5-I together. Both were served without a quote, and both cited
this same passage - ijc.dw.ancient-custom for "a practice's beginning honestly dated",
ijc.limit.f5-ordinary-day for "the single congregational interior".

Monica is kept in the excerpt deliberately. The one interior scene this world can offer of ordinary
people at worship has a named woman keeping vigil in it, and cutting to the institution of hymnody
would lose the only person in the room.
```

## Not settled
- Dates: `modern_lens_note` "in 386", `use_note.means` "the 386 vigil", not_for "written about a decade later", `divergence_note` "386" and "a decade later", and `use_note.years` 397-400 rest on the editor's notes and standard chronology; Augustine gives no year. Left as they are.

## Round 1 review fixes
Review: `ijc_full_read_review_round1_part14_2026-12-20.md`.

- Finding 1 (blocking), applied as worded. `modern_lens_note` OLD: "A world asked whether its practices came from the apostles has, in this one case, an honest and different answer. This one began at Milan, in 386, after the Eastern manner, and almost all congregations later copied it." NEW: "A world asked where its practices came from can, in this case, say when one came to Milan. It began there in 386, after the Eastern manner, and almost all congregations later copied it." Passage: Socrates HE VI.8, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 17764-17781: "Ignatius third bishop of Antioch in Syria from the apostle Peter, who also had held intercourse with the apostles themselves, saw a vision of angels hymning in alternate chants the Holy Trinity ... whence it was transmitted by tradition to all the other churches." Augustine IX.7 (`cic/texts/npnf101_augustine-confessions-letters.xml`, lines 13770-13775) says only "after the manner of the Eastern Church". The year "386" stays under the dates rule.
- Finding 2 (non-blocking, over-removal), applied as worded. `modern_lens_note` adds after "ready to die with their bishop.": "Soldiers surrounded the church." New `sources` entry `ijc.source.ambrose-epistles`, locus "Ep. XX.11, the basilica surrounded by soldiers (cic/texts/npnf210_ambrose-select-works-letters.xml, lines 41559-41560)", license public-domain (the value every other ijc entry for that source carries). Passage: Epistle XX to Marcellina (div at line 41434), lines 41559-41560: "Before day when I left the house the basilica was surrounded by soldiers." Inside the source record's scope ("Ep. 20 (to Marcellina, the 386 basilica siege)"). Paulinus 13 (`cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt`, lines 3613-3614) also: "even an army under arms was sent to guard the doors of the church".
- Brief rule "never add a second entry for a source the record already cites": the pass had added a second `ijc.source.augustine-confessions` entry. Merged into the first entry's locus, quoted lines kept first. OLD second entry locus: "Confessions IX.7, the people keeping guard in the church, ready to die with their bishop (cic/texts/npnf101_augustine-confessions-letters.xml, lines 13764-13766)". NEW first locus: "Confessions IX.7, on the Milan basilica standoff of 386 (cic/texts/npnf101_augustine-confessions-letters.xml, lines 13767-13775); the people keeping guard in the church, ready to die with their bishop (lines 13764-13766)". Nothing removed from what is cited.
- World rule (Eastern singing; Paulinus 13 says antiphons began at Milan then), applied in my own words. `use_note.not_for` line 2 OLD: "a claim that the singing described was antiphonal in form". NEW: "a claim that Augustine here says the singing was antiphonal in form". Why: the old guard would deny Paulinus 13, lines 3622-3623: "At this time antiphons, hymns, and vigils began first to be practiced in the church of Milan." Augustine IX.7 does not name the form, so the new guard is true.
- Scope check: Confessions loci lie in Book IX ch. 7 (division at line 13741). No Book 8 citation. No passage outside scope added.

Possible widening for the project lead: none from this record.
Left for the lead: `divergence_note` ("386", "a decade later"), `use_note.years` 397-400, `formation_confidence`; the word "modern" in the field name only (no "modern" in the note's words). Retrieval line "participant asks where a practice like hymn-singing actually came from" left (no concrete fix given).
Gates: records PASS; regate PASS; m1_world horizon, quote-verbatim, quote-locus, reading-card, schema-validation, retrieval-negatives-structured, witness-quotation-verbatim, narratability: 0 failures.
