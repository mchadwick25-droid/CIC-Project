sentences: 5
not_held: 0
findings: 1
bars: 20

Final check of the tells mend only: the "Final mend" table under Changed in the mend in `Evidence.md`, its three Disputed entries, and `git diff f6c91bdc9` on the brief's text files. The diff shows no change beyond the five rows listed, plus `Center.txt` brought in step. Part 1 and part 2 together match the brief word for word. Library: `cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml`, cited lines only. Mark's rulings for this brief (the reign-year phrasing of dates; the `core` and `quote` lines of `check_record.py`) are not raised. No quote changed, so none is rendered again.

| Part.Paragraph.Sentence | Sentence | Held | Bar | File and lines | Ruling |
|---|---|---|---|---|---|
| 1.2.1 | Over a long life Polycarp kept to the word handed down from the beginning. | Held | — | anf01 3441–3452 (R11, "let us return to the word which has been handed down to us from the beginning"); 39865–39869 (R61, "having always taught the things which he had learned from the apostles"); 3988–3992 (R42, "Eighty and six years have I served Him") | Held, and the wording is unchanged but for the name. The tells recheck's bar 20 finding is cleared: after paragraph 1's closing "he" (Ignatius), the center now names its subject, and the "He" and "he" of the next two sentences follow from it. The name is not a held-back reveal and is not used to excess (paragraph 1 opens on it). No new tell. |
| 1.8.1 | There, by Irenaeus's account, Polycarp turned many back from teachers the church rejected. | Held | — | anf01 39871–39875 (R62, "coming to Rome in the time of Anicetus caused many to turn away from the aforesaid heretics to the Church of God") | Held. "There" still points to the Rome of 1.7. The praise stays in Irenaeus's voice (bar 6), in fresh words, so "Irenaeus wrote" is no longer used again. "Account" comes back once in 2.11 ("an account from Smyrna"), but there it names a document, not a witness tag: one word, not a phrase used again. No new tell. |
| 1.9.3 | He held that Polycarp always taught what he had learned from the apostles, as the churches of Asia bore witness. | Held | — | anf01 39865–39869 (R61, "having always taught the things which he had learned from the apostles … To these things all the Asiatic Churches testify") | Held. "He" can only be Irenaeus, the subject of the sentence before, since Polycarp is named inside the clause. The witness of the Asian churches now sits inside Irenaeus's claim, which is where the row puts it. The third "Irenaeus wrote" is gone, and the paragraph's tags (remembered, held, added) are each different. No new tell. |
| 2.8.1 | The letter says the fire curved around him like a ship's sail filled with wind, and could not burn up his body. | Held | — | anf01 4142–4148 (R50, "the fire, shaping itself into the form of an arch, like the sail of a ship when filled with the wind, encompassed … the body"); 4158–4160 (R51, "his body could not be consumed by the fire") | Held. The wonder stays in its witness's voice (bar 6). "The letter" can only be the letter to Philomelium of 2.2, the one letter named in part 2, so the part still stands alone. "His church wrote" is no longer used again. No new tell. |
| 2.9.1 | A quarrel broke out over the body, so the centurion burned it. | Held | — | anf01 4217–4219 (R54, "The centurion then, seeing the strife excited by the Jews, placed the body … in the midst of the fire, and consumed it") | Held. Without the tag the sentence still needs no witness named: the letter is the one source here, the part said whose account it is in 2.2 and 2.7, and the sentence holds no wonder, praise or charge (who stirred the quarrel stays on the card). The "so" stands on the row's "seeing the strife". **Finding, bar 20, on the sentence after it (2.9.2), which the mend broke:** "Afterwards its members gathered his bones" took its "its" from "his church", the tag this mend cut. Now the only "it" before it is the body the centurion burned, so on one hearing "its members" points at the body, or at nothing. A listener loses who gathered the bones and who "they" are in the two sentences that follow, which tell the church's yearly feast. The gatherers need naming again. |

## Disputed

| Finding | Ruling |
|---|---|
| Skeptic 1.2, bar 17: the center paragraph "only previews what follows" | **Falls.** `standard/telling.md` requires the center told plainly within the first minute of part one (bar 11), so being there makes the paragraph no tell. The center no longer shields a tell (`steps/claims-check.md` exempts it from bar 6 only), so each of its sentences was tested on its own, below and in the tells recheck. |
| Skeptic 1.2, bar 17: "Over a long life Polycarp kept to the word handed down…" is a summing-up line that 1.9 repeats | **Falls.** Tested on its own, not as shielded. It gives the center bar 11 requires, in one plain claim that its rows hold, not a tie-off at the close of what the listener has heard. 1.9.3 is not the narrator saying it again: it is Irenaeus's claim in his voice, with the Asian churches as his witnesses, and it does not repeat the center's wording ("handed down" and "long life" appear only in 1.2). |
| Skeptic 1.2, bar 17: "As a very old man, he would not curse the King…" is a callback to part 2 | **Falls.** It looks forward, not back, and it is part of the center bar 11 requires. Part 2 must stand alone, so it tells the stadium in full. There the words are Polycarp's own in the quote (R42), which are never a tell. The narrator's phrase is not used again in part 2. |

## Later part's opening (bar 12)

Part 2 is unchanged by this mend. It opens on one moment from the record, the crowd's cry at the games in Smyrna, with where in its first sentence, Polycarp named inside the cry, and who and when (the old bishop, the governor Statius Quadratus) by its third sentence. It does not say the center again. No finding.

## Rows out

The mend took out no row. In 2.9.1 it cut a witness tag, not a fact. R54 is still told in full.

## Notes (not blocking)

- `Center.txt` now matches the center as the brief tells it, with no fact added or dropped.
- `check_brief.py` puts part 1 at 532 words, against "about 525" in `Length.md` (530 before this mend; the two retagged sentences each added one word).
