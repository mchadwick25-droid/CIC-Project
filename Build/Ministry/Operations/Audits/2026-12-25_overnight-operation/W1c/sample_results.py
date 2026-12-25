"""Verdicts on the 60 records drawn by draw_sample.py. Writes random-sample-results.jsonl and random-sample-rate.json.
Verdict: held, faulty (with severity) or not_checkable. Run from the repository root."""
import json
import math
import pathlib

HERE = pathlib.Path(__file__).parent
T = "cic/texts/"
N214, N202, N201, N206, N212 = T + "npnf214_seven-ecumenical-councils.xml", T + "npnf202_socrates-sozomen-ecclesiastical-histories.xml", T + "npnf201_eusebius-church-history-life-of-constantine.xml", T + "npnf206_jerome-principal-works.xml", T + "npnf212_leo-great-gregory-great.xml"
A1 = T + "anf01_apostolic-fathers-justin-irenaeus.xml"
# id: (verdict, severity, source file, lines, what was found, repeats an earlier finding, claim, passage, proposed wording)
R = {
    "ijc.contested.damasine-decretals": ("faulty", "major", T + "npnf203_theodoret-jerome-gennadius-rufinus.xml", "41380-41384", "Jerome is said to witness the inscriptions. His notice names only verses.", "W1c-074",
        "the epigraphic program is contemporary, physical, and witnessed by Jerome, who worked in his chancery", "had a fine talent for making verses and published many brief works in heroic metre", "Jerome, who worked for him, says only that he wrote verses. He names no inscription."),
    "ijc.demo.bread-and-cup": ("held", "", T + "npnf210_ambrose-select-works-letters.xml", "33200-33262", "The words are Ambrose's, given in modern English.", ""),
    "ijc.dw.how-we-read": ("faulty", "major", N212, "17810-17814", "It names only the creed and singing as ways a person who could not read met scripture. Leo preached from the lesson just read out.", "W1c-072",
        "What we do tell is the channels: confessing the creed and singing hymns and psalms together.", "See W1c-072.", "What we do tell is the channels: the lesson read out in church, the bishop's sermon on it, the creed, and hymns and psalms sung together."),
    "ijc.figure.marcian": ("held", "", N212, "8145-8152; 8448-8460", "Leo's letters to him and the council record bear out the office and the summons. The birth date is modern convention and is labelled so.", ""),
    "ijc.force.chalcedon-failed-consensus": ("faulty", "major", N214, "22511-22550", "The record says this edition does not have the Egyptian bishops' refusal. It does, as canon XXX. There they put off signing until they had an archbishop, and the canon says it was not from opposing the faith. The record says they rejected the settlement at once.", "",
        "They reject it at once, beginning in Egypt at the council itself. ... NOT witnessed in this edition's own extracts", "postponed for the present their subscription to the letter of the most holy Archbishop Leo, not because they oppose the Catholic Faith", "At the council itself the bishops of Egypt would not sign Leo's letter. They said that their custom was to do nothing without their archbishop, and they had none. The council let them wait."),
    "ijc.force.inherited-episcopal-church": ("held", "", N214, "Nicaea, canon 6", "Canon 6 appeals to ancient customs, as the record says.", ""),
    "ijc.force.transmission-schism-selection": ("held", "", "records/ijc/source/ijc.source.auxentius-letter-ulfila.md", "whole record", "Held as far as it can be checked. The letter itself is not in the Library.", ""),
    "ijc.force.western-collapse": ("held", "", N212, "3288; 526", "Leo's letters show invasion in the west. The end in 476 rests on modern scholarship, and the record says so.", ""),
    "ijc.gravity.church-state-alliance": ("held", "", N202 + "; " + N201, "40604-40630; 66728-66738", "The law of 380 and the 'bishop' saying are as told.", ""),
    "ijc.term.nea-rhome": ("held", "", N214, "14400; 22215-22240", "Both canons give the reason stated.", ""),
    "ijc.term.presbeia": ("held", "", N214, "14400; 22215-22240", "The rank, the ground and the dispute are as told.", ""),
    "ijc.term.primatus": ("faulty", "major", T + "npnf203_theodoret-jerome-gennadius-rufinus.xml", "41380-41384", "It says that the claim was built in stone and that Jerome records the inscriptions. The record's own source line says the notice names no inscription.", "W1c-074",
        "built in stone under Damasus ... Jerome, who worked in Damasus's chancery, records the verse inscriptions", "had a fine talent for making verses", "Asserted in writing from Julius (341), named in the law of 380, and stated most fully by Leo."),
    "hal.dw.jesus": ("held", "", N206, "21136-21150", "Paula's words at the cave are as told, and the record limits what they show.", ""),
    "hal.dw.record": ("held", "", N206, "46597-47150", "The prefaces bear out the revision and the return to the Hebrew.", ""),
    "hal.figure.damasus": ("held", "", N206, "24190; 46597-46610", "The commission and Jerome's work on his letters are in the sources.", ""),
    "hal.figure.fabiola": ("held", "", N206, "17334-17440; 17573-17720; 15193-15196", "Marriage, penance, the hospital, Portus and the visit are as told.", ""),
    "hal.force.jerome-arrival": ("faulty", "minor", N206, "26158-26162", "Jerome did not come as Damasus's secretary. He came with two bishops, and the work for Damasus followed.", "",
        "Jerome came to Rome as secretary to Pope Damasus and his adviser on scripture.", "the needs of the Church at length brought me to Rome in company with the reverend pontiffs, Paulinus and Epiphanius", "Jerome came to Rome with the bishops Paulinus and Epiphanius. There he helped Pope Damasus with his letters and with questions about scripture."),
    "hal.gravity.hebraica-veritas": ("faulty", "minor", N206, "19005-19008; 47035-47037", "The record says Paula paid for the Hebrew teachers. Jerome writes that he paid.", "",
        "Hebrew study under Jewish teachers, paid for by Paula's patronage", "I paid a not inconsiderable sum for the services of a teacher, a native of Lydda", "Hebrew study under Jewish teachers, for which Jerome says he paid"),
    "hal.gravity.marcella-authority": ("held", "", N206, "26158-26190", "As told, and the record says there is one witness.", ""),
    "hal.term.exegesis-as-practiced-authority": ("faulty", "minor", N206, "26162-26180", "Marcella is put in Jerome's 'former household'. She had her own house, and he visited it.", "",
        "at least one woman in his former household kept the standing his teaching had helped establish", "she never came to see me that she did not ask me some question", "at least one woman of that circle kept such a standing in her own house"),
    "hal.term.matrona": ("held", "", N206, "Letters 108 and 127", "Rank and wealth are as Jerome gives them, and labelled as his report.", ""),
    "hal.term.origenism": ("faulty", "minor", "records/hal/source/hal.source.jerome-augustine-letters.md; records/hal/source/hal.source.augustine-letters.md", "whole records", "This is not the only quarrel with both sides in their own words. Jerome's quarrel with Augustine has both too.", "",
        "Uniquely in this world's record, both sides survive in their own words", "", "Here both sides survive in their own words"),
    "hal.term.praefatio": ("faulty", "minor", N206, "46567-47150", "The prefaces to the translations attack 'detractors' and 'mad dogs' but name no critic that I found. The edition also says that several books have no preface.", "",
        "real critics, often naming them ... against named critics", "the mad dogs who bark and rage against me", "an argument addressed to real critics, whom the prefaces to the translations do not name"),
    "hal.term.scriptorium": ("faulty", "minor", N206, "47122-47126", "The record treats organized copying as a guess from the amount of work. Jerome himself speaks of his secretaries and copyists and who paid for them.", "",
        "this stays an inference from the work's own scale, not a documented fact", "you support my secretaries and copyists", "No text names a copying room. But Jerome does speak of his secretaries and copyists, and he thanks friends for supporting them."),
    "pahc.contested.didache-dating": ("not_checkable", "", "", "", "It rests on modern scholars whose books are not in the Library.", ""),
    "pahc.demo.honest-limit-material-remains": ("faulty", "minor", A1, "29302-29312", "It leaves out the one address in the world's own texts. A candidate exists.", "W1c-033"),
    "pahc.demo.identity-collision-someone-like-me": ("held", "", T + "anf07_lactantius-apostolic-constitutions-didache-liturgies.xml", "Didache 4.2; 7.1", "As told.", ""),
    "pahc.figure.ignatius": ("held", "", A1, "the seven letters, shorter version", "The journey is as told. The dating views rest on modern scholars.", ""),
    "pahc.figure.pliny": ("held", "", N201, "19504 and the note there", "As told.", ""),
    "pahc.force.apostolic-testimony-inheritance": ("faulty", "major", A1, "Ephesians 11, both versions", "It says that losing the eyewitnesses was a crisis and that the urgency was not mainly about the end. No source is given for either. Ignatius writes that the last times have come, and the record does not say so.", "",
        "this inheritance is why losing the eyewitness generation was a crisis. ... It was not mainly an urgency about the world ending soon.", "The last times are come upon us.", "We read the push to gather authority as an answer to the loss of the eyewitnesses. That is an interpretation. Ignatius also wrote that the last times had come."),
    "pahc.force.selective-canonization": ("faulty", "major", T + "anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml; " + A1, "Hermas, whole work; 1 Clement; the letters of Ignatius", "It says that the Roman material, Hermas above all, is thinner than the Ignatian. Hermas alone is several times longer than the seven letters. The claim is used to support the record's own theory.", "",
        "The material from Rome, Hermas above all, is thinner than the Ignatian material from Antioch and Asia Minor.", "", "The Roman material is the longer. It stood less securely near the canon than Ignatius's letters did in the regard of later readers."),
    "pahc.force.systematic-theological-mode-elsewhere": ("held", "", A1, "24716; 1 Clement 44", "Hegesippus and Clement are as told.", ""),
    "pahc.story.one-eucharist-under-bishop": ("held", "", A1, "7497-7505; 8280-8304", "The quotations match, and the record says it is a reconstruction.", ""),
    "pahc.story.two-ways-catechumen": ("held", "", T + "anf07_lactantius-apostolic-constitutions-didache-liturgies.xml", "Didache 1-7", "Each step is in the text.", ""),
    "pahc.term.ministrae": ("held", "", N201, "19504 and the note there", "As told, with its limits.", ""),
    "pahc.term.two-ways": ("faulty", "minor", T + "anf07_lactantius-apostolic-constitutions-didache-liturgies.xml", "Didache 1-7", "It says the teaching was given household by household. The manual does not say where it was given.", "",
        "Taught household by household, adaptable to whoever is receiving it", "Having first said all these things, baptize", "Taught before baptism. The manual does not say where, or by whom."),
    "rzg.core.the-reformed-cities-zurich-and-geneva": ("faulty", "major", T + "herminjard_correspondance-des-reformateurs-t2-1527-1532-fra-lat_1868.txt", "17576-17640; also the letters listed at 24684, 24783 and 25119", "It says the men who began the two reforms had no contact. That is true of Zwingli and Calvin. But Farel, who preached reform at Geneva before Calvin, wrote to Zwingli in 1527, 1528 and 1531.", "",
        "Two cities began their reforms independently. The men who started them had no contact.", "Farellus Zuinglio, Christum Tiguri profitenti.", "Zwingli and Calvin never met. But William Farel, who preached reform at Geneva before Calvin came, had written to Zwingli."),
    "rzg.figure.beza": ("held", "", T + "calvin_letters-vol4_bonnet1858.txt", "9679", "His place at Geneva is attested. The 'sharper form' is a judgment about a work the Library does not hold.", ""),
    "rzg.figure.calvin": ("held", "", T + "calvin_institutes-christian-religion-vol1_beveridge1845.txt", "whole work", "As told.", ""),
    "rzg.force.counter-reformation-sustained-pressure": ("held", "", T + "francis-de-sales_oeuvres-t11-lettres-v1-1585-1598-fra_annecy1900.txt", "8174", "The college at Fribourg and the mission in the Chablais are attested. The record cites no source for either.", ""),
    "rzg.force.marburg-colloquy": ("faulty", "major", T + "book-of-concord_symbolical-books-evangelical-lutheran-church_jacobs1911.txt; " + T + "calvin-zurich-pastors_consensus-tigurinus-mutual-consent-sacraments_beveridge1844.txt", "the lines cited in W1c-052; 185-320", "It gives the question as a 'local' presence, the word Wittenberg refused. It also calls Marburg the 'direct trigger' of the agreement of 1549. The preface gives suspicion between the two churches as the reason.", "W1c-052",
        "whether Christ's body is present in the Supper in a local, bodily way ... the direct trigger, twenty years on, for the Consensus Tigurinus", "some remains of suspicion rooted in their heart", "The question was whether Christ's body is truly in the bread and wine. The quarrel over the Supper was still open twenty years later, when Zurich and Geneva made their own agreement."),
    "rzg.force.second-helvetic-confession-heidelberg-catechism": ("held", "", T + "schaff_second-helvetic-confession-heidelberg-catechism_1919.txt", "232-240", "Dates and origins are as told.", ""),
    "rzg.force.selective-reception-four-descendant-traditions": ("faulty", "major", "records/rzg/force/rzg.force.selective-reception-four-descendant-traditions.md", "description; the source list is empty", "It says that the size of the writings in this library also shapes what later churches inherited. What this library holds cannot have done that. It is rated Documented with no source.", "",
        "the same volume asymmetry that shapes what this construction can know about Zwingli versus Calvin is also what shapes which strand's own systematized doctrine the descendant traditions primarily inherit", "", "The Scottish Kirk, the Huguenots, the Dutch Reformed and the English Puritans received much of this teaching. How each chose what to keep is not traced here."),
    "rzg.force.transmission-author-gravity-genre-asymmetries": ("faulty", "major", T + "calvin_opera-omnia-vol10-pars-prior-fra-lat_baum-cunitz-reuss1871.txt", "1362; 1784-1850; 1945-1976", "It says the 1541 Ordinances are absent from the texts held. They are in the Library, and this world's core says so.", "",
        "the papers of daily church life are almost all absent from the texts we hold, for both cities alike. Those are the 1541 Ordinances and Geneva's own consistory registers.", "See W1c-046, 053.", "Geneva's church order of 1541 is among the texts we hold. The Consistory's own registers are not."),
    "rzg.term.disputation": ("held", "", T + "zwingli_selected-works_jackson1901.txt", "4440-4495", "Zwingli's offer to be taught better from Scripture is as told.", ""),
    "rzg.term.excommunication": ("faulty", "major", T + "calvin_letters-vol2_bonnet1858.txt", "20599-20700", "It speaks for both cities: 'we did not hand it to the magistrate'. Zurich did, and kept its own way in 1553.", "W1c-097",
        "We did not treat this lightly, and we did not hand it to the magistrate. A discipline that answered to shifting politics was no discipline at all to us.", "See W1c-097.", "At Geneva we did not hand it to the magistrate. At Zurich the council kept it."),
    "rzg.term.heads-of-agreement": ("faulty", "minor", T + "calvin-zurich-pastors_consensus-tigurinus-mutual-consent-sacraments_beveridge1844.txt", "644-985", "The twenty-six heads are there. The habit of citing them by number has no source.", "",
        "When we cited the Consensus, we used its Head numbers.", "", "The document is set out in numbered heads."),
    "rzg.term.mutual-consent": ("held", "", T + "calvin-zurich-pastors_consensus-tigurinus-mutual-consent-sacraments_beveridge1844.txt", "60-330", "Title, parties and purpose are as told.", ""),
    "witt.figure.luther": ("faulty", "minor", T + "luther_letters-of-martin-luther_currie1908.txt", "26626-26651", "It says Luther is directly attested only to June 1532. The world's own registered letters run to February 1546.", "",
        "Directly attested in this library's own sources from 31 October 1517 ... to 9 June 1532", "Letter to Katharina, 1 February 1546", "Directly attested in this library's own sources from 31 October 1517 to February 1546"),
    "witt.force.confessional-territorial-transformation": ("faulty", "minor", T + "book-of-concord_symbolical-books-evangelical-lutheran-church_jacobs1911.txt", "11286-11309; 17876", "'Antichrist' does give way to 'the Church of Rome' in the Confession of 1530. But the Apology and a later confessional text use 'Antichrist' again, and the record does not say so.", "",
        "The name \"Antichrist,\" used in the fighting writings, becomes \"the Church of Rome\" in the confession.", "the marks of Antichrist plainly agree with the kingdom of the Pope", "Add: The Apology and the later confessional texts take up the name Antichrist again."),
    "witt.gravity.promise-and-sign": ("held", "", T + "luther_works-v2-selected_jacobs-spaeth1916.txt", "7305-7344; 15694-15727", "The quotations match, and practice beyond Wittenberg is left open.", ""),
    "witt.story.household-catechism-lesson-typical-practice": ("held", "", T + "luther_large-catechism_bente-dau1921.txt; " + T + "luther_small-catechism_smith1994.txt", "the prefaces and the morning prayer", "Every step is prescribed in the text, and the record says it is not a report.", ""),
    "witt.term.assurance": ("held", "", T + "luther_large-catechism_bente-dau1921.txt", "3123", "The quotations match.", ""),
    "witt.term.free-will": ("faulty", "minor", T + "luther_bondage-of-the-will_cole1823.txt", "6699-6702; 15066; 15241", "A guard says that the world's texts do not carry teaching on predestination. The book it cites argues about predestination.", "",
        "a developed doctrine of predestination, which our texts do not carry", "Concerning predestination, I knew long ago", "a developed doctrine of predestination, which this entry does not give"),
    "witt.term.grace": ("held", "", T + "luther_small-catechism_smith1994.txt", "the first article", "The quotations match.", ""),
    "witt.term.sacrament-of-the-altar": ("held", "", T + "luther_large-catechism_bente-dau1921.txt", "Part V", "The quotations match, and Marburg is set aside openly.", ""),
    "witt.term.sects-and-new-spirits": ("faulty", "major", T + "enders_aus-dem-kampf-der-schwaermer-gegen-luther-with-muentzer-schutzrede-deu_niemeyer1893.txt", "1461-2507", "It says three times that the radicals' own account is not held. Müntzer's printed defence of 1524 is in the Library, and the map places it with this world.", "",
        "These names went to people whose own account we do not have.", "Thomas Müntzer, Hochverursachte Schutzrede (1524)", "These names went to people whose own account we do not give here. Thomas Müntzer printed his own defence in 1524."),
    "witt.term.the-devil": ("held", "", T + "luther_large-catechism_bente-dau1921.txt", "the preface", "The quotations match.", ""),
    "witt.term.the-keys": ("held", "", T + "luther_works-v2-selected_jacobs-spaeth1916.txt", "2384-2390", "The quotations match.", ""),
    "witt.term.the-two-governments": ("held", "", T + "luther_works-v2-selected_jacobs-spaeth1916.txt", "the second Wittenberg sermon", "Held as teaching. W1c-060 shows that practice did not keep the two apart.", ""),
}


def wilson(k, n, z=1.96):
    p = k / n
    c, h = p + z * z / (2 * n), z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return [round(100 * (c - h) / (1 + z * z / n)), round(100 * (c + h) / (1 + z * z / n))]


def main():
    draw = json.loads((HERE / "random-sample.json").read_text(encoding="utf-8"))
    ids = [r for w in draw["worlds"].values() for r in w["sample"]]
    if set(ids) != set(R):
        raise SystemExit(f"sample and results differ: {set(ids) ^ set(R)}")
    with open(HERE / "random-sample-results.jsonl", "w", encoding="utf-8") as fh:
        for i in ids:
            v = R[i]
            fh.write(json.dumps({"record_id": i, "verdict": v[0], "severity": v[1], "source_file": v[2], "source_lines": v[3], "note": v[4], "repeats": v[5]}, ensure_ascii=False) + "\n")
    out = {}
    for w, d in draw["worlds"].items():
        v = [R[i] for i in d["sample"]]
        out[w] = {"pool": d["pool"], "sample": len(v), "any_fault": sum(x[0] == "faulty" for x in v), "serious_fault": sum(x[1] in ("major", "blocking") for x in v),
                  "not_checkable": sum(x[0] == "not_checkable" for x in v)}
    tot = {k: sum(o[k] for o in out.values()) for k in ("pool", "sample", "any_fault", "serious_fault", "not_checkable")}
    n = tot["sample"]
    for k in ("any_fault", "serious_fault"):
        tot[k + "_percent"] = round(100 * tot[k] / n)
        tot[k + "_95_percent_range"] = wilson(tot[k], n)
        tot[k + "_percent_weighted_by_pool"] = round(100 * sum(o["pool"] * o[k] / o["sample"] for o in out.values()) / tot["pool"])
    (HERE / "random-sample-rate.json").write_text(json.dumps({"seed": draw["seed"], "worlds": out, "all": tot}, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"worlds": out, "all": tot}, indent=0))


if __name__ == "__main__":
    main()
