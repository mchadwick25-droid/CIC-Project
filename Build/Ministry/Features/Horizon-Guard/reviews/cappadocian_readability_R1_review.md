# cappadocian: readability pass (regate), review round 1

- World: cappadocian
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the 33 fields listed for cappadocian in the readability pass, `git diff HEAD -- records/cappadocian`, and the "Readability pass (regate)" log in `Build/Ministry/Features/Horizon-Guard/sweep/cappadocian.md`.
- Verdict: **REVISE** (three blocking findings; four optional notes)

## Checks run

1. `python -m engine.m10.cli regate cappadocian --base origin/main` prints `regate cappadocian: PASS`. Its one note (`cappadocian.voice.craft` characteristic_concerns[4]) is a field unchanged from the base.
2. `scan.py cappadocian` prints total 0.
3. Each of the 33 fields was read against its HEAD text.

## Judgment by field

| record id | field | judgment |
|---|---|---|
| cappadocian.contested.agennetos-transmission | claim | Kept. The term agennētos is glossed and kept. |
| cappadocian.contested.settlement-historiography | claim | Kept. "worked" becomes "used". |
| cappadocian.dw.a-stranger-weather | positions[0], [1], [2] | Kept. |
| cappadocian.dw.authority-and-spread | positions[1], [2] | Kept. |
| cappadocian.dw.baptism-and-new-birth | positions[0] | Kept. |
| cappadocian.dw.confession-not-a-vote | positions[0], [1] | Kept. |
| cappadocian.dw.cost-and-the-letters-that-held-us | text, positions[1] | Kept. The friendship, the post, the wilderness death, the mother's grief and letters crossing a closed pass all stay. |
| cappadocian.dw.customs-from-the-apostles | positions[0] | Kept. All four customs stay. |
| cappadocian.dw.holy-spirit-honored | positions[0] | Kept. |
| cappadocian.dw.not-later-formulas | positions[0] | Kept. |
| cappadocian.dw.ordinary-day | positions[0], [1] | Kept. |
| cappadocian.dw.power-and-its-discipline | positions[0], [1], [2] | Kept. "We do not deny that" and "thinly documented" stay. |
| cappadocian.dw.psalms-teach-the-singer | positions[0] | Kept. |
| cappadocian.dw.reading-scripture | text | Kept. |
| cappadocian.dw.stillness-and-the-summons | positions[0] | Kept. "never mastered it ... said so more than once" fits the record's own text (Basil's longing, Gregory's flight and defense). |
| cappadocian.dw.was-jesus-god | positions[2] | Kept. |
| cappadocian.dw.wealth-answerable-to-the-poor | positions[0] | Kept. |
| cappadocian.dw.where-record-thinnest | positions[0], [1], [2] | Kept. "one partial exception" becomes "save one in part". "itself disputed" stays. |
| cappadocian.gravity.triune-confession | description | **Blocking**, see finding 1. See also note 5. |
| cappadocian.core.cappadocian | horizon | Kept. Both endings, every name and place, and the boundary groups stay. See note 4. |
| cappadocian.core.cappadocian | formation_logic | Kept. eusebeia, ousia and hypostasis, and "presumption" as the one named enemy stay. See notes 4 and 6. |
| cappadocian.core.cappadocian | thinness | **Blocking**, see finding 2. |
| cappadocian.core.cappadocian | cautions | **Blocking**, see finding 3. |

## Finding 1 (blocking): `cappadocian.gravity.triune-confession` description

HEAD: "The money-changers' complaint is hostile witness to how far popular doctrinal talk had spread." The pass: "is hostile proof that talk of doctrine had spread far among the people." "Proof" raises the confidence of the claim. One hostile anecdote is witness, not proof. That is a fidelity fault.

Replace `The money-changers' complaint is hostile proof that talk of doctrine had spread far among the people.` with:

> The money-changers' complaint is hostile witness to how far talk of doctrine had spread among the people.

Whole field after the change: FK 7.4, FRE 60.5. That passes.

## Finding 2 (blocking): `cappadocian.core.cappadocian` thinness

HEAD: "of material culture beyond two institutions our writings name (the martyr-shrine panegyris and Caesarea's poorhouse-hospital complex), no securely identified remains of either have come down to you." The pass: "Our writings name two places with material remains. One is the martyr-shrine panegyris. ... No securely identified remains of either have come down to you."

- "Places with material remains" asserts that remains exist, and the very next sentence says none are identified. The field now contradicts itself.
- A panegyris is a festival gathering, not a place.

Replace `Our writings name two places with material remains. One is` with:

> For material culture, our writings name just two things. One is

Whole field after the change: FK 7.1, FRE 60.6. That passes.

## Finding 3 (blocking): `cappadocian.core.cappadocian` cautions

Two guards were loosened when "evidence" and "corroboration" became "proof":
- Caution 5, HEAD: "never cite them as evidence of genuine contact". The pass: "Never cite them as proof of real contact". The new wording allows citing the doubtful letters as *evidence*, short of proof. That weakens the guard.
- Caution 1, HEAD: "Never convert their narrative richness or institutional dominance into independent corroboration". The pass: "into independent proof". The same weakening.

Make both replacements, so the whole field still passes:
- Replace `Never turn their rich narrative or their weight in the church into independent proof.` with `Never treat their rich narrative or their weight in the church as independent witness.`
- Replace `Never cite them as proof of real contact` with `Never cite them as evidence of real contact`

Whole field after both changes: FK 7.6, FRE 60.07. That passes, with a thin margin. If it slips after any other edit, use "Never take their rich story or their weight in the church as a check from outside." for caution 1 (FRE 61.1).

## Optional notes

4. **Quoting style.** `horizon` and `formation_logic` went from single-quoted to plain scalars. The drafter brief said to keep each file's quoting style. The YAML parses and the gates pass, so this is not blocking. Restoring the single quotes (with `''` for apostrophes) is cleaner.
5. `triune-confession`: "Reject his doxology as unauthorized" became "unlawful". The opponents' charge was that the doxology was unwritten and new, not that it broke a law. "As not allowed" or "as having no warrant" is closer.
6. `formation_logic`: "doxology institutionalized" became "doxology made into a way of life". This loses the institutional sense, which the rest of the field relies on (canons, graded penance). "Doxology built into an order of life" keeps it.
7. `horizon`: "Gregory of Nyssa ends about 394. Peter of Sebaste ends about 391." "Ends" is awkward for a person, and it hides that the field means death or last word. "Gregory of Nyssa's last word comes about 394; Peter of Sebaste's about 391." would be clearer. Check its grade if applied.
