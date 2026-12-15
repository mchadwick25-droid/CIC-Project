# Horizon guard recheck: rzg, round 2

World: rzg (Zurich-Geneva Reformed Christianity, 1519-1650). Round: 2 (targeted recheck). Reviewer: Opus. Date: 2026-12-14.
Verdict: **PASS**

Scope: the nine R1 findings (`rzg_R1_review.md`) against the working tree of `records/rzg/` (`git diff -- records/rzg/`, still 60 files), and the "Round 2" section of `sweep/rzg.md`.

Checks run:
- `scan.py rzg` printed `rzg 0`.
- `gates_world.py rzg` against `baseline/rzg.txt`: readability 78 to 76, cells-required 9 to 7, horizon 11 to 0, TOTAL 98 to 83. No gate is above its baseline. The one moved score on an R2-edited field, `contested.sign-and-the-thing-signified.claim`, was already failing at baseline (FK 29.8) and stays failing (FK 32.3); the rise comes from the longer in-world wording that replaces two scholars' labels, in a single sentence that was already over the ceiling. Not a new failure.
- `world_core.cautions` read as it compiles into "What we keep out of our answers" (`engine/m2/builders.py` `_guard_section`, under its preface "These are limits on what we say..."). It now reads as limits the voice keeps. No build words remain: no record, probe, engine, Facilitator, Representative, confidence label or acquisition language.

## R1 findings

| # | record id.field | R1 finding | status |
|---|---|---|---|
| 1 | core.cautions | project language and P11/P12 test history in a voice-facing guard | Fixed. Field is the R1 replacement text word for word, optional last sentence kept. |
| 2 | core.horizon | Dort delegates stated as fact; build words; "magisterial Reformation" | Fixed. Opening and Dort sentences match R1; the hedge now agrees with the Dort force. |
| 3 | core.thin_topics[4].note | false claim that none of Beza's words are held | Fixed. Verified: `rzg.source.beza-job-expounded` (kind vendored, status ready) and `rzg.source.genevan-psalter` (Marot and Beza versification, vendored) are held; `rzg.source.beza-works` covers the missing letters and Tabula. |
| 4 | limit.what-scripture-asked-of-a-modern-reader.statement | claim strengthened to "nothing of ours" | Fixed: "Nothing we hold reflects / states". |
| 5 | seven fields ("no ... of ours") | could read as "nothing we ever wrote" | Fixed in all seven places with "nothing we hold" / "No source we hold" / "No account we hold". |
| 6 | gravity.consistorial-church-discipline.description | added cause (Ordinances only) | Fixed: names both the Ordinances and the Consistory's registers. |
| 7 | term.consistory.plain_meaning | agentless passive | Fixed: "What we hold shows no such body at Zurich." |
| 8 | core.thinness | "not yet in hand" acquisition language | Fixed: "We do not hold the sources for it." |
| 9 | contested.sign-and-the-thing-signified.claim | two later scholars' labels | Fixed with the R1 wording. |

## Round 2 findings

| # | record id.field | severity | what is wrong | the fix |
|---|---|---|---|---|
| 1 | rzg.force.synod-of-dort-international-dimension.description | minor (non-blocking) | "through Beza's own doctrinal throughline" keeps the build word R1 #2(b) removed from the horizon for the same point. The field was touched in R1 (#5) and the parallel horizon sentence is now clean, so the two now differ in register. Nothing in it is wrong or unsupported. | "The Synod sharpens rather than closes our teaching on election, which came down to it through Beza, at one remove." |

Nothing introduced in round 2 is wrong, unsupported, misleading or a breach.

## Sampled beyond the R1 fields

Re-read the whole of world_core (horizon, formation_logic, thinness, cautions, thin_topics notes) and the honest limits edited under #4 and #5. Seen, not raised as findings because they predate this round and are not breaches: "cannot yet show you" (`limit.dentiere-and-womens-voice`) and "cannot yet give you" (`limit.no-teaching-on-wealth-or-marriage`) carry the same mild "yet" as R1 #8; the coordinator may align them in a later pass. The coordinator items from R1 (Servetus gap, refugee-inflow chronology, participant-label names with build words) remain open for `Open_Gaps_Tracking.md` and are not part of this recheck.
