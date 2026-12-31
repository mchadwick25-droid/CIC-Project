# Horizon guard review: alx, round 2 (targeted recheck)

World: alx (Alexandrian Christianity, c. 150-400). Round: 2. Reviewer: Opus. Date: 2026-12-14.
Verdict: **PASS**. Two minor fixes should be applied exactly as written below. They need no further review round.

Scope: this recheck covers only the 14 round 1 findings and the round 2 edits. I checked the round 2 edits against `git diff -- records/alx/` and against the drafter's round 2 edit script, so I could tell round 2 changes apart from round 1 changes. Round 1 changes were already reviewed.

Checks run:
- `scan.py alx`: `alx 0`.
- `gates_world.py alx` against the baseline: readability is 9 (baseline 18), cells-required is 1 (baseline 4, `alx.contested.desert-attribution`, already in the baseline), horizon is 0 (baseline 15). Total 10 (baseline 37). No gate is above its baseline. No finding names a field edited in round 2.

## Round 1 findings

| R1 # | record | status |
|---|---|---|
| 1 | alx.story.didymus-meeting.absent_detail | Fixed as given. The 'seer' evidence now sits word for word in `confidence.divergence_note`, which the gate does not read. Only process language was dropped. See finding 1 below for the phrase "not before us". |
| 2 | alx.core.alexandria.thin_topics (Didymus) | Fixed as given. See the ruling below and finding 1. |
| 3 | thin_topics (women) | Fixed. |
| 4 | alx.story.origen-daring-deed.absent_detail | Fixed. "we cannot settle" keeps the Contested status. |
| 5 | alx.figure.pantaenus.bridge_line | Fixed. It now names Eusebius and matches HE V.11. |
| 6 | alx.limit.material-remains.statement | Fixed. It now agrees with `means` ("left little physical trace") and with `why_sources_cannot_answer`. |
| 7 | alx.limit.faith-alone-later-frame | Fixed in both `statement` and `means`. Both now claim only what the recorded search covered. |
| 8 | alx.limit.marriage.use_note.means | Fixed. |
| 9 | alx.force.septuagint-inheritance.description | Fixed, but the fix made a new number mismatch. See finding 2. |
| 10 | alx.dw.apostolic.not_for | Fixed. |
| 11 | alx.story.didymus-meeting.not_for | Fixed. |
| 12 | "ecology" leftovers (4 fields) | Fixed. A grep of voiced fields finds no other "ecology", "this world's" or "the window" outside the analytic forces and the unvoiced `senses` card lines. |
| 13 | alx.figure.origen.bridge_line | Fixed. |
| 14 | alx.story.leonides-martyrdom.absent_detail | Fixed. |

## Findings

| # | record id.field | severity | what is wrong | the fix |
|---|---|---|---|---|
| 1 | alx.core.alexandria.thin_topics.note (Didymus); alx.story.didymus-meeting.absent_detail | minor | "his books are not before us to quote" has the same in-world defect that round 1 finding 8 removed from `alx.limit.marriage` ("is not before us in detail"). Didymus died in 398 and his books were in Alexandria's hands. The thin-topic rider reaches the voice, so the phrase can lead it to say his books were lost to us. That would be hindsight. The round 1 review supplied this wording itself, so the error came from the review, not the drafter. | thin_topics note: "We cannot speak for Didymus in his own words; his books cannot be quoted here." absent_detail, second sentence: "Didymus's own books cannot be quoted here." |
| 2 | alx.force.septuagint-inheritance.description | minor | The round 2 fix ("They were our primary formative text.") is followed by "It was received from outside, and it carried Jewish interpretive questions with it." That brings back the number mismatch round 1 finding 9 was meant to remove. | "It was received from outside, and it carried Jewish interpretive questions with it." becomes "They were received from outside, and they carried Jewish interpretive questions with them." |

No other round 2 edit adds a fact, a cause or certainty. None breaches the rule. None loosens a guard.

## Ruling: the Didymus transmission and rights detail

The record no longer holding the Mingarelli, Tura and original-language detail is acceptable. None of it needs a new unvoiced field.

- **It never belonged in `thin_topics`.** `engine/m4/evidence.py` (`thin_topic_riders`) passes the note to the turn as grounding, and `gates.py` now reads it as voiced. Its job is to say what the voice cannot do. The new note does that job, and so does the edited `thinness` line.
- **`world_core` needs no etic home for it.** Every part of the detail is already kept in a canonical or tracked place:
  - The 1941 Tura recovery, the copyright situation and the translation question: `Build/worlds/alx/Open_Gaps_Tracking.md` OG-9; the etic search record `Build/worlds/alx/build/records/search_record/alx.search.didymus-tura-english.md`; and `Build/worlds/alx/Doc_02_Source_Ecology.md` section 3.4, lines 104-109.
  - Mingarelli 1769 and the fact that the vendored file is a Latin translation with no Greek: the same Doc_02 section, and the canonical corpus-map row in `cic/corpus-map/alexandria-catechetical.yaml` (`didymus-alexandria_de-trinitate-lat-grc_mingarelli1769--de-trinitate-on-the-trinity-three-books`).
  - The rule that a non-English source is never primary evidence for a Representative is a fleet-wide method rule. It is not a fact about this world, so a world record is the wrong place to restate it.
- **No record depends on the lost detail.** No file under `records/alx/` cites the Mingarelli file or the Tura material. The guards that matter stay in place: `thinness`, the Didymus `thin_topics` note, the didymus-meeting `not_for` ("quoting or detailing Didymus's own books") and its `absent_detail`.

One point for the coordinator, outside this sweep: the corpus-map row gives the Mingarelli file `role: tradition` for this world. If retrieval ever surfaces corpus-map rows to the voice, the original-language rule has to be enforced there, in retrieval, not by a note in `world_core`.

## Limits

Round 2 made no edits to `quote.text`, `story.text`, `modern_rendering` or `living_traditions`. It added no notes and deleted no records. Git state was not changed by this review.
