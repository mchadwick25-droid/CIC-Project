# cappadocian: N1 / record-talk merge resolution, review round 1

Reviewer: Opus
Date: 2026-12-16
Cycle reset: the N1 merge and Mark's reconciling ruling are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.

Scope: the 10 conflicted cappadocian records and `cappadocian.contested.agennetos-transmission` (auto-merged, edited by the drafter), read against main and against this branch. Also in scope are the lines this branch carried into main's records by auto-merge where ruling 3 now bites. Ruling 3 says a work lost after the window, or one the world itself held, may not be voiced as the world's own absence. This branch's earlier sweep turned many of main's "does not survive" lines into "we have no" / "we do not have". Under ruling 3 that turns a later loss into a claim about the world itself. Window: 325 to 394.

## Checks

- `rt_hits.py cappadocian`: TOTAL 0.
- `python -m engine.m10.cli records cappadocian`: PASS.
- `gate_absence_voiced` (cappadocian): **3 findings**. `python -m engine.m9.enforce` on the merged tree: `m1:absence-voiced/cappadocian: 3 unwaived finding(s) - new, undocumented drift`. Main's tree has 0 for this world. All three come from this branch's "survives" to "we have no" rewording meeting main's gate (C1).
- Quote `text` / `modern_rendering`: unchanged in every cappadocian quote record (g passes).

## Findings (substantial)

**C1. Three lines fail the absence gate, so the merge cannot land.** All three are true limits inside the world. The gate matches them to false targets (the Forty Martyrs homilies in PG 46; Theodoret's retelling, which is Nicene and from after the window). But they are unwaived drift, so they must be reworded, not waived. Replacements:
- `cappadocian.figure.emmelia` `bridge_line`: "We have no words of her own." becomes
  > She left no writing of her own.
- `cappadocian.story.thaumaturgus-legend` `absent_detail`: becomes
  > Gregory Thaumaturgus left no telling of these events in his own voice. The seventeen-to-seventeen figures are not census data and are not treated as such here.

  and the same record's `use_note.not_for` "events in Thaumaturgus's own voice, since we have none" becomes "events in Thaumaturgus's own voice, since he left none".
- `cappadocian.story.valens-caesarea` `absent_detail` (also 43 words): becomes
  > We know of no account of the confrontation or the visitation from Modestus's or Valens's own side. Both scenes come entirely through Gregory's telling, in his funeral speech for Basil. He gave it years later, to an audience that included people who had been present.

**C2. `cappadocian.story.julian-schools`, `absent_detail`. A horizon breach, and a false "only".** This rules on the drafter's flag. "Only Socrates, the church historian, tells of the two teachers named Apollinaris" names, as the world's own source, a historian who wrote around 439, after this world's window closed in 394. That breaks check (e). The resolution also changed main's meaning. Main said "The church historian Socrates tells only of the two teachers": Socrates names no other teacher. The resolution says only Socrates tells of them, which is false, because Sozomen tells it too (Library: `npnf202_socrates-sozomen-ecclesiastical-histories.xml`, Socrates HE 3.16 at the chapter "Of the Literary Labors of the Two Apollinares", and Sozomen HE 5.18 at "Resistance of Basil the Great, Gregory the Theologian, and Apolinarius to this Decree"). The two Apollinarii were contemporaries known to this world, so the fact itself may stay voiced. Its later tellers go to an unvoiced field. The first sentence ("No ordinary Christian schoolteacher told how he lived through this measure") also claims more than anyone can know. Main's limit was that no such account is given. Replacement `absent_detail`:
  > We can tell you nothing from an ordinary Christian schoolteacher about how he lived through this measure, forced out of his livelihood, or how he answered it. Two teachers named Apollinaris, father and son, answered the law by remaking the classics in Christian forms. For the rest we have the emperor's own legal reasoning and our own leadership's furious reply, written afterward.

  Add to `confidence.divergence_note` (unvoiced), after its last sentence:
  > The two Apollinarii's answer to the law is told by the church historians Socrates (HE 3.16) and Sozomen (HE 5.18), both writing after this world's window; neither names any other Christian teacher's experience of the measure.

  In the same record, change `use_note.not_for` "the experience of ordinary Christian teachers, which we do not have" to "the experience of ordinary Christian teachers, which this telling does not give". In this world's own years the teachers' experience was lived and spoken. Its absence is a gap in what was later handed down.

**C3. `cappadocian.contested.homoian-nicene-reversal`, `use_note.means` (resolution line).** "we know the Homoian establishment's side only from the Nicene writers who told it". Said in this world's own voice, that is false. Basil and the two Gregories dealt with Homoian bishops and creeds at first hand, and they *are* the Nicene writers. Main's line carried no record-talk and stated the limit correctly, so the rewrite was unnecessary. Restore main's text:
  > Whether the Nicene account of long persecution and sudden vindication tells the whole story is open, because this telling gives the Homoian establishment's side only as the Nicene writers report it.

  In the same record, `use_note.not_for` "the Homoian court church's own reasons, which we do not have in its own words" (this branch's line) has the same fault: the world heard and read Homoian creeds. Replace with:
  > the Homoian court church's own reasons in its own words, which this telling does not give

**C4. `cappadocian.gravity.triune-confession`, `use_note.not_for` (resolution line), and `cappadocian.contested.agennetos-transmission`, `use_note.means` (this branch's line).** "Eunomius' reply to Basil as fairly stated, which only his refuters tell", and "we have most of his position only through his refuters". Inside the window, Basil and Gregory of Nyssa had Eunomius's books in hand and quoted them. The reply was lost later, and Eunomius's first Apology still exists today. Both lines voice a post-window loss as the world's own, which ruling 3 forbids. Replacements:
  - triune-confession `not_for`: "Eunomius' reply to Basil as fairly stated, when this telling gives it only as his refuters quote it"
  - agennetos `means`: "Whether our summary of Eunomius' agennetos argument is fair is open, because this telling gives most of his position only as his refuters state it."

**C5. `cappadocian.dw.where-record-thinnest`, `positions` (resolution line).** "Most of our defeated opponents we know only through our own side's case against them" claims what the world knew, and the world read its opponents' own books (see C4). The record's own `text` frames the same fact as what the world left behind ("We have our defeated opponents ... mostly inside our own side's case"). Replacement for that sentence of the position:
  > Most of our defeated opponents appear only inside our own side's case against them, and only a few left words of their own

**C6. This branch's lines carried in by auto-merge where the world itself held, or was, the work (ruling 3).** These came from this branch, not from the conflict hunks. They sit in records the merge now ships, and each states as the world's own absence something the world had:
- `cappadocian.figure.eustathius` `bridge_line`: "We do not have his own side of the break." Basil read and answered Eustathius's own letters against him. Replace: "We give his side of the break only as Basil answered it."
- `cappadocian.contested.eustathian-radicals` `not_for`: "Eustathius as a voice whose own works we hold, when we hold none". Replace: "Eustathius as a voice whose own works this telling quotes, when it quotes none".
- `cappadocian.story.athens-friendship` `absent_detail` and `not_for`: "We have no account of the friendship from Basil's own side". Basil is part of this "we". Replace `absent_detail`: "Everything here is Gregory's portrait, composed after his friend's death and after their own falling-out at Sasima. We tell you nothing of the friendship from Basil's own pen." Replace `not_for`: "Basil's own account of the friendship, which this telling does not give".
- `cappadocian.story.sasima-wound` `telling` and `use_note.means`: "We have no account from Basil's side." / "and we have only his side". Same fault (Basil is part of the "we"). Replace the `telling` sentence: "Basil's side of it we do not tell." Replace the `means` clause: "and this telling gives only his side."
- `cappadocian.quote.basil-against-delaying-baptism` `use_note.means`: "which we have only as an excerpt". Basil wrote the whole homily. Replace: "Basil's Homily on Holy Baptism, quoted here only in part, urges young and old alike not to postpone baptism."

## Changed records with no finding

- `cappadocian.dw.stillness-and-the-summons` (main's "this answer does not give"): PASS.
- `cappadocian.force.family-archive-transmission` (main's added Philocalia limit): PASS.
- `cappadocian.story.famine-open-barns`: PASS. Main's fuller list is kept, and households of the fed leaving no account is a true limit inside the world.
- `cappadocian.story.forty-sebaste`: PASS. "Nothing written by any of the Forty themselves ... is told here" is correctly a limit of the telling, so the so-called Testament of the Forty is not denied. "known" for "attested" is right.
- `cappadocian.story.valens-caesarea` `not_for`: PASS (see C1 for `absent_detail`).
- `cappadocian.contested.agennetos-transmission` `not_for` ("quoted from its own pages ... none of it is quoted here"): PASS on N1 and record-talk. Not a finding: "its Greek is in PG 29" names a modern edition in guard text the voice reads. Consider "Basil's Against Eunomius quoted from its own pages, since none of it is quoted here".
- `cappadocian.dw.where-record-thinnest` `text` and `means` (Letter XXXVIII as Basil's to Gregory) follow this branch's logged Letter XXXVIII ruling and the new `cappadocian.contested.letter-38-authorship` record. They are not a merge issue.

## Rulings on the drafter's flags

- **julian-schools Socrates line:** a horizon breach, and also false as worded. See C2 for the replacement text and where the attribution goes.
- **Agennetos `not_for` edit (not a conflict):** accepted, with the optional note above. The record's `means` needs C4.
- **No "has come down to" in voiced fields:** confirmed.

Verdict: REVISE
