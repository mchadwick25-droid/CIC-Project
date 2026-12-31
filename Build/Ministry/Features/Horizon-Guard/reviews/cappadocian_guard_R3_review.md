# cappadocian: guard-text cleanup (C+), review round 3

- World: cappadocian
- Round: 3 of 3 (the per-record self-contradiction test from `witt_guard_R2_review.md`, and nothing broader)
- Reviewer: Opus
- Date: 2026-12-15
- Subject: every `use_note.not_for` line in `records/cappadocian/` that differs from HEAD (`git diff HEAD`), read against its own record's voiced text.
- Verdict: **REVISE** (one finding: eleven not_for lines are false about their own record)

## Why this round

cappadocian passed R2. Since then the compiler (`engine/m2/builders.py` `_record_limits`) puts each record's `not_for` lines under that record's id: "- [[id]] is never a ground for: …". The evidence block does the same ("MUST NOT ASSERT"). The witt R2 review found a new kind of defect under this rendering. Once its pointer was cut, a bare line could say that a record is never a ground for something the record's own text plainly states. This round applies that one test to cappadocian.

## Method

- **Lines in scope.** 165 `not_for` lines differ from HEAD, in 120 records. In 130 of them, the HEAD line begins with the new line, so they are plain cuts of the pointer.
- **Voiced text.** For each record, I read the fields `engine.m1.gates.horizon_fields` names for its type, plus the evidence riders. These are: a term's plain_meaning and quick_meaning; the dw, gravity and contested body fields; a limit's statement; a story's tellable_as, telling and absent_detail; and a quote's modern_rendering.
- **Mechanical screen.** I scored each line by the share of its content words found in its record's voiced text. 29 lines shared at least a third of their words, and 55 shared at least a fifth.
- **Reading.** I then read every one of the 165 lines against its record's voiced text, not only the screened ones. Low word overlap did not rule a line out.
- **The test.** Read as "[[this record]] is never a ground for: <line>", does the line deny something the record asserts in the line's own terms? A line passes when a qualifier carves the claim out and the record does not assert the qualified form. Examples of such qualifiers are "itself", "in full", "as such", "as Macrina's own words", "as every community's practice" and "verbatim".

## Finding: eleven not_for lines are false about their own record (blocking)

In each case the line has no qualifier, and the record's voiced text states what the line names. If the voice obeyed "MUST NOT ASSERT" for the record, it would have to keep back a sentence of that same record.

| File | Line | What the record's own text says |
|---|---|---|
| `doctrinal_witness/cappadocian.dw.macrina-and-its-cost.md` | her reasoning about the dead betrothed | text: "she declared the bond binding still, reasoning that if the resurrection is real, he was not lost but only away" |
| `doctrinal_witness/cappadocian.dw.unwritten-carries-too.md` | the catalog of facing east and standing at prayer | text: "Facing east at prayer, standing rather than kneeling on the Lord's own day, the threefold plunge into the water at baptism … none of it was written down" |
| `term/cappadocian.term.hesychia.md` | the teaching on stillness and the summons | plain_meaning: "the same men were pulled, again and again, from that quiet into ordination and public office"; quick_meaning: "Stillness … always pulled against the call to serve" |
| `gravity/cappadocian.gravity.hesychia-summons.md` | the teaching on stillness and the summons | description: "This is the pull between stillness and office" (the whole record is this teaching) |
| `honest_limit/cappadocian.limit.whose-voice-we-lack.md` | the dispute over whether the three teachers agreed | statement: "The letter most often used to show that our three teachers agreed about God may not be by the man whose name it carries … If so, that agreement may be one man's work." |
| `term/cappadocian.term.diastema.md` | the incomprehensibility of God's being | plain_meaning: "For him this gap was why no mind can fully grasp God" |
| `term/cappadocian.term.epinoia-energeia.md` | the claim that God's being exceeds every mind | plain_meaning: "not from grasping what God secretly is … None of them captures him completely"; quick_meaning: "how the unknowable God is still truly known" |
| `term/cappadocian.term.philoptochia.md` | the poorhouse complex | plain_meaning: "Outside one city, it became a permanent guest-house, infirmary, and leper-house." |
| `quote/cappadocian.quote.what-is-the-written-source.md` | the baptize-believe-glorify sequence argument | modern_rendering: "as we are baptized, so, bound to believe, we confess in the same terms as our baptism … the right to be as consistent in giving glory as in confessing our faith" |
| `gravity/cappadocian.gravity.paideia-converted.md` | the inner impatience with dialectic | description: "Impatience with argument came from inside: the simplicity of fishermen." |
| `gravity/cappadocian.gravity.ascetic-reordering.md` | the bishop's public patronage | description: "In the bishop's see, it showed as his patronage and rule." |

**Fix: delete these eleven `use_note.not_for` lines.** Each was a HEAD line of the form "X, which sits in Y", cut to a bare "X". In every case the cleanup already added the redirect to the record's own `retrieval.prefer_instead`, so retrieval routing is unchanged:

- dw.macrina-and-its-cost: "… retrieve cappadocian.quote.macrina-refuses-remarriage instead"
- dw.unwritten-carries-too: "… retrieve cappadocian.quote.we-look-to-the-east instead"
- term.hesychia and gravity.hesychia-summons: "… retrieve cappadocian.dw.stillness-and-the-summons instead"
- limit.whose-voice-we-lack: "… retrieve cappadocian.contested.settlement-historiography instead"
- term.diastema and term.epinoia-energeia: "… retrieve cappadocian.term.akatalepsia instead"
- term.philoptochia: "… retrieve cappadocian.term.basileias instead"
- quote.what-is-the-written-source: "… retrieve cappadocian.quote.baptize-believe-glorify-in-sequence instead"
- gravity.paideia-converted: "… retrieve cappadocian.gravity.athens-fishermen instead"
- gravity.ascetic-reordering: "… retrieve cappadocian.gravity.bishop-patron instead"

The fix only deletes lines. No `prefer_instead` changes, so `rv/sim.py` should not move. Rerun `scan.py cappadocian` and `guard_check.py HEAD cappadocian`, then rebuild the package.

## Close calls I accept

Each of these lines touches the record's text, but the record does not assert the line as written:

- `term.diastema` / "the endless growth itself". The record gives endless growth as one consequence of the gap. "itself" points to the teaching as its own subject, which `term.epektasis` grounds.
- `term.doxologia` / "the story of the challenge itself". The record sums up the challenge to make a point about worship. "itself" points to the story.
- `gravity.paideia-converted` / "Julian's edict itself", and `gravity.renunciation-order` / "the ordering answer itself". Both records name the matter as a pressure or a pole. Neither tells it.
- `term.agennetos` / "God's unknowability as taught". The record says the teaching took its sharpest form against Eunomius. It does not teach the content.
- `term.apatheia` / "grief and consolation" and `term.anastasis` / "the culture of grief and consolation". Both name tears or grief in passing. Neither treats consolation.
- `limit.whose-voice-we-lack` / "the dispute over how fairly Eunomius is represented". The record says foes survive inside "our own case against them", but it does not name Eunomius or the dispute.
- `limit.no-stones-to-show` / "the poorhouse's staffing and purpose". The record says only that letters describe it "staffed and paid for".
- `quote.basil-on-eustathius-rupture` / "the treatise argument that the Spirit is ranked with the Father". The letter confesses the ranking. The line limits the treatise's argument, and this letter is not the treatise.
- `story.athens-friendship` / "the argument for taking only the honey from pagan letters". The bee image is Gregory's, used for Basil's schooling. The argument does not appear.
- `term.psalmodia` / "the teaching on how psalms form the singer". The quick_meaning says psalm-singing "taught ordinary believers doctrine". It does not state the teaching that the psalms interpret the singer.

No other changed line contradicts its own record.

## Verdict

**REVISE.** Eleven lines, and the fix only deletes them. This is the third review file on the cleanup. Under the three-round cap, a REVISE at round 3 goes to Mark as an escalation, not to a fourth review round.
