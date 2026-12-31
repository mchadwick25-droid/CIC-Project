# Horizon guard review: don, round 3 (targeted recheck, final at the cap)

- World: don (Donatist Christianity of North Africa, 311-439)
- Round: 3
- Reviewer: Opus
- Date: 2026-12-14
- Verdict: **PASS**

Scope: only the five round 2 findings, the coordinator's item (the "central pattern" / "supporting pattern" wording in four restored `use_note.means` lines), and whether round 3 brought in anything wrong, unsupported or breaching. Round 3 of a cap of 3: only something wrong, unsupported, misleading or a breach blocks.

Checks run: `scan.py don` prints `don 0`. `gates_world.py don` against the baseline: reciprocity 52 (52), readability 206 (221), status-ready 25 (25), cells-required 28 (30), horizon 0 (26). With scores taken out, no finding line is new. None of the touched fields fails readability any more (the round 2 baseline had FRE failures on the descriptions of `conference-of-411-verdict`, `diocletianic-traditio-demand`, `circumcellion-agonistici`, `ministerial-purity` and `refusal-of-imperial-legitimacy`; all are gone). `parallel-hierarchy` description still scores FRE 54.4, down from 46.2 at baseline; it was not touched in round 3. The one-sentence `means` gate passes on all four changed lines.

## Round 2 findings: status

| R2 # | status | note |
|---|---|---|
| 1 | fixed | `force.conference-of-411-verdict.description` is the round 2 text word for word, in four paragraphs. |
| 2 | fixed | `gravity.refusal-of-imperial-legitimacy.use_note.not_for[0]` is the round 2 text exactly. The three dates are whole again. |
| 3 | fixed | `not_for[2]` is the round 2 text exactly. `means` keeps the round 2 text, with "is a central pattern" changed to "stood at the center of Donatist life;". That keeps it one sentence and drops the build word "record's synthesis". See the naming note below. |
| 4 | fixed | `gravity.rebaptism-boundary.description` opens with the round 2 paragraph exactly. The rest is unchanged. |
| 5 | fixed | Both `force.diocletianic-traditio-demand` and its twin `force.diocletianic-persecution-traditio-demand` end with the round 2 text. |

## Coordinator item: classification wording in `means`

All four lines were changed, and the meaning holds:
- `church-of-the-martyrs` and `refusal-of-imperial-legitimacy`: "is a central pattern" became "stood at the center of Donatist life".
- `ministerial-purity`: it became "was central to Donatist life".
- `circumcellion-agonistici`: "are a supporting pattern" became "matter". That is weaker, not stronger, and still true inside Numidia.
- `parallel-hierarchy`: "a supporting institutional container ... central patterns" became "the structure around the central practices". It is faithful.

No classification term is left in these four `means` lines.

**The naming question.** You asked whether "Donatist life" means the voice now names itself with its opponents' word. It does use their word. Two things keep this from being a breach introduced in round 3:
- The tradition half of the rule forbids voicing another tradition beyond documented mutual awareness. Calling ourselves by our rivals' word for us is a different matter: it is about how we name ourselves.
- The world already uses "Donatist" as its own descriptive name throughout:
  - 36 `means` lines across the world use it, including the untouched `martyr-cult-identity` ("Donatist identity centered on the martyrs").
  - `voice_craft.fidelis-voice` says "a bishop of the Donatist communion".
  - The round 2 fix text itself has "279 Donatist bishops".
  - Our own bishops did sign "of the party of Donatus" in a petition inside our years (`term.pars-donati`).

So the line is not wrong or unsupported, and it does not break the rule. It also does not go against how the world speaks elsewhere. Still, the three new phrases add the outsider's name where the world's own word costs nothing. The world's own `term.pars-donati` warns against using "Donatist" as a neutral label, and the voice names itself "the Church of the Martyrs". Exact text follows in "For the coordinator". This is not blocking.

## Findings

None blocking. None minor inside scope.

## For the coordinator (not findings; exact text)

1. Use the world's own name in the three new `means` lines. Each stays one sentence, and each uses the same "our church" the rebaptism description already uses.
   - `don.gravity.church-of-the-martyrs.use_note.means`: `The conviction of being the persecuted true church, proved by suffering, stood at the center of our church's life; it was lived in yearly graveside commemoration, the Passio texts and the Deo laudes stones, and it rests on our own words more than any other.` This also fixes the broken parallel "stood ..., lived ..., and resting".
   - `don.gravity.refusal-of-imperial-legitimacy.use_note.means`: `The lived stance that the state cannot judge the true church, shown in rejecting the Rome and Arles rulings of 313 and 314 and holding out under law through 411, stood at the center of our church's life; to see it as one stance is partly a reading of those acts.`
   - `don.gravity.ministerial-purity.use_note.means`: `The doctrine that a sacrament stands or falls on the giver's unbroken purity, which the traditio charge against Felix of Aptungi made the schism's founding question, was central to our church's life; Petilian's words attest it, but the argument for it comes mostly via Augustine.`
2. This is a world-level question for don's build thread, not for this sweep. Should the voiced fields keep "Donatist" as the communion's descriptive self-name? That covers 36 `means` lines, `voice_craft` and `world_core`. Or should they use the world's own terms ("the church", "the Church of the Martyrs", "our communion") and keep "Donatist" for the visitor's word ("what you call Donatist")? `term.pars-donati` already rules out treating it as neutral. This is an `Open_Gaps_Tracking.md` entry for don, not a horizon-guard fix.
3. Classification wording remains outside the five `means` fields. Not in scope this round:
   - `don.gravity.circumcellion-agonistici.use_note.not_for[0]` has "a supporting pattern for the Donatist world as a whole". Replace it with: `a claim that the agonistici shaped our whole church, beyond Numidia`.
   - `don.gravity.parallel-hierarchy.use_note.not_for[0]` has "a central formative pattern equal to purity, rebaptism and the martyr cult". Replace it with: `a claim that the hierarchy formed people as directly as purity, rebaptism and the martyr cult did`.
   - The unrestored twin `don.gravity.parallel-institutional-hierarchy.use_note.means` still says "a supporting institutional container within which the central patterns operate". Replace it with: `We built a complete rival church of bishops, basilicas and councils, the structure around the central practices, which formed people only through them.`

## What else I read

I compared every round 3 field with the round 2 text and with HEAD. Round 3 brought in no new fact, date, attribution or certainty. It edited no quote, story text, `register`, relation or status, and it deleted no record.
