PD = "public-domain"
A1 = "cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml"


def src(sid, locus):
    return {"source_id": sid, "locus": locus, "license": PD}


def f(rid, claim, problem, typ, sev, file, lines, passage, support="", conflict="", wording="", conf="Documented", unc="", dep="", **kw):
    return dict(record_id=rid, original_claim=claim, problem=problem, defect_type=typ, severity=sev, source_file=file, source_lines=lines,
                source_passage=passage, supporting_evidence=support, conflicting_evidence=conflict, proposed_wording=wording or "See candidate.",
                confidence=conf, remaining_uncertainty=unc, dependencies=dep, **kw)


_ACTA = "How close the text is to the court's own record is debated; the corpus map marks it 'provisional'. It is an anonymous account written by Christians."
_MAP = "cic/corpus-map/post-apostolic-house-church.yaml:1949-1958 maps the Martyrdom of Justin to this world as role tradition; no record cites it."

FINDINGS = [
    f("pahc.limit.enslaved-voices", "What an enslaved sister or brother made of our teaching, or of our meal, no text of ours tells in their own voice.",
      "The account of Justin's trial in Rome (about 165) gives a statement by Euelpistus, 'a servant of Caesar': he is a Christian, freed by Christ, and he learned the faith from his parents in Cappadocia. The text is mapped to this world and no record uses it.",
      "false absence claim on slavery", "blocking", A1, "29328-29331; 29343-29346",
      "Euelpistus, a servant of Cæsar, answered, “I too am a Christian, having been freed by Christ; and by the grace of Christ I partake of the same hope.”",
      _MAP, "'Servant of Caesar' is the translator's phrase for a slave of the imperial household.", unc=_ACTA,
      dep="Needs the new source record pahc.source.martyrdom-of-justin (candidate supplied). pahc.witness.what-we-never-settled and the thinness field of the world core repeat the claim."),
    f("pahc.limit.enslaved-voices", "Our instruction spoke to them directly, in the same breath as everyone else.",
      "This says that instruction was given and leaves out what it was. The Didache tells enslaved people to be subject to their masters 'as to a type of God'. Ignatius tells Polycarp that they should not long to be freed at the church's expense.",
      "omission that changes meaning", "major", "cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml", "12832-12838",
      "And ye bondmen shall be subject to your masters as to a type of God, in modesty and fear.",
      A1 + ":8709-8714 (Ignatius to Polycarp 4, shorter version): 'Let them not wish to be set free [from slavery] at the public expense'.",
      "The Didache also warns masters not to command in bitterness, because both hope in the same God. The candidate gives that too."),
    f("pahc.limit.womens-own-words", "What we cannot show you is a sentence any woman of ours wrote or spoke in her own words, saved in her own words.",
      "The same trial account gives one sentence spoken by a woman, Charito. This world's own fragments against the New Prophecy also quote a saying of Maximilla, whom this world calls a neighbor.",
      "false absence claim", "blocking", A1, "29326-29328",
      "Rusticus the prefect asked the woman Charito, “What say you, Charito?” Charito said, “I am a Christian by the grace of God.”",
      _MAP + " Maximilla: cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml:29849-29852.",
      "Both reach us in texts written by men; Maximilla's comes through an opponent.", unc=_ACTA, dep="pahc.source.martyrdom-of-justin"),
    f("pahc.limit.material-remains", "what our houses really looked like - we hold none of that.",
      "True of the look of a house, but the record says nothing of the one address the texts give. Asked where he met his followers, Justin said he lived above one Martinus, at the Timiotinian Bath, and knew of no other meeting than that one.",
      "evidence omitted", "major", A1, "29302-29312",
      "I live above one Martinus, at the Timiotinian Bath; and during the whole time (and I am now living in Rome for the second time) I am unaware of any other meeting than his.",
      _MAP, "In the same answer Justin says Christians meet 'where each one chooses and can'.", unc=_ACTA + " The bath has not been located.",
      dep="pahc.source.martyrdom-of-justin; pahc.demo.honest-limit-material-remains is corrected with it."),
    f("pahc.demo.identity-collision-divorce", "On whether someone divorced still belonged among us - our own texts do not say.",
      "Justin's Second Apology opens with exactly this case. A Christian woman in Rome gave her dissolute husband a bill of divorce, and he denounced her as a Christian. Justin takes her side and calls her teacher a lover of truth.",
      "false absence claim", "blocking", A1, "16768-16805",
      "gave him what you call a bill of divorce, and was separated from him. ... when she had gone from him without his desire, brought an accusation against her, affirming that she was a Christian.",
      "cic/corpus-map/post-apostolic-house-church.yaml:1860-1886 maps the Second Apology as role tradition; no record cites it.",
      "Her friends first urged her to stay. Hermas, Mandate 4, still forbids marrying again, and Justin says nothing about her remarrying.",
      dep="Needs the new source record pahc.source.justin-second-apology (candidate supplied). pahc.witness.outside-our-community should carry the case too."),
    f("pahc.demo.lament-suffering", "We will not tell you why God allows such suffering. We were never given that answer ourselves.",
      "Justin raises this very question and says he will answer it: why believers suffer if God is their helper. He blames fallen angels and demons, and human free choice, and says God holds back the end for the sake of the Christians.",
      "false absence claim", "blocking", A1, "16917-16939; 16979-17002",
      "But if this idea take possession of some one, that if we acknowledge God as our helper, we should not, as we say, be oppressed and persecuted by the wicked; this, too, I will solve.",
      "Second Apology 5 and 7.", "It is one teacher's answer. The candidate gives it as his and does not press it on a person in grief.",
      dep="pahc.source.justin-second-apology"),
    f("pahc.witness.god-and-argument", "no gathering of ours ever met to settle a question about God's own nature. We did not put the question that way. ... none is about the nature of God",
      "Two cases near the end of this window contradict it. Victor of Rome (about 189-199) cut off Theodotus for teaching that Christ was only a man. At Smyrna the elders twice summoned Noetus before the church and expelled him for teaching that Christ was the Father himself.",
      "false universal negative", "major", "cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml", "32076-32078; 32190-32192",
      "Victor, knowing well that he cut off from communion Theodotus, the cobbler",
      "cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml:23116-23175 (Hippolytus, Against Noetus 1): 'the blessed presbyters ... summoned him before the Church, and examined him ... they expelled him from the Church'.",
      "The date of Noetus is disputed: the volume's note cites Epiphanius for about 245, and Hippolytus says only 'not very long ago'. Theodotus falls inside the window.",
      unc="Whether Noetus's trial falls before 200.",
      dep="The world core's caution that no doctrine-deciding council falls in this window should be read again beside these cases. Other sentences in this record were not assessed. Needs the new source record pahc.source.hippolytus-against-noetus (candidate supplied); the Library's corpus map does not yet place that work in this world."),
    f("pahc.witness.what-we-never-settled", "So we cannot be sure that even one enslaved voice is among those you hear.",
      "Contradicted by Euelpistus's statement in the account of Justin's trial.", "false absence claim on slavery", "major", A1, "29328-29331",
      "Euelpistus, a servant of Cæsar, answered, “I too am a Christian, having been freed by Christ", "", "", unc=_ACTA, dep="pahc.source.martyrdom-of-justin"),
    f("pahc.witness.hard-texts", "this comes from one community's own manual, and nothing tells us how far it reached",
      "The same record's positions say the Epistle of Barnabas gives the same Two Ways in its own words, 'so the teaching reached beyond that one community'.",
      "contradiction inside a record", "minor", "records/pahc/doctrinal_witness/pahc.witness.hard-texts.md", "positions[2]",
      "The Epistle of Barnabas gives the same Two Ways in its own words, so the teaching reached beyond that one community. How far, we cannot say.",
      "pahc.term.two-ways says the same.", ""),
    f("pahc.limit.assurance-and-the-dead", "How the time between death and that day is spent, we cannot lay out.",
      "Justin does say something: in Dialogue 5 the old man tells him that the souls of the good stay in a better place and those of the wicked in a worse, waiting for the judgment. The record itself lists this passage as in the Library and not yet read.",
      "evidence omitted", "minor", A1, "17742-17747",
      "The souls of the pious remain in a better place, while those of the unjust and wicked are in a worse, waiting for the time of judgment.",
      "", "The words are the old man's, which Justin adopts. Dialogue 80 was removed from this record on purpose and is not reopened here.",
      wording="Justin wrote that he was taught that the souls of the good wait in a better place, and the souls of the wicked in a worse, until the judgment.",
      known_or_new="known"),
]


def srcrec(sid, author, work, edition, citation, lines, shelf, note, register="emic", state="Documented"):
    r = {"id": sid, "world_id": "post-apostolic-house-church", "record_type": "source", "schema_version": 2, "status": "draft", "register": register, "canon_cells": [],
         "confidence": {"citation_specificity": "A", "verification_state": "verified-direct", "evidentiary_weight": "corroborating", "formation_confidence": state, "divergence_note": note},
         "sources": [], "author": author, "work": work, "edition": edition, "citation": citation, "kind": "vendored"}
    if shelf:
        r["shelf_row"] = shelf
    r.update(rights_status=PD, attribution_status="attributed", discovery_channel="overnight claim check, 2026-12-25", external_ids={})
    return {"new": r, "body": f"Contents opened at {lines}.\n"}


_VOL = "Ante-Nicene Fathers vol. 1 (1885), vendored as " + A1
_EUEL = ("One enslaved man does speak. When Justin was tried at Rome, the judge questioned those with him. Euelpistus, a slave of Caesar's household, answered that he too was a Christian. "
         "He had been freed by Christ, he said, and shared the same hope. He had learned it from his parents, in Cappadocia.")
_BATH = ("One address we can give you. When Justin was tried at Rome, the judge asked where he met his followers. He said he lived above a man named Martinus, at the Timiotinian Bath, and knew of no other meeting but that one.")

CANDIDATES = {
    "pahc.source.martyrdom-of-justin": srcrec(
        "pahc.source.martyrdom-of-justin", "Anonymous Christian account of the trial of Justin and his companions before the prefect Rusticus",
        "The Martyrdom of the Holy Martyrs Justin, Chariton, Charites, Paeon, and Liberianus (trial at Rome, about 165)", _VOL + ", trans. M. Dods, file lines 29252-29420",
        "The Martyrdom of Justin and his companions, trans. Marcus Dods, Ante-Nicene Fathers vol. 1 (1885)", "file lines 29252-29400",
        "anf01_apostolic-fathers-justin-irenaeus--the-martyrdom-of-justin-martyr", "How near the text stands to the court's own record is debated. It was written and kept by Christians.", state="Widely Accepted"),
    "pahc.source.justin-second-apology": srcrec(
        "pahc.source.justin-second-apology", "Justin Martyr", "The Second Apology: chapters 2 (the woman who left her husband), 5 and 7 (why believers suffer)", _VOL + ", file lines 16718-17030",
        "Justin Martyr, The Second Apology, Ante-Nicene Fathers vol. 1 (1885)", "file lines 16760-17030", "anf01_apostolic-fathers-justin-irenaeus--the-second-apology", None),
    "pahc.source.hippolytus-against-noetus": srcrec(
        "pahc.source.hippolytus-against-noetus", "Hippolytus of Rome (attributed)", "Against the Heresy of One Noetus, ch. 1",
        "Ante-Nicene Fathers vol. 5, vendored as cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, file lines 23112-23175",
        "Hippolytus, Against the Heresy of One Noetus, Ante-Nicene Fathers vol. 5", "file lines 23112-23200", None,
        "A hostile account, written in the third century. The date of the events at Smyrna is disputed.", register="etic", state="Contested"),
    "pahc.limit.enslaved-voices": {
        "edits": [
            ("statement", "Enslaved people were among us. Our instruction spoke to them directly, in the same breath as everyone else.",
             "Enslaved people were among us. One of our manuals told them to obey their masters as an image of God, and told masters not to command them in bitterness, since both hoped in the same God. Ignatius wrote that they should not be despised. He also wrote that they should not ask to be freed at the church's expense."),
            ("statement", "Of their own words we have almost none. One of us, Hermas, says the man who raised him sold him to Rhode in Rome, though another copy of his text says the man sold a young woman. What an enslaved sister or brother made of our teaching, or of our meal, no text of ours tells in their own voice.",
             "Of their own words we have almost none. " + _EUEL + " One of us, Hermas, says the man who raised him sold him to Rhode in Rome, though another copy of his text says the man sold a young woman. Of our meal, no enslaved sister or brother tells us anything."),
            ("why_sources_cannot_answer", "This world's evidentiary base contains no text by anyone writing as an enslaved person:",
             "One enslaved man's spoken answers stand in the Martyrdom of Justin (Euelpistus, anf01 lines 29328-29346), an account written by others. This world's evidentiary base contains no text by anyone writing as an enslaved person:"),
            ("why_sources_cannot_answer", "and - the only enslaved members described from outside - as Pliny's", "and, described from outside, as Pliny's"),
            ("use_note", "but almost nothing is in an enslaved person's own voice.", "and only Euelpistus's short answers at Justin's trial are given as an enslaved person's own words."),
            ("use_note", "words spoken or written by any enslaved person", "words of any enslaved person beyond Euelpistus's answers at Justin's trial"),
        ],
        "sources": [src("pahc.source.martyrdom-of-justin", "ch. 3 (anf01 lines 29328-29346), Euelpistus's answers"),
                    src("pahc.source.didache", "4.10-11 (anf07 lines 12831-12838), masters and enslaved people"),
                    src("pahc.source.ignatius-letters", "To Polycarp 4, shorter version (anf01 lines 8709-8714)")]},
    "pahc.limit.womens-own-words": {
        "edits": [
            ("statement", "What we cannot show you is a sentence any woman of ours wrote or spoke in her own words, saved in her own words. Every woman you will meet in our letters arrives through a man's pen.",
             "Of a woman's own words we can show you one sentence. When Justin was tried at Rome, the judge asked a woman with him, Charito, what she had to say. She answered, 'I am a Christian by the grace of God.' The judge condemned all who would not sacrifice. No writing by a woman of ours can we give you. Every other woman you will meet in our letters arrives through a man's pen."),
            ("why_sources_cannot_answer", "No female-authored text exists anywhere in this world's evidentiary base; every named or titled woman (the greeted household leaders, the ministrae of Pliny Ep. 10.96) is attested exclusively in male-authored letters, orders, and reports.",
             "No text written by a woman is cited in any record of this world. One woman's spoken answer stands in the Martyrdom of Justin (Charito, anf01 lines 29326-29328). A saying of Maximilla, of the New Prophecy, is quoted by an opponent in Eusebius, Church History V.16 (npnf201 lines 29849-29852). Every other named or titled woman is told of only by men."),
            ("why_sources_cannot_answer", "only their own surviving words are absent.", "only their own writing is absent."),
            ("use_note", "but never in a sentence of their own, only through men's writing.", "and only Charito's one answer at Justin's trial is given as a woman's own words."),
            ("use_note", "a sentence written or spoken by a woman in her own words", "a woman's own words beyond Charito's one answer"),
        ],
        "sources": [src("pahc.source.martyrdom-of-justin", "chs. 3 and 5 (anf01 lines 29326-29328, 29393-29400), Charito's answer and the sentence on all who refused")]},
    "pahc.limit.material-remains": {
        "edits": [("statement", "What we left behind is letters.", _BATH + "\nWhat we left behind is letters.")],
        "sources": [src("pahc.source.martyrdom-of-justin", "ch. 2 (anf01 lines 29302-29312)")]},
    "pahc.demo.honest-limit-material-remains": {
        "edits": [("exchange", "What we left behind is letters.", _BATH + " What we left behind is letters.")],
        "sources": [src("pahc.source.martyrdom-of-justin", "ch. 2 (anf01 lines 29302-29312)")]},
    "pahc.demo.identity-collision-divorce": {
        "edits": [("exchange", "On whether someone divorced still belonged among us - our own texts do not say.",
                   "On whether someone divorced still belonged among us, Justin tells of one case at Rome. A woman became a Christian and tried to win her husband away from a dissolute life. Her friends urged her to stay, and she did. When he grew worse, she gave him a bill of divorce and left. He then accused her of being a Christian. Justin takes her side and does not say she did wrong. He does not say whether she married again.")],
        "sources": [src("pahc.source.justin-second-apology", "ch. 2 (anf01 lines 16768-16812)")]},
    "pahc.demo.lament-suffering": {
        "edits": [("exchange", "We will not tell you why God allows such suffering. We were never given that answer ourselves. What we can tell you",
                   "We will not hand you a reason for your own suffering. One of us, Justin, did try to answer. If God helps us, people asked, why are we hunted? He said that evil came from angels who fell and from the demons, and from the choices people make freely. God, he said, is holding back the end for now. Whether that would comfort you, we do not know. What we can also tell you")],
        "sources": [src("pahc.source.justin-second-apology", "chs. 5 and 7 (anf01 lines 16914-16939, 16976-17007)")]},
    "pahc.witness.god-and-argument": {
        "edits": [
            ("text", "But if you are asking what we argued about among ourselves, no gathering of ours ever met to settle a question about God's own nature. We did not put the question that way. Most of what we argued about,",
             "But if you are asking what we argued about among ourselves, for most of our years it was not God's own nature. Most of what we argued about,"),
            ("text", "Near the very end of our own time, churches in Asia did meet",
             "Late in our time, people did begin to argue over who Christ is. Victor, bishop of Rome, cut off Theodotus, a leather worker, who taught that Christ was only a man. At Smyrna the elders put out Noetus, who taught that Christ was the Father himself. We cannot be sure that this fell within our years. Near the very end of our own time, churches in Asia did meet"),
            ("text", "It was not about what God is.", "That meeting was not about what God is."),
            ("positions", "No gathering of ours ever met to decide a question about God's own nature. That was not a question we put that way. What this world argued about most,",
             "For most of our years we did not argue about God's own nature. Late on, that changed. Victor of Rome cut off Theodotus, who taught that Christ was only a man. The elders of Smyrna put out Noetus, who taught that Christ was the Father. What this world argued about most,"),
            ("tensions", "and none is about the nature of God as those later debates framed it. This record does not manufacture a doctrinal dispute this world's own texts do not actually contain, and it does not claim gatherings of any kind were unknown to this world - only that none of them decided a question about God's own nature.",
             "and only the cases of Theodotus and Noetus, at the very end or just past it, touch what those later debates were about."),
            ("use_note", "but no gathering decided a question about the nature of God.", "and only late, over Theodotus and Noetus, over who Christ is."),
            ("use_note", "a claim that any gathering in this world decided a question about God's nature", "a claim that Noetus's case can be dated within these years"),
            ("use_note", "a claim that this world argued over how Christ and the Father are one", "a claim that the arguments over Theodotus or Noetus settled what the church taught"),
        ],
        "sources": [src("pahc.source.eusebius-historia-ecclesiastica", "5.28.2-6 (npnf201 lines 32076-32192), Victor and Theodotus"),
                    src("pahc.source.hippolytus-against-noetus", "ch. 1 (anf05 lines 23116-23175), the elders and Noetus")]},
    "pahc.witness.what-we-never-settled": {
        "edits": [
            ("text", "So we cannot be sure that even one enslaved voice is among those you hear.", "So we cannot be sure of him. " + _EUEL),
            ("use_note", "a claim that our texts carry the voices of the poor, enslaved, or untaught members", "a claim that our texts carry more than a few words from the poor, enslaved, or untaught members"),
        ],
        "sources": [src("pahc.source.martyrdom-of-justin", "ch. 3 (anf01 lines 29328-29346)")]},
    "pahc.witness.hard-texts": {
        "edits": [("text", "this comes from one community's own manual, and nothing tells us how far it reached.",
                   "this comes from one community's own manual. The Epistle of Barnabas teaches the same two ways, so it reached further than that one place. How far, we cannot say.")]},
    "pahc.limit.assurance-and-the-dead": {
        "edits": [
            ("statement", "How the time between death and that day is spent, we cannot lay out.",
             "Justin wrote what he was taught about the time between. The souls of the good wait in a better place, and the souls of the wicked in a worse, until the judgment. We have no fuller account."),
            ("why_sources_cannot_answer", "Vendored but not yet recorded: Justin, Dialogue 5, which argues the soul is not immortal in its own nature, and Hermas, Similitudes 9.16, which has the apostles preaching to the dead. Neither is used here because neither has been read for this record.",
             "Justin, Dialogue 5 (anf01 lines 17735-17747) is read and used for the waiting souls; the same chapter argues that the soul is not immortal in its own nature. Hermas, Similitudes 9.16, which has the apostles preaching to the dead, is vendored and not used."),
        ],
        "sources": [src("pahc.source.justin-dialogue", "ch. 5 (anf01 lines 17735-17747)")]},
}


def ok(item, claims, file, lines, note):
    return dict(item=item, claims_checked=claims, source_file=file, source_lines=lines, note=note)


CORRECT = [
    ok("pahc.demo.center-jesus-as-god", "Justin's order of Father, Son and Spirit; no settled account", A1, "", "Read against the wording of the record's own quotes only; status examined."),
    ok("pahc.contested.ignatius-dating", "the three positions on the letters are kept apart", "", "", "A model of an honest contested record. It rests on scholarship not in the Library and says so. status examined."),
    ok("pahc.limit.assurance-and-the-dead (Polycarp and Clement)", "the faithful dead with the Lord; the rising still to come", A1, "2124-2127; 3489-3492", "Lines as cited in the record; only the sentence on the time between is changed."),
]
