# syr.story.edessa-flood-201

Sentences read: 32 | supported+fair: 26 | stretch: 4 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 6 | held: 0
(One further fault outside the classes: a quoted span that did not match the vendored wording; counted under changes.)

## Changes

1. `text`. OLD: "that short line is the oldest hard fact of our existence." NEW: "that short line is the oldest hard trace of a church building in our city." Class: stretch (ranking). The same chronicle gives earlier dated entries tied to our world (Bardesanes born in the year 465, cic/texts/chronicle-of-edessa_cowper.txt, line 50), and Eusebius HE V.23 names parishes "in Osrhoëne and the cities there" in the Easter dispute (cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 31286-31292). The entry is the first notice of a church building: chronicle lines 53-59 ("And they destroyed the temple of the church of the Christians").
2. `telling`, paragraph 3. OLD: "and that line is our earliest hard trace." NEW: "and that line is our earliest hard trace of a church building in the city." Class: stretch (ranking), same passages.
3. `tellable_as`. OLD: "our earliest hard trace, if that line stood in the first writing". NEW: "our first hard trace of a church here, if that line stood in the first writing". Class: stretch (ranking), same passages; "first" also brings the field under the readability ceiling.
4. `use_note.means`. OLD: "The city's chronicle tells of a flood about the year 201 and a church it destroyed, our earliest hard trace if that line is original." NEW: "The city's chronicle says a flood about the year 201 destroyed a church, our first hard trace of a church here if the line was in the first writing." Class: stretch (ranking), same passages.
5. `telling`, paragraph 2, and `absent_detail`. OLD: "where the royal scribes had filed it" / "filed by the royal court's own scribes". NEW: "where the city's scribes had filed it" / "filed by the city's own scribes". Class: unsupported specific. Decided by: chronicle line 59: "Mar Yahab Bar Shemesh, and Kajuma Bar Magartat, the scribes of Edessa, recorded this event, and the command of Abgar the king".
6. `telling`, last paragraph. OLD (in quotation marks): "More than two thousand men were killed in that event. The waters came upon many of them suddenly as they slept in the night, and they drowned. The city was filled with the sound of mourning." NEW (no quotation marks): "More than two thousand men were killed in that event. The waters came on many of them suddenly as they slept in the night, and they drowned. The chronicle says that the city was filled with the sound of lamentation." Fault: a quoted span that did not match the vendored file. Decided by line 53: "And there were killed by that occurrence more than two thousand men, upon many of whom as they slept in the night the waters came suddenly, and they were drowned, and the city was filled with the sound of lamentation." The quotation marks were removed rather than a new long quote added.

## Checked and left as it is
- Year 513, Severus, Abgar, November (Tishrin the latter), the night rain and the Daisan, Abgar on the great tower by torchlight, the western wall broken, the palace overthrown, the church destroyed, more than two thousand dead: chronicle line 53.
- "No bishop or believer is named in it": entry 8 (lines 53-59) names only Abgar, his scribes and archivists.
- "Whether the line stood in the first writing, we cannot say": a statement of our uncertainty; no vendored ancient text settles it. Searched chronicle-of-edessa_cowper.txt (the later list at line 255 repeats the flood of 513 without the church) and Bar Hebraeus vol. 3. Left.
- The quoted span "And they destroyed the temple of the church of the Christians." matches line 53 exactly.
- `modern_contrast` ("an archival compilation made about 340 years later"): the chronicle's own entries run to the year 851 of the Greeks; the span is a date (see Not settled).

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
No body text.

## Not settled
- Dates: `text`, `telling` and `use_note.means` "about the year 201" / "around the year 201" rest on the standard conversion of the Seleucid year 513 (Cowper's note at line 368 gives A.D. 202; a note at line 272 says Dionysius places the flood in A.D. 216). `modern_contrast` "about 340 years later" rests on the date of the chronicle's last entries. Left as they are.
- `modern_contrast` and `narrative_tier_justification` speak of a scholarly dispute over the church line (Bauer, Barnard); no vendored text carries it. These fields are not spoken; left.

## Round 1 review fixes

Passage for all: cic/texts/chronicle-of-edessa_cowper.txt, entry 8 (year 513), lines 53-59.
- Finding 3 (non-blocking, conflated roles), applied as worded. Line 59: "the scribes of Edessa, recorded this event ... and Bar Din and Bulid, who are prefects over the archives of Edessa, received and deposited it". `telling`: OLD "drawn from the archives where the city's scribes had filed it." NEW "drawn from the archives, where the city's scribes wrote it down and its archive keepers stored it." `absent_detail`: OLD "The account was filed by the city's own scribes" NEW "The account was written by the city's own scribes and kept in its archives".
- Finding 4 (non-blocking, consistency), applied as worded. Line 53: "more than two thousand men". `text`: OLD "more than two thousand people died in the water" NEW "more than two thousand men died in the water".
- Same fault elsewhere (b), applied by rewording, and the same fault fixed in the spoken `modern_contrast`. Searched every vendored file named in records/syr/source/*.md for "interpolat", "Bauer", "Barnard"; no hit concerns the chronicle's church line (anf08 hits concern other texts; the chronicle file and Cowper's notes, lines 28-36, 250-370, have none). `narrative_tier_justification`: OLD "The church-destruction detail carries a real named scholarly dispute (Bauer's interpolation argument vs Barnard's rebuttal), held open and never resolved either way." NEW "The church-destruction line is told as the chronicle's own line; whether it stood in the first writing is held open, and no text vendored for this world takes up that question." `modern_contrast`: OLD "the detail that this world's earliest church building was destroyed in the flood carries a real, unresolved scholarly dispute we hold open rather than smoothing over." NEW "the detail that this world's earliest church building was destroyed in the flood may not have stood in the first writing. We hold that open rather than smoothing it over."
- Held: the named Bauer/Barnard dispute. Needed: a vendored text with a source record in this world that sets it out.
- Rulings items 1-2: dates left; scholarly names policy for the project lead (now removed from this record as unvendored).
