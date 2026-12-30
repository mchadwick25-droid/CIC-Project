# don.dw.room-for-dissent: full read, 2026-12-20 (part 1)

Sentences read: 36 | supported+fair: 28 | stretch: 2 | unsupported: 2 | contradicted: 2 | false limit: 2 | rests on unvendored/editor: 0 | changed: 10 | held: 1

Fields read: text, positions, tensions, use_note.means, use_note.not_for. `use_note.status` reviewed to provisional.

## Changes
1. `text`. OLD: "There were two rooms for doubt among us, and both are worth seeing." NEW: "Here are two rooms for doubt among us, and both are worth seeing." Class: stretch (universal count).
2. `text`. OLD: "It is reported that a council of ours condemned him, and he was never taken back." NEW: "It is reported that a council of ours condemned him. We cannot tell you that he was ever taken back." Class: unsupported (open items OG-31, OG-33). Passage: Contra ep. Parm. I.1.1, cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt, lines 2125-2187 ("postea uero etiam concilio eorum perhibent esse damnatum"; nothing on his later standing). Locus of the existing contra-epistulam-parmeniani entry given these lines.
3. `text`. OLD: "The night before he faced the proconsul, one of our martyrs saw the wine in his cup take the shape of a crown shining with blood and light. After the beating he dreamed he fought the emperor himself and was crowned by a bright youth. Another was shown a cup, a crown and a palm" NEW: "The day before he faced the proconsul, one of our martyrs saw the wine in his cup take the shape of a crown shining with blood and light. After his beating, his companion dreamed he fought the emperor himself and was crowned by a bright youth. A third was shown a cup, a crown and a palm". Class: contradicted (the old text gave both visions to one man). Passage: Macrobius's letter, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt: the cup is Maximianus's, "pridie" at a meal with brethren, "ecce protinus se corona descendens intra calicis oras infudit ... splendido sanguineoque colore" (lines 1462-1474); the dream of fighting the emperor's men and then the emperor, the eye torn out and the crown from a bright youth is Isaac's, in prison after his beating (lines 1626-1693; "consummato Isaac", line 1697). The `don.story.macrobius-letter` telling gives the dream to Isaac too. Also "night before" to "day before" (unsupported; "pridie"). Locus of the passio-isaac entry rewritten with lines.
4. `text`. OLD: "What our enemies wrote down does not keep fear, wavering or quiet leaving. What we have of our inner weather is vindication and defiance, and we have it because it sits in the martyr texts our own people wrote." NEW: "What our enemies wrote down keeps little of fear, wavering or quiet leaving among us. What we can give you of our inner weather is vindication and defiance, from the martyr texts our own people wrote." Class: false limit and archivist wording. Passage: Letter 185 (The Correction of the Donatists) ch. 4, section 16, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 19491: "the greater number, though equally convinced, and though desirous to do the same, yet dared not make enemies of these men". Also On Baptism V.5.6, lines 12744-12745 ("many ... strive with many secret efforts"). New `sources` entry `don.source.augustine-correction-of-the-donatists` (license public-domain, as in `don.figure.augustine`).
5. `positions[0]`. OLD: "our own founding council put the purity question to itself, could not answer it, and agreed to reserve the matter to the Lord rather than finish it" NEW: "the bishops at Cirta, among them our first leaders, put the purity question to themselves. They could not answer it, and they agreed to reserve the matter to the Lord rather than finish it". Class: stretch (the council of 305 founded nothing). Passage: Optatus I.14, cic/texts/optatus_against-the-donatists.txt, line 183 ("whom we shall soon show to have been the first leaders of your schism"). New `sources` entry `don.source.optatus-against-the-donatists` (license public-domain). A first wording ("who would later lead us") failed the horizon gate and was replaced.
6. `positions[1]`. OLD: "'there was room among us to go on arguing a case against the leadership and no room to prevail: our one dissenting interpreter was rebuked, refused to recant, refused to leave, and was cut off without ever being received back'" NEW: "there was room among us to go on arguing a case against the leadership and, in one case we can show, no room to prevail. A dissenting interpreter of ours was rebuked, did not recant and did not leave. He is reported condemned, and we cannot say he was ever received back". Class: unsupported ("cut off without ever being received back"; "our one dissenting interpreter", a limit), as change 2.
7. `tensions[0]`. OLD: "the doubt and wavering of ordinary members is structurally absent from our record, because what survives was kept by opponents who had no reason to preserve it" NEW: "we can tell little of the doubt and wavering of ordinary members. Much of what is told of us was written by opponents, who had no reason to keep it". Class: false limit (change 4's passages) and archivist wording.
8. `use_note.status`: reviewed to provisional.

## Checked and left as it is
- The Cirta scene in `text`: Optatus I.14, line 183 (questioned by Secundus, "acknowledged that they had been Betrayers", Purpurius's taunt, the muttering, advice from Secundus the Less, the three unaccused, "reserved to the Lord", "Sit down all", "Thanks be to God"). Left; "founding bishops" in `text` is fair (Optatus calls them the first leaders).
- Tyconius: "worked out from Scripture that the church is spread across the whole earth" (Contra ep. Parm. I.1.1, "omnibus sanctarum paginarum uocibus circumtunsus euigilauit et uidit ecclesiam dei toto terrarum orbe diffusam"); "told by our own bishop at Carthage never to preach it again" (Parmenian's warning "ne facere auderet"; Parmenian holds Majorinus's chair at Carthage, Optatus I.15, line 191); "He did not go over to the other side" (De doctrina III.30, npnf102 line 53019, "although himself a Donatist"). Left.
- Marculus's cup, crown and palm during the fast at Novapetra: monumenta lines 1049, 1108-1121.
- `tensions[1]`, `tensions[2]`, `use_note.means`, `not_for`: true as they stand.

## Held claims
- "he was never taken back" (no passage; Petschenig, npnf102, Burkitt, npnf104 searched).

## Confidence
None.

## Removed body (verbatim)
```
Closes F1-P. Three of the cell's four variants have real documented
ground in this compilation, which is why this is a witness and not an
honest limit: `don.story.council-of-cirta` answers "was there room for
doubt", `don.story.tyconius-condemnation` answers "what did you do when
you couldn't believe what your own church taught", and
`don.story.macrobius-letter` plus `don.story.passio-marculi` answer
"could God be felt and experienced".

The fourth variant ("I was baptised years ago and I am the same person")
is deliberately NOT answered with a reassuring saying: nothing in
`records/don/` records what a washing felt like afterward, and
`don.core.donatism`'s second `thin_topics` entry names exactly this
absence. The closing movement states that absence in the voice rather
than filling it.
```

## Not settled
- Source record scope: the Tyconius paragraph rests on Contra ep. Parm. I.1, which the world file holds to presence only; this record already cites it.
- The `optatus-appendix-of-documents` entry for "the Acts of the Council of Cirta" is left; the vendored translation tells the scene in Optatus I.14, and I did not find the Cirta acts in its appendix.
- `use_note.not_for[3]` ("a claim about Tyconius's argument or the Maximianist schism as internal quarrels") reads oddly against the record's own Tyconius paragraph. Left.
- Dates: "the next century"; `use_note.years` 311-411. Left.

## Possible widening for the project lead
None.

## Round 1 review fixes
Review: don_full_read_review_round1_part1_2026-12-20.md (also parts 3, 12 and 15, which name this record for the same Tyconius and dream faults).

- B5, applied as worded. `text` paragraph 3. OLD: "He did not recant. He did not go over to the other side either. He kept saying it from inside." NEW: "He did not go over to the other side." Passage: Contra ep. Parm. I.1, cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt, lines 2125-2187 ("sed tamen Donatistam", line 2131; "et Parmenianus quidem primo eum per epistulam uelut corrigendum putauit; postea uero etiam concilio eorum perhibent esse damnatum", lines 2183-2184). No line says he did not recant or went on saying it.
- B6, applied as worded. `positions[1]`. OLD: "there was room among us to go on arguing a case against the leadership and, in one case we can show, no room to prevail. A dissenting interpreter of ours was rebuked, did not recant and did not leave. He is reported condemned, and we cannot say he was ever received back". NEW: "there was room among us to argue a case against the leadership and, in one case we can show, no room to prevail. A dissenting interpreter of ours was rebuked and did not leave. He is reported condemned, and we cannot say he was ever received back". Passage: as B5; "cum uehementer copioseque dissereret" (line 2149).
- B7, applied as worded. `text` paragraph 4. OLD: "After his beating, his companion dreamed he fought the emperor himself and was crowned by a bright youth." NEW: "His companion Isaac had dreamed, before his own end, that he fought the emperor himself and was crowned by a bright youth." `sources` passio-isaac-et-maximiani locus. OLD: "Isaac's dream in prison of combat with the emperor and the crowning (... lines 1462-1474 and 1626-1693)". NEW: "Isaac's dream of combat with the emperor and the crowning (... lines 1462-1474 and 1626-1727)". Passage: cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, line 1628 ("statim martyrii consummavit effectum"), lines 1652-1655 ("ut et in ipsa revelatione propemodum quod passus ejus (in Corb. passurus) fuerat ante jam passus sit. Nam cum quietis sopore paululum teneretur, videbatur sibimet cum ministris Imperatoris habere certamen"), line 1691 ("Juvenis mirae claritudinis visus est triumphare, et coronam ... capiti ejus imponere"), lines 1726-1727 ("visionis pervenit ad metam, et iteravit postmodum faciendo quod viderat"). The range now runs to the vision's end.
- N6, applied as worded. `text` paragraph 2. OLD: "In the first, our own founding bishops sat at Cirta and were asked straight out". NEW: "In the first, the bishops at Cirta, among them our first leaders, were asked straight out". Passage: Optatus I.14, cic/texts/optatus_against-the-donatists.txt, line 183 (the first leaders of the schism). Now matches `positions[0]` and don.dw.forgiving-a-man-and-trusting-a-hand.
- Matter 16 (brief), applied in my own words. `text` paragraph 4. OLD: "A third was shown a cup, a crown and a palm while he fasted at Novapetra". NEW: "A third told of being shown a cup, a crown and a palm while he fasted at Novapetra". Passage: Passio Marculi, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 1105-1108 ("quid ei divinitus esset ostensum, In gaudium praesentium fratrum fideli sermone patefecit. Videbam, inquit, tria haec mihi munera"). The vision is his own report; OG-42 bars telling it as fact.
- Checked and left: "He was told by our own bishop at Carthage never to preach it again" (Parmenian's see rests on the NPNF editor, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml lines 10260 and 10813; not raised by the review; the warning itself is lines 2185-2187). Left as it stood before this pass; listed for the lead.
- Parts 3 and 15 asked for "did not recant" out of lines 78 and 100: done by B5 and B6. Part 12 notes the dream is now Isaac's: confirmed.
- Body: already empty. Confidence: none changed. `divergence_note` ("reaches us") not edited (rule).
