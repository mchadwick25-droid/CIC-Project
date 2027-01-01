# Open questions: polycarp-of-smyrna

## 0. Why this brief is open again

Mark (2026-12-07): "can we instead bring up our other 4 or so that are very close to this quality so we can call them done." This pulls the live brief back for the close-out, so `steps/changes.md` ("Approved is settled") does not block it. It runs as a fix to a live text (`steps/changes.md`), against the standard of the Syriac brief and the Scattered Households engine brief. On 2026-12-05 Mark heard AI tells in it ("patterns of three, extra words"), and the tells change order (PR #1935) ordered a mend by a fresh hand; that mend was never done. The text under check is the live text: the census `longDescription`, as shown on `cft-website/tree/polycarp-of-smyrna.html`, copied word for word into `polycarp-of-smyrna.brief.txt`.

**Names (bar 18, Mark's M1).** Mark, 2026-12-07, passed on by the parent coordinator: "make sure the names of the roles are included as that fix came after alexandria, montanism and polycarp, but before scattered churches". This text was written before M1 (commit f322f174, 2026-12-06). The full check tests bar 18 as blocking: where the record names a bishop, leader, governor, emperor, teacher or witness and the text gives only the role, the name goes in, spelled as the census spells it. Where the record holds no name, the role stays.

## 1. Which text is closed out

Open-Gaps 517 (2026-12-05): the engine built Polycarp and Montanism from scratch in trial step two, and Mark, hearing each blind against the live brief, chose the new one both times; neither has gone to the site. Decision-Log, "Brief engine change order: AI tells caught and blocked" (2026-12-05): Mark heard tells in "four finished briefs (the Scattered Households, Alexandrian Christianity, Montanism, Polycarp of Smyrna)", among them later-part openings, while the live texts are one part each. The coordinator's instructions name the live site text. The choices: A, close out the engine's trial briefs for Polycarp and Montanism, the Alexandrian tradition staying on the live text unless Mark says otherwise (recommended); B, the live texts, as instructed; C, Mark names the text for each.

**Mark's answer (2026-12-07):** "A, use the engine briefs for all three". The engine's brief from branch `claude/lean-brief-alexandria` is brought in at this folder's top level and is the text closed out. The check of the live text, made before this ruling, is kept in `live-text/`. Today's `Research.md` and `Research-Check.md` carry over; the engine brief's own research and evidence record are kept in `engine-brief/` for reference.

## 2. The ceiling, after the engine brief was brought in

The research carries over; the check of the live text no longer applies. The new evidence record, full check, mend, recheck, tells reading and outside check need about 1.75 million tokens more for each brief (Polycarp 1.65M of 2.0M spent; Alexandria 1.67M of 2.5M; Montanism 1.06M of 2.5M). The choices: A, order all three on past their ceilings (recommended); B, on, with two seats in place of six; C, stop each at its ceiling.

**Mark's answer (2026-12-07):** "A, go past the ceilings for all three".

## The tally for the engine brief

`Record.json` already counts one full check (`brief`) of the live text, made before Mark's ruling of 2026-12-07 ("A, use the engine briefs for all three"), and `tally.py` stops at the ceiling, which Mark ordered this brief past ("A, go past the ceilings for all three"). The engine brief's rounds therefore cannot be recorded by `tally.py`. Its verdict at each stage is read with the tally's own judge, `tally.judge(folder, stage)`, which records nothing, and is written here.
- Full check of the engine brief: `MEND` (Source-Check not_held 3, findings 11; Claims-Check findings 13; the six seats do not block; grade alarms 6.2 and 7.8, talks down 0 of 6 seats).

## 3. The parts after the mend

The one mend (`Evidence.md`, Changed in the mend) settled the full check's findings, adding names, reasons and what came of him from rows. The parts now run 653 and 573 words. A part runs up to about 525, nothing is cut for length, and a person's top is 2 parts (`Length.md`). The choices: A, a third part, above the top, part one still the whole picture (recommended); B, keep two parts, about 4:20 and 3:50.

**Mark's answer (2026-12-07):** "follow your recommendation for polycarp and alexandria". Polycarp is re-divided into three parts, its record's three chapters (his own letter; the Rome and Irenaeus witness; his church's account of his death), one over the person top.
- Recheck of the engine brief: OPEN (Recheck.md: not_held 1; Recheck.md: findings 7; ALARM reading grade 7.0 is under 8.0: ask whether it talks down (talks down: 0 of 6 seats); ALARM reading grade 6.8 is under 8.0: ask whether it talks down (talks down: 0 of 6 seats); ALARM reading grade 7.6 is under 8.0: ask whether it talks down (talks down: 0 of 6 seats)). The open findings go to the outside mend.

## 4. The two lines the outside check left standing

`Outside-Check.md`: sentences 14, not_held 0, findings 2, bars 4, 15, 22. Mark chooses for each line the sentence as it stands or the checker's words (`steps/outside-review.md`, The count).
- 1.8.1 (bar 15): as it stands, "Polycarp was put to death at Smyrna." The checker's words: "Polycarp was put to death at Smyrna for refusing to curse Christ."
- 2.6.1 (bars 4, 22): as it stands, "Decades later, when Victor, a later bishop of Rome, tried to cut off the Asian churches over the Easter date, Irenaeus wrote to remind him of the peace between Polycarp and Anicetus." The checker's words: "Decades after that visit to Rome, when Victor, a later bishop of Rome, tried to cut off the Asian churches over the Easter date, Irenaeus wrote to remind him of the peace between Polycarp and Anicetus."

**Mark's answer (2026-12-07):** "polycarp and alexandria - follow all recommendations". The checker's words for both lines, applied word for word by a Haiku hand (`Evidence.md`, Mark's choice at the outside check). The close-out of this brief is done.

## 5. M13, after the close-out

Mark's change order M13 (PR #1941, merged after this brief's outside check): every person brief makes clear what they taught, their major and unique teaching, what they defended and what they challenged, with a second part for the teaching where one part cannot hold both (`Engine/kinds/person.md`). This brief closed before M13, as Scattered Households closed before M7 and M8. The choices: A, a check for M13 only (bar 28), one mend, recheck and outside check, as Scattered's M7 and M8 ran (recommended); B, leave Polycarp closed as it stands.

**Mark's answer (2026-12-07):** "polycarp - follow your recommendation". A check for M13 only (`M13-Check.md`), one mend if it falls short, recheck and outside check, recorded in their own files.

## 6. A second outside review for the M13 mend

The brief had its outside review (`Outside-Review.md`) before M13. The M13 mend changed about a dozen sentences, which the M13 recheck tested and the outside check will test. Recommended: no second outside review; the outside mend takes the M13 recheck's open findings and `M13-AI-Skeptic.md`, then the outside check.

**Mark's answer (2026-12-07):** "yes, skip it and run the outside mend".

## 7. The five lines the M13 outside check left standing

`M13-Outside-Check.md`: sentences 10, not_held 0, findings 5, bars 2, 6, 8, 15, 20, 24: 1.8.2 (bar 2), 1.9.2 (bars 6, 24), 1.10.1 (bar 15, the mend cut the reason Mark chose at the outside check), 2.3.1 (bar 20), and row R156's rendering (bar 8). Mark chooses for each the sentence as it stands or the checker's words (in `M13-Outside-Check.md`, Findings).

**Mark's answer (2026-12-07):** "polycarp - follow all recommendations". The checker's words for all five, applied word for word by a Haiku hand (`Evidence.md`, Mark's choice at the M13 outside check). The M13 round, and the close-out of this brief, is done.

**Release (2026-12-07).** The notes page failed the live-site commentary check (census ids in "Told elsewhere", research row numbers or engine notes in the handover's prose, British spellings). **Mark's answer (2026-12-07):** "A, release now". The brief, card and tree page are released without the notes page; the notes pages are their own job (`Open-Gaps.md`, "The first notes pages fail the live-site check", 2026-12-07).
