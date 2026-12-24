Sentences read: 13 | supported+fair: 8 | stretch: 2 | unsupported: 0 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 0

## Changes
All in `modern_lens_note`.
- OLD: "This world's only violent deaths are in that sentence, and almost everything about them is missing." NEW: "The murders here fell on the district of our own church, and almost everything about them is missing." Class: STRETCH (universal "only"). Innocent's next sentence also tells of "their relations murdered and dead" (Ep. 137, cic/texts/npnf206_jerome-principal-works.xml, lines 28480-28482), and Ep. 127 sec. 12 tells the dead of the sack of Rome (26325-26333). "district belonging to their church": 28471-28472.
- OLD: "The man behind it is not named either - not because the record failed, but because the two women who reported it CHOSE not to name him, and a pope wrote down that they had chosen." NEW: "The man behind it is not named either. The two women who told the pope chose not to name him, and he wrote down that they had chosen." Class: record-talk ("the record failed"; OG-41). Passage: "with wonderful clemency and generosity they have left untold the name and motive of his human agent" (28472-28474).
- OLD: "Their own letter is lost; this survives because it was filed with Jerome's correspondence." NEW: "We cannot give you their own words. We have them only as he tells them." Class: CONTRADICTED (OG-20: the women "deplored to me" and "These ladies tell me", 28470, 28490-28494; no letter of theirs is named) plus record-talk ("survives").
- OLD: "So the martyr question does not land here: nobody in this world died at the hands of a hostile empire, and the deaths it did suffer arrive as one clause in someone else's rebuke to a third party." NEW: "So the martyr question does not land here. Nobody in this world died at the hands of a hostile empire. The deaths it did suffer arrive in someone else's rebuke to a third party." Class: STRETCH ("one clause"; the deaths stand in two sentences, 28468-28474 and 28480-28482). Split for readability.
- `use_note.status`: reviewed to provisional.

## Checked and left as it is
- `text` matches the file at 28468-28474 (endnote markup aside).
- `modern_rendering`: faithful.
- "The killers were other Christians": fair; Jerome names the attackers "heretics" (Ep. 139, 28597-28600) and Innocent's Ep. 136 frames them as heretics in the church (line 28422, "heretics should be admonished"). Same claim stands in `not_for[0]`.
- "The dead are not named": true of Ep. 135-139 (read 28386-28600).
- "Nobody in this world died at the hands of a hostile empire": searched Ep. 127, 135-139, 108 for imperial persecution of members; none.
- `use_note.means`, `not_for`: supported (28468-28474).

## Held claims
None.

## Confidence
None. (`divergence_note` carries "reaches us", "survives" and "is lost"; it is an unvoiced confidence field and was left; see Not settled.)

## Removed body (verbatim)
```
Opened for F6-E, which the rewritten classifier moved out of LIMIT-ONLY: hal.limit.martyrdom
is the cell's only serving record and cites Ep. 137 specifically, so the limit can be voiced by the
passage it points at.

The limit's hardest sentence - 'even their names were not kept' - had nothing standing behind it. This
is the sentence it was describing.
```

No sentence of the body only cited the passage, so nothing was kept; the quote checker test passes after the change.

## Not settled
- `confidence.divergence_note` says the women's "own account of the attack - is lost, and survives only as this reply" and "reaches us": record-talk in an unvoiced field; left for the project lead.
- Not settled: dates. Locus "a.d. 417" (headnote, 28462) and `years` 416-417 are unvoiced; untouched.

## Round 1 review fixes
- Part 17 finding 2 (non-blocking), applied as worded. `modern_lens_note`, last sentence. OLD: "The deaths it did suffer arrive in someone else's rebuke to a third party." NEW: "The deaths in that attack are told only in someone else's rebuke to a third party." The old words covered every death this world suffered. Jerome himself tells of Marcella, "scourged her and beat her with cudgels" (Ep. 127 sec. 13, cic/texts/npnf206_jerome-principal-works.xml, line 26358) and "After a few days she fell asleep in the Lord" (sec. 14, line 26376). The deaths in the attack stand in Innocent's Ep. 137: "murders" (lines 28468-28471) and "their relations murdered and dead" (lines 28481-28482).
- Shared matter 3 of the fix brief (the women told or deplored; never a report). `use_note.means`. OLD: "Eustochium and the younger Paula reported murders and fires but chose not to name the man behind them." NEW: "Eustochium and the younger Paula deplored to him murders and fires but chose not to name the man behind them." Passage: "have deplored to me the ravages, murders, fires and outrages" (lines 28468-28471); "they have left untold the name and motive of his human agent" (lines 28472-28474).
- Left for the project lead: `confidence.divergence_note` ("the report it answers", "is lost, and survives only as this reply", "reaches us"). The pass did not edit it.

## Round 2 review fixes (applied by the build thread)

- OLD "The deaths in that attack are told only in someone else's rebuke to a third party." NEW "Innocent tells of the deaths in that attack while he rebukes a third party." R2 part 17 finding 1 (blocking): "only" was a false limit; Augustine, On the Proceedings of Pelagius ch. 66 (npnf105 lines 10586-10590, no hal source record) also tells of a death. New words rest on Ep. 137 alone; nothing built on the unregistered text.
