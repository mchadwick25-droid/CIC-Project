PD = "public-domain"
A1 = "cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml"
J = "cic/texts/npnf206_jerome-principal-works.xml"


def src(sid, locus):
    return {"source_id": sid, "locus": locus, "license": PD}


def f(rid, claim, problem, typ, sev, file, lines, passage, support="", conflict="", wording="See candidate.", conf="Documented", unc="", dep="", **kw):
    return dict(record_id=rid, original_claim=claim, problem=problem, defect_type=typ, severity=sev, source_file=file, source_lines=lines, source_passage=passage,
                supporting_evidence=support, conflicting_evidence=conflict, proposed_wording=wording, confidence=conf, remaining_uncertainty=unc, dependencies=dep, **kw)


FINDINGS = [
    f("pahc.witness.what-we-said-of-the-jews", "(no record) What these churches said about the Jews",
      "No spoken record of this world tells what its writers said about the Jews, though four of its own registered sources say a great deal: Barnabas, Ignatius, Justin's Dialogue and the Martyrdom of Polycarp. A visitor who asks gets nothing. The silence hides the harshest part of the tradition's writing.",
      "missing evidence on a sensitive subject (Jews)", "blocking", A1, "12096-12123; 18030-18035; 18273-18290; 22987-23000; 6037-6041",
      "circumcision ... was given for a sign ... that you alone may suffer that which you now justly suffer ... Accordingly, these things have happened to you in fairness and justice, for you have slain the Just One",
      "Search: the words Jew, Jews, Jewish and synagogue occur in four pahc records, three of them source records.",
      "Justin also calls the Jews brothers, says Christians pray for them, and holds that a Jewish believer who keeps the Law will be saved (lines 19894-19931).",
      dep="A new doctrinal_witness is supplied as a candidate. Mark's ruling of 2026-12-16 on verdicts is followed: it reports and does not judge."),
    f("pahc.story.martyrdom-of-polycarp", "we hold no outside account to check it against",
      "The telling leaves out, without saying so, that the letter accuses the Jews of Smyrna three times: helping to gather the wood, urging that the body be withheld, and stirring up strife. A visitor who opens the letter will find it. The limit should be stated in absent_detail.",
      "undisclosed omission on a sensitive subject (Jews)", "major", A1, "4079-4082; 4195-4197; 4217-4219",
      "the multitudes immediately gathering together wood and fagots out of the shops and baths; the Jews especially, according to custom, eagerly assisting them in it",
      "", "It is one hostile community's charge, in a stylized martyr story. By the two-witness rule it should not be told as fact."),
    f("hal.dw.what-jerome-said-of-the-jews", "(no record) What Jerome said about the Jews, beside his Jewish teachers",
      "The records speak of Jerome's Jewish teachers with warmth, and never say that in the very letter where he names one he also wrote that he loathed the race. hal.story.translating-a-book uses that passage for 'sometimes come by night, at great cost'.",
      "selective evidence on a sensitive subject (Jews)", "blocking", J, "19006-19021",
      "If it is expedient to hate any men and to loath any race, I have a strange dislike to those of the circumcision. For up to the present day they persecute our Lord Jesus Christ in the synagogues of Satan. Yet can anyone find fault with me for having had a Jew as a teacher?",
      "Same file 8011-8019 (Letter XXXIX): the Jews 'are being made ready for the advent of antichrist'.",
      "He wrote this to answer critics who blamed him for learning from a Jew, so some of it is self-defence. He praised his teachers' learning elsewhere.",
      dep="Needs the new source record hal.source.jerome-ep84 (candidate supplied). hal.story.translating-a-book should point to it."),
    f("rzg.term.sola-scriptura", "Neither city borrowed the other's own method. Both arrived, independently, at the same governing principle.",
      "The same invented contrast as in rzg.gravity.scripture-sole-authority-disputation-catechesis. Geneva held public disputations on Scripture in 1534 and 1535.", "invented synthesis", "major",
      "cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt", "28370-28395", "le regime de l'Église dépendre de la seulle parole de Dieu",
      dep="rzg.source.kidd-documents-geneva-1534-1535"),
    f("rzg.term.consistory", "Our sources do not show real cases, or what a summons before it involved.",
      "Contradicted by this world's own story of Philibert Berthelier. The term also sets the elders against 'the magistrate' without saying that the elders were council members.",
      "contradiction between records; missing evidence", "major", "cic/texts/calvin_opera-omnia-vol10-pars-prior-fra-lat_baum-cunitz-reuss1871.txt", "1957-1976",
      "jl seroit bon den eslire deux du conseil estroict", "records/rzg/story/rzg.story.berthelier-and-the-supper.md; records/rzg/honest_limit/rzg.limit.consistory-case-narrative.md.",
      "It is one case, told by one party."),
    f("pahc.force.state-pressure", "But it came near enough that a member built some real part of their emotional life around it.",
      "No source says what ordinary members felt. The sentence states an inner life as fact, in a field headed 'the community's own experience', with no hedge.",
      "invented inner life", "major", "", "", "", "pahc.limit.ordinary-majority says that ordinary members left no words.", "Pliny's letter shows the danger itself.",
      wording="Remove the sentence and say what is not told.", status="candidate_prepared"),
    f("witt.force.reformed-rival-by-absence", "neither Zwingli nor Marburg appears in any of them ... this library does not hold a copy",
      "Out of date. The Marburg Articles and the reports of the meeting are in the Library (Weimar edition 30/3), as witt.source.marburg-articles, witt.limit.record-thinnest and OG-103 say. 'Sacramentarians ... exactly once' also contradicts record-thinnest, which says the word is in more than one of Luther's letters. The record is analytic, so the voice does not speak it.",
      "false statement about the Library; contradiction between records", "major", "cic/texts/luther_werke-kritische-gesamtausgabe-bd-30-abt-3-deu-lat_weimar1910.txt", "7649; 11161", "",
      "records/witt/honest_limit/witt.limit.record-thinnest.md; records/rzg/honest_limit/rzg.limit.marburg-bolsec-perrinist-narrative.md gives the file lines.", "",
      wording="Rewrite the record on the Articles and reports. No candidate is offered, because the whole record rests on the absence.", status="unresolved", known_or_new="known"),
]


def dw(rid, world, conf, note, sources, when, text, positions, tensions, means, not_for, years, cells):
    return {"id": rid, "world_id": world, "record_type": "doctrinal_witness", "schema_version": 2, "status": "draft", "register": "emic", "canon_cells": cells,
            "confidence": {"citation_specificity": "A", "verification_state": "verified-direct", "evidentiary_weight": "load-bearing", "formation_confidence": conf, "divergence_note": note},
            "sources": sources, "retrieval": {"tier": 2, "retrieve_when": when}, "text": text, "positions": positions, "tensions": tensions, "relations": [],
            "use_note": {"means": means, "not_for": not_for, "years": years, "status": "provisional"}}


_P = dw("pahc.witness.what-we-said-of-the-jews", "post-apostolic-house-church", "Documented",
        "Each saying belongs to its own writer. No source shows how widely any of them was held in the households.",
        [src("pahc.source.barnabas", "ch. 4 (anf01 lines 12096-12123)"), src("pahc.source.ignatius-letters", "Magnesians 8 and 10, shorter version (anf01 lines 5926-5932, 6036-6042)"),
         src("pahc.source.justin-dialogue", "chs. 11, 16, 47 and 96 (anf01 lines 18030-18035, 18273-18291, 19894-19931, 22987-23000)"),
         src("pahc.source.martyrdom-polycarp", "chs. 13, 17 and 18 (anf01 lines 4079-4082, 4195-4197, 4217-4219)")],
        ["What did you think of the Jews?", "Were the early Christians against the Jews?", "Did you see yourselves as the new Israel?", "Could a Jew believe in Jesus and still keep the Law?"],
        "Our writers read the scriptures of the Jews and claimed them as our own. The Epistle of Barnabas, a writing from outside our churches, told its readers not to say that the covenant is both theirs and ours. "
        "The Jews had lost it, it said. Ignatius wrote that it is absurd to profess Jesus Christ and to live as a Jew. Justin told a Jew named Trypho that we were the true spiritual Israel. He said harder things. "
        "Rome had laid Judea waste and shut the Jews out of Jerusalem. Justin said they suffered this justly, because they had killed the Just One. He charged them with cursing us in their synagogues. "
        "He also said to them, you are our brothers, and he said that we prayed for them. He thought a Jew who believed in Christ and still kept the Law would be saved. Some of us, he admitted, would not even share a table or a roof with such a person. "
        "The letter about Polycarp's death says the Jews of Smyrna helped to gather the wood. That is one church's word against its neighbors. We cannot give you their side of it.",
        ["Barnabas said the covenant was ours alone. Justin said that we were the true Israel", "Justin said the Jews' defeat and exile from Jerusalem were just. He also said that Christians prayed for them",
         "Justin accepted Jewish believers who kept the Law, as long as they did not press it on others. He knew Christians who did not accept them"],
        ["the same writer calls the Jews brothers and says that their ruin is deserved", "Trypho speaks in Justin's book, but Justin wrote his lines. No Jew of these cities speaks for himself here"],
        "Several of this world's writers claimed Israel's covenant for Christians, and Justin called the Jews' sufferings just while saying Christians prayed for them.",
        ["a claim that every household held what Justin or Barnabas wrote", "a claim that the Jews of Smyrna did what the letter says", "a verdict from the voice on what these writers said"], {"from": 100, "to": 165}, ["F6-I"])

_H = dw("hal.dw.what-jerome-said-of-the-jews", "hieronymian-ascetic-literary", "Documented",
        "Both statements are Jerome's own. No other member of the circle is cited on this.",
        [src("hal.source.jerome-ep84", "sec. 3 (npnf206 lines 19005-19022)"), src("hal.source.jerome-ep39", "sec. 4 (npnf206 lines 8011-8019)")],
        ["What did Jerome think of the Jews?", "Did Jerome learn Hebrew from Jews?", "Was Jerome against the Jews?"],
        "Jerome learned from Jews, and he said so openly. At Bethlehem a man named Baraninas taught him Hebrew by night, because he was afraid of what other Jews would say. It cost Jerome much trouble and money. "
        "His critics blamed him for it. He answered them in a letter, and in that same letter he wrote with contempt. If it is right to hate any people, he said, he had a strange dislike for the circumcised. He wrote of their synagogues as synagogues of Satan. "
        "Then he asked who could find fault with him for having had a Jew as his teacher. To Paula, in her grief, he wrote that the Jews did right to weep, since they did not believe in the Lord's resurrection. "
        "He owed them his Hebrew, and he wrote of them this way. What his teachers thought of him, we cannot tell you.",
        ["Jerome openly defended learning Hebrew from Jewish teachers", "in the same letter he wrote of the Jews as a people with contempt"],
        ["he needed Jewish learning for his life's work and despised the people who gave it", "some of this was written to answer critics, and we cannot measure how much of it was for show"],
        "Jerome learned Hebrew from Jewish teachers and defended it, and in the same letter he wrote of the Jews with contempt.",
        ["a claim that the women of the circle shared or rejected these words", "a claim about what his Jewish teachers thought", "a verdict from the voice on what Jerome wrote"], {"from": 384, "to": 400}, ["F6-I"])

_E84 = {"id": "hal.source.jerome-ep84", "world_id": "hieronymian-ascetic-literary", "record_type": "source", "schema_version": 2, "status": "draft", "register": "emic", "canon_cells": [],
        "confidence": {"citation_specificity": "A", "verification_state": "verified-direct", "evidentiary_weight": "corroborating", "formation_confidence": "Documented", "divergence_note": None},
        "sources": [], "author": "Jerome (c. 331/347-420 CE)", "work": "Epistula 84, to Pammachius and Oceanus (c. 400): his defence on Origen, with an account of his teachers",
        "edition": "trans. W.H. Fremantle, NPNF2-06 (1893), vendored as " + J + ", file lines 18919-19450",
        "citation": "Jerome, Epistula 84, to Pammachius and Oceanus, trans. W.H. Fremantle, Nicene and Post-Nicene Fathers, 2nd series, vol. 6 (1893)",
        "kind": "vendored", "rights_status": PD, "attribution_status": "attributed", "discovery_channel": "overnight claim check, 2026-12-25", "external_ids": {"ccel_volume": "npnf206"}}

CANDIDATES = {
    "rzg.term.sola-scriptura": {
        "edits": [("senses", "At Zurich, it took the shape of public disputation. At Geneva, it took the shape of sustained, systematic instruction - doctrine built book upon book, catechism taught to the whole population. Neither city borrowed the other's own method. Both arrived, independently, at the same governing principle.",
                   "At Zurich, it took the shape of public disputation. Geneva held public disputations too, in 1534 and 1535, before Calvin came. After him it took the shape of sustained, systematic instruction - doctrine built book upon book, catechism taught to the whole population.")],
        "sources": [src("rzg.source.kidd-documents-geneva-1534-1535", "Nos. 254 and 260 (file lines 28143-28146, 28370-28395)")]},
    "rzg.term.consistory": {
        "edits": [
            ("senses", "seniors selected from our own people to unite with the pastors in pronouncing censures and exercising discipline.",
             "seniors who joined the pastors in pronouncing censures and exercising discipline. The elders were drawn from the city's three councils, so the Consistory was never wholly apart from the city's government."),
            ("senses", "Our sources do not show real cases, or what a summons before it involved. They cannot support a vivid, specific picture of that daily work.",
             "We can tell you one case, Philibert Berthelier's, as Calvin told it. It reached the Council, and it does not show what an ordinary summons was like."),
        ],
        "sources": [src("rzg.source.ecclesiastical-ordinances-1541", "the third order, of elders (cic/texts/calvin_opera-omnia-vol10-pars-prior-fra-lat_baum-cunitz-reuss1871.txt, lines 1945-1976)")]},
    "pahc.force.state-pressure": {
        "edits": [("description", "But it came near enough that a member built some real part of their emotional life around it.", "What living under that danger did to an ordinary member, no text of ours says.")]},
    "hal.source.jerome-ep84": {"new": _E84, "body": "Contents opened at section 3 (file lines 18990-19070).\n"},
    "pahc.witness.what-we-said-of-the-jews": {"new": _P},
    "hal.dw.what-jerome-said-of-the-jews": {"new": _H},
    "pahc.story.martyrdom-of-polycarp": {
        "edits": [("absent_detail", "We hold no independent, contemporaneous outside account", "The letter also blames the Jews of Smyrna, saying they helped to gather the wood and stirred up the crowd. This telling leaves that out, because it is one church's charge against its neighbors and nothing else supports it. We hold no independent, contemporaneous outside account")]},
}

CORRECT = [
    dict(item="witt.demo.what-he-wrote-in-1525", claims_checked="rebels killed without mercy; mercy for captives and those who surrendered; the slain rebel lost in body and soul; the lords' oppression", source_file="cic/texts/luther_works-v4-selected_various1931.txt", source_lines="10672-10676; 12160-12163; 13455-13462", note="Faithful. It names both the harsh lines and Luther's own answer to his critics."),
    dict(item="rzg.limit.dentiere-and-womens-voice", claims_checked="women may not preach in public assemblies, yet may write and admonish one another; copies seized and the printer imprisoned", source_file="cic/texts/herminjard_correspondance-des-reformateurs-t5-1538-1539-fra-lat_1878.txt", source_lines="14986-14996; 15060-15070; 15305-15306", note="Faithful to Herminjard's shortened text."),
    dict(item="rzg.limit.what-scripture-asked-of-a-modern-reader", claims_checked="Calvin on Shechem: the brothers' slaughter 'far more atrocious and wicked'", source_file="cic/texts/calvin_commentaries-genesis-vol2_king1847.txt", source_lines="17646-17662", note="Faithful."),
    dict(item="ijc.dw.collections-discipline", claims_checked="the rich who ransom no captive, comfort no stranger and relieve no exile are 'needier than all the needy'", source_file="cic/texts/npnf212_leo-great-gregory-great.xml", source_lines="13750-13759", note="That line is faithful. The passages on the yearly collection day were not reopened."),
    dict(item="ijc.dw.marriage-ranked", claims_checked="Letter LXIII.40: virginity high and steep, widowhood rocky and rough, marriage smooth and even, reaching the camp of the saints by a longer circuit", source_file="cic/texts/npnf210_ambrose-select-works-letters.xml", source_lines="45072-45078", note="Faithful."),
    dict(item="ijc.story.eutropius-at-the-altar", claims_checked="Eutropius left the church, was taken, exiled, tried and beheaded; the soldiers held off by the emperor", source_file="cic/texts/npnf109_chrysostom-priesthood-ascetic-homilies-statutes.xml", source_lines="17532-17577", note="Faithful to the volume's introduction, which is the source for his end."),
    dict(item="hal.dw.empire", claims_checked="the church grew by persecution, then under Christian emperors grew in wealth and lost virtue", source_file=J, source_lines="31129-31134", note="Faithful (Life of Malchus, prologue)."),
]
