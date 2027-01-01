# The choice recorded before the held-out questions were scored

Written 2027-01-01 at 09:31 UTC, after scoring the 48 practice questions and before any held-out passage was judged. The search methods had been run over all 140 questions by the same command, but no held-out result had been looked at.

**Chosen setup.** A model restates the question (one standalone form, five short phrasings, one imagined passage). Each goes to word search and to meaning search. The lists are merged with equal weight. A careful reader then sees the best 25 and orders those that help. Called Q2C in the code.

**Main test.** Share of questions with a direct answer in the first five results: Q2C against ordinary combined search on the person's own words (H1).

**Second tests.**

1. Q2C against the same thing without meaning search (Q4C). This decides whether the meaning index earns its cost.
2. Q2C against the same candidates with no reader (Q2).
3. Existing research records alone (R1).
4. The small local re-ranking model (Q2R), which did harm on the practice questions.

Nothing will be tuned after this point. Whatever the held-out questions show is reported.
