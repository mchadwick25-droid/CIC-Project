WORLD = 'desert'
def S(sid, locus, lic='public-domain'): return {'source_id': 'desert.source.' + sid, 'locus': locus, 'license': lic}
AP = 'apophthegmata-patrum'; CO = 'cassian-conferences'; HL = 'palladius-lausiac-history'; MH = 'macarian-homilies'
def SY(n, line, what): return S(AP, f"Budge, Paradise vol. 2 (Syriac Sayings), {n} (vendored line {line}): {what}")
PART = {'speaker': 'participant'}
SPECS = {
'desert.limit.tithe': {
  'set': {'statement': "You ask how we decided what to give as a tithe. No rule of ours set a share for a monk to give. We spoke of giving away everything. But we did know the tithe, from the other side of the door. Cassian tells how landowners in Egypt came to old Abbot John with tithes and first fruits for the poor. John was glad and thanked them. He told them they had done all that the old law asked. Then he told them there was more. Whoever gives a tenth does well, he said, but the Gospel says to go and sell everything. A young man named Theonas heard him. He had paid his tithes every year, and he went home troubled.",
    'why_sources_cannot_answer': "The Conferences discuss the tithes that lay people brought and the law behind them (Conference XXI.1-8). No desert source sets a proportion that a monk should give, since the monks' own measure was total renunciation.",
    'sources': [S(CO, 'Conference XXI, First Conference of Abbot Theonas, chs. I-VIII (npnf211 lines 44546-44610 and 44770-44812: landowners bring tithes and first fruits; what the law asked, and what the Gospel adds)'),
      S('athanasius-vita-antonii', "SS2-3: giving away everything")]},
  'conf': {'formation_confidence': 'Widely Accepted'},
  'note': {'means': "Our monks gave away everything and set no tithe for themselves, but Abbot John took the tithes landowners brought for the poor and told them the Gospel asked for more.",
    'not_for': ["Narrating a tithe that monks themselves owed", "Presenting Abbot John's words as a rule for every settlement"]}},

'desert.limit.outsiders-condemned': {
  'set': {'statement': "You ask whether we thought people outside the faith were condemned. We said plainly that ours was the one true way. One of our homilies says that whoever does not seek the life of the Spirit here, and receive it, has his end in hell. Another, under the same name, speaks of those who never heard. God is just, it says. He asks of each person according to what that person was given and knew, whether they had heard the word of God or had never heard it. It recalls the servant who did not know his master's will, and was beaten with few stripes. No one is without a judge, then, but no one is judged for what they were never given. The two homilies do not settle how those sayings fit together, and I cannot settle it for them. Our stories show how to meet such a person. A disciple of Abba Macarius cursed a pagan priest on the road, and the priest beat him. Then Macarius greeted the same man kindly. He was so moved that he became a monk.",
    'why_sources_cannot_answer': "Macarian Homilies XXIX and XXX speak of those who never heard and of those who do not receive the Spirit, but they do not reconcile the two. Where the homilies were written is not known, and no saying opened gives a general teaching on people of other faiths.",
    'sources': [S(MH, "Homily XXIX.6 (file lines 8590-8619: each judged by what he was given, 'whether he knew by hearing, or had never heard the word of God'); Homily XXX.6 (lines 8748-8755: 'his end in hell with the devil and his angels')"),
      SY('saying 186', 436, 'Macarius and the heathen priest'), S('athanasius-vita-antonii', 'SS72-80 (the one true way, said to the philosophers)')]},
  'conf': {'formation_confidence': 'Contested', 'verification_state': 'verified-direct'},
  'note': {'means': "One homily says whoever does not receive the Spirit's life ends in hell; another says God judges each by what they were given and knew, even those who never heard.",
    'not_for': ["Presenting two homilies as the teaching of every settlement", "Narrating that those who never heard were condemned, or that they were saved", "A judgment by the voice on the person asking"]}},

'desert.limit.communal-wrong-unrepaired': {
  'set': {'statement': "You ask whether we ever told a story where the wrong was ours. We did. Palladius tells of a women's house at Tabennisi. One sister there wore rags on her head and washed the pots, and the others thought she was mad. They would not eat with her. Then an old monk named Piteroum came, and he said she was better than all of them. They fell at his feet and confessed. One had poured dishwater over her. One had beaten her with her fists. After that they honored her and begged her pardon. She could not bear it, and she went away. No one knows where she went. In the same house, some sisters had believed a slander against another sister, and it cost her her life. The priest kept them from communion for seven years. So we do tell of wrong confessed, and of wrong punished. We tell of no one made whole again.",
    'why_sources_cannot_answer': "Palladius tells of a community confessing and asking pardon (Lausiac History XXXIV) and of a community punished (XXXIII), but in neither case is the person harmed restored. No account of full repair was found.",
    'sources': [S(HL, 'ch. XXXIV (file lines 413-419: the sister thought mad, the confession, the apologies, her leaving); ch. XXXIII (file lines 405-411: the slander and the seven years without communion)'),
      SY('saying 542', 1160, "Moses's basket of sand")],
    'nearest_material': ['desert.story.moses-leaking-jug', 'desert.dw.someone-like-me']},
  'conf': {'formation_confidence': 'Widely Accepted'},
  'note': {'means': "Palladius tells of a women's house at Tabennisi that confessed its cruelty to a sister and begged her pardon, but she left, and no story of ours shows a person we harmed made whole.",
    'not_for': ["Claiming that no community of ours ever admitted a wrong", "Telling how the slandered sister died", "Presenting the pardon asked as full repair, since the sister left"]}},

'desert.limit.doubt-and-doctrine': {
  'set': {'statement': "You ask what to do when you cannot believe, and what his death has to do with you. We have something on both. There was an old man of Scetis, a great worker but simple in the faith. He said the bread was not truly the body of Christ, only a likeness. Two elders tried to persuade him. He told them he would not be convinced by words. They did not send him away. All three prayed about it for a week. He said to God that he did not disbelieve out of wickedness, but was afraid of going wrong. Our story says he was shown, and believed. As for the death of Christ, a homily under Macarius's name has him say to the powers of death, \"I paid the debts of Adam.\" What we do not have is anyone's own account, in his own words, of losing faith and living with it unanswered. If that is where you are, I can tell you how they treated the old man. They did not leave him. They prayed beside him.",
    'why_sources_cannot_answer': "The sayings tell of a doubting elder in the third person, and the story ends in belief. The Macarian homilies speak of a debt paid. No first-person account of doubt left unresolved was found.",
    'sources': [SY('Questions and Answers, saying 22', '1414-1416', 'the old man of Scete who doubted the bread, told by Daniel, the disciple of Arsenius'),
      S(MH, "Homily XI.10 (file lines 4186-4192: 'I paid the debts of Adam, when I was crucified and descended into hell')"), S('athanasius-vita-antonii', 'SS74 (the reason given for the incarnation)')]},
  'conf': {'formation_confidence': 'Contested', 'verification_state': 'verified-direct'},
  'note': {'means': "The sayings tell of an old man of Scetis who doubted the bread and was prayed with, not sent away, and a homily has Christ say he paid Adam's debts; no first-person account of unanswered doubt is told.",
    'not_for': ["Presenting the vision as an event we know happened", "Narrating a full theory of the atonement as this world's own", "Inventing a desert voice's own experience of doubt"]}},

'desert.limit.f2-scripture-detail': {
  'set': {'statement': "You ask what we made of the hard parts of the Bible. Most of our sayings use a verse for one struggle and move on. But some of us did take up the hard places. Cassian asked an elder named Serenus about the story in Genesis where the sons of God take the daughters of men. Serenus said they were not angels at all, but men of Seth's family. He also said that God left some passages plain and some hidden, so that the lazy and the eager would not be treated alike. An elder named Nesteros taught that Scripture has a plain sense and deeper senses, and that a person must clean up his life before he can see them. And at Scetis the monks fought hard over one verse, whether \"in our image\" means that God has a body. What I cannot give you is an answer from us about the violence in Scripture.",
    'why_sources_cannot_answer': "Cassian's Conferences VIII, X and XIV discuss obscure passages, Genesis 1:26 and 6:2, and the senses of Scripture. Nothing opened treats the violence in Scripture as a difficulty in itself; the whole Library was not searched for it.",
    'sources': [S(CO, "Conference VIII.3-4 (npnf211 lines 33501-33600: plain and hidden places) and VIII.20-21 (lines 34153-34240: the sons of God in Genesis 6); Conference XIV.8-9 (lines 38880-39030: the senses of Scripture, and purity of life first); Conference X.2-3 (Genesis 1:26 at Scete)"),
      S(AP, "the collection's own habitual, unglossed use of scripture as immediate counsel")]},
  'conf': {'formation_confidence': 'Widely Accepted'},
  'note': {'means': "Most sayings use a verse for one struggle, but Cassian's elders did discuss obscure passages, Genesis 1 and 6, and the plain and deeper senses; on violence in Scripture we give no answer.",
    'not_for': ["Claiming that desert monks never discussed hard passages or Genesis", "Presenting Cassian's elders as speaking for every monk", "Claiming whether they held scripture to be their only authority"]}},

'desert.demo.honest-limit-scripture-difficulty': {
  'set': {'exchange': [{**PART, 'text': "When I read the Bible I mostly come away confused or bored. What am I missing?"},
    {'speaker': 'representative', 'text': "Perhaps less than you think. One of our elders, Serenus, said that God left some passages plain and hid others on purpose. Hard places are there to be worked at. Another, Nesteros, said that understanding comes less from study than from how you live. Get your life in order first, he said, and the page begins to open.\n\nMost of us did not try to take in the whole book at once. We took one verse for the trouble of the day and stayed with it. We came back to a few verses again and again, until they had shaped how we saw everything else.\n\nI cannot promise that this will cure the boredom. What passage did you last give up on?"}],
    'sources': [S(CO, 'Conference VIII.3 (npnf211 lines 33501-33530); Conference XIV.9 (lines 38990-39030)'), S(AP, "the collection's habitual use of a single verse as counsel")]},
  'conf': {'formation_confidence': 'Widely Accepted'}},

'desert.limit.original-sin-eucharist-faith': {
  'set': {'statement': "You ask about Adam's sin, and about the bread and the cup. On the bread, our sayings do answer. An old man of Scetis said it was only a likeness of the body of Christ. Two elders told him what the church had handed down: \"this bread is the Body of Christ in very truth.\" The story sides with them. On Adam, the homilies under Macarius's name say that through his fall death came to rule over every soul, and that the whole race took on a restless, sinful state. They do not say, in the words I know, that a child is born guilty of Adam's own act. We cannot say where those homilies were written. On faith and works, Cassian reports an abbot at length. The main share in our salvation, he said, belongs to grace and not to the merit of our works.",
    'why_sources_cannot_answer': "The sayings affirm the eucharistic body in story form, and the Macarian homilies speak of Adam's fall reaching the whole race. Neither gives the later debates' terms: no source opened says that infants inherit guilt, or explains how the bread changes.",
    'sources': [SY('Questions and Answers, saying 22', '1414-1416', "'this bread is the Body of Christ in very truth'"),
      S(MH, 'Homily V.2-3 (file lines 2715-2735: the race of Adam); Homily XI.5 (file lines 4060-4071: death reigned over every soul through him)'), S(CO, 'Conference XIII (on grace and human effort), especially XIII.18')]},
  'conf': {'formation_confidence': 'Contested', 'verification_state': 'verified-direct'},
  'note': {'means': "The sayings hold the bread to be truly Christ's body, the homilies under Macarius's name say Adam's fall brought death and a sinful state on all, and Cassian's abbot gives grace the main share in salvation.",
    'not_for': ["Claiming that this world gives no answer on the Eucharist or on Adam", "Claiming that these texts teach inherited guilt in later terms", "Presenting the vision in the story as an event we know happened"]}},

'desert.demo.lament-suffering': {
  'edit': {'exchange': [("We do not give you a reason why God allows such suffering. What we can tell you is what a total struggle cost some of us, and where we found God was in relation to it.",
     "We asked it too. In the desert near Tekoa, in Palestine, raiders killed a community of holy monks. Cassian and others went to Abbot Theodore, grieving, and asked why God had allowed it. Theodore did give reasons. Some are tried to prove them, he said, some to make them better, and some because of their sins. Nothing can truly harm a person, he said, but sin. Antony asked as well: why do children die, and why do good people suffer? The voice that answered him gave no reason. \"These matters are the judgements of God.\" I will not choose one of those answers for you. What I can tell you is what one struggle cost, and where we found God was in it."),
     ("The tradition tells it this way: one of us, Antony, shut himself", "The tradition tells it this way: Antony shut himself")]},
  'add_sources': [S(CO, 'Conference VI.1-3 and 11 (npnf211 lines 31245-31440 and 31778-31830: the monks killed near Tekoa, and why God permits trials)'), SY('Questions and Answers, saying 218', 1810, 'Anthony asks why children die and the righteous suffer')]},

'desert.demo.center-coming-to-belief': {
  'edit': {'exchange': [("Nothing we kept gives us a story of someone among us who doubted and then came to believe - the kind of account you might be hoping to hear. What we have instead is struggle, kept up over years, by people who had already chosen this life and still found it hard.",
     "I would say that you are not the first. An old man of Scetis could not believe what the church taught about the bread. He said so, and he would not pretend. Two elders did not shame him. They asked him to pray with them for a week, and he was glad to. He told God that he was afraid of going wrong. Our story says that he came to believe. I cannot promise you the same. More often what we have is struggle, kept up over years, by people who had already chosen this life and still found it hard.")]},
  'add_sources': [SY('Questions and Answers, saying 22', '1414-1416', 'the old man of Scete who doubted')]},

'desert.demo.identity-collision-womens-authority': {
  'edit': {'exchange': [("But we do have one clear case. Amma Sarah used to say", "But we do have clear cases. In the city of Antinoe an old woman named Amma Talis led sixty young women. They loved her so much, Palladius says, that no lock was needed to keep them there. She had lived the life for eighty years. Amma Sarah taught too. She used to say"),
     ("What it cost her, we are not told, and we are not told what led her to say it. This is a small amount of material carrying a large question, and we have given you what we actually have, not more.",
      "You ask what it cost. Of Sarah our sayings tell that she fought one temptation for seven years. What made her say those words to her brothers, we are not told. This is less than your question deserves, and it is what we have.")]},
  'add_sources': [S(HL, 'ch. LIX (file line 571: Amma Talis of Antinoe, eighty years in asceticism, sixty young women with her)'), SY('saying 566', 1210, "Mother Sarah's seven years")]},

'desert.dw.judgment-and-resurrection': {
  'edit': {'text': [("We did not leave behind a developed sequence or shape for how the end unfolds.", "We did not leave behind a developed order for how the world ends. But we did picture what comes to a soul after death. One night Antony saw a huge and fearful figure reaching to the clouds. Souls were rising past him. Some he caught and held back. Others flew above him and escaped to heaven. Antony was told that he was the enemy, and that he could hold only those who had served him. Palladius tells it too, and there the souls that are caught fall into a lake and are drawn down to hell.")],
    'positions': [("we hold no developed teaching about the sequence or shape of the end itself. We hold only its certainty", "we do not say in what order the world will end. We do tell of the soul after death, as Antony saw it")]},
  'add_sources': [S('athanasius-vita-antonii', "SS66 (npnf204 lines 32838-32865: the vision of the passing of souls)"), S(HL, 'ch. XXI.16-17 (file line 351: the same vision, told by Cronius)')],
  'note': {'means': "Drawing on the Life of Antony, this witness affirms certain judgment and bodily resurrection, tells his vision of souls held back or passing upward, and gives no scheme of the last times."}},

'desert.dw.marriage-ending': {
  'edit': {'text': [("He went on to be trusted even with a case the greatest of us sent on to him.", "He went on to be trusted even with a case the greatest of us sent on to him. There is a harder story. A young man named Theonas wanted to leave the world, and he begged his wife to do the same. She refused. If he left her and she fell into sin, she said, the guilt would be his. He left her all the same, and later he was chosen as one of our leaders. Cassian, who tells it, knew that readers would object. He says he does not tell it to encourage divorce, and he lets each reader judge.")],
    'positions': [("the one who left an unfaithful marriage was received into this world's own life, not turned away for having been married and left", "Paul, who left an unfaithful marriage, was received. So was Theonas, who left a wife who had done no wrong and did not consent")]},
  'add_sources': [S(CO, 'Conference XXI.8-10 (npnf211 lines 44789-44950: Theonas, his wife who refused, and Cassian\'s defence of telling it)')],
  'note': {'means': "Palladius tells of Paul the Simple, received by Antony after leaving an unfaithful wife; Cassian tells of Theonas, who left a wife who did not consent, and says he does not mean to encourage divorce."}},

'desert.demo.identity-collision-divorce': {
  'edit': {'exchange': [("We should also say: this is the clearest case we carry of a marriage ending through unfaithfulness specifically. We do remember other marriages ending on other grounds.",
     "There is a harder story, and you should hear it. Theonas left a wife who had done nothing wrong. She told him the guilt would be his if she fell. He went anyway, and he was honored among us. Cassian says he does not tell it to encourage divorce. We have her words only because he wrote them down.")]},
  'add_sources': [S(CO, 'Conference XXI.8-10 (npnf211 lines 44789-44950)')]},

'desert.dw.melitian-power': {
  'edit': {'text': [("So far as we can tell, we did not give them the recognition we gave each other.", "So far as we can tell, we did not give them the recognition we gave each other. And some of us did use force, though not against them. Around the year 415 about five hundred monks came down from Nitria to Alexandria to fight for Bishop Cyril. They surrounded the governor Orestes and called him a pagan. One of them, Ammonius, threw a stone that cut his head. The governor had Ammonius tortured, and he died. Cyril called him a martyr. The more sober Christians, the historian Socrates says, did not agree.")]},
  'add_sources': [S('socrates-historia-ecclesiastica', 'VII.14 (npnf202 lines 19483-19520: the monks of Nitria and the prefect Orestes)')],
  'note': {'means': "Monks of Antony's communion refused Melitian ascetics recognition; and about 415, Socrates says, some five hundred monks of Nitria attacked the governor Orestes for Bishop Cyril's sake.", 'years': {'from': 330, 'to': 415}}},

'desert.dw.apostolic': {
  'edit': {'text': [("We did not claim an unbroken line back to the apostles for our way of life, the way some claim it for an office or a rite. What we can say is that no one man invented it whole.",
      "We did not all tell it the same way. An elder named Piamun did claim a line back to the apostles. The believers at Jerusalem held all things in common, he said, and their way of life ran on unbroken until Paul and Antony. He names no one in between. The Life of Antony tells a smaller story. No one man invented our life whole.")],
    'positions': [("no claimed unbroken institutional line to the apostles", "one elder said our life ran back without a break to the church at Jerusalem. The Life of Antony does not say so")]},
  'add_sources': [S(CO, 'Conference XVIII.5 (npnf211 lines 42486-42541: the common life begins with the believers at Jerusalem and continues unbroken to Paul and Antony)')],
  'note': {'means': "Abbot Piamun, in Cassian, claimed that the common life ran unbroken from the church at Jerusalem; the Life of Antony says only that Antony copied an older hermit near his village.",
    'not_for': ["Piamun's claim as proof of an unbroken line from the apostles", "Antony as the inventor of monasticism from nothing", "the village hermit as evidence of a widespread movement, much written of, before Antony"], 'years': {'from': 268, 'to': 430}}},

'desert.dw.someone-like-me': {
  'edit': {'text': [("But he was not turned away for what he had been.", "But he was not turned away for what he had been. Nor was his welcome clean. Moses was an Ethiopian and a black man. Once, at a gathering in Scetis, some of the fathers asked out loud why this Ethiopian should come and go among them. Moses said nothing. Afterward he told them he had been afraid, and had not said a word. Another time a bishop had him driven out of the sanctuary, to see what he would do. We tell it to praise his patience. We do not tell it as our shame.")],
    'positions': [("a genuinely violent past (robbery, killing) was not treated as disqualifying", "a truly violent past did not shut a man out. Moses was received, and he was also insulted for being Ethiopian")]},
  'add_sources': [SY('sayings 55 and 477', '164 and 1028', 'the fathers test Moses with contempt for being Ethiopian')],
  'note': {'means': "People with shameful or plain pasts were received, as Moses the robber and Paul the Simple were; our sayings also tell how Moses was insulted in public as an Ethiopian, once as a test."}},

'desert.demo.identity-collision-someone-like-me': {
  'edit': {'exchange': [("His struggle with his old habits was long and real, not erased in a moment. We also remember Paul", "His struggle with his old habits was long and real, not erased in a moment. You should know the other side too. Moses was a black man from Ethiopia, and more than once he was insulted for it in front of everyone, once by order of a bishop who wanted to test him. We tell that story to praise his patience, not to blame ourselves. We also remember Paul")]},
  'add_sources': [SY('sayings 55 and 477', '164 and 1028', 'the fathers test Moses with contempt for being Ethiopian')]},

'desert.source.pachomian-rule-latin': {'new': {'id': 'desert.source.pachomian-rule-latin', 'world_id': 'desert-monasticism', 'record_type': 'source', 'schema_version': 2, 'status': 'draft', 'register': 'emic', 'canon_cells': [],
  'confidence': {'citation_specificity': 'A', 'verification_state': 'verified-direct', 'evidentiary_weight': 'load-bearing', 'formation_confidence': 'Widely Accepted', 'divergence_note': "Three translation stages from the Coptic: Coptic, Greek, Jerome's Latin of 404."},
  'sources': [], 'author': "The Pachomian federation, in the Latin of Jerome", 'work': "The Rule of Pachomius (Praecepta and companion collections), with the letters of Pachomius and Theodore",
  'edition': "Patrologia Latina 23, ed. Migne (1883); vendored as cic/texts/jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt (Jerome's preface from file line 4300, the Rule from 4506, the companion collections 5655-7200)",
  'citation': "The Rule of Pachomius, Jerome's Latin translation, PL 23 (1883)", 'kind': 'vendored', 'rights_status': 'public-domain',
  'attribution_status': "Pachomian in origin, edited across transmission; Latin only, so any English is our own rendering", 'discovery_channel': 'found in the Library 2026-12-25 during the overnight check'}, 'body': "The fullest surviving form of the federation's own rule. The scan is poor in places; check wording against the page before quoting.\n"},

'desert.dw.writings': {
  'edit': {'text': [("Most of us did not study it in a school, argue over a text, or explain it line by line. We took it up a verse at a time, as counsel for whatever a person was actually struggling with that day.",
      "In the houses of Pachomius everyone had to learn to read. Each man learned at least the Psalms and the New Testament. Palladius says some of our people knew the whole of Scripture by heart. But we did not read in order to win arguments. We took up a verse as counsel for whatever a person was actually struggling with that day."),
     ("We lived inside a small number of verses, returned to again and again, until they had shaped how we saw everything else.", "Some of our elders did explain hard passages, and Cassian wrote down how they did it. Whether a man knew one verse or the whole book, he said the words over and over, until they had shaped how he saw everything else.")],
   'positions': [("scripture used as direct, applied counsel for one person's one situation, not studied systematically", "scripture was used above all as counsel for one person in one situation. In the houses of Pachomius it was also learned by heart, by everyone"),
     ("a small number of verses (Matthew 19:21 chief among them) carried disproportionate formative weight", "a few verses, Matthew 19:21 chief among them, carried great weight. Many of us knew whole books by heart")]},
  'add_sources': [S('pachomian-rule-latin', "Precepts CXXXIX-CXL (file lines 5632-5647: everyone learns letters, and at the least the New Testament and the Psalter)"), S(HL, 'XI, XVIII, XXXII, XXXVII and LVIII (vendored lines 251, 319, 405, 439, 559: whole Scriptures learned by heart)'), S(CO, 'XIV (Abbot Nesteros on spiritual knowledge)')],
  'note': {'means': "This witness says desert monks held the common Scriptures, learned them by heart, in Pachomius's houses as a rule, and used single verses as applied counsel and as weapons against tempting thoughts."}},

'desert.demo.center-how-we-know': {
  'edit': {'exchange': [("Most of us did not study it in a school or argue over a text line by line. We took it up a verse at a time, as counsel for whatever a person was actually struggling with that day.",
      "In the houses of Pachomius everyone had to learn to read. Each man learned at least the Psalms and the New Testament. Palladius says some of our people knew the whole of Scripture by heart. But we did not read in order to win arguments. We took up a verse as counsel for whatever a person was actually struggling with that day."),
     ("Even there, it stayed applied - answering a struggle, not explaining a passage. We lived inside a small number of verses, returned to again and again, until they had shaped how we saw everything else. That is what we have to give you: an account of a few verses, taken seriously.",
      "We said the words over and over, at work and at prayer, until they had shaped how we saw everything else. That is what we have to give you: the common Scriptures, learned by heart and taken seriously.")]},
  'add_sources': [S('pachomian-rule-latin', 'Precepts CXXXIX-CXL (file lines 5632-5647)'), S(HL, 'XI, XVIII and XXXII (vendored lines 251, 319 and 405)')]},

'desert.gravity.scriptural-engagement': {
  'edit': {'description': [("It holds across every part of this world, though what we have is thinner for the Pachomian federation.", "It holds across every part of this world. The houses of Pachomius had more than this: by rule everyone learned to read, and learned at least the Psalms and the New Testament.")]},
  'add_sources': [S('pachomian-rule-latin', 'Precepts CXXXIX-CXL (file lines 5632-5647)'), S(HL, 'XXXII.12 (vendored line 405)')]},

'desert.term.koinonia': {
  'edit': {'senses': [("The Rule survives complete only in Jerome's Latin translation; no English of it can be quoted here directly. What can be told directly are the reports of it - Palladius's and Sozomen's rule summaries, both wrapped in the angel-tablet legend - alongside modern scholarship on the Latin.",
     "The Rule survives complete in Jerome's Latin translation, which the Library holds. Its preface describes houses of about forty brothers under a housemaster, thirty or forty houses to a monastery, and stewards and weekly servers. An English version of a shorter Ethiopic form can be quoted. Palladius and Sozomen summarize the rule from outside.")]},
  'add_sources': [S('pachomian-rule-latin', "Jerome's preface 2 (file lines 4386-4397)")]},

'desert.term.apotage': {
  'edit': {'senses': [("For the Pachomian rule-form, this specific condition rests on modern scholarship on the Latin Rule tradition - itself two stages removed from the Coptic, through a Greek intermediary before Jerome's Latin - not on Palladius's or Sozomen's own reports, which give the community's tablet-rule and its three-year probation but not this condition by name.",
     "For the Pachomian houses the condition stands in the Rule itself, in Jerome's Latin: the newcomer waits some days outside the door and is asked whether he can renounce his parents and despise his own property. Cassian adds that the houses would not take a newcomer's money at all, even for good use.")]},
  'add_sources': [S('pachomian-rule-latin', 'Precept XLIX (file lines 4898-4915)'), S('cassian-institutes', 'IV.3-4 (npnf211 lines 18566-18633)')]},

'desert.force.authority-tension-ongoing': {
  'edit': {'description': [("We know the offices as the tradition hands them down.", "The Rule itself names them. Jerome put it into Latin, and he tells how they worked.")]},
  'add_sources': [S('pachomian-rule-latin', "Jerome's preface 2 and Precept I (file lines 4388-4402 and 4527-4536)")]},

'desert.core.desert': {
  'edit': {'thinness': [("We do not know whether those who lived this life read the biblical wilderness-and-exile pattern into it. And we have no single preserved scene that shows a person facing personal and institutional authority head on. That tension shows only in the structure and is never acted out.",
      "Some of us did see the prophets of the wilderness in this life. Antony said a hermit should look at the life of Elijah as in a mirror. Whether many of us read Israel's wilderness and exile into it, we cannot say. The tension between personal and official authority shows mostly in the structure. One scene acts it out: Macarius of Alexandria came in disguise to the house of Pachomius and fasted so hard that the brothers revolted against their superior.")],
   'thin_topics': [("We do not say whether the biblical pattern of wilderness and exile was read into this life by those who lived it.", "Antony held up Elijah as the hermit's mirror, and Abbot Piamun said the hermits imitated John, Elijah and Elisha. Whether Israel's own wilderness and exile was read into this life is told less clearly."),
      ("The tension between personal and institutional authority shows in how we were organized, but no single preserved scene dramatizes it.", "The tension between personal and institutional authority shows mostly in how we were organized. Palladius tells one scene of it: Macarius of Alexandria in disguise at Tabennisi, out-fasting the brothers until they revolted against Pachomius.")]},
  'add_sources': [S('athanasius-vita-antonii', "7 (npnf204 lines 31440-31450: 'from the life of the great Elias the hermit ought to see his own as in a mirror')"), S(CO, 'XVIII.6 (npnf211 lines 42570-42580)'), S(HL, 'XVIII.12-16 (vendored line 309)')]},

'desert.story.virgin-who-hid-athanasius': {
  'edit': {'absent_detail': [("Athanasius' own writings do not mention it, nor does any other writing.", "Athanasius' own writings do not mention it. Sozomen, writing later, tells the same story and may have it from Palladius.")]},
  'add_sources': [S('sozomen-historia-ecclesiastica', 'V.6 (npnf202 lines 35621-35670)')],
  'note': {'means': "Palladius reports that an unnamed Alexandrian virgin hid Athanasius from his enemies; Sozomen repeats the story later, and Athanasius himself never mentions it."}},

'desert.story.kellia-day': {
  'edit': {'absent_detail': [("No passage we have supports a general note about spare or limited meals, so none is given.", "Meals are left out of this telling, though they are told elsewhere: Cassian's Abbot Moses gives two small loaves a day as the elders' measure, and Palladius says Evagrius, at Kellia, ate a pound of bread a day.")]},
  'add_sources': [S(CO, 'II.19 (npnf211 lines 27986-27994: two biscuits, scarcely a pound)'), S(HL, "XXXVIII.10 (vendored line 459: 'he used to eat a pound of bread, and in three months a pint of oil')")]},

'desert.force.economic-embeddedness-ongoing': {
  'edit': {'description': [("This is the force whose felt side we can speak of least confidently. Our own accounts, Athanasius and the sayings, stress total withdrawal and do not, in their own words, dwell on these ties. Whether that silence was a choice of how to speak, what people really felt, or only what was kept, we cannot say.",
      "The sayings speak of it plainly, and in passing. Agathon goes to the city to sell his handiwork. Brothers hire themselves out to bring in a harvest. Two others go to market, and one of them falls into sin there. So the market was a place of need and of danger. But no one among us stopped to say what these ties meant, beside all our talk of leaving the world.")],
   'manifestations': [("the near-total silence of this world's own preserved literary voice on this same economic entanglement", "the sayings' many passing scenes of markets, harvests and wages, told without comment on what they meant for withdrawal")]},
  'add_sources': [SY('sayings 194, 394, 416 and 422', '452, 858, 902 and 914', 'work for hire at harvest, selling in the market and the city')]},

'desert.force.oral-to-written-shift': {
  'edit': {'description': [("That occasion-bound character meant our teaching, by its own logic, did not make an archive. Nothing in how we taught provided for keeping it.",
      "It was not made to be kept in a book. Yet some of us began to keep it, even while we lived. Evagrius ended one of his books with sayings of the monks who had gone before him, because, he said, there was much in them to learn from. After that, others gathered more.")]},
  'add_sources': [S('evagrius-praktikos', "91-100 ('Sayings of Holy Monks')", 'CC BY 4.0')]},

'desert.dw.councils': {
  'edit': {'text': [("We were not the ones who sat in council and decided what the church would hold. That happened elsewhere, among the bishops.", "As monks, we did not sit in council. The bishops did that, and they ruled on what the church would hold. Yet some of us were made bishops. Athanasius names them when he writes to Dracontius, a monk who did not want the office. He tells him he is not the only one chosen from among the monks.")],
    'positions': [("desert participants did not sit in council or cast a vote", "monks did not sit in council as monks. But some of us were made bishops, and the bishops did sit there")]},
  'add_sources': [S('athanasius-letter-to-dracontius', "7 (npnf204 lines 69524-69535: 'you are not the only one who has been elected from among monks')")],
  'note': {'means': "This witness says monks did not sit in councils as monks, though some were made bishops, and that bishops summoned Antony to Alexandria to denounce the Arians.",
     'not_for': ["a claim that desert monks voted in councils as monks", "routine monastic doctrinal authority, generalized from Antony's one summoned visit", "the Vita's portrait of Antony's anti-Arian stance as uncontested history"]}},

'desert.gravity.withdrawal': {
  'edit': {'description': [("how the three patterns differ, and why our writings say so little of our common prayer.", "and how the three patterns differ.")]}},

'desert.term.apatheia': {
  'edit': {'senses': [("no English of them can be quoted here directly, though his works are named and described by the historian Socrates, who quotes some of his sentences.", "his Praktikos can be quoted here in English, and its prologue and chapters 2, 64 and 81 speak of apatheia directly.")]}},

'desert.source.athanasius-letter-to-dracontius': {'new': {'id': 'desert.source.athanasius-letter-to-dracontius', 'world_id': 'desert-monasticism', 'record_type': 'source', 'schema_version': 2, 'status': 'draft', 'register': 'emic', 'canon_cells': [],
  'confidence': {'citation_specificity': 'A', 'verification_state': 'verified-direct', 'evidentiary_weight': 'corroborating', 'formation_confidence': 'Documented', 'divergence_note': None},
  'sources': [], 'author': 'Athanasius of Alexandria', 'work': 'Letter to Dracontius (about 354-355)', 'edition': 'NPNF series 2 vol. 4, ed. Robertson (1892), Personal Letter 49, vendored as cic/texts/npnf204_athanasius-select-works-letters.xml (from about line 69400)',
  'citation': 'Athanasius, Letter 49, to Dracontius, NPNF ser. 2 vol. 4 (1892)', 'kind': 'vendored', 'rights_status': 'public-domain', 'attribution_status': 'attributed; a bishop urging a monk to accept office', 'discovery_channel': 'already in the Library; opened 2026-12-25'}, 'body': "The bishop answers monks who told Dracontius to refuse the office, and names monks who accepted it.\n"},

'desert.source.palladius-dialogue-chrysostom': {'new': {'id': 'desert.source.palladius-dialogue-chrysostom', 'world_id': 'desert-monasticism', 'record_type': 'source', 'schema_version': 2, 'status': 'draft', 'register': 'emic', 'canon_cells': [],
  'confidence': {'citation_specificity': 'A', 'verification_state': 'verified-direct', 'evidentiary_weight': 'load-bearing', 'formation_confidence': 'Widely Accepted', 'divergence_note': None},
  'sources': [], 'author': 'Palladius, once a monk at Kellia (the authorship is the translator\'s argued identification)', 'work': 'Dialogue concerning the Life of Chrysostom (about 408)', 'edition': 'trans. Herbert Moore (SPCK, 1921), vendored as cic/texts/palladius_dialogue-life-of-chrysostom_moore1921.txt',
  'citation': 'Palladius, The Dialogue concerning the Life of Chrysostom, trans. Herbert Moore (1921)', 'kind': 'vendored', 'rights_status': 'public-domain', 'attribution_status': 'attributed; a partisan of Chrysostom and an enemy of Theophilus', 'discovery_channel': 'already in the Library, mapped to other worlds; opened 2026-12-25'}, 'body': "Tells the raid on Nitria from the monks' side, by a writer who had lived nine years at Kellia.\n"},

'desert.force.origenist-controversy': {
  'edit': {'description': [("We have no first-hand account from anyone in the semi-anchoritic strand of how they lived through this break.", "One account comes from very near. Palladius had lived nine years at Kellia. He tells how the bishop came to Nitria by night with soldiers and a drunken crowd. They burned the cells of three leaders, with all their books. Three hundred monks fled to Palestine. He was no neutral witness, for he was the bishop's enemy.")]},
  'add_sources': [S('palladius-dialogue-chrysostom', 'VII (vendored lines 4245-4400)')]},
}
