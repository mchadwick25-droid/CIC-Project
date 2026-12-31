# cappadocian: guard-text cleanup (C+), review round 2 (targeted recheck)

- World: cappadocian
- Round: 2 (targeted recheck of the R1 findings only)
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the seven R1 findings in `cappadocian_guard_R1_review.md`, checked against `git diff HEAD` on the named records, and the "### Round 1 revisions" list in `sweep/cappadocian.md`.
- Verdict: **PASS**

## R1 findings against the records as they stand

1. **dw.psalms-teach-the-singer.** The line now reads "any account of how this world felt about violence in scripture, which we do not give here". This is the reviewer's wording. The limit is the same. The false claim of absence is gone: the line now says what this text does, not what the corpus holds. **Closed.**
2. **quote.basil-on-antiphonal-psalmody.** The line now reads "any view of violence in scripture, which this letter never touches". This is the reviewer's wording. It makes a claim only about this letter. **Closed.**
3. **quote.basil-on-his-retreat.** The line now reads "a method for quieting an anxious mind, which neither this letter nor our teaching on stillness supplies". This is the reviewer's wording. The claim is scoped to the world's own teaching, and it is true: dw.stillness-and-the-summons says its practice was "not a method for silencing the head completely", and its own `not_for` bars the same thing. **Closed.**
4. **quote.basil-against-delaying-baptism, line 1.** The line now reads "the whole text of the homily as checked by us, when the volume we quote from gives only an editor's excerpt". This is the reviewer's wording. It is true: the record's own note says the passage survives in npnf208 only as the NPNF editor's quotation, with no standalone division. The limit is the same. **Closed.**
5. **quote.basil-against-delaying-baptism, line 2.** The line now reads "a claim that this world baptized infants or did not, a question we cannot settle". This is the reviewer's wording, in the world's own hedge. It no longer denies that Oration 40.28 exists. **Closed.**
6. **dw.holy-spirit-honored.** The line now reads "when the opening of On the Holy Spirit records only its occasion". This is the reviewer's wording. It is true: quote.basil-on-the-doxology-challenge cites "On the Holy Spirit, ch. 1, sec. 3" in npnf208. **Closed.**
7. **"We do not hold" lines and the log count.** All five lines now use the reviewer's "we have not checked" wording: quote.basil-against-eunomius-ant ("which we have not checked and which is not this letter"), term.anastasis and term.martys-martyrion ("since we have not checked their wording"), term.phthonos ("since we have not checked its wording") and term.pleonexia ("since we have not checked their wording"). Each limit is the same. The claim is true: no cappadocian quote record is verified against the PG29 or PG31 text of these works, and cappadocian.source.basil-against-eunomius still calls the treatise text unverified. The log now reads 128, and the diff adds 128 `prefer_instead` entries. **Closed.**

No fix adds a new claim that something is absent or held. The fixes for findings 1 to 5 remove such claims.

The stale "unacquired" wording in the unvoiced `divergence_note` fields, which R1 marked as out of scope, has not changed. It still needs its entry in cappadocian's `Open_Gaps_Tracking.md`, as R1 said. This does not affect the verdict.

## Fleet observation: the "(retrieve <id>)" form

This is settled in the engine. `engine/m4/evidence.py` `prefer_instead_condition` strips any "retrieve ..." pointer and any record id before the condition words are matched. I ran it on all 149 cappadocian `prefer_instead` entries. None of the conditions it returns contains "retrieve" or a record id, and none is empty. The tests in `engine/m4/tests/test_evidence.py` pass (126 passed).

## Re-run output

`scan.py cappadocian`:
```
cappadocian 0 {}
total 0
```

`guard_check.py HEAD cappadocian`:
```
cappadocian cappadocian.dw.not-later-formulas not_for: lost ['guards'] | old: theosis as becoming God by nature, a misreading cappadocian.quote.gregory-nyssa-on-becoming-god guards against
cappadocian cappadocian.dw.wealth-answerable-to-the-poor not_for: lost ['verified', "world's"] | old: quoted wording from the famine homilies, which this world's registry has not verified
cappadocian cappadocian.dw.wealth-answerable-to-the-poor not_for: lost ['treats'] | old: the refused remarriage as typical, when cappadocian.dw.macrina-and-its-cost treats it as one woman's resolve
cappadocian cappadocian.gravity.contested-church not_for: lost ['set'] | old: the Homoian establishment's own account, which survives only through opponents as set out in cappadocian.contested.homoian-nicene-reversal
cappadocian cappadocian.quote.basil-against-delaying-baptism not_for: lost ['survives'] | old: the whole text of the homily as checked here, when only an editor's excerpt survives in the vendored volume
cappadocian cappadocian.quote.basil-against-delaying-baptism not_for: lost ['says'] | old: a claim that this world baptized infants or did not, a question cappadocian.dw.baptism-and-new-birth says the record cannot settle
cappadocian cappadocian.quote.basil-on-antiphonal-psalmody not_for: lost ['lacks', 'says'] | old: any view of violence in scripture, which this letter never touches and which cappadocian.dw.psalms-teach-the-singer says the record lacks
cappadocian cappadocian.quote.basil-on-common-life not_for: lost ['ocr'] | old: an exact character match to the vendored scan, when the text corrects an OCR misreading
checked 165 changed guard lines; 8 need a look
```
The eight listed lines are R1's nine minus dw.psalms-teach-the-singer. Each was either accepted in R1 (not-later-formulas, both wealth-answerable-to-the-poor lines, contested-church, basil-on-common-life) or fixed by R1's own wording (the two basil-against-delaying-baptism lines and basil-on-antiphonal-psalmody). The lost words are pointer or reason words that R1 already judged. None of them is a limit.
