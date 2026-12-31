# Horizon guard review: syr, round 2 (targeted recheck)

World: syr (Syriac Christianity of Edessa and Nisibis, c. 200-410). Round: 2. Reviewer: Opus. Date: 2026-12-14.
Verdict: **PASS**

Scope: each round 1 finding (`syr_R1_review.md`) against `git diff -- records/syr/` and the "Round 2" section of `sweep/syr.md`, plus anything the round 2 edits newly introduced.

Checks run:
- `scan.py syr` printed `syr 0`.
- `gates_world.py syr` against the baseline: readability went from 125 to 112, cells-required from 9 to 6 and horizon from 23 to 0. Total findings went from 157 to 118. Compared by gate, record and field, no finding is new against the baseline.
- Limits: 85 files are modified, none added or deleted. No `quote.text`, `modern_rendering` or `living_traditions` line changed. The only key added is `voice: analytic`, on exactly 12 records.

## Round 1 findings

| R1 # | Status | Note |
|---|---|---|
| 1 | Fixed | The six later-writer quotes each differ from HEAD only by `+voice: analytic`, so the reverts are clean. No cell is orphaned. Each cell still has these voiced records: F1-E 1 (syr.dw.decides), F3-E 1 (syr.dw.outsiders-empire), F2-E 7, F3-I 19 and F5-I 4. The `not_for` lines that dropped out are covered elsewhere or are not needed in the voice: the gnats hedge is in syr.story.jacob-deliverance, caution 9 covers Ephrem, and the death-toll guard is in syr.quote.the-temple-of-the-church-of-the-christians. "Knights Hospitaller" names a later thing, so it could not sit in a voiced guard anyway. |
| 2 | Fixed | syr.story.ephrem-roll-and-vine differs from HEAD only by `+voice: analytic`. Its inbound `illustrated-by` link from syr.gravity.raza-shrara-method is not a type that `scope_completion` follows (it follows only `tension-with` and `disputed-by`), and the loader drops analytic records before compile. No new gate finding resulted. |
| 3 | Fixed | The hedge is restored in all six places, with the round 1 text. The claim now matches the limit's `divergence_note` ("rests only on later men's accounts") and caution 9 ("rests on report alone"). The new corpus line, "The women of the covenant had not one line of their own kept", does not say more than the records support. syr.limit.f5-women-own-words.why_sources_cannot_answer reads "No text composed by a bnat qyama woman - or any woman of this world - survives", and the new line states only the narrower part of that. It also drops the old unhedged "whose singing everyone heard". One small leftover is noted below. |
| 4 | Fixed | syr.dw.failures and syr.dw.unsettled carry the round 1 text exactly. The opening "You ask about our failures" frames the question as the visitor's. The records no longer contradict "Mostly, we did not see these things as failures". |
| 5 | Fixed | The Basil line has been added to syr.quote.basil-credits-a-syrian `not_for`. |
| 6 | Fixed | No voiced field names the Chronicle of Edessa now. |
| 7 | Fixed | The Simeon opening is now a paraphrase told as tradition. The Jacob line has no quotation marks and no narrator's name. |
| 8 | Fixed | The text now reads "We are strong ... We are also strong". |
| 9 | Fixed | The corpus witness now uses the "copied and kept" wording in both its text and positions[0]. |
| 10 | Fixed | "communities" replaces "ecology", and "This belongs to the Persian side" replaces "gravity". |

## Findings

| # | record id.field | severity | what is wrong | the fix |
|---|---|---|---|---|
| 1 | syr.demo.woman-authority.exchange (representative turn) | minor | Two sentences after the restored hedge ("It is told ... If so, that was public."), the turn says "not from the choirs, not from anyone". That treats the choirs as given and quietly undoes the "If so". | Replace "not from the choirs, not from anyone" with "not from the daughters of the covenant, not from anyone". |

There are no blocking findings.

## Sampled beyond the diff

I read every voiced mention of choirs or of women singing across syr. The ones the sweep did not touch keep their "later accounts" hedge, so none asserts the singing unhedged: syr.gravity.covenant-life, syr.term.madrasha, syr.term.qyama, syr.force.transmission-ongoing, and the source loci. I also read syr.dw.failures, syr.dw.unsettled and syr.dw.corpus-and-its-edges in full, and syr.core.syriac horizon, formation_logic, thinness and cautions as they now stand.
