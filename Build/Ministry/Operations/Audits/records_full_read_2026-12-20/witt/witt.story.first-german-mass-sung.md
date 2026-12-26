# witt.story.first-german-mass-sung

Sentences read: 38 | supported+fair: 31 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 2 | rests on unvendored/editor: 3 | changed: 8 | held: 1

## Changes
1. `text`, OLD: "remembered many years later, writing in his old age, of the work behind the first German Mass". NEW: "remembered many years later of the work behind the first German Mass". Class: RESTS ON EDITOR ("old age" is Bacon's, cic/texts/luther_hymns_bacon-allen.txt, line 740: "written in his old age"; Walter says "Some forty years ago", line 750).
2. `text`, OLD: "Walter's letter was written, by his own account, in his old age, about events some forty years past. It reaches us only because a later editor, Bacon, quoted it from an earlier printing by Rambach, which had taken it from Praetorius. It is the one account of Wittenberg's worship we have from someone other than Luther himself." NEW: "Walter wrote his letter, by his own account, some forty years after these events. It is an account of Wittenberg's worship from someone other than Luther himself." Classes: RESTS ON EDITOR (old age; the printing chain is Bacon's footnote 5, lines 874-881, voiced with record-talk "reaches us" and the stretch "only because"), FALSE LIMIT ("the one account ... from someone other than Luther": Melanchthon's Augsburg Confession, Article XXIV, tells of worship in "our churches", cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 786-791: "the Mass is retained among us ... the parts sung in Latin are interspersed here and there with German hymns, which have been added to teach the people").
3. `telling`, OLD: "set down those words in his old age, some forty years later." NEW: "set down those words some forty years later." Class: RESTS ON EDITOR.
4. `absent_detail`, OLD: "No exact date for the first German Mass's own singing is given beyond Walter's own "some forty years ago,"". NEW: "Walter gives no exact date for the first German Mass's own singing beyond his own "some forty years ago,"". Class: limit scoped to what it is true of (Walter); not counted as a fault.
5. `modern_contrast`, OLD: "What survives instead is one man's late-life memory of the working sessions behind it - the tone-by-tone decisions, the poor students singing for bread - filtered through three later hands before it reached this library. It is genuine testimony, but it is memory, not minutes." NEW: "Luther did set out an order for the German Mass. This story is something else. It is one man's memory, set down some forty years later, of the working sessions behind it, such as the tone-by-tone decisions and the poor students singing for bread. It is genuine testimony, but it is memory, not minutes." Classes: FALSE LIMIT (an order of service is held: The German Mass and Order of Service, 1526, Martin Luther's Preface and order, cic/texts/luther_works-v6-selected_various1932.txt, lines 8561-9412; preface, lines 8573-8575: "all who see this Order of Service or desire to adopt it"), RESTS ON EDITOR ("late-life", "three later hands"), record-talk ("survives", "reached this library").
6. `use_note.not_for[1]` and `[2]`, OLD: "an exact date for the first German Mass beyond Walter's own 'some forty years ago'"; "a full order of service, none being held". NEW: "an exact date for the first German Mass, which Walter does not give beyond his 'some forty years ago'"; "a full order of service, which Walter's letter does not give". Class: FALSE LIMIT (same v6 passage).
7. `retrieval.prefer_instead[1]`, OLD: "... no vendored service order survives in this library". NEW: "... Walter's letter gives none; Luther's own German Mass and Order of Service is held in luther_works-v6". Forced by change 5 (same false statement).
8. `narrative_tier_justification`, OLD: "... the only non-founder participant testimony to worship practice this library holds at all." NEW: "... a non-founder participant testimony to worship practice." Same FALSE LIMIT as change 2, fixed so it does not stand only here.
9. `sources`: the Walter locus names "Some forty years ago" with lines 750-770; added witt.source.luther-formula-missae (v6 lines 8561-9412). `use_note.status` reviewed to provisional.

## Checked and left as it is
- Luther's letter to the Elector and Duke Johannsen, Conrad Rupff, the Eight Tones, the Eighth Tone to the Epistle and the Sixth to the Gospel, "Our Lord Christ is a good Friend, and his words are full of love", the notes over the Epistles, Gospels and Words of Institution, "kept me three weeks long at Wittenberg", the copy of the Mass to Torgau, "the first German Mass was sung in the parish church": Bacon lines 750-770 (Walter's letter).
- Vespers restored, short choral hymns for the students and boys, the charity-scholars singing from door to door, "no satisfaction to him" that they sing only German songs, and the closing quotation: lines 772-780.
- `tellable_as` and `use_note.means`: fair.
- "Luther's own collaborator in music": Walter, "With whom I have passed many a delightful hour in singing", lines 746-747. Fair.

## Held claims
- "It reaches us only because a later editor, Bacon, quoted it from an earlier printing by Rambach, which had taken it from Praetorius." Carried only by Bacon's footnote 5 (lines 874-881) and the source record; a modern editor's note is not voiced. The chain stays in the unvoiced `divergence_note` and `retrieval.prefer_instead[0]`.

## Confidence
None changed.

## Removed body (verbatim)
```
Converted at B-4 from Doc_09 witt-S07 (witt_Doc_09_Story_Inventory.md SS2). Quotations verified
verbatim by this authoring pass directly against cic/texts/luther_hymns_bacon-allen.txt, lines 743-795
(Walter's letter as quoted in Bacon's Introduction). Source Registry (Native; Primary as embedded,
Secondary for the letter itself, not independently opened).

Register note: close-third-person throughout; Walter's own remembered words are always attributed as
his own recollection, never narrated as an independent transcript.

FEC / GRAVITY LINKAGE (closed at B-5): the connection this record's own Doc_09 entry named above is now a real relations[] entry in this file's frontmatter -- associated-with to G11 (German for the people: vernacular teaching and singing, Latin retained for the learned [SUPPORTING]) -- with the reciprocal edge declared on each gravity record itself (witt.gravity.*), exactly as this note said it would when B-5 ran. No longer parked.
```

## Not settled
- Dates: `use_note.years` 1526 to 1526 rests on the standard chronology and the v6 title (1526); "some forty years" is Walter's own. Left as is.
- `divergence_note` still quotes "in his old age" (Bacon's words); unvoiced, left as is.

## Round 1 review fixes

Review: witt_full_read_review_round1_part14_2026-12-20.md. The reviewer found this record clean. No cross-set item in other review parts names it. No change made.
