# alx.force.post-nicene-authority-shift (fix pass 2026-12-20, finding 1 of the alx round 1 review only)

This record is one of the fifteen revised records; I was allowed to touch it for review finding 1 only, and changed nothing else.

## Changes
- Field `sources[4].locus`. OLD: "Festal Index VIII-IX, XII-XIV, XXIX-XXXIII (years with no letter, the bishop in exile, in flight or in hiding; cic/texts/npnf204_athanasius-select-works-letters.xml, lines 64140-64162, 64189-64223, 64362-64409)". NEW: "Festal Index VIII-IX, XXX-XXXIII (years the Index says no letter went out, the bishop in exile or in hiding, and for which the edition holds no letter; cic/texts/npnf204_athanasius-select-works-letters.xml, lines 64140-64162, 64372-64409)". Class: unsupported specific in a locus (years cited as letterless for which the edition holds a letter or fragment).
- Festal Index entries that say no letter went out (cic/texts/npnf204_athanasius-select-works-letters.xml): VIII (335-6), line 64155, "On this account he wrote no Festal Letter."; IX (336-7), line 64162, "on this account was unable to write a Festal Letter."; XII (339-40), lines 64193-64200, "therefore [Ath.] wrote no Festal Letter" and "He [Athanasius] gave notice of it to the presbyters of Alexandria in a short note"; XIII (340-1), lines 64210-64212, "the Pope did not write a Festal Letter even this time"; XIV (341-2), lines 64221-64223, "the Pope was unable to send [any Letter]"; XXIX (356-7), line 64369, "Therefore no Festal Letter was written"; XXX (357-8), lines 64378-64379, "neither this year was the Pope able to send a Festal Letter"; XXXI (358-9), lines 64386-64387, "Neither this year did the Pope write [any Letter]"; XXXII (359-60), lines 64395-64396, "no [Letter] was written this year"; XXXIII (360-1), line 64403, "He was unable to send [a Letter]". (XVI and XVII, lines 64242-64256, say he gave notice in few words to the presbyters but not to the country; those are not no-letter years.)

What the edition holds for those years (division headings, `<div4 type="Letter"`, read at each start line): nothing for 336 or 337 (Letter VII for 335 at line 66117 is followed by Letter X for 338 at line 66484); for 340 a letter headed "*XII" "(Probably for 340 a.d.) To the Beloved Brother, and our fellow Minister Serapion" (lines 67470-67478), in which the bishop says "Having, therefore, according to custom, written the Letter respecting the festival, I have sent it to you" (lines 67483-67484), and which the editor's note calls "probably written in lieu of a twelfth" (line 67477); Letter XIII "(For 341.)" (lines 67566-67569), which says "behold, I write to you even from Rome" (line 67580); Letter XIV "(For 342.)" (lines 67800-67804); "From Letter XXIX" "(For 357.) From the twenty-ninth Letter" (lines 68613-68618), whose editor's note reads "If these fragments are authentic, the statement in the Index, that this year no letter could be sent, is an error"; and nothing between that fragment and Letter XXXIX "(For 367.)" at line 68714. So the years where the Index says no letter went out and the edition holds none are VIII-IX and XXX-XXXIII. XIII and XIV are contradicted by letters the edition holds, XXIX by a fragment, and XII by the covering letter to Serapion (dated only "probably"), so all four were taken out of the no-letter citation.

- XII also mattered inside this record: its own `sources[2]` cites "Festal Letter XII, 1-2, to Serapion" as a letter, so citing Index XII as a no-letter year made the record disagree with itself.
- "in flight" dropped from the locus: of VIII-IX and XXX-XXXIII, VIII is exile (lines 64151-64155, "suddenly condemned him to exile ... to Gaul"), IX is in Treviri of Gaul (lines 64161-64162), XXX is "lay concealed in the city" (lines 64375-64376), XXXII is a search for him (lines 64392-64395); the one flight entry, XXIX (line 64368, "had fled"), is no longer cited.

## Checked and left as it is
- `description`, last sentence: "In years when he was exiled or in hiding, the letter often did not go out." True of the file: VIII, IX and XXX-XXXIII are exile or hiding years with no letter in the Index and none in the edition. "Often", not "always", fits: in other exile years a letter did go out (Letter XIII, line 67580, "behold, I write to you even from Rome"; Index XXXV, lines 64432-64434, "He sent this festal Letter to all the country, while being driven by persecution"). Left as it is.
- `manifestations[2]`: "years with no Festal Letter, when our bishop was exiled or in hiding". Same passages; left as it is.

## Held claims
None.

## Confidence
None changed.

## Removed body (verbatim)
No body text.

## Not settled
- Whether XII (339-40) is a no-letter year: the Index says no Festal Letter, only a short note to the presbyters (lines 64193-64200); the edition prints a covering letter to Serapion "probably for 340" that speaks of the festal letter as written (lines 67470-67484). I left XII out of the no-letter citation rather than decide it.
- Review "For the project lead" item 3 (whether the Festal Index should get its own source record) is untouched.
