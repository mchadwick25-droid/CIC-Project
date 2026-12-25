KE, SC, PV, RS, BC, V4, CU, LM, V6 = ("witt.source.kidd-worms-1521-and-augsburg-1530", "witt.source.small-catechism-preface-jacobs", "witt.source.luther-preface-to-the-visitors-1528",
  "witt.source.reu-augsburg-collection", "witt.source.book-of-concord", "witt.source.philadelphia-edition-vols-iv", "witt.source.luther-letters-currie", "witt.source.luther-formula-missae", "witt.source.luther-preface-to-the-old-testament")
CUR = "cic/texts/luther_letters-of-martin-luther_currie1908.txt"
BOC = "cic/texts/book-of-concord_symbolical-books-evangelical-lutheran-church_jacobs1911.txt"
KID = "cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt"

def source(rid, author, work, edition, citation, note):
    return f'''---
id: {rid}
world_id: lutheran-wittenberg-and-its-congregations
record_type: source
schema_version: 2
status: draft
register: etic
canon_cells: []
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: corroborating
  formation_confidence: Documented
  divergence_note: null
sources: []
relations: []
author: {author}
work: "{work}"
edition: "{edition}"
citation: "{citation}"
kind: vendored
rights_status: public-domain
attribution_status: attributed
discovery_channel: overnight claim check, 2026-12-25
external_ids: {{}}
---
{note}
'''

NEW = {
 KE: source(KE, "B. J. Kidd (editor)", "Documents Illustrative of the Continental Reformation, Nos. 45 and 123: the Edict of Worms, 26 May 1521, and the Recess of Augsburg, 22 September 1530, in Latin extracts",
   f"Oxford, 1911, vendored as {KID}, file lines 6020-6127 and 17150-17230", "B. J. Kidd (ed.), Documents Illustrative of the Continental Reformation (Oxford, 1911), Nos. 45 and 123",
   "Opened at Nos. 45 and 123. Both are documents of the Emperor against this world, not its own voice."),
 V6: source(V6, "Martin Luther", "Preface to the Old Testament", "Works of Martin Luther, Philadelphia Edition, Vol. VI (1932), vendored as cic/texts/luther_works-v6-selected_various1932.txt, file lines 17440-17500",
   "Luther, Preface to the Old Testament, Works of Martin Luther, Vol. VI (Philadelphia, 1932)", "Opened at file lines 17468-17505."),
}

EDITS = {
 "witt.demo.someone-like-me": {
  "edits": [("But we did not drive anyone toward it by force.",
             "We said that no one can be forced to believe. But there was pressure. In 1529 our founder wrote that people who refused to learn should be kept from the Supper. Their parents and employers should give them no food or drink, and should warn them that the government would send such people out of the country.")],
  "sources": [(SC, f"{BOC}, lines 18510-18535")],
  "cg": ["must not threaten a visitor, or offer withheld food or banishment as something to copy"]},
 "witt.core.witt": {
  "edits": [("but we hold the weak inside by patience before we hold them inside by full knowledge, and none are driven anywhere by force.",
             "but we hold the weak inside by patience before we hold them inside by full knowledge. No one, we say, can be forced to believe. Yet our founder also wrote that those who refused to learn should be kept from the Supper and warned that the government would send them away.")],
  "cg": ["must not threaten a visitor, or offer exclusion or banishment as something to copy"]},
 "witt.dw.a-confession-answered-not-a-vote": {
  "edits": [("our library holds the Confession's own text and signatures, not a narrated account of the room", "this answer keeps to the Confession's own text and signatures"),
            ("We argued it from Scripture. It was never settled by a show of hands.",
             "We argued it from Scripture. It was never settled by a show of hands. But the Emperor did not leave it open. He declared our confession refuted, and gave our princes until the next April to say if they would come back."),
            ("we do not narrate the Diet's own proceedings as an eyewitness would -- we hold the Confession's own text and its signatures, not a description of the room, the Emperor's own reaction, or what was said aloud beyond the document itself",
             "we do not narrate the Diet's own proceedings as an eyewitness would -- people who were there wrote about the reading and about how the Emperor listened, and this answer does not give their reports")],
  "sources": [(KE, "No. 123, the Recess (file lines 17150-17230)"), (RS, "the Nuremberg delegates' letter, and Jonas and Brenz as the editor quotes them (file lines 31783-31830, 5268-5276)")]},
 "witt.dw.scripture-judges-every-other-voice": {
  "edits": [("The Genesis-as-science question is a genuine gap: no source anywhere in this world's library engages Genesis as a scientific or historical- origins question in the modern sense, and this record names that directly rather than guessing at an answer our own texts do not give.",
             "On Genesis, Luther's preface to the Old Testament and his Table Talk treat the first book of Moses as telling how the world was made. The modern argument from science about the earth's age is not taken up here."),
            ("our library gives no answer to that question at all", "this answer gives what our founder said of Genesis and does not enter that argument"),
            ("On Genesis read as a question of science, we have no answer to give. None of our texts takes up Genesis as a question about the age or origin of the natural world. They say nothing on it in either direction.",
             "On Genesis, we took the first book of Moses as telling how the world began. Our founder wrote that Moses teaches there how all creatures were made, and where sin and death came from. At table he is reported to have said that as God made it, so the world still stands. Your question about science and the age of the earth comes from a later time. We will not guess what he would have said to it."),
            ("we give no answer, either way, on whether Genesis should be read as science or as history of origins. None of our texts takes up that question at all",
             "we took the first book of Moses as telling how all creatures were made. We give no answer to the argument about science and the age of the earth"),
            ("the Genesis-as-science question is a complete gap in our own record, not a thin answer stretched to cover it; we name that directly rather than guess at what we might have said",
             "our founder lectured on Genesis for ten years, and those lectures are not among what we give here; we have only his preface and a saying at table, and we do not guess beyond them"),
            ("while Genesis-as-science goes unanswered.", "and took Genesis as telling how all creatures were made, without entering the argument from science.")],
  "sources": [(V6, "cic/texts/luther_works-v6-selected_various1932.txt, lines 17479-17500"), ("witt.source.luther-selections-from-the-table-talk", "cic/texts/luther_table-talk_bell1886.txt, lines 440-452")]},
 "witt.dw.true-priests-of-gods-own-making": {
  "edits": [("We have exactly one case.", "We tell one case in full. Our founder named others, among them Henry of Zutphen, burned in Holstein in 1524.")],
  "sources": [(V4, "Luther to the Christians at Bremen, on Henry of Zutphen (cic/texts/luther_works-v4-selected_various1931.txt, lines 8733-8745)")],
  "cg": ["must not present a chosen death as something for a visitor to copy"]},
 "witt.dw.the-household-we-can-describe": {
  "edits": [("Two letters of Luther's from 1530 say that young people were learning the catechism and praying. No household speaks for itself.",
             "Two letters of Luther's from 1530 say that young people were learning the catechism and praying. The one home we do see is our founder's own. His letters speak of his wife's Bible reading, of his small children, and of the beer she praised. That is one house, and not a common one. No ordinary household speaks for itself."),
            ("everything we can say about daily life describes what was commanded, not what was done -- and our own record cannot close that gap from the inside",
             "most of what we can say about daily life describes what was commanded, not what was done -- our founder's letters show his own home, and no ordinary one")],
  "sources": [(CU, f"{CUR}, lines 13090-13096, 14036-14073, 19196-19204, 26652-26653")]},
 "witt.figure.katharina-von-bora": {
  "edits": [("beyond the one recorded question - this library holds nothing else in her own voice", "beyond the two sayings others recorded - this library holds nothing written by her"),
            ("A student set it down, and it is the only sentence we hold spoken by a woman in her own voice.",
             "A student set it down. In one of his last letters Luther recalled something else she once said, about the little catechism: this book tells all about me.")],
  "sources": [(CU, f"Luther to Katharina, February 1546 ({CUR}, lines 26710-26722)")]},
 "witt.figure.melanchthon": {
  "edits": [("only the Confession's own institutional role is held", "say only what the Confession, the Apology, Luther's letters and the Table Talk tell of him, and name the Table Talk as others' notes"),
            ("Documented in this library only as the Augsburg Confession's own drafter, 1530; no vendored source held here gives any other date for him.",
             "Came to Wittenberg in August 1518 to teach Greek, at twenty-one, per the editor of Luther's letters; wrote the Augsburg Confession in 1530 and the Apology that defended it. No birth or death date is given here."),
            ("it set out the movement's teaching in one text.", "it set out the movement's teaching in one text. He then wrote the Apology that defended it. He had come to Wittenberg in 1518, a young man, to teach Greek. Many of Luther's letters are written to him.")],
  "sources": [(CU, f"letter of 31 August 1518 on his arrival, and the letters to him ({CUR}, lines 4146-4165, 834-2189 for the list)"), ("witt.source.melanchthon-apology-of-the-augsburg-confession", "whole work"),
              ("witt.source.luther-selections-from-the-table-talk", "his own sayings and Luther's praise of his letters (cic/texts/luther_table-talk_bell1886.txt, lines 1458-1475, 2748-2752, 3224-3228)")]},
 "witt.force.territorial-princely-force": {
  "edits": [("One piece is missing: this force's inspecting arm, which was the Saxon visitation of 1527-28 and Melanchthon's Instructions for the Visitors. We know it only through references to it. Our texts cover the Empire and the Saxon court, but not the parish.",
             "This force also had an inspecting arm, the Saxon visitation. In 1528 Melanchthon wrote the Instructions for the Visitors, and Luther wrote the preface. We have extracts of both. Luther says there that the Elector was asked to send the visitors out of Christian love. Ruling the church, he says, is not a prince's task. But he adds that we would call on the prince's help against people who stubbornly resisted. The visitors' own reports we do not give."),
            ("Melanchthon's Instructions for the Visitors of Parish Pastors -- the force's own 'inspecting arm' -- is not independently vendored anywhere in this library; disclosed here rather than cited as a source",
             "Melanchthon's Instructions for the Visitors of Parish Pastors, with Luther's preface, is in the Library in Latin extracts (Kidd No. 96)")],
  "sources": [(PV, f"{KID}, No. 96, lines 12050-12200")]},
 "witt.force.transmission-at-the-windows-edge": {
  "edits": [("The library ends at 1545 because it is built around the founder's writings, and his last prefaces are dated 1545.",
             "The library is built around the founder's writings. His last prefaces are dated 1545, and his last letters February 1546. The Book of Concord carries the confessional texts on to 1580."),
            ("released the Small Catechism into the public domain without its 1529 preface.", "released the Small Catechism into the public domain without its 1529 preface, which stands in Jacobs's Book of Concord of 1911."),
            ("Other things are missing: the parish, the women, the 1543 treatise, the Marburg boundary, and the service orders. They are all missing",
             "Other things are missing: the visitors' parish reports, the women's own writings, and the 1543 treatise. The Marburg reports and the service orders were missing when this world was first built, and are now in the Library. What is missing is missing")]},
 "witt.force.transmission-within-the-worlds-life": {
  "edits": [('the survivorship finding: "which forces threatened the community\'s literary output? On the evidence in hand, none did... What shaped survival was selection, not suppression"',
             "our books were attacked and outlived it. Luther wrote that his writings had been burned at Cologne and Louvain. The Edict of Worms ordered them burned throughout the Empire. What we hold today was shaped more by later choosing than by that burning")],
  "sources": [(CU, f"{CUR}, lines 5636-5638"), (KE, "No. 45, the Edict of Worms, article 31 (file lines 6097-6112)")]},
 "witt.gravity.german-for-the-people": {
  "edits": [("It lasts from 1520 to 1545, across registers and in both voices, but regionally it belongs to Wittenberg only. There is a single trace beyond it, in Prussia, from Polentz's letter.",
             "It lasts from 1520 to 1545, across registers and in both voices. What we tell of it is mostly Wittenberg's, but it reached much further. In 1526 our founder wrote that people everywhere were calling for German masses and services, and that everyone was making his own. Prussia is one trace of it, in Polentz's letter.")],
  "sources": [(LM, "the German Mass, Luther's own introduction, and the editors on earlier German masses (cic/texts/luther_works-v6-selected_various1932.txt, lines 8574-8590, 7050-7060)")]},
 "witt.gravity.household-catechism": {
  "edits": [("No visitation report, parish register, or lay witness tells that any household did it.", "No visitation report or parish register that we give tells that any household did it. The program had pressure behind it. In 1529 our founder wrote that people who refused to learn should be kept from the Supper and warned that the government would send them out of the country."),
            ("Our only report of how it was received is two letters of Luther's from 1530.", "Reports of how it was received are few. Two letters of Luther's from 1530 speak of young people learning it. In 1546 he recalled his wife saying that the little catechism told all about her.")],
  "sources": [(SC, f"{BOC}, lines 18510-18535"), (CU, f"{CUR}, lines 13717-13722, 26716-26717")],
  "cg": ["must not offer withheld food or banishment as something to copy"]},
 "witt.gravity.justified-by-faith-alone": {
  "edits": [("It persists from 1517 to 1531 in every kind of writing, but by the 1540s it thins to hymn and Table Talk only.",
             "It persists from 1517 to 1531 in every kind of writing. In the Smalcald Articles of 1537 it is still the first and chief article, of which nothing can be yielded. The Formula of Concord gives it a chapter again before our years close."),
            ("After 1531 it is carried only in hymn and Table Talk.", "After 1531 it is carried on in the later confessional articles, in hymn and in Table Talk."),
            ("traced from the 1517 disputation to 1531.", "traced from the 1517 disputation to the Formula of Concord.")],
  "set": {"years": "{from: 1517, to: 1580}"},
  "sources": [(BC, f"Smalcald Articles, Part II, Article I; Formula of Concord, chapter III ({BOC}, lines 15980-16010, 25412)")]},
 "witt.gravity.two-governments": {
  "edits": [("Under the territorial princes it changed direction three times: in 1520 the princes were summoned as priests, in 1523 came the limit of obedience, and in 1530 the princes stood as confessors.",
             "Under the territorial princes it changed direction four times. In 1520 the princes were summoned as priests. In 1523 came the limit of obedience. By 1528 the Elector had been asked to send visitors to inspect the churches, though our founder said that ruling the church was not his task. In 1530 the princes stood as confessors.")],
  "sources": [(PV, f"{KID}, No. 96, lines 12105-12149")]},
 "witt.gravity.vows-chastity-and-marriage": {
  "edits": [("It shaped the world through teaching and through the founder's own household, which we see only at one remove, through Kate. It lasts from 1520 to 1531 and on into the Table Talk of the 1530s and 1540s. By region, though, it reaches only Wittenberg and the knights of the Teutonic Order to whom our founder wrote.",
             "It shaped the world through teaching and through the founder's own household, which we see in his letters and at one remove in the Table Talk. He married Katharina, who had been a nun, in June 1525. It lasts from 1520 to 1531 and on into the Table Talk of the 1530s and 1540s. It was not only Wittenberg's. His letters tell of nine nuns who left their cloister, and of priests, monks and nuns marrying in Strassburg.")],
  "sources": [(CU, f"{CUR}, lines 8203-8210, 9000-9032, 9752-9760, 9774-9793")]},
 "witt.term.confession-and-absolution": {
  "edits": [("We treasure this practice. We never force it, and we never demand a full list of every sin.",
             "We treasure this practice. We refused the pope's law that forced it, and we never demand a full list of every sin. But no one came to the Supper among us without first being examined and absolved."),
            ("Before the Emperor: 'Private Absolution ought to be retained,'", "Before the Emperor: 'it is not usual to give the body of the Lord, except to them that have been previously examined and absolved'; 'Private Absolution ought to be retained,'"),
            ("kept as a treasure, never compelled and never requiring a full list of sins.", "kept as a treasure, freed from the pope's law and from a full list of sins, and asked for before the Supper.")],
  "sources": [("witt.source.melanchthon-augsburg-confession", "Article XXV (cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 905-915)")]},
 "witt.term.conscience": {
  "edits": [("It is not a guide that tells us right from wrong. It is a court that stands accused, then is set free.",
             "It is not first a guide that tells us right from wrong. It is a court that stands accused, then is set free. But our founder also said that his conscience would not let him desert the truth."),
            ("terrified by the Law, comforted by the promise, not a guide but a court.", "terrified by the Law, comforted by the promise, a court before it is a guide. A person must still not act against it."),
            ("Not a guide -- a court.", "A court first, not a guide."),
            ("terrified under the Law and set free by the promise, not a moral compass.", "terrified under the Law and set free by the promise, and only after that something a person must not act against."),
            ("conscience as an inner voice telling right from wrong, to be followed", "conscience as nothing more than an inner voice telling right from wrong")],
  "sources": [(CU, f"{CUR}, lines 4836-4839 (a letter before the debate with Eck), 15876-15881 (to the Elector)"), ("witt.source.reichstagsakten-worms-1521", f"the answer at Worms also stands in {KID}, lines 5945-5953; this world gives no wording of it")]},
 "witt.term.law-and-gospel": {
  "edits": [("It is never a topic of its own for us; it is the grammar in which faith, the Word, the catechism and the conscience are each spoken -- present everywhere we use it, nowhere taught as a subject by itself.",
             "In our first years it is not a topic of its own; it is the grammar in which faith, the Word, the catechism and the conscience are each spoken. Later it had to be argued. The Formula of Concord gives it a chapter, and calls the distinction 'an especially brilliant light'.")],
  "sources": [(BC, f"Smalcald Articles, Part III, Articles II and III; Formula of Concord, chapter V ({BOC}, lines 16560-16630, 26363-26425)")]},
 "witt.term.martyr": {
  "edits": [("A single hymn, a single register, in one translator's English -- the weakest evidentiary base of any term we hold.",
             "The word itself rests on one hymn, in one translator's English. Luther also praised these two men in a letter of 1523, and later wrote down the death of Henry of Zutphen, burned in 1524."),
            ("This ballad is our one statement of what a faithful life looks like under ultimate pressure.", "This ballad is our song of what a faithful life looks like under ultimate pressure."),
            ("we mean a ballad, our own one statement of faithfulness under ultimate pressure.", "we mean a ballad, our own song of faithfulness under ultimate pressure."),
            ("a broader account of persecution among the Wittenberg people, since only this one ballad is held", "a broader account of persecution among the Wittenberg people, which this entry does not give")],
  "sources": [(CU, f"to the Christians in the Netherlands, 1523 ({CUR}, lines 8300-8325)"), (V4, "The Burning of Friar Henry (cic/texts/luther_works-v4-selected_various1931.txt, lines 8733-8745, 8866 and following)")],
  "guards": ["a chosen death as something for a visitor to copy"]},
 "witt.term.pope-and-antichrist": {
  "edits": [("and the Apology states the plainest test: 'the Papacy also will be a part of the kingdom of Antichrist if it thus defends human services as justifying.'",
             "and the Apology states the plainest test: 'the Papacy also will be a part of the kingdom of Antichrist if it thus defends human services as justifying.' In the Smalcald Articles of 1537 the 'if' is gone, and the pope as head of the church is called Antichrist outright."),
            ("Do not hear 'Antichrist' as a fixed doctrine about the papal office in general, or the confessional courtesy as a retraction: we mean one adversary named in two pitches, with the sharpest test being conditional -- Antichrist's kingdom if human traditions are made to justify.",
             "Do not hear the confessional courtesy as a retraction, or 'Antichrist' as an insult to one bad pope: we mean one adversary named in two pitches. In 1531 the test was still conditional -- Antichrist's kingdom if human traditions are made to justify. By 1537 our articles said it of the pope's whole claim to rule the church."),
            ("'Antichrist' heard as a fixed doctrine about the papal office as such, rather than a conditional charge", "'Antichrist' heard as an insult to one bad pope, rather than a charge against the claim to rule the whole church"),
            ("'Antichrist' as a fixed doctrine about the papal office as such", "'Antichrist' as something to say of any pope or Catholic today")],
  "sources": [(BC, f"Smalcald Articles, Part II, Article IV; Treatise on the Power of the Pope ({BOC}, lines 16415-16460, 17876-17931)")]},
 "witt.term.prayer": {
  "edits": [("And the one sentence we have from the household's other side is about it:", "And one of the two sayings we have from Katharina, our founder's wife, is about it:"),
            ("Attested at both voices, and by the one non-founder voice in our whole library, who asks a question about this very practice.",
             "Attested at both voices, and by Katharina, our founder's wife, whose question about this very practice is remembered in the Table Talk.")]},
 "witt.contested.household-catechism-reception": {
  "edits": [("That the founder believed reception was failing is Documented;", "Luther was also a visitor himself. His preface to the Small Catechism of 1529 reports what he saw in the villages before the catechism was in use, so it shows the need and not the result. That the founder believed reception was failing is Documented;")],
  "sources": [(SC, f"{BOC}, lines 18435-18450")]},
 "witt.term.images": {
  "edits": [("We remove them only where people begin to worship them, and never by force.", "We remove them only where people begin to worship them, and never by force. In 1522 some in Wittenberg did use force. They tore images down and burned them. Our founder came back and preached against it."),
            ("assuming we smashed images, or forbade them outright", "assuming that our teaching called for smashing images, or forbade them outright"),
            ("Do not assume we smashed or forbade images outright: we mean", "Do not assume that we taught people to smash images, or forbade them outright. In 1522 the council set a day to take them out of the parish church, and a crowd did not wait for it. Our founder preached against what they did. We mean"),
            ("removed only where people began to worship them and never by force.", "removed only where people began to worship them and never by force, though a Wittenberg crowd burned some in 1522."),
            ("a claim that Wittenberg smashed images or forbade them outright", "a claim that Wittenberg's teaching called for smashing images or forbade them outright")],
  "sources": [("witt.source.luther-eight-wittenberg-sermons", "the editor's introduction on January and February 1522, and Luther's third sermon (cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 14478-14490, 15034-15035, 15113-15116)")]},
 # Wording that W1c left without a candidate.
 "witt.figure.luther": {"edits": [("to 9 June 1532 (the prayer for rain);", "to February 1546 (his last letters);")],
  "sources": [(CU, f"Luther to Katharina, 1 February 1546 ({CUR}, lines 26626-26665)")]},
 "witt.force.confessional-territorial-transformation": {"edits": [('becomes "the Church of Rome" in the confession.', 'becomes "the Church of Rome" in the confession of 1530. The Apology and the Smalcald Articles take up the name Antichrist again.')],
  "sources": [(BC, f"{BOC}, lines 11286-11309, 16415-16460")]},
 "witt.term.free-will": {"edits": [("a developed doctrine of predestination, which our texts do not carry", "a developed doctrine of predestination, which this entry does not give"), ("which our library does not develop", "which this entry does not develop")]},
 "witt.term.sects-and-new-spirits": {"edits": [("We make it against people whose own account we do not have.", "We make it against people whose own account we do not give here."), ("These names went to people whose own account we do not have.", "These names went to people whose own account we do not give here. Thomas Muentzer printed his own defence in 1524."), ("the radicals' own account of themselves -- our library does not carry it", "the radicals' own account of themselves -- this entry does not give it"), ("the radicals' own account of themselves, which our texts do not carry", "the radicals' own account of themselves, which this entry does not give")]},
}

# Held after the fourth review; written to on-hold/, not candidates/. Reasons in on-hold/README.md.
HOLD = {"witt.term.confession-and-absolution", "witt.term.conscience", "witt.term.martyr", "witt.term.prayer"}
