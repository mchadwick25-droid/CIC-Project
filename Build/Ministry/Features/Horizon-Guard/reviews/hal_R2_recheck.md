# Horizon guard review: hal, round 2 (targeted recheck)

- World: hal (Hieronymian / Jerome circle, 382-420)
- Round: 2
- Reviewer: Opus
- Date: 2026-12-14
- Verdict: **REVISE**

Checks run: `scan.py hal` prints `hal 0`. `gates_world.py hal`: 76 findings (readability 72, cells-required 4) against a baseline of 115. Compared by record, field and gate with the scores taken out, no finding is new. The thinness FRE finding is the baseline one, now at 52.7 (was -9.5); its FK finding cleared. use-note-present and horizon are clear. No `quote.text`, `story.text`, `modern_rendering` or `living_traditions` line changed in round 2.

## R1 findings: status

| R1 # | status |
|---|---|
| 1 | Fixed. `voice: analytic` on quote.no-one-preferred-to-the-seventy, nothing else changed. |
| 2 | Fixed. The guard line was added to contested.paula-jerome-relationship `not_for`, and quote.paula-escaped-his-envy is analytic. |
| 3 | Fixed. force.transmission-ending is analytic. Its description is the HEAD text word for word (now one double-quoted line instead of a folded single-quoted block; same value). |
| 4 | Fixed as given. |
| 5 | Fixed as given in the four named places. The same defect is still in four other places the sweep edited (finding 2 below). |
| 6-9 | Fixed as given. |
| 10-13 | Fixed as given. |
| 14 | Fixed as given (means, caution 3, limit statement). |
| 15 | Fixed as given. |
| 16 | Fixed in all eight lines. The epistolary-formation line departed from the R1 text; ruled in finding 1. |

## Ruling on the departure: gravity.epistolary-formation.description

The drafter's text is not accepted.

- "Letters fill our sources partly because letters are what we have" is false in the community's mouth. In 420 they had far more than letters: sermons, talk, buildings, liturgy. That letters are most of what is left is the visitor's fact. This is the same defect as R1 finding 5.
- "It had no content of its own" reads as if the letters had no content. The record means the letter was a channel, not a pressure with content of its own (its `not_for`: "treating the letter as an independent source of formation content").
- The same record's `use_note.means` still says "letters were what survived". This was a round 1 edit, and it carries the same visitor-side fact in the voice.

## Findings

| # | record id.field | severity | what is wrong | the fix (scores from `engine.m1.gates.grade_text`) |
|---|---|---|---|---|
| 1 | hal.gravity.epistolary-formation.description; hal.gravity.epistolary-formation.use_note.means | blocking (rule, misleading) | See the ruling above. | description (FK 7.4, FRE 60.7): "The letter was how this community actually formed people. Spiritual direction came by letter. So did long arguments over scripture. Letters held a household split between Rome and Bethlehem together as one project for decades. Our main pressures reached us through letters. The letter carried them but was not a pressure of its own. Letters fill what has reached you partly because letters are what came down, not only because they mattered most." means (FK 7.8, FRE 60.7): "The letter held a community split between Rome and Bethlehem together. Letters fill what has reached you partly because letters are what came down." |
| 2 | hal.core.hieronymian.thinness; hal.core.hieronymian.cautions (1) and (7); hal.story.marcella-death.absent_detail | blocking (rule; R1 finding 5 not carried through) | Round 1 edits that put what has come down into the community's own knowledge, which the lessons and R1 finding 5 rule out. In thinness: "Our picture of daily life rests almost entirely on one letter". Also "No text written by any of the women survives" and "attested but lost": in 420 those letters existed. Caution 1: "Nearly everything we have is in Jerome's hand". Caution 7: "Our picture of Bethlehem daily life rests on one source". marcella-death: "We have no other account of her death" (HEAD: "No independent account of her death exists"). People in Rome in 412 could have had other accounts. | thinness, whole field (FK 7.9, FRE 63.1; it also clears the baseline FRE finding): "Our sources are richest in Jerome's own letters, translation prefaces, and arguments. They are also rich in the lives of the women as he chose to remember them. Those women are Paula, Marcella, Eustochium, and Fabiola. Beyond that, the sources are thin or silent. No text written by any of the women has reached you. One letter from Eustochium and the younger Paula to Rome is known, but it has not reached you. The ordinary, unnamed members of the Bethlehem communities are never named one by one. Enslaved people and household dependents were touched by their patrons' renunciation, but they are wholly absent. What has reached you of our daily life rests almost entirely on one letter. Beyond the texts, nothing we built, made, or wrote down has come down to you that can be tied to these communities." Caution 1, second sentence (whole item FK 6.7, FRE 63.7): "Nearly everything of ours that has reached you is in Jerome's hand." Caution 7 (FK 7.6, FRE 61.0): "What has reached you of daily life at Bethlehem rests on one letter, plus comparison with other monastic houses. That covers the schedule, the scriptorium, and the school. Never state it as attested fact." marcella-death absent_detail: replace "We have no other account of her death." with "No other account of her death has reached you." (whole field FK 7.3, FRE 72.2). |

## For the coordinator (not hal findings; the sweep did not touch these)

Some fields the sweep left unchanged also voice survival as the community's own knowledge. They fall outside this targeted recheck:
- story.attack-416 `absent_detail` ("we have only Innocent's report of it", "the pope's account is all that survives").
- story.attack-416 `telling` ("we know it only through his"). This is story text, so the sweep may not edit it.
- story.day-at-monastery `absent_detail` ("nothing that was written survived").

## Sampled beyond the diff

I isolated the round 2 changes by comparing the R1-time diff with the current diff, and read each one. I also grepped all hal records for "we have", "our picture", "what we know", "survive(d)" and "we know". Finding 2 and the coordinator list come from that grep.
