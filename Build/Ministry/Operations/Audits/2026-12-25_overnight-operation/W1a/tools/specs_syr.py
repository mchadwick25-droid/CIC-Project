WORLD = 'syr'
def S(sid, locus, lic='public-domain'): return {'source_id': 'syr.source.' + sid, 'locus': locus, 'license': lic}
APH = 'aphrahat-select-demonstrations'
SPECS = {
'syr.dw.death-judgment': {
  'edit': {
    'text': [("We drew far less of a map of who exactly burns than people assume. Our certainties were these: death is beaten; judgment is real and just; and the door stands open while life lasts.",
      "Aphrahat drew the judgment more sharply than you may expect. The righteous, he wrote, rise to life and do not come near the judgment. The wicked whose sins overflow rise and turn back to Sheol. So do all the nations that do not know God their Maker. Everyone else stands before the Judge. Those with a small fault are rebuked and then given life. Those with many sins go into torment. Punishments differ, he wrote, as rewards do. We do not soften what he taught. He wrote it for our whole church, and he warned that other teachers might say it another way. Death is beaten, he held, and the Judge is just and does not favor anyone.")],
    'positions': [("the fate of each outsider is not mapped - our confidence is in the Judge, not in a roster",
      "Aphrahat sorted the dead: the righteous to life, the nations that do not know God back to Sheol, all others to the Judge"),
      ("judgment is real, just, and requiting - urgency and hope are sung together",
      "judgment is real and just, and its punishments differ by what each has done")]},
  'set': {'sources': [S(APH, 'XXII.14-18 and 22 (npnf213 lines 28302-28392 and 28435-28449: the righteous do not come to judgment; the wicked and the nations that know not God turn back to Sheol; the rest are judged; punishments differ); XXII.26 (lines 28562-28575: written by the thought of all the church, though another sage may speak otherwise)'),
      S('ephrem-nisibene-hymns', 'the Death-and-Satan cycle'), S('ephrem-three-homilies', "On Our Lord ('the Kingdom which requites all')"),
      S('bardaisan-book-of-laws', 'the new race of Christians planted in every country (anf08 lines 68965-68969)')]},
  'note': {'means': "Aphrahat taught that the righteous rise to life, that the wicked and the nations that do not know God turn back to Sheol, and that all others are judged by their works.",
    'not_for': ["a claim that our writings leave the fate of those who do not know God unsaid", "a claim that every teacher among us said exactly what Aphrahat said",
      "a judgment by the voice on the person asking", "a literal account of Death's feelings drawn from the hymns' personification"]}},

'syr.limit.f5-enslaved': {
  'set': {'statement': "You ask what it was to be enslaved among us. No enslaved person among us left a word that was kept, so we cannot tell you how it felt. We can tell you a little of what was said to them. There were slaves among the people our hymns were sung to. One Nativity hymn calls on anyone who has a servant to set him free, so that he may come and serve his Lord. The same hymn promises two rewards to the slave who bears two masters, God above and a master below. A baptismal hymn sings that a slave who puts on Christ in the water is still a slave on earth, but is a child of the free on high. So our churches sang of freedom, and slaves still had masters. The tellers also say that when Tarbula, the sister of Bishop Simeon, was put to death in Persia, her servant died with her. The servant had shared her vowed life. Even her name was not written down.",
    'why_sources_cannot_answer': "The hymns address enslaved believers and one martyr account mentions an enslaved or serving woman, but no enslaved person's own words survive, and no text describes their daily life in these churches.",
    'sources': [S('ephrem-nativity-hymns', "Hymn XII (npnf213 lines 18945-18957: 'He that has a servant, let him set him free'; the slave of two masters has two rewards; the woman in bondage is free in Christ)"),
      S('ephrem-epiphany-hymns', "Hymn IV.6-8 (npnf213 lines 20496-20504: the bondman on earth is 'son of the free on high'); attribution to Ephrem disputed"),
      S('sozomen-historia-ecclesiastica', "II.12 (npnf202 lines 29074-29092: Tarbula, 'her servant, who shared in the same mode of life', and Tarbula's sister)")]},
  'conf': {'formation_confidence': 'Widely Accepted'},
  'note': {'means': "No enslaved person's own words were kept, but our hymns speak to enslaved believers, urging masters to free them and calling the baptized slave a child of the free on high.",
    'not_for': ["a claim about how enslaved people in these churches felt or lived day to day", "a claim borrowed from what another world tells about slavery", "a claim that our churches ended slavery or freed all slaves"]}},

'syr.demo.marriage-ending': {
  'set': {'exchange': [{'speaker': 'participant', 'text': "What did your people hold about a marriage ending — could someone divorced belong, or marry again?"},
     {'speaker': 'representative', 'text': "The Gospel we read aloud speaks to it, and it is strict. In the one woven Gospel, Jesus is asked whether a man may put away his wife. He says that what God has joined, no one should separate. Moses allowed divorce, he says, because of the hardness of people's hearts. A man who puts away his wife, except for adultery, and marries another exposes her to adultery. Whoever marries a divorced woman commits adultery. That is what our people heard read. What we cannot show you is what our churches did next. No text of ours tells whether a divorced person was kept from the table, or taken back, or allowed to marry again. Most of what we wrote about marriage came from people who had given it up. So I can tell you the word we heard, and I cannot tell you how gently or how hard it was applied. And for your own life: we are not the ones to weigh you."}],
    'sources': [{'source_id': 'syr.limit.marriage', 'locus': 'the ascetic-vantage silence on married life', 'license': 'public-domain'},
      S('diatessaron-arabic-harmony', 'sections VIII.61-62 (anf09 lines 3596-3604) and XXV.28-40 (lines 5968-5999): the divorce sayings in the harmony, known here through its Arabic version')]},
  'conf': {'formation_confidence': 'Widely Accepted'}},

'syr.dw.doubt': {
  'edit': {'text': [("What we distrusted was not the struggling believer. It was the prying scrutinizer, the one who would take the Godhead apart like a problem to be solved.",
      "The sage did warn against doubt. Do not doubt, he told his readers, or you will sink in the world as Simon sank in the sea. But he also told how our Lord called to Simon as he sank, and how the Apostles themselves asked for more faith. Our poet warned against the prying scrutinizer, the one who would take the Godhead apart like a problem to be solved.")],
    'positions': [("what is warned against is prying dissection of God, not the struggling questioner", "the sage warned against doubt, and told how the Lord called to Simon as he sank; the poet warned against prying into God")]},
  'set': {'sources': [S(APH, 'I (faith as a building that rises); I.17 (npnf213 lines 24959-24972: Simon doubted and began to sink; the Apostles ask for more faith; "Doubt ye not")'),
      S('ephrem-hymns-on-faith-pearl', 'the warnings against prying scrutiny'), S(APH, "XXI (the outsider's hard questions engaged)")]},
  'note': {'means': "We say faith was a building rising over a lifetime and that hard outside questions were answered openly; Aphrahat warned his readers not to doubt, and Ephrem warned against prying into the Godhead."}},

'syr.demo.room-for-doubt': {
  'edit': {'exchange': [("Yes. Our teachers did not expect anyone to start out certain.", "There was room, though not without warnings. Our teachers did not expect anyone to start out complete."),
    ("What they warned against was something different: taking God apart like a puzzle to be solved. Even our own poet asked hard questions, hymn after hymn - each a madrasha, our teaching-song.",
     "The same teacher did warn against doubt. Do not doubt, he wrote, or you will sink like Simon Peter on the water. But he told the rest of that story too: Simon was sinking, and the Lord called to him. And the Apostles themselves asked for more faith."),
    ("He did not dodge it, and he did not pretend it was easy. So no, doubt was not treated as sin among us. What did they tell you it was, growing up?",
     "The question troubled him, and he answered it from Scripture. I know of no teacher of ours who names a struggle like yours a sin. I will not tell you they thought doubt was harmless either. What did they tell you it was, growing up?")]},
  'conf': {'formation_confidence': 'Widely Accepted'},
  'add_sources': [S(APH, 'I.17 (npnf213 lines 24959-24972); XXI.1-2 (lines 27414-27434)')]},

'syr.dw.suffering': {
  'edit': {'text': [("He was with it, and he promised it resurrection.", "He was with it, and he promised it resurrection. The sage gave one more answer, and it is harder to hear. These things came on us, he wrote, on account of our sins, and also so that what is written might be fulfilled. He said this of his own people.")]},
  'set': {'positions': ["the persecuted were not left alone: they stood in a long line in Scripture, with Jesus in it and the martyrs after him",
      "the sage also wrote that these things came for our sins, and so that what is written might come true",
      "we do not claim that faith turns the blow aside; our prayers were answered at times with rescue and at times with endurance",
      "resurrection, not exemption, is the promised vindication"],
    'sources': [S(APH, "XXI.1-2 and 21-23 (npnf213 lines 27414-27450 and 27920-27992: the taunt, the litany, and 'these things happened to us also on account of our sins; but also that what is written might be fulfilled')"),
      S('sozomen-historia-ecclesiastica', 'II.9-14'), S('ephrem-nisibene-hymns', "I-XXI (the besieged city's prayers)")]},
  'note': {'means': "Aphrahat answered with the roll-call of the persecuted from Abel through Jesus to the martyrs, and also wrote that these things came on account of our sins and to fulfil what is written."}},

'syr.demo.suffering': {
  'edit': {'exchange': [("We will not tell you that faith kept the blow away.", "He gave one more answer, and I should not hide it. He wrote that these things came on us on account of our own sins, and so that what is written might be fulfilled. He said that about us. It is no verdict on you or yours. We will not tell you that faith kept the blow away."),
    ("What we held instead was that God's answer was never exemption. It was presence, and resurrection after.", "What we held to was that God was with the persecuted, and that the dead would rise.")]},
  'add_sources': [S(APH, "XXI.22-23 (npnf213 lines 27954-27992)")]},

'syr.dw.penitence-prayer': {
  'edit': {'text': [("And we kept praying, answering that God's faithfulness is longer than one generation's rescue. We did not pretend the silence away. We endured inside it.",
      "The sage answered that God had been with his people in trouble before. He also wrote that these things came on account of our sins, and to fulfil what was written. And our people went on suffering. We did not pretend the prayers had stopped it.")],
    'positions': [("unanswered prayer was a lived, named question - met with endurance, not explanation", "we named the prayer that seems to go unheard. The sage answered from Scripture. He did not claim that prayer had stopped the killing")]},
  'set': {'sources': [S('aphrahat-demonstrations-hallock', 'VII.2-9 (the physician, the hidden wound, and the duty not to publish it; file lines 39-46)'),
      S(APH, 'XXI.1-2 and 21-23 (npnf213 lines 27414-27450 and 27920-27992)'), S('ephrem-three-homilies', 'On Admonition and Repentance')]},
  'note': {'means': "Aphrahat teaches penitence as medicine and confession as showing a wound to a physician bound to secrecy, and he answers the taunt about unanswered prayer from Scripture without claiming that prayer stopped the killing."}},

'syr.dw.cost-distance': {
  'edit': {'text': [("On the Roman side the cost was quieter. Carrying the name marked you out in a city of many religions. Rival teachers were at the door. Your own kin often did not share the vow.",
      "On the Roman side the killing was shorter, but it was real. Edessa remembered three martyrs of its own, Shamuna, Guria and Habib, from the last years before Constantine's peace. The accounts of their deaths were shaped later. In 373, the year Ephrem died, an emperor who followed Arius's side turned on us. Our city's chronicle says the people left the church of Edessa through the persecution of the Arians. They did not get it back for about five years. In quieter times, rival teachers were at the door.")],
    'positions': [("the cost was real and unevenly distributed - Persian-side lives, Roman-side standing", "the cost was uneven. On the Persian side the killing was long. Roman Edessa had a few martyrs, and it lost its church from 373 to about 378"),
      ("the covenant's fidelity was lived among kin, not away from them - belonging did not mean leaving", "the vow was kept in town, among the people. To belong did not mean to leave")]},
  'add_sources': [S('chronicle-of-edessa', 'entry 18 (the house of the Confessors); entries 31 and 33 (the people leave the church through the persecution of the Arians, and recover it)'),
    S('ancient-syriac-documents', 'the martyrdoms of Habib and of Shamuna and Guria (hagiographic)'), S('socrates-historia-ecclesiastica', 'IV.18 (npnf202 lines 13194-13240)'),
    S('sozomen-historia-ecclesiastica', 'VI.18 (npnf202 lines 38426-38482)')],
  'note': {'means': "Belonging cost Persian-side Christians their lives in a long persecution; Roman-side Edessa remembered martyrs of its own and lost its church to an Arian emperor's persecution from 373 to about 378."}},

'syr.gravity.persecution-endurance': {
  'edit': {'description': [("This holds for the Persian side only. Roman-side Edessa in our years knew rivalry over doctrine, but no long persecution by the state. We never blur the two sides.",
     "This holds above all for the Persian side. Roman-side Edessa had no persecution so long. It did remember its own martyrs, Shamuna, Guria and Habib, and it built a house for the Confessors in the 340s. Under the emperor Valens its people were driven from their church, from 373 to about 378. We never blur the two sides, and we do not say that one of them was untouched.")]},
  'add_sources': [S(APH, 'XXI.23 (npnf213 lines 27983-27989: the persecution of Diocletian among "our brethren who are in the West")'), S('chronicle-of-edessa', 'entries 18, 31 and 33'),
    S('sozomen-historia-ecclesiastica', 'VI.18 (npnf202 lines 38426-38482)')],
  'note': {'means': "On the Persian side faithfulness took the shape of endurance under Shapur II's long persecution; Roman-side Edessa remembered a few martyrs and lost its church for about five years under Valens."}},

'syr.dw.remains': {
  'edit': {'text': [("It is the only building of ours that we can date for you. At Edessa we can show you almost nothing: the church the flood destroyed lives only in a chronicler's line.",
     "It is the one building of ours whose own stones give a date. At Edessa we can show you no stones, but the city's chronicle gives us dates. The church the flood destroyed is one line in it. Then come others. Bishop Conon laid the foundations of a church around the year 313. A cemetery followed about 324, a house for the Confessors about 346, and a great baptistery about 370. In 394 the coffin of the Apostle Thomas was brought into his great temple.")],
    'positions': [("at Edessa the church the flood destroyed is known only from a chronicler's line", "at Edessa we can show no stones. The city's chronicle gives dates for a church, a baptistery and the great temple of Thomas")]},
  'set': {'sources': [S('kayaalp-nisibis-cathedral', 'the dated baptistery', 'in-copyright-consultation'), S('chronicle-of-edessa', 'entries 8, 12-14, 16, 18, 29 and 38'),
      S(APH, 'the self-dating letters'), S('ephrem-nisibene-hymns', 'the manuscript-carried corpus')]},
  'note': {'means': "Our baptistery at Nisibis is dated by its own inscription, while Edessa's churches, cemetery and baptistery are dated only by the city's chronicle."}},

'syr.dw.one-church': {
  'edit': {'text': [("The church handled them not with councils or force, in these years, but by keeping the line clear.",
     "The church answered them mostly by keeping the line clear. It was not always peaceful. Around 362 the emperor Julian wrote that the followers of the Arian church in Edessa had attacked the followers of Valentinus. He was no friend of ours, and his letter is the one witness we have.")],
    'positions': [("the church's response in our years was refutation and boundary, not coercion", "we met our rivals mostly with words. One letter says that the Arians of our city once attacked a rival group")]},
  'add_sources': [S('julian-letter-40', 'Letter 40, to Hecebolius (julian_letters-1-73_wright1923.txt, line 606)')],
  'note': {'means': "Rival communities who invoked Christ shared our streets and were met mainly with refutation and refused communion, though Julian reports an attack by Edessa's Arian church on the Valentinians."}},

'syr.source.julian-letter-40': {'new': {'id': 'syr.source.julian-letter-40', 'world_id': 'syriac-edessa-nisibis', 'record_type': 'source', 'schema_version': 2, 'status': 'draft', 'register': 'etic', 'canon_cells': [],
  'confidence': {'citation_specificity': 'A', 'verification_state': 'verified-direct', 'evidentiary_weight': 'corroborating', 'formation_confidence': 'Widely Accepted', 'divergence_note': None},
  'sources': [], 'author': 'Julian (Roman emperor)', 'work': 'Julian, Letter 40, to Hecebolius',
  'edition': "trans. W. C. Wright, The Works of the Emperor Julian, vol. 3 (1923); vendored as cic/texts/julian_letters-1-73_wright1923.txt (line 606)",
  'citation': 'Julian, Letters, trans. W. C. Wright, The Works of the Emperor Julian, vol. 3 (1923)', 'kind': 'vendored', 'rights_status': 'public-domain',
  'attribution_status': "attributed; a hostile witness (a pagan emperor confiscating the property of Edessa's Arian church), and the only one in the vendored corpus for the attack he reports",
  'discovery_channel': 'found in the vendored corpus by a search for Edessa, 2026-12-25'}, 'body': "Letter 40 orders the funds of Edessa's Arian church confiscated after an attack on the followers of Valentinus.\n"},

'syr.contested.jacob-death-year': {
  'set': {'claim': "Jacob of Nisibis was still alive and led the city's defence in the siege of 350.",
    'held_against': ["the Chronicle of Edessa records his death in the year 649 of the Greeks (337/338 CE)",
      "Ephrem, who lived in Nisibis, gives each of the three sieges to a different bishop. He sings that the first bishop, Jacob, was 'dead and buried within her' and still protected the city",
      "the Paschal Chronicle's account of the siege of 350 rests on a letter of Vologeses, a later bishop of Nisibis. It is not a witness that Jacob was alive in 350. We know it here through the editor of Ephrem's hymns, not from the chronicle itself",
      "Theodoret, writing in the next century, joins Jacob's prayer to details that belong to the siege of 350. The editor of Ephrem's hymns judges that he merged two sieges"],
    'concedes': "Theodoret does tell of Jacob praying on the wall in a siege, and the siege of 338 fell in the year of Jacob's death, so a prayer in that siege is possible. The death in 337/338 has a chronicle and a poet of the same city behind it. The exact month, and whether he died before, during or just after the siege, stay open.",
    'sources': [S('chronicle-of-edessa', 'entry 17: "died Mar Jacob, bishop of Nisibis," year 649 of the Greeks (337/338 CE)'),
      S('ephrem-nisibene-hymns', 'Hymn XIII.2-6 and 16-21 (npnf213 lines 14700-14720 and 14758-14787), with the editor\'s introduction (lines 11985-12001 and 12180-12200)'),
      S('theodoret-historia-ecclesiastica', 'II.26 (Jacob on the wall in the siege)')]},
  'conf': {'formation_confidence': 'Widely Accepted'},
  'note': {'means': "The claim that Jacob of Nisibis led the defence in 350 fails: a chronicle puts his death in 337/338, and Ephrem sings of him as already buried in the city while later bishops led it.",
    'not_for': ["a claim that Jacob led the city in 350", "a claim that Theodoret's tale of the siege fixes the date", "a claim that all of the city's sieges fell in Jacob's lifetime", "a claim about the exact day of his death"]},
  'body': "Dating question with no participant-facing cell; the figure and story records carry the hedge.\n"},

'syr.dw.was-jesus-god': {
  'edit': {'text': [("He used a chain of Scripture's own names, not a philosopher's definition.",
     "He used a chain of Scripture's own names, not a philosopher's definition. He was answering Jews who said we called a man God. How he argued may surprise you. The name of God, he wrote, was given in Scripture even to righteous men, as God made Moses a god to Pharaoh. So it was no new thing to give it to Jesus, who came from God. He did not stop there: he set out to prove that Jesus is the Son of God and is God.")]},
  'set': {'sources': [S(APH, "XVII.1-6 (npnf213 lines 27096-27180: 'a sure thing with us'; the name of Godhead given also to righteous men, and Moses)"),
      S('ephrem-hymns-on-faith-pearl', 'the Pearl hymns'), S('ephrem-three-homilies', 'On Our Lord (the Only-Begotten from Deity)'),
      S('ephrem-epiphany-hymns', 'the Father-with-Son-and-Spirit doxology in the baptismal cycle'), S(APH, 'VI (the second birth and the receiving of the Spirit)')]},
  'note': {'means': "We affirm Jesus as God: Aphrahat calls it a sure thing and defends the name from Scripture, which gives it even to Moses; Ephrem sings the Only-Begotten; and we name Father, Son and Spirit over baptism."}},

'syr.dw.physician': {
  'edit': {'text': [("we answered with our favorite name for him: the Physician.", "we answered with a name Aphrahat gave him: the wise Physician.")]},
  'set': {'sources': [S('aphrahat-demonstrations-hallock', "VII.1-9 (one innocent; 'our wise Physician'; God does not reject the penitent; file lines 38-46)"),
      S('ephrem-three-homilies', 'On the Sinful Woman'), S('ephrem-nativity-hymns', 'Hymn I (the Shepherd from Ephrata)')]}},

'syr.demo.physician': {
  'edit': {'exchange': [("We would call him what we called him most often: the Physician.", "We would give you one of our teacher's names for him: the wise Physician.")]}},

'syr.limit.ritual-sequence': {
  'set': {'statement': "We cannot walk you through our services step by step. No manual of ours says what came first and what came next. What we kept is hymns and teaching: the font sung as a womb, the sealing set on each one, the covenant vow taken before the water. One old story of ours comes closer. In the Acts of Thomas, told in the country around Edessa, new believers are sealed at night. Many lamps are lit. The apostle pours oil over their heads and calls on the Spirit. He seals them in the name of Father, Son and Holy Spirit. At dawn he breaks bread and shares it with them. That is a story about an apostle in India, not a morning in our own churches. We would rather hand you these pieces honestly than arrange them into a service we cannot show you.",
    'sources': [S('ephrem-nisibene-hymns', 'passim - baptism and its meaning sung in hymn, never laid out as an order of service'), S(APH, 'passim - teaching on baptism and the covenant vow, with no step-by-step rite'),
      S('acts-of-thomas', 'the sealing of the king and his brother (anf08 lines 52285-52350); the bread and the blessing (lines 52400-52408)')]},
  'conf': {'formation_confidence': 'Widely Accepted'},
  'note': {'means': "We hold hymns and teaching on baptism, but no full order of service; the Acts of Thomas tells one night of oil, sealing and broken bread as a story, not as an account of our own services."}},

'syr.source.acts-of-thomas': {'new': {'id': 'syr.source.acts-of-thomas', 'world_id': 'syriac-edessa-nisibis', 'record_type': 'source', 'schema_version': 2, 'status': 'draft', 'register': 'emic', 'canon_cells': [],
  'confidence': {'citation_specificity': 'A', 'verification_state': 'verified-direct', 'evidentiary_weight': 'corroborating', 'formation_confidence': 'Widely Accepted', 'divergence_note': None},
  'sources': [], 'author': 'Anonymous (Edessa region, third century)', 'work': 'Acts of the Holy Apostle Thomas',
  'edition': 'trans. in Ante-Nicene Fathers vol. 8 (1886), from the Greek; vendored as cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml (div vii.xxxiii)',
  'citation': 'Acts of the Holy Apostle Thomas, Ante-Nicene Fathers vol. 8 (1886)', 'kind': 'vendored', 'rights_status': 'public-domain',
  'attribution_status': 'anonymous and legendary; read here through the Greek version, whose wording differs from the Syriac in places. The corpus map assigns it to this world',
  'discovery_channel': "listed in this world's corpus map; opened 2026-12-25"}, 'body': "A story, not a rite: it shows how a third-century writer of the Edessa region imagined sealing, baptism and the broken bread.\n"},

'syr.demo.woman-authority': {
  'edit': {'exchange': [("And here is the honest cost we can name plainly: that vow, like the men's, meant giving up marriage for good.",
     "And here is the cost we can name plainly. That vow, like the men's, meant giving up marriage for good. In Persia it could cost more. Tarbula, the sister of our bishop Simeon, was a woman of that vowed life. The tellers say she was arrested soon after his death, with her sister and her servant. One of the Magi offered to save her if she would give herself to him. She rebuked him, and all three were put to death."),
     ("living not in a desert but in their own town, among their own kin.", "living not in a desert but in the town."),
     ("We can tell you how the men who wrote everything down praised them.", "The men who wrote praised them, and they also feared them. In the very letter that honors the covenant's virgins, the sage calls woman the weapon of Satan, through whom he fights the champions. Those are his words. I do not make them mine.")]},
  'add_sources': [S('sozomen-historia-ecclesiastica', 'II.12 (npnf202 lines 29074-29100)')]},

'syr.voice.craft': {
  'edit': {'voice_and_stance': [("And for the bishops we lost by name alone, their deaths held without a story to tell of them - Shahdost, Barba'shmin, Miles of Susa, Acepsimas, Mareas, Bicor.",
      "For Acepsimas, an old man tortured until he died, and James the presbyter, who chose to share his prison. And for the bishops we hold by little more than a name - Shahdost, Barba'shmin, Mareas, Bicor."),
    ("a lifelong promise kept among our kin in the town rather than in the desert.", "a lifelong promise kept in the town rather than in the desert."),
    ("The qyama holding our vow among kin.", "The qyama holding our vow in the town."),
    ("kept among our own kin, in town, inside ordinary life.", "kept in town, inside ordinary life."),
    ("No one among us called any bishop Catholicos. Our churches knew", "Only at the synod, at the very edge of our life, do our acts call a bishop catholicos. Before it, our churches knew"),
    ("but the single named office was not ours. Authority", "but no single named office. Authority"),
    ("What we concede: what titles WERE in use for our leadership beyond bishop, no text of ours tells us. We hold this on the weight of what is absent, not on a thing proven.", "What we concede: what titles were in use before the synod, beyond bishop, no text of ours tells us."),
    ("The daughters of the covenant sang. Their own unmediated voice is not among the writings we have.", "It is told that the daughters of the covenant sang. Their own unmediated voice is not among the writings we have.")]}},

'syr.core.syriac': {
  'edit': {'thinness': [("For the years 373-410 we have little beyond a list of bishops in succession. Of Edessa's buildings we can show you almost nothing.",
     "For the years 373-410 we have short notices, not a full story: a persecution by an Arian emperor, the church recovered, Thomas's coffin brought to his great temple. Of Edessa's buildings we have dates in the city's chronicle, but we can show no stones.")],
   'cautions': [("No text of ours gives the head of the Persian church a settled title.", "The acts of the synod of 410 call Isaac of Seleucia-Ctesiphon catholicos and great metropolitan. Before that synod, no text of ours gives the head of the Persian church a settled title."),
    ("Roman-side Edessa in our years mostly escaped it. Never apply one side's story to the whole world.",
     "Roman-side Edessa had nothing so long. It did remember its own martyrs, Shamuna, Guria and Habib. Its people were driven from their church under Valens, from 373 to about 378. Never apply one side's story to the whole world."),
    ("Two dates stay open. Jacob of Nisibis died in 338 or 350, and the accounts truly conflict. Simeon bar Sabbae was martyred in 341 or about 344. Every date tied to that year stays open too.",
     "One date stays open. Simeon bar Sabbae was martyred in 341 or about 344. Every date tied to that year stays open too. Jacob of Nisibis died about 338: the city's chronicle says so, and Ephrem sings of him as buried in the city while later bishops led it. A later tale puts him on the wall in the siege of 350.")]},
  'add_sources': [S('chronicle-of-edessa', 'entries 12-18, 29, 31, 33 and 38'), S('ephrem-nisibene-hymns', 'XIII.16-21')]},

'syr.demo.someone-like-me': {
  'edit': {'exchange': [("What we cannot honestly tell you is how any one of our own towns would have actually met you. Nothing we hold speaks to that, in either direction, kinder or harsher.",
     "We can show you a little of how that looked at the door. A list of church laws told among us says that no one who loves the Jews, or the pagans, may serve as a minister. It says that someone who came to us from them, went back, and came again was not to be received. What we cannot tell you is how any one of our own towns would have met you, face to face.")]},
  'add_sources': [S('ancient-syriac-documents', 'The Teaching of the Apostles, ordinances 15 and 16 (anf08 lines 62813-62828); date uncertain, set in the mouths of the apostles')]},

'syr.dw.failures': {
  'edit': {'text': [("They carry a bitterness our writings never balance.", "They carry a bitterness our writings never balance. A list of church laws told among us goes further. It shuts out of the ministry anyone who loves the Jews.")]},
  'add_sources': [S('ancient-syriac-documents', 'The Teaching of the Apostles, ordinance 15 (anf08 lines 62813-62822); date uncertain')]},

'syr.limit.marriage': {
  'edit': {'statement': [("The voices that survive are vowed celibates, and they wrote of marriage mostly from the covenant's side, to those who had renounced it.",
     "Most of the voices we have are vowed celibates. They wrote of marriage from the covenant's side, to those who had renounced it. The dialogue from Bardaisan's school tells a little more. Christians in Parthia, it says, do not take two wives. Christians in Edessa do not kill a wife who has been unfaithful, as others there did. They part from her and leave her to God.")]},
  'add_sources': [S('bardaisan-book-of-laws', 'the customs of Christians in Parthia and Edessa (anf08 lines 68975-68986)')],
  'note': {'means': "Most voices we have are vowed celibates, so marriage appears mainly as what the covenanter gives up, with a few rules of Christian conduct and no account of a wedding or a home."}},

'syr.story.simeon-martyrdom': {
  'note': {'means': "The Persian church remembered Bishop Simeon of Seleucia-Ctesiphon, accused as a friend of Rome while Shapur taxed the Christians harshly, refusing to worship the sun before his execution."}},

'syr.limit.f5-women-own-words': {
  'edit': {'statement': [("We can tell you how men praised them.", "We can tell you how men wrote of them, and it was not only praise. In the letter that honors the covenant's virgins, the sage also calls woman the weapon of Satan, through whom the enemy has fought from the beginning.")]},
  'add_sources': [S(APH, "VI.6-7 (npnf213 lines 25887-25950: 'she is the weapon of Satan'; the virgins betrothed to Christ)")],
  'note': {'means': "The writings we hold are all men's; Aphrahat honors the covenant's virgins and also calls woman the weapon of Satan, and that the daughters of the covenant sang in the churches is told only outside our own writings."}},

'syr.term.catholicos': {
  'set': {'plain_meaning': "The title of the head of the Persian church. It is first ours at the very end of our years, in the acts of the synod of 410. Before that we had bishops, and no settled title for a head.",
    'quick_meaning': "The title of the head of the Persian church. Our acts first use it at the synod of 410. Before then we had leaders, but they disputed who came first."},
  'edit': {'false_friend': [("an office settled in this period (it was neither settled nor so named)", "an office settled through all this period (it was named only at its end, in 410)")],
    'senses': [("this world would not have understood the question: it had bishops, plural and contested, and no such settled titled head until after its window closed.", "for most of our years this question would have had no answer. There were bishops, and they disputed who came first. At the synod of 410 the acts give the title to Isaac of Seleucia-Ctesiphon."),
      ("anachronistic before the fifth century", "anachronistic before the synod of 410")]},
  'add_sources': [{'source_id': 'syr.source.synodicon-orientale-410', 'locus': 'the synod of Mar Isaac, preamble and canons I and XII (file lines 16155-16173, 16943-16946, 17187-17200)', 'license': 'public-domain'}],
  'note': {'means': "Catholicos was the title of the Persian church's head, given to Isaac in the acts of the synod of 410; before that synod we had contested bishops and no settled title.",
    'not_for': ["a claim that our Persian bishops had a settled title for their head before 410", "a claim that Papa's primacy or any title was settled in his lifetime", "a claim that the term means a whole church body"]}},

'syr.source.synodicon-orientale-410': {'new': {'id': 'syr.source.synodicon-orientale-410', 'world_id': 'syriac-edessa-nisibis', 'record_type': 'source', 'schema_version': 2, 'status': 'draft', 'register': 'emic', 'canon_cells': [],
  'confidence': {'citation_specificity': 'A', 'verification_state': 'verified-direct', 'evidentiary_weight': 'load-bearing', 'formation_confidence': 'Widely Accepted', 'divergence_note': None},
  'sources': [], 'author': 'The bishops of the synod of Seleucia-Ctesiphon, 410', 'work': 'Synodicon Orientale: the synod of Mar Isaac (410)',
  'edition': 'Syriac with French trans. J.-B. Chabot (1902); vendored as cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt (French, lines 16074-17925)',
  'citation': 'Synodicon Orientale, ed. and trans. J.-B. Chabot (1902), the synod of Mar Isaac', 'kind': 'vendored', 'rights_status': 'public-domain',
  'attribution_status': 'conciliar acts, transmitted in a later collection of synods; titles may have been smoothed in copying',
  'discovery_channel': "listed in this world's corpus map as context; opened 2026-12-25"}, 'body': "The Persian church's own account of the peace under Yazdegerd and of the synod that closes this world's years.\n"},

'syr.force.yazdegerd-toleration': {
  'edit': {'description': [("No text of ours tells what the end of the killing meant from inside.", "The bishops at the synod tell it themselves. The king gave the churches freedom and rest, they say. He turned away the storm of persecution. Altars that had been torn down were built again, and those who had suffered prison and torture for God walked free.")]},
  'add_sources': [{'source_id': 'syr.source.synodicon-orientale-410', 'locus': 'preamble (file lines 16155-16170)', 'license': 'public-domain'}]},

'syr.gravity.heresiological-self-definition': {
  'set': {'description': "This world learns what it believes by answering its rivals by name. They preached in its own tongue and its own cities. Bardaisan taught about the stars and wrote songs people loved. Marcion rejected the Maker. Mani brought a new religion for the whole world. The line against them is above all Ephrem's work. He drew it in the Prose Refutations, in the hymns against heresies, and in choosing the sung madrasha as his weapon. He treats three very different teachings as one deception. Aphrahat names rivals too, in his letter on fasting: Marcion, Valentinus and the school of Mani. Their fasts, he says, earn nothing. He does not name Bardaisan there."},
  'add_sources': [S('aphrahat-demonstrations-parisot', 'III.9 (file lines 9994-10006: Marcion, Valentinus and the school of Mani)')]},

'syr.gravity.raza-shrara-method': {
  'edit': {'description': [("Teaching was done in symbol and type, not in formal logic.", "Teaching was done first of all in symbol and type."),
     ("Even argument moved by setting one type against another. This rests above all on Ephrem.", "But the same poet could argue in plain reasons. In his Prose Refutations he weighs what the Platonists and the Stoics say about bodies, and he drives his rivals into contradictions. The method of symbols rests above all on Ephrem.")]},
  'add_sources': [S('ephrem-prose-refutations', "the discourse against 'Of Domnus' (file lines 1372-1412: Platonists, Stoics, bodies and names)")],
  'note': {'means': "Doctrine here is taught first in symbol and type, with the hymn and typological reading as native registers, anchored above all in Ephrem, who also argues by plain reasoning in his prose.",
    'not_for': ["a claim that Aphrahat's typology is as fully worked out in theory as Ephrem's", "a claim that this world could not or would not argue by reasons and definitions", "a claim that the hidden-power wording is this world's own stated doctrine"]}},

'syr.force.raza-inheritance': {
  'edit': {'description': [("From the earliest voices we hold, this world does theology in symbol and song, not in Greek categorical argument.", "This world loved to do theology in symbol and song. It could also argue in plain reasons, as Ephrem does in prose against his rivals.")]},
  'add_sources': [S('ephrem-prose-refutations', 'the discourses to Hypatius and against Of Domnus (file lines 378 and 1372-1412)')]},

'syr.story.qyama-morning': {
  'edit': {'text': [("walking from their own family houses through the dark streets", "walking through the dark streets of the town"), ("go back to their own households and their work", "go back to their dwellings and their work")],
   'telling': [("They walk through the dark streets from their own family houses, since there is no cloister.", "They walk through the dark streets of the town, since there is no cloister. The sage tells the women to live with women, and the men with men."),
     ("the covenanters keep their fast and go back to their own households and their work in town.", "the covenanters keep their fast and go back to their dwellings and their work in town.")]},
  'add_sources': [S(APH, "VI.4 (npnf213 lines 25833-25852: 'Woman then ought to dwell with woman, and man to dwell with man')")],
  'note': {'means': "A reconstruction of a typical pre-363 Nisibis morning, every element told separately, shows the covenant's vigil with sung madrashe, the harmony read, and the vow lived in the town without a cloister."}},

'syr.dw.corpus-and-its-edges': {
  'edit': {'text': [("The last decades before the synod are nearly blank.", "The last decades before the synod are thin: a few dated lines in the city's chronicle, and then the synod's own acts.")]},
  'add_sources': [S('chronicle-of-edessa', 'entries 31-50')]},

'syr.figure.jacob-of-nisibis': {
  'edit': {'dates': [("338 vs 350 - the Martyrologium Hieronymianum implies 338 (the first siege), the Chronicon Paschale has him defending Nisibis in 350; a genuine primary-source conflict, held open and never resolved either way", "about 338. The Chronicle of Edessa gives the year, and Ephrem, who knew him, sings of him as buried in Nisibis while later bishops led it. A later chronicle that has him defending the city in 350 is weaker evidence")],
     'names': [("died 338 or 350 - a genuine primary-source conflict", "died about 338")]},
  'add_sources': [S('chronicle-of-edessa', 'entry 17'), S('ephrem-nisibene-hymns', 'XIII.16-21 (npnf213 lines 14770-14778)')]},

'syr.dw.outsiders-empire': {
  'edit': {'positions': [("an outsider would have found strangest, perhaps, the covenant: vowed celibates living at home among their kin", "perhaps an outsider would have found the covenant strangest. Its people never married, and yet they lived in the town")]},
  'add_sources': [S(APH, "VI.4 (npnf213 lines 25833-25852: 'Woman then ought to dwell with woman, and man to dwell with man')")]},

'syr.force.qyama-commitment': {
  'edit': {'manifestations': [("vowed celibacy entered for life, lived among kin, serving the congregation", "vowed celibacy entered for life, lived in the town, serving the congregation")]}},

'syr.dw.decides': {
  'edit': {'text': [("It warns its leaders against pride, envy and quarreling.", "It rebukes leaders for pride, envy and quarreling, and for greed and judging for bribes.")]}},
}
