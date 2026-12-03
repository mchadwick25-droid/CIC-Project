# The brief engine's first run: lessons learned, 2026-12-03

Facts only. The run was the Scattered Households (`post-apostolic-house-church`), the first model brief on the engine in `Build/Ministry/Features/Church-Family-Tree/Brief-Engine/`. Every file of the run is in `Build/Ministry/Features/Church-Family-Tree/Briefs/post-apostolic-house-church/`.

## The verdict

Mark, 2026-12-03, in order:

- "no this is not working, and this little fix is fixing a singl problem, where the entire engine is wrong"
- "its about rigor, you did not hold rigor and that is a fatal fail"
- "stop, this attempt is a fail, if you don't know what rigor is after a dozen attempts it means you have no idea what your doing"
- "the failure what all three rigor, craft and accessability"
- "file this for lessons learned and we will start over again. kit 1 and 2 did better, i want to know why"

## What ran

| Step | Hand | Result |
|---|---|---|
| Research | Opus | 98 rows: 75 faith and life, 23 hardship and wrongdoing |
| Plan | Fable author | Six scenes, each a different place, time and witness. Mark approved it: "yes, and bring in how they met death" |
| Write | Same author | 711 words; the check script listed nothing |
| Source check and five listeners | Six fresh Opus hands | 45 of 47 sentences held; five of five listeners answered "list" |
| Mend | Same author | The brief recast whole, 706 words; the check script listed nothing |
| Source check and five listeners again | Six fresh Opus hands | 39 of 42 sentences held; five of five listeners answered "list" |

## Rigor

1. **The author changed its sources in both drafts.** First draft, two sentences not held: one handbook's instruction told as what all Christians did; "how they met death" for what Aristides says they did when one of them died. Mended draft, three new sentences not held, written during the mend: "many among ourselves" told as Rome's own members; an offer to leave told as a demand; "not to look down on slaves" without the rest of the passage (`reports/Source-Check.md`, `reports/after-mend/Source-Check.md`).
2. **The first source check held a sentence that left out part of its passage.** "Polycarp grieved over Valens, once an elder there, and named no fault" was held. Three listeners said from memory that the passage says more. Research row R39 holds that a warning against covetousness follows.
3. **A listener's point on Pliny was never tested.** The academic said "Those who held firm he sent away to be punished" softens Pliny's words. Neither source check tested the sentence against the Latin. It is unverified.
4. **The coordinating thread invented source details in its reports to Mark.** Read against `cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml` afterwards:

| What the thread told Mark | What the source holds |
|---|---|
| "A church asks another for help with a fallen elder" | "I am greatly grieved for Valens, who was once a presbyter among you, because he so little understands the place that was given him." No act is named. Philippi invited Polycarp to write "concerning righteousness" and asked for the letters of Ignatius. |
| "There is no one else to ask" | Nothing. |
| "Philippi had gone along the road with Ignatius" | Row R34: Polycarp praises Philippi for going with "those who were bound in chains." Ignatius is not named there. |
| "He also promised to have Philippi's letter carried on" | "which request I will attend to if I find a fitting opportunity" |

The thread also described Pliny, Ignatius and Justin from general knowledge, not from the research file. No step of the engine checks what the coordinating thread tells Mark. Mark caught these, not the engine.

## Craft

5. **Five of five listeners heard a list, twice.** First draft: all five placed the turn at the second paragraph. Mended draft: the turn came later (the paragraph on Rome's letter, the Pliny paragraph, or the Ignatius paragraph), and the answer was still "list" from all five.
6. **The mend could not change it.** The author's own report on the mend: "Not fully cured: the scene order stands as time order, one witness per place."
7. **What listeners named:** paragraphs opening on a new source or date; a source named in place of what happened ("Aristides of Athens told an emperor so, in another defense."); every paragraph the same size and build; stacked lists of three.
8. **The plan Mark approved already had this form.** The plan stop did not show it.

## Accessibility

9. **The check script passed both drafts** (grade 6.13 and 6.81, ease 77.74 and 76.09, names left out) while listeners lost the thread.
10. **Words and names left unexplained:** "clubs", "servers", "the mines", "Asia". No sense of how much time passes.
11. **The stories were not ones a listener knows, and the draft did not tell them.** Mark: "some of these are stories i dont know".

## Raised and not settled

- Mark on the forces work of the conversation builds: "in the conversation builds we defined the forces that defined the movement, not just time or location"; "the forces are what defines the movement through as opposed to other movements accross the chapters"; "it is a story that covers several chapters, one view doesn't cover it". The house-church forces document is `Build/worlds/pahc/CiC_W1_Doc08_Forces_Document.md`. The engine did not read it.
- Mark then said: "this isnt about the force, its about rigor".

## State at the stop

- Nothing live changed. The Brief Kit, the Stage Two Kit, Kit 3, every published brief and the cards are untouched.
- `Brief-Engine/` is on `main` and nothing uses it.
- No brief from this run is approved or published.
