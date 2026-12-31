# Final check: Valentinian and other Gnostic Christianities

**FIX, 8 changes, made.** The validator, on a scratch copy of the census with the card swapped in, now ends "0 errors, 4 warnings". The four warnings belong to other entries.

## What was checked

1. Each field against its evidence; the card's own text against bar 1 to 9.
2. The card against the census's existing entry, for changes `Card_Edits.md` does not list.
3. The plan's items for the card (Card_Edits items 26 to 30): each is in the timeline or the open questions.
4. Each quote: the rendering is word for word the brief's, and the printed wording stands at its file and lines (Holl 34163, 34522-34523; ANF 2 39091-39093, 34301-34302, 38781-38782; ANF 5 9798-9799, with Wendland 12712 for the original).
5. Second readings, against the renderings in `Source-Check.md`.
6. Timeline lines and headlines, at their source lines: the new lines in full for Ptolemy's letter, Julian, Ambrose, the law of 428, Epiphanius's youth, Aphrahat, Ephrem, Agrippa Castor, Matthias, Jerome on Basilides, Celsus and Origen, Marcellina; and the kept lines whose wording changed.
7. Census rules of `steps/card.md`: modern works with one line on what they cover; the tree's own name stated in the short description; quotation marks only around a source's words; American spelling; no audit file named.

The card keeps the Valentinian, Basilidian, Naassene, Peratic and other teachings in their own periods, and draws no claim from the Coptic books of 1945. Where Basilides and Marcus belong is left open.

## Second readings (step 5)

| Quote | Verdict | Why |
|---|---|---|
| Ptolemy, "The only one who knew the Father came…" | same | |
| Valentinus's homily | same | |
| Valentinus on the heart | same | |
| Ptolemy on offerings | minor | the checker keeps "dumb" before animals and "through" before each offering |
| Valentinus's psalm | minor | "know" for "perceive" |
| Heracleon on confession | same | "by the way you live" for "conduct" |

None changes meaning. No printed wording rests only on a damaged scan with nothing clean behind it. Ptolemy's two lines print cleanly as far as they are given.

## Changes

All are in `valentinian-and-other-gnostic-christianities.card.json` unless named otherwise.

1. **Bar 30, unlisted changes.** Nine changes to lines kept from the old card were not in `Card_Edits.md`. Each is held by its source: Antoninus the elder; Polycarp of Smyrna and the other heretics; "under Eleutherus" in the Prescription line; the note on Tertullian's reason; "unclean" in the heart letter; Eleutherius spelled Eleutherus; "describe in private the unspeakable mystery"; the note on "simple"; the fuller Bardaisan line; and "the year is worked out" in the Chronicle lines. In `Card_Edits.md`, these are now items 44 to 52, and item 32 covers the mystery wording.
2. **Bar 30, an edit its evidence does not hold** (Irenaeus on church members, lines 42135-42139). The print asks both why the church keeps aloof and why it calls them heretics, so the old words were held, and edit 32 dropped a held claim.
   Old: "and ask why the church keeps aloof from them when they hold similar doctrines."
   New: "and ask why the church keeps aloof from them, and calls them heretics, when they hold similar doctrines and say the same things."
3. **Bar 30, reference** (Ptolemy on the law's three sources). The second three-way split is at lines 34332-34333, which the reference left out.
   Old: "lines 34327, 34408"
   New: "lines 34327-34329, 34332-34333, 34407-34408"
4. **Bar 22, the law of 428** (lines 88531-88538). The law names ten more groups, so the list as it stood would be heard as the whole list.
   Old: "Phrygians, Marcianists and Borborians to meet"
   New: "Phrygians, Marcianists, Borborians and ten other groups, the Manichaeans last, to meet"
5. **Bar 3, Ambrose note.** Naming the modern editor's tie to Callinicum puts a modern identification on the card.
   Old: " He says only some country village; the tie to Callinicum is a modern editor's."
   New: " He says only some country village."
6. **Bar 25, Aphrahat** (lines 9991-10001). Aphrahat says the followers of false teachings fast and have no one to reward them, and then names Marcion, Valentinus and Mani's school.
   Old: "Aphrahat writes that those of Valentinus fast and call their sins to mind but have no one to give the reward. He asks who will reward"
   New: "Aphrahat writes that the followers of false teachings fast and call their sins to mind but have no one to give the reward. Among them he asks who will reward"
   Reference, old: "lines 9993-10001"; new: "lines 9991-10001".
7. **Bar 30, the note on Ptolemy's offerings.** The break is "Aal", a misreading of καὶ at the end of line 34523. Lines 34524-34525 are blank. The note's "rest" left out δοξῶν χαὶ.
   Old: "The Greek runs on to line 34526, but the scan breaks it with a stray word and a margin number, so the printed wording is given as far as the break. The rest, εὐχαριστίας χαὶ διὰ τῆς εἰς τοὺς πλησίον χοινωνίας χαὶ εὐποιίας, is on line 34526."
   New: "The Greek runs on to line 34526, but the scan misreads the next word, καὶ, as Aal at the end of line 34523, so the printed wording is given as far as that. The rest is δοξῶν χαὶ on line 34523 and, after a margin number, εὐχαριστίας χαὶ διὰ τῆς εἰς τοὺς πλησίον χοινωνίας χαὶ εὐποιίας on line 34526."
8. **Step 5, second readings.** `"secondReading"` is set on all six entries, as in the table above.

`Card_Edits.md`: items 23, 24 and 32 are amended, items 44 to 57 are added, and the For Mark line on second readings is brought up to date.

## Notes, not blocking

- The Naassene, Peratic and Sethian period is headed "Date not given; copied early in the 3rd century" and sits before "Late 2nd century". The groups' own dates are unknown, so it stands where it falls.
- The Marcellina line leaves out that the images include one of Christ that they say Pilate had made (lines 33498-33499).

## For Mark

- Where Basilides belongs, and whether Marcus folds into this tradition, is still open, as `Card_Edits.md` says.
- The Connections list still has no field on the entry.

## After the batch review

**PASS.** No change needed.

### What was checked

1. **Changes listed.** The card's diff since the last card check (commit d916b990b) holds only `Card_Edits.md` items 58 and 59. Nothing else changed (step 2).
2. **Item 58, `uncertain[15]`.** Clement's Latin, anf02 lines 35225-35226, reads "censent oportere uxores esse communes". "Held that wives should be shared" gives a teaching, as the Latin does. It now agrees with the card's Epiphanes line (35225-35240). The brief no longer tells Epiphanes, so nothing on the card restates a dropped sentence.
3. **Item 59, the Ambrose line.** "Burned" is American spelling in the card's own English. The print, npnf210 lines 43306-43315, holds the rest of the line: the monks, the psalms, the feast of the Maccabees, the road blocked, "enraged by their insolence", the "hurriedly-built temple in some country village", and the thirty-two aeons. It agrees with the brief's 1.10.1. No other British spelling is on the card.
4. **Items now sent to the card** (Plan.md, Out; Card-Handover.md, Told elsewhere). Each is on the card and held at its lines:
   - R56: the rite line, anf01 32954-32959. It has Iao, "Peace be to all on whom this name rests", and the balsam.
   - R8: the Prescription line, anf03 21331-21339, under "the blessed Eleutherus", with `uncertain[0]`. "Tertullian at Carthage" is in the witness line of the "About 200" period.
   - R67: the Hippolytus line, anf05 9641-9663. It gives Heracleon and Ptolemy and the body "animal", rendered "of soul". It gives Axionicus and Bardesianes and the body "spiritual".
   - R11: Justin's line, anf01 19244-19256. It lists the Marcians, Valentinians, Basilidians and Saturnilians.
   - R78: the line on Basilides' followers and marriage, anf02 35160-35179. It has "non omnes capiunt" and "naturaliter feminam aversantur, qui... recte faciunt".
   - R46: the Epiphanes line, anf02 35225-35240. It has the son of Carpocrates, "Justitiam Dei esse quamdam cure æqualitate communionem" (the scan's "cure" stands for "cum"), seventeen years, and honors at Same. The charge on wives is given as an opponent's.
   - R52: the Marcus line, anf01 31764-31772. It has the mixed cups, consecrating them "in his presence", and the prayer that Charis fill the inner man and sow the mustard seed "as in good soil".
5. **Fields that restate the brief.** Read against the mended brief: the Rome lines and `uncertain[0]`, Polycarp, Irenaeus on church members and on private teaching, the people of spirit, the split, Justin's groups, the Naassenes, Constantine, Julian, Epiphanius (Flora, Egypt, his youth, the eighty), Ambrose, the law of 428, Ptolemy's letter, the Self-Father book, the portrait and the seed, Heracleon on John and on confession, On Friends, the Gospel of Truth (`uncertain[7]`), the Naassene hymn, the inn, Basilides and Isidore, Cassian, the offerings and fasting, the idol-feast charge, the rites and the dying, and Basilides on martyrs. None is out of step.
6. **Quotations.** All six `modern` renderings stand word for word in the brief (checked by exact string match). Printed wordings and `secondReading` did not change. They were checked in the card check above.
7. **JSON.** The card loads as valid JSON.

### Notes, not blocking

- `uncertain[15]` says "the followers of Epiphanes". Clement's words are "those who come from Carpocrates and Epiphanes". The shorter form is true, and the timeline line gives both names.
- The Marcus line calls Grace "the power before all things". The print has "Charis who is before all things". In Irenaeus's account Charis is one of the powers above, and the old brief glossed it the same way ("a power above"), so the gloss is held.
