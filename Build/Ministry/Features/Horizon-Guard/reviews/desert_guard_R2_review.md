# desert: guard-text cleanup (C+), review round 2 (mechanical check)

- World: desert
- Round: 2 (mechanical check of the one R1 finding)
- Reviewer: Opus
- Date: 2026-12-15
- Subject: R1 finding 1 in `desert_guard_R1_review.md`, checked against `git diff HEAD -- records/desert/`, and the "### Round 1 revisions" list in `sweep/desert.md`.
- Verdict: **PASS**

## R1 finding against the records as they stand

1. **Trailing spaces inside three quoted guard lines.** Each line now ends inside its closing quote with no space. As the YAML parser reads them:
   - desert.dw.god, `not_for[2]`: `the desert's only answer, beside the Macarian current`
   - desert.story.angel-hands-the-tablet, `not_for[2]`: `Merging it with Palladius's brass-tablet account`
   - desert.story.pachomius-founding, `not_for[3]`: `Merging it with the iron-tablet account`

   These are the R1 replacement texts, word for word. No `not_for` line in any of the 22 changed desert records now has a leading or trailing space. The words are the same, so each limit is the same. **Closed.**

## The compiler change

Each record's `not_for` lines now compile into a limits section after the ground, under that record's id (`_record_limits` in `engine/m2/builders.py`). They are no longer pooled across the world. Every desert line R1 accepted names its passage or scene by content, so it still reads correctly under its own record's id. The three lines above read as "[[id]] is never a ground for: ...; Merging it with the iron-tablet account", which binds them to the one record they were written for. Nothing in R1's rulings depended on the old pooled section.

## Re-run output

`scan.py desert`:
```
desert 0 {}
total 0
```

`guard_check.py HEAD desert`:
```
checked 22 changed guard lines; 0 need a look
```

`gates_world.py desert` gives reciprocity 1, readability 105, status-ready 1, use-note-present 1, cells-required 4. These are the same counts as in R1.

## Notes (not findings)

- The Round 1 revisions list in `sweep/desert.md` matches the records. No stale bullet was found.
