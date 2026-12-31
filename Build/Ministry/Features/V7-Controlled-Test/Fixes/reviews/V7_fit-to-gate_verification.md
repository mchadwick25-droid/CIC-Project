# V7 fit-to-gate pass: verification

Reviewer: Opus. Date: 2026-12-16. Scope: the cosmetic fit-to-gate pass.

Compared: `git diff HEAD -- records/alx records/pahc records/syr` in `/home/user/wt-v7` (HEAD is the reviewed state), card by card. Every reading-card line was read before and after, as a whole card, so a claim that moved to another line of the same card counts as kept. The `sources` maps and every `confidence` value are unchanged on all 20 cards (checked by script).

Checks run:

- `PYTHONPATH=. python3 -m pytest engine/m1/tests/test_reading_card.py -q`: 13 passed.
- `PYTHONPATH=. python3 -m engine.m10.cli records alx`: PASS. Same for `pahc`: PASS, and `syr`: PASS.
- Every changed alx card counts 120 words or fewer under `engine/m1/gates.py` `reading_card_texts` / `_WORD`.

Verdict: REVISE

Five cards lost a claim, changed a meaning or broke grammar (findings 1 to 5). Finding 4 includes one lost detail that cannot fit under the 120-word ceiling without cutting something else, so it needs a decision. Findings 6 and 7 are minor. The fixes for findings 1, 2, 3, 5 and 4(a)–(c) each keep the card at or under 120 words (counted with the gate's own counter).

## Findings

### 1. alx.quote.clement-bee: historians_conclude (broken grammar, "here" lost)

Now: "Eusebius says another book of Clement names Pantaenus as his teacher and 'it seems to me' means the same man; the editor says 'Most likely Pantænus'."

The sentence makes "'it seems to me'" the subject of "means". It also drops the point that Eusebius identifies the unnamed teacher *in this passage* ("here") with Pantaenus. That identification is the claim the Widely Accepted rating is about.

Restore (card goes from 120 to 117 words):

> Eusebius says Clement names Pantaenus as his teacher elsewhere and, 'it seems to me', means him here; the editor says 'Most likely Pantænus'.

The other cuts on this card are sound. "Does not name this teacher" is still in source_says ("not names"). "Does not describe a school" is still in open. "Not a belittling nickname" is covered by "is high praise".

### 2. alx.story.leonides-martyrdom: whose_view (meaning broadened)

HEAD's historians_conclude said "Only Eusebius tells the household details." The pass moved this to whose_view as "Eusebius alone tells it", which now claims that Eusebius is the only source for the whole story, the martyrdom included. HEAD limited the claim to the household details (the mother hiding his clothes, the letter). This is a new and wider claim.

Restore (whose_view), with a one-word offset in historians_conclude so the card stays at 120:

> whose_view: Eusebius alone tells the household details, from letters and people who knew Origen, not firsthand.
>
> historians_conclude.text: Eusebius puts Leonides' death in Severus's tenth year, which the NPNF editor McGiffert reads as 201-202; Eusebius's Chronicle agrees.

("201-202" keeps the numbers and counts as two words, not three.) The other changes on this card keep every claim: the date reading, McGiffert, the Chronicle, Providence, the unnamed mother, and "through his mother" (still in source_says).

### 3. alx.story.potamiaena: historians_conclude (referent lost, meaning changed)

Now: "The editor says he cannot judge which details are true."

On its own line this reads as the editor doubting every detail, Eusebius's included. McGiffert's note (npnf201, around line 32940) says: "We cannot judge as to the exact truth of this and other details related by Palladius". He then calls Palladius "in the main at least, reliable". The line's own source pointer still cites Palladius, Lausiac History III, but the text no longer mentions him. Palladius's other version is still in open, but this line has lost what the editor's doubt is about.

Restore HEAD's clause (card goes from 110 to 116 words):

> Palladius tells her story differently, and the editor says he cannot judge which details are true.

Optional, and closer to the note (card at 120): "Palladius tells her story differently, and the editor says he cannot judge the exact truth of the details Palladius adds."

### 4. alx.quote.clement-schoolmaster: four changes

(a) historians_conclude, ambiguous subject. In "The editor says Clement uses the word 'justified' loosely, and knows no justification apart from Christ's merits", the subject of "knows" can be read as the editor. In Elucidation VI (anf02 31722-31738) it is Clement who "has no idea of any justification apart from the merits of Christ".

(b) open, "nearby" dropped. "Justified by philosophy" is not in the quoted passage (I.5, anf02 27877-27895). It is at the end of I.4, line 27873, which is the line the open pointer cites. Without "nearby", the line implies the phrase is in this quote.

(c) source_says, connective changed. Clement writes "Perchance, too, philosophy was given to the Greeks directly" (anf02 27890). That adds a possibility. The new "God caused it by consequence, or 'Perchance' gave it directly" turns it into an either/or.

Restore (a), (b) and (c) together, with "headed" dropped from setting as the offset (card goes from 120 to 119 words):

> setting: Stromateis I, the chapter 'Philosophy the Handmaid of Theology'.
>
> source_says: Before the Lord came, philosophy was necessary to the Greeks for righteousness; now it trains those who reach faith by demonstration. God caused it by consequence, and 'Perchance' also directly, a schoolmaster toward Christ as the law was for the Hebrews.
>
> historians_conclude.text: The editor says Clement uses 'justified' loosely and that he knows no justification apart from Christ's merits.
>
> open: The editor flags his nearby 'justified by philosophy' as long debated.

(d) reads_differently_today, a claim lost. HEAD said the paidagogos "walked a child to school and kept him in line". The disciplinary role ("kept him in line") is the point of the Galatians 3:24 image, and no other line on the card says it. The log calls the cut a restatement, but it is not one. The exact text to restore is below. It adds 4 words, and after (a) to (c) the card has 1 word of room. So it cannot go back without another cut or a ceiling exception. **Decision needed:** accept the loss, find a 3-word cut elsewhere, or restore it under a waiver.

> reads_differently_today: 'Schoolmaster' renders paidagogos: the household guardian who walked a child to school and kept him in line, not a teacher.

"Clement," dropped from setting is acceptable, because the name stays in historians_conclude and whose_view. The cut of the philosophy/law sentences from historians_conclude is sound, because source_says carries them.

### 5. alx.quote.a-doctrine-they-would-not-have-taught: source_says (referent lost)

Now: "The disciples' dangerous preaching shows they did not invent it." The nearest antecedent of "it" is Jesus' public death. Origen's point is that they did not invent the resurrection, and the resurrection is named only in setting.

Restore (card goes from 119 to 120 words):

> Jesus died in public, so he could not slip away like legendary heroes. The disciples' dangerous preaching shows they did not invent the rising.

### 6. alx.quote.demetrius-accused-him-bitterly: open and historians_conclude (minor)

The open line dropped the limit "'human weakness' is Eusebius's reading." The substance survives elsewhere on the card: historians_conclude attributes the phrase to Eusebius ("Eusebius says") and gives McGiffert's doubt, and whose_view calls the account partisan. So no claim is lost. The limit is now implicit, not stated. Restoring it adds 5 words (to 124). Not required.

"Charged only the boyhood deed" is awkward because "charge" wants a person as its object, but it can be read. An optional fix is "accused him only of the boyhood deed" (+2 words, which would need an offset).

### 7. alx.quote.no-sun-no-moon-no-sky: reads_differently_today (minor grammar)

"he does not call it false, only written to be read on several levels" is elliptical. Optional, at the same word count: "he does not call it false, but written to be read on several levels."

## Cards and means that pass

No claim lost, no meaning changed, grammar sound:

- alx.quote.appointed-by-the-fathers-to-be-read
- alx.quote.athanasius-death-trampled-down
- alx.quote.athanasius-fountains
- alx.quote.athanasius-made-god
- alx.quote.clement-new-song
- alx.quote.clement-possessions
- alx.quote.couches-and-trenchers-and-bowls
- alx.quote.gregory-spark
- alx.quote.origen-scripture-senses
- alx.quote.timothy-ordinary-questions
- alx.story.arsinoite-conference
- alx.story.didymus-meeting
- alx.story.john-young-robber
- alx.term.methexis use_note.means
- pahc.witness.god-and-argument use_note.means
- syr.dw.failures use_note.means

Notes on two of these:

- **athanasius-made-god:** HEAD's historians_conclude already carried Robertson's 2 Peter 1:4 / Irenaeus / Origen link and Clement's 'how man may become God'. Cutting the same echo from whose_view therefore loses nothing.
- **didymus-meeting:** the four meetings and the blindness from age four are in source_says, and setting names Palladius. The Documented rating still fits the attributed claim by Theodoret's editor.

## Outside this pass's log

Two source records gained a `shelf_row` field: alx.source.athanasius-apologia-contra-arianos and syr.source.aphrahat-demonstrations-parisot. Two engine tests also changed their cut counts: engine/m4/tests/test_live11_fixes.py and test_live11_retest_fixes.py. None of these is logged in a "Fit-to-gate pass (cosmetic)" section, and none is a wording change. This review did not assess them. They need to be logged where they belong.
