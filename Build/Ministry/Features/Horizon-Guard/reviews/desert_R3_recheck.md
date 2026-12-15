# Horizon guard recheck: desert, round 3

World: desert (Egyptian desert monasticism, c. 320-430). Round: 3 (targeted recheck, final, at the review cap). Reviewer: Opus. Date: 2026-12-14.
Verdict: **PASS**

Input: `git diff -- records/desert/`, the "Round 3" section of `Build/Ministry/Features/Horizon-Guard/sweep/desert.md`, and `desert_R2_recheck.md`. Scope: the five R2 findings only.

Checks run:
- `scan.py desert` printed `desert 0`.
- `gates_world.py desert` against the baseline: horizon 16 to 0, readability 112 to 105, use-note-present 3 to 1, cells-required 5 to 4, reciprocity 1 and status-ready 1 unchanged. Total 138 to 112. No gate is above its baseline. No gate names any of the five fields. The one remaining use-note-present finding (`no-one-seize-the-hand`) was there at baseline.
- Limits: none of the five changes touches `quote.text`, `story.text`, `modern_rendering`, `living_traditions` or `register`. No notes were added and no records deleted.

## R2 findings: status

| R2 # | record id.field | applied word for word | anything new wrong, unsupported or breaching |
|---|---|---|---|
| 1 | desert.story.angel-hands-the-tablet.absent_detail | Yes | No. Survival is now on the visitor's side ("Nothing that has come down to you"). It matches the stance of `pachomius-founding.absent_detail`. Jerome's Latin rule is in-window (c. 404). |
| 2 | desert.core.desert.cautions, item 2 | Yes, after the label "ARRANGED SAYINGS:" | No. "An elder gave a saying to one disciple, for one case" is supported by the record's own `formation_logic` ("An elder gives it for one disciple's case"). "We did not make that arrangement" stays true to the original's later editors without naming the time after the close. The cautions field's readability improved (FK 21.5 to 13.9 since baseline). It still fails overall, but that was true at baseline and comes from the other items. |
| 3 | desert.force.economic-embeddedness-ongoing.description | Yes, whole field | No. The field's readability finding is gone. The documentary and excavated evidence is still carried in `manifestations`, and the gravity record carries the same ground. So the plainer "kept us tied" is not left unsupported. |
| 4 | desert.quote.no-one-seize-the-hand.speaker_or_author | Yes | No. `desert.source.pachomian-corpus` gives Schodde's view: the three parts differ in origin and date, and only Part I reaches "almost to the days of Pachomius himself". So calling Part II "a later part" is supported. It no longer reads as Pachomius's own legislation. |
| 5 | desert.core.desert.thin_topics[2].note | Yes | No. The absence sits on the visitor's side. The note drops "its documentary business survives", but `thinness` still carries the Melitian letter archive, so nothing in-window is lost. |

## Findings

None.

## For the coordinator (outside the five fields, not blocking)

1. `desert.quote.no-one-seize-the-hand` has no `use_note`. This is a baseline gate finding (use-note-present), so it is not new. The R2 recheck noted that no use_note carries this quote's hedge. A use_note matching its Part II sibling `womens-house-across-the-river` would clear the gate and carry the hedge in voice:
   ```yaml
   use_note:
     means: "A later part of the rule handed down under Pachomius's name forbids brothers to talk where they sleep or in the dark, or to take hold of one another."
     not_for:
       - "Pachomius's own legislation, when this part is tradition of uncertain date"
       - "a body the rule despises, when it washes the sick and gives every man a mat"
     years: {from: 320, to: 346}
     status: reviewed
   ```
   This needs the drafter's readability check and the build thread's call on `years`. I copied `years` from the sibling and did not derive it independently.

## Sampled

Only the five fields, as briefed. I also read the R3 hunks in their files, the quote's `divergence_note`, the Part I/II/III ranking in `desert.source.pachomian-corpus`, and `core.desert.formation_logic` to check the new opening of cautions item 2.
