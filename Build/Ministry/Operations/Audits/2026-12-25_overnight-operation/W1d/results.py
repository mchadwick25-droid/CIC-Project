"""Write findings.jsonl, examined-correct.jsonl, w1c-sample-candidates.jsonl, fault-rate.json and progress.json. Run from the repository root."""
import collections
import datetime
import json
import pathlib

import build

HERE = pathlib.Path(__file__).resolve().parent
EDITS = {}
build.E = lambda rid, edits, sources, guards: EDITS.__setitem__(rid, edits)
build.S = lambda *a, **k: None
for m in ("edits_hal", "edits_ijc", "edits_pahc", "edits_cores"):
    __import__(m)

T = "cic/texts/"
J6, J3 = T + "npnf206_jerome-principal-works.xml", T + "npnf203_theodoret-jerome-gennadius-rufinus.xml"
LAT = T + "jerome_epistulae-1-70-lat_hilberg-csel54-1910.txt"
A1, A2, A8 = T + "anf01_apostolic-fathers-justin-irenaeus.xml", T + "anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml", T + "anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml"
E1, C14 = T + "npnf201_eusebius-church-history-life-of-constantine.xml", T + "npnf214_seven-ecumenical-councils.xml"
SOC, AUG, AMB = T + "npnf202_socrates-sozomen-ecclesiastical-histories.xml", T + "npnf101_augustine-confessions-letters.xml", T + "npnf210_ambrose-select-works-letters.xml"

DAM = "Jerome's notice names only verses, so this citation does not support the sentence. The fact itself is true: the Book of the Popes, a later work in the Library, says that Damasus found the bodies of many saints 'and marked them with verses'. Mend the citation and keep the history."
# record, severity, defect, problem, file, lines, passage, conflicting evidence, uncertainty, same root as
F = [
 ("hal.force.pagan-backlash", "blocking", "cited passage says the opposite", "The record says that pagan families judged the ascetic women. In the very passage it cites, Jerome says that the attackers were Christians.", J6, "8584-8715 (Ep. 45 sec. 4 at 8668)", "If it were Gentiles or Jews who thus assailed their mode of life ... But, shameful to say, it is Christians", "", "Some critics may well have been pagan. No cited passage says so. The record's id still says 'pagan'; renaming it is for the world's thread.", ""),
 ("hal.term.propositum", "blocking", "false absence claim", "The record says five times that Jerome does not use this word of Eustochium. The Latin of the letter it cites uses it of her at least twice, and of Blaesilla once. Letter 24 uses it of Asella.", LAT, "7454; 8312; 9521; 10942", "Nolo tibi uenire superbiam de proposito", "", "Read in a machine scan of the Latin. The record's own guard forbade the true statement, so that guard is reworded.", ""),
 ("pahc.witness.how-we-know", "major", "missing evidence that changes the answer", "The record is chosen when a visitor asks whether anyone had known an eyewitness. It gives only Papias. It leaves out Irenaeus on Polycarp, who had talked with many who had seen Christ, and Quadratus on people healed by Jesus who lived into his own time. Both are registered sources of this world.", A1 + "; " + A8, "39857-39862; 70030-70037", "conversed with many who had seen Christ", "", "Each report has one witness. The candidate says whose word it is.", ""),
 ("pahc.demo.center-how-we-know", "major", "missing evidence that changes the answer", "The same omission, in the answer spoken first on this question.", A1 + "; " + A8, "39857-39862; 70030-70037", "some of them have survived even down to our own times", "", "", "W1d-003"),
 ("hal.dw.apostolic", "major", "missing evidence that changes the answer", "The record says that this world defended the ascetic life only from patterns in scripture. Jerome also said that the first church at Alexandria had lived as monks now wished to live. He took this from Philo.", J3, "39640-39652", "the church of those that believed in Christ at first, was such as now the monks desire to imitate", "npnf201 lines 11934-11948: many have held that Philo was describing Jews", "", ""),
 ("hal.dw.sin-grace", "major", "false absence claim", "It says that calling the bread and cup the Lord's body and blood is 'nearly all our writings say'. Jerome writes of how often people received at Rome, of who should hold back, and of examining oneself first.", J6, "9935-9998; 16960-16996; 35180-35194", "I know that at Rome it is customary for the faithful always to receive the body of Christ", "", "The narrower claim, that almost no theory is given, stands and is kept.", ""),
 ("hal.force.marcella-household", "major", "cited passage says otherwise", "It says that Marcella chose this life on her own and that no outside teacher had named it. The cited section says that she learned it from priests of Alexandria, from Athanasius and from Peter.", J6, "26084-26100", "it was from these that Marcella heard of the life of the blessed Antony", "", "Jerome is the only witness.", ""),
 ("hal.gravity.patronage-authority", "major", "overstatement against the source", "It says that Paula's fortune funded the entire Bethlehem foundation and Jerome's Hebrew teachers. Jerome says that he was building a monastery and hospice, had his family's property sold to go on, and paid his teacher.", J6, "15686-15700; 19005-19010", "I have been constrained to send my brother Paulinian to Italy to sell some ruinous villas", "", "Jerome does not say how the costs were shared.", ""),
 ("hal.gravity.ascetic-renunciation", "major", "overstatement against the source", "It says that the women's wealth was the money behind all that was built.", J6, "15686-15700", "See W1d-008.", "", "", "W1d-008"),
 ("hal.term.patrocinium", "major", "overstatement against the source", "It says that Jerome's teachers and community all rested on a widow's fortune.", J6, "15686-15700; 19005-19010", "See W1d-008.", "", "", "W1d-008"),
 ("hal.term.monachus", "major", "false absence claim", "It says that no text names any of the Bethlehem men. Jerome names Vincent, Paulinian and Eusebius of Cremona.", J3 + "; " + J6, "55430-55436; 55560-55566; npnf206 10673, 13209", "there was in our monastery a man of no small estimation in his country, Eusebius of Cremona", "", "", ""),
 ("hal.term.monasterium", "blocking", "guard forbids what the source says", "Its guard forbids any daily detail, and it says that schedule detail is modern reconstruction. Jerome's letter on Paula lists the hours of prayer. It also credits everything to Paula's fortune (W1d-008).", J6, "21710", "At dawn, at the third, sixth, and ninth hours, at evening, and at midnight they recited the psalter", "", "", "W1c-025"),
 ("hal.term.nosocomium", "major", "invented sequence", "It says that Fabiola founded her hospital before anything was built at Bethlehem. The letter gives no year.", J6, "17530-17560", "She was the first person to found a hospital", "The editors note a view that Letter 55, of about 394, speaks of Fabiola before her penance (npnf206 line 12891). If so, the hospital came after Bethlehem.", "The date is not known.", ""),
 ("hal.story.translating-a-book", "major", "one event told as a habit", "It says that congregations would stumble on a word and write angry letters. One congregation, at Oea, is told of. It wrote nothing: Augustine did.", AUG, "32545-32565", "Thereupon arose such a tumult in the congregation", "", "", ""),
 ("hal.term.hebraica-veritas", "major", "one event told as a habit", "It speaks of the anger of congregations, and of congregations resisting. The Library shows one.", AUG, "32545-32565", "See W1d-014.", "", "", "W1d-014"),
 ("hal.term.bibliotheca", "major", "false absence claim", "It says that Jerome's use of this word for his own books is unconfirmed. He uses it in the dream passage of Letter 22, which this world tells as a story.", LAT + "; " + J6, "9623; npnf206 6464", "bybliotheca, quam mihi Romae summo studio ac labore confeceram", "", "The word is used of the books he gathered at Rome. The guard about Bethlehem is kept.", ""),
 ("hal.force.augustine-dispute", "major", "missing evidence that changes the answer", "It calls Augustine a man 'who would not give way'. He gave way on the main point.", AUG, "35700-35742", "See W1c-076.", "", "", "W1c-076"),
 ("hal.core.hieronymian", "major", "false absence claims repeated", "It says that enslaved people are 'wholly absent', that no text sets out daily hours, and that no text tells of preparation for baptism. Jerome writes of all three, if briefly. This text stands behind every answer.", J6, "6414-6425; 21710; 42353-42365", "presented forty candidates of different ages and sexes to your presbyter for baptism", "", "How the candidates were taught is not told in that place.", "W1c-025, W1c-026, W1d-011"),
 ("ijc.contested.homoian-content", "major", "false absence claim", "It speaks of 'the one substantial piece of Homoian self-testimony'. The Library holds more, in Latin: Palladius of Ratiaria, a Homoian sermon, and the arguments of the bishop Maximinus.", T + "augustine_arian-sermon-collatio-maximinum-pl42-lat_migne1886.txt; " + T + "auxentius-durostorum_epistula-de-fide-vita-obitu-wulfilae_kauffmann1899.txt", "51925 on, 54446 on; 445-470", "COLLATIO CUM MAXIMINO ARIANORUM EPISCOPO", "", "The corpus map gives these to other traditions, so the candidate names them as outside this world and does not voice them. The African texts are later than 410. Read as far as the headings and openings, not in full.", ""),
 ("ijc.term.homoios", "major", "false absence claim", "The same claim: 'one precious fragment' of Homoian self-testimony.", T + "augustine_arian-sermon-collatio-maximinum-pl42-lat_migne1886.txt", "51925 on; 54446 on", "See W1d-019.", "", "ijc.force.transmission-schism-selection says nearly the same; W1c's sample passed it.", "W1d-019"),
 ("ijc.limit.reading-alone", "major", "false absence claim", "It says that the besieged basilica is the one scene of scripture meeting fear. Confessions VIII, licensed for this world, tells of Augustine at Milan, weeping, opening Paul and losing his doubt.", AUG, "13109-13140", "all the gloom of doubt vanished away", "", "Augustine is an outside witness, not an ordinary believer. The candidate keeps that.", "W1c-004"),
 ("ijc.term.tomus", "major", "cited source says otherwise", "It says that Leo's letter was 'not an opinion for the bishops to weigh'. The council weighed it: some asked for explanations, and 161 bishops were asked one by one whether it agreed with the creeds.", C14, "20000-20015; 20118-20138", "let each one of the bishops here assembled declare whether the epistle of most blessed archbishop Leo is in accordance", "", "Rome may well have meant it to bind. That part is kept.", ""),
 ("ijc.figure.theodosius", "major", "missing evidence that changes the answer", "It rests the emperor's penance on two later historians. Augustine tells of it too, and earlier.", T + "npnf102_augustine-city-of-god-christian-doctrine.xml", "11210-11218", "being laid hold of by the discipline of the church, did penance", "", "", "W1c-009"),
 ("ijc.force.transmission-archival", "major", "wrong citation for a true fact", DAM, J3, "41380-41384", "had a fine talent for making verses", "", "The Book of the Popes (liber-pontificalis_book-of-the-popes-v1_loomis1916.txt line 6621) is later than Damasus, and no map row gives this part of it to this world yet.", "W1c-074"),
 ("ijc.gravity.sacramental-institutional-tension", "major", "wrong citation for a true fact", DAM, J3, "41380-41384", "See W1d-024.", "", "", "W1c-074"),
 ("ijc.term.martyrium", "major", "wrong citation for a true fact", DAM, J3, "41380-41384", "See W1d-024.", "", "", "W1c-074"),
 ("ijc.core.imperial-juridical", "major", "false absence claim repeated", "It says that women appear never in their own words. A letter from Pulcheria is kept in Leo's correspondence.", "See W1c-003", "See W1c-003", "See W1c-003.", "", "Not reopened tonight; it rests on W1c-003, which a reviewer has seen.", "W1c-003"),
 ("ijc.demo.ordinary-day", "major", "false absence claim repeated", "It repeats the claim of ijc.limit.f5-ordinary-day. W1c has already drafted this record.", "See W1c-010", "See W1c-010", "See W1c-010.", "", "", "W1c-010"),
 ("pahc.witness.reading-scripture", "major", "one text made into a universal", "It says that reading was 'not a private thing' among us. Tatian, Justin's hearer, says that he went off by himself, found the scriptures and was led to believe.", A2, "6960-6985", "retiring by myself, I sought how I might be able to discover the truth", "", "Tatian later left the church, and the candidate says so.", ""),
 ("pahc.force.neronian-persecution", "major", "cause stated as fact, against the sources", "It says that after the 60s 'no one could simply point to someone who had been there', and gives this as the cause of the push for authority. Irenaeus places John at Ephesus until Trajan's time.", A1, "39857-39899", "having John remaining among them permanently until the times of Trajan", "", "Irenaeus is one witness, writing about 180.", "W1c-122, W1d-003"),
 ("pahc.contested.rivals-undefeated", "major", "false absence claim", "It says that these movements can be heard only through paraphrase. Its own source quotes a saying of Maximilla. It also omits Justin, who writes of Marcion as still alive and teaching, and Polycarp's letter.", E1 + "; " + A1, "29851; 14943, 16131, 3432-3440", "I am driven away from the sheep like a wolf. I am not a wolf.", "", "The saying comes through an opponent.", ""),
 ("pahc.force.contemporary-rival-movements", "major", "cause against the order of events", "It says that Ignatius argued as he did 'because these rivals existed'. On the usual dating he wrote before Marcion, Valentinus and the New Prophecy were at work. The record gives the later dates itself.", "records/pahc/force/pahc.force.contemporary-rival-movements.md; records/pahc/world_core/pahc.core.house-church.md", "description; caution 1", "Its start date is uncertain, between c. 157 and c. 172", "If the letters are dated to the 160s or later, the claim could stand.", "The date of the letters is contested.", ""),
 ("pahc.contested.egypt-exclusion", "major", "missing evidence that changes the answer", "It treats Egypt before 189 as silent. Justin, a voice of this world, tells of a Christian at Alexandria who petitioned the governor Felix. Irenaeus says that Basilides taught there.", A1, "15043; 33212-33223", "one of our number a short time ago presented to Felix the governor in Alexandria a petition", "", "Bagnall's survey is not in the Library, so his finding about papyri is not tested. The scope decision is untouched.", ""),
 ("pahc.force.alexandria-emergence", "major", "false absence claim", "It says that teaching by master and hearers had 'no counterpart anywhere' in this world. Justin taught whoever came to him at Rome, and Tatian was his hearer.", A1 + "; " + E1, "29293-29320; 33664; npnf201 22442", "if any one wished to come to me, I communicated to him the doctrines of truth", "", "", ""),
 ("pahc.gravity.state-pressure", "major", "false absence claim", "It says that what is directly told is 'one governor, in one province'. Justin tells of three Christians condemned at Rome under Urbicus, and Smyrna tells of Polycarp's death.", A1, "16739-16850; 3703-4300", "he was asked this one question only: whether he was a Christian", "", "", ""),
 ("pahc.gravity.translocal-network", "major", "false absence claim", "It says that no link is shown between letters and worship, or between letters and drawing boundaries. Dionysius of Corinth shows both.", A8 + "; " + E1, "71755-71766; npnf201 24998-25005", "We passed this holy Lord's day, in which we read your letter", "", "Corinth is outside the three regions, and the candidate says so. Other evidence depends on a record under blind review.", ""),
 ("pahc.demo.center-coming-to-belief", "major", "false absence claim", "It calls Justin 'the one among us who wrote about his own path'. Theophilus of Antioch also wrote of his, and he had once disbelieved. The visitor has just said 'I can't believe'.", A2, "8163-8190", "I myself also used to disbelieve that this would take place, but now ... I believe", "", "Theophilus speaks of the resurrection. He goes on to threaten punishment, so a guard is added.", ""),
 ("pahc.demo.becoming-one-of-us", "major", "false absence claim", "Asked about someone afraid at the water, it says that no text tells whether anyone stopped. Hermas tells of people who wished to be baptized and drew back.", A2, "1308-1322", "have heard the word, and wish to be baptized ... they draw back", "", "Hermas judges them, so a guard is added.", ""),
 ("pahc.term.diakonos", "major", "source says this of someone else", "It gives deacons the care of widows, orphans, prisoners and strangers. In the chapter it cites, Justin gives that work to the one presiding.", A1 + "; " + A2, "16524; 4910", "deposited with the president, who succours the orphans and widows", "Hermas shows deacons with a duty to widows and orphans, and some who robbed them.", "", ""),
 ("pahc.force.martyrdom-meaning", "major", "false absence claim repeated", "It says that there are 'exactly two data points' for the meaning of martyrdom.", A2, "1086-1097; 4962-4968", "See W1c-086.", "", "No draft: W1c left the wording to the world's own thread, because the frame depends on it.", "W1c-086"),
 ("pahc.core.house-church", "major", "false absence claims repeated", "It says that no text carries an ordinary member's voice, that women are never heard, that no text tells of country people, and that the line against the docetists rests on one set of letters.", A1, "29325-29346; 16505; 3432-3440", "all who live in cities or in the country gather together to one place", "", "", "W1c-030, W1c-032, W1c-085, W1c-087"),
 ("ijc.figure.constantine", "minor", "credit given to the wrong man", "It says that Constantine 'stopped the hunt for the church'. Galerius ended it by his edict of 311, as ijc.force.constantine-alliance says.", "records/ijc/force/ijc.force.constantine-alliance.md", "description", "the persecution's legal end had already begun with Galerius's own edict of 311", "", "", ""),
 ("ijc.demo.hypocrisy", "minor", "missing detail", "It says that 'the order stood' when Ambrose confronted the emperor. By his own account the emperor had already dropped the order that the bishop pay. What Ambrose won was the end of the case against the rest.", AMB, "43971-44000", "I had indeed decided too harshly about the repairing of the synagogue by the bishop, but that has been rectified", "", "This makes the failure sharper, not softer. ijc.story.callinicum-synagogue should be checked for it.", ""),
 ("ijc.force.authority-contest", "minor", "wrong session", "It says that Chalcedon settled doctrine in Session II. In that session the bishops refused to write a new statement. The Definition stands under Session V.", C14, "19337; 20139 on", "we make no new exposition in writing", "", "", ""),
 ("ijc.force.western-fragmentation", "minor", "false note about the sources", "Its confidence note says that this world's texts carry the sack of 410 'only obliquely'. Socrates gives it a chapter.", SOC, "19234-19270", "Rome taken and sacked by Alaric", "", "", ""),
 ("hal.force.transmission-ongoing", "minor", "overstatement", "It says that each finished translation came with its own defense. The edition says that several books have no preface.", J6, "46727-46790", "There is no Preface to the other books of the Pentateuch", "", "", "W1c-120"),
 ("hal.force.pelagian-attack", "minor", "missing evidence", "It says that no specific death is attested. Augustine reports that Jerome's deacon was killed.", "See W1c-023", "See W1c-023", "See W1c-023.", "", "", "W1c-023"),
 ("hal.term.pelagianism", "minor", "missing evidence", "It says that the accounts of the attack speak only in summary.", "See W1c-023", "See W1c-023", "See W1c-023.", "", "", "W1c-023"),
 ("pahc.gravity.liturgical-practice", "minor", "understatement", "It says that its link to boundaries comes from one passage of Ignatius. The Didache and Justin also keep the table for the baptized.", T + "anf07_lactantius-apostolic-constitutions-didache-liturgies.xml; " + A1, "12970; anf01 16447", "let no one eat or drink of your Thanksgiving (Eucharist), but they who have been baptized", "", "The record's own strength does not depend on it.", ""),
 ("pahc.contested.martyrdom-polycarp-dating", "minor", "missing link in the argument", "It says that the date comes from the text's own details, and that chapters 20 to 22 are later additions. It does not say that the proconsul who fixes the date is named in chapter 21. It also repeats 'exactly two Native data points'.", A1, "4298", "Statius Quadratus being proconsul", "", "The scholarship it names is not in the Library.", "W1c-086 in part"),
 ("pahc.force.boundary-drawing", "minor", "understatement", "It gives Ignatius alone. Polycarp's letter makes the same refusal in brief.", A1, "3432-3440", "whosoever does not confess that Jesus Christ has come in the flesh, is antichrist", "", "", "W1c-087"),
]
REV = json.load(open(HERE / "review4-verdicts.json"))
NODRAFT = {"ijc.demo.ordinary-day": "W1c/candidates/ijc/ijc.demo.ordinary-day.md", "pahc.force.martyrdom-meaning": ""}
norm = lambda s: " ".join(s.replace("''", "'").split())
rows = []
for n, (rid, sev, defect, problem, sf, sl, sp, conf_ev, unc, root) in enumerate(F, 1):
    path = HERE / "candidates" / rid.split(".")[0] / f"{rid}.md"
    ed = EDITS.get(rid, [])
    rev = REV.get(f"W1d-{n:03d}", {})
    held = rid in build.HOLD
    path = build.place(rid)
    cand = str(path.relative_to(HERE)) if path.exists() else NODRAFT.get(rid, "")
    rows.append({"id": f"W1d-{n:03d}", "world": rid.split(".")[0], "record_id": rid, "original_claim": " ... ".join(norm(o) for o, _ in ed) if ed else problem,
                 "problem": problem, "defect_type": defect, "severity": rev.get("severity_after_review") or sev, "worker_severity": sev, "review4": {k: rev[k] for k in ("verdict", "reasons", "candidate_check") if rev.get(k)}, "source_file": sf, "source_lines": sl, "source_passage": sp, "supporting_evidence": "",
                 "conflicting_evidence": conf_ev, "proposed_wording": " ... ".join(norm(w) for _, w in ed) if ed else "", "confidence": "Documented", "remaining_uncertainty": unc,
                 "dependencies": "", "same_root_as": root, "known_or_new": "known" if root.startswith("W1c") else "new",
                 "status": "candidate_prepared" if cand else "source_verified", "candidate_file": cand, "candidate_on_hold": held})
bad = {"ijc.contested.homoian-content": "Contested", "pahc.contested.egypt-exclusion": "Contested", "pahc.force.contemporary-rival-movements": "Contested"}
for r in rows:
    r["confidence"] = bad.get(r["record_id"], r["confidence"])

C = {
 "hal.dw.authority": ("no single court; the whole world now confesses the Trinity; both sides survive", J3, "52874-52884; 46796-46801", ""),
 "hal.dw.believe": ("the Cicero dream; Fabiola's second marriage, penance and return; her sale of property and care of the sick", J6, "6464-6500; 17345-17560", ""),
 "hal.contested.chronology": ("sequence of deaths; Prosper as the source of the day", J6, "1762-1769; 3219; 3434", "The modern dating proposals were not tested."),
 "hal.contested.ep46-authorship": ("the letter's heading and matter", J6, "8731-9240", "The scholars named are not in the Library."),
 "hal.contested.hebrew-fluency": ("study under a Jewish teacher; outside praise of his Hebrew", J6 + "; " + T + "npnf211_sulpitius-severus-vincent-lerins-cassian.xml", "19005-19021; npnf211 2896", "The scholar named is not in the Library."),
 "hal.contested.origenist-substance": ("the three disputed teachings; both Apologies kept", J3, "46796-46801", ""),
 "hal.contested.paula-renunciation-totality": ("gave her children all she had; died leaving debt", J6, "20993; 21481", ""),
 "hal.limit.f5-material-remains": ("buried beneath the church", J6, "22132; 22193", "Jerome also gives the words of an inscription that he cut on Paula's tomb. The record speaks only of remains that can be pointed to, so it holds."),
 "hal.figure.augustine": ("held to the old Greek text", AUG, "32545-32565; 35700-35742", "True of reading in church, where he did not give way. W1c-076 corrects the wider claim elsewhere."),
 "hal.figure.eustochium": ("addressee of Letter 22; led the women after 404; the lost report", J6, "28468; 22132", ""),
 "hal.figure.jerome": ("adviser to Damasus; a priest without a see", J6, "8584-8660", ""),
 "hal.figure.marcella": ("the household was there first; people brought her disputes", J6, "26084-26100; 26155-26185", ""),
 "hal.figure.paula": ("founder and head of the women's houses", J6, "20945-21000; 21481", ""),
 "hal.figure.paula-younger": ("Letter 107's pupil; joint report of 416", J6, "20265; 28468", ""),
 "hal.figure.rufinus": ("the preface praises without naming; the break that followed", J3, "46256; 54444", ""),
 "hal.demo.born-again": ("the dream, the library, the fever; Paula's kin objected", J6, "6464-6500; 20945-20993", ""),
 "hal.demo.jesus": ("Paula's vision in the cave; house of bread", J6, "21140-21151", ""),
 "hal.force.clerical-precarity": ("the funeral crowd; loss of Damasus; departure in August 385", J6, "8114; 8584-8715", ""),
 "hal.force.monastic-template": ("Isidore and the monks of Nitria met Paula", J6, "21388", ""),
 "hal.force.origenist-controversy": ("both Apologies; the bishop of Jerusalem opposed", J3 + "; " + J6, "46256; npnf206 1480-1540", "The quarrel was also stirred from outside, by Aterbius and Epiphanius. The record does not deny it."),
 "hal.force.roman-ascetic-movement": ("Marcella first, then others", J6, "26084-26110", ""),
 "hal.force.sack-of-rome": ("Marcella's death soon after, with Principia there", J6, "25934-25947; 26385", "The only witness is Jerome."),
 "hal.gravity.controversy-pressure": ("the three disputes and their order", J3 + "; " + J6, "46256; npnf206 28468", ""),
 "hal.gravity.epistolary-formation": ("direction by letter; answers to Marcella", J6, "5417; 26155-26185", ""),
 "hal.term.epistula": ("as above", J6, "5417; 26155-26185", ""),
 "hal.term.epitaphium": ("Letters 77, 108 and 127 as memorials", J6, "17345-17360; 25934", "Jerome also calls his earlier letter on Nepotian an epitaph, so the years given start late."),
 "hal.term.grammaticus": ("my master Donatus", J3, "51742", ""),
 "hal.term.praeceptor": ("my master Donatus", J3, "51742", ""),
 "hal.term.peregrinatio": ("the journey through the holy places to Egypt and back", J6, "20993-21400", ""),
 "hal.term.renuntiatio": ("Paula and Fabiola gave away property; kin objected", J6, "20945-20993; 17530-17560", ""),
 "hal.term.vidua": ("Marcella refused a second husband; Fabiola after her second", J6, "17345-17530; 26084", ""),
 "hal.term.virginitas": ("virginity ranked above marriage, marriage not condemned", J6, "9655-9677", ""),
 "hal.term.vulgata": ("Gospels for Damasus, then the Hebrew books at Bethlehem", J6, "46727-46800", ""),
 "hal.term.xenodochium": ("the hospice at Bethlehem; the one at Portus", J6, "15230; 15686-15700", "Review 4 found a minor fault that I missed: it says that Paula's fortune built the monasteries (see W1d-008). Not in the rates."),
 "ijc.dw.record-under-question": ("acts, canons and letters checkable; the winners kept most", C14 + "; " + J3, "20000-20138; npnf203 10198-10290, 16069-16150", ""),
 "ijc.contested.office-holder-scope": ("one view of a congregation, through Augustine", AUG, "13750-13765", "Read by W1c; the passage is as described."),
 "ijc.figure.constantius": ("the creed of 360: like the Father", SOC, "8557; 9542", ""),
 "ijc.figure.eusebius-caesarea": ("his careful letter home from Nicaea", SOC, "2977", "'At the emperor's side' is a figure of speech. He lived at Caesarea."),
 "ijc.figure.justina": ("mother of Valentinian; against Ambrose", SOC + "; " + AUG, "14313-14325; npnf101 13750-13765", ""),
 "ijc.demo.argued-about": ("'like' against 'of one substance'; enforced by two emperors", SOC, "8557; 9542", "Its caution about missing Homoian writing is loose enough to stand."),
 "ijc.demo.someone-like-me": ("the singing crowd, known through two writers", AUG, "13750-13765", ""),
 "ijc.demo.who-was-jesus": ("the creed in summary; Leo on the two dangers", T + "npnf212_leo-great-gregory-great.xml", "5488", ""),
 "ijc.force.constantine-alliance": ("Galerius first, then Milan", E1, "50286-50300", ""),
 "ijc.force.imperial-policy-oscillation": ("the creeds of 359 and 360; the law of 380", SOC, "8557; 40600-40630", ""),
 "ijc.force.leo-rejects-canon-28": ("canon 28; Leo on things secular and divine", C14 + "; " + T + "npnf212_leo-great-gregory-great.xml", "20101-20138; 22331; npnf212 9081", ""),
 "ijc.gravity.precision-seeking": ("the creed, the Definition and the Tome as exact wording", C14, "2412; 20139 on", ""),
 "ijc.term.basilica": ("the disputed church at Milan", AMB, "41455", "What is said of standing remains rests on modern archaeology and was not tested."),
 "ijc.term.communio": ("Ambrose would not offer with the emperor there", AMB, "43985-44010; 44183", ""),
 "ijc.term.concilium": ("bishops called by the emperor; votes; a refused canon", C14, "19305-19337; 20118-20138", ""),
 "ijc.term.haeresis": ("the law of 380 on the name Catholic", SOC, "40614-40630", ""),
 "ijc.term.homoousios": ("the word in the creed; Eusebius's caution", C14 + "; " + SOC, "2412; npnf202 2977", ""),
 "ijc.term.imperator-intra-ecclesiam": ("the sentence itself", AMB, "42663", ""),
 "pahc.contested.first-clement-dating": ("the letter names no author and no date", A1, "519", "Not testable: the scholars it rests on are not in the Library."),
 "pahc.contested.hermas-dating": ("two books, for Clement and Grapte", A2, "1011-1026", "Not testable: the scholars it rests on are not in the Library."),
 "pahc.story.day-under-bishop-and-presbyters": ("presbyters as the assembly of the apostles; plural presbyters at Rome", A1 + "; " + A2, "5855; anf02 1011-1026", ""),
 "pahc.figure.church-of-rome": ("one church writing to another; no author named", A1, "519", ""),
 "pahc.figure.church-of-smyrna": ("a letter to Philomelium", A1, "3703-3751", ""),
 "pahc.figure.ministrae": ("two enslaved women tortured; nothing they said is given", E1, "19504", ""),
 "pahc.figure.network": ("churches speaking as churches", A1, "519; 3750", ""),
 "pahc.figure.polycarp": ("his own letter; the account of his death", A1, "3232; 3703-4300", ""),
 "pahc.figure.tacitus": ("Nero's blame; pity for the victims", T + "tacitus_annals-15-44_church-brodribb1876.txt", "68", ""),
 "pahc.demo.center-who-was-jesus": ("truly born, crucified and raised; the holy vine", A1 + "; " + T + "anf07_lactantius-apostolic-constitutions-didache-liturgies.xml", "6618; anf07 12962", ""),
 "pahc.force.roman-mediterranean-world": ("the guarded journey; letters and messengers", A1, "3609; 7087; 8855", ""),
 "pahc.force.two-ways-catechetical-inheritance": ("two ways taught, then baptism", T + "anf07_lactantius-apostolic-constitutions-didache-liturgies.xml", "12916-12918", ""),
 "pahc.gravity.authority-consolidation": ("the harp; plural elders at Rome", A1 + "; " + A2, "4831; anf02 1026", ""),
 "pahc.term.agape-label": ("Ignatius on the love-feast; Pliny on the meal", E1 + "; " + A1, "19504; anf01 8286", ""),
 "pahc.term.baptisma": ("water, fasting and the threefold name; prayer and fasting in Justin", T + "anf07_lactantius-apostolic-constitutions-didache-liturgies.xml; " + A1, "12916-12918; 16232", "It is chosen for questions about baptizing infants and says nothing on them. Justin's 'disciples from childhood' (anf01 line 14470) would help."),
 "pahc.term.ekklesia": ("the church sojourning in a city", A1, "519; 3750", ""),
 "pahc.term.episkopos": ("one overseer in some places, elders in others", A1 + "; " + A2, "4831; anf02 1026", ""),
 "pahc.term.hetaeria": ("Pliny's ban and the meal given up", E1, "19504", ""),
 "pahc.term.presbyteros": ("Polycarp and the presbyters with him; elders removed at Corinth", A1, "3232; 1941", ""),
}
pool = [r for r, _ in json.load(open(HERE / "pool.json"))]
typ = dict(json.load(open(HERE / "pool.json")))
faulty = {r["record_id"]: r for r in rows}
assert set(faulty) | set(C) == set(pool), (set(pool) - set(faulty) - set(C), (set(faulty) | set(C)) - set(pool))
assert not set(faulty) & set(C), set(faulty) & set(C)
UNT = {"pahc.contested.first-clement-dating", "pahc.contested.hermas-dating"}
dump = lambda name, data: (HERE / name).write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in data), encoding="utf-8")
dump("findings.jsonl", rows)
dump("examined-correct.jsonl", [{"item": k, "claims_checked": v[0], "source_file": v[1], "source_lines": v[2], "note": v[3], "status": "unresolved" if k in UNT else "source_verified"} for k, v in C.items()])
W = {"ijc.contested.damasine-decretals": 112, "ijc.dw.how-we-read": 113, "ijc.force.chalcedon-failed-consensus": 114, "ijc.term.primatus": 115, "hal.force.jerome-arrival": 116, "hal.gravity.hebraica-veritas": 117,
     "hal.term.exegesis-as-practiced-authority": 118, "hal.term.origenism": 119, "hal.term.praefatio": 120, "hal.term.scriptorium": 121, "pahc.force.apostolic-testimony-inheritance": 122, "pahc.force.selective-canonization": 123, "pahc.term.two-ways": 124}
NOTE = {123: "W1c's wording said that Hermas 'stood less securely near the canon' than Ignatius. No evidence was given, and Hermas is in Codex Sinaiticus while Ignatius's letters are in no such book named here. The candidate leaves that out.",
        112: "Same question as W1d-024: do not use until the wording on Damasus's verses at the graves is settled. The wrong citation is real, but the edit also drops the inscriptions.",
        115: "Same question as W1d-024: do not use until the wording on Damasus's verses at the graves is settled.",
        114: "The later refusal rests on modern scholarship, as before."}
dump("w1c-sample-candidates.jsonl", [{"finding": f"W1c-{n}", "record_id": r, "candidate_file": f"candidates/{r.split('.')[0]}/{r}.md", "status": "candidate_prepared", "note": NOTE.get(n, "")} for r, n in W.items()])

SER = ("blocking", "major")
serious = lambda r: r["severity"] in SER
own = lambda r: not r["same_root_as"]
rate = {"what_this_is": "Every record in ijc, hal and pahc that W1c screened but whose source it had not opened. This is a full count of those records, not a sample. Serious means as graded by review 4; the worker's first count is kept beside it.", "worlds": {}}
for w in ("ijc", "hal", "pahc", "all"):
    p = [r for r in pool if w in ("all", r.split(".")[0])]
    f = [faulty[r] for r in p if r in faulty]
    rate["worlds"][w] = {"records": len(p), "any_fault": len(f), "any_fault_pct": round(100 * len(f) / len(p)), "serious_fault": sum(map(serious, f)), "serious_fault_pct": round(100 * sum(map(serious, f)) / len(p)), "serious_fault_as_first_graded_by_W1d": sum(r["worker_severity"] in SER for r in f),
                         "new_root_faults": sum(map(own, f)), "new_serious_root_faults": sum(own(r) and serious(r) for r in f), "repeats_of_a_known_root": sum(not own(r) for r in f)}
bt = collections.defaultdict(lambda: [0, 0, 0])
for r in pool:
    bt[typ[r]][2] += 1
    if r in faulty:
        bt[typ[r]][0] += 1
        bt[typ[r]][1] += serious(faulty[r])
rate["by_type_any_serious_total"] = bt
(HERE / "fault-rate.json").write_text(json.dumps(rate, indent=1) + "\n", encoding="utf-8")
cands = list((HERE / "candidates").glob("*/*.md"))
prog = {"workstream": "W1d", "updated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
        "done": ["122 of 122 records examined", "candidates for the serious faults", "correction pass after review 4", "candidates for W1c-112 to W1c-124", "gates run on the three worlds"], "in_progress": [],
        "remaining": ["pahc.force.martyrdom-meaning has no draft; its frame is for the world's own thread"], "blockers": [],
        "held_back": sorted(build.HOLD), "counts": {"examined": len(pool), "source_verified": len(pool) - len(UNT), "unresolved": len(UNT), "findings": len(rows), "candidate_files": len(cands),
                   "findings_by_severity": dict(collections.Counter(r["severity"] for r in rows)), "examined_correct": len(C) - len(UNT)},
        "paths": sorted(p.name for p in HERE.iterdir() if p.name != "__pycache__")}
(HERE / "progress.json").write_text(json.dumps(prog, indent=1) + "\n", encoding="utf-8")
print(json.dumps(rate, indent=0)); print(prog["counts"])
