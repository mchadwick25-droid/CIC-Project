# Review 2: the brief review. Danubian Latin Christianity (`danubian-latin-christianity`)

Kind: tradition (`kinds/tradition.md`); sample read: the Lutheran Wittenberg narration the kind kit names. Draft: `danubian-latin-christianity.brief.txt`, 777 words.

## Verdict: READY WITH FIXES

Provisional verdict, after one hearing: a strong, well-sourced story with a real scene at each end and a sharp Aquileia exchange. It needs exact changes in the opening, the creed paragraph and the close of the connection, plus one false belief about who was bishop of Sirmium in 381.

- **Test lines (bar 10).** Who they were: yes, the Latin churches of the middle Danube, with their martyrs, readers and bishops. What happened to them: yes, persecution, then a quarrel in which their bishops were deposed and condemned. What their faith was about: yes, Scripture read aloud and argued over, and whether the Son is eternal with the Father and shares his being. Why the connection matters: only thinly. "Went on in Jerome's revision" never says whom the commentary reached, and the listener's read confirms it (B8).
- **Does it hold to the end (bar 20).** Yes. The one place the thread slips is the substance sentence in the creed paragraph (B4).

## Keep

1. The opening scene: the children at his feet, "sacrifice for their sake", and Q1, then the prayer at the bridge over the Sava.
2. Pollio as the reader "whose office was to read the divine word aloud to the people". It carries the essence's Scripture thread through a person.
3. Aquileia from both sides: Palladius's charge credited to him, Ambrose's answer, Arius's letter, and Q3 "I have never seen Arius, and I do not know who he is."
4. "Jerome says openly that he cut the thousand-year reign" (keeps the Do not say against "quietly").
5. The Niceta close with Paulinus's "make Christ resound with a Roman heart", credited, on the Danube church itself.

## Source check

Every sentence checked once against its line (36 sentences). **HELD: 35. NOT HELD: 1.**

- **NOT HELD (bar 1).** "The governor of Pannonia ordered Irenaeus, bishop of Sirmium, to sacrifice, to offer incense to the gods as the emperors commanded."
  Source: GEB 8239, 8243-8244 ("sacrifica diis"; "Clementissimi principes iusserunt aut sacrificare"); GEB 8336 ("immola", sacrifice a victim). No held line names incense. The outline's gloss is "incense or a victim", and the brief keeps only the half the source never says.
  Change: "to offer incense to the gods" → "to make an offering to the gods".

Two sentences that are HELD on their sources still block on craft or false belief: the "So both sides kept" recap (bar 13, B6) and "The bishop of Sirmium then cursed" (bar 22, B7).

**The heart.** It is the right heart. The record shows these churches through their martyrs' accounts, Victorinus, and bishops on both sides who argued from Scripture (E1-E43), and the heart is told as those acts. The essence is told plainly, but it finishes at about word 177 (about 71 seconds), because the opening runs six sentences. B2 brings it to about word 160.

## Craft check

- **10 The test.** NOT MET: why the connection matters. "Victorinus's commentary went on in Jerome's revision" (B8).
- **11 Essence.** NOT MET: the essence ends at about word 177 (B2).
- **12 Opening.** NOT MET: six sentences, the last only a credit, "So says the account of his death, one of the stories these churches kept of their own martyrs." It is one moment from the record, the name comes in at once, and who and where come by the first sentence. Only its length fails (B2).
- **13 Once, in order.** NOT MET: "So both sides kept these bishops' words, Hilary and Athanasius to answer them, Maximinus to defend them." This retells Hilary's copying (para 5) and Maximinus's copying (para 6) (B6).
- **14 A story.** MET.
- **15 Explain it.** NOT MET in three places:
  - "opposed Athanasius of Alexandria" (B3).
  - "wrote from Singidunum to Germinius himself", with its reason left out (B5).
  - "which Nicaea had used", where Nicaea is never said to be a council (B4).
- **16 Its own voice.** MET.
- **17 A tell.** NOT MET: the stock how-we-know sentence quoted under 12 (B2). There are no dashes, stock words, "not X but Y" turns or moral close.
- **18 Names.** MET. Everyone named acts, links, or dates a reign.
- **19 Ending.** MET: Niceta and Paulinus's line, on the Danube church.
- **20 The thread.** NOT MET: "Since Scripture does not use the word and it is beyond human understanding, it said, no one should speak of the Son's substance, which Nicaea had used to say the Son shares the Father's very being." (B4)
- **21 Plain words.** MET. Every Words to explain item is glossed at first use or left out. The profile reads grade 8.5 and reading ease 72.1 with names left out, so it passes.

**Tool warnings, judged.** `check_brief_craft.py` lists 7 lines. Its six "names a source" lines (s6, s15, s16, s24, s26, s33) are credits Part 1 requires: Jerome for a view and for praise, Palladius for his charge, Jerome for his revision. The exception is s6, which blocks as a tell. "As the creed of Ariminum had it" is the letter's own appeal. s31, the Maximinus sentence at 38 words, is one followable chain, so it is a warning, not a finding.

## Readers' findings

The rulings are in `Review_Rulings.json`: 9 findings, 6 upheld and 3 not upheld.

- Scan "opposed Athanasius of Alexandria" (15): **upheld** (B3).
- Scan "the Western bishops at Sardica deposed them for spreading false teaching" (15): **not upheld**. The reason is told as the Western letter gives it (HIL 11808-11811), and that line names no doctrine.
- Scan "So both sides kept these bishops' words" (1): **not upheld**. The sources hold it. The sentence goes anyway on bar 13 (B6).
- Scan "Then, in 366, ... to Germinius himself." (15): **upheld** (B5).
- Listener test line, why the connection matters (10): **upheld** (B8).
- Listener bare, Sardica (15): **not upheld**, as for the scan finding.
- Listener bare, Athanasius (15): **upheld** (B3).
- Listener tell, "So says the account of his death ..." (17): **upheld** (B2).
- Listener thread, the substance sentence (20): **upheld** (B4).

## Blocking findings and exact changes

- **B1 (bar 1).** "to sacrifice, to offer incense to the gods as the emperors commanded." → "to sacrifice, to make an offering to the gods as the emperors commanded."
- **B2 (bars 11, 12, 17).** Delete "So says the account of his death, one of the stories these churches kept of their own martyrs." Then change "At Cibalae the same governor questioned Pollio," → "At Cibalae, in another of the accounts these churches kept of their own martyrs, the same governor questioned Pollio,".
- **B3 (bar 15).** "opposed Athanasius of Alexandria," → "brought charges against Athanasius, bishop of Alexandria," (N204 24718-24719: "laid many grievous charges against the Bishop Athanasius"). Give the charges no content (outline beat 3).
- **B4 (bars 20, 15).** Replace "Since Scripture does not use the word and it is beyond human understanding, it said, no one should speak of the Son's substance, which Nicaea had used to say the Son shares the Father's very being." with "It said no one should speak of the Son's substance. The council of Nicaea had used that word to say the Son shares the Father's very being, but the creed said Scripture does not use it and it is beyond human understanding." (N209 7957-7964; X8)
- **B5 (bar 15).** "Then, in 366, Valens, Ursacius and two others wrote from Singidunum to Germinius himself." → "Then, in 366, Valens, Ursacius and two others wrote from Singidunum to Germinius himself, because reports said he taught that the Son is like the Father in all things." (HIL 13572-13573, 13618-13624)
- **B6 (bar 13).** Delete "So both sides kept these bishops' words, Hilary and Athanasius to answer them, Maximinus to defend them." The paragraph then begins "Victorinus's commentary went on ...".
- **B7 (bar 22).** "The bishop of Sirmium then cursed whoever does not confess" → "Sirmium now had a bishop on Ambrose's side, and he cursed whoever does not confess". The listener has just heard Germinius as "its bishop", so "The bishop of Sirmium" leads them to believe Germinius cursed his own side. In fact it was a later bishop, sitting with Ambrose (KAU 15029-15032; S2, E34).
- **B8 (bar 10).** After the sentence ending "and kept the rest.", add: "Jerome also offered Victorinus's commentary on Matthew, beside Hilary's, as proof of how the Latins of earlier days had studied Scripture." (N203 49809-49814; outline What came of it 3, I3)

**Do not say line to add to the outline** (B7, the outline gave "the bishop of Sirmium" by role with no warning):
- "the bishop of Sirmium" at Aquileia, with nothing to show he is a later bishop than Germinius → "Sirmium now had a bishop on Ambrose's side" (KAU 15029-15032; E34). He is not Germinius.

## Notes (optional for the reviser)

1. **Length.** The draft is 777 words against the approved 675, and B2-B8 add about 20 net. If the reviser wants to come closer, three cuts are available: Secundianus by name (to "a fellow bishop", already the outline's option), Ambrose's answer about the prefect of Italy, and "It also said the Father is greater." None of these is a finding.
2. **Victorinus's rule.** "On the Apocalypse" may not tell a newcomer that it is a book of the Bible. "On the Apocalypse, the Bible's last book, he gave a rule:" would settle it. Part 1 also allows a plain sense beside Q2 (that the book does not run in time order, and goes back to tell the same times again), which would help it land on one hearing.
3. **The Maximinus sentence** (38 words) would sit easier as two sentences at "line by line."
