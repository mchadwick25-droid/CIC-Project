# syr.story.jacob-deliverance

Sentences read: 25 | supported+fair: 21 | stretch: 0 | unsupported: 4 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 0

## Changes
1. Field `text`. OLD: "The tradition tells that Ephrem begged the aged bishop Jacob to climb the wall, look at the enemy, and curse them. The old man agreed and went up into a tower." NEW: "The tradition tells that Ephrem begged Bishop Jacob to climb the wall, look at the enemy, and curse them. Jacob agreed and went up into a tower." Class: unsupported specific (his age). Passage: cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 11171-11173 (HE II.26): "the excellent Ephraim ... besought the divine Jacobus to mount the wall to see the barbarians and to let fly at them the darts of his curse. So the divine man consented and climbed up into a tower". Theodoret calls him "Bishop Jacobus" (chapter title, line 11049) and "the divine man"; nothing in the chapter calls him aged or old.
2. Field `telling`. Same fault, same fix: OLD "Ephrem begged the aged bishop Jacob to go up on the wall and curse the enemy. The old man agreed and climbed into a tower," NEW "Ephrem begged Bishop Jacob to go up on the wall and curse the enemy. Jacob agreed and climbed into a tower,". Same passage.
3. Field `telling`. OLD: "Ephrem's hymns sing that Nisibis was saved when Shapur, king of Persia, laid siege to it." NEW: "Ephrem's hymns sing that Nisibis was saved when it was besieged." and the next paragraph now opens "In the tale, the army of Shapur, king of Persia, lay against the walls". Class: unsupported attribution (the name Shapur comes from Theodoret, cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 11147-11182 "Sapor"; a search of the Nisibene Hymns text, cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml lines 13699-17504, finds no Sapor, Shapur or Persian king named; the word "Persian" there is only in the editor's introduction). The hymns do sing of the siege and the deliverance: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, Hymn I-III, e.g. line 13879 "Speak and give glory, my delivered ones".
4. Sources: added exact loci for Theodoret II.26 (lines 11125-11185) and Nisibene Hymns I-III (lines 13722-14066).
5. `use_note.status` reviewed to provisional.

## Checked and left as it is
- Siege, river turned against the city, Jacob's curse of "mosquitoes and gnats", elephants and horses maddened, Persians abandon camp and flee: cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 11138-11182.
- "They say nothing of gnats": see Round 1 review fixes, finding 5. (Corrected: the Nisibene Hymns range does hold one gnat, at line 16765, a Gospel image; the line was reworded.)
- "The story of Jacob's prayer ... Ephrem does not sing it": true of the vendored hymns. Hymn XIII (Concerning Mar Jacob, cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml lines 14690-14790) does praise Jacob as the city's first priest and says that, "being dead and buried within her", he "preserved her" in a later siege; that is not the prayer-on-the-wall story and does not contradict the line.
- "The city sang of its rescue afterward": Nisibene Hymns I-III (siege and deliverance).
- absent_detail's role guard (Ephrem urges, Jacob prays): cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, line 11171.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Re-derived from syrstory006 (Tier 3), with both legacy corrections
carried: the force-connection points to the frontier condition
(1A-2, syr.force.two-empires-frontier), not the Persian persecution
force; and 'teacher' language without the unattested malpana title.
The gnats line verified verbatim in vendored Theodoret II.26 ('he
discharged no other curse than to that mosquitoes and gnats might
be sent forth upon them').

The text is at the approved register level: short sentences, everyday words; every claim, name, quote, and hedge is kept.
```

## Not settled
- Dates: "whether that of 338, 346 or 350" (telling), "(338, 346, or 350)" (absent_detail), use_note.not_for line and years 338-350: the candidate years rest on the editor's introduction and standard chronology, not on Theodoret; left as they are per the addendum.

## Round 1 review fixes
- Finding 5 (telling). Applied as worded. OLD: "They say nothing of gnats." NEW: "They say nothing of a plague of gnats." Passage: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, line 16765, inside the Nisibene Hymns range: "strainest out gnats, and swallowest the just", a Gospel image, not the siege. The earlier search claim in this file ("finds no gnat or mosquito") was wrong and is corrected above. No plague of gnats or mosquitoes appears in the hymns range (grep gnat, mosquito over lines 13699-17504: only line 16765).
- Finding 6 (notes). Applied. The "Removed body (verbatim)" block above now holds the body actually removed from this record, taken from `git show aeb86dcd:records/syr/story/syr.story.jacob-deliverance.md`. The block that stood there before belonged to syr.story.jacob-nicaea.
- Gate fix (not a finding): `tellable_as` failed readability at the base (FRE 59.7). OLD: "the city's remembered deliverance - Jacob's prayer on the wall, as the church told it". NEW: "the city's remembered rescue: Jacob's prayer on the wall, as the church told it". Same claim, plainer word; now FK 5.9, FRE 77.8.
