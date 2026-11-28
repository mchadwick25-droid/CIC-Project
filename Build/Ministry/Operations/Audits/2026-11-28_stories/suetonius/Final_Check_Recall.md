# Final check, recall and fix: Suetonius

Scope: Mark's ruling "recall and fix", this story only. Final-check step 3 (source check of the changed sentences) and card item 3 only, against Kit.md Part 1 (Rigor) and bar 5. Old brief `suetonius.brief.v3.txt`; new brief `suetonius.brief.txt`; card `suetonius.card.json` with `Card_Edits.md`, "Recall and fix".

**Verdict: FIX. BLOCKING: 1.**

## (a) The changed spots and their neighbours

Cut 1, paragraph 2 (brief line 3).

| Sentence | Mark | Source |
|---|---|---|
| "Suetonius was a Roman scholar, once the emperor Hadrian's secretary for letters, who wrote the lives of the first twelve Caesars." (before, unchanged) | HELD | Spartianus, Life of Hadrian 11.3, `cic/texts/schanz-hosius-krueger_geschichte-der-roemischen-litteratur-teil3-deu_3e-aufl1922.txt` 6074-6076; lives Julius to Domitian, `cic/texts/suetonius_lives-of-the-caesars-loeb_rolfe1914.txt` 918-41018 |
| "One line in each of two of those lives is all this story rests on." (before, unchanged) | HELD | Claudius 25.4, SL 25843-25844; Nero 16.2, SL 28458-28460; "Christiani" only once in the Latin, index SL 48361 |
| "Christian writers read his books and answered the name outsiders called them by,." (changed) | HELD in substance | Read: Jerome, Lives of Illustrious Men preface, `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml` 38773-38785. Answered the name: Tertullian, To the Nations 1.3, `cic/texts/tertullian_opera-pars1-lat_reifferscheid-wissowa-csel20.txt` 3903-3907; Apology 3, `cic/texts/anf03_tertullian.xml` 1713-1716 |
| "He was a young man twenty years after Nero's death." (after, unchanged) | HELD | Nero 57.2, SL 32023-32025 |

The cut leaves a stray comma before the full stop ("by,."). Not on the bar, but a defect in the text; exact change below (change 2).

Cut 2, the paragraph "When one scholar argued, in a book of 1684, ..." removed (was between brief lines 11 and 13 of v3).

| Sentence | Mark | Source |
|---|---|---|
| "In the early 700s, the chronicler Bede set the expulsion in the ninth year of Claudius's reign. He kept the riots, dropped Chrestus, and added that Luke reports it too, in Acts, his book on the first Christians." (before, unchanged) | HELD | Bede, Greater Chronicle 287, `cic/texts/bede_chronica-maiora-in-chronica-minora-3-mgh-aa-13-lat_mommsen1898.txt` 23216-23217 |
| "The next item in Suetonius's list follows at once: the chariot drivers' long license to roam, cheat and rob was ended, and the stage actors and their fan clubs were sent from the city." (after, unchanged words, new neighbour) | NOT HELD as now placed, bar 22 (BLOCKING) | The words are held at Nero 16.2, SL 28460-28463 (Rolfe SL 28525-28529). But the paragraph that anchored "the next item" to Nero's list ("Suetonius sets the punishment among the things Nero brought in") is gone. The last Suetonius line the listener heard is now the Claudius expulsion, so "the next item" reads as the item after it. In Claudius 25.4 the next item is the German envoys at the theater (SL 25844-25845), not the chariot drivers. A listener would believe something false. |

Bar 5: no later writer is now named for his argument about what happened. Tertullian (answering the name), Jerome (following Suetonius's plan) and Bede (copying the line) are named for what they did with the text. MET.

Craft lines touched: 13 (once, in order) MET; 17 (a tell) MET; 19 (ending) MET once change 1 is made, see (d); 20 (the thread) NOT MET at the last paragraph for the reason under bar 22, settled by change 1; 21 (plain words) MET.

## (b) The card

- The `briefReferences` entry beginning "Ruinart, Acta martyrum, preface" is removed; `git diff` shows it is the only change to the card. Card item 3: MET. Bar 27: no other field moved.
- No remaining `briefReferences` entry names something the brief no longer tells.
- Every claim in the changed spots and their neighbours has an entry: Spartianus, Nero 57.2 (lives Julius to Domitian), Claudius 25 and Nero 16.2, Tertullian, Jerome, Bede, Nero 16.2 (chariot drivers, actors).
- Note, not blocking (bar 27 runs only the other way): the removed entry was the only one that said "Suetonius names no fire beside the Christians". Brief line 9's "names no Christians there" is held at the source (Nero 38, SL 30503-30507; "Christiani" only at SL 28459, index SL 48361), but the Nero entry now says only "Nero 38: Nero set Rome on fire." Exact change 3 below, optional.

## (c) Essence

Paragraphs 1 and 2 together run 120 words, so the essence still ends within the first minute (about 150). Bar 11 MET.

## (d) Ending

Once change 1 is made, the story still ends on its subject: Suetonius's own list, the opening image again, with no event retold. Bar 19 MET.

## Exact changes

1. BLOCKING, bar 22. `suetonius.brief.txt`, last paragraph. Old: "The next item in Suetonius's list follows at once:" New: "The next item in Suetonius's list, after the Christians' punishment, follows at once:"
2. Note (text defect from the cut). `suetonius.brief.txt`, paragraph 2. Old: "answered the name outsiders called them by,." New: "answered the name outsiders called them by."
3. Optional note. `suetonius.card.json`, `briefReferences`, Nero entry. Old: "Nero 38: Nero set Rome on fire." New: "Nero 38: Nero set Rome on fire, and names no Christians there."

## Still on the card carrying the monk's argument (listed, no change proposed)

- `briefSources`: the entry "Acta martyrum, preface, 1859 reprint", Thierry Ruinart.
- `sources.about`: the entry "Acta martyrum, preface, 1859 reprint", Thierry Ruinart.
- `legacy.remembered`, third item: "Thierry Ruinart, a monk of Saint-Germain-des-Prés ... Suetonius names no such order."
- `timeline`, group "Between 1684 and 1709", headline "A monk reads both lines against a scholar": its four lines (the answer to Dodwell; the Jewish people read as including Christians; the written order; Ruinart's death).
