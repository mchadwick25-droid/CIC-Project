# Rewrite C: Suetonius

Scope: Mark's ruling, option C, this story only. A later writer is named for what he did with the text (copying, quoting or answering it), never for his argument about what happened. Old brief `suetonius.brief.v4.txt` (515 words, unchanged); new brief `suetonius.brief.txt`.

Sources for the new wording: RU (`cic/texts/ruinart_acta-martyrum-sincera-lat-grc_ratisbon1859.txt`) 2295-2300 (Dodwell's dissertation, Oxford 1684), 3126-3129 (the Claudius line cited), 3153-3158 (the Nero line cited); Source_Sheet I4; RU 788-790 (monk of Saint-Germain-des-Prés).

## Brief changes

1. Paragraph 2.
   - Old: "and a later scholar built an argument on where one of his lines stood."
   - New: "and centuries later a monk set both lines in his own book."
2. Paragraph 7.
   - Old: "When one scholar argued, in a book of 1684, that few martyrs had died in the early persecutions, another, a monk, answered him. Because Suetonius sets the punishment among the things Nero brought in, the monk argued, Nero must have issued a written order against the Christians, though Suetonius names none."
   - New: "That monk, Thierry Ruinart, wrote a preface to a book on the martyrs. In it he answered a work of 1684 by the scholar Henry Dodwell, and he cited both of Suetonius's lines, Claudius's first, then Nero's."
   - Neither Dodwell's thesis nor Ruinart's written-order claim is told.
3. Closing paragraph (anchors "the next item" to Nero's list; also splits a sentence the change had pushed to 37 words).
   - Old: "The next item in Suetonius's list follows at once: the chariot drivers' long license ..."
   - New: "In Nero's list, the next item comes right after the Christians' punishment. The chariot drivers' long license ..."

Profile: `suetonius.brief.txt: 499 words, grade 8.2 (names out 7.3), reading ease names out 75.7, 18.5 words a sentence, 0.6 joining words per 100, 4% short sentences, longest sentence 32 words - pass` (502 by `wc -w`). Paragraphs 1-2 run about 119 words, so the essence still ends within the first minute.

## Card changes (`suetonius.card.json`)

- `timeline`, group "Between 1684 and 1709": headline "A monk reads both lines against a scholar" becomes "A monk cites both lines in answer to a scholar". Kept: the answer to Dodwell (RU 2295-2300); Ruinart's death (epitaph). Dropped: "Ruinart reads the Jewish people whom Claudius drove out as including Christians." (his argument about who was expelled) and "Because Suetonius lists the punishment ... must have issued a written order ..." with its note. Added: "In the same preface, Ruinart cites Suetonius's Claudius line, and then his Nero line." (RU 3126-3129, 3153-3158).
- `legacy.remembered`, Ruinart item: now "Thierry Ruinart, a monk of Saint-Germain-des-Prés who died in 1709, answered Henry Dodwell's dissertation on the fewness of martyrs, printed at Oxford in 1684. In the preface to his Acta martyrum he cited both of Suetonius's lines, the Claudius line first, then the Nero line." The "including Christians" and written-order sentences are dropped.
- `briefReferences`, Ruinart entry: now "Ruinart, Acta martyrum, preface: the answer to Henry Dodwell's dissertation on the fewness of martyrs, printed at Oxford in 1684; Suetonius's Claudius line cited, then his Nero line, with no fire named beside the Christians." The written-order clause is dropped.
- Unchanged: `briefSources` and `sources.about` Ruinart entries (title, author, file only). No other field moved.

## Check change applied (Final_Check_C.md, word for word)

Paragraph 7, first sentence: "That monk, Thierry Ruinart, wrote a preface to a book on the martyrs." became "Nearly a thousand years after Bede, the monk Thierry Ruinart wrote a preface to his own book on the martyrs." Card: ", with no fire named beside the Christians" dropped from the Ruinart `briefReferences` entry.
