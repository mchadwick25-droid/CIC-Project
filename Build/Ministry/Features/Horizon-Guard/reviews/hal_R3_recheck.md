# Horizon guard review: hal, round 3 (targeted recheck, at the review cap)

- World: hal (Hieronymian / Jerome circle, 382-420)
- Round: 3
- Reviewer: Opus
- Date: 2026-12-14
- Verdict: **PASS**

Checks run: `scan.py hal` prints `hal 0`. `gates_world.py hal`: 75 findings (readability 71, cells-required 4) against a baseline of 115 (readability 94, use-note-present 1, cells-required 5, horizon 15). Compared by record, field and gate with the scores taken out, no finding is new, and none falls on a field changed in round 3. use-note-present, use-note-shape and horizon are clear.

## R2 findings: status

| R2 # | status |
|---|---|
| 1 | Fixed. `description` is the R2 text word for word. `use_note.means` departs from the R2 text (ruled below). |
| 2 | Fixed as given: `thinness` (whole field), caution 1 second sentence, caution 7, marcella-death `absent_detail`. |
| Coordinator items | attack-416 `absent_detail` ("only Innocent's report of it has reached you") and the one `telling` clause ("it has reached you only through his") are correct; the rest of `telling` is unchanged from HEAD. day-at-monastery `absent_detail` ("have not reached you in any source, and we will not invent them") is correct. The drafter is right that "nothing that was written survived" sits in that story's `text`, which the sweep may not edit. |

## Ruling on the departure: gravity.epistolary-formation.use_note.means

Accepted. "The letter held a community split between Rome and Bethlehem together, and letters fill what has reached you partly because letters are what came down." It keeps both R2 sentences without adding or losing a claim. It keeps the survival fact on the visitor's side, it is one sentence as the use-note-shape gate requires, and it runs 24 words with no readability finding.

## Findings

None.

## For the coordinator (not round 3 findings; no round touched these)

These voiced fields carry the same defect that R2 finding 2 ruled blocking ("attested but lost", "survives"). They were never edited, so they fall outside this targeted recheck. They should be fixed in whatever pass follows:

- hal.core.hieronymian `thin_topics[0].note`: "No text composed by any of the women survives; everything reaches us in Jerome's hand." It now also contradicts the corrected `thinness`. Replacement: "No text written by any of the women has reached you; everything of theirs comes through Jerome's hand."
- hal.story.attack-416 `telling`: "Their letter is lost, and it has reached you only through his." Replacement: "Their letter has not reached you; its report reaches you only through his."
- hal.story.attack-416 `absent_detail`: "The women's own letter - the fullest account that ever existed - is lost; only Innocent's report of it has reached you". Replacement, through "Jerusalem.": "The women's own letter - the fullest account that ever existed - has not reached you; only Innocent's report of it has, in his own letter to the bishop of Jerusalem."

## Sampled beyond the diff

I read the full current `thinness`, `cautions` and `thin_topics` of hal.core.hieronymian, the whole of the three stories' `telling` and `absent_detail`, and day-at-monastery's `text`. I checked that the attack-416 `telling` differs from HEAD only in the one clause.
