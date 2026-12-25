"""Smallest edits for the ijc candidates."""
from build import E

HOM = "It includes the words of Palladius of Ratiaria, condemned at Aquileia in 381; a Homoian sermon that Augustine answered; and the arguments of the bishop Maximinus, who debated him in Africa in 427 or 428"

E("ijc.contested.homoian-content",
  [("- Nearly the entire record of Homoian theology survives through opponents", "- Most of the record of Homoian theology survives through opponents"),
   ("'The one substantial piece of Homoian self-testimony (Auxentius on Ulfila) survives as partly-erased marginal material in a single manuscript, with no public-domain English translation - and even its",
    "'Homoian self-testimony does survive in Latin, but this world draws on almost none of it. " + HOM + ". Auxentius on Ulfila survives as partly-erased marginal material in a single manuscript. No public-domain English of these texts has been found, and even the Auxentius letter''s"),
   ("author''s own identity carries", "author carries")],
  [], [])

E("ijc.term.homoios",
  [("one precious fragment of Homoian self-testimony (a pupil''s letter on Ulfila) survives, nearly erased, in a single manuscript. Almost everything else comes through the winning side''s later historians",
    "a little of the Homoians'' own writing survives too, in Latin. One piece is a pupil''s letter on Ulfila, nearly erased in its one manuscript. Most of the rest comes through the winning side''s later historians")],
  [], [])

E("ijc.limit.reading-alone",
  [("What we do have is a moment when scripture met fear directly. During the siege",
    "Two things come near it. One is told by Augustine, who taught rhetoric at Milan and was not yet one of us. He was weeping over his own life when he opened Paul's letters and read one passage in silence. He says that all his doubt went away. The other is a moment when scripture met fear directly. During the siege"),
   ("is a devotional genre this world's corpus does not contain; its scripture-engagement survives as argument and liturgy. The one attested scene of scripture meeting fear is the psalm-singing",
    "is rare in this world's corpus, whose scripture-engagement survives mostly as argument and liturgy. Augustine gives one such account, at Milan in 386, as an outside witness (Confessions VIII.12). The attested scene of scripture meeting a whole people's fear is the psalm-singing"),
   ("the one scene we have is a besieged congregation singing hymns and psalms together.",
    "we have Augustine's story of reading Paul at Milan, and a besieged congregation singing hymns and psalms together.")],
  [("ijc.source.augustine-confessions", "Confessions VIII.12 (npnf101 lines 13109-13140)")],
  ["a promise that reading will end a visitor's doubt or fear, as Augustine says that it ended his"])

E("ijc.term.tomus",
  [("not an opinion for the bishops to weigh, but a statement with the see''s standing behind every line. Chalcedon''s own Definition takes it up.",
    "a statement with the see''s standing behind every line. The bishops at Chalcedon weighed it all the same. Some from Illyria asked for explanations. Later the bishops were asked, one by one, whether it agreed with the creeds of Nicaea and Constantinople, and 161 gave their answers singly. Chalcedon''s own Definition takes it up."),
   ("and those who received it heard the see of Peter speaking.\"", "and bishops there cried out that Peter had spoken through Leo. They cried too that Cyril had taught the same.\"")],
  [("ijc.source.chalcedon-acts", "Sessions II and IV (npnf214 lines 20000-20015, 20099-20138)")],
  ["a claim that the council received the Tome without testing it"])

E("ijc.figure.theodosius",
  [("Two church historians, writing decades on, say the emperor did public penance.",
    "Augustine says that the emperor did public penance, and so do two church historians who wrote later still.")],
  [("ijc.source.augustine-city-of-god", "V.26 (the penance; npnf102 lines 11210-11218)")], [])

E("ijc.force.transmission-archival",
  [("(the commissioned verse program)", "(Damasus wrote many short works in verse; the notice names no inscription)"),
   ("These were Rome's growing chancery and the keepers of council acts. They also included Damasus's deliberate program of public inscription, which he commissioned. The world's",
    "These were Rome's growing chancery and the keepers of council acts. The world's"),
   ("- Damasus commissioning inscription in a lettering made for permanence and public reading",
    "- the council letters that the church historians could still copy out whole, generations later")],
  [("ijc.source.theodoret-he", "II.17; V.9-11 (council letters copied whole; npnf203 lines 10198-10290, 15904-16150)")], [])

E("ijc.gravity.sacramental-institutional-tension",
  [("(the martyr-verse program - sanctity annexed to an institutional project)", "(Damasus wrote many short works in verse; the notice names no martyr or shrine)"),
   ("Damasus MANAGES the tension rather than resolving it. He takes martyr-holiness, a moral register, into service for Rome's claim of rank. Leo preaches Peter and Paul, martyrs, as the ground of Rome's rank.",
    "Leo MANAGES the tension rather than resolving it. He preaches Peter and Paul, martyrs, as the ground of Rome's rank. That takes martyr-holiness, a moral register, into service for a claim of office."),
   ("- Damasus's epigraphy - sanctity converted into primacy-supporting institutional capital - Leo's preaching", "- Leo's preaching")],
  [], [])

E("ijc.term.martyrium",
  [("Damasus furnished the martyr shrines of Rome with commissioned verse inscriptions in a lettering made for the purpose - public, legible claims that this see's memory of its dead runs back to the apostles unbroken.",
    "Modern scholars tell of verse inscriptions that Bishop Damasus set up at the martyr shrines of Rome. None of the texts we draw on describes them."),
   ("The program is attested by a contemporary who worked in Damasus's own chancery - Jerome records his verse-making - and by the surviving inscriptions themselves, in stone or early copy; what this build cannot quote is any single epigram's text in English.",
    "Jerome, who worked for Damasus, records only that he wrote verses. He names no shrine and no inscription. The program is known from the inscriptions themselves, through modern scholarship; no epigram is in the texts we draw on."),
   ("A pilgrim reading verses at a grave was shown memory made lasting.", "A shrine kept the memory of the dead in a place where people could go.")],
  [], ["a claim that Jerome describes inscriptions at the martyrs' graves"])

# W1c's random-sample findings, W1c-112 to 115
E("ijc.contested.damasine-decretals",
  [("(the securely-attested epigraphic program)", "(Damasus wrote many short works in verse; the notice names no inscription)"),
   ("genuine synodical letters survive embedded in Theodoret''s history, and the epigraphic program is contemporary, physical, and witnessed by Jerome, who worked in his chancery.",
    "genuine synodical letters survive embedded in Theodoret''s history, and the law of 380 names him as holding the faith that Peter gave to the Romans. Jerome, who worked for him, says only that he wrote verses."),
   ],
  [("ijc.source.sozomen-he", "VII.4 (npnf202 lines 40614-40625)")], [])

E("ijc.dw.how-we-read",
  [("What we do tell is the channels: confessing the creed and singing hymns and psalms together.",
    "What we do tell is the channels: the lesson read out in church and the bishop's sermon on it, confessing the creed, and singing hymns and psalms together.")],
  [("ijc.source.leo-sermons", "Sermons that open from the lesson just read (npnf212 lines 17810-17814)")], [])

E("ijc.force.chalcedon-failed-consensus",
  [("the rejection itself (Egypt''s resistance at the council and its hardening into permanent division) is NOT witnessed in this edition''s own extracts - the Egyptian bishops'' protest scene is in the complete acts, which this build''s vendored base does not carry (Percival prints extracts; Price & Gaddis 2005 is in copyright, referenced only). Verified via authority throughout; the vendored extracts witness the settlement''s claimed finality, not its rejection.",
    "this edition carries the first step, as canon XXX: the bishops of Egypt put off signing Leo''s letter until they had an archbishop. The later hardening into permanent division is NOT witnessed in it (Percival prints extracts; Price & Gaddis 2005 is in copyright, referenced only), and is verified via authority."),
   ("They reject it at once, beginning in Egypt at the council itself.",
    "At the council itself the bishops of Egypt would not yet sign Leo's letter. They said that by their custom they did nothing without their archbishop, and they had none. The council let them wait, and recorded that they were not opposing the faith."),
   ("The refusal at the council itself shows this was no longer so.", "The division that followed shows this was no longer so."),
   ("(the Egyptian resistance beginning at the council itself - in the complete acts, carried here via the scholarship, not this edition's extracts)",
    "(this edition shows the Egyptian bishops putting off their signature in canon XXX; the later resistance is carried here via the scholarship)")],
  [("ijc.source.chalcedon-acts", "Canon XXX, the bishops of Egypt (npnf214 lines 22511-22550)")], [])

E("ijc.term.primatus",
  [("Asserted in writing from Julius (341), built in stone under Damasus, stated most fully by Leo", "Asserted in writing from Julius (341), named in the law of 380, stated most fully by Leo"),
   ("Jerome, who worked in Damasus''s chancery, records the verse inscriptions.", "the law of 380 points to the faith that Peter gave to the Romans, as Damasus of Rome then held it.")],
  [("ijc.source.sozomen-he", "VII.4 (npnf202 lines 40614-40625)")], [])
