# alx full-read fix pass: recheck, round 2, part 11 (story records)

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: PASS (0 blocking, 0 non-blocking; 5 round 1 findings fixed, 0 dates to restore, 1 extra change checked)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-alx`, HEAD `310dbeba`. Round 1 saw `ef6f6dd8`; base `6a47f10f`. Set: alx.story.arsinoite-conference, alx.story.john-young-robber, alx.story.origen-demetrius, alx.story.potamiaena.

## Table of round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking), `telling` "storm ... that drove him out of Egypt" | origen-demetrius | yes | anf09 Comm. John VI.1, lines 24727-24731 |
| Finding 2 (non-blocking), "The break came with an ordination" in `text` and `telling` | origen-demetrius | yes, both fields | npnf201 HE VI.8.4-5, lines 33217-33233 |
| Finding 3 (non-blocking), `narrative_tier_justification` "the condemnation" | origen-demetrius | yes | npnf201 HE VI.8.5, lines 33228-33233 |
| Finding 4 (non-blocking), `telling` "sentenced her to die by burning pitch" | potamiaena | yes | npnf201 HE VI.5.3-4, lines 32969-32980 |
| Finding 5 (non-blocking), `modern_contrast` "This world's own record" | arsinoite-conference, origen-demetrius, potamiaena | yes, all three | record wording; claims unchanged |
| Finding 5, same fault applied by fixer | john-young-robber | yes | record wording; claim unchanged |
| Ruling, "around his forty-sixth year" | origen-demetrius | left as ruled (fair) | not a finding |
| Rulings for the lead (`use_note.years`, "About 231", Doc_05 citation) | three records | left for the lead | not re-raised |
| Ruling, Palladius "Maximianus" (optional addition) | potamiaena | not added; optional | not a finding |
| Dates to restore | none listed | n/a | `git diff 6a47f10f 310dbeba` shows no AD year or span removed in the four records |
| Extra: `tellable_as` "greatest teacher" to "renowned teacher" | origen-demetrius | yes, sound | npnf201 HE VI.8.5, lines 33226-33227 |

## Checks

1. Finding 1. The `telling` now reads "Origen wrote later of a storm in Alexandria, and of being brought out of Egypt." Source, anf09 lines 24727-24731: "in spite of the obstacles presented by the storm in Alexandria ... We emerged from the storm, we were brought out of Egypt, that God delivering us who led His people forth from there." The storm is no longer the agent. The `telling` and `text` now say the same thing. Fixed.

2. Finding 2. Both `text` and `telling` now read "The break came into the open with an ordination." HE VI.8.4 (lines 33217-33220) tells of Demetrius writing of the boyhood deed "as most foolish to the bishops throughout the world" before the ordination. HE VI.8.5 (lines 33228-33233) gives the bitter accusation after it. "Into the open" fits that order. The preceding sentence "For years the teacher and the bishop held together" stays consistent, since the earlier letter was strain, not yet the break. Fixed.

3. Finding 3. `narrative_tier_justification` now reads "the departure, the bitter accusation, the disruption". This matches "accused him bitterly" (line 33231) and the spoken fields. Fixed.

4. Finding 4. The `telling` now reads "They say she was sentenced, and burning pitch was poured on her slowly." Source, lines 32969-32970: "Thereupon she received sentence immediately"; lines 32977-32979: "burning pitch being poured little by little, over various parts of her body". The `text` field (line 42) has the same words. Fixed.

5. Finding 5. "This world's own telling" now stands in `modern_contrast` in all four records. Only the one word changed in each; no claim changed.

6. Extra change, origen-demetrius `tellable_as`: "the remembered rupture between the city's renowned teacher and its bishop". Source, HE VI.8.5, npnf201 lines 33226-33227: "Thereupon his fame increased greatly, and his name became renowned everywhere". "Renowned" is Eusebius's own word. The old "greatest" was a ranking no vendored text gives; the new word drops it. Sound.

7. Whole-record reads after the fixes. Each of the four records was read whole. No field now tells a matter two ways. A search of the four files for "greatest", "condemn", "drove" and "record " found none in a spoken field. The word "modern" appears only in `modern_contrast` and in the `formation_confidence` value, neither changed into an emic spoken field this round. `sources` entries in origen-demetrius each carry exactly `source_id`, `locus`, `license`; the other three records' `sources` were not touched.

8. The only file named in the grep outside the set, alx.force.origen-demetrius-conflict, was changed under the part 2 review, not this part. It is not checked here.

## Findings

None.

## What was searched

- Round 1 review file for part 11; brief `REVIEW_FULL_R2_ALX.md`; assignment list `alx_A11.txt`.
- `git diff ef6f6dd8 310dbeba` for the four records; `git diff --name-only ef6f6dd8 310dbeba -- records/alx` filtered to the set.
- "Round 1 review fixes" sections in the four notes files under `records_full_read_2026-12-20/alx/`.
- npnf201 HE VI.5.3-4 (lines 32966-32982) and VI.8.2-6 (lines 33205-33240). anf09 Comm. John VI.1 (lines 24725-24733).
- origen-demetrius read whole at HEAD; grep of all four records for "greatest", "condemn", "drove", "record ", "modern", "sentenced".

## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 59a98735), with one choice noted: in `alx.term.theosis` the reviewer offered two fixes and the second was taken (the `not_for` guard now reads "by nature or in their own right"). Parts 6 and 16 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `alx_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
