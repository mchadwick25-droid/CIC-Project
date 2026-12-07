# Open questions: montanism-the-new-prophecy

## 0. Why this brief is open again

Mark (2026-12-07): "can we instead bring up our other 4 or so that are very close to this quality so we can call them done." This pulls the live brief back for the close-out, so `steps/changes.md` ("Approved is settled") does not block it. It runs as a fix to a live text (`steps/changes.md`), against the standard of the Syriac brief and the Scattered Households engine brief. On 2026-12-05 Mark heard AI tells in it ("patterns of three, extra words"), and the tells change order (PR #1935) ordered a mend by a fresh hand; that mend was never done.

**Which text.** `Engine/judged/montanism/Verdict.md` notes that several versions exist. The text under check is the live site text: the census `longDescription`, as shown on `cft-website/tree/montanism-the-new-prophecy.html`, copied word for word into `montanism-the-new-prophecy.brief.txt`. It is the text Mark judged on 2026-12-05 ("all six are good").

**Names (bar 18, Mark's M1).** Mark, 2026-12-07, passed on by the parent coordinator: "make sure the names of the roles are included as that fix came after alexandria, montanism and polycarp, but before scattered churches". This text was written before M1 (commit f322f174, 2026-12-06). The full check tests bar 18 as blocking: where the record names a bishop, leader, governor, emperor, teacher or witness and the text gives only the role, the name goes in, spelled as the census spells it. Where the record holds no name, the role stays.

## 1. Which text is closed out

Open-Gaps 517 (2026-12-05): the engine built Polycarp and Montanism from scratch in trial step two, and Mark, hearing each blind against the live brief, chose the new one both times; neither has gone to the site. Decision-Log, "Brief engine change order: AI tells caught and blocked" (2026-12-05): Mark heard tells in "four finished briefs (the Scattered Households, Alexandrian Christianity, Montanism, Polycarp of Smyrna)", among them later-part openings, while the live texts are one part each. The coordinator's instructions name the live site text. The choices: A, close out the engine's trial briefs for Polycarp and Montanism, the Alexandrian tradition staying on the live text unless Mark says otherwise (recommended); B, the live texts, as instructed; C, Mark names the text for each.

**Mark's answer (2026-12-07):** "A, use the engine briefs for all three". The engine's brief from branch `claude/lean-brief-alexandria` is brought in at this folder's top level and is the text closed out. The check of the live text, made before this ruling, is kept in `live-text/`. Today's `Research.md` and `Research-Check.md` carry over; the engine brief's own research and evidence record are kept in `engine-brief/` for reference.

## 2. The ceiling, after the engine brief was brought in

The research carries over; the check of the live text no longer applies. The new evidence record, full check, mend, recheck, tells reading and outside check need about 1.75 million tokens more for each brief (Polycarp 1.65M of 2.0M spent; Alexandria 1.67M of 2.5M; Montanism 1.06M of 2.5M). The choices: A, order all three on past their ceilings (recommended); B, on, with two seats in place of six; C, stop each at its ceiling.

**Mark's answer (2026-12-07):** "A, go past the ceilings for all three".

## The tally for the engine brief

`Record.json` already counts one full check (`brief`) of the live text, made before Mark's ruling of 2026-12-07 ("A, use the engine briefs for all three"), and `tally.py` stops at the ceiling, which Mark ordered this brief past ("A, go past the ceilings for all three"). The engine brief's rounds therefore cannot be recorded by `tally.py`. Its verdict at each stage is read with the tally's own judge, `tally.judge(folder, stage)`, which records nothing, and is written here.

- Full check of the engine brief: `MEND` (Source-Check.md: not_held 11;Source-Check.md: findings 37;Claims-Check.md: findings 24;reassessing hears a list (bar 14);skeptic hears a list (bar 14);ALARM reading grade 6.8 is under 8.0: ask whether it talks down (talks down: 0 of 6 seats);ALARM reading grade 7.5 is under 8.0: ask whether it talks down (talks down: 0 of 6 seats);).
- Recheck of the engine brief: `OPEN` (Recheck.md not_held 5, findings 8; the two seats that heard a list now hear a story; grade alarms 6.5 and 7.8, talks down 0 of 6). The open findings go to the outside mend.

## 2. The two lines the outside check left standing

`Outside-Check.md`: sentences 23, not_held 0, findings 2, bars 22, 24. Under `steps/outside-review.md` (The count, MARK), Mark chooses for each line the sentence as it stands or the checker's words; a Haiku hand applies his choice.
- 1.1.4 (bar 22): as it stands, "Others, who thought they themselves had the Holy Spirit and a gift of prophecy, challenged the spirit in him, and he could no longer be held back." The checker's words: "Others, who thought they themselves had the Holy Spirit and a gift of prophecy, called forth the spirit in him and were taken in by it. He could no longer be held back."
- 2.4.3 (bars 22, 24): as it stands, "The prophets spoke in ecstasy, a trance that carries a person out of his senses, and an opponent, the Christian Alcibiades, held that a true prophet never does." The checker's words: "The prophets spoke in ecstasy, a trance that carries a person out of his senses, and an opponent named Alcibiades held that a true prophet never does."

**Mark's answer (2026-12-07):** "montanism - follow both recommendations". The checker's words for both lines, applied word for word by a Haiku hand (`Evidence.md`, Mark's choice at the outside check). The close-out of this brief is done.

**Release (2026-12-07).** The notes page failed the live-site commentary check (census ids in "Told elsewhere", research row numbers or engine notes in the handover's prose, British spellings). **Mark's answer (2026-12-07):** "A, release now". The brief, card and tree page are released without the notes page; the notes pages are their own job (`Open-Gaps.md`, "The first notes pages fail the live-site check", 2026-12-07).
