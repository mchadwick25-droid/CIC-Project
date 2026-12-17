# Record-talk sweep, don: detector widening, R1 review
Reviewer: Opus
Date: 2026-12-16
Cycle reset: Mark's ruling A widened the detector after clearance (significant new material, Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.
Scope: the edits logged under "## Detector widening, new cycle (Mark's ruling A, 2026-12-16)" in sweep/record-talk/ don.md. Text read on disk and in `git diff -- records/don`. The diff also holds the Cap-ruling line in don.story.lucilla-consecration-dispute; that line was reviewed separately (don_recordtalk_CapRuling_review.md) and is outside this scope.

## Per-edit verdicts

**don.contested.circumcellion-agonistici, use_note.not_for. Sound.**
"a claim that anyone but Augustine gives agonistici as their own name for themselves". Same guard; "gives" carries the single-teller limit that "confirms" carried.

**don.dw.not-a-death-wish, use_note.not_for. Sound.**
"...or that the martyr texts tell how Donatists actually behaved". Same guard, same scope.

**don.dw.walking-to-one-font, positions. REVISE (finding F2).**
On disk: "our own council received clergy it had condemned without repeating either baptism or ordination, which is the one case we hold of the door being wider than the rule sounds".

**don.figure.augustine, bridge_line. REVISE (finding F1).**
On disk: "He kept more of our own arguments than anyone else did - by quoting them in order to take them apart - and after the Conference went wrong for us, he wrote the defense of using the state against us."

**don.gravity.circumcellion-agonistici, use_note.not_for. Sound.**
"a claim that anyone but Augustine gives the name agonistici". Same guard and limit.

**don.story.conference-of-carthage-411, use_note.not_for. Sound.**
"a claim that the transcript gives the court's verdict". Same guard. It agrees with the record's own absent_detail ("The verdict is not here. The numbered acts we have break off before any sentence is pronounced").

No quote touched.

## Findings

**F1. don.figure.augustine, bridge_line: the archivist claim survives the word swap.**
Swapping "preserved" for "kept" changed the word but not the frame. "He kept more of our own arguments than anyone else did" ranks Augustine as the channel through which Donatist writing reaches a later reader. That is true only from today's view of what survives. A Donatist speaking within the world's own years still held Parmenian's, Petilian's and Gaudentius's books and letters, so on this side of the horizon he did not keep more of them than anyone else did. What the voice can say from inside its own time is what Augustine did: he quoted our arguments, more than anyone else, so that he could refute them. The record's sources support that directly (Answer to Petilian, "three books quoting Petilian's own letters clause by clause"), and so does the divergence note. The old sentence also ran to about 40 words.
Replacement (whole field):
"A bishop of the other communion, not one of us. He quoted more of our own arguments than anyone else did, so that he could take them apart. After the Conference went wrong for us, he wrote the defense of using the state against us."

**F2. don.dw.walking-to-one-font, positions (last item): "the one case we hold" is ambiguous, and the item runs long.**
In a positions field, which lists what this church held, "the one case we hold" reads first as "the one case we maintain or teach". The intended sense is "the one instance we know of". A reader can therefore misread a limit on our knowledge as a doctrinal stance. The item is also one 31-word sentence.
Replacement (whole list item):
"our own council received clergy it had condemned without repeating either baptism or ordination. That is the one time we know of when the door was wider than the rule sounds"

## Gate results
- `rt_hits.py don`: TOTAL 0.
- `python3 -m engine.m10.cli records don`: PASS.
- Neither replacement adds a record_talk form (checked against the record_talk patterns in horizon_definition.yaml).

Verdict: REVISE
