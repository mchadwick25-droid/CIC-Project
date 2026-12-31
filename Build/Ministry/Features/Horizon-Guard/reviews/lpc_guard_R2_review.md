# lpc: guard-text cleanup (C+), review round 2 (targeted recheck)

- World: lpc
- Round: 2 (targeted recheck of the R1 findings only)
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the two R1 findings in `lpc_guard_R1_review.md`, checked against `git diff HEAD -- records/lpc/` (20 files), and the "### Round 1 revisions" list in `sweep/lpc.md`.
- Verdict: **PASS**

## R1 findings against the records as they stand

1. **"The record" / "This record" in 31 voiced claim guards.** I compared each changed line, as the YAML parser reads it, with the replacement text in R1.
   - The five quote lines (a-respite-from-their-torments, an-ever-burning-gehenna, no-repentance-is-too-late, the-life-and-the-death-shall-both-be-without-end, very-many-make-moan-over-the-eternal-punishment) read "The passage says nothing about suicide; ..." word for word.
   - 25 of the 26 witness lines match R1 word for word.
   - One line differs. In lpc.witness.punishment-without-end, R1 gave "... must not sharpen it with torments they do not describe." The record reads "... torments the passages do not describe", which is what the line said at HEAD. The limit is the same, and the wording is clearer than R1's, since "they" could be misread as the speaker. **Accepted as written.**
   - No "the record" or "this record" is left in any lpc `claim_guards` or `not_for` line.
   - No other key in any of the 20 files changed. No body changed. Every guard list has the same length as at HEAD.
   - **Closed.**
2. **The duplicate redirect in lpc.quote.not-to-be-refused-to-any-one-born-of-man.** The added entry is gone. `retrieval.prefer_instead` is now the same as at HEAD, so the older, fuller entry stays. **Closed.**

## The 13 lines `guard_check.py` lists

Each line lost "the record" as its subject. The checker then lists the verb whose form changed with the new plural subject, or which was replaced to fit it. I read each line against HEAD. In every case the limit is kept and nothing is weaker.

| Record | Lost | Change | Limit kept? |
|---|---|---|---|
| baptism-as-new-birth | gives | "The record gives Cyprian's own words" became "The passages we give have Cyprian's own words" | Yes. "must not say our bishops avoided the language of a new birth" is unchanged. |
| baptism-as-new-birth | gives | "gives no account" became "have no account" | Yes. "must not supply one" is unchanged. |
| communion-over-separation | puts | "puts" became "put" | Yes. Same verb, plural form. |
| infants-and-the-sin-of-another | gives | "the record gives what they taught" became "the passages give what they taught" | Yes. Same verb, plural form. The bar on applying either bishop's words to the participant's child is unchanged. |
| peace-for-the-dying-penitent | gives | "gives a rule" became "set a rule" | Yes. "must not say it covers every penitent" is unchanged. |
| peace-for-the-dying-penitent | says | "says ... it does not say" became "say ... they do not say" | Yes. Same verbs, plural form. |
| peace-for-the-dying-penitent | names | "names no council, year or place" became "name ..." | Yes. Same verb, plural form. |
| peace-for-the-dying-penitent | names, says | "names no year ...; it says only" became "name no year ...; they say only" | Yes. Same verbs, plural form. |
| punishment-without-end | says | "The record says nothing about suicide ... join it with lpc.witness.no-one-may-take-his-own-life" became "These passages say nothing about suicide ... join them with the teaching on taking one's own life" | Yes. This is R1's wording. The teaching named is still the one record it named before. |
| remembered-at-the-altar | speaks | "speaks" became "speak" | Yes. Same verb, plural form. |
| the-dying-and-the-pastors-post | gives | "gives Augustine's reason" became "have Augustine's reason" | Yes. "must not say it is a general rule" is unchanged. |
| the-dying-and-the-pastors-post | gives | "gives no rule" became "have no rule" | Yes. "must not supply one" is unchanged. |

**The 13th line, "The passages we give name no year for the letter on certificates; they say only that summer had begun."** The checker lists it for "no guard phrase". The line had none at HEAD either: "The record names no year for the letter on certificates; it says only that summer had begun." The cleanup changed only the subject and the verb forms. The limit is the same as before: the passages give no year, only the season. **The limit is kept. Not a cleanup defect.**

For the coordinator, not this round: this is the one lpc claim guard that states an absence without saying what the speaker must not do. The line before it ("must not supply them") covers the council's clause, not the letter. Adding "the speaker must not supply one" would make it bind like its neighbours. That is a new limit, not a cleanup fix, so it belongs to a later pass if wanted.

The checker also lists a 14th line, the lawsuits claim guard in lpc.quote.many-have-learned-to-offer-the-other-cheek. It is the same as at HEAD, and R1 accepted it. Nothing new.

## The compiler change

Each record's `not_for` lines now compile into a limits section after the ground, under that record's id (`_record_limits` in `engine/m2/builders.py`). They are no longer pooled across the world. `claim_guards` still go to the evidence block's limits section under the record's id (`limit_lines` in `engine/m4/evidence.py`). Every R1 line now sits under the id of the record it was written for. So "The passage", "The passages we give", "These passages" and "This" each point to that one record. The change makes the R1 wording more exact, not less. Nothing in this round depends on the old pooled section.

## Re-run output

`scan.py lpc`:
```
lpc 0 {}
total 0
```

`guard_check.py HEAD lpc`:
```
lpc lpc.witness.baptism-as-new-birth claim_guards: lost ['gives'] | old: The record gives Cyprian's own words on regeneration and being born of water and of the Spirit; the speaker must not say our bishops avoided
lpc lpc.witness.baptism-as-new-birth claim_guards: lost ['gives'] | old: The record gives no account of how the birth was felt or understood; the speaker must not supply one.
lpc lpc.witness.communion-over-separation claim_guards: lost ['puts'] | old: The record puts the deacon's faction in Carthage and the rival bishop in Rome; the speaker must not call the deacon a bishop or place the ri
lpc lpc.witness.infants-and-the-sin-of-another claim_guards: lost ['gives'] | old: If a participant speaks of a child of their own or close to them who died unbaptized, the speaker must not apply either bishop's words to th
lpc lpc.witness.peace-for-the-dying-penitent claim_guards: lost ['gives'] | old: The record gives a rule for the sick who held a martyr's certificate; the speaker must not say it covers every penitent.
lpc lpc.witness.peace-for-the-dying-penitent claim_guards: lost ['says'] | old: The record says the confession could be made before a deacon; it does not say who laid on hands or gave the peace, and the speaker must not
lpc lpc.witness.peace-for-the-dying-penitent claim_guards: lost ['names'] | old: The record names no council, year or place for the council's clause; the speaker must not supply them.
lpc lpc.witness.peace-for-the-dying-penitent claim_guards: lost ['names', 'says'] | old: The record names no year for the letter on certificates; it says only that summer had begun.
lpc lpc.witness.peace-for-the-dying-penitent claim_guards: no guard phrase | The passages we give name no year for the letter on certificates; they say only that summer had begun.
lpc lpc.witness.punishment-without-end claim_guards: lost ['says'] | old: The record says nothing about suicide; the speaker must not join it with lpc.witness.no-one-may-take-his-own-life to say or suggest what bec
lpc lpc.witness.remembered-at-the-altar claim_guards: lost ['speaks'] | old: The record speaks of the baptized dead only; the speaker must not say what the offerings did for anyone unbaptized.
lpc lpc.witness.the-dying-and-the-pastors-post claim_guards: lost ['gives'] | old: The record gives Augustine's reason for ministers to stay in a time of danger; the speaker must not say it is a general rule for every dying
lpc lpc.witness.the-dying-and-the-pastors-post claim_guards: lost ['gives'] | old: The record gives no rule on the length of penance or on who may give the peace; the speaker must not supply one.
lpc lpc.quote.many-have-learned-to-offer-the-other-cheek claim_guards: no guard phrase | It does not take up lawsuits, the coat or the mile; those come in the next sections, 59 to 61.
checked 37 changed guard lines; 14 need a look
```
All 14 are ruled above. None is a defect.

`gates_world.py lpc` gives reciprocity 1, retrieval-negatives-structured 47, readability 8, cells-required 1, voice-perspective 2. These are the same counts as in R1.

## Stale bullets in `sweep/lpc.md` (doc hygiene, not findings)

Under "## Guard text cleanup (C+)":
- "Left alone: the many unflagged "The record does not say ..." openings in lpc.witness.* claim_guards ..." is stale. R1 ruled them a defect, and the Round 1 revisions rewrote all 31. Remove the bullet or mark it as replaced by the Round 1 revisions.
- "2 pointers moved to `prefer_instead` (lpc.quote.before-even-a-deacon, lpc.quote.not-to-be-refused-to-any-one-born-of-man)" is now out of date. The entry added to not-to-be-refused was the R1 duplicate and has been removed. Its pointer is covered by the entry that was already there. Net, one new `prefer_instead` entry was added (before-even-a-deacon).
