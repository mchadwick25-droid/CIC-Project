"""Smallest edits for the hal candidates. E(record, [(old, new)], sources, guards). Text is raw YAML, matched across line breaks."""
from build import E, S

AJ = ("hal.source.jerome-against-jovinianus", )

E("hal.dw.apostolic",
  [("We did not claim an unbroken line from the apostles. We argued from the patterns in scripture:",
    "We did not claim an unbroken line from the apostles. But Jerome did claim an old likeness. He read Philo, a Jewish writer, and took him to be praising the first believers at Alexandria. None of them was rich and none was poor, he wrote, and that is how monks now wished to live. We argued too from the patterns in scripture:"),
   ("- contemporaries inside the church contested",
    "- Jerome took Philo's account of an ascetic community as a picture of the first church at Alexandria; many later readers have held that Philo was describing Jews\n- contemporaries inside the church contested")],
  [("hal.source.jerome-de-viris", "ch. 11, Philo (npnf203 lines 39640-39652)")],
  ["a claim that Philo was in fact describing Christian monks"])

E("hal.dw.sin-grace",
  [("The bread and cup were the Lord's body and blood, and that is nearly all our writings say. We offered almost no theory of the manner of it.",
    "The bread and cup were the Lord's body and blood. We offered almost no theory of the manner of it. We said more about how to come to it. At Rome, Jerome wrote, the faithful received at all times. He neither blamed the custom nor praised it. Let each of us look into our own heart, he said, and then come."),
   ("- eucharistic practice is barely described in the record - reverence is attested, detail is not",
    "- eucharistic practice is told only in passing - how often people received, who should hold back - and no full service is set out")],
  [("hal.source.jerome-ep48", "sec. 15 (npnf206 lines 9935-9998)")],
  ["Jerome's rules on who should hold back from the table given as advice, or used to judge a visitor"])

E("hal.force.pagan-backlash",
  [("name: Pagan-aristocratic and social backlash against renunciation", "name: Social backlash against renunciation, much of it from Christians"),
   ("Pagan families of the Senate, and Roman society beyond them, saw a noble's renunciation as a betrayal of family and rank. Choosing this life",
    "Many in Rome saw a noble's renunciation as a betrayal of family and rank. The critics were not only pagans. When Paula was attacked for this life, Jerome wrote that he could have understood it from pagans or Jews. The shame, he said, was that it came from Christians. Choosing this life"),
   ("- the standing pagan senatorial culture",
    "- Jerome's own word that it was Christians who attacked Paula and Melanium for their way of life (Ep. 45 sec. 4)\n- the standing pagan senatorial culture")],
  [], [])

E("hal.force.marcella-household",
  [("A widow had already chosen, on her own, the discipline that became our shared practice.", "A widow had already chosen the discipline that became our shared practice."),
   ("No outside teacher had yet named it or put it in order for her. This was the seed from within:",
    "She did not start from nothing. Jerome says she heard of this life from priests of Alexandria, and from the bishops Athanasius and then Peter, who had fled to Rome. They told of Antony, of the monasteries of Pachomius, and of the rule laid down for virgins and widows. But she was the one who took it up, when no other noble lady in Rome had dared. This was the seed from within:")],
  [], [])

E("hal.force.augustine-dispute",
  [("with a respected fellow scholar who would not give way. Augustine held", "with a respected fellow scholar. Augustine held"),
   ("He sharpened his commitment to the Hebrew text and defended it.",
    "He sharpened his commitment to the Hebrew text and defended it. In a later letter Augustine wrote that Jerome had now convinced him. It was good to translate from the Hebrew. But he still did not want the new version read out in his churches.")],
  [], [])

E("hal.gravity.patronage-authority",
  [("- Paula's fortune funding Jerome's travel, Hebrew teachers, and the entire Bethlehem foundation",
    "- Paula's fortune funding much of the Bethlehem foundation, beside what Jerome raised himself - he says that he paid his Hebrew teacher, and that he had his family's property sold when the cost of the monastery and hospice outran him")],
  [("hal.source.jerome-ep66", "sec. 14 (npnf206 lines 15686-15700)"), ("hal.source.jerome-ep84", "sec. 3 (npnf206 lines 19005-19010)")],
  ["a claim that Paula alone paid for Bethlehem, or for Jerome's Hebrew teachers"])

E("hal.gravity.ascetic-renunciation",
  [("It was also the money behind all we built.", "It also paid for much of what we built."),
   ("yet that same unmade wealth was the material source of everything we built.", "yet that same unmade wealth paid for much of what we built.")],
  [("hal.source.jerome-ep66", "sec. 14 (Jerome has his own family's property sold for the monastery and hospice; npnf206 lines 15686-15700)")], [])

E("hal.term.patrocinium",
  [("a presbyter''s travel, his Hebrew teachers, the community he came to lead, all resting on whether a widow''s fortune continued to back him.",
    "the community a presbyter came to lead rested in large part on whether a widow''s fortune continued to back him. It did not rest there wholly. Jerome says that he paid his Hebrew teacher, and that he had his family''s property sold to go on building.")],
  [("hal.source.jerome-ep66", "sec. 14 (npnf206 lines 15686-15700)"), ("hal.source.jerome-ep84", "sec. 3 (npnf206 lines 19005-19010)")], [])

E("hal.term.monasterium",
  [("- we must not supply schedule-level daily detail", "- we must not supply daily detail beyond what Jerome's letter on Paula says"),
   ("all raised and sustained from Paula''s fortune.", "raised and sustained in large part from Paula''s fortune."),
   ("specific daily-life and schedule details are modern reconstruction from one letter plus analogy, and are never to be presented as documented.",
    "Jerome's letter on Paula gives the women's hours of prayer - dawn, the third, sixth and ninth hours, evening and midnight. Detail beyond that letter is modern reconstruction by analogy, and is never to be presented as documented."),
   ("funded from Paula's fortune.\"", "funded in large part from Paula's fortune.\""),
   ("\"supplying schedule-level daily detail\"", "\"supplying daily detail beyond what Jerome's letter on Paula says\"")],
  [("hal.source.jerome-ep66", "sec. 14 (npnf206 lines 15686-15700)")], [])

E("hal.term.monachus",
  [("What is NOT attested is any of these men individually: the unnamed members of the Bethlehem men''s community are never individuated in any surviving source.",
    "A few of the Bethlehem men are named: the priest Vincent, who sailed from Rome with Jerome; Jerome''s young brother Paulinian; and Eusebius of Cremona. What is NOT attested is the rest, whom no source here tells one by one."),
   ("whose members no text of ours names.", "of whom our texts name only a few."),
   ("\"supplying names or individual stories for the Bethlehem men\"", "\"supplying names or stories for the Bethlehem men beyond the few that our texts name\"")],
  [("hal.source.jerome-apology-rufinus", "Book III secs. 22, 24 (Vincent, Paulinian, Eusebius; npnf203 lines 55430-55436, 55560-55566)"),
   ("hal.source.jerome-ep57", "sec. 2 (Eusebius of Cremona in the monastery; npnf206 line 13209)")], [])

E("hal.term.propositum",
  [("formation_confidence: Dominant Modern Reconstruction", "formation_confidence: Documented"),
   ("divergence_note: Real and well-attested generically across the wider late-antique ascetic literature, but not independently confirmed as directly attested in this specific community's own letters. Presented as plausible period vocabulary applicable by reasonable analogy, not as directly quoted from Jerome about these four named women.",
    "divergence_note: Jerome uses the word in the Latin of Ep. 22 for Eustochium's own way of life (secs. 3 and 29) and for Blaesilla's (sec. 15), and in Ep. 24 for Asella's. No text shows the women using it of themselves."),
   ("(the exhortation to a vowed ascetic life)", "secs. 3, 15, 29 (propositum in the Latin, jerome_epistulae-1-70-lat_hilberg-csel54-1910.txt lines 7454, 8312, 9521)"),
   ("- presenting this as a term directly quoted from Jerome about these specific four women", "- a claim that the women themselves are quoted using the word"),
   ("plain_meaning: The vow behind a chosen ascetic life - real period wording, not quoted for these four women.",
    "plain_meaning: The resolve behind a chosen ascetic life. Jerome used the word when he wrote to Eustochium about hers."),
   ("Jerome's letter to Eustochium exhorting her toward the ascetic life develops the same vowed-resolve idea at length, though it does not use this specific Latin term for her by name in what survives.",
    "Jerome uses this word to Eustochium herself. He does not want her resolve to make her proud, he writes, but watchful. He also speaks of enslaved women who may share it with her. No letter of hers survives to show how she used it."),
   ("Taking up this way of life meant a named commitment, on the wider evidence of the period. It was more than a private choice.",
    "Taking up this way of life meant a commitment with a name. It was more than a private choice."),
   ("The wider period had a real, named word for this vowed commitment - though it is not directly quoted for these four women specifically, so it is applied here by reasonable analogy, not direct attestation.",
    "There was a real, named word for this commitment, and Jerome used it of Eustochium, Blaesilla and Asella."),
   ("A vowed ascetic way of life. It is real period wording, but it is not quoted for these women.",
    "The ascetic life a person had chosen. Jerome used the word of Eustochium."),
   ("The vowed ascetic resolve, real period vocabulary whose application to these four women is not confirmed in their community's own letters.",
    "The ascetic resolve, a word Jerome used of Eustochium, Blaesilla and Asella; no text shows the women using it themselves."),
   ("\"claiming Jerome or these women used this exact word\"", "\"claiming these women are quoted using this exact word\"")],
  [], [])

E("hal.term.bibliotheca",
  [("A specific self-reference by Jerome to his own Bethlehem collection using this term was not independently pinned down in the old system's research pass, and has not been re-verified here.",
    "Jerome uses the word in Ep. 22 sec. 30 for the books he gathered at Rome with great care and toil, and could not leave behind when he went east. No use of it for a collection at Bethlehem has been found so far."),
   (", though his own use of this word for his collection is unconfirmed.", "; he used the word himself for the books he had gathered at Rome.")],
  [("hal.source.jerome-ep22", "sec. 30 (npnf206 line 6464; bybliotheca in the Latin, jerome_epistulae-1-70-lat_hilberg-csel54-1910.txt line 9623)")], [])

E("hal.term.nosocomium",
  [("Before this world''s scholar and his patrons built anything at Bethlehem, one woman of the same network had already, in Rome, gathered the sick in from the streets and cared for them under one roof - the first such foundation, in the telling this world kept.",
    "In Rome, one woman of this network gathered the sick in from the streets and cared for them under one roof. It was the first such foundation, in the telling this world kept. Jerome gives no year for it.")],
  [], [])

E("hal.story.translating-a-book",
  [("There congregations would stumble on a changed word and write angry letters, and the answers would be written too.",
    "In one African town a single changed word set a congregation in uproar. Augustine wrote to tell Jerome of it, and Jerome wrote back.")],
  [("hal.source.augustine-letters", "Ep. 71 sec. 5 (Oea; npnf101 lines 32545-32565)")], [])

E("hal.term.hebraica-veritas",
  [("the anger of congregations used to the old words", "the anger of a congregation used to the old words"),
   ("resisted by Augustine and by congregations.", "resisted by Augustine and by the congregation at Oea.")], [], [])

# W1c's random-sample findings, W1c-116 to 121
E("hal.force.jerome-arrival",
  [("Jerome came to Rome as secretary to Pope Damasus and his adviser on scripture.",
    "Jerome came to Rome with the bishops Paulinus and Epiphanius. There he helped Pope Damasus with his letters and with scripture.")], [], [])
E("hal.gravity.hebraica-veritas",
  [("- Hebrew study under Jewish teachers, paid for by Paula's patronage", "- Hebrew study under Jewish teachers, for which Jerome says he paid")],
  [("hal.source.jerome-ep84", "sec. 3 (npnf206 lines 19005-19010)")], [])
E("hal.term.exegesis-as-practiced-authority",
  [("at least one woman in his former household kept the standing his teaching had helped establish - clergy came to her own house with questions",
    "at least one woman of that circle, in a house of her own, kept the standing his teaching had helped establish - clergy brought her questions")], [], [])
E("hal.term.origenism",
  [("Uniquely in this world''s record, both sides survive in their own words:", "Both sides survive in their own words:")], [], [])
E("hal.term.praefatio",
  [("addressed to real critics, often naming them)", "addressed to real critics, whom the prefaces to the translations do not name)"),
   ("before it could be raised, sometimes the objector named.", "before it could be raised."),
   ("defended his method against named critics in a single self-justifying voice.", "defended his method against critics in a single self-justifying voice.")], [], [])
E("hal.term.scriptorium",
  [("this stays an inference from the work's own scale, not a documented fact. evidential:", "a copying room stays an inference. The copying itself does not. Jerome speaks of his secretaries and copyists, and thanks friends for supporting them.\n  evidential:")],
  [("hal.source.vulgate-prefaces", "preface to the books of Solomon (the secretaries and copyists; npnf206 lines 47122-47126)")], [])

S("hal.source.jerome-ep48", "hieronymian-ascetic-literary", "Jerome (c. 331/347-420 CE)",
  "Epistula 48, to Pammachius (393 or 394): Jerome defends his books against Jovinian, and in sec. 15 writes of how people at Rome received communion",
  "trans. W.H. Fremantle, NPNF2-06 (1893), vendored as cic/texts/npnf206_jerome-principal-works.xml, sec. 15 at file lines 9935-9998",
  "Jerome, Epistula 48, to Pammachius, trans. W.H. Fremantle, Nicene and Post-Nicene Fathers, 2nd series, vol. 6 (1893)", "npnf206")
S("hal.source.jerome-ep66", "hieronymian-ascetic-literary", "Jerome (c. 331/347-420 CE)",
  "Epistula 66, to Pammachius (397): on the death of Paulina; sec. 14 tells of the monastery and hospice that Jerome was building, and of the family property he had sold for it",
  "trans. W.H. Fremantle, NPNF2-06 (1893), vendored as cic/texts/npnf206_jerome-principal-works.xml, sec. 14 at file lines 15686-15700",
  "Jerome, Epistula 66, to Pammachius, trans. W.H. Fremantle, Nicene and Post-Nicene Fathers, 2nd series, vol. 6 (1893)", "npnf206")
