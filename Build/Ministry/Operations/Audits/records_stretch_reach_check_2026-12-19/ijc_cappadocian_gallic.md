# Reader check: ijc, cappadocian, gallic (no-spend, read-only)

Method: each record's `text` was split into sentences, and `positions`, `tensions` and `use_note.means` were added as one item each. Every item was judged against vendored text read at the line numbers given. Absence claims ("we never wrote X") count as UNCHECKABLE unless a vendored passage contradicts them. "fair" below means SUPPORTED or FAIR SYNTHESIS. File abbreviations:
- NPNF202 = cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml
- NPNF201 = cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml
- NPNF214 = cic/texts/npnf214_seven-ecumenical-councils.xml
- NPNF212 = cic/texts/npnf212_leo-great-gregory-great.xml
- NPNF209 = cic/texts/npnf209_hilary-poitiers-john-damascus.xml
- NPNF208 = cic/texts/npnf208_basil-letters-select-works.xml
- NPNF205 = cic/texts/npnf205_gregory-nyssa-dogmatic-treatises.txt
- NPNF211 = cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml
- NPNF105 = cic/texts/npnf105_augustine-anti-pelagian-writings.xml
- SALV = cic/texts/salvian_on-the-government-of-god_sanford1930.txt
- EUN = cic/texts/eunomius_first-apology_whiston1711.txt

---

## ijc.dw.baptism-threshold
- items: 21 (text 16, positions 2, tensions 2, means 1) | supported+fair: 13 | stretch: 2 | unsupported-specific: 2 | contradicted/false-limit: 3 | uncheckable: 1
- loci: precise 2 (Sozomen VII.4, Eusebius VC IV.61-64, both chapter-level and resolved) / vague 0; unvendored sources: 0; body commentary: yes (and it is about another topic: Leo's Sermons IX-X and the end-times question, apparently pasted from a different record); confidence overstated: yes (verified-direct/A, but the dates, the interval counts and the Ambrose claim are in neither cited locus)

Flagged items:
1. "If you mean a felt inward rebirth, that is not what we pointed to." **CONTRADICTED**. The cited locus itself describes the felt rebirth. NPNF201 VC IV.62, lines ~67818-67823: "Thus was Constantine the first of all sovereigns who was regenerated and perfected ... he rejoiced in spirit, was renewed, and filled with heavenly light: his soul was gladdened by reason of the fervency of his faith". IV.63 (~67836-67838): "Now I know that I am truly blessed: now I feel assured that I am accounted worthy of immortality". The source does use rebirth language ("regenerated") for the inward experience.
2. "We did not write how it felt." **FALSE-LIMIT**. Same passage. Sozomen also has it: NPNF202 line ~30665, "After the ceremony he was filled with joy, and returned thanks to God."
3. Tension: "what crossing felt like is mostly unrecorded". **FALSE-LIMIT (softened)**. For the record's own central case it is recorded (see item 1).
4. "Theodosius was baptized during an illness early in his reign, in 380, within two years of taking power and fifteen years before his death." **UNSUPPORTED-SPECIFIC**. The cited Sozomen VII.4 (NPNF202 lines 40582-40587) gives no date: "He fell ill while in this city, and after receiving instruction from Ascholius, the bishop, he was initiated, and was soon after restored to health." The year 380 appears only in the uncited Socrates V.6 (NPNF202 line ~14968: "the fifth consulate of Gratian, and the first of his own. 380 a.d."). No source I read gives "two years" or "fifteen years".
5. "Ambrose went from baptism to a bishop's chair in about a week, the exception that shows how much weight the rule carried." **UNSUPPORTED-SPECIFIC**, plus an interpretive stretch. Ambrose is in neither cited locus. The uncited Sozomen VI.24 (NPNF202 lines ~38938-38940) says only: "They exhorted him to be baptized, for he was still uninitiated, and begged him to receive the priesthood." No interval is given.
6. "He rose from that washing an emperor now formally inside the Church's discipline, which is exactly where a bishop could later reach him." **STRETCH (added causal link)**. This anticipates a later episode (Ambrose and Theodosius) that no cited locus contains.
7. Position: "an emperor's baptism changed his standing before the church's discipline - the threshold had institutional teeth". **STRETCH**, the same link as item 6.
- Uncheckable: the tension "deferred baptism sat oddly beside infant practice growing elsewhere" (not located in the cited loci).
- Fair, with a note: "Eusebius ... is the only one who tells why he waited." This is consistent with what I read: Socrates I.39 (NPNF202 5560-5567) and Sozomen II.34 (NPNF202 30660-30665) give no reason.

## ijc.dw.room-for-hesitation
- items: 18 | supported+fair: 15 | stretch: 1 | unsupported-specific: 0 | contradicted/false-limit: 0 | uncheckable: 2
- loci: precise 1 (Socrates I.8) / vague 1 (Hilary "De Synodis", whole work); unvendored: 0; body commentary: yes (a short process note); confidence overstated: mildly (A/verified-direct with one whole-work locus)

Flagged items:
1. "But refusing the enforced confession could cost a man his position, under any of this era's governments." **STRETCH (universality "any")**. NPNF202 lines 2962-2966 support "could cost": "an edict of the emperor sent Arius himself into exile, together with Eusebius and Theognis and their followers". That passage covers one settlement. "Any of this era's governments" goes past it.
- Uncheckable: "A private believer's quiet doubt is something none of us wrote down", and the matching tension (absence over the whole corpus).
- Supported core: NPNF202 lines 2971-2978: "who had held aloof for a short time, after mature consideration ... with an explanation of the word homoousios, that no one might impugn his motives on account of his previous hesitation." "Serious men confessed differently" is fair against Hilary's survey of rival creeds (NPNF209 ~8200-8212, 8640-8645).

## ijc.dw.jesus
- items: 17 | supported+fair: 12 | stretch: 2 | unsupported-specific: 1 | contradicted/false-limit: 0 | uncheckable: 2
- loci: precise 3 (named short documents, all located: Nicene creed NPNF214 2405-2414; Chalcedon Definition NPNF214 20280-20298; Tome NPNF212 5270-5277, 5361-5371, 5489-5491) / vague 0; unvendored: 0; body commentary: yes (a companion-quote note); confidence overstated: no

Flagged items:
1. "To us, Jesus was the one the whole argument was about, and the argument itself was our devotion." **STRETCH (unsupported characterization)**. No cited text equates the argument with devotion.
2. "We wrote definitions, the way people write what they are prepared to be exiled over." **STRETCH (added causal link)**. None of the three cited loci mentions exile.
3. Tension: "for two reigns the empire's own church preferred 'like the Father', and the word ... was resisted by men present when it was chosen". **UNSUPPORTED-SPECIFIC (by cited loci)**. None of the cited loci gives "two reigns". The hesitation at the council is true, but it is in the uncited Socrates I.8 (NPNF202 2971-2978).
- Uncheckable: "We did not write devotional memoirs about Jesus", and the tension on ordinary hearts.
- Supported example: Leo, NPNF212 5489-5491: "perilous to have believed the Lord Jesus ... only God without man, or only man without God".

---

## cappadocian.dw.psalms-teach-the-singer
- items: 10 | supported+fair: 2 | stretch: 8 | unsupported-specific: 0 | contradicted/false-limit: 0 | uncheckable: 0
- loci: precise 0 / vague 2. Neither source is a source record. One is a term record, whose own verification_state is `named-not-rechecked`; the other is the world core's `formation_logic` field (project wording). Unvendored: 0 at the root (Basil is vendored in NPNF208). Body commentary: yes. Confidence overstated: yes (verified-via-authority/B on loci that are project paraphrases, not text locations)
- Closest vendored support, which the record does not cite: Basil, Homily on Psalm 1, as quoted in the NPNF208 prolegomena, lines 4935-4940: "that those who are boys in years ... while they seem to be singing, may in reality be carrying on the education of the soul ... the sayings of the Psalms are sung in our houses and travel with us through the streets". Also Letter CCVII, NPNF208 lines 37290-37296: "divided into two parts, they sing antiphonally with one another, thus at once confirming their study of the Gospels".

Flagged items:
1. "For someone confused or bored by scripture, we would not counsel trying harder at reading." **STRETCH (added contrast)**. Letter CCVII presents singing as confirming "their study of the Gospels", not as replacing reading.
2. "What worked for most of us was reception before analysis." **STRETCH (frequency "most of us")**. The formula comes from the project's world core, not from a source.
3. "The psalms were sung so many times, at fixed hours, that they came to interpret the singer rather than waiting to be interpreted - understanding built slowly on top of repetition, not the other way round." **STRETCH**. The formula "interpret the singer" is not in any vendored text I searched (grep over cic/texts). Fixed hours and repetition are fair (Basil's hours, NPNF208 ~5855-5859; Letter CCVII).
4. "That was not a lesser path than the treatise-reader's path." **STRETCH (ranking)**.
5. "For most of us it was the only path there was, and we did not treat it as second-best." **STRETCH (universality; literacy not sourced)**.
6. Position 1, "reception before analysis was how most of us were formed". **STRETCH (frequency)**.
7. Position 2, "treated as real theological education, not a lesser substitute". **STRETCH (ranking)**. The source says "education of the soul"; the comparison with treatises is added.
8. use_note.means, "most believers' real scriptural formation". **STRETCH (frequency)**.

## cappadocian.dw.reading-scripture
- items: 16 | supported+fair: 6 | stretch: 6 | unsupported-specific: 1 | contradicted/false-limit: 0 | uncheckable: 3
- loci: precise 0 / vague 3 (two term records, plus the Hexaemeron locus given as a paraphrase; I located that passage myself); unvendored: 0; body commentary: yes (it admits the Hexaemeron half is "general scholarly knowledge ... not a verbatim claim"); confidence overstated: no as stated (B/via-authority), but the psalm half carries the same unsourced formula as the record above

Flagged items:
1. "Most of us could not read at all." **UNSUPPORTED-SPECIFIC**. No source located on literacy.
2. "So scripture reached us first as something sung, not something opened on a page." **STRETCH (causal link built on item 1)**. Partial support: NPNF208 4939-4940, "sung in our houses and travel with us through the streets".
3. "The psalms were repeated so many times in our worship that they came to interpret the singer, we said." **STRETCH**. This is presented as the world's own saying ("we said"), but it is not located in any vendored text.
4. "The singer did not wait to interpret them." **STRETCH** (same formula).
5. "For most believers, that was the real theological education a treatise could never reach." **STRETCH (ranking/contrast)**.
6. Position 1, "for most believers ... the actual, repeated theological education". **STRETCH**.
7. use_note.means, "Most believers met scripture as sung psalms". **STRETCH (frequency)**.
- Supported: the Hexaemeron sentences. NPNF208 21345-21352: "There are those truly, who do not admit the common sense of the Scriptures, for whom water is not water ... For me grass is grass". Lines 21404-21412: Scripture is regulated "in view of the edification and the making perfect of our souls ... who, giving themselves up to the distorted meaning of allegory ...". The knowing-God sentences: Ep. CCXXXIV, NPNF208 40272-40276.
- Uncheckable: the two canon-list sentences and the matching tension. No Cappadocian canon list was located in the English vendored volumes (I searched NPNF207 and NPNF208). The Greek corpus was not checked, so this may be a false limit.

## cappadocian.dw.doubt-and-unfinished-growth
- items: 19 | supported+fair: 15 | stretch: 1 | unsupported-specific: 0 | contradicted/false-limit: 0 | uncheckable: 3
- loci: precise 0 / vague 3 (all term records with paraphrase loci; I resolved them myself); unvendored: 0 at the root; body commentary: yes; confidence overstated: no (C, with an honest divergence note)

Flagged items:
1. "It means that staying unfinished was never, for us, proof that nothing had happened." **STRETCH (universality, and an application no source makes)**. Gregory's teaching is about the creation and soul ever advancing: NPNF205 lines 18783-18787, "never halts at what it has reached ... it never ceases, in Paul's phrase, 'reaching forth to the things that are before'". Nothing applies it to baptism. Saying "never, for us" also undoes the record's own one-author caveat.
- Uncheckable: "Our rules asked a believer not to waver over the Lord's words. That was the struggle of faith." No locus is cited, and "waver" is not found in NPNF208. Also uncheckable: "Not all of us taught it."
- Supported:
  - Overconfidence as the danger: Ep. CCXXXIV.2, NPNF208 ~40280-40283: "If you say that you know His essence, you are ignorant of Himself."
  - Eunomius's claim: EUN line 42, "he must himself be the Unbegotten Substance". The "knows himself" paraphrase is attested in NPNF202 12515-12516: "God knows no more of his own substance than we do".
  - "Love itself running out": NPNF205 39577-39578, "in the Beautiful no limit is to be found so that love should have to cease" (On the Soul and the Resurrection; not the cited locus).

---

## gallic.dw.christ-in-the-beggar-and-the-guest
- items: 28 | supported+fair: 22 | stretch: 0 | unsupported-specific: 2 | contradicted/false-limit: 0 | uncheckable: 4
- loci: precise 3 (Conf. XIII.7/17, Vita II and Comm. ch. 1, all at stated lines, confirmed) / vague 5 (story, quote, term and figure records with quotation-only loci; the cloak and guest passages were resolved by me); unvendored: 0; body commentary: yes (a loci log); confidence overstated: no

Flagged items:
1. "He did not ask them what they were." **UNSUPPORTED-SPECIFIC**. NPNF211 Inst. V.24, lines 21017-21021: "when we asked why the daily fast was thus ignored ... one of the elders replied ... receiving Christ in you I ought to refresh Him but when I have sent you on your way". The guests are Cassian and Germanus, monks he is escorting. Nothing says he did not ask who they were. "At his door" is also slightly embroidered.
2. Position 1, "the guest received as Christ ... without being asked who he is". **UNSUPPORTED-SPECIFIC**, the same as item 1.
- Uncheckable (absence): "We have one story of coming to believe", "Cassian never told how he came to believe", "The one private word about Christ that we hold is Martin's", and position 4.
- Caution (marked fair): "he told a Christ in purple that he would believe only in one who showed the wounds". In NPNF211 1795-1813 the figure is the devil posing as Christ ("Martin ... might understand it was the devil"). The record's wording keeps the disguise without saying so.
- Supported example: the cloak, NPNF211 770-802: "recognized that a being to whom others showed no pity, was, in that respect, left to him ... he had a vision of Christ arrayed in that part of his cloak".

## gallic.dw.laughed-at-and-reported
- items: 28 | supported+fair: 21 | stretch: 3 | unsupported-specific: 0 | contradicted/false-limit: 0 | uncheckable: 4
- loci: precise 8 (lines given; all checked, matching) / vague 4 (story records and term.grace); unvendored: 0; body commentary: yes (a loci log); confidence overstated: no

Flagged items:
1. "Most emperors in our day were Christian, and that was where our trouble came from." **STRETCH (added causal link, plus an unsourced frequency)**. The cited loci show one emperor's court (NPNF211 1560-1565, Maximus) and "the violence of the heretics" (946-950). No cited locus mentions "most emperors" or makes Christian emperors the cause.
2. "Martin's road began by leaving Caesar's service at a donative." **STRETCH (staged scheme)**. NPNF211 Vita II, 710-713, puts the start at ten: "begged that he might become a catechumen ... when he was twelve years old, he desired to enter on the life of a hermit". The companion record gallic.dw.christ-in-the-beggar says the same, so the two records are inconsistent.
3. Position 2, "heretics with the empire's backing scattered the Church". **STRETCH (added link)**. Vita VI (946-950) says only "whom the violence of the heretics had driven into exile".
- Uncheckable: "reported ... to Africa and to Rome". Africa is fair (NPNF105 line 1681: "Information as to the rise of this new form of the heresy at Marseilles ... was conveyed to Augustin"); Rome was not located. Also uncheckable: "the nearest our books come to a crowd's own voice", and 2 tensions (unrecorded rustics, unrecorded reporters).
- Supported examples:
  - Treves: NPNF211 5186-5190 and 5217-5219: "judging it better to yield for the moment, than to disregard the safety of those over whose heads a sword was hanging ... never again did he attend a synod".
  - Salvian: SALV 10253-10262.

## gallic.dw.one-person-two-substances
- items: 29 | supported+fair: 21 | stretch: 3 | unsupported-specific: 0 | contradicted/false-limit: 1 | uncheckable: 4
- loci: precise 3 (Comm. 13, Inst. III.3/XII.9, Conf. XIII.17, all confirmed at stated lines) / vague 3 (quote, term and quote records); unvendored: 0 (but the record says the seven books against Nestorius in the same vendored file are unread); body commentary: yes; confidence overstated: no for the confession

Flagged items:
1. Tension: "the sixth-hour sentence ... explains an hour of prayer and is not a teaching on what his death achieved". **CONTRADICTED**. The sentence states what the death achieved. NPNF211 Inst. III.3, lines 17877-17883: "ascending the cross for the salvation of the whole world, made atonement for the sins of mankind ... all of us who were liable to death and bound by the debt of the handwriting that could not be paid, He freed". The record's own text field uses the same sentence as "what we were taught".
2. "We held there was no other way to speak of the Trinity." **STRETCH (exclusivity, unsourced)**.
3. "Our Lord and Savior was our phrase - said at an hour of prayer by a house together." **STRETCH (added setting)**. Conf. XIII.17, NPNF211 38530-38532, says only "in our prayers we proclaim God as not only our Protector and Saviour, but actually as our Helper and Sponsor". It names no hour and no house.
4. Tension: "the our in our Lord and Savior is a house at prayer". **STRETCH**, the same as item 3.
- Uncheckable, with false-limit risk: "We never said that he died to take our punishment in our place." This is a universal negative. The record admits Cassian's seven books against Nestorius, in the same file, are unread. My searches ("in our stead", "in our place", "our punishment", "curse for us") found no substitution wording. Also uncheckable: "Personal Lord and Savior was not our phrase", "The private form of it is not in our books", and the tension "our formation books dwell on it nowhere else".
- Supported examples:
  - NPNF211 13050-13054: "One Person indeed she believes in Him, but two substances ... lest by acknowledging two sons she should seem to worship not a Trinity, but a Quaternity".
  - Ephesus "some three years ago" (14398-14401) and "they innovated nothing" (14560).

---

## Totals

### ijc (3 records)
items: 56 | supported+fair: 40 | stretch: 5 | unsupported-specific: 3 | contradicted/false-limit: 3 | uncheckable: 5

### cappadocian (3 records)
items: 45 | supported+fair: 23 | stretch: 15 | unsupported-specific: 1 | contradicted/false-limit: 0 | uncheckable: 6

### gallic (3 records)
items: 85 | supported+fair: 64 | stretch: 6 | unsupported-specific: 2 | contradicted/false-limit: 1 | uncheckable: 12

### All nine records
items: 186 | supported+fair: 127 | stretch: 26 | unsupported-specific: 6 | contradicted/false-limit: 4 | uncheckable: 23

### Pattern
- **Cappadocian is the weakest.** Its two psalm records cite only project records (a term record and the world core), not text loci. They repeat a project-coined formula ("the psalms interpret the singer", "reception before analysis") as the world's own saying, with "most of us", "only path" and "a treatise could never reach" added. 14 of the world's 15 stretches are in those two records. The underlying Basil material is real (Hom. Ps. 1; Letter CCVII) but says less.
- **ijc goes wrong in its specifics and its limits, not its core.** The Nicene, Chalcedon and Leo material is quoted accurately. The baptism record adds dates and intervals that are not in its loci (380, two years, fifteen years, "about a week"). It then denies a felt rebirth that its own cited locus (VC IV.62-63) narrates. That is the most serious error in this sample.
- **Gallic is the most accurate.** It has precise line loci and quotations that match. Its overreach is small links: a causal "most emperors", "his road began" where the companion record says otherwise, "without being asked", "a house at prayer". There is also one tension that contradicts its own quoted sentence.
- **Absence claims are the main unknown.** "We never wrote", "the one private word", "not our phrase" account for most of the uncheckable items. They are the claims most likely to become false limits, and two of them did (baptism, sixth hour).
- **Where the overreach sits.** Positions and use_note.means tend to repeat the text's overreach, not add new kinds. Severity compared with a plain summary: mostly one or two stretches per record. That is mild, except for the cappadocian psalm records (four to five each) and the ijc baptism record (one contradiction and two false limits).
