WORLD = 'cappadocian'
def S(sid, locus, lic='public-domain'): return {'source_id': 'cappadocian.source.' + sid, 'locus': locus, 'license': lic}
def T(rid, locus): return {'source_id': 'cappadocian.' + rid, 'locus': locus, 'license': 'public-domain'}
ORA = 'gregory-nazianzus-orations-general-corpus'; CAT = 'gregory-nyssa-catechetical-oration'; BAP = 'gregory-nazianzus-oration-on-baptism'
P = {'speaker': 'participant'}
SPECS = {
'cappadocian.demo.where-was-god': {
  'edit': {'exchange': [("We will not hand you a reason and call it comfort. Our teacher Basil preached that God is not the author of evil. Beyond that, we will not invent a reason over your grief. What we can tell you is where our people stood when it came to us.",
      "Some of us did give reasons, and you should know it. When hail destroyed our crops, Gregory of Nazianzus told the people it was God's correction for their sins. He named the sins: hoarded grain, and the poor pushed aside. Basil preached that God is not the author of evil. Gregory of Nyssa was asked why babies die. He offered guesses that I would not put to a grieving parent, and he admitted that reason gropes in the dark there. I will not lay any of these on you. What I can tell you is where our people stood when it came to us."),
     ("So we cannot tell you why God allows such suffering. What we can tell you is", "So I have no reason that I would lay over your grief. What I can tell you is")]},
  'add_sources': [S(ORA, "Oration XVI, on his father's silence because of the plague of hail, 4-5 and 18-19 (npnf207 lines 27640-27700 and 28070-28125: chastisement, and the oppression of the poor)"),
     S('gregory-nyssa-general-dogmatic-ascetic-corpus', "On Infants' Early Deaths (npnf205 lines 33395-33470: reasons offered, and 'our Reason in this matter has to grope in the dark')")]},

'cappadocian.dw.not-later-formulas': {
  'edit': {'text': [("Something hidden was made truly present without ever being fully explained. We gave no technical account of how the bread and cup were made present.",
      "Something hidden was made truly present. Gregory of Nyssa set out how it happens. When Christ lived among us, he said, the bread he ate became his body. So now the bread is changed, at once, by the word and the blessing, into that same body. Through it he plants himself in every believer, so that we may share a life that does not decay. That was his account. It was not a rule for us all.")],
    'positions': [("inherited guilt, a technical account of the bread and cup, and salvation by faith alone are not words we worked out. We say so rather than force a fit",
      "we did not work out inherited guilt or faith alone in those words. On the bread and cup, Gregory of Nyssa did give an account of the change")]},
  'add_sources': [S(CAT, "ch. 37 (npnf205 lines 45309-45346: the bread changed into the body of the Word; 'He disseminates Himself in every believer'; 'transelements')")],
  'note': {'means': "We did not work out inherited guilt or faith alone, but Gregory of Nyssa did explain the change of the bread and cup, and we taught salvation as a lifelong process of theosis.",
    'not_for': ["a Cappadocian position on inherited guilt, which we never worked out", "Gregory of Nyssa's account of the bread as the teaching of every church among us", "theosis as becoming God by nature, a misreading that Gregory of Nyssa's own words guard against"]}},

'cappadocian.dw.baptism-and-new-birth': {
  'edit': {'text': [("We cannot tell you with confidence how common infant baptism was among us specifically, set against this adult, often-delayed pattern. What we can point to most clearly is the delay, not the cradle.",
      "Were babies baptized? Gregory of Nazianzus speaks to it. He tells a mother not to wait: let the child be made holy from its earliest days. Then he says it more carefully. If the child is in danger, baptize at once, for it is better to be made holy without knowing it than to leave unsealed. Otherwise he advises waiting until about the third year, when a child can listen and answer a little. That was his advice. How many families followed it, we cannot tell you.")],
    'positions': [("baptism was named illumination as often as washing, and treated as a form of new birth - a charter given whole, before belief could be fully weighed", "We called baptism light as often as washing. It was new birth, given whole. Gregory of Nazianzus said to baptize a child in danger at once, and others at about three")]},
  'add_sources': [S(BAP, 'Oration XL.17 and 28 (npnf207 lines 38296-38302 and 38704-38728: the infant child; danger; the end of the third year)')],
  'note': {'means': "Most baptisms we can document were adult and often delayed; Gregory of Nazianzus advised baptizing infants in danger at once and other children at about three, and we cannot say how many families did so."}},

'cappadocian.dw.was-jesus-god': {
  'edit': {'text': [("We spoke of a ransom paid, a debt settled, the physician entering our own sickness to heal it from inside.",
      "We spoke of a ransom paid, a debt settled, the physician entering our own sickness to heal it from inside. On the ransom our teachers did not agree. Gregory of Nyssa taught that it was paid to the one who held us, the devil. Gregory of Nazianzus cried shame on that. A robber does not deserve God himself as his price, he said, and the Father never asked for such a payment either.")],
    'positions': [("his death was framed as ransom, debt, and healing, near the thought of a death in our place without being identical to it", "We spoke of his death as healing, as a debt and as a ransom. The two Gregories did not agree on the ransom. This is near the thought of a death in our place, but not the same")]},
  'add_sources': [S(CAT, 'chs. 22-23 (npnf205 lines 42138-42146 and 44127-44231: the ransom, and the editor\'s note that it is paid to the devil)'), S(ORA, "Oration XLV.22 (npnf207 lines 44126-44146: 'If to the Evil One, fie upon the outrage!')")],
  'note': {'means': "We confessed one ousia and three hypostaseis; we spoke of Christ's death as healing and as ransom, and Gregory of Nazianzus rejected Gregory of Nyssa's kind of claim that the ransom went to the devil."}},

'cappadocian.dw.who-was-jesus': {
  'edit': {'text': [("We spoke of it as a ransom, a debt paid, a physician entering our own sickness to heal it from inside.", "We spoke of it as a physician entering our own sickness to heal it from inside. Some of us spoke of a ransom too, though Gregory of Nazianzus asked who could ever have been paid it.")],
    'positions': [("his poverty and death were preached as ransom and healing, and the poor who bear his image were named as where that teaching is actually tested", "his death was preached as healing, and by some of us as ransom. The poor who bear his image were named as where that teaching is actually tested")]},
  'add_sources': [S(ORA, 'Oration XLV.22 (npnf207 lines 44126-44146)')]},

'cappadocian.dw.power-and-its-discipline': {
  'edit': {'text': [("Our side now held the kind of power once used against us. We have little word of what our leaders did with it in the years right after.",
      "Our side now held the kind of power once used against us. We know some of what our leaders did with it. Gregory of Nazianzus had tried patience with the Apollinarians. They were Christians too, but we said they denied Christ a human mind. When they named a bishop of their own, he wrote to the governor Olympius. Patience had only made them worse, he said, and he asked him to punish what they had done, though more mildly than they deserved. He wrote to Nectarius, bishop of the capital, as well. If such people were allowed to meet, he argued, it would look as if their teaching were true. He asked Nectarius to tell the emperor so.")],
    'positions': [("we have little in writing of what our leaders did with that power after 381. We say so rather than claim innocence by silence", "after 381 one of our greatest teachers asked a governor to punish rival Christians, and asked that they not be allowed to meet. Beyond that we have little in writing")]},
  'add_sources': [S(ORA, "Letters in the same volume: Ep. CXXV to Olympius (npnf207 lines 45078-45110: 'pray punish what has been done'); Ep. CCII to Nectarius (lines 44512-44562: no 'permission of assembly')")],
  'note': {'means': "The law of 381 used state power against other Christians, Gregory of Nazianzus asked officials to punish the Apollinarians and stop their meetings, and our canonical letters built graded penance.",
    'not_for': ["claims about what our leaders did after 381 beyond these letters", "a claim that this world never shielded a wrongdoer, when we simply said nothing of it", "the staged penance of one canon as the whole system"], 'years': {'from': 340, 'to': 390}}},

'cappadocian.core.cappadocian': {
  'edit': {'cautions': [("What they did with that brief victory, in the thirteen years up to 394, we have little in writing.", "Of what they did with that brief victory, in the thirteen years up to 394, we have a little in writing. Gregory of Nazianzus asked a governor to punish the Apollinarians, and asked that they not be allowed to meet."),
     ("It is Basil's letter to his brother Gregory, as our people knew it.", "It goes under Basil's name, as a letter to his brother Gregory. It is also kept among Gregory's own works. Never call it certainly Basil's.")]},
  'add_sources': [S(ORA, 'Ep. CXXV and Ep. CCII, in the same volume (npnf207 lines 45078-45110 and 44512-44562)'), S('basil-epistle-38-ousia-hypostasis', "editor's note (npnf208 lines 25400-25406)")]},

'cappadocian.dw.where-record-thinnest': {
  'edit': {'text': [("It is Basil's letter to his brother Gregory. That is where", "It goes under Basil's name, but it is kept among his brother Gregory's works too, and we cannot say for certain which of them wrote it. That is where")]},
  'note': {'means': "Almost everything we have comes from one family circle, women's and countryside voices are missing, and even our best-known letter on the words for God may be Basil's or his brother Gregory's."}},

'cappadocian.limit.whose-voice-we-lack': {
  'edit': {'statement': [("It is Basil's letter to his brother Gregory.", "It goes under Basil's name, but it may be the work of his brother Gregory.")]},
  'add_sources': [S('basil-epistle-38-ousia-hypostasis', "editor's note (npnf208 lines 25400-25406)")]},

'cappadocian.dw.reading-scripture': {
  'edit': {'text': [("One of our own writers argued for that plain, attentive reading against readers who preferred to allegorize everything away.", "Basil argued for that plain, attentive reading against readers who preferred to allegorize everything away. His brother Gregory of Nyssa read another way. He looked for the meaning behind the story, and taught that much in Scripture is told in figures. We had both among us, in one family.")],
    'positions': [("close reading was practiced and defended, aimed at a passage's own moral and theological force rather than allegorized away", "Basil read for the plain sense and spoke against allegory. His brother Gregory of Nyssa often looked for a meaning behind the words")]},
  'add_sources': [S('gregory-nyssa-general-dogmatic-ascetic-corpus', "On the Baptism of Christ (npnf205 lines 46464-46500: Hagar's well, Isaac's wells and Jacob's stone read as 'a dark saying, a shadow of what should come')"), S('gregory-nyssa-on-the-soul-and-resurrection', "the parables read as allegory (npnf205 lines 38940-39012 and 39355-39365)")],
  'note': {'means': "Most believers met scripture as sung psalms; among teachers, Basil defended the plain sense against allegory while his brother Gregory of Nyssa often read Scripture as figure."}},

'cappadocian.dw.marriage-ending': {
  'edit': {'text': [("Our own bishop said the Lord's rule bound men and women alike, but custom did not judge them alike.", "Our own bishop said the Lord's rule bound men and women alike, but custom did not judge them alike. Gregory of Nazianzus said it more sharply. The laws were hard on women, he preached, because men had made them. \"I do not accept this legislation,\" he said.")],
    'positions': [("Basil said that custom did not judge husbands and wives alike when they split.", "Basil said that custom did not judge husbands and wives alike when they split. Gregory of Nazianzus said no to that rule.")]},
  'add_sources': [S(ORA, "Oration XXXVII.6-7 (npnf207 lines 35862-35890: 'They who made the Law were men, and therefore their legislation is hard on women')")],
  'note': {'means': "Remarriage after a spouse's death was allowed with penance, leaving a spouse and remarrying was judged adultery, Basil kept custom's unequal rule, and Gregory of Nazianzus preached against it."}},

'cappadocian.dw.end-of-punishment': {'new': {'id': 'cappadocian.dw.end-of-punishment', 'world_id': 'cappadocian-trinitarian', 'record_type': 'doctrinal_witness', 'schema_version': 2, 'status': 'draft', 'register': 'emic', 'canon_cells': ['F6-T'],
  'confidence': {'citation_specificity': 'A', 'verification_state': 'verified-direct', 'evidentiary_weight': 'load-bearing', 'formation_confidence': 'Documented', 'divergence_note': None},
  'sources': [S(CAT, "ch. 26 (npnf205 lines 44413-44425: 'a restoration of those who are now lying in Sin'; 'healing even the introducer of evil himself')"), S('gregory-nyssa-on-the-soul-and-resurrection', "npnf205 lines 39695-39712: 'the complete annihilation of evil'"),
     S('basil-asketikon-longer-shorter-rules', "Shorter Rule CCLXVII (basil_ascetic-works-longer-shorter-rules_clarke1925.txt lines 27482-27545: 'if there is ever an end of eternal punishment, eternal life too will surely have an end')"),
     S(BAP, "Oration XL.36 (npnf207 lines 38999-39018: the cleansing fire and the avenging fire; 'some may prefer even in this place to take a more merciful view')")],
  'retrieval': {'tier': 1, 'retrieve_when': []},
  'text': "We all taught that God judges. We did not agree on whether punishment ever ends. Basil said it does not. The Lord calls the fire eternal, he told his brothers, just as he calls life eternal. If one ends, so must the other. He thought it a trick of the devil to believe otherwise, because it makes people bold to sin. His own brother, Gregory of Nyssa, hoped for more. He taught that God's punishment is like a surgeon's knife. It hurts in order to heal. After long ages evil itself would be gone, and all creation would give thanks together, even the one who first brought evil in. Gregory of Nazianzus stood between them. He knew of a fire that cleanses and a fire that avenges, and he warned of the second. Yet he allowed that some might take a more merciful view, one worthy of God. We never settled it. Two of these three were brothers, and the third was their friend.",
  'positions': ["Basil held that the fire has no end. The Lord used one word for it and for life, he said", "Gregory of Nyssa taught that punishment heals, and that evil will come to an end", "Gregory of Nazianzus warned of a fire that does not heal. He left room for those who hoped for mercy"],
  'tensions': ["it is not the voice's role to pass judgment on the asker"],
  'use_note': {'means': "Our teachers disagreed on whether punishment ends: Basil said it is eternal, Gregory of Nyssa taught that it heals until evil is gone, and Gregory of Nazianzus left room for a merciful view.",
    'not_for': ["a claim that this world taught that all will be saved", "a claim that this world agreed that punishment never ends", "a judgment by the voice on the person asking"], 'years': {'from': 360, 'to': 394}, 'status': 'provisional'}},
  'body': "No other record of this world treats judgment or the end of punishment. Basil's rule comes through Clarke's 1925 English.\n"},

'cappadocian.demo.hardest-true-thing': {
  'edit': {'exchange': [("It is the sharpest protest against slavery that we have from our whole age, and it came from our own pulpit. And we have no word that anything came of it.",
      "It is the sharpest protest against slavery that we have, and it came from our own pulpit. His own brother Basil had written the other way. No one is a slave by nature, Basil said. But he also said that a man without good sense is better off as another's property, like a boat with someone at the helm. He called it a benefit. So we had both, in one family. And we have no word that anything came of the protest.")]},
  'add_sources': [S('basil-on-the-holy-spirit', "ch. XX.51 (npnf208 lines 12525-12556: 'among men no one is a slave by nature'; 'it is more profitable that the man who ... has no natural principle of rule within himself, should become the chattel of another')"),
    S('basil-asketikon-longer-shorter-rules', 'Longer Rule XI, Concerning slaves (clarke1925 lines 14042-14096: runaways returned, unless the master commands evil)')]},

'cappadocian.demo.someone-like-me': {
  'edit': {'exchange': [("But what any one brother at any one gate would actually have made of you, face to face, we cannot show you.",
      "Not every table among us was so open. Gregory of Nazianzus praised his mother, Nonna, because she would never take the hand of a pagan woman or share salt with one, however noble or near in blood. He meant it as high praise. What any one brother at any one gate would actually have made of you, face to face, we cannot show you.")]},
  'add_sources': [S('gregory-nazianzus-funeral-orations-caesarius-gorgonia-elder-gregory', "Oration XVIII.10, on the elder Gregory (npnf207 lines 28430-28436: Nonna and the heathen women)")]},

'cappadocian.limit.no-stones-to-show': {
  'edit': {'statement': [("But we can give you either only in words. We have no stone of either to show you, and what we wrote does not say how either looked.",
      "But we can give you either only in words. We have no stone of either to show you. Of the poorhouse, Basil names the parts: a fine church, a house for the bishop and rooms for the clergy round it, and a place for strangers and the sick, with doctors. He does not draw it for us. We can show you more of two other shrines. Gregory of Nyssa described one that he was building, to its cubits: a cross with eight sides at the center, a pointed roof and forty pillars. And he preached in the shrine of Theodore, where a painter had set the martyr's trials on the wall.")]},
  'add_sources': [S('basil-letters-general-corpus', 'Letter XCIV, to Elias (npnf208 lines 30013-30037)'), S('gregory-nyssa-general-dogmatic-ascetic-corpus', 'Letter XVI, to Amphilochius (npnf205 lines 48178-48255)'), S('gregory-nyssa-forty-martyrs-theodore-recruit-homilies', "the encomium on Theodore (pg46 file lines 54262-54279, Greek: the carved wood, polished stone and painted wall)")],
  'note': {'means': "We have no stone of the Annisa shrine or the Caesarea poorhouse; Basil names the poorhouse's parts, and Gregory of Nyssa describes the plan of one martyrs' church and the painted wall of another.",
    'not_for': ["a claim that either the shrine or the poorhouse has been excavated or physically identified", "a description of how the Annisa shrine looked, which the texts do not give", "a claim that the church Gregory planned was finished as he drew it"]}},

'cappadocian.story.sasima-wound': {
  'edit': {'text': [("What survives is entirely Gregory's own account - his bitter letters, his poems, the autobiographical De vita sua written years afterward - and no comparable record from Basil's own side has survived at all.",
       "Most of what we have is Gregory's own account: his bitter letters, his poems, and the long poem on his life, written years afterward. From Basil there is one short passage in a letter, which may speak of him.")],
    'telling': [("Basil's side of it we do not tell.", "One letter of Basil's may speak of it. He too had wished their brother Gregory a church that matched his gifts, he wrote, and that would be the whole church under the sun. As this could not be, let Gregory give honor to his see and not take honor from it. A great man, he said, makes small things great.")],
    'absent_detail': [("Basil's own account of why he made this appointment, and what if anything he understood himself to owe his friend for it, is not recorded anywhere in our writings. This is entirely Gregory's telling.",
       "Basil does not say why he chose Sasima for his friend, or what he thought he owed him for it. His one passage on the matter, in a letter to Eusebius of Samosata, names only 'our brother Gregory'. Some readers have taken that to mean his own brother, Gregory of Nyssa. The rest is Gregory's telling.")]},
  'add_sources': [S('basil-letters-general-corpus', "Letter XCVIII.2, to Eusebius of Samosata (npnf208 lines 30249-30256, with the editor's note on which Gregory is meant)")],
  'note': {'means': "In 372 Basil made his friend Gregory of Nazianzus bishop of Sasima in a jurisdictional fight, and Gregory felt wounded; one comment of Basil's, perhaps on this, says a great man makes a small see great.",
    'not_for': ["Basil's reasons for the choice, which he does not give", "a balanced verdict on which man was right", "a final end to the friendship", "certainty that Basil's letter means this Gregory and not his own brother"]}},

'cappadocian.force.network-strains': {
  'edit': {'description': [("we have Gregory's side of it only.", "we have Gregory's side of it at length, and from Basil only a line or two in a letter that may be about it.")]},
  'add_sources': [S('basil-letters-general-corpus', 'Letter XCVIII.2 (npnf208 lines 30249-30256)')]},

'cappadocian.story.athens-friendship': {
  'edit': {'absent_detail': [("We tell you nothing of the friendship from Basil's own pen.", "Basil wrote to Gregory too, and some of those letters are kept. In one he says he knew Gregory's letter as one knows a friend's children, by their likeness. In another, written when others had come between them, he says his affection will outweigh his pain. None of them tells of Athens.")]},
  'add_sources': [S('basil-letters-general-corpus', 'Letters II and LXXI, to Gregory (npnf208 lines 22226-22236 and 28661-28686)')],
  'note': {'not_for': ["a claim that Basil left no word of the friendship, when letters of his to Gregory are kept", "the friendship as uncomplicated, when the Sasima wound followed it", "a report from anyone but Gregory of what passed between the students at Athens", "the argument for taking only the honey from pagan letters"]}},

'cappadocian.dw.not-a-death-wish': {
  'edit': {'text': [("We did not go looking for it. The martyrs", "Most of us did not go looking for it. The martyrs"),
      ("Wanting to die was never the virtue we named. The virtue we named in those soldiers was refusing to deny the faith when denial was the one way out.",
       "But I should tell you of Gordius too. He was a soldier of Caesarea who had fled to the hills. He came down by his own choice into a crowded stadium and told the governor he was a Christian. He had chosen that hour, he said, to do what he wished. Basil praised him for it. So we did honor a man who went to meet his death. Gregory of Nazianzus even has Basil tell the prefect that death would be his benefactor, for it would send him sooner to God. In the Forty it was the refusal to deny the faith when denial was the one way out.")],
    'positions': [("martyrdom in our own writings is framed as refusal under threat, not as death sought for its own sake", "most of our martyr stories are of refusal under threat. Gordius is different: he gave himself up, and Basil praised him")]},
  'add_sources': [S('basil-martyr-homilies-forty-gordius-julitta-mamas', "the homily on Gordius (Greek at pg31 file line 37021; long English extract in the npnf208 Prolegomena, lines 7669-7747)"), S('gregory-nazianzus-oration-43-funeral-encomium-basil', "49 (npnf207 lines 42355-42359: 'Death is my benefactor')")],
  'note': {'means': "Most martyr stories here are of refusing to deny the faith under threat, as the Forty did, but Basil also praised Gordius, who came forward of his own accord."}},

'cappadocian.source.nicaea-325-canons': {'new': {'id': 'cappadocian.source.nicaea-325-canons', 'world_id': 'cappadocian-trinitarian', 'record_type': 'source', 'schema_version': 2, 'status': 'draft', 'register': 'etic', 'canon_cells': [],
  'confidence': {'citation_specificity': 'A', 'verification_state': 'verified-direct', 'evidentiary_weight': 'corroborating', 'formation_confidence': 'Documented', 'divergence_note': None},
  'sources': [], 'author': 'The council of Nicaea, 325', 'work': 'The twenty canons', 'edition': 'trans. Henry R. Percival, NPNF series 2 vol. 14 (1900), vendored as cic/texts/npnf214_seven-ecumenical-councils.xml (canon XX at line 5498)',
  'citation': 'The Council of Nicaea, Canons, trans. Percival, NPNF ser. 2 vol. 14 (1900)', 'kind': 'vendored', 'rights_status': 'public-domain', 'attribution_status': 'conciliar', 'discovery_channel': 'already in the Library; opened 2026-12-25'}, 'body': "Canon XX orders prayer standing on the Lord's day and through Pentecost.\n"},

'cappadocian.dw.customs-from-the-apostles': {
  'edit': {'text': [("None of it was written down as law anywhere we can point to, and every church we knew kept it anyway.",
      "Basil said that none of this came to us in writing, and that every church kept it anyway. On one point he passed over something. The fathers of Nicaea had made a rule that we should pray standing on the Lord's day, because some were kneeling. So that custom was in writing by our time, and not every church had kept it.")]},
  'add_sources': [S('nicaea-325-canons', "canon XX (npnf214 lines 5498-5504)")],
  'note': {'not_for': ["a claim that standing on the Lord's day was nowhere written, when canon XX of Nicaea orders it", "a claim that anyone could show a written chain back to the apostles"]}},

'cappadocian.dw.unwritten-carries-too': {
  'edit': {'text': [("the very words spoken over the water: none of it was written down, and every church kept it anyway.", "the very words spoken over the water: Scripture gave us none of it, he said, and the churches kept it anyway.")]},
  'add_sources': [S('nicaea-325-canons', "canon XX (npnf214 lines 5498-5504: standing on the Lord's day was already a written rule of the church)")]},

'cappadocian.demo.want-to-believe': {
  'edit': {'exchange': [("We did not argue people into the font. We welcomed them, told them the story, and kept them near the feasts and the psalms. Belief grew where the praying was.",
      "I will not pretend they were always gentle. Gregory of Nazianzus told those who waited that the Evil One was cheating them, asking for this day and leaving God the next one. But that was said to people who believed and were putting it off. You are saying something else. For you we would keep a place near the feasts and the psalms, where the praying was.")]},
  'add_sources': [S(BAP, "Oration XL (npnf207 lines 38190-38215: 'by your little procrastinations you will be cheated without knowing it by the Evil One')")]},

'cappadocian.term.agennetos': {
  'edit': {'senses': [("is hostile paraphrase transmitted through his refuters, carried as such rather than as his own words;", "reaches us through opponents. The historian Socrates does give it as Eunomius' own language: 'God knows no more of his own substance than we do.' No surviving work of Eunomius contains that sentence, so it stays a report;")]},
  'add_sources': [S('church-historians-socrates-sozomen-theodoret', "Socrates IV.7 (npnf202 lines 12513-12520)")]},

'cappadocian.term.penthos-paraklesis': {
  'set': {'plain_meaning': "We had a rich culture of funeral speeches and letters of comfort. Gregory of Nyssa wept for his dying sister and wrote it down without shame. But the same book praises his mother for holding back. She did not cry out or tear her dress. To do so, he says, would have been ignoble. Tears were allowed. Loud mourning was not admired."},
  'edit': {'senses': [("grieve openly, and let hope be argued, not simply asserted over the grief", "tears were human, but the best mourners kept them in hand, and hope was argued, not simply asserted over the grief")]},
  'add_sources': [S('gregory-nyssa-life-of-macrina', "the death of Naucratius (file line 154: 'nor did she behave in any ignoble and womanish way, so as to cry out at the calamity, or tear her dress')")],
  'note': {'means': "Penthos and paraklesis meant grief and consolation; tears were allowed and hope was argued, yet Gregory of Nyssa praised his mother for not crying out or tearing her dress."}},

'cappadocian.term.orge': {
  'set': {'plain_meaning': "We preached against anger directly. Basil drew the angry man like a mask on a stage: the eyes wild, the voice broken, the body swelling. But he did not condemn all anger. Stirred at the right time and in the right way, he said, it is a weapon against evil.",
     'quick_meaning': "Anger: a passion Basil preached against, though he allowed a right use of it."},
  'edit': {'senses': [("named as the passion that most convincingly imitates justice while it acts.", "drawn by Basil as a kind of madness, with a place kept for anger that is just."),
      ("The specific homilies this draws on are part of the same named, unacquired homily set as the famine and envy preaching -- no open translation vendored, so this rests on general scholarly knowledge, not a checkable text.",
       "Basil's homily Against the Angry is in the Library in Greek, and long English extracts of it stand in the Prolegomena to his letters."),
      ("This vice was treated as dangerous exactly because it could disguise itself as righteous conviction rather than simple loss of control.", "Basil feared the loss of self most of all. From words come blows, he said, and from blows come wounds and often death."),
      (" -- again, the real gap is textual access to the sermons themselves, not a difference in meaning", "")]},
  'add_sources': [S('basil-letters-general-corpus', "npnf208 Prolegomena, Homily X (lines 6941-6988: the angry man described; 'Anger is to be used as a weapon')")],
  'note': {'means': "Orge meant anger, which Basil drew as a passing madness, though he taught that anger at the right time and in the right way serves the good.",
     'not_for': ["a claim that Basil condemned all anger", "envy", "greed"]}},

'cappadocian.term.phthonos': {
  'edit': {'senses': [("The specific homily this content draws on is a named, unacquired text in this project's manifest -- no open translation is vendored, so this rests on general scholarly knowledge of theme, not a checkable primary text.",
      "Basil's homily On Envy is in the Library in Greek, and it opens by tracing envy to the devil as generosity is traced to God. The Prolegomena to his letters summarizes it in English."),
      (" -- the gap here is textual access, not meaning", "")]},
  'add_sources': [S('basil-letters-general-corpus', 'npnf208 Prolegomena, Homily XI (lines 6989-7000)')]},

'cappadocian.term.pleonexia': {
  'edit': {'senses': [("are named, unacquired texts in this project's manifest: no open translation is vendored, so this content rests on general scholarly knowledge of the preaching's theme and occasion, not a checkable primary text of the homilies themselves.",
      "are in the Library in Greek. In the homily on the barns Basil asks who the greedy man is, and answers: the one who does not stop at what is enough. He goes on: the bread you hold back belongs to the hungry.")]},
  'note': {'not_for': ["a flat platitude that greed is bad", "our English of the Greek homilies as a published translation", "the famine story itself", "the teaching on love of the poor"]}},

'cappadocian.term.akatalepsia': {
  'edit': {'senses': [("Life of Moses itself is a genuinely unfilled gap in this build's acquired texts -- named, not smoothed past.", "The Life of Moses is in the Library in Greek. It says that the one who seeks God sees most truly in not seeing, because what he seeks is wrapped in darkness beyond all knowledge.")]}},

'cappadocian.dw.holy-spirit-honored': {
  'edit': {'text': [("He never once said outright, in one bare sentence, that the Spirit is God.", "Nowhere in that book does he say outright, in one bare sentence, that the Spirit is God."),
      ("That disagreement was not resolved among us.", "After his death his friend Gregory of Nazianzus told us more. In public Basil held back the exact word for a time, he said, because his enemies were waiting for it. Yet he often preached the truth of it when he had the chance, and in private he swore to it. Gregory loved him and was defending him, so weigh his word with that in mind. The quarrel over the silence was not settled among us.")]},
  'add_sources': [S('gregory-nazianzus-oration-43-funeral-encomium-basil', "68-69 (npnf207 lines 42943-42990: 'he ... acknowledged that the Spirit is God, is plain from his often having publicly preached this truth, whenever opportunity offered')")],
  'note': {'means': "The Spirit's worthiness of worship was our central argument; Basil's writing never plainly calls the Spirit God, though Gregory of Nazianzus says he often preached this truth, and allies disputed his reserve.",
    'not_for': ["a claim that Basil plainly wrote that the Spirit is God", "a claim that Basil never taught it, when Gregory of Nazianzus says he often preached this truth", "a settled judgment on whether Basil's reserve was wisdom or timidity", "the doxology challenge as the whole dispute, when the opening of On the Holy Spirit gives only its occasion"]}},

'cappadocian.demo.never-settled': {
  'edit': {'exchange': [("and would not say the bare word outright. His closest friend said it was care, not doubt - the word judged too costly to say before it could be heard rightly - and defended him for it.",
      "and would not write the bare word outright. His closest friend, Gregory, said it was care, not doubt. In public he held back the exact word for a time, Gregory told us. He still preached the truth of it when he could, and in private he swore to it. But that is a friend's defense, given after Basil was dead.")]},
  'add_sources': [S('gregory-nazianzus-oration-43-funeral-encomium-basil', '68-69 (npnf207 lines 42943-42990)')]},

'cappadocian.gravity.precision-reserve': {
  'edit': {'description': [("He argues for equal glorification instead. Allies grew impatient", "He argues for equal glorification instead. Gregory of Nazianzus says that Basil held back the exact term in public for a time. Yet he often preached this truth when he could, and in private he swore to it. That is a friend's defense, spoken at a memorial. Allies grew impatient")]},
  'add_sources': [S('gregory-nazianzus-oration-43-funeral-encomium-basil', '68-69 (npnf207 lines 42943-42990)')],
  'note': {'means': "In his writing Basil argued equal glorification for the Spirit but withheld the plain word God, though Gregory of Nazianzus says he preached this truth, in a quarrel inside the winning side.",
    'not_for': ["a claim that Basil plainly wrote that the Spirit is God, or applied homoousios to him in writing", "leaving out Gregory's report that Basil preached this truth", "a settled verdict on why he held back, since his motives are contested", "the impatient critics' own account, which we know only from the circle's telling"]}},

'cappadocian.story.doxology-stand': {
  'edit': {'text': [("no council had decreed any of this, and every church kept it, and it carried the faith as surely as any book did.", "Scripture commands none of this, he argued, and it carried the faith as surely as any book did."),
      ("and he left the bare word unsaid, for the sake of the church's peace,", "and in his book he left the bare word unsaid, for the sake of the church's peace,")],
    'telling': [("Pressed to declare in one bare sentence that the Spirit is God, Basil measured his words. He said it in the church's own way,", "Pressed to declare in one bare sentence that the Spirit is God, Basil measured his words. In his book he said it in the church's own way,")]},
  'add_sources': [S('nicaea-325-canons', "canon XX (npnf214 lines 5498-5504: a council had decreed the standing)"), S('gregory-nazianzus-oration-43-funeral-encomium-basil', '68-69 (npnf207 lines 42943-42990: Basil held back the exact term, and preached this truth when he could)')],
  'note': {'not_for': ["a claim that Basil plainly wrote that the Spirit is God", "a claim that no council had ruled on any of the customs he lists", "the objectors' own reasons, which we do not have", "a verbatim phrase from the treatise, since no rendering was checked"]}},

'cappadocian.demo.was-jesus-god': {
  'edit': {'exchange': [("the customs no council decreed and every church keeps.", "the customs that Scripture does not command and the churches keep.")]},
  'add_sources': [S('nicaea-325-canons', "canon XX (npnf214 lines 5498-5504)")]},

'cappadocian.story.gregory-constantinople': {
  'edit': {'modern_contrast': [("because no other account exists to adjudicate against.", "because the later historians Socrates and Theodoret add only brief reports, both friendly to him.")]},
  'add_sources': [S('church-historians-socrates-sozomen-theodoret', "Socrates V.7 (npnf202 lines 15003-15006); Theodoret V.8 (npnf203 lines 15803-15843)")]},

'cappadocian.figure.forty-of-sebaste': {
  'edit': {'bridge_line': [("The tradition does not name them one by one; they were honored as one company.", "Our preachers honor the company more than the single names; they were honored as one company.")]},
  'add_sources': [S('basil-letters-general-corpus', "npnf208 Prolegomena, Homily XIX (lines 7755-7800; the editor gives the youngest one's name as Melito)")]},

'cappadocian.figure.eustathius': {
  'edit': {'dates': [("condemned as Pneumatomachian at Constantinople 381, after this world's own effective break with him", "died before the council of Constantinople in 381, which condemned the Pneumatomachians as a group; canon I does not name him")]},
  'add_sources': [S('constantinople-381-and-its-creed', "canon I (npnf214 line 13974: 'the Semi-Arians or Pneumatomachi')")]},

'cappadocian.term.eikon': {
  'edit': {'senses': [("but its own source record names it as an unacquired text -- the famous line is this build's own flagged paraphrase of the argument's thrust, not a verified direct quotation,", "and the Library holds it in Greek (Migne 44). Our English of its famous line is a paraphrase, not a published translation,")]}},
}
