# Record-talk sweep, alx: round 2 recheck
Reviewer: Opus. Date: 2026-12-16. Scope: R1 findings and round-2 edits.
Verdict: PASS

## R1 findings
All six are resolved in the record text on disk, in the R1 wording.
1. `alx.dw.record` `text`: now "some of the greatest teacher's works I can give you only in translations made by men with a stake in the outcome." The world no longer claims it read Origen in Rufinus's and Jerome's Latin. The sentence reads cleanly after "And". Resolved.
2. `alx.contested.origen-positions` `use_note.means`: now "since much of his teaching can be given here only in the Latin of Rufinus and Jerome." "Much of" is narrower than the old "his texts survive through", and it is the more accurate scope, since Contra Celsum and the John commentary are in Greek. Resolved.
3. `alx.limit.material-remains` `statement` and `use_note.means`: now "We cannot show you what we built, buried or carved." and "Our writings describe souls and books more than rooms, and nothing of our meeting places can be shown, so their look cannot be told." No look-back remains ("has come down", "is left", "left little physical trace" are gone). Both speak of what the voice can show in the conversation, not of what was lost, so they do not claim that nothing was ever found. The archaeological detail stays in `why_sources_cannot_answer`. Resolved.
4. `alx.limit.material-remains` `use_note.not_for`: now "as if our writings described them". Resolved.
5. `alx.force.persecution` `description`: now "Our writings tell these events well." The next sentence ("only pieced together") still marks the gap. Resolved.
6. `alx.gravity.learning-community-tension` `description` and `use_note.means`: now "The school side is well told." and "the school side well told". Resolved.

## Round-2 edits: findings
None. The round-2 log lists only the six R1 fixes above and no new-hit edits. The diff of the five touched records agrees with that. None of them uses a word from the "never do" list: no "record", "source", "evidence", "survive", "come down", "reach us", "confirms", "verified" or "proof"; no widening of "what we have"; no modern doubt put in the world's mouth; no "our own writers" for Socrates, Sozomen or Theodoret. The `not_for` swap "papyrus evidence" to "papyri" was made in round 1 and keeps the same scope. Each edited sentence parses, has a clear antecedent and stays under 25 words. None of the five records is named in the V7 fix log (`Build/Ministry/Features/V7-Controlled-Test/Fixes/alx.md`), and no V7 fact, card rating, quote, modern_rendering or grounding changed.

## Lister
`rt_hits.py alx`: TOTAL 0. `python -m engine.m10.cli records alx`: PASS.
