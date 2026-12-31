sentences: 4
not_held: 0
findings: 0
bars: 1, 2, 7, 8

| Sentence | Held | Rows, file and lines | Note |
|---|---|---|---|
| 2.1 "Sometime in that reign, between 81 and 96, the two men showed the emperor hands hardened by farm work and spoke of a kingdom in heaven." (26 words) | held | R2, R7, R8; `npnf201_eusebius-church-history-life-of-constantine.xml` 16881-16883, 16919-16930 | Words as before up to "heaven". Two acts and a time frame, joined by "and". Not a one-act run (C02). |
| 2.2 "He let them go, and they went on to lead the churches in peace." (14 words) | held | R9, R11; npnf201 16932-16935, 19380-19394 | Only change: ", and he" became ". He". "He" can only be the emperor (the two men are "they"). Two acts joined by "and", then the long Hegesippus sentence follows, so no flat run. Nothing about why he let them go was there before, and nothing is added now. |
| 6.3 "It was heavenly, a kingdom of angels, and it would come at the end of the age." (17 words) | held | R8; npnf201 16924-16930; Greek, `apologists-fragmentary_reliquiae-sacrae-vol1-lat-grc_routh1846.txt` 11924-11930 | Words as before up to "age". It follows 6.2, a one-act sentence, but holds two members itself, so the three sentences do not run flat (C02). |
| 6.4 "Then Christ would come in glory to judge the living and the dead and repay each one for what they had done." (22 words) | held | R8; npnf201 16927-16930; Routh 11929-11930 | Only change: ", when" became ". Then". The source order is kept: the end of the age, then Christ's coming in glory, then judging and repaying (ἐπὶ συντελείᾳ τοῦ αἰῶνος γενησομένη, ὁπηνίκα ἐλθὼν ἐν δόξῃ κρίνειε; NPNF "at the end of the world, when he should come in glory to judge"). ὁπηνίκα means "at which time". Heard right after "at the end of the age", "Then" means that time, and it does not move the coming onto another event (bar 7). This matches the source check's own rendering of R8. Bar 2 and bar 8: the rows are not changed, and every clause of R8 stays. |

## Word by word against the brief before the split

The split is commit 9cec99b7, already in HEAD, so `git show HEAD:` already holds the split text. I compared the brief at its parent, 58cf23d7, with HEAD (`git diff --word-diff`). Only two changes appear:

- Paragraph 2: "heaven, and he" became "heaven. He". Only "and" is dropped, a joining word with no content (41 to 40 words).
- Paragraph 6: "age, when" became "age. Then". "when" became "Then", the same time relation as before (39 words, as before).

No other word in the brief changed. The commit changed only the brief and `Evidence.md`. `Research.md` and `Record.json` are untouched, so every row and quote stays as it was, as Mark's ruling requires.

## Disputed

None listed.
