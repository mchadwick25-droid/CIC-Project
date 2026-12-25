Z2, K1, KG, KE, C8, L2, SH = ("rzg.source.zwingli-latin-works-vol2", "rzg.source.kidd-documents-zurich-1524-1525", "rzg.source.kidd-documents-geneva-1534-1535",
  "rzg.source.kidd-documents-geneva-1536-1555", "rzg.source.calvin-opera-vol8", "rzg.source.calvin-letters-vol2", "rzg.source.second-helvetic-confession")
KIDD = "cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt"

def source(rid, author, work, edition, citation, note):
    return f'''---
id: {rid}
world_id: the-reformed-cities-zurich-and-geneva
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
 Z2: source(Z2, "Huldrych Zwingli", "The Latin Works of Huldreich Zwingli, Vol. II: Account of the Faith (1530); On the Providence of God (1530); Exposition of the Christian Faith (1531)",
   "Ed. William John Hinke (Philadelphia, 1922), vendored as cic/texts/zwingli_latin-works-correspondence-vol2_hinke1922.txt",
   "Huldrych Zwingli, The Latin Works of Huldreich Zwingli, Vol. II, ed. W. J. Hinke (Philadelphia, 1922)",
   "Opened at the Account of the Faith (file lines 2659-2675), On the Providence of God (6706-6750) and the Exposition (12498-12620, 12758-12809). Mapped to this world as its own tradition."),
 KE: source(KE, "B. J. Kidd (editor)", "Documents Illustrative of the Continental Reformation, Nos. 262, 266, 274, 294, 307, 308, 313 and 316: Geneva's council and Consistory registers and Calvin's own words, 1535 to 1555",
   f"Oxford, 1911, vendored as {KIDD}, file lines 28469-28700, 29971-29995, 31846-31900, 34640-34910, 35284-35430 and 35634-35673",
   "B. J. Kidd (ed.), Documents Illustrative of the Continental Reformation (Oxford, 1911)",
   "Opened at each number listed. The editor's own summaries are his, not the registers'."),
 C8: source(C8, "John Calvin and the Geneva authorities", "Calvini Opera, Vol. VIII: the acts of the trial of Jerome Bolsec at Geneva, 1551",
   "Ed. Baum, Cunitz and Reuss (Brunswick, 1870), vendored as cic/texts/calvin_opera-omnia-vol8-lat-fra_baum-cunitz1870.txt, file lines 10240-16960",
   "Ioannis Calvini Opera quae supersunt omnia, Vol. VIII, ed. G. Baum, E. Cunitz and E. Reuss (Brunswick, 1870)",
   "Opened at the ministers' register for 16 October 1551, Bolsec's requests to the council, his answers to the ministers, and the sentence."),
}

EDITS = {
 "rzg.term.providence": {
  "edits": [("He wrote a whole treatise, On the Providence of God, but our record does not hold it. His Commentary on True and False Religion, which we do hold, says that",
             "He preached on the providence of God at Marburg in 1529, and printed the sermon in 1530. His earlier Commentary on True and False Religion says that")],
  "sources": [(Z2, "On the Providence of God, title and editor's note (cic/texts/zwingli_latin-works-correspondence-vol2_hinke1922.txt, lines 6706-6750)")]},
 "rzg.limit.marburg-bolsec-perrinist-narrative": {
  "edits": [("For the Bolsec dispute and the earlier Perrin quarrels, up to 1553, we have Calvin's own letters, written as he lived them. They give one man's side, not the whole account.",
             "For the Bolsec dispute we have the papers of his trial. They give what he said, what the ministers answered, his own requests from prison, and the sentence that banished him. For the earlier Perrin quarrels, up to 1553, we have Calvin's own letters, written as he lived them. They give one man's side, not the whole account."),
            ("Marburg was reported by men who sat in the room, and for Bolsec and the Perrin conflict the first-hand telling is Calvin's own letters.",
             "Marburg was reported by men who sat in the room, Bolsec's trial papers give both sides, and for the Perrin conflict the first-hand telling is Calvin's own letters."),
            ("Calvin's own letters (vol. 2 of the vendored Bonnet edition) do give",
             "The acts of Bolsec's trial are in the Library (Calvini Opera VIII, file lines 10240-16960). Calvin's own letters (vol. 2 of the vendored Bonnet edition) also give")],
  "sources": [(C8, "the acts of the trial of Jerome Bolsec, 1551 (lines 10240-16960; his requests at 12219, 12495, 13681 and 13935; the sentence at 16956)")]},
 "rzg.force.bolsec-controversy": {
  "edits": [("It was no longer a settled doctrine alone.",
             "It was no longer a settled doctrine alone. Bolsec was put in prison the same day. Geneva asked the other Swiss churches for their judgment, and they did not all give the support it wanted. On 23 December 1551 the council banished him for life.")],
  "sources": [(KE, "No. 313, extracts from the ministers' register, the reply of Bern, a letter of Calvin and the sentence (file lines 35284-35430)"), (C8, "the acts of the trial (file lines 10240-16960)")],
  "cg": ["must not praise prison or banishment for a belief, or offer it as something to copy"]},
 "rzg.witness.what-we-have-not-agreed": {
  "edits": [("Two things stand unresolved among us, and we will not pretend otherwise.", "Three things stand unresolved among us, and we will not pretend otherwise."),
            ("Does the 1549 text deepen the earlier one? Or does it merely restate it in careful language? We do not say with certainty.",
             "Does the 1549 text deepen the earlier one? Or does it merely restate it in careful language? We do not say with certainty. The third is how to speak of election. Both cities taught that God chooses freely. But in 1551 Geneva asked for support against Jerome Bolsec, and Zurich''s answer grieved Calvin.".replace("''", "'")),
            ("We could resolve either tension by simply picking a side.", "We could resolve any of these tensions by simply picking a side."),
            ("We never settled two things.", "We never settled three things."),
            ("We hold both unresolved, because that is what our own writings actually show.",
             "The third is how to speak of election. Both cities taught that God chooses freely. When Geneva asked for support on it in 1551, Zurich's answer grieved Calvin. We hold all three unresolved, because that is what our own writings actually show."),
            ("nor whether the 1549 Supper formula deepens or merely restates Zwingli's.", "nor whether the 1549 Supper formula deepens or merely restates Zwingli's, nor how to speak of election.")],
  "sources": [(L2, "letter CCXC, to Bullinger, January 1552 (lines 15503-15640)")],
  "guards": ["a claim that either city denied God's free choice, or that any person can be told they are lost or not chosen"]},
 "rzg.demo.consensus-contest": {
  "edits": [("Zurich had largely refused to speak of his body as present at all beyond the sign itself.",
             "Zwingli had denied that Christ's natural body is in the bread. But in 1530 he also wrote that Christ's true body is present there to the eye of faith.")],
  "sources": [(Z2, "Account of the Faith, 1530, Eighthly (cic/texts/zwingli_latin-works-correspondence-vol2_hinke1922.txt, lines 2659-2675)")]},
 "rzg.witness.one-thing-not-in-dispute": {
  "edits": [("That was never our own dispute, with Rome or with each other.",
             "That was never our own dispute, with Rome or with each other. With Wittenberg we did differ on one point. Our confession denies that Christ's human nature is present everywhere."),
            ("already has, in that faith itself, the only evidence of election anyone is given.",
             "already has, in that faith itself, a clear and sure testimony. Calvin adds that God's call, and the fruit it bears in a life, can strengthen that trust. They are never its ground."),
            ("that was never our own quarrel, not with Rome and not between our own two cities.",
             "that was never our own quarrel, not with Rome and not between our own two cities. With Wittenberg we did differ over whether his human body can be everywhere.")],
  "sources": [("rzg.source.calvin-institutes-books2-3", "III.14.18-19 and III.24.4 (cic/texts/calvin_institutes-christian-religion-vol2_beveridge1845.txt, lines 17096-17125 and 26823-26827)"),
              (SH, "ch. XI (lines 750-753)")],
  "guards": ["a claim that a person can tell from their own works or feelings that they are lost or not chosen"]},
 "rzg.force.1541-ecclesiastical-ordinances-consistory-founding": {
  "edits": [("It did not answer to the civil council alone.", "The elders were members of the city's own councils."),
            ("The Consistory claimed independence from the start. The Perrinist crisis tested that claim years on. It did not invent it.",
             "He wanted the church's judgment kept apart from the civil one. But the councils changed his draft. Their final text said the Consistory took nothing from the city's authority. In 1543 one of the councils ruled that it could warn people but could not bar them from the Supper. Calvin resisted. The Perrinist crisis tested the same question years on. It did not invent it.")],
  "sources": [("rzg.source.ecclesiastical-ordinances-1541", "the elders, the order of discipline, and the councils' added article (cic/texts/calvin_opera-omnia-vol10-pars-prior-fra-lat_baum-cunitz-reuss1871.txt, lines 1945-1976, 2519-2686)"),
              (KE, "Nos. 302, 306 and 308 (file lines 32409-32470, 34640-34665, 34885-34905)")]},
 "rzg.force.genevas-1526-bern-alliance-1536-break-calvins-arrival": {
  "edits": [("In 1536 it broke politically from Savoy and the Prince-Bishop. This created the civic opening. Calvin arrived the same year. He was exiled to Strasbourg (1538-1541). He was then recalled. His task was to consolidate the 1541 Ecclesiastical Ordinances. This came five years after Zwingli's death. The two triggers had no contact.",
             "By 1536 it had broken politically from Savoy and the Prince-Bishop. This created the civic opening. William Farel had preached reform there from 1532. Public disputations were held in 1534 and 1535. In August 1535 the council stopped the Mass. In May 1536 the citizens swore to live by the gospel. Calvin came after that, in August 1536. The city banished him and Farel in 1538, and he went to Strasbourg. In 1541 he was called back, and the Ecclesiastical Ordinances followed. Calvin came five years after Zwingli's death, and the two never met. But Farel had written to Zwingli.")],
  "sources": [(KG, "Nos. 254 and 260 (file lines 28143-28460)"), (KE, "Nos. 262, 266, 274 and 294 (file lines 28469-28700, 29971-29995, 31846-31900)")]},
 "rzg.force.wars-of-kappel-zwinglis-death": {
  "edits": [("That text was fixed for a reason. The founders' oral method needed to outlive its founder.",
             "Bullinger first wrote that text in 1562 for his own use. It was a testimony of the faith in which he had lived and wished to die. It was printed in 1566, after the Elector of the Palatinate asked him for a full statement of the Reformed faith.")],
  "sources": [(SH, "Schaff's history of the text (lines 191-240)")]},
 "rzg.force.perrinist-crisis": {
  "edits": [("The fight was won in Calvin's favor, in the main, only by 1555. This is the direct test of a claim. That claim was the independence set down at the founding of the 1541 Ordinances.",
             "The fight was won in Calvin's favor, in the main, only by 1555. An editor who sums up the council's registers says that the winners then banished some of their opponents and put others to death. This is the direct test of a claim. Calvin had pressed that claim since the 1541 Ordinances.")],
  "sources": [(KE, "No. 316 and the editor's summary of the council's registers for 1555 (file lines 34784-34796, 35634-35673)")],
  "cg": ["must not praise the banishments and executions, or offer them as something to copy"]},
 "rzg.demo.why-we": {
  "edits": [("What came of that reading was tested aloud, article by article, before the council and six hundred priests and laymen. The council itself judged what the text had yielded. It bound every priest in its territory to preach it.",
             "He set out what came of that reading in sixty-seven articles. In 1523 he called on anyone to prove them wrong, before the council and six hundred priests and laymen. The council judged that no one had done so. It told him to go on. It told the other priests to preach only what Scripture could prove.")],
  "sources": [("rzg.source.zwingli-selected-works", "the First Zurich Disputation (cic/texts/zwingli_selected-works_jackson1901.txt, lines 2261-2330, 3729-3735, 4352-4372)")]},
 "rzg.term.sixty-seven-articles": {
  "edits": [("This is the specific document our founder defended, article by article, before Zurich's own city council - the text that made the Disputation something more than an open-ended conversation.",
             "This is the specific document our founder brought before Zurich's own city council. He called on anyone there to prove one article false. The day's debate kept to a few questions, such as praying to the saints and whether priests may marry. This is the text that made the Disputation something more than an open-ended conversation.")],
  "sources": [("rzg.source.zwingli-selected-works", "the First Zurich Disputation (cic/texts/zwingli_selected-works_jackson1901.txt, lines 2261-2330, 3469-3478, 4352-4372)")]},
 "rzg.ambient.emptied-worship-space": {
  "edits": [("By most accounts, the Grossmunster's own organ at Zurich fell silent in the mid-1520s, and no voice or instrument answered it in worship for years after. Where an altar once stood, our own churches kept a plain table instead.",
             "In June 1524 the magistrates of Zurich stopped the playing of organs in the city's churches. In April 1525 the altars were stripped bare and a table was set up for the Supper. In December 1527 the organ in the Great Minster was broken to pieces.")],
  "set": {"citation_specificity": "A", "verification_state": "verified-direct", "formation_confidence": "Documented"},
  "sources": [(K1, "Nos. 203, 205 and 206, with the editor's note on the organ (file lines 24697-24800)")]},
 # Wording that W1c left without a candidate.
 "rzg.core.the-reformed-cities-zurich-and-geneva": {
  "edits": [("The men who started them had no contact.", "Zwingli and Calvin never met. But William Farel, who preached reform at Geneva before Calvin came, had written to Zwingli.")]},
 "rzg.force.marburg-colloquy": {
  "edits": [("The question was whether Christ's body is present in the Supper in a local, bodily way.", "The question was whether Christ's body is truly in the bread and wine."),
            ("It is also the direct trigger, twenty years on, for the Consensus Tigurinus.", "The quarrel over the Supper was still open twenty years later, when Zurich and Geneva made their own agreement, the Consensus Tigurinus.")]},
 "rzg.force.selective-reception-four-descendant-traditions": {
  "edits": [(" This is the specific transmission dimension the Author-Gravity asymmetry prepares: the same volume asymmetry that shapes what this construction can know about Zwingli versus Calvin is also what shapes which strand's own systematized doctrine the descendant traditions primarily inherit.",
             " The amount this library holds of Zwingli and of Calvin does not show which of them those traditions drew on more.")]},
 "rzg.force.transmission-author-gravity-genre-asymmetries": {
  "edits": [("And the papers of daily church life are almost all absent from the texts we hold, for both cities alike. Those are the 1541 Ordinances and Geneva's own consistory registers.",
             "Papers of daily church life are fewer. We hold Geneva's church order of 1541 and papers of Zurich's council from 1519 to 1533. We do not hold the registers of Geneva's Consistory, beyond a few printed extracts.")]},
 "rzg.term.excommunication": {
  "edits": [("We did not treat this lightly, and we did not hand it to the magistrate. A discipline that answered to shifting politics was no discipline at all to us.",
             "We did not treat this lightly. At Geneva we fought to keep it out of the magistrate's hands. A discipline that answered to shifting politics was no discipline at all to us there. At Zurich the council kept it.")]},
 "rzg.term.heads-of-agreement": {
  "edits": [("When we cited the Consensus, we used its Head numbers. The document was organized that way.", "We set the document out in numbered heads, one point to each.")]},
}
