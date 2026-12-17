# Doorways and card intros brought to the reading limits (2026-12-17)

**Ruling carried out.** The December full-system review, scholarly R3 and participant-experience R10: six of eleven doorways and six of twelve card intros failed the reading limits (grade over 10, or reading ease under 60). Mark chose option B for the intros on 2026-12-17: one opener on all 12 cards, "X speaks for the ...", in place of "X is a representative voice for the ...".

**Where the text is authored.** `records/worlds/<code>.yaml`, fields `doorway_description` and `card.intro`. `python -m engine.m6.cli sync` and `atlas-sync` carry the intros into the census, the chooser and the map copy. The doorways are read from the registry only. Census release 66 (2026-12-17).

## Scores (grade / reading ease, repo scorer `engine.m1.gates`)

| Doorway | Before | After |
|---|---|---|
| cappadocian | 15.5 / 36.6 | 7.9 / 60.9 |
| desert | 8.7 / 56.8 | 6.7 / 63.4 |
| don | 19.4 / 24.4 | 7.4 / 61.1 |
| gallic | 8.6 / 59.4 | 7.6 / 63.5 |
| rzg | 19.8 / 17.7 | 7.7 / 56.0 |
| witt | 9.0 / 53.0 | 7.4 / 60.6 |

Card intros after: alx 5.2 / 75.4, cappadocian 5.5 / 71.1, desert 7.0 / 61.4, don 5.3 / 73.5, gallic 3.4 / 82.9, hal 8.1 / 53.4, ijc 4.7 / 76.6, lpc 4.4 / 76.3, pahc 7.4 / 62.7, rzg 7.6 / 59.2, syr 6.6 / 65.6, witt 7.2 / 61.3.

**Three texts stay under reading ease 60:** the rzg doorway (56.0), the rzg intro (59.2) and the hal intro (53.4). Every wording that scored higher dropped a fact the review had named ("civic", "every", "senatorial fortune", who acts). Grade is under 10 on all of them. Fidelity outranks the score, so they stand.

## Independent review (Opus, did not write the text)

- **Round 1: not a pass.** Six blocking findings, all real: rzg lost "civic" and "every", Bullinger's "pastorate" became "pastor", the actor of the Consistory sentence slipped from Calvin's ministry to "They"; don's "refusal of the emperor's standing" became "refusal to let him judge", against the 313 petition in the records; hal's "senatorial fortune" became "a senator's fortune". Non-blocking: "giving up" for "surrendering", "anyway" before its reason, "best known" for "most remembered". All fixed.
- **Round 2 (targeted recheck): pass.** Each fix checked against the records named in the findings. No new finding.

Not changed: "this world" wording in recorded stories (Mark, 2026-10-20), and the card summaries (hal, rzg and syr still fail them; see the world's Open-Gaps).
