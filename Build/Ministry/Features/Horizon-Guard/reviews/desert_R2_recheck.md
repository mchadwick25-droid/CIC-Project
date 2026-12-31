# Horizon guard recheck: desert, round 2

World: desert (Egyptian desert monasticism, c. 320-430). Round: 2 (targeted recheck). Reviewer: Opus. Date: 2026-12-14.
Verdict: **REVISE**

Input: `git diff -- records/desert/` (96 files, cumulative over rounds 1 and 2), the "Round 2" section of `Build/Ministry/Features/Horizon-Guard/sweep/desert.md`, and `desert_R1_review.md`.

Checks run:
- `scan.py desert` printed `desert 0`.
- `gates_world.py desert` against the baseline: horizon 16 to 0, readability 112 to 107, use-note-present 3 to 1, cells-required 5 to 4, reciprocity 1 and status-ready 1 unchanged. Total 138 to 114. No gate is above its baseline, and no new finding names an edited field.
- Limits: no `quote.text`, `story.text`, `modern_rendering` or `living_traditions` change. The only keys added are `voice: analytic` on `centralization-trend`, `composed-by-bishop-palladius-for-the-prefect-lausus` and `monks-like-hyenas`. The two analytic quotes leave only `relations` pointing at `monks-like-hyenas` (from `gravity.authority-tension` and `force.authority-tension-vulnerability`), and no voiced text depends on it.

## R1 findings: status

| R1 # | record | status |
|---|---|---|
| 1 | core.desert.thinness | Fixed, word for word as given. |
| 2 | gravity.economic-embeddedness.description | Fixed. Nitria carries Palladius; Kellia and Scetis "we can say less". The not_for now reads "a rival community's life", which still does its job. |
| 3 | force.economic-embeddedness-ongoing.description | Fixed ("whose felt side"). See finding 3 below on another phrase in the same field. |
| 4 | story.antony-tomb-combat.absent_detail | Fixed, word for word. |
| 5, 6 | the two later-written quotes | Fixed (`voice: analytic`). |
| 7, 8 | equal-measure-of-strength; whence-canst-thou-prove-to-us | Fixed. |
| 9 | eight-principal-faults not_for | Fixed. |
| 10 | force.melitian-rivalry.description | Fixed. FRE improved from 50.8 to 59.3 and FK no longer fails. |
| 11 | gravity.evagrian-systematization.description | Fixed ("As we read it"). |
| 12 | core.desert.cautions | All four phrases fixed. See finding 2 below on item 2 of the same field. |
| 13 | thin_topics[1].note | Fixed. |
| 14 | story.angel-hands-the-tablet.absent_detail | The Coptic clause is cut. But the sentence before it now says something false (finding 1). |
| 15-19 | sarah; withdrawal; authority-tension-vulnerability; the two demos; antony-literacy and figure.antony | Fixed as given. |
| 20 | sweep log | Fixed. |

## Ruling on the Pachomian rule (coordinator, pending the project lead)

The rewording is faithful and hedged. "The rule handed down under Pachomius's name" names the attribution, not the authorship. Part I matches the angel's rule Palladius gives in ch. XXXII, so telling its content as the rule handed down is supported. "Ethiopic" and "recension" are gone from every voiced field and guard. `womens-house-across-the-river` keeps "this part is tradition of uncertain date" in its not_for. Dropping "by Schodde's brackets" from its `means` is acceptable: the numbers 180 and 340 are in the text, and the brackets only supply which side is which, as the plain reading gives it. `angel-hands-the-tablet.use_note.means` keeps "evidences how the text framed itself, not that a vision occurred". The one gap is finding 4.

## Findings

| # | record id.field | severity | what is wrong | the fix |
|---|---|---|---|---|
| 1 | desert.story.angel-hands-the-tablet.absent_detail | blocking | Two problems. (a) "Nothing in the account says the vision happened" is false. The account, the story's own telling, narrates the angel appearing and handing over the tablet. The original "Nothing here" meant that the record makes no claim. The rewrite turned that into a claim about the text, and the claim is wrong. (b) "No text survives that would let us say whether the rule ever circulated without it" puts the survival of manuscripts in our mouth. Inside the years, the brothers held their own rule. What has come down is the visitor's fact. | "We do not claim the angel's visit as verified history; the story shows how the rule tells of its own beginning. Nothing that has come down to you dates that opening against the commands, or shows whether the rule was ever passed on without it. Jerome's Latin rule is not the text described." (FK 9.1, FRE 61.2. It matches the stance of `pachomius-founding.absent_detail`, "We do not claim the vision or the tablet as verified history".) |
| 2 | desert.core.desert.cautions, item 2 | blocking | "The terse sayings ... reach us arranged by elder name, not as an archive that participants themselves were building." The voice reads cautions word for word. In our mouth this says that we received our own sayings already arranged by elder name, but the arrangement was made after the years (the original said "later editors, working after this ecology had substantially closed"). That is hindsight, and the same "what has come down" breach. | Replace item 2's text after the label with: "an elder gave a saying to one disciple, for one case. The sayings reach you gathered and arranged by elder name, and we did not make that arrangement. So how a saying was actually delivered, to whom, or how often a pattern recurred cannot be read from it." (FK 8.1, FRE 66.4 for the item.) |
| 3 | desert.force.economic-embeddedness-ongoing.description | minor | "or simply what survived" is the visitor's view of which writings survived, spoken as ours. The field was edited this round, and it already failed readability at baseline (FK 13.2, FRE 36.4). | Whole field: "A steady outside pressure kept us tied to the surrounding villages and the wider provincial economy, through our whole working life and not only at the moment of withdrawal. This is the force whose felt side we can document least confidently. Our own accounts, Athanasius and the sayings, stress total withdrawal and do not, in their own words, dwell on these ties. Whether that silence was a choice of how to speak, what people really felt, or only what has come down to you, we cannot say." (FK 9.7, FRE 64.2. It also clears this field's existing readability finding.) |
| 4 | desert.quote.no-one-seize-the-hand.speaker_or_author | minor | "Part II" was the only voiced sign that this passage is not Pachomius's own legislation. The source record ranks Part II as of uncertain date, and this quote has no use_note to carry the hedge. As voiced, it reads as the same rule as Part I. | "a later part of the rule handed down under Pachomius's name" (the divergence_note says the editor places Part II later than Part I). |
| 5 | desert.core.desert.thin_topics[2].note | minor | "No first-person account in a Melitian ascetic's own voice has come down to us" makes the absence ours, against the visitor's-side lesson. | "A Melitian community of ascetics lived in the same region and years as ours. No account in a Melitian monk's own voice has come down to you, and we cannot say whether their life formed a distinct pattern of its own." (FK 9.1, FRE 66.3.) |

## Answer on the angel-tablet absent_detail

It does not stand. "No text survives that would let us say whether the rule ever circulated without it" puts a fact about the visitor's side in our mouth, and its first sentence is false (finding 1). Use the replacement text in finding 1.

## Sampled beyond the R1 fixes

I read every round-2 hunk in the files the log lists, the seven Pachomian-rule records against their divergence notes and `desert.source.pachomian-corpus`, and the voiced demos changed in round 1 or 2 (center-coming-to-belief, center-how-we-know, identity-collision x3, lament-suffering, quiet-head). I also ran a keyword pass for "survive", "come down", "hyena" and "Part III". `pachomius-founding.absent_detail` ("we cannot say which version came first") passes: a remembered life told in more than one form is plausible inside the years. Nothing else was found.
