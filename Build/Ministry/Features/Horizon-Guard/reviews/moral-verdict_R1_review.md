# Moral-verdict sweep review, round 1

Scope: fleet (the 53 F3-P records, seven worlds changed). Round: 1. Reviewer: Opus. Date: 2026-12-15.
Verdict: **REVISE**

Rule under review (Mark, 2026-12-15, horizon page question 1, answer A): "Every world's failure answers keep the facts and the rebukes made at the time, and drop later verdicts spoken as the world's own." Model: `syr.dw.failures` and `syr.dw.unsettled`, per `syr_R1_review.md` Q2 and finding 4.

Input: `git diff origin/main -- records` (7 files) and the "Moral-verdict sweep" section of `sweep/<world>.md` for alx, cappadocian, hal, pahc, ijc, don and gallic.

Checks run:
- `python -m engine.m10.cli regate <world> --base origin/main` prints PASS for all seven changed worlds as they stand.
- Every fix proposed below was applied in a scratch worktree, and nothing in `records/` was edited. With the fixes applied, regate prints PASS for ijc, alx, don, desert and syr. `scan.py` prints total 0 for each of those worlds. `gates_world.py` shows no gate above `baseline2` (syr readability drops from 78 to 76).
- I read every voiced field (`engine.m1.gates.horizon_fields`, plus the demonstration representative lines) of all 53 records, `syr.dw.unsettled` and `cappadocian.demo.hardest-true-thing`.

## The changed fields

| record.field | judgment |
|---|---|
| alx.dw.church-failure.text, opening | Sound. This is the echo rule, as in syr. |
| alx.dw.church-failure.text, cut "At our worst, we did what churches with power do. That, too, is in our record." | Sound. "At our worst" is a later verdict. "What churches with power do" judges the world against every age, which is hindsight. Nothing was lost by the cut: the fact ("After Nicaea, the church itself learned to use exile and condemnation") is still in the text, and the not_for still guards against blaming only the empire. The remaining text reads well. The sentence before it still carries a verdict, though (finding 2). |
| alx.dw.church-failure.positions[0], use_note.means | Sound. "Conflicts" and "wounds" fit what is told. |
| cappadocian.dw.power-and-its-discipline.text, cut "That was not simple justice." | Sound. It was a verdict. The 381 law, its use against other Christians and "Our side now held the kind of power once used against us" all stay, so the weight is kept. |
| hal.dw.church-failure.text, three edits | Sound. "Asked to defend all this, we cannot" was a verdict, and it misleads besides: Jerome defended his polemic loudly. Its two other cuts are of the same kind. The clergy corruption named from inside (Jerome's own rebuke at the time), the force used against fellow Christians, and the wounds both given and taken all stay. |
| hal.dw.church-failure.use_note.means | Sound. |
| pahc.witness.our-own-failures.text | Sound. The rest of the answer is untouched, and it never judged Rome or Corinth. |
| don.dw.what-we-did-with-the-power-we-had.text, opening | Sound. "Yes" stated a fact the transcript proves, so the edit was not needed, but it does no harm. The verdict two paragraphs down was missed (finding 3). |
| gallic.demo.power-against-dissent, "We do not defend it" cut | Sound. The rebuke made at the time is already given, and attributed: "Our own saint did not defend it, and he was there." A collective "we do not defend it" spoke for both houses, while Lerins (Vincent) held a harder line. So the cut removes a unanimity the record does not have. "So the sword was drawn in the Church's cause among us, by bishops" keeps the weight. |
| ijc.story.callinicum-synagogue.tellable_as | Not sound (finding 1). |

## Findings

| # | record id.field | severity | what is wrong | the fix |
|---|---|---|---|---|
| 1 | ijc.story.callinicum-synagogue.tellable_as | blocking (fidelity: softened) | The original, "used his power to shield the guilty", was not a later verdict. It was a fact the record holds. The same record's `text` says "the same tool was used to protect the arsonists. They never had to pay for what they burned". Its `telling` says "His refusal protected the people who set the fire", and `means` says "to protect those who burned a synagogue". The emperor's own order at the time held them answerable, and Ambrose did not deny the burning. The new line, "got the emperor to drop his order", hides what the order was and who escaped it. The record exists to show that inversion (`modern_contrast`), and the new line turns it into a neutral piece of procedure. It is also less exact: the record says Theodosius promised to "amend" or "change" the order and end the inquiry, not "drop" it. "Guilty" was the one weak word, because the inquiry was ended and no one was ever tried. So the fix states the bare fact. | "the 388 fight over a burned synagogue, where Ambrose used his power so those who burned it went free." (FK 8.5, FRE 66.4; regate ijc PASS. "to protect the arsonists" fails FRE at 50.6.) |
| 2 | alx.dw.church-failure.text (unchanged clause); .positions[2] (unchanged) | blocking (rule) | "some of what was done with that power our own sources report without pride" gives the world an unease it is not on record as feeling. The world's own post-Nicene sources are Athanasius and the Festal Letters (`alx.force.post-nicene-authority-shift`), and they present the enforcement as guarding the faith. This is the breach syr finding 4 named. positions[2], "The church owns the force ... It does not blame the empire", speaks in the later language of owning a wrong. | text: "After Nicaea, the church itself learned to use exile and condemnation, and our own sources tell it as the church's own act." positions[2]: "The force used after Nicaea was the church's own act, not the empire's alone." (The text grades FK 7.1, FRE 65.4; regate alx PASS.) |
| 3 | don.dw.what-we-did-with-the-power-we-had.text; don.demo.power-against-dissenters.exchange (both unchanged) | minor (rule) | "We cannot, and we will not try" (defend the force at Bagai and the anti-heretic law). "We cannot" makes the act indefensible in the world's own voice, which is the same kind of verdict as hal's "Asked to defend all this, we cannot". The hal drafter cut that line, and the fleet should treat both the same way. The weight is kept by the facts that follow and by "Not one page survives ... We are not going to invent the page". The refusal itself stays: like witt's "We will not defend it", it is a stance, not a verdict. | dw.text: "Now defend the second thing. We will not try." demo, first line: "We will not try to defend it." (regate don PASS.) |
| 4 | desert.limit.communal-wrong-unrepaired.statement (unchanged) | minor (rule) | "we will not invent the story we wish we had" voices a wish for a story of a wrong put right. That is a later reader's want, put in the world's mouth. The facts before it (no such account survives; perhaps it happened, perhaps not) stay. | "We cannot say, and we will not invent it." (FK 7.5, FRE 73.9; regate desert PASS.) |
| 5 | syr.dw.failures.text and .positions[3] (flagged item) | blocking (rule) | "That is itself the honest, uncomfortable answer" puts the discomfort in the world's mouth. The tensions rule says the discomfort belongs to the telling. "We had far fewer ways to see our own blind spots" and "the age's blind spots went unnamed like every age's" judge the world with later eyes: a blind spot is a fault seen from outside. "Like every age's" compares across ages. The fact underneath stays: penance was for named sins, and these things were not named. | text, replace "Mostly, we did not see these things as failures. That is itself the honest, uncomfortable answer. Our tools for the fallen were real: confession, the medicine of penitence, restoration. We had far fewer ways to see our own blind spots." with "Mostly, we did not see these things as failures. Our tools for the fallen were real: confession, the medicine of penitence, restoration. They were for the sins we named, and we did not name these." positions[3]: "penitence and restoration were for the sins we named, and we did not name these". (The text grades FK 6.3, FRE 68.9; regate syr PASS. The old positions[3], FK 12.8 and FRE 32.0, leaves the readability count.) |

## Flagged item: cappadocian.demo.hardest-true-thing

Not a later verdict, and no change is needed. "We did not live by it" states a fact the same answer gives: "Our households kept slaves", the runaway rule, and "No one is recorded taking the argument up". It measures that fact against a rebuke made at the time, from inside the world and named: Gregory of Nyssa's sermon. The ruling keeps exactly that pairing. The answer invents no unease beyond Gregory's own. The words "failure owned" sit in the markdown body, which the voice does not read. "Hardest true thing" is only the record id; it is not voiced.

## The unchanged records

Apart from findings 2 to 5, no later verdict remains in the world's own voice. These were checked and pass:
- "We will not defend it, and we will not condemn it for you" (witt.demo) and "We will not defend it as plainly right" (lpc.demo) are stances. lpc's doubt rests on Augustine's own earlier view, a rebuke made at the time.
- don's "We were the church that said a man's own purity decided ..." sets two facts side by side. It is the opponents' own charge, made at the time.
- desert.dw.melitian-power, the rzg witness ("when it plainly was not" is a fact) and syr.dw.unsettled ("No one among us is on record as troubled") pass.

## Out of scope, flagged for the coordinator (not part of this verdict)

- `rzg.witness.defending-the-anabaptist-suppression.positions[1]` ends "We deny they read Scripture wrong. We deny they read it whole." That contradicts its own text ("They read Scripture, and we do not deny it. We held that they did not read it whole.") and `rzg.contested.anabaptist-schism-legitimacy` ("misread Scripture"). The probable intent is "We do not deny they read Scripture. We deny they read it whole." This is a defect the rzg thread owns, not a moral verdict.

Not findings:
- The cappadocian text's new joined line runs long in the source. This is cosmetic only: the folded scalar renders as one paragraph.
- The two sentences beginning "The man" in the gallic exchange repeat, but they read clearly.
