# Record-talk sweep, rzg: review ordered under the cap ruling
Reviewer: Opus. Date: 2026-12-16. Scope: the two guard lines named in the Cap ruling entry.
Verdict: PASS

## Findings
None.

## Checked and sound
1. **Source.** Myconius, 'Original Life of Zwingli' XII (cic/texts/zwingli_latin-works-correspondence-vol1_jackson1912.txt, lines 1584-1593). Myconius stayed in Zurich ("We passed the day [in Zurich]"). At night he "heard the news", and the words come under "It was reported that ...". No teller is named, and nobody is said to have heard Zwingli speak. So the world holds the words only as unattributed report. Neither Myconius nor any named hearer stands behind them.

2. **Full scope (check 1).** `rzg.quote.zwinglis-last-words` now reads "a claim that we hold these words from someone who heard them spoken". `rzg.witness.not-a-death-he-sought` reads "a claim that we hold his last words from someone who heard them spoken". "Someone" covers Myconius, the unnamed tellers and any bystander. A line such as "the men beside him heard him say it" falls under the guard: the words reach us only through Myconius's report, so naming a hearer puts a hearer into our chain. That is the round-3 gap, and it is closed. The guard blocks every claim that our words go back to a first-hand hearer. That is the same limit the old "independently witnessed direct speech" guard set.

3. **Neither narrower nor wider (check 2).** It is no narrower, because it is no longer tied to Myconius alone. It is no wider either. The voice may still say that Myconius reported the words, that others reported them to him, and that he was in Zurich that day. All three are true to the source, and none claims a hearer. The guard leaves the quotation usable as reported speech. That matches the quote record's `formation_confidence: Documented` for what Myconius reports.

4. **No record-talk (check 3).** `rt_hits.py rzg` filtered on `zwinglis-last-words|not-a-death` returns no lines (grep exit 1). The broader `zwingli|not-a-death` filter returns one line. That line is `rzg.force.transmission-author-gravity-genre-asymmetries`, which only names Zwingli in its text and is not in scope. The guard's words ("we hold", "heard", "spoken") are the world's own first-person form. They contain no archivist terms such as "record", "source", "evidence", "attested" or "witnessed".

5. **Plain and consistent (check 4).** Each guard is one clause of 14 to 15 words in active voice. It agrees with:
   - the witness `text`: "Myconius was in Zurich that day, so we hold the words as reported, not as heard". The guard says the same thing, at the same strength.
   - the witness `positions` ("His own last reported words") and `means` ("the last words Myconius reported").
   - the quote `means` ("Myconius reports ...") and `modern_lens_note` ("reported speech, preserved by a close friend not present ... not an independently witnessed direct quotation").
   The `modern_lens_note` still uses the etic term "independently witnessed". It is outside this scope, as round 3 recorded. It does not conflict with the guard.

Observation, not a finding: `rt_hits.py rzg` now reports TOTAL 13, but round 3 recorded TOTAL 0. None of the 13 hits is on these two records. The count lies outside this review's scope, and the build thread should account for it before the pull request.
