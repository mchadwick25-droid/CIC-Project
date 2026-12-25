PD = "public-domain"
J = "cic/texts/npnf206_jerome-principal-works.xml"
T = "cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml"


def src(sid, locus):
    return {"source_id": sid, "locus": locus, "license": PD}


def f(rid, claim, problem, typ, sev, file, lines, passage, support="", conflict="", wording="", conf="Documented", unc="", dep="", **kw):
    return dict(record_id=rid, original_claim=claim, problem=problem, defect_type=typ, severity=sev, source_file=file, source_lines=lines,
                source_passage=passage, supporting_evidence=support, conflicting_evidence=conflict, proposed_wording=wording or "See candidate.",
                confidence=conf, remaining_uncertainty=unc, dependencies=dep, **kw)


FINDINGS = [
    f("hal.demo.suffering", "Those answers did real work, and they also failed to stop our weeping. We never called the weeping faithlessness.",
      "False. Jerome told Paula at her daughter's death that her tears were 'unbelieving'. The same error was corrected in hal.dw.suffering and hal.dw.doubt in October 2026; this demonstration, spoken to a person in grief, was missed and now contradicts them.",
      "contradicts the source; contradiction between records", "blocking", J, "8126-8129",
      "Yours are detestable tears, sacrilegious tears, unbelieving tears; for they know no limits, and bring you to the verge of death.",
      "records/hal/doctrinal_witness/hal.dw.suffering.md positions: 'grief without limit was rebuked as unbelief'.",
      "Same letter, 8058-8059: 'I pardon you the tears of a mother, but I ask you to restrain your grief.'",
      "We allowed weeping. But Jerome told one grieving mother that tears without limit were unbelieving tears. That was hard, and we do not hide it."),
    f("hal.dw.marriage-ending", "Our answer was Fabiola rather than a ruling: divorced, she belonged here.",
      "There was a ruling. A priest, Amandus, asked Jerome whether a woman who had left a vicious husband and remarried while he lived could take communion without penance. Jerome answered no: she must do penance and stop living as wife to the second man. The record gives the warmer story and denies the harder rule.",
      "false absence claim; softened teaching", "blocking", J, "13023-13026; 13051-13056",
      "if your sister ... wishes to receive the body of Christ and not to be accounted an adulteress, let her do penance; so far at least as from the time she begins to repent to have no farther intercourse with that second husband",
      "The headnote, 12886-12897, gives the question and calls the answer 'an emphatic negative'.",
      "Fabiola was received back only after her second husband's death (Ep. 77), which agrees with the ruling.",
      dep="Needs the new source record hal.source.jerome-ep55 (candidate supplied). hal.demo.marriage-ending is corrected with it."),
    f("hal.demo.marriage-ending", "We did not answer your second question with a ruling; we answered it with Fabiola",
      "The same denial, given to a participant who may be asking about their own life. Jerome's Letter LV is a ruling on exactly this question.",
      "false absence claim; softened teaching", "blocking", J, "13023-13026; 13051-13056",
      "A husband may be an adulterer or a sodomite, he may be stained with every crime and may have been left by his wife because of his sins; yet he is still her husband and, so long as he lives, she may not marry another.",
      dep="hal.source.jerome-ep55"),
    f("hal.demo.someone-like-me", "Nothing we kept speaks of a test at the door. ... the hostel and the hospital were for strangers and the sick, whoever they were.",
      "Jerome states the test in his Apology against Rufinus: everyone is welcomed at the monastery except heretics.",
      "false absence claim", "blocking", T, "55229-55236",
      "we welcome all who come to us with the smile of human friendliness. ... The only persons we do not welcome are heretics",
      "The Apology is already a source of this world.", "In the same sentence Jerome says their duty is to wash the feet of those who come, 'not to discuss their merits'. The candidate gives both.",
      unc="Jerome speaks of the monastery's hospitality. No passage read states a rule for Fabiola's hospital in Rome."),
    f("hal.demo.hell", "We did not draw up lists of the lost. The one certainty we allowed ourselves about any particular soul was hope.",
      "Jerome did pronounce on a particular soul outside the church. When Praetextatus, a leading pagan senator, died, he wrote to Marcella that he was in torment. The participant asks about 'people outside your community', so this is the passage that answers.",
      "contradicts the source", "blocking", J, "7041-7052",
      "Now he is desolate and naked, a prisoner in the foulest darkness, and not, as his unhappy wife falsely asserts, set in the royal abode of the milky way.",
      "Letter XXIII is within hal.source.jerome-marcella-letters.",
      "It is one letter, written days after the death, in praise of Lea by contrast. It is not a general doctrine about outsiders.",
      dep="hal.dw.hell carries the same claim in a milder form and is corrected with it."),
    f("hal.dw.hell", "We did not claim to know who, in the end, finds that way. ... no census of the lost",
      "Contradicted by the same letter about Praetextatus.", "contradicts the source", "major", J, "7041-7052",
      "Now he is desolate and naked, a prisoner in the foulest darkness", "", "", ""),
    f("hal.dw.practices", "No scheme for the end of the world is in our pages. ... We did not calculate the end.",
      "Jerome set no date, but he did read his own time as the coming of the end. In 409 he wrote that the power holding Antichrist back was being removed and that Antichrist was near. The volume's note says he took that power to be the Roman empire.",
      "misleading absence claim", "major", J, "24472-24478",
      "He that letteth is taken out of the way, and yet we do not realize that Antichrist is near. Yes, Antichrist is near",
      "Letter CXXIII 16-17; the editor's note at 24472-24475 points to his commentaries on Jeremiah and Daniel and to Letter CXXI.",
      "The record's other sentences on the fall of Rome are sound.", dep="Needs the new source record hal.source.jerome-ep123 (candidate supplied)."),
    f("hal.story.attack-416", "Our community never said who struck the blow or how many died. ... The women's own report is gone, and the pope's account is all we have.",
      "The pope's account is not all. Augustine, writing soon after, passes on a report: followers of Pelagius had beaten the monks and nuns, killed Jerome's deacon, and burned the houses, while Jerome escaped into a fortress. The story also states the Pelagian link as fact while citing only letters that do not name it.",
      "evidence missing that changes the meaning; unsupported attribution", "major", "cic/texts/npnf105_augustine-anti-pelagian-writings.xml", "10570-10592",
      "They are said to have most cruelly beaten and maltreated the servants and handmaidens of the Lord who lived under the care of the holy presbyter Jerome, slain his deacon, and burnt his monastic houses",
      "On the Proceedings of Pelagius, ch. 66 (35).",
      "Augustine marks it as report ('are said to have') and he was Pelagius's opponent, far away in Africa.",
      unc="Whether the attackers were in fact followers of Pelagius rests on this one hostile report.",
      dep="Needs the new source record hal.source.augustine-proceedings-of-pelagius (candidate supplied). hal.limit.martyrdom ('even their names were not kept') is corrected with it."),
    f("hal.limit.martyrdom", "Our own dead fell in the attack on our monasteries by fellow Christians, and even their names were not kept.",
      "True that no name is kept, but one of the dead is identified: Augustine reports that Jerome's deacon was killed.", "evidence omitted", "minor",
      "cic/texts/npnf105_augustine-anti-pelagian-writings.xml", "10590-10592", "slain his deacon", dep="hal.source.augustine-proceedings-of-pelagius"),
    f("hal.story.day-at-monastery", "The schedule itself: which hours ... no text of ours gives it ... no hours, psalms, or liturgical schedule are attested",
      "False. The section this story cites lists the hours. The claim guard tells the voice never to give them.",
      "false absence claim", "blocking", J, "21709-21715",
      "At dawn, at the third, sixth, and ninth hours, at evening, and at midnight they recited the psalter each in turn. No sister was allowed to be ignorant of the psalms",
      "Same passage: on the Lord's day each company went to the church behind its own mother superior.",
      "It is Jerome's memorial of Paula, so it shows her rule as he praised it. Nothing gives the men's hours.",
      dep="Also stale: claim_guards of hal.term.monasterium; thin_topics and caution 7 of hal.core.hieronymian; hal.facilitator_brief lines 90 and 309-313.",
      known_or_new="known"),
    f("hal.limit.f5-enslaved", "Our writings say almost nothing. ... our writings mention them only in passing. None of them speaks, and none is named.",
      "Jerome gives Eustochium direct instruction on enslaved women who share her vow, in the letter this world treats as its formation text. The record's claim that nothing says what a mistress's conversion meant for those she owned is wrong. 'None is named' is also wrong: Hylas, once a slave of Melania, is named in Letter III.",
      "false absence claim on slavery", "major", J, "6414-6425",
      "If any of your handmaids share your vocation, do not lift up yourself against them or pride yourself because you are their mistress. ... But if a girl pretends to have a vocation simply because she desires to escape from service, read aloud to her the words of the apostle",
      "Same file 3837 and note (Hylas, a freedman of Melania); 21719-21723 (a noblewoman at Bethlehem might not keep her own maid).",
      "No enslaved person speaks in these texts; that part of the limit is right."),
    f("hal.dw.inner-life", "on forgiving someone who is not sorry, we have to show our scars. Our own great teacher never managed it.",
      "Too absolute. Jerome and Rufinus were reconciled once, and in 399, after the offending preface, Jerome wrote to him that he had harboured no rancour since and would not injure a friend. The peace failed soon after.",
      "overstatement about a named person", "major", J, "18435-18464",
      "since our reconciliation I have harboured no rancour in my breast to injure anyone ... when I am reconciled to anyone I become his sincere friend",
      "The headnote, 18417-18422, says Pammachius kept the letter back.",
      "Jerome is speaking of himself. His later writing against Rufinus, after Rufinus's death included, is as bitter as the record says.",
      dep="Needs the new source record hal.source.jerome-ep81 (candidate supplied)."),
    f("hal.demo.woman-authority", "In the offices we can show you - teacher, presbyter, bishop - we cannot show you a woman ... The one account we have says ... Marcella",
      "The answer leaves out Paula and Eustochium, who governed the women's houses at Bethlehem for some three decades, and says no woman can be shown as teacher. Jerome says Paula knew 'how to rear, to preserve, and to instruct virgins', and describes her rule in detail. This world's own gravity record calls the women 'founders and governors'.",
      "omission that changes meaning; contradiction between records", "major", J, "20747-20750; 21691-21734; 21750-21756",
      "Long experience has shewn Paula how to rear, to preserve, and to instruct virgins",
      "hal.gravity.patronage-authority; hal.figure.eustochium.", "Neither woman held a clerical office, and Jerome is the only teller."),
    f("hal.demo.believe", "what they could not yet believe, we helped them live toward",
      "Neither story is about someone who could not believe. Jerome's dream is about loving Cicero; Fabiola's is about remarriage and penance. The closing promise is the build's, told to a person who says they cannot believe.",
      "invented synthesis", "major", J, "", "",
      "records/hal/story/hal.story.ciceronian-dream.md and hal.dw.marriage-ending give the two stories without any such claim.", "",
      "Neither of them was a person who could not believe. They are the nearest we have.", unc="", status="candidate_prepared"),
]


def ep(sid, num, to, date, lines, what):
    return {"id": sid, "world_id": "hieronymian-ascetic-literary", "record_type": "source", "schema_version": 2, "status": "draft", "register": "emic",
            "canon_cells": [], "confidence": {"citation_specificity": "A", "verification_state": "verified-direct", "evidentiary_weight": "corroborating",
                                              "formation_confidence": "Documented", "divergence_note": None},
            "sources": [], "author": "Jerome (c. 331/347-420 CE)", "work": f"Epistula {num}, to {to} ({date}): {what}",
            "edition": f"trans. W.H. Fremantle, NPNF2-06 (1893), vendored as cic/texts/npnf206_jerome-principal-works.xml, file lines {lines}",
            "citation": f"Jerome, Epistula {num}, to {to}, trans. W.H. Fremantle, Nicene and Post-Nicene Fathers, 2nd series, vol. 6 (1893)",
            "kind": "vendored", "rights_status": PD, "attribution_status": "attributed", "discovery_channel": "overnight claim check, 2026-12-25",
            "external_ids": {"ccel_volume": "npnf206"}}


_GEST = dict(ep("hal.source.augustine-proceedings-of-pelagius", 0, "", "", "", ""), author="Augustine of Hippo (354-430)", register="etic",
             work="On the Proceedings of Pelagius, ch. 66 (35) (c. 417): a report of the attack on Jerome's monasteries. Registered for that chapter only",
             edition="Nicene and Post-Nicene Fathers, first series, vol. 5, vendored as cic/texts/npnf105_augustine-anti-pelagian-writings.xml, file lines 10570-10592",
             citation="Augustine of Hippo, On the Proceedings of Pelagius, Nicene and Post-Nicene Fathers, first series, vol. 5",
             external_ids={"ccel_volume": "npnf105"},
             confidence={"citation_specificity": "A", "verification_state": "verified-direct", "evidentiary_weight": "corroborating", "formation_confidence": "Documented",
                         "divergence_note": "A report at a distance, by an opponent of Pelagius, marked by its author as hearsay."})

_OPENED = {"body": "Contents opened at the lines named above.\n"}
_AMANDUS = ("A priest named Amandus once asked Jerome about a woman who had left a vicious husband and married again while he lived. "
            "Could she take communion without doing penance? No, Jerome answered. Whatever her first husband had done, he was still her husband while he lived. "
            "She must do penance, and no longer live as wife to the second man.")
_AUG = ("Augustine, far off in Africa, passed on a report. It was said that followers of Pelagius had beaten the monks and nuns, killed Jerome's deacon and burned the houses, "
        "and that Jerome himself barely escaped into a strong fortress.")
_LEA = ("When Praetextatus died, a great senator who worshiped the old gods, Jerome wrote that he was now a prisoner in the foulest darkness.")

CANDIDATES = {
    "hal.source.jerome-ep55": dict(new=ep("hal.source.jerome-ep55", 55, "Amandus", "c. 394", "12881-13132", "answers three questions on scripture and one on a woman who remarried while her first husband lived"), **_OPENED),
    "hal.source.jerome-ep81": dict(new=ep("hal.source.jerome-ep81", 81, "Rufinus", "399", "18412-18484", "a friendly letter of protest after Rufinus's preface; the edition says Pammachius kept it back"), **_OPENED),
    "hal.source.jerome-ep123": dict(new=ep("hal.source.jerome-ep123", 123, "Ageruchia", "409", "23864-24600", "against her remarriage; sections 16-17 describe the invasions and say that Antichrist is near"), **_OPENED),
    "hal.source.augustine-proceedings-of-pelagius": dict(new=_GEST, **_OPENED),
    "hal.demo.suffering": {
        "edits": [("exchange", "We never called the weeping faithlessness.",
                   "We allowed weeping. But Jerome told one grieving mother that tears without limit were unbelieving tears. That was hard, and we do not hide it.")],
        "sources": [src("hal.source.jerome-ep39", "secs. 5-6 (npnf206 lines 8058-8060, 8125-8129)")]},
    "hal.dw.marriage-ending": {
        "edits": [
            ("text", "Our answer was Fabiola rather than a ruling: divorced, she belonged here. We kept her story where everyone could see it. She left",
             "We gave a ruling, and we told a story. " + _AMANDUS + " The story is Fabiola's, and we kept it where everyone could see it. She left"),
            ("positions", "separation from a cruel or vicious spouse was accepted; remarriage while the spouse lived was held against the gospel's precept",
             "a person could leave a cruel spouse. But they could not marry again while that spouse lived. Jerome ruled that such a woman must do penance and leave the second man before she could take communion"),
            ("use_note", "", "")][:2],
        "sources": [src("hal.source.jerome-ep55", "secs. 3-4 (npnf206 lines 13010-13082)")]},
    "hal.demo.marriage-ending": {
        "edits": [("exchange", "We did not answer your second question with a ruling; we answered it with Fabiola, and we kept her story where everyone could see it. She left",
                   "On marrying again, we gave a ruling, and it was hard. " + _AMANDUS + " We also kept the story of Fabiola where everyone could see it. She left")],
        "sources": [src("hal.source.jerome-ep55", "secs. 3-4 (npnf206 lines 13010-13082)")]},
    "hal.demo.someone-like-me": {
        "edits": [
            ("exchange", "Nothing we kept speaks of a test at the door.",
             "There was one test at our door. Jerome wrote that our monastery welcomed everyone who came, and that our part was to wash their feet, not to weigh their merits. The only people we did not welcome, he said, were heretics."),
            ("exchange", "But the hostel and the hospital were for strangers and the sick, whoever they were.", "But the hostel was for travelers, and the hospital was for the sick poor."),
        ],
        "sources": [src("hal.source.jerome-apology-rufinus", "Book III sec. 17 (npnf203 lines 55229-55243)")]},
    "hal.demo.hell": {
        "edits": [
            ("exchange", "The same pen that threatened judgment pleaded for mercy for the baptized who had fallen, hoped much from penance, and treated no living person's end as sealed. We did not draw up lists of the lost. The one certainty we allowed ourselves about any particular soul was hope.",
             "The same pen that threatened judgment pleaded for mercy for the baptized who had fallen, and hoped much from penance. And we did not always hold back from judging a man outside the church. " + _LEA + " We tell you that because you asked about outsiders."),
            ("exchange", "What we never claimed to hold was the map of who, in the end, finds the way.", "It is not our place to say where you stand."),
        ],
        "sources": [src("hal.source.jerome-marcella-letters", "Ep. 23 sec. 3 (npnf206 lines 7038-7056)")]},
    "hal.dw.hell": {
        "edits": [
            ("text", "We did not claim to know who, in the end, finds that way.", "We were not always slow to judge the dead. " + _LEA),
            ("positions", "one way, held without apology; no census of the lost", "one way, held without apology, and at least once a dead pagan was spoken of as lost"),
            ("use_note", "and still held hope for every living person.", "and joined threats with mercy and penance for the fallen."),
            ("use_note", "a claim that the community declared any particular person damned", "a claim that Jerome's words on Praetextatus were a rule about everyone outside the church"),
        ],
        "sources": [src("hal.source.jerome-marcella-letters", "Ep. 23 sec. 3 (npnf206 lines 7038-7056)")]},
    "hal.dw.practices": {
        "edits": [
            ("text", "No scheme for the end of the world is in our pages. But we watched", "We set no date for the end of the world. But Jerome did think it was close. When the tribes overran Gaul, he wrote that Antichrist was near. We watched"),
            ("text", "We did not calculate the end. We grieved", "We grieved"),
            ("positions", "no end-of-the-world scheme; the fall of Rome was read through the prophets as judgment, and answered with continued work",
             "no date was set for the end, but Jerome wrote in 409 that Antichrist was near. The fall of Rome was read through the prophets as judgment, and answered with continued work"),
        ],
        "sources": [src("hal.source.jerome-ep123", "secs. 16-17 (npnf206 lines 24471-24530)")]},
    "hal.story.attack-416": {
        "edits": [
            ("text", "The community itself chose not to say who struck the blow or how many died. The women's own report is gone, and the pope's account is all we have.",
             "The community itself chose not to say who struck the blow or how many died. The women's own report we cannot give you. " + _AUG),
            ("telling", "In 416, men attacked the monasteries at Bethlehem. The violence came from fellow Christians, out of the Pelagian controversy.",
             "In 416, men attacked the monasteries at Bethlehem."),
            ("telling", "Our community never said who struck the blow or how many died.", "Our community never said who struck the blow or how many died. " + _AUG),
            ("absent_detail", "the casualties beyond 'murders' in his summary,", "the casualties beyond 'murders' in his summary and the one deacon in Augustine's report,"),
            ("absent_detail", "This telling adds nothing to what Innocent's and Jerome's letters hold.", "Augustine's report is hearsay, and he says so. This telling adds nothing beyond these three."),
        ],
        "sources": [src("hal.source.augustine-proceedings-of-pelagius", "ch. 66 (npnf105 lines 10570-10592)")]},
    "hal.limit.martyrdom": {
        "edits": [("statement", "and even their names were not kept.", "and even their names were not kept. One was Jerome's deacon, by a report that Augustine passed on.")],
        "sources": [src("hal.source.augustine-proceedings-of-pelagius", "ch. 66 (npnf105 lines 10590-10592)")]},
    "hal.story.day-at-monastery": {
        "set": {"claim_guards": ["never with specific psalms, or with hours for the men's house; we must not supply them"]},
        "edits": [
            ("text", "The women met for the psalter at set times through the day and night, and between those times",
             "The women recited the psalter at dawn, at the third, sixth and ninth hours, at evening, and at midnight. Between those times"),
            ("text", "Pilgrims came and went at the guest house. Either no one wrote down which psalms they sang and how the two houses shared their worship, or nothing that was written survived.",
             "On the Lord's day the women walked to the church beside them, each company behind the woman who led it. Pilgrims came and went at the guest house. Which psalms they sang at which hour, and how the men kept their day, we cannot tell you."),
            ("absent_detail", "The schedule itself: which hours, which psalms, how the men's and women's worship divided - no text of ours gives it; the women's regimen is one letter's memorial summary,",
             "Which psalms belonged to which hour, what hours the men kept, and how the two houses' worship divided. The women's hours come from one letter's memorial summary,"),
            ("modern_contrast", "offered only as a putting-together - no hours, psalms, or liturgical schedule are attested, and this telling invents none.",
             "offered only as a putting-together. The women's hours of prayer are named in Jerome's memorial of Paula. The rest of the day has no times, and this telling invents none."),
            ("narrative_tier_justification", "with no liturgical timetable supplied, because none is attested.", "with the women's hours of prayer as Ep. 108 sec. 20 lists them and no other times supplied."),
            ("use_note", "giving hours, psalms, or a liturgical timetable", "giving hours for the men's house, or naming psalms"),
            ("use_note", "offered as a picture and not as any schedule a text of ours gives.", "with the women's hours of prayer as Jerome's memorial of Paula lists them."),
        ],
        "body": "A composite of attested elements. The women's community rests on Ep. 108 secs. 14 and 20 (npnf206 lines 21691-21760), and the men's side on Sulpitius, Dialogues I.8-9.\n"},
    "hal.limit.f5-enslaved": {
        "edits": [
            ("statement", "Our writings say almost nothing. The great households had enslaved and dependent people, and our writings mention them only in passing. None of them speaks, and none is named.",
             "Our writings say little, and always from the owner's side. The great households had enslaved people. Jerome told Eustochium how to treat enslaved women who took up her way of life. Do not think yourself above them because you are their mistress, he wrote. You have one Bridegroom, you sing the same psalms, and you receive the Body of Christ together. He also told her what to do with a girl he thought only wanted to escape service. Read her the apostle's words, he said, that it is better to marry than to burn. What any of those women thought, we cannot tell you."),
            ("why_sources_cannot_answer", "Not one such person appears in the sources as a subject: no name, no voice, no account of what a mistress's conversion meant for those she owned.",
             "No enslaved person speaks in the sources. Jerome's Ep. 22 sec. 29 tells a mistress how to treat enslaved women who share her vow, and Ep. 3 names Hylas, a freedman of Melania; both are the owner's or the writer's view."),
        ],
        "sources": [src("hal.source.jerome-ep22", "sec. 29 (npnf206 lines 6414-6425)")]},
    "hal.dw.inner-life": {
        "edits": [
            ("text", "Our own great teacher never managed it.", "Our own great teacher mostly failed at it. He and Rufinus did make peace once, and he wrote that when he was reconciled to a man he was his sincere friend. The peace did not last."),
            ("use_note", "a claim that Jerome reached inner peace or forgave his enemies", "a claim that Jerome reached inner peace, or that his peace with Rufinus lasted"),
        ],
        "sources": [src("hal.source.jerome-ep81", "whole letter (npnf206 lines 18412-18484)")]},
    "hal.demo.woman-authority": {
        "edits": [("exchange", "In the offices we can show you - teacher, presbyter, bishop - we cannot show you a woman, and we will not invent one. That is our first answer. But authority among us did not live only in those offices. The one account we have says",
                   "As presbyter or bishop we cannot show you a woman, and we will not invent one. That is our first answer. But authority among us did not live only in those offices. At Bethlehem, Paula ruled the women's houses she had founded. She set their work and prayer, settled their quarrels, and corrected them, sometimes sharply. Her daughter Eustochium led them after her. At Rome there was Marcella. The one account we have says")],
        "sources": [src("hal.source.jerome-ep108", "sec. 20 (npnf206 lines 21691-21756)"), src("hal.source.jerome-ep107", "sec. 13 (npnf206 lines 20739-20750), Paula's long experience in teaching virgins")]},
    "hal.demo.believe": {
        "edits": [("exchange", "It is only this: the door was opened to the divided and the broken among us, and what they could not yet believe, we helped them live toward.",
                   "Neither of them was a person who could not believe, so we do not say their stories are yours. They are the nearest we have. The door was opened to the divided and the broken among us.")]},
}


def ok(item, claims, file, lines, note):
    return dict(item=item, claims_checked=claims, source_file=file, source_lines=lines, note=note)


CORRECT = [
    ok("hal.dw.suffering", "a mother's tears pardoned, restraint asked, limitless grief called unbelieving", J, "8058-8060; 8125-8129", "Faithful after the October correction."),
    ok("hal.story.rome-crisis", "the funeral crowd's words", J, "8109-8117", "Faithful, and rightly said to be Jerome's own report."),
    ok("hal.story.journey-to-bethlehem", "Bishop Isidore and a crowd of monks met Paula at Nitria; she wished to stay among the monks; three years in a poor lodging", J, "21386-21412", "Faithful, including the caution about the famous names."),
    ok("hal.dw.empire", "the church grown in wealth and shrunk in virtue under Christian emperors", J, "31100", "Read in the record; the cited prologue was not reopened. status examined."),
    ok("hal.limit.f5-women-own-words", "no text by the women; Ep. 46 in their names held to be Jerome's", J, "8731", "The limit is stated carefully and agrees with hal.contested.ep46-authorship. status examined."),
]
