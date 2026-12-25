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
      "Something hidden was made truly present. Most of us left it there. Gregory of Nyssa did not. He set out how it happens. When Christ lived among us, he said, the bread he ate became his body. So now the bread is changed, at once, by the word and the blessing, into that same body. Through it he plants himself in every believer, so that we may share a life that does not decay. That was his account. It was not a rule for us all.")],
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
    'positions': [("his poverty and death were preached as ransom and healing, and the poor who bear his image were named as where that teaching is actually tested", "We preached his death as healing, and some of us as ransom. The poor bear his image, and at their door this teaching is tested")]},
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
  'add_sources': [S('gregory-nyssa-on-the-soul-and-resurrection', "the parables read as allegory (npnf205 lines 38940-39012 and 39355-39365)")],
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
}
