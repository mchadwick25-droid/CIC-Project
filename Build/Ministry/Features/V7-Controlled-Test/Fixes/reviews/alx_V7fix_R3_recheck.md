# V7 record-fault fixes, alx: round 3 recheck

Reviewer: Opus. Date: 2026-12-16. Scope: round-2 recheck findings 1-4 and the round-3 changes.

The scope covers findings 1-4 in `alx_V7fix_R2_recheck.md` and the "## Round 3" section of `Build/Ministry/Features/V7-Controlled-Test/Fixes/alx.md`. Finding 5 (the OG-47 tracker entry) is a tracker item for the orchestrator and is not counted here. This is the last round under the cap, so a finding had to be wrong, unsupported or misleading. Record-talk elsewhere in alx belongs to the separate sweep. Line numbers are file lines in `cic/texts/`.

Verdict: PASS

## Round-2 findings

1. **`alx.story.arsinoite-conference` historians_conclude pointer.** Resolved. The pointer now reads "McGiffert's NPNF notes to HE VII.24, npnf201 lines 41225-41262 and 41292-41296". The project-record pointer is gone from this line. The card's claim matches the vendored note: "the result was a decided victory for Dionysius" (npnf201 41253) and "chiliasm still prevailed in some of the outlying districts of Egypt for a number of generations" (41258-41259). Lines 41292-41296 hold Nepos's book and McGiffert's note on it, which fits the pointer. `alx.contested.allegory-from-within` still appears in `relations` and `complicated_by`. Those are cross-references, not support for the claim, so this is correct.

2. **`alx.quote.clement-bee` rating and Hypotyposes sentence.** Resolved. The card now says "Eusebius notes that in another book Clement names Pantaenus as his teacher." This matches HE V.11.2, "In his Hypotyposes he speaks of Pantænus by name as his teacher" (npnf201 28697-28700). McGiffert's note at 28695-28698 says that passage "has not been preserved". The card puts the claim in Eusebius's mouth ("Eusebius notes"), so it does not overstate. "It seems to me" (28700) and "Most likely Pantænus" (anf02 27489) are exact. The rating is now Widely Accepted, which matches `alx.figure.pantaenus` (formation_confidence Widely Accepted). "Clement's words here do not describe a school" is kept. `use_note` and the body ("the identification ... runs through Eusebius") still agree with the card.

3. **Plague year hedge.** Resolved. `alx.story.plague-nursing` `text` and `telling` now read "By about the Easter of 263". The `alx.quote.dionysius-plague` body reads "the plague described in his letter of about 263". Both match McGiffert's "seems to have been written shortly before Easter of the year 263" (npnf201 41029-41030). The years {262, 263} are unchanged and contain the voiced date. The telling's FK 8.4 and FRE 64.5 pass.

4. **`alx.quote.clement-schoolmaster` last sentence.** Resolved. The card now reads "The editor says Clement uses the word 'justified' in a loose way. He says Clement knows no justification apart from Christ's merits." This matches Elucidation VI: "he has no idea of any justification apart from the merits of Christ: but he uses the term loosely" (anf02 31730-31732). The "justified" in question is "those who have been justified by philosophy" (anf02 27871-27874), whose footnote points to Elucidation VI. "He" now plainly refers to the editor, and the subject is justification again. Re-scored with `score_turn` in `engine/m7/turn_readability.py`: FK 5.6, FRE 71.7, no failures. A score below the grade-8 floor is reported, not failed.

## Round-3 changes: findings

None. The five round-3 edits listed in the log are the only changes to these records in this round, and each is covered above. The clement-bee card scores FK 5.6, FRE 76.1, with no failures. No voiced field gained a modern scholar, a later event or archivist record-talk. No quote `text` or `modern_rendering` changed: the diff of the three quote files touches neither field. `python -m engine.m10.cli records alx`: PASS (run by me).

The earlier note on the Doc_02 pointers in `sources.whose_view` stands, for example on clement-bee and clement-schoolmaster. It belongs to the OG-47 tracking item and is not a finding here.

## Quotes re-verified

Each `text` field was checked with `engine.m1.quote_verbatim.verify_quote_text` against the vendored source file. I also read each passage directly.

- `alx.quote.clement-bee`: VERIFIED against anf02 (Stromateis I.1, lines 27491-27495), whitespace only.
- `alx.quote.clement-schoolmaster`: VERIFIED against anf02 (Stromateis I.5, lines 27888-27893), whitespace only.
- `alx.quote.dionysius-plague`: VERIFIED against npnf201 (HE VII.22, lines 41084-41090), whitespace only.
