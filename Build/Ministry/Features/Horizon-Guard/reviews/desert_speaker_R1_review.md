# Desert speaker attribution review, round 1

World: desert (Desert Monasticism). Round: 1. Reviewer: Opus. Date: 2026-12-16.
Verdict: **REVISE**

Scope: `speaker_or_author` on desert quote records drawn from Athanasius's Life of Antony, against `cic/texts/npnf204_athanasius-select-works-letters.xml`. Input: `git diff -- records/desert` (two records changed: `desert.quote.he-healed-by-the-name`, `desert.quote.antony-nicene-formula`).

Checks run:
- Each record's `text` was compared in code against the vendored file, inside its cited line range, after removing endnotes and tags and normalising curly quotes and whitespace. Every segment of all 13 records was found in its range. Two segments did not match at first only because of the source's own space where an endnote sits ("acres ,", "daily ."); read by eye, both match.
- Each locus was read by eye with its context, to judge whether the quoted words are narration, indirect report, or speech Athanasius puts in Antony's mouth.
- `PYTHONPATH=. python3 -m engine.m10.cli records desert`: `records desert: PASS`, exit 0.
- `grep` across `records/` and `Build/worlds/` for other records and indexes that cite the two changed records.

## Findings

| # | record id.field | severity | what is wrong | the fix |
|---|---|---|---|---|
| S1 | desert.quote.he-healed-by-the-name.confidence.divergence_note | substantial | The note still calls §84 "reported speech". Lines 33320-33323 are Athanasius's own narration ("Antony, at any rate, healed not by commanding..."), which follows "Such are the words of Antony" at §83. The new speaker, the locus, the `means`, the `not_for` and the body all say it is narration, so this note now contradicts them. The four other "Athanasius, Life of Antony" records use the same Contested basis but call it "reported narrative". | divergence_note: "Contested for incident-level attribution, the standing bound on this Vita: the narrator's own statement inside a bishop-author's constructed exemplar, written for his own purposes. The wording is verbatim from the vendored file." |
| S2 | desert.limit.doubt-and-doctrine.why_sources_cannot_answer (not in the diff) | substantial | This field calls the §69 formula "a positive doctrinal statement in Antony's own reported words". Lines 32931-32936 are indirect speech ("he taught the people that the Son of God was not a created being..."). The changed record now says so in its speaker, and its `not_for` rules out "the formula as Antony's own verbatim words". This limit record still says the opposite. | Replace "The one place this corpus does have a positive doctrinal statement in Antony's own reported words (desert.quote.antony-nicene-formula, SS69) answers only whether..." with "The one place this corpus does have a positive doctrinal statement credited to Antony (desert.quote.antony-nicene-formula, SS69, Athanasius's indirect report of his teaching) answers only whether..." |
| M1 | Build/worlds/desert/build/STEP4-INDEX.md, line 31 | minor | The index table still gives `desert.figure.antony` as the speaker of `desert.quote.antony-nicene-formula`. The record no longer says that. Line 43 of the same index shows that this table is corrected in place when a speaker changes (the arians-serpents fix). | Speaker cell: "Athanasius, Life of Antony, reporting Antony's teaching". |
| M2 | Build/worlds/desert/Open_Gaps_Tracking.md, OG-38 (live-reply claim check, 2026-10-23), follow-up on Life of Antony register and speaker | minor | That entry lists the speaker of these two records as an open item. This change resolves the speaker half, but nothing records it. The register half (`emic` for Athanasius) is still the open methodology question. | Append a new entry, not an in-place edit. It should say that the speaker half of the 2026-10-23 live-reply follow-up was resolved 2026-12-16 for he-healed-by-the-name and antony-nicene-formula, cite this review, and say the register question stays open. |

Not findings:
- In `desert.quote.he-healed-by-the-name`, the `modern_lens_note` is about attribution, not modern-reader risk. It is accurate and now agrees with the new speaker. Moving it would be tidier but is not required.
- The `desert.dw.councils` divergence_note ("Widely Accepted for Antony's own attested refusal ... and his summoned public teaching") does not claim these are Antony's words. Whether "Widely Accepted" fits material the quote records rate Contested is a confidence question, outside this review.

## Per-record verdicts

### Changed records

| record | locus read | quoted words are | speaker now | text verbatim | other fields | verdict |
|---|---|---|---|---|---|---|
| desert.quote.he-healed-by-the-name | §84, lines 33320-33323, read with §83 | Athanasius's narration. §83 closes Antony's speech with "Such are the words of Antony"; §84 is the narrator's gloss. | "Athanasius, Life of Antony": correct | yes | locus, modern_lens_note, means, not_for ("Antony's own words") and body all agree. divergence_note says "reported speech" (S1). | REVISE (S1) |
| desert.quote.antony-nicene-formula | §69, lines 32931-32936, read with the whole section | Indirect report ("he taught the people that..."). The section turns into direct second-person speech only after the excerpt ("Wherefore have no fellowship..."). | "Athanasius, Life of Antony, reporting Antony's teaching": correct | yes (straight quotes for the edition's curly ones, a known typographic item) | divergence_note ("reported teaching within Athanasius's own narrative"), locus, means ("Athanasius reports Antony teaching"), not_for and body all agree. modern_lens_note is neutral. | PASS (record); see S2 for the limit record that cites it |

### Records already on "Athanasius, Life of Antony"

| record | locus | quoted words are | verdict |
|---|---|---|---|
| desert.quote.three-hundred-acres-to-the-villagers | §2, lines 31246-31255 | Third-person narration | PASS: consistent |
| desert.quote.an-old-man-in-the-next-village | §3, lines 31274-31281 | Third-person narration | PASS: consistent |
| desert.quote.he-longed-to-suffer-martyrdom | §46, lines 32370-32386 | Third-person narration, including the narrator's "as I said before". The excerpt leaves out Antony's own "Let us go too". | PASS: consistent |
| desert.quote.never-held-communion-with-the-schismatics | §68, lines 32908-32914 | Third-person narration | PASS: consistent |

All four use the plain string "Athanasius, Life of Antony" and the same divergence_note basis ("reported narrative inside a bishop-author's own constructed exemplar"). The new he-healed speaker matches them. The nicene-formula speaker adds ", reporting Antony's teaching", which fits indirect report and matches the fleet pattern ("Palladius, reporting ...", "John Cassian, reporting ..."). The related `desert.quote.antony-arians-serpents` ("Athanasius, narrating Antony's own action") is consistent too.

### Records still on desert.figure.antony

| record | locus | quoted words are | verdict |
|---|---|---|---|
| desert.quote.antony-dying-daily | §19, lines 31709-31720 | Direct speech: Antony's address to the monks, opened by the quotation mark at ‘Wherefore, children, let us hold fast...’, first-person plural | PASS |
| desert.quote.antony-not-worsted | §9, lines 31499-31505 | Direct speech: "he said, ‘If there had been any power in you...’" and "again with boldness he said, ‘If you are able...’", in quotation | PASS |
| desert.quote.the-coming-of-christ-made-thee-weak | §41, lines 32256-32259 | Direct speech: Antony's first-person account to the monks ("Then I marvelled... and said to him: “Thou who art ever a liar...”") | PASS |
| desert.quote.the-word-took-a-human-body | §74, lines 33023-33026 | Direct speech: "said, through an interpreter... ‘Which is more beautiful...? ... Next, which is better...’" | PASS |
| desert.quote.the-deeds-of-christ-prove-him | §75, lines 33068-33076 | Direct speech: it carries on Antony's §74 speech to the philosophers in the first and second person ("To me you seem..."). The paragraph has no opening quotation mark of its own, but the speaker does not change. | PASS |
| desert.quote.when-the-cross-of-christ-arose | §79, lines 33134-33145 | Direct speech: "‘Tell us therefore where your oracles are now?..." | PASS |
| desert.quote.christ-worketh-them-not-we | §80, lines 33169-33171 | Direct speech: "But Antony said, ‘Why marvel ye at this?...’" | PASS |

All seven are speeches Athanasius puts in Antony's mouth, in quotation or in Antony's first-person account. Under standing practice they keep `desert.figure.antony`. Each carries Contested, and each `not_for` already rules out reading the words as a transcript of Antony.

## Engine check

`PYTHONPATH=. python3 -m engine.m10.cli records desert` → `records desert: PASS` (exit 0). The gate does not read divergence_note wording or the limit record's prose, so S1 and S2 do not show in it.

## Verdict

**REVISE.** Both speaker changes are right, and both texts are still verbatim. Two fields still describe the wrong kind of speech: S1 (he-healed divergence_note) and S2 (the doubt-and-doctrine limit record). Apply the replacement text given for each. M1 and M2 are bookkeeping. A round-2 recheck should cover only S1, S2, M1 and M2.
