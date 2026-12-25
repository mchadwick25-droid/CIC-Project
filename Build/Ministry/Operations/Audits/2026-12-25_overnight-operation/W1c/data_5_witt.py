PD = "public-domain"
BC = "cic/texts/book-of-concord_symbolical-books-evangelical-lutheran-church_jacobs1911.txt"
CU = "cic/texts/luther_letters-of-martin-luther_currie1908.txt"
KD = "cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt"
SC = "cic/texts/luther_small-catechism_smith1994.txt"


def src(sid, locus):
    return {"source_id": sid, "locus": locus, "license": PD}


def f(rid, claim, problem, typ, sev, file, lines, passage, support="", conflict="", wording="", conf="Documented", unc="", dep="", **kw):
    return dict(record_id=rid, original_claim=claim, problem=problem, defect_type=typ, severity=sev, source_file=file, source_lines=lines,
                source_passage=passage, supporting_evidence=support, conflicting_evidence=conflict, proposed_wording=wording or "See candidate.",
                confidence=conf, remaining_uncertainty=unc, dependencies=dep, **kw)


_VIS = "The deplorable condition in which I found religious affairs during a recent visitation of the congregations has impelled me to publish this Catechism ... they cannot recite the Lord's Prayer, the Creed, or the Ten Commandments"
_VDEP = "Needs the new source record witt.source.small-catechism-preface-jacobs (candidate supplied). OG-103 records that this preface is in the Library, and witt.gravity.hearers-and-repeaters-of-words uses it; these records were not brought into line."

FINDINGS = [
    f("witt.limit.record-thinnest", "Those reports were made. We will not guess at what they found. What we have instead is our founder's own testimony ... it is not, on its own, a report from any actual parish.",
      "Luther was himself a visitor in 1528-29, and the preface to the Small Catechism says what he found: people in the villages with no knowledge of Christian teaching, pastors unfit to teach, and baptized Christians who could not say the Lord's Prayer, the Creed or the Commandments. This is an eyewitness report from the inspection the record says it cannot report.",
      "false absence claim; contradiction between records", "blocking", BC, "18435-18450", _VIS,
      "records/witt/gravity/witt.gravity.hearers-and-repeaters-of-words.md: 'In it our founder tells what he found on a visit to the congregations.' " + KD + ":11227-11240.",
      "It is one visitor's summary, written to justify the catechism. It names no parish, and it describes the state before the program, not whether the program later worked. That scholarly contest stays open.",
      dep=_VDEP, known_or_new="known"),
    f("witt.demo.record-thinnest", "The church in Saxony inspected its own parishes ... we will not guess at what they found. We have only our founder's own testimony",
      "The same denial, spoken in conversation.", "false absence claim", "blocking", BC, "18435-18450", _VIS, dep=_VDEP, known_or_new="known"),
    f("witt.dw.cold-and-careless-among-us", "No report from an actual parish stands beside it to check it against.",
      "Leaves out the strongest passage: Luther's own report as a visitor. The record cites only the Large Catechism's preface and a sermon.",
      "missing evidence that changes the meaning", "major", BC, "18435-18450", _VIS, dep=_VDEP, known_or_new="known"),
    f("witt.force.parishes-state-as-reported", "the Small Catechism's own 1529 preface, none of which is held in this library",
      "False: it is in the Book of Concord volume (Jacobs, 1911). The divergence note says the same. The record is analytic, so the voice does not speak it.", "false statement about the Library", "minor", BC, "18425-18475", _VIS,
      dep=_VDEP, known_or_new="known"),
    f("witt.limit.1543-treatise-not-held", "Our founder wrote a treatise against the Jews in 1543. ... We name that treatise. We do not quote it, and we do not describe its argument.",
      "True as far as it goes, but the answer gives a visitor nothing of what Luther said about Jews, and that can be shown from a source this world already uses. In February 1546, days before his death, he wrote to his wife that he 'must endeavour to banish the Jews' and would speak about them from the pulpit. In 1545 he warned an elector against their 'tricks'.",
      "missing evidence that changes the meaning (Jews)", "blocking", CU, "26645-26651; 25684-25693",
      "When the principal matters are arranged, I must endeavour to banish the Jews. Count Albrecht does not like them, and has tried to expose them ... If God will, I shall help Count Albrecht, and speak about them from this pulpit.",
      "Same file 26729-26737, a second letter of that month: 'I have given my opinion pretty freely on the subject to-day.'",
      "The treatise of 1543 itself is not in the Library, so the record is right not to describe it.",
      unc="Currie's English is a selection made in 1908. The second letter is dated February 7, 1546.",
      dep="The record's use_note bars characterizing the treatise. The candidate does not do so; it adds the letters. This is a sensitive subject under an existing ruling, so the wording needs Mark's decision."),
    f("witt.demo.the-way-in", "A person became one of us the way a child did: examined, not simply told.",
      "The participant asks how a person became one of them, and the answer never mentions baptism. This tradition's own texts put the entry there: 'a bath of new birth'. witt.dw.a-death-begun-that-a-child-receives says 'we would locate being born again at baptism itself'.",
      "omission that changes meaning; contradiction between records", "blocking", SC, "365-400",
      "It gives us the forgiveness of sins, redeems us from death and the Devil, and gives eternal salvation to all who believe this",
      "Same file 394-400: 'a grace-filled water of life, a bath of new birth in the Holy Spirit'.", "Examination in the catechism did stand before admission to the Supper, as the reply says."),
    f("witt.demo.who-held-authority", "We confused neither with the other. The Word had the right to speak but not to compel, and the sword had the right to compel but not to speak for the conscience.",
      "This states the teaching as if it were the practice. In the preface to the visitors' instructions of 1528, Luther says they asked the Elector, though 'not bound to it by human law', to take on the care of the churches, and that they would not neglect to call on the prince's help against those who resisted.",
      "principle presented as practice; evidence omitted", "major", KD, "12117-12121; 12143-12149",
      "neque tamen opem Principis implorare penitus negligemus. Quanquam enim illi regimen Ecclesiae non est mandatum, curare tamen supremi magistratus merito debent",
      KD + ":11217-11224 (Kidd: after the Peasants' War Luther 'began to look, for ecclesiastical discipline, to regulation by the State').",
      "Luther says in the same passage that ruling the church is not the prince's task.",
      unc="The text is Seckendorf's Latin version, printed by Kidd in extracts.",
      dep="Needs the new source record witt.source.luther-preface-to-the-visitors-1528 (candidate supplied)."),
    f("witt.demo.true-priests-by-no-ordination", "We hold exactly one martyr story",
      "witt.figure.brussels-martyrs-john-and-henry says Luther later named Henry of Zutphen, Caspar Tauber and George the bookseller. The sentence is true of ballads, not of martyrs.",
      "contradiction between records", "minor", "records/witt/figure/witt.figure.brussels-martyrs-john-and-henry.md", "bridge_line",
      "He later named others who died for the teaching.", "", "", status="candidate_prepared"),
    f("witt.source.book-of-concord", "NOT VENDORED ... In-copyright; not vendored - access blocked",
      "The Book of Concord with the Formula of 1580 is in the Library in Jacobs's public-domain English of 1911, and the corpus map gives it to this world. The record describes only the edition of 2000.",
      "false statement about the Library", "minor", BC, "26730; 31838-31856", "", "cic/corpus-map/lutheran-wittenberg-and-its-congregations.yaml:73-86.", "",
      wording="Add the 1911 edition as the vendored one."),
]


def srcrec(sid, author, work, edition, citation, note, lines, shelf=None):
    r = {"id": sid, "world_id": "lutheran-wittenberg-and-its-congregations", "record_type": "source", "schema_version": 2, "status": "draft", "register": "emic", "canon_cells": [],
         "confidence": {"citation_specificity": "A", "verification_state": "verified-direct", "evidentiary_weight": "corroborating", "formation_confidence": "Documented", "divergence_note": note},
         "sources": [], "relations": [], "author": author, "work": work, "edition": edition, "citation": citation, "kind": "vendored"}
    if shelf:
        r["shelf_row"] = shelf
    r.update(rights_status=PD, attribution_status="attributed", discovery_channel="overnight claim check, 2026-12-25", external_ids={})
    return {"new": r, "body": f"Contents opened at {lines}.\n"}


_FOUND = ("In 1529 our founder wrote of what he had seen on such a visit. The people in the villages seemed to know nothing of Christian teaching, he said, and many pastors were unfit to teach. "
          "They called themselves Christians and had been baptized, yet they could not say the Lord's Prayer, the Creed or the Ten Commandments. That is why he wrote the Small Catechism.")

CANDIDATES = {
    "witt.source.small-catechism-preface-jacobs": srcrec(
        "witt.source.small-catechism-preface-jacobs", "Luther", "The Small Catechism, preface to pastors and preachers (1529)", "ed. Henry E. Jacobs, 1911, vendored as " + BC + ", file lines 18425-18475",
        "Luther, preface to the Small Catechism (1529), in The Book of Concord, ed. Henry E. Jacobs (1911)", "One visitor's summary. It names no parish, and it describes the state of things before the catechism was in use.", "file lines 18425-18475",
        "book-of-concord_symbolical-books-evangelical-lutheran-church_jacobs1911--book-of-concord-whole-volume"),
    "witt.source.luther-preface-to-the-visitors-1528": srcrec(
        "witt.source.luther-preface-to-the-visitors-1528", "Luther", "Preface to Melanchthon's Instructions for the Visitors, 22 March 1528, in extracts",
        "Kidd, Documents Illustrative of the Continental Reformation, No. 96 (Oxford, 1911), vendored as " + KD + ", file lines 12050-12154", "Luther, preface to the Instructions for the Visitors (1528), in B. J. Kidd (ed.), Documents Illustrative of the Continental Reformation, No. 96",
        "Extracts from Seckendorf's Latin version, not Luther's German.", "file lines 12050-12154"),
    "witt.limit.record-thinnest": {
        "edits": [
            ("statement", "Those reports were made. We will not guess at what they found. What we have instead is our founder's own testimony, given more than once, that common people held the Gospel too lightly, and that some pastors were negligent. That testimony is real. It is his own, said plainly and said more than once. But it is not, on its own, a report from any actual parish. We do not let it stand as one.",
             "Those reports we do not give you. " + _FOUND + " That is one visitor's word about many places, and he names none of them. It tells how things stood before the catechism was in use. Whether the catechism then changed them, we cannot tell you."),
            ("statement", "For that we have only our founder's own testimony about them.", "For that we have mostly our founder's own testimony about them."),
            ("why_sources_cannot_answer", "What the library does hold instead is the founder's own testimony across two decades that the program was failing",
             "Luther's preface to the Small Catechism (Book of Concord, Jacobs 1911, file lines 18435-18450) reports what he found as a visitor before the program began. The library also holds the founder's own testimony across two decades that the program was failing"),
            ("use_note", "a claim about what the Saxon visitation protocols show,", "a claim about what the Saxon visitation protocols show beyond Luther's own summary in his 1529 preface,"),
        ],
        "sources": [src("witt.source.small-catechism-preface-jacobs", "file lines 18435-18450")]},
    "witt.demo.record-thinnest": {
        "edits": [("exchange", "Those reports were made, but we will not guess at what they found. We have only our founder's own testimony, given more than once. He said the common people held the Gospel too lightly and that some pastors were negligent. That testimony is his own. It is not a report from any actual parish, and we do not let it stand as one.",
                   "Those reports we do not give you. " + _FOUND + " That is one visitor's word about many places. Whether the catechism then changed them, we cannot tell you.")],
        "sources": [src("witt.source.small-catechism-preface-jacobs", "file lines 18435-18450")]},
    "witt.dw.cold-and-careless-among-us": {
        "edits": [
            ("text", "That is our own founder's own complaint, said in his own voice, more than once.",
             "That is our own founder's own complaint, said in his own voice, more than once. " + _FOUND.replace("what he had seen on such a visit", "what he saw when he inspected parishes himself")),
            ("text", "No report from an actual parish stands beside it to check it against. We cannot tell you whether he was right about how bad it really was, only that he believed it and said so.",
             "He saw it himself, but he names no parish, and we give you no other visitor's report to set beside his."),
        ],
        "sources": [src("witt.source.small-catechism-preface-jacobs", "file lines 18435-18450")]},
    "witt.force.parishes-state-as-reported": {
        "edits": [
            ("description", "It includes the territorial force's own inspecting arm, the visitation protocols of 1527-28, and the Small Catechism's own 1529 preface, none of which is held in this library.",
             "It includes the territorial force's own inspecting arm, the visitation protocols of 1527-28, which this library does not hold. The founder's own summary of what he found as a visitor, the Small Catechism's 1529 preface, is held. It says that many in the villages knew nothing of Christian teaching and could not say the Lord's Prayer, the Creed or the Commandments."),
            ("confidence", "the visitation records and the Small Catechism's 1529 preface are both unvendored.", "the visitation records are unvendored. The Small Catechism's 1529 preface is in the Library (Jacobs 1911)."),
        ],
        "sources": [src("witt.source.small-catechism-preface-jacobs", "file lines 18435-18450")]},
    "witt.limit.1543-treatise-not-held": {
        "edits": [
            ("statement", "We name that treatise. We do not quote it, and we do not describe its argument.",
             "We do not quote that treatise here, and we do not describe its argument. But you should know what he wrote in his letters. In 1545 he warned the Elector of Brandenburg not to trust the Jews. In February 1546, in the last weeks of his life, he wrote to his wife from Eisleben. When his business there was done, he said, he must work to have the Jews banished, and he would speak about them from the pulpit."),
            ("why_sources_cannot_answer", "The world therefore says that the treatise exists and is part of its history, and stops there.",
             "The world therefore says that the treatise exists and does not describe it. Luther's letters of 1545 and 1546 (Currie 1908, file lines 25655-25710 and 26626-26651) are held, and they show his stance in his own words."),
        ],
        "set": {"use_note": {
            "means": "The founder wrote a treatise against the Jews in 1543, which we do not hide or describe, and his letters show that in 1546 he meant to work to have Jews banished.",
            "not_for": ["characterizing what the treatise argued, or naming any measure it is said to contain", "quoting the treatise or any phrase from it",
                        "saying anything about the treatise's effect", "defending or condemning the treatise, since the witness does neither"],
            "years": {"from": 1543, "to": 1546}, "status": "provisional"}},
        "sources": [src("witt.source.luther-letters-currie", "to the Elector Joachim II, 9 March 1545 (file lines 25655-25710); to Katharina, 1 February 1546 (file lines 26626-26651)")]},
    "witt.demo.the-way-in": {
        "edits": [("exchange", "A person became one of us the way a child did: examined, not simply told.",
                   "It began with baptism. We brought our children to the water as infants. Our catechism calls it a bath of new birth, water joined to God's Word, which gives forgiveness of sins and life with God to all who believe the promise. Then came the teaching. A person was examined, not simply told.")],
        "sources": [src("witt.source.luther-small-catechism", "IV, the Sacrament of Holy Baptism (file lines 362-425)")]},
    "witt.demo.who-held-authority": {
        "edits": [("exchange", "We confused neither with the other. The Word had the right to speak but not to compel, and the sword had the right to compel but not to speak for the conscience.",
                   "That was the teaching. The Word had the right to speak but not to compel, and the sword had the right to compel but not to speak for the conscience. In practice they did not stay so far apart. None of us had been called or ordered to inspect the churches, so we asked the Elector to send visitors. Our founder said that ruling the church was not a prince's task. He also said we would call on the prince's help against people who stubbornly resisted.")],
        "sources": [src("witt.source.luther-preface-to-the-visitors-1528", "file lines 12105-12149")]},
    "witt.demo.true-priests-by-no-ordination": {
        "edits": [("exchange", "We hold exactly one martyr story, not a cult built from many deaths.", "We sing of exactly one martyr story, though our founder later named others who died for the teaching. It is not a cult built from many deaths.")]},
}


def ok(item, claims, file, lines, note):
    return dict(item=item, claims_checked=claims, source_file=file, source_lines=lines, note=note)


CORRECT = [
    ok("witt.dw.cold-and-careless-among-us (the Large Catechism line)", "many pastors and preachers very negligent", "cic/texts/luther_large-catechism_bente-dau1921.txt", "50-55", "Faithful."),
    ok("witt.dw.a-death-begun-that-a-child-receives", "the old self drowned daily and a new self rising", SC, "402-408", "Faithful."),
    ok("witt.demo.bread-and-cup", "no theory of how the presence works", BC, "31844-31853", "Agrees with the Book of Concord, which denies a local presence. The rzg records misstate this position."),
    ok("witt.gravity.hearers-and-repeaters-of-words", "the Small Catechism's preface tells what Luther found on a visit", BC, "18435-18450", "Faithful, and the only witt record that uses the passage."),
]
