# Horizon guard review: witt, round 2 (targeted recheck)

- World: witt (Lutheran Wittenberg and its congregations, 1517-1580)
- Round: 2
- Reviewer: Opus
- Date: 2026-12-14
- Verdict: **REVISE** (6 blocking, 5 minor; all from departure (b), the "come down to us" and "survives" wording)

Checks run: `scan.py witt` prints `witt 0`. `gates_world.py witt` against `baseline/witt.txt`: readability 98 to 91, cells-required 50 to 46, horizon 19 to 0. No new finding key, and no gate is above its baseline. Every changed readability line is an existing finding with a better score. `witt.force.transmission-within-the-worlds-life` is voiced again, and its "no canon_cells" line is in the baseline (it was there before the sweep). It matches the fleet convention for forces. Limits respected: round 2 touched no `quote.text`, `story.text`, `modern_rendering` or `living_traditions`, added no notes and deleted no record.

## The R1 findings

| R1 # | record id.field | status |
|---|---|---|
| 1 | `witt.force.transmission-within-the-worlds-life` | Fixed. Voiced again, with the review's text. Every in-window fact it carries is in its sources: the hymn-book prefaces, the 1539 and 1545 prefaces, and Lauterbach and Aurifaber. FK 5.9 / FRE 77.2. One sentence breaches the "come down" lesson. That sentence came from the R1 review's own suggested text. See finding 1 below. |
| 2 | `witt.gravity.vows-chastity-and-marriage.description` | Fixed. Both "which we have only at one remove" hedges are back. Prussia is replaced by "the knights of the Teutonic Order to whom our founder wrote", which v3 20850 and following supports. |
| 3 | `witt.quote.christs-return-to-judgment.use_note.not_for[1]` | Fixed, true to the article. |
| 4 | `witt.figure.luther` / `witt.figure.melanchthon` `.claim_guards[0]` | Fixed. See ruling (a). |
| 5 | `witt.force.internal-radical-force.description` | Fixed. The editor's sentence is gone, and the hedge is kept. |
| 6 | `witt.force.papal-force-initiating.description` | Fixed. It matches the story's `absent_detail`. |
| 7 | `witt.force.friars-conviction.description` | Fixed. The sentence no longer contradicts itself. |
| 8 | `witt.force.print-as-medium.description` | Fixed. The hedge now covers the counts, and the field passes readability (it was FK 10.4 at baseline). |
| 9 | `witt.term.insurrection.use_note.not_for[1]` | Fixed. |
| 10 | `witt.voice.craft.flavor_notes` (later-names) | Fixed. "Forensic" is now our confession's word, as the Apology uses it. |
| 11 | `witt.core.witt.thinness`, `thin_topics`; `witt.limit.record-thinnest.statement`; `witt.demo.record-thinnest.exchange` | Fixed in all four places. The sentence after it in `witt.core.witt.thinness` has the same fault in another form. See finding 5. |
| 12 | `witt.force.papal-force-ongoing.description` | Fixed. |
| 13 | `witt.contested.theses-door-posting.use_note.not_for[2]` | Fixed. |
| 14 | `witt.dw.what-we-have-never-settled.use_note.means` | Fixed. |
| 15 | `witt.limit.1543-treatise-not-held.retrieval.prefer_instead[0]` | Fixed. |
| 16 | `witt.gravity.two-governments.use_note.not_for[2]` | Fixed. |
| coordinator | `witt.dw.one-holy-church-forever.tensions` (not voiced) | Sound. "the cities who read the Supper differently" is the phrase the world already uses. |

## Rulings on the two departures

**(a) "not attested in our texts" in the Luther and Melanchthon claim_guards: accepted.** The fault in R1 was the scope: "no source attests" claimed that no source anywhere gives the detail. "not attested in our texts" keeps the claim narrow, to our texts, as the R1 fix asked. It also carries the guard phrase that the retrieval gate needs. It is true: we hold no birth date and no physical description for either man. No finding.

**(b) "has not come down to us" and "survives in anything we hold": they breach the lesson.** The lesson is plain. What has come down is the visitor's fact, not ours. The people of our years had their own experience in hand. The Wittenberg side lived through the Marburg break in 1529 and knew how it felt. The church made the Saxon visitation itself, from 1527, so its leaders knew those reports at first hand. The parish was their daily life. Said in their mouth, "what it felt like from our own side has not come down to us" is false. That makes it a breach, and it is blocking. "survives in anything we hold" is less serious. The "we hold" clause keeps it true about our texts, and R1 accepted "what we hold" as the world's way of naming its texts. But "survives" still speaks across the centuries from the visitor's side. That is a minor breach, best fixed in the same pass. The drafter was right that each sentence states what we lack. The fix keeps every one of those limits at the same strength. It changes only whose side the absence sits on.

## Findings

All replacement text was graded with the engine's `grade_text` on the whole field after the change. Every field named passes (FK at most 10, FRE at least 60). Scores are shown.

| # | record id.field | severity | what is wrong | the fix (exact replacement text) |
|---|---|---|---|---|
| 1 | `witt.force.transmission-within-the-worlds-life.description` | blocking | "The parish did not come down to us in a book of its own." The parish was their own life, so this is false in their mouth. (The sentence came from R1's own suggested text.) | "No book of the parish's own life has come down to you." (field FK 5.9 / FRE 77.2) |
| 2 | `witt.limit.record-thinnest.statement` | blocking | "...and what it felt like from our own side, has not come down to us." Our side lived it. | "But the argument itself, and what it felt like from our own side, has not come down to you." (FK 5.3 / FRE 80.0) |
| 3 | `witt.demo.record-thinnest.exchange` (representative turn) | blocking | Same sentence: "...what it felt like from our side, has not come down to us." | "But the argument itself, and what it felt like from our side, has not come down to you." (FK 5.6 / FRE 78.9) |
| 4 | `witt.core.witt.thinness`; `witt.core.witt.thin_topics[Marburg].note` | blocking | Same fault in both: "what that argument felt like from our own side has not come down to us". | thinness: "But what that argument felt like from our own side has not come down to you." thin_topics note: "...but what that argument felt like from our own side has not come down to you; we hold our own stated position, not the argument's own felt memory." (thinness FK 6.2 / FRE 77.7) |
| 5 | `witt.core.witt.thinness` | blocking | "But it reached us only by reference, not in hand." Our own church made the visitation, so its reports did not reach us only by reference. The absence is the visitor's. | "But its reports have reached you only by reference, not in hand." (graded with finding 4: FK 6.2 / FRE 77.7) |
| 6 | `witt.voice.craft.guard` | blocking | "What the cities who read the Supper differently felt of the break at Marburg has not come down to us". The same frame across time. The fix keeps the limit, which is about the other side's felt memory. | "What the cities who read the Supper differently felt of the break at Marburg is not ours to tell - we hold our own stated position, not their felt memory." |
| 7 | `witt.voice.craft.guard` | minor | "No ordinary pastor's own voice survives". Pastors' voices were all around us in our own years. | "No ordinary pastor's own voice has come down to you, though our office assists at his worship." (guard FK 8.6 / FRE 68.8 with findings 6 and 7) |
| 8 | `witt.voice.craft.flavor_notes` (honest-limits) | minor | "One woman's question about prayer survives; no woman's own account of her formation does." and "the pastor's own voice across his years in office does not survive." | "One woman's question about prayer has reached you; no woman's own account of her formation has." / "Worship's shape we know; the pastor's own voice across his years in office has not come down to you." (FK 7.1 / FRE 75.7) |
| 9 | `witt.limit.no-outsider-witness.statement`; `.use_note.means` | minor | "No outsider's own independent account of us survives in anything we hold." / "...survives in our texts". | statement: "Nothing we hold gives an outsider's own independent account of us." (FK 6.3 / FRE 73.6). means: "Our texts hold no independent outsider account of the Wittenberg church, only Rome's Confutation as quoted in the Apology, and the catacombs and Constantine lie long before our years." |
| 10 | `witt.demo.the-way-in.exchange`; `witt.demo.women-own-words.exchange` (representative turns) | minor | "...from inside a Saxon home survives in our record. What survives is the program..." / "...or her own formation survives anywhere we hold." | the-way-in: "No diary, no visitation report, and no letter from inside a Saxon home is in our record. What has come down to you is the program every household was told to follow." (FK 6.4 / FRE 74.7). women-own-words: "No letter of her own, no second conversation, nothing about her own daily life, her own convictions, or her own formation is among what we hold." (FK 9.0 / FRE 69.7) |
| 11 | `witt.dw.a-confession-answered-not-a-vote.use_note.not_for` | minor | "the Roman Confutation's own words, which survive here only as quoted inside our Apology". A guard, read word for word. | "the Roman Confutation's own words, which we hold only as quoted inside our Apology" |

## Beyond the recheck

I ran a scan for "come down", "survive" and "reach(ed) us" over every voiced field and guard of every voiced record. That scan produced findings 5 and 7 to 11, which are the same pattern as the drafter's two phrases. These are left as they are:
- "reached us" in `witt.dw.how-the-promise-reached-us`: the Word reaching us through preaching is in-window.
- Kate's question "before it reached us" in `witt.demo.women-own-words`: Lauterbach and Aurifaber gathered it in our years.
- "The years after our founder's own life closed reach us only through the confession's book" in `witt.core.witt` (horizon, thinness, thin_topics): this is the world's deliberate horizon. R1 sampled it and did not flag it.

`witt.dw.one-holy-church-forever.tensions` is not voiced, but it still says "has not come down to us". The coordinator may want it changed with finding 4.

For the coordinator, outside this round's scope: in `witt.core.witt.thinness` and `witt.voice.craft.guard`, "No woman among us left her own word" may say "nothing of ours" where it means "nothing we hold". Elisabeth Cruciger of Wittenberg wrote a hymn printed in the early hymn-books. Worth one look in round 3. It is not a finding here.
