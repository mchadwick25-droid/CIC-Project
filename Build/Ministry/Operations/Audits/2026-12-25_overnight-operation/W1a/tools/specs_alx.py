WORLD = 'alx'
def S(sid, locus, lic='public-domain'): return {'source_id': 'alx.source.' + sid, 'locus': locus, 'license': lic}
SPECS = {
'alx.demo.marriage-ending': {
  'set': {'exchange': [{'speaker': 'participant', 'text': "What did your people hold about a marriage ending — could someone divorced belong, or marry again?"},
    {'speaker': 'representative', 'text': "Our teachers were strict, and I will tell you plainly. Clement wrote that Scripture allows no release from marriage, except where there has been unfaithfulness. He called it adultery to marry again while the first husband or wife still lived. Bishop Timothy was once asked about a man whose wife was possessed, so badly that she was kept in irons. Could he marry someone else? Timothy answered, \"I can only say it would be adultery.\"\n\nPractice was not always so strict. Origen, writing after he had left us for Caesarea, says that some leaders of the church had let a woman marry again while her husband lived. He says this went against what is written. Yet he adds that they had some reason, since worse things might have followed.\n\nCould such a person belong? No text I can point to gives a settled rule. Clement does say that someone who has sinned in this way and repented is born again to a new life. That is what we held. One more thing, because you may be asking this for your own life: it is not our place to weigh you."}],
    'sources': [S('clement-stromateis', "II.23 (anf02 lines 34977-35012: 'allows no release from the union'; the marriage of those separated while the other is alive; repentance as new birth)"),
      S('alexandrian-canonical-answers', 'Timothy, Question XV (npnf214 lines 44181-44185)'),
      S('origen-comm-matthew', 'XIV.23-24 (anf09 lines 37712-37765: some rulers of the church have permitted a woman to marry while her husband was living)'),
      {'source_id': 'alx.limit.marriage', 'locus': 'the wider limit on marriage', 'license': 'public-domain'}]},
  'conf': {'verification_state': 'verified-direct'}},

'alx.limit.marriage': {
  'set': {'statement': "You ask what marriage was like among us. No husband or wife of ours left an account of a home, so we cannot tell you how marriage was lived. We can tell you what Clement taught, for he gave a whole book to it, the third of his Stromateis. He was answering people who called marriage unclean and said the devil had handed it down. He pointed to the apostles: Peter and Philip had children, he said, and Philip gave his daughters in marriage. The Lord himself said that what God has joined, no one should separate. Clement held that spirit, conduct and body should all be made holy. He was strict as well. In another book he says that Scripture allows no release from marriage, except for unfaithfulness.",
    'why_sources_cannot_answer': "Clement argues about marriage at length (Stromateis II.23 in English, Stromateis III in the edition's Latin), but no married believer's own account of home life survives. What is missing is lived experience, not teaching.",
    'sources': [S('clement-stromateis', "II.23 (anf02 lines 34977-34996); III.6 in the edition's Latin (anf02 lines 35952-35996 and 36050-36052: on those who call marriage fornication handed down by the devil; 'Quod Deus conjunxit, homo ne separet'; Peter and Philip had children)")]},
  'conf': {'formation_confidence': 'Widely Accepted'},
  'note': {'means': "Clement defended marriage against those who called it unclean and allowed no release from it except for unfaithfulness, but no husband or wife of ours left an account of life at home.",
    'not_for': ["quoting Stromateis III word for word in English", "describing how husbands and wives actually lived", "presenting Clement as the only Alexandrian voice on marriage"]}},

'alx.demo.going-to-hell': {
  'set': {'exchange': [{'speaker': 'participant', 'text': "Do you believe people like me — people outside your community — are going to hell?"},
    {'speaker': 'representative', 'text': "We did not think God's reach ended at our door. Whether you stand within God's mercy is not mine to rule. We were not handed a settled map of your fate, and I will not draw one. But I should tell you what we held, and it was not mild. Origen lists it among the things the apostles handed down plainly. The soul is repaid for what it has done. It receives eternal life, or it is handed over to eternal fire and punishments. Athanasius wrote the same: when Christ comes to judge, there is everlasting fire for those who have done evil.\n\nOrigen also asked what that fire is for. He wrote that \"every threat and pain and punishment, things that come from God, are never inflicted to injure the sufferers, but always to do them good.\" He dared to hope that God's healing might in the end restore all things, the apokatastasis. That was one teacher's hope. It was disputed, and I will not hand it to you as a promise.\n\nAs for people outside, Clement taught that God had been at work among the Greeks all along. Their philosophy, he said, was given to them as a schoolmaster to lead them toward Christ."}]},
  'add_sources': [S('origen-de-principiis', "Preface 5 (anf04 lines 22505-22513: the apostolic teaching on eternal life, or 'eternal fire and punishments'; Rufinus's Latin)"),
    S('athanasius-de-incarnatione', "56 (npnf204 lines 18846-18851: 'everlasting fire and outer darkness')")]},

'alx.dw.record': {
  'edit': {'text': [("Our account stands on our own books. We still have them, they are public, and they were public from the start. Origen answered Celsus by name, point by point, in the open. The scriptures were read aloud to anyone who came.",
     "Our account stands on our own books. We still have them, and you can check them. Origen answered Celsus by name, point by point, in the open. He said our chief teachings were known to the whole world. But he did not claim that we told everything to everyone. Some teachings, he said, were kept for those already taught the first things. Clement wrote that he left some things out of his book on purpose, for fear that readers would take them wrongly.")],
    'positions': [("The tradition's core texts are public and early, so its claims can be checked.", "The books can be checked. Yet our teachers said openly that some teachings were held back from beginners.")]},
  'set': {'sources': [S('origen-contra-celsum', "I.7 (anf04 lines 36250-36288: the chief doctrines are known to the world; 'certain doctrines, not made known to the multitude')"),
     S('clement-stromateis', "I.1 (anf02 lines 27571-27578: 'Some things I purposely omit'); I.12 (lines 28606-28642)"),
     S('eusebius-historia-ecclesiastica', "VII.25 (Dionysius's critical analysis of the Apocalypse)"), S('clement-quis-dives', 'ch. XLII (the John and the young robber story, "handed down")')]},
  'note': {'means': "Our claims rest on books a person can check and on teachers who weighed testimony, though Clement and Origen both said that some teachings were held back from beginners."}},

'alx.term.gnosis': {
  'edit': {'senses': [("open to all who will be formed, not a private hoard", "open to any believer willing to be formed, but not told to everyone at once"),
     ("knowledge for all, of the Creator, honoring the body", "knowledge of the Creator, honoring the body, and open to any believer who would be formed. Clement also says the deepest things must not be told to everyone (Stromateis I.12 and V.10), and Origen says the same of some doctrines (Contra Celsum I.7)")],
     'false_friend': [("secret knowledge reserved for an elite", "knowledge meant only for people born with a higher nature")]},
  'set': {'sources': [S('clement-stromateis', "I.12 ('The Mysteries of the Faith Not to Be Divulged to All', anf02 lines 28606-28642); II; V.10 (lines 42440-42475); V-VII"), S('origen-contra-celsum', 'I.7 (anf04 lines 36274-36288)')]},
  'note': {'means': "Gnosis meant knowledge of God that changes the knower, open to any believer willing to be formed, though Clement held that the deepest teaching should not be told to everyone."}},

'alx.term.mysterion': {
  'edit': {'false_friend': [("a secret teaching reserved for an inner circle", "a secret kept only to give a few people power over the rest")],
    'senses': [("Clement treats mystery as the movement from surface to depth in both Scripture and formation;", "Clement treats mystery as the movement from surface to depth in both Scripture and formation. He also holds some things back in plain terms: one chapter is headed 'The Mysteries of the Faith Not to Be Divulged to All' (Stromateis I.12);")]},
  'set': {'sources': [S('clement-stromateis', 'I.12 (anf02 lines 28606-28642); V.10 (lines 42440-42475)'), S('origen-contra-celsum', 'I.7 (anf04 lines 36274-36288)'), S('origen-de-principiis', 'IV')]},
  'note': {'means': "Mysterion meant a depth known only from inside through formation, not a puzzle; Clement and Origen also kept some teaching back until a learner was ready for it."}},

'alx.force.gnostic-challenge': {
  'edit': {'description': [("They offered a knowing for a secret few. They rejected the body and its Maker. The nearness was the danger. The challenge pushed us toward a positive account of formation. That account was open to ALL.",
     "Clement reports that they said some people are saved by nature. They rejected the body and its Maker. The nearness was the danger. The challenge pushed us toward our own account of knowledge. It was open to any believer who would be formed. Our own teachers still held some things back from beginners, so the difference was never simply secret against open.")]},
  'add_sources': [S('clement-stromateis', "I.12 (anf02 lines 28606-28642: the mysteries not to be divulged to all)"), S('origen-contra-celsum', 'I.7 (anf04 lines 36274-36288)')]},

'alx.term.salvation': {
  'edit': {'senses': [("Athanasius describes the Logos entering human nature to reverse it from within, not to settle a legal claim;",
     "Athanasius describes the Logos entering human nature to restore it from within. He also says the debt owing from all had to be paid, and that the Word offered his body as a sacrifice on behalf of all (De Incarnatione 20);")]},
  'set': {'sources': [S('athanasius-de-incarnatione', "whole; especially 20 (npnf204 lines 17012-17040: 'the debt owing from all should be paid', 'He next offered up His sacrifice also on behalf of all')"), S('clement-paidagogos', 'I')]},
  'note': {'means': "Salvation meant healing, the Logos turning the soul back to God from within; Athanasius also spoke of a debt paid and a sacrifice offered for all."}},

'alx.dw.jesus': {
  'edit': {'text': [("His death is the doctor entering the sickness.", "His death is the doctor entering the sickness. It is a sacrifice as well. Athanasius wrote that the debt owed by all had to be paid, and that the Word offered his own body to death on behalf of all.")],
    'positions': [("salvation is participation in God's own life (theosis), not only pardon", "salvation is a share in God's own life (theosis), and also a debt paid for all")]},
  'set': {'sources': [S('clement-protrepticus', 'I'), S('athanasius-de-incarnatione', '8-10; 20 (npnf204 lines 17012-17040: the debt and the sacrifice); 54'),
     S('origen-comm-john', "I; II (the Son is God by sharing in the Father's divinity, and the Father is 'the only true God'; anf09 lines 22535-22545)")]},
  'note': {'means': "Our teachers called Jesus the Logos in flesh: Clement's New Song, and for Athanasius the Word who paid the debt of all in his body and became man so that we might become God."}},

'alx.dw.apostolic': {
  'edit': {'text': [("The rule of faith is the one our teachers named outright as the apostles' deposit, handed down.", "Our teachers named two things outright as handed down by the apostles. One was the rule of faith. The other was the baptism of little children. Origen says the church received that custom from the apostles. We have his words on it only in Latin.")]},
  'add_sources': [S('origen-comm-romans', "V.9 (Rufinus's Latin, lines 24222-24223: 'ecclesia ab Apostolis traditionem suscepit, etiam parvulis baptismum dare')")],
  'note': {'means': "We say we received baptism, eucharist, scripture and the rule of faith; Origen names both the rule of faith and the baptism of little children as handed down by the apostles, while no writing proves each rite."}},

'alx.force.persecution': {
  'edit': {'description': [("There were four persecutions: the Antonine, the Severan, the Decian (249 to 251) and the Diocletianic (303 to 311). The last two did most to shape formation.",
     "Five persecutions reached us: the Antonine, the Severan, the Decian (249 to 251), Valerian's (257 to 260) and the Diocletianic (303 to 311). The Decian and the Diocletianic did most to shape formation. Valerian's men sent our bishop Dionysius away to Cephro in Libya. He was sick, and they gave him not one day to prepare. He tells it himself.")]},
  'set': {'sources': [S('eusebius-historia-ecclesiastica', "VI.1-2, VI.39-42; VII.10-13 (Valerian's persecution, Dionysius's hearing and exile, and the peace under Gallienus; npnf201 lines 39900-40260 and 40480-40530)"), S('dionysius-extant-fragments', 'the persecution letters')]}},

'alx.dw.church-failure': {
  'edit': {'text': [("Where the restoring side won, we refused the two easy exits: we did not pretend the failure away, and we did not make the failed unforgivable.",
     "And there is what we wrote about the Jews. Origen, writing after he had left us for Caesarea, said they had suffered the fall of their city because of Jesus, and that they would never be restored. Athanasius used his Easter letters to blame them for the Lord's death. We did not count those words as a failure. We tell you they are there. On the fallen, where the restoring side won, we did not pretend the failure away, and we did not make the failed unforgivable.")],
    'positions': [("restoration of the fallen prevailed over rigorism - with real struggle", "restoration of the fallen prevailed over rigorism - with real struggle"),]},
  'add_sources': [S('origen-contra-celsum', "IV.22 (anf04 lines 47096-47124: 'they will never be restored to their former condition')"),
    S('athanasius-festal-letters', "Letter VI.2 (npnf204 lines 65830-65833: 'because they denied the Lord of the Passover')")],
  'note': {'means': "The community's own writings keep the wounds visible: Demetrius against Origen, the fight over the lapsed, condemnation and exile after Nicaea, and harsh words against the Jews that it did not count as a failure."}},

'alx.gravity.teacher-bishop-tension': {
  'edit': {'description': [("The two stood apart through all our years. Pantaenus and Clement taught alongside the episcopate. Didymus taught alongside Athanasius.",
     "The two were never made one office, though one man could hold both in turn. Pantaenus and Clement taught alongside the bishops, and Didymus taught alongside Athanasius. But Heraclas took over the teaching from Origen and then became bishop, and Dionysius after him was a teacher made bishop.")]},
  'add_sources': [S('eusebius-historia-ecclesiastica', 'VI.26 and VI.29 (Heraclas from the school to the bishopric, npnf201 lines 36330-36337; then Dionysius)')]},

'alx.demo.woman-authority': {
  'edit': {'exchange': [("There were the consecrated widows and virgins, who appear in our pages.",
     "She was not the only one. Herais was a pupil of Origen, still preparing for baptism, when she died for her faith. When Decius was emperor, Bishop Dionysius set down four women who were tried together: Ammonarium, a vowed virgin; Mercuria, a remarkable old woman; Dionysia, the mother of many children; and one more. So you ask what it cost. For some, it cost their lives. There were the consecrated widows and virgins, who appear in our pages.")]},
  'add_sources': [S('eusebius-historia-ecclesiastica', "VI.4 (npnf201 lines 32912-32945: Herais); VI.41 (lines 38003-38012: Ammonarium, Mercuria, Dionysia, in Dionysius's own letter)")]},

'alx.core.alexandria': {
  'edit': {'thinness': [("Others are enslaved people in Christian households.", "Others are enslaved people in Christian households. Clement tells owners to treat them as people like themselves, but we have no word from the enslaved."),
     ("It is also thin on the late teaching tradition in its own texts. We cannot speak for Didymus in his own words.", "It is thinner on the late teaching tradition in its own texts. We do have one book of Didymus, On the Holy Spirit, in Jerome's Latin.")],
   'thin_topics': [("We cannot speak for Didymus in his own words; his books cannot be quoted here.", "We have one book of Didymus, On the Holy Spirit, and that only in Jerome's Latin; it can be described, not quoted as his exact words.")]},
  'add_sources': [S('didymus-on-the-holy-spirit', '1-2 (file lines 7484-7540)'), S('clement-paidagogos', "III.12 (anf02 lines 26725-26729: 'Domestics, too, are to be treated like ourselves; for they are human beings, as we are')")]},

'alx.term.psyche': {
  'set': {'plain_meaning': "Not a ghost trapped in a body. The soul is the better part of a person, Clement said, and the body is its dwelling. Both are God's work, and neither is evil."},
  'edit': {'senses': [("no; this world refused that picture directly. The soul is not caged in the body, it lives and acts through it.",
      "not quite. Clement argued against people who despised the body, and he said it is not bad by nature. But he also called the soul the better part, a guest that will one day leave its lodging.")]},
  'add_sources': [S('clement-stromateis', "IV.26 (anf02 lines 40510-40585: 'The soul of man is confessedly the better part of man, and the body the inferior. But neither is the soul good by nature, nor ... is the body bad by nature')")],
  'note': {'means': "Psyche meant the soul as the better part of a person, dwelling in a body that is also God's work and not evil, though Clement called it a guest that will one day leave."}},

'alx.source.didymus-on-the-holy-spirit': {'new': {'id': 'alx.source.didymus-on-the-holy-spirit', 'world_id': 'alexandria-catechetical', 'record_type': 'source', 'schema_version': 2, 'status': 'draft', 'register': 'emic', 'canon_cells': [],
  'confidence': {'citation_specificity': 'B', 'verification_state': 'verified-direct', 'evidentiary_weight': 'corroborating', 'formation_confidence': 'Widely Accepted', 'divergence_note': None},
  'sources': [], 'author': 'Didymus the Blind of Alexandria (died about 398), in the Latin of Jerome', 'work': 'On the Holy Spirit',
  'edition': 'Latin trans. Jerome, Patrologia Latina 23, ed. Migne (1883); vendored as cic/texts/jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt (from file line 7297)',
  'citation': "Didymus of Alexandria, On the Holy Spirit, in Jerome's Latin translation, PL 23 (1883)", 'kind': 'vendored', 'rights_status': 'public-domain',
  'attribution_status': 'securely his; the Greek is lost, so the wording is Jerome\'s', 'discovery_channel': 'found in the Library 2026-12-25 during the overnight check'}, 'body': "The one complete book of Didymus in the Library whose authorship is secure. It speaks through a Latin translator, so it can be described and not quoted as his exact words.\n"},

'alx.source.athanasius-flight-constantius-history': {'new': {'id': 'alx.source.athanasius-flight-constantius-history', 'world_id': 'alexandria-catechetical', 'record_type': 'source', 'schema_version': 2, 'status': 'draft', 'register': 'emic', 'canon_cells': [],
  'confidence': {'citation_specificity': 'A', 'verification_state': 'verified-direct', 'evidentiary_weight': 'corroborating', 'formation_confidence': 'Documented', 'divergence_note': None},
  'sources': [], 'author': 'Athanasius of Alexandria', 'work': 'Encyclical Letter (339); Defence before Constantius (357); History of the Arians (358)',
  'edition': 'trans. in NPNF series 2 vol. 4, ed. Archibald Robertson (1892), vendored as cic/texts/npnf204_athanasius-select-works-letters.xml',
  'citation': 'Athanasius, Encyclical Letter, Defence before Constantius and History of the Arians, NPNF ser. 2 vol. 4 (1892)', 'kind': 'vendored', 'rights_status': 'public-domain',
  'attribution_status': 'attributed; written in his own defence, against his enemies', 'discovery_channel': 'already in the Library; opened 2026-12-25'}, 'body': "Three works in which the bishop describes the city's churches while defending himself. He is a hostile witness to his enemies, but he had no reason to invent a table, a throne or a crowded building.\n"},

'alx.limit.material-remains': {
  'set': {'statement': "We cannot show you a wall of ours, or a grave, or a floor. But our writings do let us see a little. In Bishop Dionysius's day we kept the feast in fields, in the desert, on a ship, at an inn, even in prison. In Bishop Athanasius's day the city had several churches, and they were too small for the crowds. One Lent, he says, children and old women were so crushed that they were carried home. When a mob broke into the great church, it dragged out the seats, the throne, the wooden table and the curtains, and burned them in the street. Clement tells us what a believer might carve on a ring: a dove, a fish, a ship, a lyre or an anchor.",
    'why_sources_cannot_answer': "Alexandria's own Christian archaeology for this window is meager, because of continuous rebuilding and coastal subsidence. No text gives a plan of a church. The texts do name churches and some of their furnishings, always in passing.",
    'sources': [S('eusebius-historia-ecclesiastica', "VII.22.4 (npnf201 lines 41055-41064: Dionysius on keeping the feast in 'field, desert, ship, inn, prison')"),
       S('athanasius-flight-constantius-history', 'Defence before Constantius 14-15 (npnf204 lines 35395-35475); History of the Arians 56 (lines 39755-39767); Encyclical Letter 3 (lines 21310-21335: the baptistery and the table)'),
       S('clement-paidagogos', "III.11 (anf02 lines 25915-25925: 'let our seals be either a dove, or a fish, or a ship')")]},
  'note': {'means': "No building or grave of ours can be shown, but our writings name several city churches, the crowds in Lent, a wooden table, a throne and curtains, and the signs a believer might carve on a ring.",
    'not_for': ["a plan or layout of any church", "claiming papyri from Egyptian towns as part of this world's account", "a claim that a ring, wall or grave of ours can be shown"]}},

'alx.gravity.martyrdom-contemplative-tension': {
  'set': {'description': "Two pictures of the fully formed life stood side by side. One is the martyr's witness unto death. The other is the soul's long climb toward God. They pulled in different directions, and they drew different people.\n\nOur teachers also joined them. Clement called martyrdom perfect because it is the perfect work of love. Every soul that lives purely in the knowledge of God, he said, is a witness by its life and its word, however it leaves the body. Dionysius said much the same of those who died nursing the sick in the plague. Their death seemed to lack nothing of martyrdom.\n\nThe martyrs were old and young, women and men, learned and simple. Bishop Dionysius lived through the killing and wrote down some of their names. But he tells what they did. What they felt and thought we can only guess.\n\nAfter toleration came in 311 and 313, the martyrs were honored more in memory than met in life."},
  'add_sources': [S('clement-stromateis', "IV.4 (anf02 lines 37773-37800: 'We call martyrdom perfection'; 'the gnostic martyrdom')"), S('eusebius-historia-ecclesiastica', "VI.41 (npnf201 lines 37865-38030) and VII.22.7-8 (lines 41080-41112: the plague deaths 'lack nothing of martyrdom')")],
  'note': {'means': "Two pictures of the fully formed life stand in tension, the martyr's death and the contemplative ascent, though Clement joins them by calling a life lived purely in the knowledge of God a martyrdom."}},

'alx.story.didymus-meeting': {
  'edit': {'absent_detail': [("Palladius does not record what Didymus's lessons were like: his room, his methods hour to hour. Didymus's own books cannot be quoted here.",
      "Palladius does not record what Didymus's lessons were like, or his methods hour to hour. He does tell two scenes from the teacher's cell that this telling leaves out: Antony kneeling at once to pray when asked, and a dream of the emperor Julian's death. One book of Didymus, On the Holy Spirit, is held in Jerome's Latin and can be described but not quoted as his exact words.")]},
  'add_sources': [S('didymus-on-the-holy-spirit', 'whole work (Latin)')]},

'alx.demo.women-own-words': {
  'edit': {'exchange': [("One young woman, Potamiaena, was remembered among us by name, long after her death, for her courage.",
     "Clement wrote that a woman's soul has the same nature as a man's, and can reach the same goodness. She should seek wisdom as he does. In the same breath he said her work was bearing children and keeping house, and that men are better at everything. Some women we remember by name, for their courage. There was Potamiaena, and Apollonia, who was old when a mob broke her teeth. There was Dionysia, a mother of many children.")]},
  'add_sources': [S('clement-stromateis', "IV.8 (anf02 lines 38578-38643: 'the same nature possesses one and the same virtue'; 'the males are preferable at everything')"), S('eusebius-historia-ecclesiastica', 'VI.41 (npnf201 lines 37876-38012: Apollonia, Ammonarium, Mercuria and Dionysia, in the letter of Dionysius)')]},

'alx.demo.couldnt-believe': {
  'edit': {'exchange': [("The account we have ends in agreement, so we cannot say what he would have done. We know he stayed patient. He won people over without crushing them, and he cared about the person as much as about being right.",
     "The account we have ends in agreement, so we cannot say what he would have done. And I should tell you whose account it is. It is the bishop's own letter. He says the people of the villages were glad at the end. We do not have their side of it.")]},
  'add_sources': [S('eusebius-historia-ecclesiastica', "VII.24.6-9 (npnf201 lines 41342-41380: Dionysius's own account)")]},

'alx.demo.want-to-believe': {
  'edit': {'exchange': [("But we can tell you what we would have done with you: we would not have shut the door. We would have said: stay, and keep asking.",
     "But we can tell you what we did with those who came. First we taught them in private, and we watched for the wish to live a good life. Only then did they join the gathering. Origen says so openly. Those who came with an honest wish, he says, were received with the whole heart. We would have said: stay, and keep asking.")]},
  'add_sources': [S('origen-contra-celsum', "III.51 (anf04 lines 44838-44855: those who wish to hear are tested and taught in private first)")]},

'alx.source.origen-de-oratione': {'new': {'id': 'alx.source.origen-de-oratione', 'world_id': 'alexandria-catechetical', 'record_type': 'source', 'schema_version': 2, 'status': 'draft', 'register': 'emic', 'canon_cells': [],
  'confidence': {'citation_specificity': 'A', 'verification_state': 'verified-direct', 'evidentiary_weight': 'load-bearing', 'formation_confidence': 'Documented', 'divergence_note': None},
  'sources': [], 'author': 'Origen of Alexandria, writing at Caesarea', 'work': 'On Prayer (De oratione)',
  'edition': 'Greek, ed. P. Koetschau, GCS Origenes 2 (1899); vendored as cic/texts/origen_de-oratione-grc_koetschau1899.txt', 'citation': 'Origen, On Prayer, Greek text ed. Koetschau (1899)', 'kind': 'vendored', 'rights_status': 'public-domain',
  'attribution_status': 'attributed; original-language witness only, no English in the Library, so any English is our own rendering', 'discovery_channel': 'found in the Library 2026-12-25 during the overnight check'}, 'body': "The tradition's one whole book on prayer. Written after Origen had left Alexandria.\n"},

'alx.term.prayer': {
  'edit': {'senses': [("There is no Origen attribution here - Comm. John I contains exactly one incidental mention of \"Pray,\" a chapter-heading (\"Prayer for Aid to Understand the Mystical Sense of the Work in Hand\"), not actual content about prayer; Origen's dedicated treatise On Prayer is not vendored anywhere in this corpus as English evidence. No genuinely supporting Origen locus for this specific claim was found in the vendored Contra Celsum either, so this claim rests on Clement alone.",
     "Origen, writing at Caesarea, says the same in On Prayer XII.2: the whole life of a holy person is one great prayer, and what we usually call prayer is a part of it, to be offered at least three times a day. The Library holds that work in Greek only, so the English here is a rendering.")]},
  'add_sources': [S('origen-de-oratione', 'XII.2 (file lines 2104 and 2133-2137, Greek)')],
  'note': {'not_for': ["describing it as speech aimed at a divine listener and nothing more", "describing it as emptying the mind into a blank openness", "quoting Origen's On Prayer as if our English were a published translation"], 'years': {'from': 180, 'to': 254}}},

'alx.term.pneuma-hagion': {
  'edit': {'senses': [("(De Principiis I.3, \"On the Holy Spirit,\" supports \"Scripture\" specifically; the Spirit's role in illumination and prayer is not evidenced at this locus, since Origen's prayer-focused treatise, On Prayer, is not vendored as an English text anywhere in this corpus).",
     "(De Principiis I.3, \"On the Holy Spirit\"). In On Prayer he adds that our mind cannot pray unless the Spirit first prays before it. The Library holds that work in Greek only, so the English here is a rendering.")]},
  'add_sources': [S('origen-de-oratione', 'II (file lines 420-471, Greek)')],
  'note': {'not_for': ["describing the Spirit as visiting only in extraordinary moments", "quoting Origen's On Prayer as if our English were a published translation"]}},

'alx.source.theophilus-synodical-letter-400': {'new': {'id': 'alx.source.theophilus-synodical-letter-400', 'world_id': 'alexandria-catechetical', 'record_type': 'source', 'schema_version': 2, 'status': 'draft', 'register': 'emic', 'canon_cells': [],
  'confidence': {'citation_specificity': 'B', 'verification_state': 'verified-direct', 'evidentiary_weight': 'corroborating', 'formation_confidence': 'Widely Accepted', 'divergence_note': None},
  'sources': [], 'author': 'Theophilus, bishop of Alexandria, and his council, in the Latin of Jerome', 'work': 'Synodical Letter against Origenism (400), with letters to Jerome and Epiphanius',
  'edition': 'Jerome, Letters 87, 90 and 92, NPNF series 2 vol. 6; vendored as cic/texts/npnf206_jerome-principal-works.xml (Letter 92 is given there in summary)', 'citation': 'Theophilus of Alexandria, Synodical Letter, in Jerome, Letter 92, NPNF ser. 2 vol. 6', 'kind': 'vendored', 'rights_status': 'public-domain',
  'attribution_status': 'attributed; a hostile account of Origen by his accuser', 'discovery_channel': 'found in the Library 2026-12-25 during the overnight check'}, 'body': "The condemnation of Origen's books in Alexandria itself, at the last edge of this world's years.\n"},

'alx.term.apokatastasis': {
  'edit': {'senses': [("It was condemned only later, long after its time.", "Long after his death, at the very end of our years, a council in our own city condemned his books.")]},
  'add_sources': [S('theophilus-synodical-letter-400', "Letter 92 (npnf206 lines 19795-19860: 'The books of Origen have been read before a council of bishops and unanimously condemned')")],
  'note': {'not_for': ["presenting it as a settled doctrine of universal salvation", "saying that the council of 400 named this hope among his chief errors, which the summary we have does not show", "asserting that Origen taught it as dogma rather than as inquiry"]}},

'alx.term.sophia': {
  'set': {'plain_meaning': "Clement defined wisdom as sure knowledge of things divine and human, taught by the Lord. It was more than facts held in the mind. It ripened over a life, and it showed in how a person loved and lived.",
    'quick_meaning': "Sure knowledge of things divine and human, which ripens over a life and shows in how a person loves."},
  'edit': {'senses': [("Wisdom cannot be acquired, only grown - the fruit of the whole formation sequence once it has had time to reach through a life.", "Clement called philosophy the study of wisdom, so wisdom could be sought and learned. But it came from the Lord, and it was the fruit of a whole life of formation.")]},
  'add_sources': [S('clement-stromateis', "I.5 (anf02 line 27953: 'wisdom is the knowledge of things divine and human; and their causes'); VI.7 (lines 46681-46685: 'We define Wisdom to be certain knowledge ... which the Lord hath taught us')")],
  'note': {'means': "Sophia meant sure knowledge of things divine and human, taught by the Lord and ripened by a life of formation, so that it shows in how a person perceives, loves and lives.",
    'not_for': ["describing it as accumulated experience or age", "setting wisdom against knowledge, which Clement joins in his own definition"]}},

'alx.term.metanoia': {
  'set': {'plain_meaning': "Not feeling sorry. Metanoia means a change of mind: the soul truly turned back toward God. Clement taught that the first turning came at baptism, and that God in mercy allowed one more to those who fell."},
  'add_sources': [S('clement-stromateis', "II.13 (anf02 lines 33170-33200: 'a second repentance'; 'continual and successive repentings for sins differ nothing from the case of those who have not believed')")],
  'note': {'means': "Metanoia meant a change of mind, the soul truly turned back to God; Clement allowed a second repentance after baptism but called repeated repenting no better than unbelief.",
    'not_for': ["describing it as regret over wrong acts", "treating it as better behavior while wanting the same things", "saying that Clement offered repentance without limit after baptism"]}},

'alx.term.episkopos': {
  'set': {'plain_meaning': "More than a manager. The bishop guides how the community is formed and guards what it received. He also cared for the poor and answered for what was given to them.",
    'quick_meaning': "The overseer: he guides the community's formation, guards the faith and answers for its care of the poor.",},
  'edit': {'senses': [("Episkopos means overseer, but what is overseen is formation, not budgets or buildings. The bishop guards", "Episkopos means overseer. What he oversees is above all the community's formation. But Athanasius also built churches, and he saw to the corn the emperor gave for widows. His enemies accused him of selling it. The bishop guards"),
     ("He was not the manager of an institution.", "He did have goods to manage, and widows to feed. But that was not the heart of it.")]},
  'add_sources': [S('athanasius-apologia-contra-arianos', "18 (npnf204 lines 22752-22762: 'A quantity of corn was given ... for the support of certain widows ... Athanasius has been accused of selling all the corn')"), S('athanasius-flight-constantius-history', 'Defence before Constantius 14-15 (npnf204 lines 35395-35475)')],
  'note': {'means': "The episkopos governed the community's formation and guarded what it received, and by the fourth century he also built churches and answered for the relief of widows."}},

'alx.term.didaskalos': {
  'edit': {'senses': [("That visible wisdom is the whole ground of their authority.", "That visible wisdom is the ground of their authority. Yet the bishop had a say as well. Eusebius writes that Demetrius entrusted the teaching of beginners to Origen alone.")]},
  'add_sources': [S('eusebius-historia-ecclesiastica', "VI.3.8 (npnf201 lines 32796-32800: 'the catechetical school had been entrusted to him alone by Demetrius')")],
  'note': {'means': "A didaskalos was a teacher whose authority rested on the wisdom the community could see in them, though a bishop could entrust the teaching to one, as Demetrius did to Origen.",
     'not_for': ["describing a teacher as a credentialed expert", "claiming the teacher outranked the bishop", "asserting a chartered school behind the title"]}},

'alx.term.ekklesia': {
  'set': {'plain_meaning': "First of all the people, not the place: the assembly gathered around the Logos who calls it. Later our bishops used the same word for the buildings as well."},
  'add_sources': [S('athanasius-flight-constantius-history', "Defence before Constantius 14-15 (npnf204 lines 35395-35455: 'the great Church', 'the Church of Theonas')")],
  'note': {'means': "Ekklesia meant first the called-out assembly gathered around the Logos, as Clement insists, though by Athanasius's day the word also named the city's church buildings."}},

'alx.force.johannine-logos': {
  'edit': {'description': [("It built on it more fully here than in any other community.", "Our teachers built on it at length. Origen filled book after book on the opening words of John.")]},
  'add_sources': [S('origen-comm-john', 'I-II (anf09; two books on John 1:1-7)')]},

'alx.term.martys': {
  'edit': {'senses': [("the community's own discipline censured rushing on death (Clement, Stromateis IV) - witness was faithfulness under trial, not volunteering.",
     "our writers did not agree about going to meet death. Clement censured those who gave themselves up (Stromateis IV), though he had heretics in mind. Dionysius honored the aged Apollonia, who leaped into the fire of her own will, and Athanasius praised those who chose to rush upon death for Christ. The word itself names faithfulness under trial, not volunteering."),
     ("He said it of heretics who hated the Creator.", "He said it of heretics who hated the Creator. Others among us spoke with praise of believers who went to meet death gladly.")]},
  'add_sources': [S('eusebius-historia-ecclesiastica', "VI.41.7 (npnf201 lines 37876-37882: Apollonia 'leaped eagerly into the fire')"), S('athanasius-de-incarnatione', "29.4 (npnf204 lines 17459-17463: 'for Christ's sake electing to rush upon death in preference to life upon earth')")],
  'note': {'means': "Martys meant witness, one who held to Christ under trial even to death, and not a victim or a seeker of death; Clement censured rushing on death, while Dionysius and Athanasius could praise it.",
     'not_for': ["presenting all our teachers as agreed that no one should go to meet death", "describing the martyr as a victim", "narrating martyrs' interior experience, which our writings tell only thinly"], 'years': {'from': 180, 'to': 373}}},

'alx.story.gregory-formation': {
  'edit': {'telling': [("They read everything the philosophers and poets had said of God, with Scripture at the center.", "They read what the philosophers and poets had said of God, all but the writers who denied God altogether. Scripture stood at the center.")]}},

'alx.term.photismos': {
  'edit': {'senses': [("Baptism's oldest Alexandrian name: illumination", "One of Clement's names for baptism: illumination")]}},
}
