# gallic: readability pass (regate), review round 1

- World: gallic
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the 5 fields listed for gallic in the readability pass, `git diff HEAD -- records/gallic`, and the "Readability pass (regate)" log in `Build/Ministry/Features/Horizon-Guard/sweep/gallic.md`.
- Verdict: **REVISE** (one blocking finding)

## Checks run

1. `python -m engine.m10.cli regate gallic --base origin/main` prints `regate gallic: PASS`. Its one note (`gallic.term.the-rule` plain_meaning) is a field unchanged from the base.
2. `scan.py gallic` prints total 0.
3. Each field was read against its HEAD text.

## Judgment by field

| record id | field | judgment |
|---|---|---|
| gallic.contested.election-as-capture | claim | Kept. The trick, the one wish of all the people, the "impious" few bishops with Sulpitius's own words about clothing and hair, the psalm, Honoratus and the quoted "carried off" all stay. |
| gallic.contested.massilian-label | claim | Sentence split only. Both quoted labels stay. |
| gallic.contested.who-holds-antiquity | claim | **Blocking**, see finding 1. |
| gallic.dw.one-person-two-substances | positions[2] | Kept. Sixth hour, atonement, the debt nailed to the cross, and "close to ... but not the same thing" all stay. |
| gallic.gravity.received-not-invented | description | Punctuation only (a semicolon becomes a full stop). |

## Finding 1 (blocking): `gallic.contested.who-holds-antiquity` claim, the flagged case

The HEAD claim quoted Celestine verbatim: "let novelty cease to assail antiquity". The pass changed it to "Celestine said new teaching must stop attacking the old." That is a fault under both Fidelity and Distinctive:

- The record's whole contest is over these words. Its `held_against` says the instrument was "being turned the other way, in the same words". Prosper's report and Vincent's reading of the same letter turn on "novelty" and "antiquity". The paraphrase removes those two words from the very sentence both sides claimed.
- The claim's own next words, "which side was antiquity's", then hang on a word the paraphrase has just dropped.

Restore the quotation. Replacement for the whole field:

> Vincent had a rule. It was "universality, antiquity, consent", set against "profane novelties". It was a neutral tool. Our houses used it, and used it the same way each time. It settled the case for the ancient faith. It did so against every innovator, from Novatian to Nestorius. Celestine wrote, "let novelty cease to assail antiquity." Those words of his made plain which side was antiquity's.

`gates.grade_text`: FK 6.9, FRE 60.0. That passes, with a thin margin. "Wrote" is supported: `gallic.gravity.received-not-invented` treats it as Celestine's letter, as Vincent quotes it. "Made plain" stands for the HEAD text's "confirmed". The quoted words were in the HEAD text, so they add no new horizon exposure. Run regate and `scan.py gallic` after applying.
