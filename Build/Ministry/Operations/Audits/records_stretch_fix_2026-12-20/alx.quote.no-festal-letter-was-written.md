# alx.quote.no-festal-letter-was-written

Named in alx.dw.empire.notes.md and alx.force.post-nicene-authority-shift.notes.md: modern_lens_note "The Festal Letter was the annual letter ... it went out every year." The Festal Index records many years with no letter (VIII, IX, XII-XIV, XXIX-XXXIII). The revised alx.force.post-nicene-authority-shift now says "Most years he sent a Festal Letter" and "In years when he was exiled or in hiding, the letter often did not go out."

## Changes
1. Field `modern_lens_note`. OLD: "The Festal Letter was the annual letter fixing the date of Easter and instructing the whole Egyptian church; it went out every year." NEW: "Our bishop sent the Festal Letter year by year to the cities and provinces under him, from Pentapolis to the Thebais. It fixed the date of Easter. In years of exile or hiding it often did not go out." Class: stretch (universality, "every year"), contradicted by the Index. Passages: Festal Index heading, cic/texts/npnf204_athanasius-select-works-letters.xml, lines 64063-64069 (div xxv.iii.ii): "The Festal Letters of Athanasius, Bishop of Alexandria, which he sent year by year, to the several cities and all the provinces subject to him; that is, from Pentapolis, and on to Libya ... with the Heptanomis of the upper and middle Thebais". Index XXIX-XXXIII, lines 64362-64409: XXIX "Therefore no Festal Letter was written"; XXX "Athanasius, the Bishop, lay concealed in the city of Alexandria ... neither this year was the Pope able to send a Festal Letter"; XXXI "Neither this year did the Pope write"; XXXII "On this account no [Letter] was written this year"; XXXIII "He was unable to send [a Letter]". Index VIII-IX and XII-XIV (lines 64140-64162, 64189-64223) are the further no-letter years the revised force record cites. "the whole Egyptian church" replaced by the Index's own range.
2. `sources`: added an `alx.source.athanasius-festal-letters` entry for the Index heading and the no-letter years, with exact lines. The verbatim `text` and its locus are unchanged.
3. `use_note.status`: reviewed -> provisional.

## Checked and left as it is
- `text` (verbatim quote): unchanged, per the rules; it matches lines 64366-64369.
- `reading_card.reads_differently_today` ("The yearly letter fixed Easter and taught all Egypt. This year the bishop hid in his own city"): "year by year" is the Index heading's word; Index XXX (lines 64375-64376) says he "lay concealed in the city of Alexandria". Left as is.
- `use_note.not_for[2]` ("a claim that the festal letters stopped for good, rather than for this year") already fits the Index.

## Held claims
None.

## Confidence
None changed.

## Removed body (verbatim)
```
Opened for F3-E, served by alx.dw.empire alone, whose locus reads 'the exile-years
letters' - a body of text rather than a place in one, which is why the instrument ruled this cell
NEEDS READING.

Reading it found something better than a letter: the years the letters were NOT written, recorded in
the corpus's own index. The gap is the evidence.
```

## Not settled
- `modern_lens_note` still says "The emperor doing this was a Christian, forty years after the persecutions ended" and "That is the empire question answered from inside the record". Neither was named by a revision note. The Index entry names no emperor as the actor (it names Georgius; Constantius appears as consul, and Index XXXIII speaks of a "cessation of the persecution against the Orthodox" persecuted "in the time of Constantius", lines 64406-64409). "Forty years" was not checked against a passage. "the record" is record-talk under the voice rules; the regate passed it.
- The open question from alx.dw.empire.notes.md (is the Festal Index acceptable under alx.source.athanasius-festal-letters or should it get its own source record) stands; this record already treats the Index under that source, and the new locus follows suit.


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/alx_stretch_fix_review_round1_2026-12-20.md. Each passage below was opened and read at the lines given before the change was made.

### Finding 1 (blocking): applied in other words
- Field `sources[1].locus`. OLD: "Festal Index, heading and VIII-IX, XII-XIV, XXIX-XXXIII (... years with no letter while the bishop was exiled, in flight or hiding; ... lines 64063-64069, 64140-64162, 64189-64223, 64362-64409)". NEW: "Festal Index, heading and VIII-IX, XXX-XXXIII (... years the Index says no letter went out while the bishop was in exile or in hiding, and for which the edition holds no letter; ... lines 64063-64069, 64140-64162, 64372-64409)". Class: unsupported specific in a locus. The reviewer's fix kept XII; I took XII out too, for the reason given below.
- Festal Index entries that say no letter went out (cic/texts/npnf204_athanasius-select-works-letters.xml): VIII (335-6), line 64155, "On this account he wrote no Festal Letter."; IX (336-7), line 64162, "on this account was unable to write a Festal Letter."; XII (339-40), lines 64193-64200, "therefore [Ath.] wrote no Festal Letter" and "He [Athanasius] gave notice of it to the presbyters of Alexandria in a short note"; XIII (340-1), lines 64210-64212, "the Pope did not write a Festal Letter even this time"; XIV (341-2), lines 64221-64223, "the Pope was unable to send [any Letter]"; XXIX (356-7), line 64369, "Therefore no Festal Letter was written"; XXX (357-8), lines 64378-64379, "neither this year was the Pope able to send a Festal Letter"; XXXI (358-9), lines 64386-64387, "Neither this year did the Pope write [any Letter]"; XXXII (359-60), lines 64395-64396, "no [Letter] was written this year"; XXXIII (360-1), line 64403, "He was unable to send [a Letter]". (XVI and XVII, lines 64242-64256, say he gave notice in few words to the presbyters but not to the country; those are not no-letter years.)

What the edition holds for those years (division headings, `<div4 type="Letter"`, read at each start line): nothing for 336 or 337 (Letter VII for 335 at line 66117 is followed by Letter X for 338 at line 66484); for 340 a letter headed "*XII" "(Probably for 340 a.d.) To the Beloved Brother, and our fellow Minister Serapion" (lines 67470-67478), in which the bishop says "Having, therefore, according to custom, written the Letter respecting the festival, I have sent it to you" (lines 67483-67484), and which the editor's note calls "probably written in lieu of a twelfth" (line 67477); Letter XIII "(For 341.)" (lines 67566-67569), which says "behold, I write to you even from Rome" (line 67580); Letter XIV "(For 342.)" (lines 67800-67804); "From Letter XXIX" "(For 357.) From the twenty-ninth Letter" (lines 68613-68618), whose editor's note reads "If these fragments are authentic, the statement in the Index, that this year no letter could be sent, is an error"; and nothing between that fragment and Letter XXXIX "(For 367.)" at line 68714. So the years where the Index says no letter went out and the edition holds none are VIII-IX and XXX-XXXIII. XIII and XIV are contradicted by letters the edition holds, XXIX by a fragment, and XII by the covering letter to Serapion (dated only "probably"), so all four were taken out of the no-letter citation.

- XXIX stays cited as the quote's own entry in `sources[0]` (lines 64366-64369). New `sources` entry: Letter XXIX heading, lines 68613-68618, for the new sentence on the twenty-ninth letter.

### Finding 2 (blocking): applied in other words
- Field `modern_lens_note`. OLD: "Read the last sentence as an administrative fact, because that is what it is. ... This year it did not, because the bishop had fled and the search for him in the city put many people in danger." NEW: "Read the last sentence as the Index gives it. ... The Index says that this year no letter went out, because the bishop had fled and the search for him in the city put many people in danger. Yet words are also handed on from a twenty-ninth letter of our bishop, for this same year. So the Index may be wrong here." Class: overstatement (vouching for a disputed entry as fact). Passage: cic/texts/npnf204_athanasius-select-works-letters.xml, lines 68613-68618, "(For 357.) From the twenty-ninth Letter, of which the beginning is, 'Sufficient for this present time is that which we have already written.'"; Index XXIX, line 64369-64370, "Therefore no Festal Letter was written" with the pointer "But see Letter 29, note 1." I did not use the reviewer's "Another old writer quotes a letter for this year": only the modern editor's notes say where the fragment comes from (Cosmas), and a modern editor's note is never voiced.

### Ruling R12: applied in other words
- Field `modern_lens_note`. OLD: "The emperor doing this was a Christian, forty years after the persecutions ended. That is the empire question answered from inside the record rather than argued: ..." NEW: "This was in the time of the emperor Constantius. Later tellers say he was baptized before he died. The old persecutions by the tyrants had ended before this. So the empire question is answered from inside our own writings: ..." Class: stretch (unsupported actor and count) plus record-talk.
  - Constantius: Index XXIX names him as consul, line 64364, "Coss. Constantius Aug. IX"; Index XXXIII, lines 64406-64409, "the Orthodox ecclesiastics who had been persecuted in the time of Constantius". The Index names Georgius as the one who acted (lines 64366-64367), so "the emperor doing this" is gone.
  - Baptism: Socrates II.47, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 9982-9986, "he was therefore baptized by Euzoïus, and immediately prepared to undertake an expedition against Julian ... which terminated his life". This is a later teller, so voiced as such; it also shows the baptism came at the end of his life, after 357, which is why I did not keep "was a Christian" as the reviewer's wording implies. New `sources` entry added.
  - Persecutions ended: Eusebius X.2, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 49176-49186, "All men, then, were freed from the oppression of the tyrants". Added as a `sources` entry. "Forty years" was not found in any alx passage and is held (see Held claims).

### Finding 10 (record-talk): applied as worded
- `reading_card.reads_differently_today`: OLD "as plain record" NEW "as a plain note".
- `use_note.means`: OLD "The Festal Index for 356-7 records that George entered violently, Athanasius fled and was hunted, and so no Festal Letter was written." NEW "The Festal Index for 356-7 says George came in with force, our bishop fled and was hunted, and so no Festal Letter was written." (also shortened to pass the readability gate; Index XXIX, lines 64366-64369, "Georgius entered ... and acted with excessive violence. But Athanasius, the Bishop, had fled, and was sought for in the city").
- `modern_lens_note`: "from inside the record" became "from inside our own writings" (above).

### Held claims (round 1)
- "forty years after the persecutions ended": no alx passage gives the count. Would need a passage dating the end of the persecutions and the year of Georgius's entry in one reckoning.
- "The emperor doing this was a Christian": the Index makes Georgius the actor; the only passage on Constantius's baptism (Socrates II.47) places it at his death, after 357.

### Confidence
None changed.
