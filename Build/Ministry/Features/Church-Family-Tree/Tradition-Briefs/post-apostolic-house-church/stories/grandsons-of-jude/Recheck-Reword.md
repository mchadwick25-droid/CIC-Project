sentences: 3
not_held: 0
findings: 0
bars: none

# Recheck: the reworded source line

Scope: the one sentence changed in the reword (part 1, paragraph 2, sentence 1), read with the sentence on either side. Tested against bar 1 to 9, 15, 18, 22 and 25, and against bar 4, 6 and 17 as `steps/claims-check.md` reads them. A comparison with `HEAD` shows this is the only sentence changed. The two other differences from `checked/grandsons-of-jude.brief.txt` (P3 S1 "asked the grandsons", P6 S1 "passed no sentence") are already in `HEAD`, listed in `Evidence.md` under Changed in the mend as listen fixes, and were not retested here.

| Sentence | Held | Bar | File and lines | Finding |
|---|---|---|---|---|
| P1 S2 (before, unchanged): "They belonged to the family of Jesus, for Jude is said to have been the Lord's brother." | held | — | R1: `npnf201_eusebius-church-history-life-of-constantine.xml` 16867-16869 | none. The qualifier "is said to have been" is kept (Do not say, "Jude, the brother of Jesus"). |
| P2 S1 (reworded): "Hegesippus, a Christian writing about eighty years later, is our only source, and his account reaches us through Eusebius of Caesarea, who quotes it and retells it." | held | — | S1; Dates, "Hegesippus writes"; R7, R10: `npnf201…xml` 16919-16922, 16937-16940; R11: 19378-19394; Routh `apologists-fragmentary_reliquiae-sacrae-vol1-lat-grc_routh1846.txt` 11898-11908, 12002-12009 | none. See the claims below. |
| P3 S1 (after, listen fix already in `HEAD`): "Domitian, who was persecuting the church, asked the grandsons whether they were descended from David, and they admitted that they were." | held | — | R4: 16896-16897; R9: 16932-16935 | none. Read here only for how it joins the reworded line. |

## The reworded sentence, claim by claim

1. **"our only source"** is held. Research.md's account of the lopsided record says "Everything about the two men comes from Hegesippus", and under Not held lists "any source nearer the event than Hegesippus". Two other tellings exist. Eusebius's "ancient tradition" of heretic accusers (R13) is not told in the brief. Michael the Syrian (R25) names Hegesippus himself as his teller. So neither is a second source for the story as told.
2. **"about eighty years later"** is held. It is the wording the Dates table allows ("a Christian writer about eighty years later", worked out from Eleutherus's accession in the 170s). No bar 4 finding.
3. **"his account reaches us through Eusebius of Caesarea"** is held, and it stays within the Do not say list. That list bars "his books are lost apart from what Eusebius copied" and "only Eusebius keeps Hegesippus". "His account" is scoped to this story, as the right wording there asks. Changing "his words" to "his account" also mends a false-belief risk in the old line (bar 22): not all of the passage is in his words.
4. **"who quotes it and retells it"** is held, and the old source shows it. The words are not only a modern editor's reading (no bar 3 finding):
   - **Quotes:** at III.32.6 Eusebius writes "He writes as follows:" before the "took the lead of every church" passage (`npnf201…xml` 19378-19380; Greek in Routh 12004-12008). III.20.1-4 also opens in quotation marks (16867).
   - **Retells:** III.20.5-8 closes with Eusebius's own "These things are related by Hegesippus" (16939-16940). The Greek of the hands passage uses the infinitive of indirect speech, ἐπιδεικνύναι (Routh 11905).
   - McGiffert's note (16915-16917) agrees, but it is not needed. Naming Eusebius for what he did with the text is what bar 5 allows.
5. **Both quotes are covered.** The hands quote (paragraph 4, R7) comes from the retelling (III.20.5). The "led every church" quote (paragraph 7, R11) comes from the quotation (III.32.6). "Quotes it and retells it" names both kinds, so a listener no longer hears the hands passage as Hegesippus's own words. The line does not say which quote is which. Under Mark's ruling of 2026-12-11, that is left to the Quotes table and the card.
6. **No credit verb.** The `CREDIT` pattern in `checks/check_brief.py` (line 66) covers claims, charged, adds, reports, "puts it", "tells it", "in his telling" and "by his account". "Quotes" and "retells" are not in it. "tells it" does not match inside "retells it", because there is no word boundary before "tells". The verbs say what Eusebius did with the text, not whose word a claim is. Bar 6 and M26 are kept.
7. **Bar 17.** This is the one sentence that says the brief rests on one witness, early, inside a sentence about that witness, which `standard/witness-aloud.md` allows. It is not a stock how-we-know sentence. No tell is listed or found.

## Notes (not blocking)

- The sentence is 27 words, past 25. It was counted by hand, because this recheck used only read and search commands and did not run `check_brief.py`. It carries one chain in order: the writer, then how his account reaches us, then the two things Eusebius does with it. A listener can follow it on one hearing, so it is not a bar 20 recast.
- "who" clauses now open back to back: "Eusebius of Caesarea, who quotes it" and then "Domitian, who was persecuting". This is a matter of preference, not a bar.

## Disputed

Only the dispute that touches this sentence was ruled on. The others were out of scope for this recheck.

- **"Whose words the hands quote is" (bar 6): falls.** The reworded line says aloud that Eusebius both quotes and retells. The hands passage is therefore no longer heard as Hegesippus's own words, and there is no credit in the telling.

## Rows the mend took out

None. The reword adds a clause and removes no row.
