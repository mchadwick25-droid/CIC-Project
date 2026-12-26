# Reader check: don, rzg, witt (sampled records against vendored sources)

Check only; nothing in the repo was changed. Verdicts rest on passages read in `cic/texts/`. Line numbers are file lines.
Counting: each sentence of `text`, `positions`, `tensions` and `use_note.means`. Short connective lines ("Here is what we will say") are counted FAIR.
Latin sources (PL 8, PL 11, Theodosian Code) were judged against the Latin. The OCR is poor, but the cited passages are legible.

---

## don.dw.the-word-catholic-and-no-door-today
- sentences: 24 | supported+fair: 19 | stretch: 3 | unsupported-specific: 1 | contradicted/false-limit: 1 | uncheckable: 0
- loci: precise 0 / vague 5 (all were resolved by search); unvendored sources: 0; body commentary: yes; confidence overstated: no (the B rating fits the vague loci, and the core claims hold)
- Core passage holds. In `pl11-zeno-optatus-collatio-carthaginiensis_migne.txt` 127512-127525, Petilian says: "Ante causam inane nomen est illis ... Tum demum obtinebit hoc nomen qui fuerit inventus esse Christianus". Marcellinus replies: "Certum est post habitum conflictum eos Catholicos nuncupandos, apud quos veritas fuerit deprehensa. Ego autem ... formam necesse habeo sequi praeceptionis augustae, in qua Catholicos eos appellare dignata est". The Maximianist case also holds: council of 310 at npnf104 18842; Felicianus and Praetextatus received back without rebaptism at npnf104 11527 and 15521.

Problems:
- "Both churches in every African town claimed it." STRETCH (universality). The sources show two bishops in particular towns, for example Cirta (Optatus note at `optatus_against-the-donatists.txt` 6886: "at the time of the first Conference of Carthage there were two Bishops there"). They do not show "every" town. The sister record don.dw.the-creed-we-shared says "many".
- "When one man among us would not stop preaching that the church was spread over the whole earth, it is reported that we cut him off, and we never received him back." UNSUPPORTED-SPECIFIC. None of this record's sources covers Tyconius. The only passage found is an editor's endnote in npnf104 10816: "Tichonius ... was the leader of a reformatory movement in Donatism, which Parmenianus opposed ... The reformer was excommunicated." That note supports "cut off". It does not support "never received him back" or "would not stop preaching".
- "That is how we treated people who called on Christ differently from us." STRETCH (generalization). Two internal cases are made to stand for how the church treated everyone who called on Christ differently.
- Positions: "Our one dissenting interpreter was cut off and never taken back." STRETCH. It claims "one" (frequency) and repeats the unsupported "never taken back".
- Tension: "the counter-pun on catholicus reaches this telling through a modern editor's annotation of a sermon whose own full Latin has not been read here". CONTRADICTED (process claim). The sermon's full Latin is in the vendored file: `monumenta-vetera-donatistarum_migne-pl8.txt` 646-650, "ut eam vulgo dici fecisset catholicam, ubi impune committitur quicquid publico jure damnatur". Mabillon's note follows at 750-758: "Sarcasmus est et lusus in voce Catholici". The record's text, unlike its tension, voices the pun as "one of our own preachers". The text is in fact supported. The hedge is outdated and does not match the text.

## don.dw.the-creed-we-shared
- sentences: 28 | supported+fair: 21 | stretch: 5 | unsupported-specific: 0 | contradicted/false-limit: 0 | uncheckable: 2
- loci: precise 3 (CTh 16.5.38; Letter 185 ch. 1 and 7; Petilian Bk II) / vague 6; unvendored sources: 0; body commentary: yes; confidence overstated: no
- These are supported:
  - Letter 185 at npnf104 19320-19322: "the Donatists ... acknowledge the unity of substance in the Trinity. And if some even of them have said that the Son was inferior to the Father, yet they have not denied that He is of the same substance ... Nor is this the actual question in dispute".
  - npnf104 19626: "the Donatists, who denied that they were heretics".
  - Answer to Petilian at npnf104 17835: "it is dissension and division that make you heretics".
  - CTh 16.5.38 at `theodosianus-16_mommsen-meyer1905.txt` 87339-87341: "Nemo Manichaeum, nemo Donatistam ...".

Problems:
- "For most of a century our opponents called us schismatics, not heretics, because no one charged us with a different creed." STRETCH (plural for one, and an added causal link). The only early opponent in the library is Optatus, who does say schism and not heresy (`optatus_against-the-donatists.txt` 141-171). "No one charged us" goes past the sources. The vendored Optatus editor (line 317) reports: "St. Augustine tells us further that Donatus the Great was heretical about the Trinity". Letter 185 itself names a minority that called the Son inferior.
- "Nobody among us wrote down, for or against, whether he died to take our punishment, in our place, for our sins." STRETCH (universal absence across a literature that is lost). The record's own tension concedes this is "a statement about a lost literature".
- "'My personal Lord and Savior' we would not have understood at all." STRETCH (counterfactual with no source).
- "If you had asked one of us whether Christ was his personally, he would probably have answered by telling you whose church he belonged to." STRETCH (invented counterfactual).
- Positions: "the first writers against us call us schismatics, never heretics. Optatus is the clearest case. That silence shows we held one faith with them". STRETCH. "Writers" is a plural for one surviving writer, and the inference from silence to shared faith is added; see the Optatus editor note at 317.
- UNCHECKABLE (absence across the whole corpus, not tested): "we never turned it toward how the cross saves", and the position "we left no argument at all about how the cross saves".
- Body (not voiced): "a vast polemical corpus that never charges heresy". The library contradicts this: Augustine c. 400 at npnf104 16579 says "you are heretics".

## don.dw.who-jesus-was-among-us
- sentences: 30 | supported+fair: 22 | stretch: 7 | unsupported-specific: 0 | contradicted/false-limit: 1 | uncheckable: 0
- loci: precise 3 / vague 5; unvendored sources: 0; body commentary: yes; confidence overstated: no
- The 411 quotations are well supported, and the PL 11 passages are legible enough to quote despite the tension's caution:
  - Petilian on the chair at PL 11 122229-122236: "non erubescimus, non veremur, non evitamus te residente ... libenter adsistere. Siquidem hoc nec Christus Dominus noster vitaverit cum ante praesidem stetisse dignatus est".
  - Emeritus' catena at PL 11 130257-130263 and 130306: "Mundus te non cognovit ... Si de mundo essetis ... Ipsi de mundo sunt, et mundus obaudit eis".
  - The counts at 73364-73366: "ex Donatistarum parte 279 ... ex utraque parte septem".
  - Marculus' cup, crown and palm at PL 8 1107-1121.
  - Macrobius' close at PL 8 1916-1919: "Tendunt ad vos e caelo jam brachia, opperientes ... Properate".

Problems:
- "For most of a century the charge against us was schism, not heresy, because no one charged us with a different creed." STRETCH, as in the previous record.
- "What of him we kept nearest shows up wherever our own people are allowed to speak at length." STRETCH (ranking). The claim rests on one remark by one bishop.
- "That is the Christ we carried: the one who was tried by lawful authority and lost the case, and was right." STRETCH (added content). Petilian (PL 11 122234-122235) says only that Christ "stood before the governor". "Lost the case, and was right" is the record's own, and it generalizes to the whole communion.
- "The good news, as we told it, ran along the same line." STRETCH (ranking). Emeritus' catena is made to stand for the communion's gospel.
- Positions: "No one charged us with a different faith about the Trinity or about Christ". CONTRADICTED. The Optatus editor at `optatus_against-the-donatists.txt` 317 reports that Augustine held Donatus the Great "heretical about the Trinity". Letter 185 (npnf104 19321) records some who called the Son inferior. The text version is limited in time; this position is not.
- Positions: "the Christ we reach for stands condemned before lawful authority". STRETCH. Petilian says Christ "stood", not that he was condemned; this is one speech.
- Positions: "the meaning of his death worked out among us as completion rather than interruption". STRETCH (added link). The martyr texts speak of the martyrs' deaths, not Christ's. The text itself keeps the two apart.
- use_note.means: "stood condemned before the governor and was right, as their bishops said". STRETCH. One bishop, not "bishops", said it, and "condemned ... and was right" is not in the source.

---

## rzg.witness.what-we-have-of-christ
- sentences: 14 | supported+fair: 9 | stretch: 5 | unsupported-specific: 0 | contradicted/false-limit: 0 | uncheckable: 0
- loci: precise 1 / vague 0; unvendored sources: 0; body commentary: yes; confidence overstated: no. The divergence_note says "no new primary-source claim is introduced", but the frequency and contrast claims below are new.
- The quotation is exact. `zwingli_selected-works_jackson1901.txt` 4487-4492: "where I have not now correctly understood said Scriptures I shall allow myself to be taught better, but only from said Scriptures."

Problems:
- "Our own founder said so of himself, and we made it our own rule". STRETCH (a plural made from one case). One man's preface to his 1523 articles becomes a community's standing rule. The source supports only Zwingli's own offer. The position repeats it: "our own founder's own confession, and our own standing rule".
- "...not from a chain of memory we do not possess and do not need." STRETCH (added contrast). Zwingli's contrast is with church authority (Art. I at 4494-4495: "All who say that the Gospel is invalid without the confirmation of the Church err"), not with a chain of memory. The position "We do not treat the text as a substitute for a living memory we lack" has the same problem.
- Positions: "tested against itself, generation after generation". STRETCH (frequency). The locus is a single 1523 text.

## rzg.witness.defending-the-anabaptist-suppression
- sentences: 17 | supported+fair: 13 | stretch: 2 | unsupported-specific: 1 | contradicted/false-limit: 1 | uncheckable: 0
- loci: precise 0 / vague 1 (resolved: Refutation at zwingli file 5034 ff.); unvendored sources: 0; body commentary: yes; confidence overstated: no
- The admission of civil force is well supported by the Refutation itself, at 5541-5569: "They practiced catabaptism contrary to the will of the senate and people ... brought from the prison to the court ... the senate decreed that he should be drowned who rebaptized another". The unity argument is supported at 5446-5470: "a secession would cause some confusion ... not by the disruption of the body into many parts".

Problems:
- Positions: "in the years after the 1525 baptisms at Manz's house". UNSUPPORTED-SPECIFIC. "Manz" does not occur in the vendored file. The vendored editor places the first adult baptisms elsewhere, at 5119-5121: "The first of these adult baptisms occurred in a gathering of these Baptists in Zollicon".
- Positions: "We deny they read Scripture wrong." CONTRADICTED. Zwingli says the opposite at 5538-5540: "the truth that we had on our side ever came off conqueror. They promised then that they would prove by blood what they could not by Scripture."
- "We held that they did not read it whole." This is in the text and repeated in the positions. STRETCH (a characterization not in the source). Zwingli's charge is that they lost on Scripture outright. "Not whole" is the record's softer framing.
- Also (use_note.not_for, not scored): "no detailed account of how the civil suppression after 1525 was carried out is in hand". A false limit: the cited Refutation gives prison, court and the drowning decree (5545-5569), and its editor lists the penalties at 5151-5152.

## rzg.witness.using-this-worlds-goods
- sentences: 32 | supported+fair: 32 | stretch: 0 | unsupported-specific: 0 | contradicted/false-limit: 0 | uncheckable: 0
- loci: precise 2 / vague 0; unvendored sources: 0; body commentary: no; confidence overstated: no (verified-direct/A matches)
- Every sentence traces to Calvin III.10.1-5 (`calvin_institutes-christian-religion-vol2_beveridge1845.txt` 13626-13826) or Zwingli Art. XXIII (zwingli file 4592-4595). Examples:
  - "For hence two rules arise" (13760)
  - "a counsel pious indeed, but unnecessarily austere" (13649-13650)
  - "Scripture, moreover, has a third rule ... Give an account of your stewardship" (13814-13821)
  - "he must indulge as little as possible" (13780)
- This is the clean control case: a synthesis that stays within the source.

---

## witt.dw.how-the-promise-reached-us
- sentences: 22 | supported+fair: 17 | stretch: 4 | unsupported-specific: 1 | contradicted/false-limit: 0 | uncheckable: 0
- loci: precise 1 (the quote record has lines) / vague 2 (term records); unvendored sources: 0; body commentary: yes; confidence overstated: yes. It claims verified-direct/A, yet two of three sources are term records, and the body says "Cited term, story and force records were not re-read for this record".
- Supported:
  - `luther_works-v2-selected_jacobs-spaeth1916.txt` 14931: "I did nothing; the Word did it all."
  - The Small Catechism at `luther_small-catechism_smith1994.txt` 196-211 for the resurrection confession. The ellipsis joins creed and explanation accurately.

Problems:
- "it reached us the way the Word always reaches anyone, our own founder says: preached, taught, and written down". STRETCH (universality). Luther describes his own method at 14927: "I simply taught, preached, wrote God's Word; otherwise I did nothing." He makes no rule about how the Word reaches anyone. The position "the same account of how the Word reaches anyone" repeats the stretch.
- "Before him, that same Word had lain, in his own words, forgotten in the dust under the bench". STRETCH (added time frame). The 1539 preface (`luther_works-v1-selected_jacobs-spaeth1915.txt` 260-269) blames the piling up of "Fathers, Councils, and Doctors". Luther fears his own books will do the same (298-303). Christian Nobility (v2 4598) uses the image in the present tense of the schools and courts. Neither text says "before him".
- "We believed it came back because Scripture's own authority was heard again over every other voice". STRETCH (added causal link). Luther's own explanation is "the Word did it all".
- Positions: "The household's own weekly creed". UNSUPPORTED-SPECIFIC (frequency). Nothing cited says weekly.

## witt.dw.scripture-judges-every-other-voice
- sentences: 17 | supported+fair: 8 | stretch: 4 | unsupported-specific: 0 | contradicted/false-limit: 5 | uncheckable: 0
- loci: precise 0 / vague 2 (term records only); unvendored sources: 0; body commentary: yes; confidence overstated: yes. It claims citation_specificity A with no line-level loci, and the body says the cited records were not re-read.
- Supported:
  - v2 2413-2416: "if we are all priests ... why should we not also have the power to test and judge what is correct or incorrect in matters of faith?"
  - The Augsburg Confession conclusion at `melanchthon_augsburg-confession_anon-pg275.txt` 631-633: "nothing that varies from the Scriptures, or from the Church Catholic, or from the Church of Rome as known from its writers".

Problems:
- "Before his own day, he said, the Bible itself had come to lie forgotten in the dust under the bench". STRETCH (the same added time frame as above).
- "Our confession states the same rule more gently". STRETCH (added equivalence). The Augsburg passage (631-633) is a claim of agreement with three authorities, Scripture, the Church Catholic and Rome. It does not state the rule that Scripture judges the other two. The same stretch is in a position and in use_note.means.
- "None of our texts takes up Genesis as a question about the age or origin of the natural world. They say nothing on it in either direction." FALSE-LIMIT. Table Talk, a source of witt.term.scripture-against-tradition, at `luther_table-talk_bell1886.txt` 443-448: "the same was written altogether particularly at the beginning, in the First Book of Moses concerning the Creation. And even as God made and created it, even so it was, even so it is". That is a position on Genesis as an account of origins, though not in modern scientific terms. The same false limit is in one position and one tension ("a complete gap in our own record").
- Tension: "'Scripture alone' as a fixed Latin slogan is not our own formula". FALSE-LIMIT (soft). `luther_works-v3-selected_various1930.txt` 661-662: "Scripture alone is the true over-lord and master of all writings and doctrines on earth". Also v2 4635: "the Scriptures alone are our vineyard". The narrow "Latin" qualifier keeps this from being plainly false, but the claim that the founder states the rule only "sharply" and never as "Scripture alone" does not hold.

## witt.dw.born-in-sin-fed-at-the-table
- sentences: 22 | supported+fair: 19 | stretch: 1 | unsupported-specific: 0 | contradicted/false-limit: 1 | uncheckable: 1
- loci: precise 1 / vague 3; unvendored sources: 0; body commentary: yes; confidence overstated: yes. It claims verified-direct/A while saying the term records were not re-read. The term record's locus also puts "faith alone is the saving and efficacious use of the Word of God" in Babylonian Captivity, but it is in Christian Liberty (v2 11713).
- Supported:
  - Augsburg Confession II at 192-196.
  - v2 7104: "a monstrous word for a monstrous idea".
  - v2 7049-7054, where Luther permits "every man to hold either of these views".
  - The fire-and-iron picture at 7122-7125.
  - "take my reason captive" at 7186.
  - Augsburg Confession IV at 234-236.
  - Augsburg Confession VI at 262-265.
  - Large Catechism 4075, "in and under".

Problems:
- Positions: "a will turned toward itself". STRETCH (added content). Augsburg Confession II says "concupiscence". The text's "disordered desire" is fair; the position's gloss is not in the source.
- Tension: "our library's own coverage of transubstantiation itself is thin -- a single work, a single register". CONTRADICTED. The Smalcald Articles in `book-of-concord_symbolical-books-evangelical-lutheran-church_jacobs1911.txt` 17052-17058 say: "We care nothing about the sophistical subtlety concerning transubstantiation ... it agrees best with Holy Scripture that the bread be and remain there". That is a confessional register as well. The divergence_note repeats the claim.
- UNCHECKABLE: "We taught it in treatises, sermons, catechisms, and the confession." The treatise and the confession were confirmed; sermons and catechisms were not tested.

---

## Totals

**don (Donatism), 3 records:** sentences 82 | supported+fair 62 | stretch 15 | unsupported-specific 1 | contradicted/false-limit 2 | uncheckable 2

**rzg (Reformed Zurich/Geneva), 3 records:** sentences 63 | supported+fair 54 | stretch 7 | unsupported-specific 1 | contradicted/false-limit 1 | uncheckable 0

**witt (Lutheran Wittenberg), 3 records:** sentences 61 | supported+fair 44 | stretch 9 | unsupported-specific 1 | contradicted/false-limit 6 | uncheckable 1

**All 9:** sentences 206 | supported+fair 160 (78%) | stretch 31 | unsupported-specific 3 | contradicted/false-limit 9 | uncheckable 3

Pattern:
- The quoted core is reliable in all three worlds. Every direct quotation located was accurate, including the Latin of the 411 acts and the PL 8 passions. The overreach sits in the connective voice around the quotes:
  - one case made into "we" or "always" (Zwingli's preface as "our standing rule", Petilian's one remark as "the Christ we carried", "every African town")
  - ranking ("what we kept nearest")
  - added causal or contrast links ("because no one charged us", "not from a chain of memory")
- The positions and tensions fields are worse than the text. They carry most of the contradictions: "We deny they read Scripture wrong", "No one charged us ...", "never taken back".
- The false limits are a distinct, process-driven family. Tensions and divergence notes say the library lacks something it holds: the full sermon Latin, a second register on transubstantiation, Genesis-as-origins in Table Talk, "Scripture alone". The witt records cite term records they say were not re-read, yet keep verified-direct/A.
- Severity is moderate. Compared with a plain summary, most stretches are inflations of supported points rather than inventions. The errors that would mislead a participant are the three unsupported specifics ("Manz's house", "weekly", "never received him back") and the contradicted claims.
- rzg.witness.using-this-worlds-goods, with precise line loci, has no problems. The records with vague loci, or with only term records as sources, are where the overreach is.
