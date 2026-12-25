PD = "public-domain"
Z = "cic/texts/zwingli_selected-works_jackson1901.txt"
L2 = "cic/texts/calvin_letters-vol2_bonnet1858.txt"
OP = "cic/texts/calvin_opera-omnia-vol10-pars-prior-fra-lat_baum-cunitz-reuss1871.txt"
KD = "cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt"
EG = "cic/texts/zurich-council_actensammlung-zuercher-reformation-deu_egli1879.txt"
BC = "cic/texts/book-of-concord_symbolical-books-evangelical-lutheran-church_jacobs1911.txt"
MY = "cic/texts/zwingli_latin-works-correspondence-vol1_jackson1912.txt"


def src(sid, locus):
    return {"source_id": sid, "locus": locus, "license": PD}


def f(rid, claim, problem, typ, sev, file, lines, passage, support="", conflict="", wording="", conf="Documented", unc="", dep="", **kw):
    return dict(record_id=rid, original_claim=claim, problem=problem, defect_type=typ, severity=sev, source_file=file, source_lines=lines,
                source_passage=passage, supporting_evidence=support, conflicting_evidence=conflict, proposed_wording=wording or "See candidate.",
                confidence=conf, remaining_uncertainty=unc, dependencies=dep, **kw)


FINDINGS = [
    f("rzg.witness.defending-the-anabaptist-suppression", "our own council moved against the Anabaptist movement with civil force ... we will not tell you the suppression that followed was only ever argument",
      "The answer admits 'civil force' and never says what it was: death by drowning. Zwingli reports the decree himself, in the work this record cites, and the mandate is in the Library. A visitor who asks for a defence of force is not told that people could be killed for it.",
      "omission that changes meaning", "blocking", Z, "5567-5569",
      "the senate decreed that he should be drowned who rebaptized another.",
      EG + ":28360-28378, mandate of 7 March 1526: whoever baptizes again will be drowned 'on alle gnad' (without any mercy); it also says men, women and girls had been imprisoned. Same file 33680-33755: on 5 January 1527 the council sentenced Felix Manz to be bound and thrown into the water to die. rzg.contested.anabaptist-schism-legitimacy already quotes the decree.",
      "", unc="An earlier version of this entry said the passage on Felix Manz was not found; a looser search found it.", dep="Repeats: rzg.witness.triple-refusal ('turned to civil force'). The rzg facilitator brief and world_front record also say 'civil force' and do not name drowning."),
    f("rzg.story.servetus-at-geneva", "(no record) The burning of Michael Servetus at Geneva in 1553",
      "Known gap (rzg entry 90): an in-window execution for belief, at Geneva, with Calvin as instigator, is told by no voiced record. A visitor who asks about power used against dissenters hears only of Zurich.",
      "missing evidence that changes the meaning of related records", "blocking", L2, "1774-1780; 19400-19440; 19944-19950; 20300-20333",
      "I hope that sentence of death will at least be passed upon him ; but I desire that the severity of the punishment may be mitigated.",
      "cic/texts/rilliet_calvin-and-servetus_tweedie1846.txt:3622-3657 gives the Council's entry of 27 October 1553 (a context row, so it is not cited in the voiced record).",
      "The Council, not Calvin, passed the sentence, and Calvin asked for a less cruel death. The Swiss churches all condemned Servetus; Zurich's ministers were 'the most vehement of all'.",
      known_or_new="known", dep="A new story record is supplied as a candidate. Two independent witnesses stand behind it: Calvin's own letters and the Council register."),
    f("rzg.term.predestination-election", "two reforms that never had the chance to compare notes on how to say it",
      "They did, and they disagreed. In the Bolsec case of 1551-52 Geneva asked Zurich to back its teaching on election. Bullinger's answer disappointed Calvin, who wrote back that he was grieved there was not a better understanding between them, and called Zwingli's own book 'crammed with ... knotty paradoxes'. The 1549 agreement shows they could meet.",
      "factual error; hidden disagreement", "blocking", L2, "15605-15615",
      "I feel grieved beyond measure that there is not a better understanding between us. Indeed I was astounded, on finding from your letter, that the kind of teaching which I employ is displeasing to many good men",
      "Same file 15503-15508 (heading: 'Complaints of the conduct of the Ministers of Zurich in the affair of Bolsec') and 15632-15634.",
      "Both cities did teach election by God's free choice.", dep="The sentence 'The difference is not a disagreement between our two cities' in the same field falls with it."),
    f("rzg.demo.predestination-and-dread", "So the question isn't 'what do I find when I look inward' ... (the whole reply)",
      "The participant asks 'What if I'm not?' and gets no answer. This tradition's fullest teacher held that some are 'preordained ... to eternal damnation'. Leaving that out comforts by omission. rzg.gravity.sovereignty-of-god-predestination-election says the world states this 'openly'.",
      "omission that changes meaning; softened teaching", "major", "cic/texts/calvin_institutes-christian-religion-vol2_beveridge1845.txt", "24552-24560",
      "All are not created on equal terms, but some are preordained to eternal life, others to eternal damnation",
      "Institutes III.21.5.", "The Second Helvetic Confession, ch. X, does point the anxious to Christ, as the reply says.",
      unc="The candidate names the teaching, says it is Calvin's in that form, and keeps the pastoral answer. A participant in distress is the Facilitator's matter."),
    f("rzg.gravity.scripture-sole-authority-disputation-catechesis", "They enacted it in two different ways, and never borrowed each other's method.",
      "Geneva held public disputations too, before Calvin came: one in 1534, and a second from 30 May to 24 June 1535, at Rive, before the Council's deputies. The contrast 'Zurich by disputation, Geneva by catechism' is the build's, and it leaves out how Geneva's reform was argued.",
      "invented synthesis", "major", KD, "28370-28395",
      "Lesdites disputes furent commencées ledit dymenche [30 Mai] au grand auditoyre du convent de Rive publiquement, présens les députez du Conseil pour garder l'ordre",
      KD + ":28143-28146 (No. 254, the disputation of January 1534); " + L2.replace("vol2", "vol1") + ":2257 and 2302 (the disputation of Lausanne, 1536, with Farel, Viret and Calvin).",
      "Calvin's catechism did become the settled way of teaching at Geneva.",
      dep="The same contrast stands in rzg.witness.one-conviction-two-enactments and rzg.term.sola-scriptura, corrected with it. Needs the new source record rzg.source.kidd-documents-geneva-1534-1535 (candidate supplied)."),
    f("rzg.witness.one-conviction-two-enactments", "At Geneva, it was built up article by article and taught to everyone through the Catechism. ... enacted twice by two cities that did not need to share a method.",
      "The same invented contrast. Geneva's Council also heard its reform argued in public disputation, in 1534 and 1535.",
      "invented synthesis", "major", KD, "28370-28395", "publiquement, présens les députez du Conseil", dep="rzg.source.kidd-documents-geneva-1534-1535"),
    f("rzg.gravity.consistorial-church-discipline", "a body of pastors and lay elders holds our whole population's daily conduct answerable to what we profess. The civil magistrate does not.",
      "The lay elders were members of the city's councils, chosen by the magistrates: two from the Small Council, four from the Sixty and six from the Two Hundred. The Ordinances of 1541 say so. Setting the elders against the magistrate hides that the body was half the city's own government.",
      "missing evidence that changes the meaning", "major", OP, "1957-1976",
      "jl seroit bon den eslire deux du conseil estroict, quatre du conseil des soixante, et six dû conseil des deux cens",
      "Kept in the Ordinances of 1561 (same file, 7491-7493).",
      "The Consistory did claim the right to censure in its own name, and the quarrel with the Council was real.",
      dep="rzg.term.elder ('We trusted our elders because they came from among the people') is corrected with it. rzg.term.consistory is corrected too. rzg.force.1541-ecclesiastical-ordinances-consistory-founding needs the same sentence."),
    f("rzg.term.elder", "We trusted our elders because they came from among the people, not because they held ordained office.",
      "The elders came from the city's three councils, by the Small Council's nomination. The motive given ('we trusted ... because') has no source.",
      "unsupported motive; missing evidence", "major", OP, "1957-1976", "gens de bonne vie et honeste, sans reproche et hors de toutte suspection"),
    f("rzg.witness.why-the-children-too", "Ours was that a whole believing city, infants included from birth, was the covenant shape Scripture itself describes.",
      "Zwingli's argument in the cited work is not about a city. It is that God's one covenant with Abraham still stands, that infants were sealed with circumcision as members of God's people, and that the children of believers therefore belong and are baptized. The 'whole believing city' is a modern historian's reading put in the world's mouth.",
      "modern synthesis voiced as the tradition's argument", "major", Z, "8884-8888; 9009-9018; 9396-9412",
      "But since infants are of the people of God, they are not excluded because they cannot hear or understand. ... circumcision, the sign of the covenant, is given them.",
      "In the covenant section (lines 8800-9760) 'city' occurs only for a people or tribe punished as one body (9047, 9063) and for the heavenly Jerusalem (9391). The search was rerun allowing for line breaks and hyphens.", "Zurich's practice did in fact take in the whole city."),
    f("rzg.witness.not-a-death-he-sought", "a war neither city had chosen alone",
      "Geneva had no part in this war. And Myconius, the source cited, says what brought it on: supplies were cut off from the Forest Cantons, a plan the Zurichers accepted after having 'preferred a war'. He says Zwingli did not approve the blockade, though he did not strongly oppose it.",
      "unsupported exculpation; evidence omitted", "major", MY, "1534-1547",
      "The cause of war never met his approval, i.e., the cutting off of provisions [from the Forest Cantons] ... even though the Zurichers had preferred a war",
      "", "Myconius was Zwingli's close friend and defends him."),
    f("rzg.force.genevas-refugee-inflow-bernese-dependence", "It is the direct outside pressure that the weekly Consistory discipline was built to meet. Real civic disorder and loose morals arose in part from the steady flow of refugees.",
      "The Consistory was planned in the autumn of 1541. The refugees named came later: English exiles only under Mary I (1553-58). A cause cannot follow its effect. The charge that refugees brought loose morals has no source at all (`sources: []`), and it accuses a persecuted group.",
      "invented cause; unsupported accusation; anachronism", "blocking", OP, "1957-1976 (the elders' office, 1541)",
      "Leur office est de prendre garde sur la vie dun chascun",
      L2 + ":12479 and 14680 (refugees arriving in growing numbers about 1549-1551).", "",
      known_or_new="known", dep="The date conflict is rzg gap entry 90. The unsourced charge of loose morals is new."),
    f("rzg.witness.a-narrow-true-church", "Wittenberg's own claim that Christ's body sits in the bread: refused.",
      "Wittenberg denied that this was its claim. Its confession quotes the agreement of 1536 that the body is not 'included locally ... in the bread'. The sentence reports a Reformed charge as if it were the opponent's own words, and it contradicts the witt records.",
      "opponent misrepresented; contradiction between worlds", "major", BC, "31844-31853",
      "do not hold that the body and blood of Christ are included locally, i. e. with respect to space, in the bread",
      "rzg.gravity.spiritual-presence-rejection-of-corporeal-sacrificial-mediation ('Wittenberg's claim that Christ's body sits locally in the bread') carries the same sentence.",
      "Luther did insist that the body is truly in the bread and is received by the mouth; the disagreement was real."),
    f("rzg.gravity.spiritual-presence-rejection-of-corporeal-sacrificial-mediation", "We refuse Wittenberg's claim that Christ's body sits locally in the bread.",
      "As above: 'locally' is the very word Wittenberg rejected.", "opponent misrepresented", "major", BC, "31844-31853",
      "are included locally, i. e. with respect to space, in the bread"),
    f("rzg.limit.ordinary-daily-practice", "Walk you through an ordinary day among us? We cannot. What we hold in our own hand is confession, catechism, the texts of disputations, and confessional argument.",
      "Calvin's Ordinances of 1541, in the Library, set out Geneva's Sunday: a sermon at daybreak, another at the usual hour, the children's catechism at noon, and a sermon again at three, with weekday sermons besides. That is not how a day felt, but it is what a day held.",
      "false absence claim", "major", OP, "1784-1800; 1846-1850",
      "Le dymanche quil y ait sermon au poinct du jour a sainct pierre et sainct gervais ... A mydy quil y ait cathechisme",
      "Ordinances of 1561, same file 7401-7425, with weekday hours.", "An ordinance is a rule, not proof that people kept it.",
      dep="rzg.source.ecclesiastical-ordinances-1541 is marked 'unverified'; this locus was read directly."),
]

_KIDD = {"id": "rzg.source.kidd-documents-geneva-1534-1535", "world_id": "the-reformed-cities-zurich-and-geneva", "record_type": "source", "schema_version": 2,
         "status": "draft", "register": "etic", "canon_cells": [],
         "confidence": {"citation_specificity": "A", "verification_state": "verified-direct", "evidentiary_weight": "corroborating", "formation_confidence": "Documented", "divergence_note": None},
         "sources": [], "relations": [], "author": "B. J. Kidd (editor)",
         "work": "Documents Illustrative of the Continental Reformation, Nos. 254 and 260: the first and second disputations of Geneva, 1534 and 1535",
         "edition": "Oxford, 1911, vendored as " + KD + ", file lines 28143-28460",
         "citation": "B. J. Kidd (ed.), Documents Illustrative of the Continental Reformation (Oxford, 1911), Nos. 254 and 260",
         "kind": "vendored", "rights_status": PD, "attribution_status": "attributed", "discovery_channel": "overnight claim check, 2026-12-25", "external_ids": {}}

_SERV = ("Michael Servetus was a Spanish doctor who wrote against the church's teaching on the Trinity. He had written to Calvin for years. In February 1546 Calvin told his friend Farel that if Servetus came to Geneva, "
         "he would never let him leave alive, if his own word counted for anything.")

_STORY = {
    "id": "rzg.story.servetus-at-geneva", "world_id": "the-reformed-cities-zurich-and-geneva", "record_type": "story", "schema_version": 2, "status": "draft", "register": "emic",
    "canon_cells": ["F3-P"],
    "confidence": {"citation_specificity": "A", "verification_state": "verified-direct", "evidentiary_weight": "corroborating", "formation_confidence": "Documented",
                   "divergence_note": "Calvin's part is told from his own letters. The day and the manner of death are in the editor's note to letter CCCXXXI and in the Council register as Rilliet prints it (rilliet_calvin-and-servetus_tweedie1846.txt, file lines 3622-3657), which is a context row and is not cited in sources."},
    "sources": [src("rzg.source.calvin-letters-vol2", "to Farel, on Servetus's offer to come (" + L2 + ", lines 1774-1780); to Farel, 20 August 1553 (lines 19400-19440); to Sulzer, 8 September 1553 (lines 19904-19990); to Farel, 26 October 1553, with the editor's note (lines 20270-20335)")],
    "retrieval": {"tier": 1, "retrieve_when": ["What happened to Michael Servetus?", "Did Calvin have someone burned at the stake?", "Did your church kill people for their beliefs?", "How did Geneva treat heretics?"],
                  "prefer_instead": ["participant asks about the Anabaptists at Zurich"]},
    "claim_guards": ["must not say that Calvin passed the sentence; the city's Council did", "must not say that Calvin opposed the sentence of death; he asked only for a less cruel form of it"],
    "relations": [{"type": "associated-with", "target": "rzg.witness.defending-the-anabaptist-suppression"}],
    "narrative_tier": 1,
    "narrative_tier_justification": "Calvin's own letters, written while the case was open, tell his part. The Council's register gives the sentence of 27 October 1553.",
    "tellable_as": "In 1553 Geneva burned a man for his teaching on the Trinity. Calvin had him arrested and wanted him to die.",
    "text": _SERV + " In August 1553 Servetus came to Geneva. Calvin had him recognized and arrested. He did not hide it, he wrote; he thought it his duty to stop this man's teaching from spreading. "
            "He hoped for a sentence of death, and he wanted the punishment made less cruel. The Council asked the other Swiss churches. All of them condemned the teaching, and Calvin wrote that Zurich's ministers were the most vehement of all. "
            "The Council sentenced Servetus to be burned. Calvin and his colleagues asked for another way of death, and the Council would not change it. Servetus was burned at Champel on 27 October 1553.",
    "telling": _SERV + "\n\nIn August 1553 Servetus came to Geneva. Calvin had him recognized and arrested. He did not hide it, he wrote. He thought it his duty to stop this man's teaching from spreading. He hoped for a sentence of death, and he wanted the punishment made less cruel.\n\n"
               "The Council asked the other Swiss churches what they thought. All of them condemned the teaching. Calvin wrote that Zurich's ministers were the most vehement of all.\n\n"
               "The Council sentenced Servetus to be burned. Calvin and his colleagues asked for another way of death, and the Council would not change it. Servetus was burned at Champel, outside the city, on 27 October 1553.",
    "modern_contrast": "A modern reader may think the churches of the Reformation stood for freedom of belief. Here both our cities agreed that a Christian magistrate should punish a man for what he taught about God.",
    "absent_detail": "Servetus's own words at his trial and at his death are not given here. Calvin's letters give one side.",
    "use_note": {"means": "Geneva's Council burned Michael Servetus in 1553 for his teaching on the Trinity, after Calvin brought about his arrest and hoped for his death.",
                 "not_for": ["a claim that Calvin passed the sentence", "a claim that Calvin opposed the death sentence", "a claim that only Geneva approved of it"],
                 "years": {"from": 1546, "to": 1553}, "status": "provisional"}}

CANDIDATES = {
    "rzg.source.kidd-documents-geneva-1534-1535": {"new": _KIDD, "body": "Contents opened at Nos. 254 and 260.\n"},
    "rzg.story.servetus-at-geneva": {"new": _STORY, "body": ""},
    "rzg.witness.defending-the-anabaptist-suppression": {
        "add_relations": [{"type": "associated-with", "target": "rzg.story.servetus-at-geneva"}],
        "edits": [
            ("text", "We will not dodge it: our own council moved against the Anabaptist movement with civil force in the years after 1525, not only with our founder's own written argument.",
             "We will not dodge it. Zurich's council put men, women and girls in prison for being baptized again. In March 1526 it ordered that anyone who baptized a person a second time should be drowned, without mercy. Zwingli reported the decree in his own book against them. In January 1527 the council sentenced Felix Manz to be bound and drowned. And at Geneva in 1553 the Council burned Michael Servetus for his teaching on the Trinity. Calvin had brought about his arrest."),
            ("text", "And we will not tell you the suppression that followed was only ever argument, when it plainly was not.", "That was our reason. It was enforced with prison and sentences of death, and not only with argument."),
            ("positions", "Our own council moved to suppress the Anabaptist movement by civil force in the years after the 1525 baptisms at Manz's house -- not only by the argument our own founder's own written Refutation offers.",
             "Zurich's council put people in prison for being baptized again. In 1526 it said that anyone who baptized a person again must be drowned. Zwingli wrote of the decree in his own book."),
        ],
        "set": {"use_note": {
            "means": "Zurich imprisoned the Anabaptists and decreed drowning, Geneva burned Servetus, and we say why we refused the Anabaptists' church.",
            "not_for": ["a claim that Zurich answered the Anabaptists with argument alone", "a claim that the Anabaptists did not read Scripture",
                        "a claim about how many were put to death at Zurich", "a claim that Calvin passed the sentence on Servetus"],
            "years": {"from": 1525, "to": 1553}, "status": "provisional"}},
        "sources": [src("rzg.source.zwingli-selected-works", "the 1527 Refutation (" + Z + ", lines 5555-5569): the senate's decree of drowning; the mandate of 7 March 1526 and the sentence on Felix Manz of 5 January 1527 are in Egli's Actensammlung (" + EG + ", lines 28360-28378 and 33680-33755)"),
                    src("rzg.source.calvin-letters-vol2", "letters of August to October 1553 on Servetus (lines 19400-19440, 20270-20335)")]},
    "rzg.term.predestination-election": {
        "edits": [
            ("senses", "The difference is not a disagreement between our two cities - it is the same doctrine, held with the same seriousness, given two different registers by two reforms that never had the chance to compare notes on how to say it.",
             "Both cities held that God chooses freely. How to say the rest, they did not agree. When Jerome Bolsec attacked the teaching at Geneva in 1551, Geneva asked Zurich for support. Bullinger's answer grieved Calvin. He wrote back that it grieved him beyond measure that they did not understand each other better."),
        ],
        "sources": [src("rzg.source.calvin-letters-vol2", "letter CCXC, to Bullinger, January 1552 (lines 15503-15640)")]},
    "rzg.demo.predestination-and-dread": {
        "edits": [("exchange", "So the question isn't 'what do I find when I look inward,' it's",
                   "You ask, what if I'm not? We will not hide the hard part. Calvin taught that God has marked out some for eternal life and others for eternal death. He also said that we cannot find the certainty of it in ourselves. So the question isn't 'what do I find when I look inward,' it's")],
        "set": {"sources": []},
        "sources": [src("rzg.source.calvin-institutes-books2-3", "III.21.5 (cic/texts/calvin_institutes-christian-religion-vol2_beveridge1845.txt, lines 24552-24560); III.24.5 (lines 26905-26935), Christ the mirror"),
                    src("rzg.source.second-helvetic-confession", "ch. X, Christ the mirror of our election (lines 684-685)")]},
    "rzg.gravity.scripture-sole-authority-disputation-catechesis": {
        "edits": [
            ("description", "They enacted it in two different ways, and never borrowed each other's method. At Zurich, it was public Disputation.", "Both argued it in public first. At Zurich, it was public Disputation."),
            ("description", "At Geneva, it was sustained catechesis. Doctrine was built up book by book and taught to the whole population.",
             "Geneva held public disputations too, in 1534 and 1535, before Calvin came. After him, its settled way was teaching. Doctrine was built up book by book and taught to the whole population."),
        ],
        "sources": [src("rzg.source.kidd-documents-geneva-1534-1535", "Nos. 254 and 260 (file lines 28143-28146, 28370-28395)")]},
    "rzg.witness.one-conviction-two-enactments": {
        "edits": [
            ("text", "At Geneva, it was built up article by article and taught to everyone through the Catechism.",
             "Geneva argued its reform in public too, in 1535, before Calvin came. After that it was built up article by article and taught to everyone through the Catechism."),
            ("text", "We read them as one authority, enacted twice by two cities that did not need to share a method.", "We read them as one authority, held by two cities."),
            ("positions", "At Geneva, we build the same conviction up a different way: article by article,", "Geneva held its own public debate in 1535. Calvin came the next year. From then on we taught the same thing step by step: article by article,"),
        ],
        "sources": [src("rzg.source.kidd-documents-geneva-1534-1535", "No. 260 (file lines 28370-28395)")]},
    "rzg.gravity.consistorial-church-discipline": {
        "edits": [("description", "holds our whole population's daily conduct answerable to what we profess. The civil magistrate does not.",
                   "holds our whole population's daily conduct answerable to what we profess. The elders were not separate from the city's government. The Ordinances drew them from its three councils: two from the Small Council, four from the Sixty, and six from the Two Hundred. Still, the Consistory claimed the right to censure as its own.")],
        "sources": [src("rzg.source.ecclesiastical-ordinances-1541", "the third order, of elders (" + OP + ", lines 1945-1976)")]},
    "rzg.term.elder": {
        "edits": [("senses", "We trusted our elders because they came from among the people, not because they held ordained office. Lay elders and pastors shared the discipline.",
                   "At Geneva the elders came from the city's own councils. The Small Council named them after hearing the ministers. They were to be people of good life, without reproach, and one was to be found in every quarter of the city, so that an eye was kept on all. Lay elders and pastors shared the discipline.")],
        "sources": [src("rzg.source.ecclesiastical-ordinances-1541", "the third order, of elders (" + OP + ", lines 1945-1976)")]},
    "rzg.witness.why-the-children-too": {
        "edits": [
            ("text", "Ours was that a whole believing city, infants included from birth, was the covenant shape Scripture itself describes. We did not see it as a lesser church waiting on a later, personal choice.",
             "Zwingli answered from the covenant. God made one covenant with Abraham and his children, he said, and that covenant still stands. The infants of Israel were marked with circumcision, though they could not yet hear or understand. So the children of believers belong to God's people too, and they are baptized."),
            ("positions", "Ours was that a church coextensive with a whole believing city -- infants included, as its own members from birth -- was the true shape of covenant belonging Scripture itself describes, not a lesser or incomplete one waiting for a later, personal choice.",
             "Zwingli's answer was the covenant. There is one covenant, from Abraham to now. Children were in it then, marked by circumcision, and the children of believers are in it still."),
            ("use_note", "We baptized infants, holding a whole believing city, children included from birth, to be Scripture's covenant shape against the Anabaptist challenge.",
             "We baptized infants, because Zwingli held that believers' children stand in God's one covenant, as Abraham's children did."),
        ],
        "sources": [src("rzg.source.zwingli-selected-works", "the 1527 Refutation, on the covenant (" + Z + ", lines 8884-9030, 9396-9455)")]},
    "rzg.witness.not-a-death-he-sought": {
        "edits": [
            ("positions", "in a war neither city had chosen alone, and was killed that same afternoon.",
             "and was killed that same afternoon. The war came after supplies were cut off from the Catholic Forest Cantons. Myconius says Zwingli did not approve of that, though he did not strongly oppose it."),
        ],
        "sources": [src("rzg.source.zwingli-latin-works-vol1", "Myconius, Original Life of Zwingli, lines 1530-1547, on the cause of the war")]},
    "rzg.force.genevas-refugee-inflow-bernese-dependence": {
        "edits": [("description", "It is the direct outside pressure that the weekly Consistory discipline was built to meet. Real civic disorder and loose morals arose in part from the steady flow of refugees. They did not arise from Geneva's settled people alone.",
                   "The Consistory was older than the great wave of refugees. It was planned in 1541, and the English exiles came only in Mary's reign, after 1553.")],
        "sources": [src("rzg.source.ecclesiastical-ordinances-1541", "Calvin's draft of September and October 1541 (" + OP + ", from line 1362; the elders at 1945-1976)")]},
    "rzg.witness.a-narrow-true-church": {
        "edits": [
            ("text", "Wittenberg's own claim that Christ's body sits in the bread: refused.",
             "Wittenberg's teaching that Christ's body is truly in the bread, and is taken with the mouth: refused. Wittenberg's churches denied that they shut his body up in the bread as in a place. We were not persuaded."),
            ("positions", "We refused Wittenberg's own claim that Christ's body sits locally in the bread.", "We refused what Wittenberg taught. It said that the body of Christ is truly in the bread. It said that the mouth takes it."),
        ]},
    "rzg.gravity.spiritual-presence-rejection-of-corporeal-sacrificial-mediation": {
        "edits": [("description", "We refuse Wittenberg's claim that Christ's body sits locally in the bread.",
                   "We refuse Wittenberg's teaching that Christ's body is truly in the bread and is taken with the mouth. Wittenberg denied that this meant a body shut up in a place.")]},
    "rzg.limit.ordinary-daily-practice": {
        "edits": [
            ("statement", "Walk you through an ordinary day among us? We cannot. What we hold in our own hand is confession, catechism, the texts of disputations, and confessional argument. It is the richest part of what we hold.",
             "Walk you through an ordinary day among us? Only in outline. Geneva's church order set the hours of a Sunday. There was a sermon at daybreak, and another at the usual hour. At noon the small children were taught the catechism. At three there was a sermon again. There were sermons on working days too. That was the rule. Whether everyone kept it is another question."),
            ("statement", "we do not hold in our own words. How a Sunday service felt to sit through,", "we do not hold in their own words. How that Sunday felt to sit through,"),
            ("why_sources_cannot_answer", "Doc_09_Story_Inventory.md SS7 item 1 states this directly:",
             "The Ecclesiastical Ordinances of 1541 set the hours of preaching and catechism at Geneva (Opera X.1, file lines 1784-1800 and 1846-1850), and this record now gives them. They are a rule, not a report. Doc_09_Story_Inventory.md SS7 item 1 states the remaining limit:"),
            ("use_note", "We hold confession, catechism, the texts of disputations and doctrinal argument, not any account of how an ordinary citizen lived or felt a day, a service or a summons.",
             "Geneva's church order gives the set hours of a Sunday, but we give no ordinary citizen's account of a day, a service or a summons."),
        ],
        "sources": [src("rzg.source.ecclesiastical-ordinances-1541", "number, place and time of the sermons (" + OP + ", lines 1784-1800, 1846-1850)")]},
}


def ok(item, claims, file, lines, note):
    return dict(item=item, claims_checked=claims, source_file=file, source_lines=lines, note=note)


CORRECT = [
    ok("rzg.contested.anabaptist-schism-legitimacy", "Zwingli's Refutation records the senate's decree of drowning", Z, "5567-5569", "Quoted exactly. This contested record is franker than the spoken witness beside it."),
    ok("rzg.story.myconius-account-of-zwinglis-death", "early departure on 11 October 1531, death that afternoon, warnings beforehand", MY, "1551-1565", "Heading and opening checked and faithful; the later details were not reopened."),
    ok("rzg.gravity.sovereignty-of-god-predestination-election", "'Its fullest form is double predestination. ... We say so openly.'", "cic/texts/calvin_institutes-christian-religion-vol2_beveridge1845.txt", "24552-24560", "Agrees with Institutes III.21.5; the demonstration does not follow it."),
    ok("rzg.story.berthelier-and-the-supper", "told as Calvin told it, with its limits named", L2, "19719-19801", "Read against the record's own notes; status examined."),
]
