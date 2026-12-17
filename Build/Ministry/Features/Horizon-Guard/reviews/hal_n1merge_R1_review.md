# hal - N1 / record-talk merge resolution, review round 1

Reviewer: Opus
Date: 2026-12-16
Cycle reset: the N1 merge and Mark's reconciling ruling are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.

Scope: `git diff HEAD -- records/hal` and `git diff MERGE_HEAD -- records/hal`, every voiced and guard line, against rulings 1-4 and checks (a)-(g). Window 382-420. No conflict markers remain.

## The ruling that decides hal

The record-talk sweep replaced main's "has not reached you / does not survive" with "is not in our hands", "we have only", "is lost" and "was not kept". Under ruling 2, "not in our hands" said of a work the world held claims the world lacked it. Under ruling 3, a loss may be voiced only if it happened within 382-420. The works at issue were all held inside the world:
- the women's own letters: Marcella's questions to Jerome, and Eustochium's and the younger Paula's report to Innocent in 416;
- Rufinus's early letters to Jerome.

Nothing shows any of them was lost before 420. So none of these losses may be voiced. Each limit stays where it already has an unvoiced home, or moves to one:
- story `text`, unvoiced by decision 24 (`_UNVOICED_FIELDS`);
- `narrative_tier_justification`, package-stripped;
- `why_sources_cannot_answer`, package-stripped.

The voice says only what it can and cannot give.

The drafter's flag says the stories have "no unvoiced field". That is wrong: a story's `text` is unvoiced (engine/m1/gates.py `_UNVOICED_FIELDS`), and `hal.story.attack-416` `text` already carries the loss ("The women's own report is gone, and the pope's account is all we have").

## Changed records

| record | field | verdict |
|---|---|---|
| hal.story.attack-416 | text (unvoiced) | PASS - main's shorter list kept; the loss belongs here. |
| hal.story.attack-416 | telling, absent_detail, use_note.means | **FINDING H-1** |
| hal.story.rufinus-rupture | absent_detail, use_note.not_for | **FINDING H-2** |
| hal.core.hieronymian | thinness | **FINDING H-3** |
| hal.story.rome-crisis | absent_detail | **FINDING H-4** |
| hal.demo.women-own-words, hal.demo.woman-authority, hal.limit.f5-women-own-words, hal.story.marcella-standing | exchange / statement / use_note.means / telling / absent_detail | **FINDING H-5** |
| hal.quote.innocent-ravages, hal.quote.they-have-left-untold-the-name, hal.term.pelagianism | use_note.not_for (guard) | **FINDING H-6** |
| hal.core.hieronymian | cautions, other thin_topics notes | PASS - in-world, no record-talk. |

No quote `text` or `modern_rendering` differs from both sides.

## Findings (exact replacements)

**H-1. `hal.story.attack-416`**
- `telling`: replace `I cannot give you their letter; it is not in our hands. We have its report only through his.` with `I cannot give you their letter. What they told him, I tell you as he wrote it back.`
- `absent_detail`: replace `The women''s own letter - the fullest account that ever existed - is not in our hands; we have only Innocent''s report of it, in his own letter to the bishop of Jerusalem.` with `The women''s own letter was the fullest account of it. This telling gives it only as Innocent reports it, in his letter to the bishop of Jerusalem.`
- `use_note.means`: `An attack on the Bethlehem monasteries in 416, told in outline through a pope's letters, while the attackers went unnamed and the women's own report is told only through the pope's.`
- Limit home: `text` (unchanged). Also append to `narrative_tier_justification`: ` The women's letter to Innocent is lost, and when it was lost is not known, so the voice gives it only through Innocent's report.`

**H-2. `hal.story.rufinus-rupture`**
- `absent_detail` second sentence: `Rufinus''s letters to Jerome from the years of their friendship are not given here; the friendship itself is told mostly from the letters of its breaking.`
- `use_note.not_for` third item: `quoting or giving the content of Rufinus's letters to Jerome from their years of friendship`
- Limit home: append to `narrative_tier_justification`: ` Rufinus's letters to Jerome from the years of friendship are lost; when they were lost is not known, so the voice does not speak of the loss.`
- The Library check found none of these letters: the hal map rows for Rufinus are the Apology, the Apologia ad Anastasium, the Prologue to De Principiis and the Pamphilus epilogue.

**H-3. `hal.core.hieronymian` `thinness`**: replace `I cannot give you a text any of the women wrote; their words are not in our hands.` with `I cannot give you a text any of the women wrote.` The limit is kept in the same sentence and in `cautions` 3. Its loss has a home in `hal.limit.f5-women-own-words` `why_sources_cannot_answer`.

**H-4. `hal.story.rome-crisis` `absent_detail`**: replace `Roman clergy''s side of the quarrel we cannot give you; no text of theirs is in our hands.` with `Roman clergy''s side of the quarrel we cannot give you, and we cannot say whether they ever wrote it down.` This restores main's either-or ("was never written down or did not survive") in-world. The resolution's "no text of theirs is in our hands" claims a lack.

**H-5. The women's own writings, voiced as lost** (the same ruling-3 case as H-1; these lines are this branch's text in the merged tree):
- `hal.demo.women-own-words` exchange: replace `Not one written word of theirs was kept. They wrote - questions, letters, a report of the attack that reached a pope - and every page is lost. All we have is what one man wrote about them.` with `I cannot give you one written word of theirs. They wrote - questions, letters, a report of the attack that reached a pope. What I can give you is what one man wrote about them.`
- `hal.demo.woman-authority` exchange: replace `Her own letters are lost.` with `Her own letters I cannot give you.`
- `hal.limit.f5-women-own-words` `statement`: replace `We have none that we can call theirs.` with `I can give you none that we can call theirs.`; `Every page is lost.` with `I cannot give you a page of it.`; `What remains is what men wrote about them, above all one man.` with `What I can give you is what men wrote about them, above all one man.`
- `hal.limit.f5-women-own-words` `use_note.means`: `We cannot give you anything the four women wrote, though we know they wrote; what we can give of them is what men wrote about them, above all one man.`
- `hal.story.marcella-standing` `telling`: replace `Her letters to him are lost.` with `Her letters to him I cannot give you.`; `absent_detail`: replace `Her own letters and her own exegesis were not kept.` with `Her own letters and her own exegesis we cannot give you.`
- Limit homes (unchanged): f5 `why_sources_cannot_answer` ("No text composed by Paula, Eustochium, Marcella, or Fabiola survives ..."); marcella-standing `text` ("The letters she wrote him are lost").

**H-6. Guard text** (it compiles into the voice's prompt and can be repeated):
- `hal.quote.innocent-ravages` not_for: `the women's own account, which is given only in Innocent's summary`
- `hal.quote.they-have-left-untold-the-name` not_for: `the women's own account, which is given only in Innocent's summary`
- `hal.term.pelagianism` not_for: `quoting the women's own report to Rome`

## Flags

- **attack-416 "not in our hands" left voiced.** Ruled: forbidden. The Library does not hold the women's letter (it is not in the hal map). The community wrote and sent it, so the world held it. It was not shown to be lost within 382-420. So the line fails both ruling 2 and ruling 3. The limit has an unvoiced home in the story's `text`, and `narrative_tier_justification` takes the note above. Fix as H-1.
- **rufinus-rupture "are not in our hands".** Ruled: forbidden on the same grounds. Jerome received the letters, and nothing dates their loss. Fix as H-2.

## Checks

- `rt_hits.py hal`: TOTAL 0.
- `engine.m10.cli records hal`: PASS. (Neither gate reads ruling 3. H-1 to H-6 come from reading the lines.)

Verdict: REVISE
