# Open questions: syriac-edessa-nisibis

## 1. The plan after its second test

`tally.py` printed, at plan test 2:

```
MARK: plan 2 of 2
seeker hears a list (bar 14)
skeptic match is partly (bar 10)
```

At plan test 1 it printed `PLAN: plan 1 of 2`, `skeptic hears a list (bar 14)`, `skeptic match is partly (bar 10)`. The seats' reports: `seats/plan-seeker.md` and `seats/plan-skeptic.md` (test 2); test 1's are in the branch history.

The choices (`steps/coordinator.md`, Passing):
- A. The author writes the brief from this plan. The seats' lines go to the author as notes, and the brief's one full check (two checkers, six seats) tests it.
- B. One more plan test: `python checks/tally.py work/syriac-edessa-nisibis ruling plan`. The author writes the plan again and two fresh seats hear it.
- C. Stop the brief here.

**Mark's answer (2026-12-06):** "A". The author writes the brief from this plan; the seats' lines go to the author as notes.

## 2. The brief after its full check

`tally.py` printed, at the full check:

```
MARK: brief 1 of 1
Source-Check.md: not_held 18
Source-Check.md: findings 18
Claims-Check.md: findings 7
scholar hears a list (bar 14)
teacher hears a list (bar 14)
teacher hears a brief that talks down (bar 23)
skeptic hears a list (bar 14)
skeptic hears a brief that talks down (bar 23)
```

The reports: `Source-Check.md`, `Claims-Check.md`, `seats/brief-<seat>.md`. The tree overlap check flagged two spellings in part 2: "Guria (the tree has Curia, Urmia)" and "Shmona (the tree has Shemon, Shimon)".

The choices (`steps/coordinator.md`, Passing):
- A. The one mend: every finding goes to the author in the checkers' and seats' own words, then the one recheck (`steps/recheck.md`).
- B. Stop the brief here and count it as the engine's result on this subject.

**Mark's answer (2026-12-06):** "a". The one mend, then the one recheck.

## 3. The brief after its recheck

`tally.py` printed, at the recheck:

```
MARK: recheck 1 of 1
scholar hears a list (bar 14)
Recheck.md: not_held 3
Recheck.md: findings 10
```

The reports: `Recheck.md`, `seats/recheck-scholar.md`, `seats/recheck-teacher.md`, `seats/recheck-skeptic.md`. The teacher and skeptic now hear a story. All three seats heard events told twice (Habib's burning, the sieges and "no wall, no king", 363 with Ammianus) and part 2 going through the founding book paragraph by paragraph; the scholar counts it a list.

The choices (`steps/recheck.md`, The count):
- A. Settle the scholar's list as a real fault: the repeated events and the book-by-book run join the ten open findings, and are fixed in the one outside mend.
- B. Order one more recheck (`tally.py ... ruling recheck`).
- C. Overrule the block; only the ten findings go to the outside mend.

**Mark's answer (2026-12-06):** "a". The AI-skeptic and the outside review follow; the outside mend fixes the repeats with the ten findings.

## 4. Reading grade after the outside mend

`check_brief.py` printed the under-8 alarm on all three parts (grades 6.7, 7.6 and 6.8; ease 78.9, 76.1 and 77.6): "ask whether it talks down". No seat has heard the brief since the outside mend.

**Mark's reading (2026-12-06):** "when i read it it doesn't feel to simple". Bar 23 is not broken; the alarm is closed on his reading.

## 5. After the blind reading

Mark chose Y (the engine's brief) over X (the live text). The outside reading of the comparison (`Blind-Comparison-Review.md`) found the covenant (qyama) missing, congregational singing only half told, and the woven Gospel thin; it asked whether the flood entry of about 201 is disputed. `Research.md` has no covenant row.

The choices:
- A. One ordered fix before recording: a research hand searches the held Library (Aphrahat first) for the covenant, congregational singing and the flood entry, within the subject's dates; the author works in only what is held, never X's words, within about 525 words a part; a fresh checker tests the changes; then the recording.
- B. Record as it stands; the covenant gap goes on the list after the five.
- C. Hold the fix until after the other four subjects.

**Mark's answer (2026-12-06):** "a". Ordered past the ceiling: the tally's spend is recorded for each hand as before.

## 6. A fourth part

`Fix-Check.md` found the ordered fix cut two rows for length (R181 the grazers near Nisibis; R177 Julian's refusal), told nowhere else and homed to the card, against `Length.md` ("Nothing is ever cut for length: if the weighted story does not fit, it gets another part"). The cut was the coordinator's instruction. A tradition's top is three parts.

The choices: A, a fourth part (part 3 the sieges and bishops, nothing cut; part 4 the vowed life, Julian's refusal, 363 and 410); B, three parts with part 3 at about 600 words; C, keep the cuts, homed to a story and the era.

**Mark's answer (2026-12-06):** "a". A fourth part, past the tradition's top of three. The three wording findings in `Fix-Check.md` are mended with it.

## 7. The last three lines

`Fix-Recheck.md` left three findings, each with the checker's settling words (4.2.2, 4.1.2, 4.7.4). Mark chose, line by line, the sentence as it stands or the checker's words.

**Mark's answer (2026-12-06):** "checker, checker, checker". Applied word for word; both scripts run clean. The text is locked.

**Release (2026-12-07).** The notes page failed the live-site commentary check (census ids in "Told elsewhere", research row numbers or engine notes in the handover's prose, British spellings). **Mark's answer (2026-12-07):** "A, release now". The brief, card and tree page are released without the notes page; the notes pages are their own job (`Open-Gaps.md`, "The first notes pages fail the live-site check", 2026-12-07).
