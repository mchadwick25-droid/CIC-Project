# Final check (review 3): Suetonius

Verdict: **PASS.** Nothing blocks. The card needs its three `secondReading` values (below), and there is one optional minor card correction.

## Blind renderings

Rendered from the Latin of `cic/texts/suetonius_lives-of-the-caesars-loeb_rolfe1914.txt` before I read the brief, the key or the card. The scan is clean at all three ranges.

- **suetonius-01** (lines 28458-28460, Nero 16.2, inside the run headed "many things under him were severely punished and put down"): "Punishments were inflicted on the Christians, a kind of people given to a new and harmful superstition."
- **suetonius-02** (lines 25843-25844, Claudius 25.4): "Because the Jews were constantly making disturbances at the instigation of Chrestus, he expelled them from Rome." (The participle *tumultuantis* can also be read as "the Jews who were constantly making disturbances". The Latin has no word for "all" or "one".)
- **suetonius-03** (lines 28653-28656, Nero 19.3): "These acts, some deserving no blame and some even no small praise, I have gathered into one place, to separate them from his shameful deeds and crimes, which I will tell of next."

## The quotes

Each brief wording stands word for word in `suetonius.brief.txt` and equals its card entry's `modern`. Each `printed` wording is word for word at its file and lines (checked: 28458-28460, 25843-25844, 28653-28656). No quotation is marked "checked at card".

| id | card entry | our wording beside my rendering | second reading | reason |
|---|---|---|---|---|
| suetonius-01 | quotationOriginals[1] | "laid on ... a new and wicked cult" beside "inflicted on ... a new and harmful superstition" | MINOR | *superstitio* is a scornful word for a religion outside Rome's own; "cult" carries the same scorn for a listener. "Wicked" for *maleficae* is a little stronger than "harmful" but in the same direction. A listener takes the line the same way. |
| suetonius-02 | quotationOriginals[0] | identical in sense | SAME | The relative clause carries what the participle carries. "The Jewish people" follows Part 1's wording rule. Nothing is added: no "all", no "one". |
| suetonius-03 | quotationOriginals[2] | identical in sense, split into four sentences | SAME | Every clause is there, and nothing is added. |

Counts: SAME 2, MINOR 1, MEANING 0.

Card changes: `quotationOriginals[0].secondReading` = "same"; `quotationOriginals[1].secondReading` = "minor"; `quotationOriginals[2].secondReading` = "same". No `original` needs correcting.

## What changed

`Revision.md` lists three changed sentences, all applied word for word as review 2 worded them, and no wording of the reviser's own.

1. Paragraph 2: "Christian writers read his books and answered the name outsiders called them by, and a later scholar built an argument on where one of his lines stood." **HELD.**
   - Tertullian cites Suetonius by name (On the Shows 5, On the Soul 44) and answers the name "Chrestians" (To the Nations 1.3, CSEL 20 lines 3903-3907; Apology 3, ANF 3 lines 1712-1716).
   - Jerome follows Tranquillus (NPNF 2.3 lines 38773-38785).
   - Ruinart argues from where the Nero line stands among Nero's measures (Ruinart lines 3153-3158: *quae cum referat Suetonius inter ea, quae a Nerone instituta fuerunt*).
2. Paragraph 6: "In the fourteenth year of the emperor Theodosius, about 392, Jerome followed Suetonius's plan in his account of the church's writers, doing for them what Suetonius had done for pagan men of letters." **HELD.** The preface gives the fourteenth year of Theodosius and "what he did for the illustrious men of letters among the Gentiles" (lines 38773-38785). The year 392 is plain counting from 379 and is given with "about", as Part 1 requires. The translator's endnote ("a.d. 492") is a misprint and is rightly not followed.
3. Paragraph 6: "He kept the riots, dropped Chrestus, and added that Luke reports it too, in Acts, his book on the first Christians." **HELD.** Bede, Greater Chronicle 287 (Mommsen lines 23216-23217) reads *Iudaeos tumultuantes Roma expulit, quod et Lucas refert*. The gloss on Acts is plain and adds no claim.

Neighboring sentences re-read: the Bede date sentence and the Tertullian sentence before change 2; the Ruinart paragraph after change 3; the sentences in paragraphs 1 and 3 around change 1.

Craft lines touched by these changes:

- Line 2 (essence plain within the first minute): **MET**. It is complete by about word 120.
- Line 3 (told once, in order): **MET**. The order is Tertullian about 200, Jerome 392, Bede in the 700s, then Ruinart.
- Line 5 (explain it): **MET**.
  - Acts is now glossed.
  - The "name" and the "argument" in the essence reach ahead to paragraphs 6 and 7, where each is told.
  - Jerome's model is explained by what it did.
- Line 7 (no tell): **MET**.

Heard whole, the brief holds to the end. It returns to the opening list for its close, and line 8 is **MET**. No listener would come away believing something false.

Optional notes (at most three):

1. Paragraph 1, "cook-shops could sell only beans and greens": the Latin bars only *cooked* food other than pulse and greens (lines 28456-28458). An optional exact change: "cook-shops could sell no cooked food but beans and greens".
2. "One line in each of two of those lives is all this story rests on" stands alone, as `Revision.md` notes. It does the shape's job ("say plainly how short the passage is"), and I leave it as it is.
3. None.

## The card

I compared the card against the existing census card (the `suetonius` entry, atlasId I.67), which is its starting card, although the header calls it new. The fields that moved are `knownFor`, `uncertain`, `briefSources`, `briefReferences`, `quotationOriginals` and `timeline`, and the key order. Each is listed in `Card_Edits.md` with its evidence. Every other field is word for word.

1. **Evidence and modern views.** Each edit is justified. No modern opinion or identification is stated as content. The 379 note on the Jerome line is a Widely Accepted date, used for plain counting.
2. **Unlisted moves.** None.
3. **Stale briefReferences.** None remain: the Lactantius, German envoys and Otho/Domitian references are removed.
4. **Census rules.**
   - There are three `quotationOriginals`, one for each quoted span, and none for the dropped spans.
   - Every cited file is in `sources`.
   - No audit is named, and spelling is American.
   - The English print lines check: 25907-25909, 28523-28525 and 28700-28704.
   - The Thomson and Forester "all ... one Chrestus" is confirmed at line 10639.
5. **Clearly wrong (MINOR).** In `briefReferences`, the Jerome item, the file is the Nicene and Post-Nicene Fathers (npnf203), not the Ante-Nicene. Exact change: old `Jerome, Lives of Illustrious Men, preface, Ante-Nicene English:` → new `Jerome, Lives of Illustrious Men, preface, Nicene and Post-Nicene English:`.
   - Noted, no change: in `quotationOriginals[1].englishPrinted`, the scan at line 28523 reads "inflicted a" where the card has "inflicted on". This is an OCR fault in the scan, and the card's reading is the print's sense.
   - Not found: the four items `Card_Edits.md` lists stand as listed.
6. **Census entry.** It is an existing entry, so there is no new atlasId. The new `teaser` says only what `knownFor` and the brief say.
7. **Timeline.**
   - The new Druids and stage-actors lines check against lines 25849-25852 and 28462-28463.
   - The Jerome line's `when` matches the brief.
   - The headlines hold.

Counts: BLOCKING 0. MINOR 1 (card, `briefReferences` Jerome label), plus one MINOR second reading (suetonius-01).
