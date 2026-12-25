"""Third batch: the remaining witness, contested, limit, story and figure records, then force and gravity records with causal claims.
A fault that repeats across records is entered once; the repeats are listed under dependencies and are not drafted."""
PD = "public-domain"
T = "cic/texts/"
SO = T + "npnf202_socrates-sozomen-ecclesiastical-histories.xml"
EU = T + "npnf201_eusebius-church-history-life-of-constantine.xml"
LA = T + "anf07_lactantius-apostolic-constitutions-didache-liturgies.xml"
LE = T + "npnf212_leo-great-gregory-great.xml"
J = T + "npnf206_jerome-principal-works.xml"
R = T + "npnf203_theodoret-jerome-gennadius-rufinus.xml"
AU = T + "npnf101_augustine-confessions-letters.xml"
A1 = T + "anf01_apostolic-fathers-justin-irenaeus.xml"
A2 = T + "anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml"
A8 = T + "anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml"
CL = T + "calvin_letters-vol2_bonnet1858.txt"
KI = T + "kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt"
I2 = T + "calvin_institutes-christian-religion-vol2_beveridge1845.txt"
SC = T + "schaff_second-helvetic-confession-heidelberg-catechism_1919.txt"
CU = T + "luther_letters-of-martin-luther_currie1908.txt"
W4 = T + "luther_works-v4-selected_various1931.txt"
RT = T + "deutsche-reichstagsakten_juengere-reihe-bd-2-reichstag-zu-worms-1521-deu-lat-fra_wrede1896.txt"
RE = T + "reu_augsburg-confession-collection-of-sources_1930.txt"
BC = T + "book-of-concord_symbolical-books-evangelical-lutheran-church_jacobs1911.txt"
AC = T + "melanchthon_augsburg-confession_anon-pg275.txt"


def src(sid, locus):
    return {"source_id": sid, "locus": locus, "license": PD}


def f(rid, claim, problem, typ, sev, file, lines, passage, support="", conflict="", rep="", unc="", conf="Documented", wording="See candidate.", **kw):
    return dict(record_id=rid, original_claim=claim, problem=problem, defect_type=typ, severity=sev, source_file=file, source_lines=lines, source_passage=passage,
                supporting_evidence=support, conflicting_evidence=conflict, proposed_wording=wording, confidence=conf, remaining_uncertainty=unc, dependencies=rep, **kw)


def new_src(sid, world, author, work, edition, citation):
    return {"new": {"id": sid, "world_id": world, "record_type": "source", "schema_version": 2, "status": "draft", "register": "emic", "canon_cells": [],
                    "confidence": {"citation_specificity": "A", "verification_state": "verified-direct", "evidentiary_weight": "corroborating", "formation_confidence": "Documented", "divergence_note": None},
                    "sources": [], "author": author, "work": work, "edition": edition, "citation": citation, "kind": "vendored", "rights_status": PD,
                    "attribution_status": "attributed", "discovery_channel": "overnight claim check, 2026-12-25", "external_ids": {}},
            "body": "Opened only at the lines named in the edition field.\n"}


FALSE = "false absence claim"
NODRAFT = "No draft. Touches a contested frame or gravity scope, so the wording is for the world's own thread."

FINDINGS = [
    # ijc
    f("ijc.limit.earlier-windows", "In our time the martyrs were graves we honored, not deaths we sought.",
      "False, and the source this record cites says so. Socrates tells of Edessa under Valens, where a woman hurried with her child to a forbidden gathering for fear of missing martyrdom. He also tells of eighty clergy burned at sea by Valens's order.", FALSE, "blocking", SO, "38470-38490; 13138-13165",
      "I am fearful of arriving too late, and thus losing the honor of martyrdom for God.", "Socrates IV.16 (13138-13165) and IV.18 (from 13195). The quoted words are Sozomen's telling of the same event.",
      "Both historians write decades later and from the Nicene side.", "The use_note of the same record says this world 'cannot speak to' martyrdom-seeking."),
    f("ijc.story.vision-and-alliance", "An emperor who had seen this sign stopped hunting the church that carried it.",
      "Constantine never hunted the church. Lactantius, a source this world cites, says his first act as emperor in 306 was to give the Christians back their worship.", "false statement about a person", "blocking", LA, "10337",
      "Constantine Augustus, having assumed the government, made it his first care to restore the Christians to the exercise of their worship and to their God",
      "Persecution under Diocletian, Galerius and Maximinus is not in doubt. The error is only in naming Constantine as a persecutor.", "Lactantius wrote as Constantine's supporter, and the edition's own note thinks 'reinstating' too strong.",
      "Repeats: ijc.figure.constantine (bridge_line); ijc.force.constantine-alliance ('an emperor, once an enemy'). Site text, published: cic-website/data/worlds/imperial-juridical-christianity.json says 'a church he had once persecuted' and twice that he 'stopped hunting the church'; the same in cic-website/traditions/imperial-juridical-christianity.html. Their source is Build/worlds/ijc/surface/world_front/. The facilitator brief says he began 'funding what he had once hunted'."),
    f("ijc.demo.reading-confusion", "We know of two ways, as far as we can tell: people said the creed together, and they sang hymns and psalms",
      "Leaves out the main way. Scripture was read aloud in church and preached on. Leo's sermons, a source this world cites, open from the reading his people had just heard.", FALSE, "major", LE, "17810-17814; 13412",
      "The Gospel lesson, dearly-beloved, which has reached the inner hearing of our minds through our bodily ears", "Socrates V.22 (" + SO + ":16421-16428): at Alexandria 'the scriptures are read, and the doctors expound them'.", "",
      "Repeats: ijc.dw.how-we-read ('We barely said how someone who could not read received all this'). That record also says of the list of scripture books 'we say nothing on it'; Laodicea 59-60 and the African canon 24, both in npnf214 (13098-13139; 33260-33304), give lists. A gap entry shows that 'read aloud' was once removed as unsourced; this is its source."),
    f("ijc.limit.inner-life", "they do not tell us how any of them prayed alone ... Forgiveness came after repentance.",
      "Two gaps in one answer. Eusebius describes Constantine praying alone each day. And on the question asked, how to forgive someone who is not sorry, the answer offers only forgiveness after repentance, while Leo told his people to forgive even someone who deserves punishment.", FALSE, "major", EU, "66683-66687",
      "would seclude himself daily at a stated hour in the innermost chambers of his palace; and there in solitary converse with his God, would kneel in humble supplication",
      LE + ":17001-17015 (a Lenten sermon): 'let him make haste to forgive not only the innocent, but also one who seems worthy of punishment'. Also 17751.", "Eusebius praises his patron and says nothing of what the emperor felt.",
      "Repeats: the prayer entry in thin_topics of ijc.core.imperial-juridical."),
    f("ijc.gravity.primacy-claiming", "Damasus built the claim into stone at the martyr shrines. ... primacy argued to pilgrims in stone",
      "The one source cited, Jerome's notice, says only that Damasus wrote many short works in verse. It names no stone, shrine, pilgrim or claim to primacy. The gap file already corrected this on the Damasus figure record; the correction was not carried over.", "citation does not support the claim", "major", R, "41380-41384",
      "had a fine talent for making verses and published many brief works in heroic metre", "", "The inscriptions are real and well known. No text of them was found cited in this world's records.",
      "Repeats: ijc.gravity.sacramental-institutional-tension; ijc.force.transmission-archival; ijc.term.martyrium; ijc.term.primatus (to check). Site text and its world_front record: 'Damasus, bishop of Rome, built the see's own claim into stone', with verses carved at the martyrs' graves for pilgrims to read.", known_or_new="known in part"),
    f("ijc.story.letter-that-outranked-a-council", "the one he was answering - we cannot give you apart from his answer; their side of the argument is told here only in their opponents' words",
      "Sozomen, a source this world cites, summarizes the eastern bishops' letter to Julius. It also shows what they contested: his right to undo their council, not the age of the custom, which is what the record says they disputed.", FALSE, "major", SO, "31257-31288",
      "They confessed in this epistle, that the Church of Rome was entitled to universal honor ... They added that the second place in point of honor ought not to be assigned to them",
      "", "Sozomen is a later writer on Julius's side. He gives a summary, not the letter."),
    # hal
    f("hal.story.oea-gourd", "Neither man conceded. / Neither man gave way",
      "Augustine did give way on the main point. He wrote that Jerome had now convinced him of the good of translating from the Hebrew. He still did not want it read aloud in church, and he kept to the old word in Jonah.", "contradicted by the cited source", "major", AU, "35700-35742",
      "As to your translation, you have now convinced me of the benefits to be secured by your proposal to translate the Scriptures from the original Hebrew", "Letter 82, sections 34-35, inside the letters this record cites.", "",
      "Repeats: hal.force.augustine-dispute ('who would not give way'); hal.figure.augustine (partly true, since he held to the old version for public reading); hal.gravity.hebraica-veritas. Site text: hieronymian-ascetic-literary.json and .html."),
    f("hal.story.rufinus-rupture", "Rufinus translated Origen's great work ... the break was never repaired",
      "Leaves out that the two men had already quarreled and been reconciled. They joined hands in the Church of the Resurrection before Rufinus left in 397. The telling makes the preface the first break.", "omission that changes meaning", "major", R, "55907; 55558; 44200",
      "Was it for this that I joined hands with you over the slain lamb in the Church of the Resurrection", "", "",
      "Repeats: hal.figure.rufinus ('set off a break that neither man ever mended')."),
    f("hal.dw.one-church", "Our own small community lived that unity in a concrete way. We were a Latin monastery ... under the bishop of Jerusalem",
      "The bishop named as the sign of unity is the one who got a decree of exile against Jerome. In the same letter Jerome answers the charge that he was cut off from that bishop's communion.", "omission that changes meaning", "major", J, "18801-18806; 18822-18840",
      "Recently he sought and obtained a decree of exile against me", "", "Jerome says he still held communion with the bishop's presbyters at Bethlehem. The story is his side only.",
      "hal.force.origenist-controversy mentions the quarrel with John of Jerusalem. Needs the new source record hal.source.jerome-ep82 (candidate supplied)."),
    f("hal.dw.was-jesus-god", "We were born after the great council had settled that, and we never treated it as negotiable. To us it would be strange to hear it asked as an open question.",
      "Jerome himself says the council's faith was overturned in his lifetime. He tells how Ariminum dropped its key word in 359.", "contradicted by the same writer", "major", J, "32398-32421",
      "the Nicene Faith stood condemned by acclamation. The whole world groaned, and was astonished to find itself Arian.", "In Letter 15 (5073-5156) he asks Damasus whether he may use a formula about the Trinity that others were pressing on him.", "He never wavered on the substance.",
      "Repeats: hal.dw.authority ('not experienced as an imposition'). Needs the new source record hal.source.jerome-against-luciferians (candidate supplied)."),
    f("hal.force.transmission-ending", "No successor scholar, editor, or defender of the method is attested anywhere in the record.",
      "Gennadius names a pupil, Philip the presbyter, who wrote a commentary on Job. He is not said to have defended the translations, so the narrower claim may stand. 'Anywhere' does not.", FALSE, "minor", R, "43280",
      "Philip, the presbyter Jerome's best pupil, published a Commentary on Job, written in an unaffected style.", wording="Name Philip, and limit the claim to defending each translated book by preface."),
    # pahc
    f("pahc.witness.scholarly-standing", "we have to correct the question first: we did not work from a closed list a book could be excluded from",
      "A bishop of Antioch, one of this world's own cities, did refuse a gospel. Serapion first let Rhossus read the Gospel of Peter, then wrote against it. Irenaeus, also a source of this world, held that there could be only four. The visitor's question is corrected when it is partly right.", FALSE, "major", EU, "33693-33715",
      "we reject intelligently the writings falsely ascribed to them, knowing that such were not handed down to us", A1 + ":41045 (Against Heresies III.11.8): 'It is not possible that the Gospels can be either more or fewer in number than they are.'",
      "There was still no agreed list. Serapion's years, about 190 to 211, run past this world's close."),
    f("pahc.witness.prayer-and-struggle", "Our manual says nothing about forgiving someone who will not be reconciled.",
      "The manual does speak to it, in its first chapter. The person asking is told there is nothing.", FALSE, "blocking", LA, "12712",
      "Bless them that curse you, and pray for your enemies, and fast for them that persecute you.", A1 + ":14423 and 14481 (Justin, First Apology 14-15) and 22999 (Dialogue 96) say the same.", "Blessing and praying for an enemy is not quite the same as forgiving one. The candidate keeps the manual's own words."),
    f("pahc.witness.coming-to-belief", "We do not have the same account from someone without what he had.",
      "The account of Justin's trial has others say in a line how they came to believe. One is a servant of Caesar.", FALSE, "major", A1, "29333-29346",
      "Euelpistus said, “I willingly heard the words of Justin. But from my parents also I learned to be a Christian.”", "Pæon says the same of his parents.", "These are single sentences, not accounts of a search.",
      "Repeats: pahc.demo.center-coming-to-belief; pahc.demo.becoming-one-of-us ('the people who walked this road left no account in their own words'). Same source as W1c-030."),
    f("pahc.witness.our-own-failures", "Here is the clearest case of real conflict we have. ... We cannot tell you who was right",
      "Asked about failure among its leaders, the world gives only the Corinth dispute. Polycarp, a source of this world, names a presbyter who disgraced his office and says how to treat him.", "missing evidence that changes the answer", "major", A1, "3526-3562",
      "I am greatly grieved for Valens, who was once a presbyter among you, because he so little understands the place that was given him", "'do not count such as enemies, but call them back as suffering and straying members'", "What Valens did is not stated. The edition reads greed; some have read sexual sin."),
    f("pahc.limit.ordinary-majority", "What ... faith sounded like in a village rather than a city street ... our own words cannot show you",
      "Justin says people from the country met with those of the city on Sunday. The record's search note says no source registers a rural setting.", FALSE, "major", A1, "16503",
      "all who live in cities or in the country gather together to one place", A1 + ":16217 (First Apology 60) also says that believers who could not read could teach these things.", "It is one sentence, and it does not describe a village.",
      "Repeats: thin_topics of pahc.core.house-church ('no text of ours tells of rural Christianity'). pahc.story.justin-sunday-gathering already tells it correctly."),
    f("pahc.gravity.martyrdom-meaning", "Inside this world there are exactly two witnesses ... It does not explain the Roman material at all: 1 Clement and Hermas show nothing like this devotion to martyrs. ... we have nothing comparable from Rome",
      "Rome does have it. Hermas keeps the place on the right for those who suffered for the name, and says their sins are taken away. First Clement holds up Peter, Paul and a great multitude. The account of Justin's death at Rome ends with believers laying the bodies in a fitting place.", FALSE, "major", A2, "1086-1097; 4962-4968",
      "The place to the right is for others who have already pleased God, and have suffered for His name's sake", A1 + ":687-715 (1 Clement 5-6); 29403-29405 (Martyrdom of Justin 5).", "None of the Roman texts speaks of keeping a martyr's day.",
      "Repeats: pahc.force.martyrdom-meaning ('exactly two data points'); pahc.contested.martyrdom-polycarp-dating ('exactly two Native data points'). The 'Strand A only' label depends on this claim.", wording=NODRAFT),
    f("pahc.gravity.boundary-drawing", "Outside Ignatius, no other text inside this world shows this concern ... A sure third witness from Asia Minor, independent of Ignatius, would strengthen the case. We have none",
      "Polycarp's own letter, cited across this world, makes the same refusal in its seventh chapter. Justin at Rome writes against Marcion as a living teacher.", FALSE, "major", A1, "3432-3440",
      "whosoever does not confess that Jesus Christ has come in the flesh, is antichrist", A1 + ":14943 and 16131 (First Apology 26 and 58): Marcion 'is even at this day alive, and teaching his disciples'.", "",
      "Repeats: pahc.force.boundary-drawing; pahc.contested.rivals-undefeated ('exactly one voice'). The pahc facilitator brief says the argument against those who denied Christ's body, and the reading of martyrdom, 'rests overwhelmingly on one voice'. The 'Strand A only' label and the Inferential-Thin rating depend on this claim.", wording=NODRAFT),
    f("pahc.contested.rome-monepiscopacy-dating", "This world's own primary registry has no text documenting Rome specifically in the final decades of the window (c. 150-200)",
      "Irenaeus, in the registry, lists Rome's bishops down to his own day. The sister record pahc.force.monepiscopacy-consolidation cites that very passage.", FALSE, "major", A1, "39824-39850",
      "committed into the hands of Linus the office of the episcopate", "", "The list may read a later office back into the past, which is the point in dispute.", wording=NODRAFT),
    f("pahc.contested.two-strand-packaging", "no third independent Asia Minor voice confirms his program",
      "The Martyrdom of Polycarp calls him bishop of the church in Smyrna. pahc.story.polycarp-forwards-letters already says so.", FALSE, "minor", A1, "4168",
      "bishop of the Catholic Church which is in Smyrna", "", "A title is not proof of the whole three-part office.", wording=NODRAFT),
    f("pahc.story.mutual-aid-prisoner", "We hold no account from the imprisoned member's own side - not even a name.",
      "Lucian names him: Peregrinus, also called Proteus. The story avoids saying that the prisoner helped was the man Lucian mocks.", "contradicted by the cited source", "minor", T + "lucian_works-vol4-peregrine_fowler1905.txt", "1049",
      "our old friend Peregrine (as he was still called in those days) became for them \"the modern Socrates.\""),
    f("pahc.demo.identity-collision-womens-authority", "Whether it cost the women who held that authority anything, no text of ours says.",
      "The visitor asked what it cost. This world's own Pliny record tells of two women called ministrae who were tortured. The answer also leaves out Ammia of Philadelphia, whom a writer of Asia counts among the true prophets.", "omission that changes meaning", "major", EU, "19504",
      "to examine, even with the use of torture, two female slaves who were called deaconesses (ministræ)", LA + ":11364-11368 (against the New Prophecy): 'the woman Ammia in Philadelphia'.", "Pliny is an outsider, and whether the word names an office is not settled."),
    f("pahc.term.pertinacia", "The community's own word for the same act was not kept, so we hold only the magistrate's side.",
      "It was kept. Smyrna's letter calls the same refusal patience, or endurance.", FALSE, "major", A1, "4245",
      "having through patience overcome the unjust governor, and thus acquired the crown of immortality"),
    f("pahc.term.prophetes", "how it ran elsewhere, no source of this world says",
      "Hermas gives a whole chapter on true and false prophets at Rome. Justin says prophetic gifts were still present.", FALSE, "major", A2, "2536-2560",
      "he, the false prophet, not having the power of a Divine Spirit in him, answers them according to their inquiries, and according to their wicked desires", A1 + ":22228 (Dialogue 82): 'the prophetical gifts remain with us, even to the present time'."),
    f("pahc.term.eucharistia", "Ignatius calls the eucharist 'the flesh of our Saviour' ... and the Didache's prayers give thanks for life and knowledge. Between those two registers no single doctrine of the elements is yet settled.",
      "Asked about transubstantiation, the answer leaves out the fullest statement this world has. Justin says the food is the flesh and blood of Jesus. No pahc record gives that line.", "omission that changes meaning", "major", A1, "16450-16460",
      "not as common bread and common drink do we receive these", "'the food which is blessed by the prayer of His word ... is the flesh and blood of that Jesus who was made flesh'"),
    f("pahc.story.ignatius-guarded-journey", "No text of ours tells of Ignatius's arrival in Rome or his execution. ... we hold no account of it.",
      "The Library holds the Martyrdom of Ignatius, mapped to this world, which tells of his death at Rome. It is late and doubted, which is the reason to give.", FALSE, "minor", A1, "11356-11427",
      "professes, in several passages, to have been written by those who accompanied him on his voyage to Rome, and were present on the occasion of his death"),
    f("pahc.story.justin-sunday-gathering", "He tells them plainly what his community at Rome does ... Justin's account describes Rome specifically",
      "Justin does not name Rome in the passage. He says 'all who live in cities or in the country'. Reading it as Roman practice is reasonable, but it is an inference and is told as his statement.", "inference told as fact", "minor", A1, "16500-16520",
      "on the day called Sunday, all who live in cities or in the country gather together to one place", rep="Repeats: pahc.witness.reading-scripture; pahc.witness.how-we-know; pahc.demo.center-how-we-know.", wording="Say 'Justin, who taught at Rome, tells' and drop 'describes Rome specifically'."),
    # rzg
    f("rzg.gravity.council-led-authority-vs-consistorial-independence", "They were two different founding acts, and they never had occasion to meet.",
      "They met in 1553. Geneva's Council put the question of excommunication to the Swiss churches. Calvin wrote to Zurich's pastors for support, and Zurich's magistrates told Geneva to keep its discipline.", "false statement", "blocking", CL, "20599-20700",
      "All are not agreed at the present time regarding excommunication. ... I solemnly beseech you to use your influence, so that your most illustrious Council may bear a similar testimony.",
      "Zurich's answer is in the editor's note (20613-20631), which quotes Ruchat: the laws were 'good and conformable to the prescriptions of the Divine word'.", "Zurich kept its own, milder practice. The two cities still differed.",
      "Repeats: rzg.witness.what-we-have-not-agreed; rzg.force.no-internal-fracture; rzg.core.the-reformed-cities-zurich-and-geneva."),
    f("rzg.witness.what-a-stranger-would-notice", "No account we hold describes these rooms directly.",
      "Zwingli's own order for the Supper of April 1525 describes the table, the plates, where people sat and how the bread was carried. Another text in the same book records the Council's order of June 1524 to stop the organs.", FALSE, "major", KI, "24750-24800; 24697-24720",
      "unleavened bread and wine shall first be placed upon a table on the floor of the nave", "'The trenchers and beakers shall be of wood, that no pomp come back again.'", "Neither text gives the size of a church or the state of its walls.",
      "Repeats: rzg.limit.material-culture-and-worship-space (candidate supplied); rzg.ambient.emptied-worship-space. Needs the new source record rzg.source.kidd-documents-zurich-1524-1525 (candidate supplied)."),
    f("rzg.limit.doubt-and-assurance", "Was there room among us for doubt? We can give you our doctrine's answer.",
      "Calvin answers this question plainly, in a book this world cites, and says yes. The person asking hears only that they must not look for proof.", "missing evidence that changes the answer", "major", I2, "5574-5582",
      "we certainly speak not of an assurance which is never affected by doubt, nor a security which anxiety never assails ; we rather maintain that believers have a perpetual struggle with their own distrust", "", "This is teaching, not a report of what members felt, so the limit itself stands.",
      "Repeats: rzg.witness.a-quieted-mind."),
    f("rzg.ambient.consensus-single-page", "It is the only document among all our writings that both cities' own hands touched.",
      "The introduction to this world's own copy of the Second Helvetic Confession says Beza came from Geneva to share in the work and Geneva agreed to the text.", "contradicted by the cited edition", "minor", SC, "232-240",
      "Conferences were held, and Beza came in person to Zurich to take part in the work.", "", "That is Schaff's account, not a document of the time."),
    f("rzg.gravity.zwinglis-remembrance-reading-vs-negotiated-consensus", "Our own founder at Zurich once called the Supper nothing more than a remembrance and assurance",
      "'Nothing more than' is not in the article. It says the Mass is not a sacrifice but a remembrance of the sacrifice and an assurance of salvation. The added words settle the very question the record says it leaves open.", "words added to a source", "minor", T + "zwingli_selected-works_jackson1901.txt", "4564-4570",
      "the mass is not a sacrifice, but is a remembrance of the sacrifice and assurance of the salvation which Christ has given us"),
    # witt
    f("witt.demo.women-own-words", "One sentence. That is the whole of what we hold in a woman's own words, anywhere.",
      "This world's own story of Katharina says there is a second line, quoted in Luther's last letters. The same letters give some of her daily life, which the answer says is not held at all.", "contradicted by the world's own record", "major", CU, "26716-26720; 19196-19204",
      "the little catechism of which you once said, “This book tells all about me”", "In 1535 Luther writes that 'she is going on steadily with her Bible reading'.", "Both lines come through Luther.",
      "Repeats: witt.figure.katharina-von-bora ('the only sentence we hold spoken by a woman'); witt.gravity.embattled-christendom ('Kate's one sentence'); witt.term.prayer. The witt facilitator brief says 'No woman's own text survives in this library' and 'that one sentence'; the world_front record says 'no more than one sentence'. Katharina Zell's writings are in the Library; entry OG-1 places her outside this world, and that boundary is left alone here."),
    f("witt.story.worms-1521", "It reaches us only secondhand, through a nineteenth-century writer's translation, quoted by a hymn-book editor later still.",
      "The Library holds the edited acts of the Diet. They show the words in two printings of the time, both from one Wittenberg press. Other copies have only 'God help me. Amen.' The caution is right and the reason given is wrong.", FALSE, "major", RT, "36645-36662",
      "Die Worte: Ich kann nicht anders, hie stehe ich, Gott helfe mir. Amen finden sich nur in zwei gleichzeitigen Drucken", "36588-36594: the Latin speech, ending 'Gott helf mir. Amen.' (Scan errors in the quoted line are corrected.)", "The editor judges the longer form an addition.",
      "Repeats: witt.core.witt and witt.voice.craft mention the saying. Needs the new source record witt.source.reichstagsakten-worms-1521 (candidate supplied)."),
    f("witt.story.augsburg-before-cajetan", "in the summer of 1518 ... This account is Luther's own later memory",
      "Luther wrote from Augsburg while it was happening. His letter to Karlstadt of 14 October 1518 fixes the date as October and gives the same demand, 'I recant'.", "wrong date; missing contemporary source", "major", CU, "4231-4312",
      "the only words he will listen to from me are, “I recant, and confess I have erred,” and I was unwilling to say those words", "", "The letter does not repeat the 'Under Heaven' exchange, so that still rests on the Table Talk."),
    f("witt.story.diet-of-augsburg-1530", "not an eyewitness account of its reading before the Diet itself - no description of the room, the Emperor's own reaction",
      "The Library holds the Nuremberg delegates' letter of the day and quotes Jonas and Brenz on the Emperor's behaviour.", FALSE, "major", RE, "31783-31830; 5268-5276",
      "the Emperor first flatly refused to allow the confession to be read", "Jonas: 'Satis attentus erat Caesar'. Brenz: the Emperor slept for part of it.", "The delegates' letter was written before the reading. Jonas and Brenz are quoted by the modern editor.",
      "Repeats: the tensions of witt.dw.a-confession-answered-not-a-vote. Needs the new source record witt.source.reu-augsburg-collection (candidate supplied)."),
    f("witt.dw.the-poor-man-at-the-door", "No source of ours describes a single wedding as it was kept.",
      "Luther describes one, the prince's wedding at Torgau in 1536. On money, the answer leaves out the common chest set up at Leisnig in 1523, for which Luther wrote the preface.", FALSE, "major", CU, "19355-19365",
      "I gave the bride and bridegroom to each other in the evening, and in the morning Dr. Pommer pronounced the blessing upon them", W4 + ":4306 and 4355 (the Leisnig ordinance, in the editor's summary).", "It was a prince's wedding, so it does not show an ordinary one.", "Repeats: the witt facilitator brief says 'This library holds no building, object, wedding, order of service'. The Library also holds Luther's German Mass and Order of Service (works v6, mapped to this world), so that sentence is wrong on two counts."),
    f("witt.dw.truly-god-and-truly-man", "only the creed's own three-article structure, naming Father, Son, and Spirit each as God without ever using that later word",
      "The Augsburg Confession's first article confesses three Persons and one divine essence and names Nicaea. The word Trinity stands in the Book of Concord.", FALSE, "minor", AC, "171",
      "the decree of the Council of Nicaea concerning the Unity of the Divine Essence and concerning the Three Persons, is true and to be believed without any doubting", BC + ":1251 and 15688."),
    f("witt.term.transubstantiation", "A single work, single register -- the weakest evidentiary base of any term in our lexicon.",
      "Luther returns to it in the Smalcald Articles, and the Formula of Concord rejects it by name.", FALSE, "minor", BC, "17053; 26802; 32824",
      "We care nothing about the sophistical subtlety concerning transubstantiation", rep="Repeats: the tensions of witt.dw.born-in-sin-fed-at-the-table."),
    f("witt.gravity.the-word", "Nothing we hold tells of its reception beyond Wittenberg's own congregation",
      "The same volumes hold more: Leisnig calling its own ministers in 1522-23, and Bremen calling Friar Henry to preach.", FALSE, "major", W4, "3625-3636; 8573-8595",
      "he stopped at Bremen, where he was called as preached at St. Ansgar's chapel in November, 1522", "The Exhortation to the Christians in Livonia is in " + T + "luther_works-v6-selected_various1932.txt:1411-1427.", "These passages come from the editors' introductions.",
      "Repeats: witt.gravity.german-for-the-people ('regionally it belongs to Wittenberg only')."),
]

IJ, HA, RZ, WI = "imperial-juridical", "hieronymian-ascetic-literary", "the-reformed-cities-zurich-and-geneva", "witt"

CANDIDATES = {
    "ijc.limit.earlier-windows": {
        "edits": [("statement", "In our time the martyrs were graves we honored, not deaths we sought.",
                   "In our time the martyrs were mostly graves we honored. That was not always so. At Edessa, under the emperor Valens, a woman hurried with her child to a gathering he had forbidden. The prefect was on his way to kill whoever he found there. She said she was afraid to come too late and lose the honor of martyrdom."),
                  ("use_note", "This world begins where the age of persecution ends, so it cannot speak to tortured testimony or martyrdom-seeking; its stains are the church's own acts.",
                   "This world begins where the age of persecution ends; it knows one later case of a woman seeking martyrdom, at Edessa, and its stains are the church's own acts."),
                  ("use_note", "a claim about lived martyrdom or testimony forced from tortured slaves among us", "a claim about testimony forced from tortured slaves among us")],
        "sources": [src("ijc.source.sozomen-he", "VI.18 (npnf202 lines 38450-38495)")]},
    "ijc.story.vision-and-alliance": {
        "edits": [("text", "An emperor who had seen this sign stopped hunting the church that carried it. Within a year, toleration was law.",
                   "Constantine himself had not hunted the church. Lactantius says that his first care as emperor was to give the Christians back their worship. Now, within a year of the battle, toleration was law."),
                  ("telling", "Constantine stopped hunting the church, and within a year toleration was law.",
                   "Constantine himself had not hunted the church. Within a year of the battle, toleration was law.")],
        "sources": [src("ijc.source.lactantius-de-mortibus", "24 (anf07 line 10337); 48")]},
    "ijc.demo.reading-confusion": {
        "edits": [("exchange", "We know of two ways, as far as we can tell: people said the creed together, and they sang hymns and psalms, as they did under siege.",
                   "They heard it. The lesson was read out in church, and the bishop preached on it. People also said the creed together, and they sang hymns and psalms, as they did under siege.")],
        "sources": [src("ijc.source.leo-sermons", "Sermon LI.1 (npnf212 lines 17810-17814)")]},
    "ijc.limit.inner-life": {
        "edits": [("statement", "Our writings come from men who wrote law and doctrine, and they do not tell us how any of them prayed alone.",
                   "Our writings come from men who wrote law and doctrine. We have one glimpse of a man at prayer alone. Eusebius says that the emperor Constantine went each day to the inmost rooms of his palace and knelt there by himself. He does not say what it was like."),
                  ("statement", "Forgiveness came after repentance.",
                   "Forgiveness came after repentance. But Leo, bishop of Rome, asked more of a person who had been wronged. In Lent he told his people to forgive even someone who seems to deserve punishment, because we ask God to forgive us as we forgive others."),
                  ("use_note", "None of us wrote how the writers prayed alone; we tell of public worship, such as hymn and psalm singing under siege, and forgiveness that followed shown repentance.",
                   "Little is told of private prayer; we tell of public worship, such as singing under siege, of an emperor's penance, and of Leo's call to forgive even one who deserves punishment.")],
        "sources": [src("ijc.source.eusebius-vita-constantini", "IV.22 (npnf201 lines 66683-66687)"), src("ijc.source.leo-sermons", "a Lenten sermon (npnf212 lines 17001-17015)")]},
    "ijc.gravity.primacy-claiming": {
        "edits": [("description", "Damasus built the claim into stone at the martyr shrines.", "The law of 380 names Damasus as holding the faith that Peter preached to the Romans."),
                  ("manifestations", "Damasus's epigraphic program - primacy argued to pilgrims in stone", "the law of 380 naming the faith Peter preached to the Romans, 'professed by Damasus, bishop of Rome'")],
        "sources": [src("ijc.source.sozomen-he", "VII.4 (npnf202 lines 40614-40625)")]},
    "ijc.story.letter-that-outranked-a-council": {
        "edits": [("telling", "Those he wrote to disputed how old and settled that custom was.",
                   "Sozomen sums up a letter the eastern bishops wrote to Julius. Rome deserved honor from all, they said. But they would not take second place, and they called what he had done unjust."),
                  ("absent_detail", "we cannot give you apart from his answer; their side of the argument is told here only in their opponents' words.",
                   "we cannot give you word for word. Sozomen gives a summary, and he took the other side."),
                  ("absent_detail", "And whether the \"custom\" Julius appeals to was as ancient or as settled as he implies is exactly what his correspondents disputed; all we have is the claim, not its acceptance.",
                   "Whether the \"custom\" Julius appeals to was as old or as settled as he implies, we cannot show. All we have is the claim, not its acceptance.")],
        "sources": [src("ijc.source.sozomen-he", "III.8 (npnf202 lines 31257-31288)")]},
    "hal.story.oea-gourd": {
        "edits": [("text", "Neither man conceded. The letters kept crossing for years, courteous and unyielding.",
                   "The letters kept crossing for years. In a later one Augustine wrote that Jerome had now convinced him. It was good to translate from the Hebrew. But he still did not want the new version read out in his churches. It would trouble people who had grown used to the old one."),
                  ("telling", "Neither man gave way, and their letters kept crossing for years.",
                   "Their letters kept crossing for years. In a later one Augustine wrote that Jerome had now convinced him that it was good to translate from the Hebrew. But he still did not want the new version read out in his churches.")],
        "sources": [src("hal.source.augustine-letters", "Ep. 82 secs. 34-35 (npnf101 lines 35700-35745)")]},
    "hal.story.rufinus-rupture": {
        "edits": [("text", "Every admirer had to answer for the admiration.",
                   "Every admirer had to answer for the admiration. The two men quarreled over it, and then they made peace. They joined hands in the Church of the Resurrection at Jerusalem before Rufinus sailed for Italy. It did not last."),
                  ("telling", "Every admirer of Origen had to answer for that admiration.",
                   "Every admirer of Origen had to answer for that admiration. The two men quarreled over it, and then they made peace. They joined hands in the Church of the Resurrection at Jerusalem before Rufinus left for Italy.")],
        "sources": [src("hal.source.jerome-apology-rufinus", "Book III (npnf203 lines 55558, 55907)")]},
    "hal.dw.one-church": {
        "edits": [("text", "We were one bounded network of households and monasteries.",
                   "That unity broke close to home. In the quarrel over Origen our own bishop, John of Jerusalem, obtained a decree of exile against Jerome, though it was never carried out. We were one bounded network of households and monasteries.")],
        "sources": [src("hal.source.jerome-ep82", "sec. 10 (npnf206 lines 18801-18840)")]},
    "hal.dw.was-jesus-god": {
        "edits": [("text", "We were born after the great council had settled that, and we never treated it as negotiable. To us it would be strange to hear it asked as an open question.",
                   "The great council had met before we were born, and we never treated its faith as negotiable. But it had not been safe. In 359 the bishops at Ariminum were led to drop the council's word. Jerome wrote that the whole world groaned, and was astonished to find itself Arian.")],
        "sources": [src("hal.source.jerome-against-luciferians", "secs. 18-19 (npnf206 lines 32398-32421)")]},
    "hal.source.jerome-ep82": new_src("hal.source.jerome-ep82", HA, "Jerome (c. 331/347-420 CE)", "Epistula 82, to Theophilus of Alexandria: his side of the quarrel with John of Jerusalem",
                                      "trans. W.H. Fremantle, NPNF2-06 (1893), vendored as " + J + ", opened at file lines 18801-18840", "Jerome, Epistula 82, to Theophilus, trans. W.H. Fremantle, Nicene and Post-Nicene Fathers, 2nd series, vol. 6 (1893)"),
    "hal.source.jerome-against-luciferians": new_src("hal.source.jerome-against-luciferians", HA, "Jerome (c. 331/347-420 CE)", "Dialogue Against the Luciferians: whether bishops misled at Ariminum should be received back",
                                                    "trans. W.H. Fremantle, NPNF2-06 (1893), vendored as " + J + ", opened at file lines 32388-32500", "Jerome, Dialogue Against the Luciferians, trans. W.H. Fremantle, Nicene and Post-Nicene Fathers, 2nd series, vol. 6 (1893)"),
    "pahc.witness.scholarly-standing": {
        "edits": [("text", "If you ask which gospels we left out or suppressed, we have to correct the question first: we did not work from a closed list a book could be excluded from. We had no such fixed boundary. We read what the apostles wrote alongside the apostolic testimony still handed on among us - no settled edge yet.",
                   "You ask which gospels we left out or suppressed. We had no closed list that all of us shared. But we did refuse books. Near the end of our years Serapion, bishop of Antioch, let one church read a gospel under Peter's name. Later he looked into it and wrote against it. Irenaeus, writing from Gaul, held that there could be four gospels and no more."),
                  ("positions", "This world has no such list. Apostolic testimony was read alongside Scripture, not set against a settled limit of it.",
                   "This world had no such agreed list, but it did refuse books. Serapion of Antioch wrote against the gospel under Peter's name.")],
        "sources": [src("pahc.source.eusebius-historia-ecclesiastica", "6.12 (npnf201 lines 33693-33745): Serapion on the Gospel of Peter"), src("pahc.source.irenaeus-adversus-haereses", "3.11.8 (anf01 line 41045)")]},
    "pahc.witness.prayer-and-struggle": {
        "edits": [("text", "Our manual says nothing about forgiving someone who will not be reconciled. It tells us",
                   "What if the other person will not be reconciled? Our manual says to bless those who curse you, to pray for your enemies, and to fast for those who persecute you. It also tells us"),
                  ("tensions", "it does not speak directly to forgiving someone who is not sorry, absent, or unwilling to be reconciled at all.",
                   "for someone who stays hostile, it says to bless, to pray and to fast, and it does not call that forgiveness."),
                  ("use_note", "a teaching about forgiving someone absent, unrepentant, or unwilling to reconcile", "a claim that the Didache calls blessing an enemy the same thing as forgiving one")],
        "sources": [src("pahc.source.didache", "1:3 (anf07 line 12712)")]},
    "pahc.witness.coming-to-belief": {
        "edits": [("text", "We do not have the same account from someone without what he had.",
                   "From others we have only a line. When Justin was tried at Rome, the judge asked who had taught the rest. Euelpistus, a servant of Caesar, said he had heard Justin gladly, but had learned to be a Christian from his parents. Paeon said the same of his.")],
        "sources": [src("pahc.source.martyrdom-of-justin", "ch. 3 (anf01 lines 29328-29346)")]},
    "pahc.witness.our-own-failures": {
        "edits": [("text", "We cannot tell you who was right, or what became of anyone who still disagreed after the letter arrived.",
                   "We cannot tell you who was right, or what became of anyone who still disagreed after the letter arrived. We know of another failure, at Philippi. Valens had been a presbyter there, and he disgraced his place. Polycarp warned the church against greed when he wrote of it. He grieved for Valens and his wife. He told the church not to count them as enemies, but to call them back.")],
        "sources": [src("pahc.source.polycarp-philippians", "11 (anf01 lines 3526-3562)")]},
    "pahc.limit.ordinary-majority": {
        "edits": [("statement", "how the gospel traveled where no letters went - our own words cannot show you.",
                   "how the gospel traveled where no letters went - our own words cannot show you. Justin gives one glimpse. On Sunday, he says, all who lived in the cities or in the country gathered in one place.")],
        "sources": [src("pahc.source.justin-first-apology", "67 (anf01 line 16503)")]},
    "pahc.story.mutual-aid-prisoner": {
        "edits": [("text", " - though no one narrates this member by name", ""),
                  ("absent_detail", "We hold no account from the imprisoned member's own side - not even a name.",
                   "We hold no account from the prisoner's own side. Lucian names him, Peregrinus, and calls him a fraud.")]},
    "pahc.demo.identity-collision-womens-authority": {
        "edits": [("exchange", "How far a woman's authority reached beyond that is not settled in our own texts.",
                   "A writer from Asia counts a woman, Ammia of Philadelphia, among the true prophets. How far a woman's authority reached beyond that is not settled in our own texts."),
                  ("exchange", "Whether it cost the women who held that authority anything, no text of ours says.",
                   "You ask what it cost. A Roman governor wrote of two enslaved women who were called ministrae. It may mean deaconesses. He had them tortured. No text of ours lets such a woman tell it herself.")],
        "sources": [src("pahc.source.pliny-letters", "10.96"), src("pahc.source.anti-montanist-fragments", "on the women prophets (anf07 lines 11364-11368)")]},
    "pahc.term.pertinacia": {
        "edits": [("senses", "The community's own word for the same act was not kept, so we hold only the magistrate's side.",
                   "The community had its own word for the same act. The church at Smyrna wrote that Polycarp overcame the unjust governor through patience.")],
        "sources": [src("pahc.source.martyrdom-polycarp", "19 (anf01 line 4245)")]},
    "pahc.term.prophetes": {
        "edits": [("senses", "how it ran elsewhere, no source of this world says.",
                   "how it ran elsewhere, we see only in part. At Rome, Hermas was taught to know a false prophet by this: he tells people what they want to hear. Justin says that prophetic gifts were still among us.")],
        "sources": [src("pahc.source.shepherd-hermas", "Mandate 11 (anf02 lines 2536-2560)"), src("pahc.source.justin-dialogue", "82 (anf01 line 22228)")]},
    "pahc.term.eucharistia": {
        "edits": [("senses", "Between those two registers no single doctrine of the elements is yet settled.",
                   "Justin says that this food is not common bread, but the flesh and blood of Jesus. Among these voices no single doctrine of the elements is yet settled.")],
        "sources": [src("pahc.source.justin-first-apology", "66 (anf01 lines 16450-16460)")]},
    "pahc.story.ignatius-guarded-journey": {
        "edits": [("absent_detail", "No text of ours tells of Ignatius's arrival in Rome or his execution. The letters end before that point, and we hold no account of it.",
                   "The letters end before Ignatius reaches Rome. A later work, the Martyrdom of Ignatius, tells of his death there. We do not tell it, because its age and its worth are doubted.")]},
    "rzg.gravity.council-led-authority-vs-consistorial-independence": {
        "edits": [("description", "They were two different founding acts, and they never had occasion to meet.",
                   "They were two different founding acts. They did meet once. In 1553 Geneva's Council put the question of excommunication to the Swiss churches. Calvin wrote to Zurich's pastors for help. Zurich's magistrates told Geneva to keep its discipline, and kept their own milder way."),
                  ("description", "In our years the two never came together.", "In our years the two never became one.")],
        "sources": [src("rzg.source.calvin-letters-vol2", "letter CCCXXXV, To the Pastors and Doctors of the Church of Zurich, 26 November 1553, with the editor's note (lines 20599-20700)")]},
    "rzg.witness.what-a-stranger-would-notice": {
        "edits": [("text", "By most accounts, the organ at the Zurich Grossmunster fell silent in the mid-1520s, and no instrument answered the voice in worship for years after. No account we hold describes these rooms directly.",
                   "In June 1524 Zurich's council ordered that no organ should be played in its churches. For the Supper of 1525 we have Zwingli's own order. Bread and wine were set on a table on the floor of the nave, with men on the right and women on the left. Servers carried the bread from seat to seat on wooden plates."),
                  ("tensions", "none of our own texts describes them directly; what is said here is reasoned from our own doctrine, not read off a witness who stood there.",
                   "Zwingli's order for the Supper of 1525 shows the table, the plates and the seating. The rest is reasoned from our own doctrine.")],
        "sources": [src("rzg.source.kidd-documents-zurich-1524-1525", "Nos. 203 and 206 (file lines 24697-24720, 24750-24800)")]},
    "rzg.limit.material-culture-and-worship-space": {
        "edits": [("statement", "What we cannot give you is a description of the space itself: its size, its furnishing, what the walls looked like. No text we hold describes it directly. What we have told you is reasoned from our doctrine, not read off a witness who was standing there.",
                   "Zwingli's own order for the Supper of 1525 shows part of the room. Bread and wine were set on a table on the floor of the nave. The plates and cups were wooden, to keep out any show. Men were on the right and women on the left. What we cannot give you is the size of the space, or what its walls looked like.")],
        "sources": [src("rzg.source.kidd-documents-zurich-1524-1525", "No. 206 (file lines 24750-24800)")]},
    "rzg.source.kidd-documents-zurich-1524-1525": new_src("rzg.source.kidd-documents-zurich-1524-1525", RZ, "B. J. Kidd (editor)", "Documents Illustrative of the Continental Reformation, Nos. 203 and 206: the Council's order on relics and organs (June 1524) and Zwingli's order for the Supper (13 April 1525)",
                                                         "Oxford, Clarendon Press, 1911, vendored as " + KI + ", opened at file lines 24697-24800", "Documents Illustrative of the Continental Reformation, ed. B. J. Kidd (Oxford: Clarendon Press, 1911), Nos. 203 and 206"),
    "rzg.limit.doubt-and-assurance": {
        "edits": [("statement", "Was there room among us for doubt? We can give you our doctrine's answer. Our confession tells",
                   "Was there room among us for doubt? Yes. Calvin wrote that by certain faith he did not mean one that doubt never touches. Believers, he said, struggle all the time with their own distrust. Our confession tells")],
        "sources": [src("rzg.source.calvin-institutes-books2-3", "III.2.17 (" + I2 + ", lines 5574-5582)")]},
    "rzg.ambient.consensus-single-page": {
        "edits": [("detail", "It is the only document among all our writings that both cities' own hands touched.", "In 1566 Geneva also agreed to Zurich's Second Helvetic Confession.")],
        "sources": [src("rzg.source.second-helvetic-confession", "Schaff's introduction (" + SC + ", lines 232-240)")]},
    "rzg.gravity.zwinglis-remembrance-reading-vs-negotiated-consensus": {
        "edits": [("description", "Our own founder at Zurich once called the Supper nothing more than a remembrance and assurance of what Christ had already done", "Our own founder at Zurich wrote that the Mass is no sacrifice, but a remembrance of the sacrifice and an assurance of the salvation Christ has given")]},
    "witt.demo.women-own-words": {
        "edits": [("exchange", "One sentence. That is the whole of what we hold in a woman's own words, anywhere. It was asked", "Two sentences. That is all we can give you in a woman's own words. The first was asked"),
                  ("exchange", "and that question, passed through several hands before it reached us, is the one place in all we hold where a woman speaks in her own voice at all. Beyond it: nothing. No letter of her own, no second conversation, nothing about her own daily life, her own convictions, or her own formation is among what we hold. We will not build more around that one sentence than it can bear.",
                   "and that question passed through several hands before it reached us. The second is in a letter our founder wrote to her in 1546. He reminded her of what she once said about the little catechism: this book tells all about me. He also wrote, in 1535, that she was going on steadily with her Bible reading. We have no letter of her own. We will not build more around those lines than they can bear."),
                  ("exchange", "this is the whole of what we have to give you - one question, about coldness in prayer, asked once, remembered by someone else.",
                   "this is what we have to give you: one question about cold prayer and one line about a small book, both remembered by someone else.")],
        "sources": [src("witt.source.luther-letters-currie", "letters of 1535 and 1546 (" + CU + ", lines 19196-19204, 26716-26720)")]},
    "witt.story.worms-1521": {
        "edits": [("text", "The nearest wording we hold is \"Here I stand - I cannot do otherwise - God be my help, Amen.\" It reaches us only secondhand, through a nineteenth-century writer's translation, quoted by a hymn-book editor later still.",
                   "The words are old, though. Two printings of the time end his speech with them: I cannot do otherwise, here I stand, God help me, Amen. Both came from one press in Wittenberg. Other copies of the speech have only: God help me, Amen. So we do not give the longer line as certain.")],
        "sources": [src("witt.source.reichstagsakten-worms-1521", "Luther's second answer and the editor's note on its close (file lines 36588-36662)")]},
    "witt.source.reichstagsakten-worms-1521": new_src("witt.source.reichstagsakten-worms-1521", WI, "Adolf Wrede (editor)", "Deutsche Reichstagsakten, juengere Reihe, vol. 2: the acts of the Diet of Worms, 1521, with Luther's hearing",
                                                     "Gotha, 1896, vendored as " + RT + ", opened at file lines 36588-36662", "Deutsche Reichstagsakten unter Kaiser Karl V., vol. 2, ed. Adolf Wrede (Gotha, 1896)"),
    "witt.story.augsburg-before-cajetan": {
        "edits": [("text", "in the summer of 1518", "in October 1518"), ("telling", "In the summer of 1518 Luther was summoned to Augsburg", "In 1518 Luther was summoned to Augsburg"),
                  ("absent_detail", "This account is Luther's own later memory, told to students and recorded by them - not a transcript taken at Augsburg in 1518.",
                   "This account is Luther's own later memory, told to students and recorded by them - not a transcript taken at Augsburg in 1518. He also wrote from Augsburg at the time. On 14 October 1518 he told Karlstadt that the only words the Cardinal would hear from him were \"I recant.\"")],
        "sources": [src("witt.source.luther-letters-currie", "letter XXVIII, to Karlstadt, 14 October 1518 (" + CU + ", lines 4231-4312)")]},
    "witt.story.diet-of-augsburg-1530": {
        "edits": [("absent_detail", "but not an eyewitness account of its reading before the Diet itself - no description of the room, the Emperor's own reaction, or the proceedings that followed its presentation.",
                   "and this telling keeps to them. It leaves out what people there reported. The Nuremberg delegates wrote that the Emperor first refused to have it read. Jonas wrote to Luther that the Emperor listened well enough. Brenz said he slept through part of it.")],
        "sources": [src("witt.source.reu-augsburg-collection", "the Nuremberg delegates' letter (file lines 31783-31830); Jonas and Brenz as quoted by the editor (5268-5276)")]},
    "witt.source.reu-augsburg-collection": new_src("witt.source.reu-augsburg-collection", WI, "M. Reu (editor)", "The Augsburg Confession: A Collection of Sources with an Historical Introduction",
                                                  "Chicago, 1930, vendored as " + RE + ", opened at file lines 5225-5276 and 31723-31830", "The Augsburg Confession: A Collection of Sources with an Historical Introduction, ed. M. Reu (Chicago, 1930)"),
    "witt.dw.the-poor-man-at-the-door": {
        "edits": [("text", "What we cannot tell you is what an actual wedding day looked like among us. Luther's Order of Marriage gives the rite as he proposed it. No source of ours describes a single wedding as it was kept.",
                   "What an ordinary wedding day looked like among us, we cannot tell you. Luther's Order of Marriage gives the rite as he proposed it. We have a glimpse of one prince's wedding, at Torgau in 1536. Luther gave the couple to each other in the evening. The next morning Dr. Pommer blessed them, because Luther was ill."),
                  ("tensions", "no source describes a single wedding as it was kept, or what a wedding day looked like", "one letter gives a glimpse of a prince's wedding, and no source we have opened shows an ordinary one")],
        "sources": [src("witt.source.luther-letters-currie", "a letter of 1536 on the wedding at Torgau (" + CU + ", lines 19355-19365)")]},
    "witt.dw.truly-god-and-truly-man": {
        "edits": [("tensions", "only the creed's own three-article structure, naming Father, Son, and Spirit each as God without ever using that later word;",
                   "the household creed names Father, Son, and Spirit without the word Trinity, and our Augsburg Confession says only that Nicaea's decree on the three Persons is true;")],
        "sources": [src("witt.source.melanchthon-augsburg-confession", "Article I (file line 171)")]},
    "witt.term.transubstantiation": {
        "edits": [("senses", "A single work, single register -- the weakest evidentiary base of any term in our lexicon.",
                   "The founder returned to it in the Smalcald Articles, where he says we care nothing about the sophistical subtlety.")],
        "sources": [src("witt.source.book-of-concord", "Smalcald Articles, Part III, on the Sacrament of the Altar (" + BC + ", line 17053)")]},
    "witt.gravity.the-word": {
        "edits": [("description", "Nothing we hold tells of its reception beyond Wittenberg's own congregation, which",
                   "Beyond Wittenberg we have only glimpses. The congregation at Leisnig chose its own ministers, and Bremen called Friar Henry to preach. We know most about Wittenberg's own congregation, which")]},
}


def c(item, claims, file, lines, note="Faithful."):
    return dict(item=item, claims_checked=claims, source_file=file, source_lines=lines, note=note)


H1 = T + "luther_hymns_bacon-allen.txt"
TT = T + "luther_table-talk_bell1886.txt"
V1 = T + "luther_works-v1-selected_jacobs-spaeth1915.txt"
V2 = T + "luther_works-v2-selected_jacobs-spaeth1916.txt"
CC = T + "npnf214_seven-ecumenical-councils.xml"
AM = T + "npnf210_ambrose-select-works-letters.xml"
ZW = T + "zwingli_selected-works_jackson1901.txt"
CT = T + "calvin-zurich-pastors_consensus-tigurinus-mutual-consent-sacraments_beveridge1844.txt"
AP = T + "melanchthon_apology-augsburg-confession_bente-dau1921.txt"
PA = T + "palladius_lausiac-history_clarke1918.txt"

CORRECT = [
    c("ijc.dw.ancient-custom", "Julius's custom sentence; hymns at Milan 'after the manner of the Eastern Church', kept since and imitated by almost all; Damasus wrote verse", AU, "13771-13780", "Faithful. Also npnf204 23551 and npnf203 41382."),
    c("ijc.dw.jesus", "Leo: equally perilous to believe Christ only God without man, or only man without God", LE, "5488", "Leo's line is faithful. The creed was not reopened."),
    c("ijc.dw.room-for-hesitation", "Eusebius hesitated, signed and sent an explanation 'that no one might impugn his motives'", SO, "2977-2985"),
    c("ijc.contested.bishop-of-those-outside", "the wording of Constantine's remark, at a dinner for bishops, in Eusebius alone", EU, "66730-66740"),
    c("ijc.contested.canon-28-meaning", "Percival on Paschasinus recognizing Anatolius as first after Rome, and Lucentius's protest made in heat", CC, "22345-22365"),
    c("ijc.contested.constantine-conversion", "Lactantius's dream and shields; Eusebius's midday cross, the army as witness, the oath", LA, "10612-10625", "Faithful. Eusebius at npnf201 61200-61210."),
    c("ijc.contested.primacy-reception", "the Coustant note limiting Julius's claim to the case of Alexandria", T + "npnf204_athanasius-select-works-letters.xml", "23551-23562"),
    c("ijc.limit.jesus-to-you", "Leo: 'Let the sinner be glad in that he is invited to pardon. Let the gentile take courage in that he is called to life'", LE, "14509"),
    c("ijc.story.bees-of-milan", "the courtyard, the swarm in and out of the open mouth, the father's words", T + "paulinus-milan_vita-ambrosii_kaniecka1928.txt", "3014-3091"),
    c("ijc.story.dream-before-battle", "the dream, the sign on the shields, the victory", LA, "10612-10625"),
    c("ijc.figure.damasus", "a fine talent for verse; died almost eighty under Theodosius", R, "41380-41384"),
    c("ijc.figure.ambrose", "the emperor is within the Church, not above it", AM, "42663", "That line is faithful. His dates were not checked."),
    c("ijc.figure.pulcheria", "Anatolius: 'most pious and in all respects faithful'; the decision laid on the altar at Euphemia's shrine", CC, "20340-20350"),
    c("ijc.figure.valens", "bishops loyal to Nicaea exiled and harried under Valens", SO, "13115-13165"),
    c("ijc.demo.never-settled", "'Peter has spoken thus through Leo'; 'things secular stand on a different basis from things divine'", CC, "20000", "Faithful. Leo's line is npnf212 9081."),
    c("ijc.gravity.orthodoxy-enforcement", "the 380 law keeps the name Catholic Church for one confession; exile and force under Valens", SO, "40614-40630"),
    c("hal.dw.doubt", "the mother carried fainting from the funeral; 'unbelieving tears; for they know no limits'", J, "8110-8130"),
    c("hal.contested.marcella-agency", "recourse to her in disputes after 385; opinions given as from Jerome or another; priests among those who asked", J, "26175-26190"),
    c("hal.story.marcella-standing", "the same passage, and the apostle's rule", J, "26175-26190"),
    c("hal.contested.paula-jerome-relationship", "Palladius: hindered her by his jealousy; 'will die first and be freed from his bad temper'", PA, "475; 435"),
    c("hal.story.marcella-death", "she thanked God the young woman was unharmed, and that the capture found her poor and did not make her so", J, "26360-26372", "The closing scene is faithful. The beating was not reopened."),
    c("hal.story.ciceronian-dream", "fasting and then reading Cicero, then Plautus; the prophets' style rude and repellent", J, "6460-6475", "The opening is faithful. The judgment scene was not reopened."),
    c("hal.story.paula-epitaph", "chanted the psalms in Hebrew; left her daughter a mass of debt", J, "22015-22025; 21481", "Those two claims are faithful."),
    c("hal.demo.women-own-words", "Paula spoke Hebrew without a trace of Latin accent; her daughter learned it too", J, "22015-22025"),
    c("hal.story.desert-romances", "Malchus closed as 'a history of chastity for the chaste'", J, "31396", "That line is faithful. The plot details were not reopened."),
    c("hal.figure.pammachius", "the hospice for strangers at Portus with Fabiola", J, "15231; 15589"),
    c("pahc.witness.doubt-and-asking", "ask without doubting; the double-souled are saved with difficulty", A2, "2395-2410"),
    c("pahc.witness.jesus-as-god", "Justin: the Son in the second place, the prophetic Spirit in the third", A1, "14392", "Justin is faithful. Ignatius was not reopened here."),
    c("pahc.witness.marriage-and-wealth", "the bishop's approval of a marriage; the vine and the elm", A1, "8735", "Faithful. Hermas at anf02 2934-2945."),
    c("pahc.witness.outside-our-community", "those who lived reasonably were Christians; one repentance; the divorced wife who repents", A1, "15686", "Faithful. Hermas at anf02 1930-1935."),
    c("pahc.witness.outsider-view", "the meal common yet harmless; two women tortured; a depraved and immoderate superstition", EU, "19475-19510"),
    c("pahc.witness.scripture-and-testimony", "Moses older than all the Greek writers, and Plato drawing on him", A1, "15608; 15998"),
    c("pahc.witness.who-was-jesus", "truly born, truly persecuted, truly crucified, truly raised", A1, "6610-6625"),
    c("pahc.limit.faith-alone-later-frame", "1 Clement 32-33; Polycarp to the Philippians 1", A1, "1531; 3254-3258"),
    c("pahc.story.didache-eucharist", "the vine of David; thanks after confessing transgressions", LA, "12962; 13089"),
    c("pahc.story.first-clement-corinthian-dispute", "'the points respecting which you consulted us'; 'not only us'; men who served blamelessly; read later at Corinth", A1, "527; 2055; 1942", "Faithful. Dionysius at anf08 71765."),
    c("pahc.story.grandsons-before-domitian", "nine thousand denaria, thirty-nine plethra, the corns on their hands, let go, leaders of the churches", A8, "71556-71590"),
    c("pahc.story.hermas-visions", "created first of all; Clement and Grapte", A2, "1004-1015"),
    c("pahc.story.nero-scapegoating", "convicted less for the fire than for hatred of mankind; skins of beasts, crosses, flames", T + "tacitus_annals-15-44_church-brodribb1876.txt", "60-75"),
    c("pahc.story.pliny-interrogation", "asked two and three times; persisted; punished for obstinacy; the two women", EU, "19475-19510"),
    c("pahc.story.polycarp-forwards-letters", "the letters 'subjoined to this Epistle'", A1, "3610-3620"),
    c("pahc.story.quintus-recantation", "Quintus the Phrygian forced himself and others forward, then took fright", A1, "3841-3850"),
    c("pahc.force.monepiscopacy-consolidation", "Irenaeus's list from Linus", A1, "39824-39850", "Only the Against Heresies passage was checked."),
    c("pahc.force.transmission-network", "Dionysius on reading Rome's letters; Clement to send Hermas's book abroad", A8, "71765"),
    c("rzg.witness.a-quieted-mind", "Christ the mirror of our election", SC, "684-690", "Faithful, but see rzg.limit.doubt-and-assurance for what it leaves out."),
    c("rzg.witness.marriage-a-holy-ordinance", "marriage beside farming, building, shoemaking and shaving; two witnesses; no drums or musicians; blessed before the sermon", T + "calvin_institutes-christian-religion-vol3_beveridge1845.txt", "23122-23133", "Faithful. The Geneva law was checked at lines 7877 and 8067 of the 1561 text."),
    c("rzg.witness.using-this-worlds-goods", "food for need and enjoyment; flowers, gold and silver; Article XXIII on clerical wealth", I2, "13636-13715"),
    c("rzg.witness.one-supper-two-poles", "Article XVIII and the ninth Head", CT, "765-771"),
    c("rzg.witness.what-we-have-of-christ", "Zwingli: to be taught better, but only from the Scriptures", ZW, "4487-4493"),
    c("rzg.contested.sign-and-the-thing-signified", "the ninth Head quoted exactly", CT, "765-771"),
    c("rzg.contested.zwinglis-remembrance-vs-negotiated-consensus", "both formulas quoted exactly", ZW, "4564-4570"),
    c("rzg.limit.saints-cult-refused", "neither adore nor invoke; honored as members of Christ; feasts of saints rejected", SC, "496-505; 1426"),
    c("rzg.story.calvins-journey-to-zurich", "Farel the indefatigable soldier of Christ suggested the visit; the two churches agree in judgment", CT, "98-120"),
    c("rzg.story.first-zurich-disputation", "the tinker's day; Hegenwald sat with them; about six hundred", ZW, "1617-1640"),
    c("witt.dw.a-narrow-word-plainly-spoken", "the ungodly to be tormented without end; those who teach an end to it condemned", AC, "438"),
    c("witt.dw.how-the-promise-reached-us", "'I did nothing; the Word did it all'; the Bible in the dust under the bench", V2, "14931", "Faithful. The second line is works v1, 269."),
    c("witt.dw.nothing-against-scripture-or-the-church-catholic", "married priests in the ancient Church; forced single life in Germany four hundred years before", AC, "730-733"),
    c("witt.dw.one-holy-church-forever", "one holy Church is to continue forever", AC, "277", "That article is faithful. The Marburg articles were not reopened."),
    c("witt.contested.justification-accounted-and-made", "'to be justified' used in two ways; Scripture speaks in both", AP, "1080-1090"),
    c("witt.contested.two-governments-historical-scope", "the two governments; Christ's kingdom against Satan's", T + "luther_works-v3-selected_various1930.txt", "12319", "Faithful. The second pairing is bondage-of-the-will 14748."),
    c("witt.story.brussels-martyrs", "John and Henry; true priests of God's own making", H1, "1760; 1800"),
    c("witt.story.composing-the-magnificat", "three quires sent on Easter Sunday, three days before he left", T + "luther_works-v3-selected_various1930.txt", "6335"),
    c("witt.story.first-german-mass-sung", "the Eighth Tone for the Epistle, the Sixth for the Gospel, Christ a good Friend", H1, "758"),
    c("witt.story.household-and-kate-on-prayer", "patience with Kate; her question on cold prayer and his answer", TT, "3013; 3148"),
    c("witt.story.letter-to-albrecht-and-theses-circulation", "the dregs of humanity; 'taught to their death'", V1, "1004; 1026"),
    c("witt.story.prayer-for-rain-1532", "rain within half an hour, lasting a fortnight", TT, "3189"),
    c("witt.story.return-and-the-eight-sermons", "no signs of love; lest Wittenberg become Capernaum", V2, "14681"),
    c("witt.story.speratus-hymn-under-the-window", "three hymns by Speratus; a wanderer from Prussia beneath the window", H1, "691"),
    c("witt.force.absent-inputs-1525-and-1555", "'flay and rob'; 'the sword is at your throats'", W4, "10402; 10419"),
    c("witt.force.internal-fracture-fenced", "'in our Churches no Anabaptists have arisen'", AP, "4701"),
    c("ijc.figure.leo", "the bishops at Chalcedon: 'Peter has spoken thus through Leo'", CC, "20000"),
    c("ijc.figure.julius", "the letter's appeal to old custom", T + "npnf204_athanasius-select-works-letters.xml", "23551"),
    c("hal.figure.blaesilla", "died within months of taking up the stricter life", J, "7919", "Faithful: Jerome says four months."),
    c("hal.dw.church-failure", "the preface to Ezekiel that seems to mock Rufinus after his death", J, "47996", "Only this claim was checked. The line telling a critic to rejoice was searched for and not found."),
    c("pahc.witness.apostolic-practice", "Christ sent by God, the apostles by Christ", A1, "1845"),
    c("pahc.force.authority-consolidation", "the presbytery fitted to the bishop as strings to a harp", A1, "4831", "That line is faithful. The other loci were not reopened."),
    c("pahc.term.presbyterion", "the harp image", A1, "4831"),
    c("pahc.figure.hermas", "he was once sold as a slave, though another copy differs", A2, "649"),
    c("pahc.figure.justin", "kept the philosopher's gown", A1, "17330"),
    c("pahc.figure.papias", "asked those who had followed the elders; valued the living voice over books", EU, "20519; 20360"),
    c("rzg.figure.zwingli", "preached straight through Matthew", ZW, "211", "Faithful to the edition's introduction."),
    c("rzg.figure.faber", "Vicar General of Constance, one of the ablest disputants on the Roman side", ZW, "1552", "Faithful to the edition's note."),
    c("rzg.figure.hegenwald", "sat through the disputation and wrote it down against the mockers", ZW, "1617-1626"),
    c("rzg.figure.farel", "suggested the visit to Zurich and went with Calvin", CT, "110-118"),
    c("rzg.figure.bullinger", "pupil and successor of Zwingli; wrote the confession", SC, "82; 193"),
    c("rzg.term.confession-of-faith", "written in 1562 for his own use, published in 1566", SC, "193-245", "The dates are faithful."),
    c("witt.contested.theses-door-posting", "the posting account is the 1915 editor's", V1, "474"),
    c("witt.figure.speratus", "three of the eight hymns; the traveller from Prussia is not named", H1, "691"),
    c("witt.term.marriage", "the most common and noblest estate", T + "luther_large-catechism_bente-dau1921.txt", "1715"),
    c("witt.gravity.bodily-presence", "truly present; they reject those that teach otherwise", AC, "324"),
]
