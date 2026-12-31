# gallic: guard-text cleanup (C+), review round 3

- World: gallic
- Round: 3 of 3 (the per-record self-contradiction test from `witt_guard_R2_review.md`, and nothing broader)
- Reviewer: Opus
- Date: 2026-12-15
- Subject: every `use_note.not_for` line in `records/gallic/` that differs from HEAD (`git diff HEAD`), read against its own record's voiced text.
- Verdict: **REVISE** (one finding: seven not_for lines are false about their own record)

## Why this round

gallic passed R2. Since then the compiler (`engine/m2/builders.py` `_record_limits`) puts each record's `not_for` lines under that record's id: "- [[id]] is never a ground for: …". The evidence block does the same ("MUST NOT ASSERT"). The witt R2 review found a new kind of defect under this rendering. Once its pointer was cut, a bare line could say that a record is never a ground for something the record's own text plainly states. This round applies that one test to gallic.

## Method

- **Lines in scope.** 341 `not_for` lines differ from HEAD, in 216 records. In 308 of them, the HEAD line begins with the new line, so they are pointer cuts. This count also takes in cuts that left a trailing qualifier in place. The sweep log counts 289 by the plain "which sits in" pattern.
- **Voiced text.** For each record, I read the fields `engine.m1.gates.horizon_fields` names for its type, plus the evidence riders. These are: a term's plain_meaning and quick_meaning; the dw, gravity and contested body fields; a limit's statement; a story's tellable_as, telling and absent_detail; and a quote's modern_rendering.
- **Mechanical screen.** I scored each line by the share of its content words found in its record's voiced text. 50 lines shared at least a third of their words.
- **Reading.** I then read every one of the 341 lines against its record's voiced text, not only the screened ones. Low word overlap did not rule a line out.
- **The test.** Read as "[[this record]] is never a ground for: <line>", does the line deny something the record asserts in the line's own terms? A line passes when a qualifier carves the claim out and the record does not assert the qualified form. Examples of such qualifiers are "itself", "as such", "in general", "in particular", "verbatim", "as doctrine" and "as every voice's view".

## Finding: seven not_for lines are false about their own record (blocking)

In each case the line has no qualifier, and the record's voiced text states what the line names. If the voice obeyed "MUST NOT ASSERT" for the record, it would have to keep back a sentence of that same record.

| File | Line | What the record's own text says |
|---|---|---|
| `term/gallic.term.angels.md` | the devil's counterfeit angel | plain_meaning: "At Marseilles, chiefly the devil's counterfeit angel of light."; quick_meaning: "At Marseilles, mostly the devil's false angel of light." |
| `term/gallic.term.purity-of-heart.md` | the end, the kingdom | plain_meaning: "the immediate goal of the whole monastic life, as distinct from its end, the kingdom of heaven" |
| `term/gallic.term.goal-and-end.md` | the content of the goal | plain_meaning: "its immediate goal is 'purity of heart, without which no one can gain that end'" |
| `term/gallic.term.cell.md` | the noonday hatred of the cell itself | plain_meaning: "is assailed at noon by the disease that makes him hate the cell itself" ("itself" here belongs to "the cell". It does not qualify the topic.) |
| `term/gallic.term.elder-senior-abbot.md` | the practice of laying each thought bare | plain_meaning: "the senior to whom every thought is laid bare" |
| `term/gallic.term.communion.md` | the public discipline for a fault | plain_meaning: "A monk at fault loses his place at prayer." |
| `story/gallic.story.the-three-lentil-beans.md` | the common property of Martin's monastery | absent_detail: "The north records common property and a ban on buying and selling at Martin's monastery" |

**Fix: delete these seven `use_note.not_for` lines.** Each was a HEAD line of the form "X, which sits in Y", cut to a bare "X". In every case the cleanup already added the redirect to the record's own `retrieval.prefer_instead`, so retrieval routing is unchanged:

- term.angels: "the participant asks for the devil's counterfeit angel (retrieve gallic.term.illusion)"
- term.purity-of-heart: "the participant asks for the end, the kingdom (retrieve gallic.term.goal-and-end)"
- term.goal-and-end: "the participant asks for the content of the goal (retrieve gallic.term.purity-of-heart)"
- term.cell: "the participant asks for the noonday hatred of the cell itself (retrieve gallic.term.accidie)"
- term.elder-senior-abbot: "the participant asks for the practice of laying each thought bare (retrieve gallic.term.disclosure-of-thoughts)"
- term.communion: "the participant asks for the public discipline for a fault (retrieve gallic.term.penance-satisfaction)"
- story.the-three-lentil-beans: "the participant asks for the common property of Martin's monastery (retrieve gallic.term.monastery-coenobium)"

The fix only deletes lines. No `prefer_instead` changes. Rerun `scan.py gallic` and `guard_check.py HEAD gallic`, then rebuild the package.

## Close calls I accept

Each of these lines touches the record's text, but the record does not assert the line as written:

- `gravity.soldier-of-christ` / "the discharge scene itself". The description tells the scene as the idiom's founding instance. "itself" points to the story as its own subject.
- `contested.election-as-capture` / "the story of Tours itself", and `contested.who-holds-antiquity` / "the rule itself". Each claim sums up its matter in order to dispute it.
- `term.grace-as-charism`, `term.apostolic-authority`, `term.merit` / "the saint's power as such", and `term.blessing`, `term.sign-of-the-cross` / "the saint's power in general". Each record describes one form the power takes, not the power as such.
- `term.catholic` / "the three-part test of universality, antiquity and consent as such". The record gives the formula as the word's meaning, not the test as a procedure.
- `term.eight-principal-faults` / "accidie in particular". The record names accidie in the list and does not treat it.
- `term.profession` / "the goal of the undertaking". The record says the profession has its own "goal and end", not what the goal is.
- `term.humility` / "the regulating virtue that grows from it". The record says discretion grows from humility. It does not treat discretion.
- `term.the-devil-demons` / "the devil's false appearances". The record says Martin saw him "in many shapes", not that the shapes deceived.
- `term.disciple-master` / "the mechanism of imitation, seen or read". The record says disciples were formed by watching. It does not give imitation as a mechanism, and it does not mention reading.
- `quote.gallus-on-the-tribunes-for-the-spains` / "the communion Martin yielded to and the angel". The passage only announces that an angel spoke with Martin. It does not narrate the communion or the angel's words.
- `gravity.named-example` / "imitation as a mechanism in itself". The gravity names imitation of a named exemplar as how formation happens. "in itself" points to the mechanism as its own subject.

No other changed line contradicts its own record.

## Verdict

**REVISE.** Seven lines, and the fix only deletes them. This is the third review file on the cleanup. Under the three-round cap, a REVISE at round 3 goes to Mark as an escalation, not to a fourth review round.
