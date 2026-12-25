"""Smallest edits for the pahc candidates."""
from build import E, S

IREN = ("pahc.source.irenaeus-adversus-haereses", "3.3.4 (Polycarp taught by apostles, and in talk with many who had seen Christ; John at Ephesus until Trajan's time; anf01 lines 39857-39899)")
QUAD = ("pahc.source.second-third-century-remains", "Quadratus (some whom Jesus healed lived into his own time; anf08 lines 70030-70037)")
NEARER = ("Others stood nearer. Irenaeus had seen Polycarp of Smyrna when he was young. He wrote that apostles had taught Polycarp, and that Polycarp had talked with many who had seen Christ. "
          "And Quadratus wrote that some of the people Jesus healed had lived on into his own time.")
NOTE = [("none claims to have seen Jesus, but Papias says he questioned those who had followed the elders, and Eusebius reads him as a hearer of Aristion and the presbyter John, whom Papias calls disciples of the Lord (HE 3.39); the value",
         "none claims to have seen Jesus, but Irenaeus says that Polycarp was taught by apostles and talked with many who had seen Christ (Against Heresies 3.3.4), Quadratus says that some whom Jesus healed lived into his own time, and Papias says he questioned those who had followed the elders, and Eusebius reads him as a hearer of Aristion and the presbyter John, whom Papias calls disciples of the Lord (HE 3.39); the value")]

E("pahc.witness.how-we-know",
  NOTE + [("He named Aristion and the presbyter John as disciples of the Lord. In Rome,", "He named Aristion and the presbyter John as disciples of the Lord. " + NEARER + " In Rome,")],
  [IREN, QUAD], ["what Irenaeus says of Polycarp, or Quadratus says of those who were healed, told as more than their own word"])
E("pahc.demo.center-how-we-know",
  NOTE + [("He named Aristion and the presbyter John as disciples of the Lord. He valued the living and abiding voice above what he could get from books.",
           "He named Aristion and the presbyter John as disciples of the Lord. " + NEARER + " Papias valued the living and abiding voice above what he could get from books.")],
  [IREN, QUAD], [])

E("pahc.witness.reading-scripture",
  [("Reading was a public, gathered, spoken event, not a private one. In Rome,", "Reading was first of all a public, gathered, spoken event. In Rome,"),
   ("- \"A person who could not read received", "- \"Not everyone first met the scriptures by hearing them. Tatian, once a hearer of Justin, says that he found these writings when he had gone off by himself. Irenaeus says that Tatian later left the church.\"\n- \"A person who could not read received"),
   ("Reading, for us, was not a private thing done alone with a scroll. On the day we gathered,", "Reading, for us, was first of all something we did together. On the day we gathered,"),
   ("by hearing it and by the teaching that followed. What we called scripture,",
    "by hearing it and by the teaching that followed. Not everyone first met them that way. Tatian, who had listened to Justin, wrote that he went off by himself to look for the truth. There he came on these writings, and they led him to believe. He later left the church. What we called scripture,")],
  [("pahc.source.tatian-address", "ch. 29 (anf02 lines 6965-6985)")], [])

E("pahc.force.neronian-persecution",
  [("No one could simply point to someone who had been there. Argument took the place of direct witness.",
    "It did not happen all at once. Irenaeus says that John lived on at Ephesus into the time of the emperor Trajan. He says too that Polycarp had talked with many who had seen Christ. But there were fewer and fewer to ask. More and more, argument had to do the work of direct witness."),
   ("FORMATION IMPACT: the most direct trigger for this world's defining formation logic. It produced the urgency behind authority consolidation. It is the root condition",
    "FORMATION IMPACT: we read this as the most direct trigger for this world's defining formation logic. That is an interpretation. On that reading, it produced the urgency behind authority consolidation. It is the root condition")],
  [IREN], [])

E("pahc.contested.rivals-undefeated",
  [("All primary witnesses to them in this world's own registry are hostile or later - none is these movements' own voice in its own words,",
    "All primary witnesses to them in this world's own registry are hostile or later - beyond a few sayings that opponents quote, none is these movements' own voice in its own words,"),
   ("is hostile, later, or both: Tertullian writes", "is hostile, later, or both: Justin, who writes of Marcion as still alive and teaching, writes to condemn him; Tertullian writes"),
   ("is itself substantively developed by exactly one voice (boundary-drawing's own thin, single-source evidentiary base)",
    "is developed at length by one voice, and briefly by a second, Polycarp (Philippians 7)"),
   ("This build cannot recover how Marcion, Valentinian, or Montanist teaching actually sounded in its own adherents' own words - only through later, hostile paraphrase.",
    "This build can recover how Marcion, Valentinian, or Montanist teaching sounded in its adherents' own words only in scraps that opponents chose to quote. One is a saying of the prophet Maximilla, who said that she was driven away from the sheep like a wolf, and was not a wolf. The rest is hostile paraphrase.")],
  [("pahc.source.eusebius-historia-ecclesiastica", "5.16.17 (Maximilla's saying, quoted by an opponent; npnf201 line 29851)"),
   ("pahc.source.justin-first-apology", "26, 58 (Marcion still alive and teaching; anf01 lines 14943, 16131)"),
   ("pahc.source.polycarp-philippians", "7 (against those who deny that Christ came in the flesh; anf01 lines 3432-3440)")], [])

E("pahc.force.contemporary-rival-movements",
  [("none is the rival movements' own voice in its own words.", "beyond a few sayings that opponents quote, none is the rival movements' own voice in its own words."),
   ("Ignatius argued at length against docetism because these rivals existed and pressed close.",
    "Ignatius had argued at length against teachers who denied that Christ truly suffered. On the usual dating of his letters, that was before Marcion, Valentinus or the New Prophecy were at work, so he was not answering them. If the letters are later, as some scholars hold, he may have been.")],
  [], [])

E("pahc.contested.egypt-exclusion",
  [("- \"An argument from documentary silence",
    "- \"This world's own texts do show Christians at Alexandria before 189. Justin tells of a young Christian there who sent a petition to the governor Felix (First Apology 29). Irenaeus says that Basilides taught there (Against Heresies 1.24). These are short notices. They do not show how a church there lived.\"\n- \"An argument from documentary silence"),
   ("mostly because one scholar finds almost no trace of Christians in its old writings before 189.",
    "mostly because one scholar finds almost no trace of Christians in its papyri before 189, though Justin and Irenaeus do mention some at Alexandria earlier.")],
  [("pahc.source.justin-first-apology", "29 (the petition to Felix at Alexandria; anf01 line 15043)"),
   ("pahc.source.irenaeus-adversus-haereses", "1.24.1 (Basilides at Alexandria; anf01 lines 33212-33223)")],
  ["a claim that no text of ours shows a Christian in Egypt before 189"])

E("pahc.force.alexandria-emergence",
  [("No pahc source is cited below for this reason;", "No pahc source is cited below for that dating;"),
   ("and correspondence-based pastoral formation. The two worlds'",
    "and correspondence-based pastoral formation. Rome had seen something like it. Justin wore a philosopher's dress there and taught whoever came to his lodgings, and Tatian was one of his hearers. The two worlds'"),
   ("with no counterpart anywhere in this world's own household- and correspondence-based pattern",
    "unlike this world's usual household- and correspondence-based pattern, though Justin's teaching at Rome comes near it")],
  [("pahc.source.martyrdom-of-justin", "2 (he taught whoever came to him; anf01 lines 29293-29320)"),
   ("pahc.source.irenaeus-adversus-haereses", "1.28.1 (Tatian a hearer of Justin; anf01 line 33664)"),
   ("pahc.source.eusebius-historia-ecclesiastica", "4.11.8 (Justin in the dress of a philosopher; npnf201 line 22442)")], [])

E("pahc.gravity.state-pressure",
  [("Ignatius's own arrest, itself of disputed date)", "Ignatius's own arrest, itself of disputed date; Urbicus at Rome under Antoninus Pius; Polycarp at Smyrna)"),
   ("and Ignatius's own letters add to them. Much", "and this world's own writers add to them: Ignatius, Justin and the church at Smyrna. Much"),
   ("The part that is directly told is narrow: one governor, in one province, around 111-113. On its own, that does not explain the silence around the churches' institutions. Nor does it drive the meaning of martyrdom, which is built entirely from Ignatius and Polycarp, not from Pliny.",
    "What is directly told is a handful of cases. A governor in Bithynia-Pontus questioned and killed Christians around 111-113. At Rome, Justin tells how the prefect Urbicus asked Ptolemaeus one thing only, whether he was a Christian, and sent him to punishment. Lucius objected, and was sent after him. The church at Smyrna tells how Polycarp was put to death. On their own, these cases do not explain the silence around the churches' institutions. Nor do they settle the meaning of martyrdom, which is built mostly from Ignatius and Polycarp, not from Pliny."),
   ("through Tacitus's account of Nero. It shows separately in Antioch and Asia Minor, through Ignatius's own arrest.",
    "through Tacitus's account of Nero and Justin's account of Urbicus. It shows separately in Antioch and Asia Minor, through Ignatius's own arrest and Polycarp's death.")],
  [("pahc.source.justin-second-apology", "1-2 (Urbicus condemns Ptolemaeus, Lucius and a third; anf01 lines 16739-16850)"),
   ("pahc.source.martyrdom-polycarp", "9-16 (Polycarp put to death at Smyrna)")], [])

E("pahc.gravity.translocal-network",
  [("No link is shown with boundary-drawing or with shared worship.",
    "Two more links show in what is kept of Dionysius of Corinth, about 170. He wrote to Nicomedia against Marcion's teaching, so a letter could help to draw a boundary. And he told the church at Rome that its letter had been read on the Lord's day, so a letter could be part of worship. Corinth is not in our three regions, but it was writing to one of them.")],
  [("pahc.source.eusebius-historia-ecclesiastica", "4.23.4, 11 (Dionysius to Nicomedia and to Rome; npnf201 lines 24998-25005)"),
   ("pahc.source.second-third-century-remains", "Dionysius of Corinth, fragment II (anf08 lines 71755-71766)")], [])

E("pahc.demo.center-coming-to-belief",
  [("Justin, the one among us who wrote about his own path, says", "Justin, one of us who wrote about his own path, says"),
   ("His is the account of a man with the time and learning to go looking for it. We do not have the same account from someone without what he had.",
    "Theophilus, a bishop at Antioch, had once disbelieved too. What he could not believe was that the dead would rise. He thought it through, he says, and met with the writings of the prophets, and now he did believe. Both were men with the time and learning to go looking. We do not have so full an account from someone without what they had.")],
  [("pahc.source.theophilus-autolycus", "1.14 (anf02 lines 8166-8190)")],
  ["Theophilus adds a warning of punishment for those who go on disbelieving; it must not be used on a visitor who cannot believe"])

E("pahc.demo.becoming-one-of-us",
  [("Most of us could not read or write, so the people who walked this road left no account in their own words. Here is what we can point to.",
    "Most of us could not read or write, so most of the people who walked this road left no account of it. But one of our writers does speak of people who stopped at the edge. Hermas saw stones that fell beside the water and could not roll in. He was told what they meant. They were people who had heard the word and wished to be baptized. Then they thought of the clean life it would ask of them, and they drew back. So it did happen. Here is what else we can point to.")],
  [("pahc.source.shepherd-hermas", "Vision 3.7 (anf02 lines 1308-1322)")],
  ["Hermas's words about those who drew back must not be used as a judgment on a visitor who is afraid or unsure"])

# W1c's random-sample findings, W1c-122 to 124
E("pahc.force.apostolic-testimony-inheritance",
  [("this inheritance is why losing the eyewitness generation was a crisis. It was not a neutral fact. The apostles'' testimony was already the test of what was legitimate. That is why its fading drove the push to gather authority.",
    "we read the push to gather authority as an answer. The people who had seen were dying. The apostles'' testimony was already the test of what was legitimate. That reading is an interpretation."),
   ("The urgency was to pass things on before the last direct witnesses were gone. It was not mainly an urgency about the world ending soon.",
    "One urgency, on this reading, was to pass things on before the last direct witnesses were gone. Another was the end itself. Ignatius wrote that the last times had come (Ephesians 11).")], [], [])
E("pahc.force.selective-canonization",
  [("Read this way, it explains something in today''s evidence. The material from Rome, Hermas above all, is thinner than the Ignatian material from Antioch and Asia Minor. It is also less securely part of the canon. That gap says nothing about how common either region''s practice was at the time.",
    "That reading has a limit. The writings kept from Rome are not thinner than Ignatius''s. Hermas alone is several times as long as his seven letters. And how much was kept says nothing about how common either region''s practice was at the time.")], [], [])
E("pahc.term.two-ways",
  [("Taught household by household, adaptable to whoever is receiving it, answering to no central office.",
    "The manual says to teach it before baptism. It does not say where, or by whom.")], [], [])

W = "post-apostolic-house-church"
S("pahc.source.theophilus-autolycus", W, "Theophilus of Antioch (bishop from about 168)",
  "To Autolycus, Book I ch. 14 only: he tells an unbeliever that he too once disbelieved that the dead would rise, and how he came to believe",
  "Ante-Nicene Fathers vol. 2 (1885), trans. Marcus Dods, vendored as cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, I.14 at file lines 8163-8190",
  "Theophilus of Antioch, To Autolycus, trans. Marcus Dods, Ante-Nicene Fathers vol. 2 (1885)", "anf02")
S("pahc.source.tatian-address", W, "Tatian (once a hearer of Justin at Rome)",
  "Address to the Greeks, ch. 29 only: how he came to believe through reading the scriptures by himself",
  "Ante-Nicene Fathers vol. 2 (1885), trans. J. E. Ryland, vendored as cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, ch. 29 at file lines 6960-6985",
  "Tatian, Address to the Greeks, trans. J. E. Ryland, Ante-Nicene Fathers vol. 2 (1885)", "anf02",
  note="Irenaeus says that Tatian left the church after Justin's death (Against Heresies 1.28.1). This witness is to one man's reading, not to the churches' practice.")

E("pahc.term.diakonos",
  [("The diakonoi do the work that sits closest to the household''s hospitality: help for the widow, the orphan, the prisoner, the stranger with nowhere else to eat.",
    "The diakonoi are the ones who serve. At Rome, Hermas shows that widows and orphans depended on them, for he condemns the deacons who robbed them. In Justin''s account it is the one presiding who keeps the common gifts, and who helps orphans, widows, the sick, prisoners and strangers from them.")],
  [("pahc.source.shepherd-hermas", "Similitude 9.26 (deacons who plundered widows and orphans; anf02 line 4910)")], [])
