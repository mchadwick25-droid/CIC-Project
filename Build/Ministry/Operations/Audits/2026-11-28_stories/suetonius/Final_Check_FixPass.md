# Final check, fix pass: Suetonius

Under Mark's ruling for this story alone (2026-11-28, "One fix pass (Recommended)"), a named change order. This check covers the five changes in `Review_FixPass.md`, as `Revision_FixPass.md` reports them, made to the live `suetonius.brief.txt` against `suetonius.brief.v2.txt`. `Final_Check.md` is not overwritten and still stands for everything this pass did not touch.

Verdict: **PASS.** BLOCKING 0. One card change is needed, and it does not block (below).

## Blind renderings

None new. The pass added or changed no quotation. The three quoted spans are unchanged in the brief and equal their card entries' `modern`, checked by string match:

- suetonius-01, `quotationOriginals[1]`, SL 28458-28460: unchanged.
- suetonius-02, `quotationOriginals[0]`, SL 25843-25844: unchanged.
- suetonius-03, `quotationOriginals[2]`, SL 28653-28656: unchanged.

The second readings in `Final_Check.md` stand: `quotationOriginals[0].secondReading` = "same", `quotationOriginals[1].secondReading` = "minor", `quotationOriginals[2].secondReading` = "same". No `original` needs correcting. The card does not carry them yet, as release sets them.

## What changed: source check

The diff of v2 against the live text shows exactly the five changes in `Review_FixPass.md`, word for word, and nothing else.

| # | Sentence (live text) | Source read | Mark |
|---|---|---|---|
| 1a | "...many abuses were severely punished and put down, and new laws made." | SL 28454-28455 "Multa sub eo et animadversa severe et coercita nec minus instituta"; Rolfe SL 28516-28518 | HELD |
| 1b | "Spending was limited, and cook-shops could sell no cooked food but beans and greens." | SL 28455-28457 "adhibitus sumptibus modus ... ne quid in popinis cocti praeter legumina aut holera veniret". The public-banquets clause between them is left out, which is a fair cut. | HELD |
| 1c | "Then, in the same breath: [Quote 1]" | SL 28458: "afflicti suppliciis Christiani" is the next clause of the same Latin sentence | HELD |
| 2a | "Claudius, he writes, freed the people of Ilium..." | SL 25769-25770 "Iliensibus quasi Romanae gentis auctoribus tributa in perpetuum remisit" | HELD |
| 2b | "Then: [Quote 2]" | SL 25843-25844. Comes straight after the Ilium letter | HELD |
| 2c | "Chrestus is a name alone; who he was, Suetonius leaves open." | SL 25843. The sentence makes no identification | HELD |
| 2d | "Next, Claudius abolished the religion of the Druids..." | SL 25916-25918 (Rolfe). The German envoys come in between, so "Next" is a compression of one item | HELD |
| 3 | "When he has set down these acts of Nero, the Christians' punishment among them, he sorts them himself:" | SL 28653-28656 "Haec ... in unum contuli" closes the run that holds Nero 16.2 | HELD |
| 4a | "...Tertullian told the Romans that the name Christian came from anointing with oil." | TC 3902-3903 "Christianum uero nomen ... de unctione interpretatur"; TO 12453; TA 1712-1713. "with oil" only says what anointing is | HELD |
| 4b | "They said it wrongly, as Chrestian, not knowing even the name they hated, yet even that word came from sweetness and kindness." | TC 3903-3906 "corrupte a uobis Chrestiani pronuntiamur (nam ne nominis quidem ipsius liquido certi estis), sic quoque de suauitate uel bonitate"; TA 1714-1716 "the name you hate"; TO 12456 "Oditur" | HELD |
| 5a | "When one scholar argued, in a book of 1684, that few martyrs had died in the early persecutions, another, a monk, answered him." | RU 2295-2301 "anno 1684 Oxonii editae ... paucos admodum Martyres in primaevis persecutionibus passos fuisse"; RU 788-789 "Presbyter et Monachus" | HELD |
| 5b | "Because Suetonius sets the punishment among the things Nero brought in, the monk argued, Nero must have issued a written order against the Christians, though Suetonius names none." | RU 3155-3157 "quae cum referat Suetonius inter ea, quae a Nerone instituta fuerunt, haud dubium est quin edictum ... scriptum fuerit" | HELD |

Twelve sentences: **12 HELD, 0 NOT HELD.**

Neighbors re-read: paragraph 2 after change 1; the "in runs" sentence before change 2; the Nero-verdict paragraph and the fire sentence around change 3; the Jerome sentence after change 4; the Bede sentence before change 5 and the closing list sentence after it. The closing "the next item in Suetonius's list" still has its list, now in the opening. Paragraph 2's "a later scholar built an argument on where one of his lines stood" still fits change 5: the line stood among the things Nero instituted (RU 3155-3157). The monk is "another" scholar, so the listener ties the two together.

## Craft lines the changes touch

1. Opening: **MET.** The heading of the list comes first, then the cook-shops, then the Christians.
2. Essence within the first minute: **MET.** It is untouched and ends at about word 134.
3. Told once, in order: **MET.** Nero's list is told once. After the essence the order is the life, Claudius, Nero's verdict, Tertullian, Jerome, Bede, the monk, then the end.
4. A story, not a summary: **MET.** "comes this" and "sits in a run" are gone.
5. Explain it: **MET.** Chrestus is given as a bare name, Chrestian in Tertullian's own terms, and the cook-shop ban with its reason.
6. Own voice: **MET.**
7. No tell: **MET.**
8. Ends on the subject: **MET.** Untouched.

Scripts, run here on the live text:
- `profile_readability`: 512 words, grade 8.8 (7.9 names out), reading ease 73.3, longest sentence 34 words. Pass.
- `check_brief_craft`: four warnings, the same four the fix review weighed: "scholar" three times, used as the old witnesses' own description, and "names a source" on the Bede sentence. None of them is a finding.

Heard once as the listener: nothing false, and the thread holds. The length is 515 words, the accepted length.

Optional notes (no further round):
1. Change 4 keeps two "even"s in one sentence, though `Revision_FixPass.md` says the double was removed. Change: "not knowing even the name they hated, yet even that word came from" becomes "not knowing even the name they hated, yet that word too came from". Noted only.
2. Change 3: "these acts of Nero" points back across the Claudius paragraph. "of Nero, the Christians' punishment among them" anchors it, so this is noted only.

## The card

The card was not touched in this pass. It is checked here only against the changed brief.

1. **Evidence and modern views.** The card still names Thierry Ruinart and Henry Dodwell, in `briefSources`, the Ruinart timeline group, `legacy.remembered` and `briefReferences`. Each mention tells what he did or argued, credited to him: the answer to the 1684 dissertation (RU 2295-2300), the written order (RU 3153-3158) and his epitaph (RU 788-791). None states his view as the card's own, and "Suetonius names no such order" keeps the limit. This matches the brief's "a monk". The Nero 16.2 timeline line ("new rules made ... cooked food except beans and greens") and `briefReferences` ("taverns, which the brief calls cook-shops, barred from selling cooked food except beans and greens") already match change 1.
2. **Unlisted moves.** None. The card is unchanged since `Final_Check.md`, and that check's Jerome-label correction is already in.
3. **Stale `briefReferences`.** None. Every entry still names something the brief tells.
4. **Census rules.** Three `quotationOriginals`, one for each span. Cited files are in `sources`. No audit is named, and spelling is American.
5. **Needed change (MINOR, not blocking).** The brief now tells the anointing sense (change 4a, TC 3902-3903), but the Tertullian `briefReferences` entry does not list it. The timeline line at TC 3903-3907 already carries it.
   - File: `suetonius.card.json`, `briefReferences`.
   - Old: `with the Ante-Nicene English: Chrestians, said wrong; sweetness or goodness.`
   - New: `with the Ante-Nicene English: the name Christian from anointing; Chrestians, said wrong; sweetness or goodness.`
6. **Census entry.** The `teaser` still holds against the changed brief.
7. **Timeline.** The Ruinart lines and the Tertullian line agree with the changed brief.

Counts: BLOCKING 0. MINOR 1 (card, Tertullian `briefReferences`). Second readings unchanged: same, minor, same.
