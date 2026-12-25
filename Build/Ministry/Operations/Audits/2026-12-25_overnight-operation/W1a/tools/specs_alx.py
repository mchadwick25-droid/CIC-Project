WORLD = 'alx'
def S(sid, locus, lic='public-domain'): return {'source_id': 'alx.source.' + sid, 'locus': locus, 'license': lic}
SPECS = {
'alx.demo.marriage-ending': {
  'set': {'exchange': [{'speaker': 'participant', 'text': "What did your people hold about a marriage ending — could someone divorced belong, or marry again?"},
    {'speaker': 'representative', 'text': "Our teachers were strict, and I will tell you plainly. Clement wrote that Scripture allows no release from marriage, except where there has been unfaithfulness. He called it adultery to marry again while the first husband or wife still lived. Bishop Timothy was once asked about a man whose wife was possessed, so badly that she was kept in irons. Could he marry someone else? Timothy answered, \"I can only say it would be adultery.\"\n\nPractice was not always so strict. Origen, writing after he had left us for Caesarea, says that some leaders of the church had let a woman marry again while her husband lived. He says this went against what is written. Yet he adds that they had some reason, since worse things might have followed.\n\nCould such a person belong? No text I can point to gives a settled rule. Clement does say that someone who has sinned in this way and repented is born again to a new life. That is what we held. It is not a judgment on you."}],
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
    {'speaker': 'representative', 'text': "Whether you stand within God's mercy is not mine to rule. But I should tell you what we held, and it was not mild. Origen lists it among the things the apostles handed down plainly. The soul is repaid for what it has done. It receives eternal life, or it is handed over to eternal fire and punishments. Athanasius wrote the same: when Christ comes to judge, there is everlasting fire for those who have done evil.\n\nOrigen also asked what that fire is for. He wrote that \"every threat and pain and punishment, things that come from God, are never inflicted to injure the sufferers, but always to do them good.\" He dared to hope that God's healing might in the end restore all things, the apokatastasis. That was one teacher's hope. It was disputed, and I will not hand it to you as a promise.\n\nAs for people outside, Clement taught that God had been at work among the Greeks all along. Their philosophy, he said, was given to them as a schoolmaster to lead them toward Christ."}]},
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
     "They taught that some people are saved by nature. They rejected the body and its Maker. The nearness was the danger. The challenge pushed us toward our own account of knowledge. It was open to any believer who would be formed. Our own teachers still held some things back from beginners, so the difference was never simply secret against open.")]},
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
     "And there is what we wrote about the Jews. Origen said they had suffered the fall of their city because of Jesus, and that they would never be restored. Athanasius used his Easter letters to blame them for the Lord's death. We did not count those words as a failure. We tell you they are there. Near the end of our years Bishop Theophilus had the temple of Serapis torn down. Riots followed. Pagans killed many Christians, and Christians fought back. On the fallen, where the restoring side won, we did not pretend the failure away, and we did not make the failed unforgivable.")],
    'positions': [("restoration of the fallen prevailed over rigorism - with real struggle", "restoration of the fallen prevailed over rigorism - with real struggle"),]},
  'add_sources': [S('origen-contra-celsum', "IV.22 (anf04 lines 47096-47124: 'they will never be restored to their former condition')"),
    S('athanasius-festal-letters', "Letter VI.2 (npnf204 lines 65830-65833: 'because they denied the Lord of the Passover')"), S('socrates-historia-ecclesiastica', 'V.16 (npnf202 lines 15657-15705: the temples pulled down and the riots)')],
  'note': {'means': "The community's own writings keep the wounds visible: Demetrius against Origen, the fight over the lapsed, condemnation and exile after Nicaea, and harsh words against the Jews that it did not count as a failure.", 'years': {'from': 231, 'to': 391}}},

'alx.gravity.teacher-bishop-tension': {
  'edit': {'description': [("The two stood apart through all our years. Pantaenus and Clement taught alongside the episcopate. Didymus taught alongside Athanasius.",
     "The two were never made one office, though one man could hold both in turn. Pantaenus and Clement taught alongside the bishops, and Didymus taught alongside Athanasius. But Heraclas took over the teaching from Origen and then became bishop, and Dionysius after him was a teacher made bishop.")]},
  'add_sources': [S('eusebius-historia-ecclesiastica', 'VI.26 and VI.29 (Heraclas from the school to the bishopric, npnf201 lines 36330-36337; then Dionysius)')]},

'alx.demo.woman-authority': {
  'edit': {'exchange': [("There were the consecrated widows and virgins, who appear in our pages.",
     "She was not the only one. Herais was a pupil of Origen, still preparing for baptism, when she died for her faith. When Decius was emperor, Bishop Dionysius set down four women who were tried together: Ammonarium, a vowed virgin; Mercuria, a remarkable old woman; Dionysia, the mother of many children; and one more. So you ask what it cost. For some, it cost their lives. There were the consecrated widows and virgins, who appear in our pages.")]},
  'add_sources': [S('eusebius-historia-ecclesiastica', "VI.4 (npnf201 lines 32912-32945: Herais); VI.41 (lines 38003-38012: Ammonarium, Mercuria, Dionysia, in Dionysius's own letter)")]},

'alx.core.alexandria': {
  'edit': {'thinness': [("Others are enslaved people in Christian households.", "Others are enslaved people in Christian households. Clement tells owners to treat them as people like themselves, but we have no word from the enslaved.")]},
  'add_sources': [S('clement-paidagogos', "III.12 (anf02 lines 26725-26729: 'Domestics, too, are to be treated like ourselves; for they are human beings, as we are')")]},

'alx.term.psyche': {
  'set': {'plain_meaning': "Not a ghost trapped in a body. The soul is the better part of a person, Clement said, and the body is its dwelling. Both are God's work, and neither is evil."},
  'edit': {'senses': [("no; this world refused that picture directly. The soul is not caged in the body, it lives and acts through it.",
      "not quite. Clement argued against people who despised the body, and he said it is not bad by nature. But he also called the soul the better part, a guest that will one day leave its lodging. Origen's readers charged him with teaching that souls lived before their bodies.")]},
  'add_sources': [S('clement-stromateis', "IV.26 (anf02 lines 40510-40585: 'The soul of man is confessedly the better part of man, and the body the inferior. But neither is the soul good by nature, nor ... is the body bad by nature')")],
  'note': {'means': "Psyche meant the soul as the better part of a person, dwelling in a body that is also God's work and not evil, though Clement called it a guest that will one day leave."}},
}
