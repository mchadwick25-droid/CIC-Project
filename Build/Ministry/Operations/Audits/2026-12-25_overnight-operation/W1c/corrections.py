"""The second pass, one entry per candidate. An edit is (field, old, new); (field, "=", value) sets it; (field, "orig") puts the original
record's text back; (field, "+", item...) adds; (field, "drop", text) removes the list item holding that text. Read by correction_pass.py."""
PD = "public-domain"


def src(sid, locus):
    return {"source_id": sid, "locus": locus, "license": PD}


WITHDRAWN = {
    "ijc.dw.baptism-threshold": "W1c-005: Confessions IX.6 is outside this world's licence.",
    "ijc.limit.later-questions": "W1c-012: the one new line is from Chrysostom's Homily VII on Romans, which is not licensed. Held for Mark.",
}
EXTRA = ["ijc.dw.room-for-hesitation", "rzg.witness.triple-refusal"]
MEANS, NOT, GUARD = "use_note.means", "use_note.not_for", "claim_guards"

EDITS = {
    # ---- ijc
    "ijc.demo.want-to-believe": [
        ("exchange.1.text", "But one man among us wrote down a struggle of his own. Augustine was teaching at Milan when Ambrose was bishop there.",
         "But one man in Milan wrote down a struggle of his own. He was not one of our teachers. His name was Augustine, and he taught there when Ambrose was bishop."),
        ("sources.2.locus", "Confessions VIII", "Confessions VIII, as an outside witness"),
    ],
    "ijc.demo.ordinary-day": [
        ("exchange.1.text", "Mothers tied charms on sick children, and some mothers refused to.", "Mothers tied charms on sick children."),
        (GUARD, "+", "must not pass on Chrysostom's praise for a mother who would sooner see her child die than use a charm"),
    ],
    "ijc.limit.f5-ordinary-day": [
        ("statement", "Mothers tied charms on sick children, and some mothers refused to.", "Mothers tied charms on sick children."),
        (MEANS, "so an ordinary day was lived and none of us wrote it down.",
         "so Monica at the siege and the customs Chrysostom scolded are glimpses, and no ordinary believer's own account of a day is given."),
        ("use_note.not_for.0", "ordinary believers", "ordinary believers beyond what Augustine says of Monica and Chrysostom says from the pulpit"),
        (GUARD, "+", "must not pass on Chrysostom's praise for a mother who would sooner see her child die than use a charm"),
    ],
    "ijc.limit.marriage-money": [
        (MEANS, "a wedding or a poor purse does not.", "a wedding appears only as a preacher scolded it, and a poor purse does not appear."),
    ],
    "ijc.dw.women-authority-cost": [
        (MEANS, "but neither left her own words.", "though we give no words of Justina's and only one letter in Pulcheria's name."),
    ],
    "ijc.dw.original-sin-transmitted": [
        ("text", " But our preachers did not all read Paul this way. John Chrysostom, before he was bishop at Constantinople, preached on the same words about one man's disobedience. How could another man become a sinner by it, he asked? A man who was not a sinner by his own act would not even deserve punishment. He took the word sinners there to mean people liable to punishment and condemned to death. From Adam, he said, we all became mortal.",
         " This is Leo's letter, and we do not say that every teacher of ours put it his way."),
        ("positions.2", "orig"),
        ("positions.2", "Our engagement", "Leo's engagement"),
        ("tensions.0", "orig"),
        ("sources", "drop", "chrysostom-homilies-romans"),
        (NOT, "+", "a claim that every teacher of this world taught original sin as Leo does"),
    ],
    "ijc.limit.earlier-windows": [
        ("statement", "That was not always so. At Edessa, under the emperor Valens, a woman hurried with her child to a gathering he had forbidden. The prefect was on his way to kill whoever he found there. She said she was afraid to come too late and lose the honor of martyrdom.",
         "But some still died. Socrates tells of eighty clergy who took a complaint to the emperor Valens. They were put on a ship, and it was set on fire at sea. They had not gone there to die."),
        ("why_sources_cannot_answer", "not lived martyrdom.",
         "not lived martyrdom, with two exceptions under Valens. Socrates tells of eighty clergy burned in a ship (IV.16). Sozomen tells of a woman at Edessa, outside this world, who hurried to a forbidden gathering to die (VI.18); the statement leaves her out."),
        (MEANS, "it knows one later case of a woman seeking martyrdom, at Edessa, and its stains",
         "it still tells of clergy put to death under Valens, who had not sought it, and its stains"),
        ("use_note.not_for.0", "a claim about testimony forced from tortured slaves among us",
         "a claim about martyrdom sought among us, or testimony forced from tortured slaves among us"),
        (NOT, "+", "praise for seeking death, or a story of someone hurrying to die as an example to follow"),
        ("sources.1", "=", src("ijc.source.socrates-he", "IV.16 (npnf202 lines 13138-13165)")),
    ],
    "ijc.limit.inner-life": [
        ("statement", " But Leo, bishop of Rome, asked more of a person who had been wronged. In Lent he told his people to forgive even someone who seems to deserve punishment, because we ask God to forgive us as we forgive others.", ""),
        (MEANS, "such as singing under siege, of an emperor's penance, and of Leo's call to forgive even one who deserves punishment.",
         "such as hymn and psalm singing under siege, of one emperor who prayed alone, and of forgiveness that followed shown repentance."),
        ("use_note.not_for.0", "among believers", "among believers, beyond what Eusebius says of Constantine"),
        (NOT, "+", "counsel that a person who was harmed must forgive someone who is not sorry"),
        ("sources", "drop", "leo-sermons"),
    ],
    "ijc.story.altar-of-victory": [
        ("text", "Years later a usurper, Eugenius, granted it. Paulinus says he forgot his faith in doing so. Theodosius defeated him in 394.",
         "Years later a usurper, Eugenius, refused two sets of envoys who asked him to restore what the temples had lost. Then he made the grant to the men who had asked. Ambrose wrote to reprove him. Paulinus, who wrote Ambrose's life, says that Eugenius granted the altar. Theodosius defeated him in 394."),
        ("telling", "Years later a usurper, Eugenius, granted it. Paulinus says he forgot his faith in doing so. Theodosius defeated him in 394.",
         "Years later a usurper, Eugenius, refused two sets of envoys who asked him to restore what the temples had lost. Then he made the grant to the men who had asked. Ambrose wrote to reprove him. Paulinus, who wrote Ambrose's life, says that Eugenius granted the altar. Theodosius defeated him in 394."),
        (MEANS, "the altar stayed removed;", "the emperor refused, though Paulinus says a usurper later granted it;"),
        ("use_note.years.to", "=", 394),
        ("sources", "+", src("ijc.source.ambrose-epistles", "Ep. LVII, to Eugenius (npnf210 lines 44256-44340)")),
    ],
    "ijc.story.emperor-builds-another-basilica": [
        ("text", "Augustine says Constantine decreed", "Augustine, who wrote against the Donatists, says Constantine decreed"),
        ("telling", "Augustine says Constantine decreed", "Augustine, who wrote against the Donatists, says Constantine decreed"),
        ("modern_contrast", "He had decreed confiscation before he chose patience in 330, and within",
         "He decreed confiscation, at a date Augustine does not give, and he chose patience in 330. Both are true at once and neither cancels the other. Within"),
        ("sources", "+", src("ijc.source.augustine-correction-donatists", "ch. 2, secs. 6-7 (npnf104 lines 19376-19390): the Donatists' own appeal to Constantine")),
    ],
    "ijc.story.emperor-penance": [
        ("text", "orig"), ("telling", "orig"),
        ("text", "Two church historians, Sozomen and Theodoret, say Theodosius did it. They tell the famous scene decades later: the emperor laying aside his purple robes and weeping his sin publicly in the church at Milan. Neither one copies only the other.",
         "Rufinus, about twelve years later, says that Theodosius confessed his fault with tears and did penance before the whole church. Augustine says that the people wept to see an emperor lying prostrate. Two church historians tell it more fully, decades later. Sozomen says he put off his imperial dress while the penance lasted. Theodoret says he lay on the ground, weeping and praying for pardon."),
        ("telling", "Two church historians, Sozomen and Theodoret, say that Theodosius did it. Decades later they tell the famous scene. In it the emperor lays aside his purple robes and weeps for his sin in the church at Milan.",
         "Rufinus, about twelve years later, says that Theodosius confessed his fault with tears and did penance before the whole church. Augustine says that the people wept to see an emperor lying prostrate. Two church historians tell it more fully, decades later. Sozomen says he put off his imperial dress while the penance lasted. Theodoret says he lay on the ground, weeping and praying for pardon."),
        ("modern_contrast", "and Augustine's short notice that the emperor did penance before the people.",
         "and the short notices of Rufinus and Augustine that the emperor did penance before the people."),
        ("narrative_tier_justification", "within a decade of the events", "about twelve years after the events"),
        (MEANS, "and Augustine, then Sozomen and Theodoret, say", "and Rufinus and Augustine, then Sozomen and Theodoret, say"),
        ("narrative_tier_justification", "is also attested in the scholarship but is not vendorable in this build (see ijc.search.rufinus-he-english) and is not quoted here.",
         "is in the Library in Latin (XI.18) and is the source here for the circus and for the emperor's tears."),
        ("absent_detail", "come from Sozomen and Theodoret, who wrote decades afterward,", "come from Rufinus, Sozomen and Theodoret, who wrote years afterward,"),
        ("sources", "+", src("ijc.source.rufinus-he", "XI.18 (eusebius_werke-bd2-2-historia-ecclesiastica-vi-x-rufinus-x-xi-grc-lat_schwartz-mommsen1908.txt lines 30524-30575), the circus and the public penance")),
    ],
    "ijc.story.letter-that-outranked-a-council": [
        ("text", "Long before Damasus built in stone, and before Leo wrote his Tome,", "About a hundred years before Leo wrote his Tome,"),
    ],
    "ijc.dw.room-for-hesitation": [
        ("text", "A private believer's quiet doubt is something none of us wrote down. Our doubters are bishops with pens.",
         "Of a private believer's quiet doubt we can show you almost nothing. The nearest is a man outside our own circle. Augustine taught at Milan when Ambrose was bishop there. He wrote later how he saw where he ought to go and still held back. Otherwise our doubters are bishops with pens."),
        ("tensions.1", "ordinary believers' private doubt is unrecorded - the record's doubters all hold office",
         "ordinary believers' private doubt is almost unrecorded - apart from Augustine's account of himself at Milan, the record's doubters all hold office"),
        ("use_note.not_for.0", "a claim that anyone wrote down ordinary believers' private doubt",
         "a claim that ordinary believers' private doubt was written down, beyond Augustine's account of himself"),
        ("sources", "+", src("ijc.source.augustine-confessions", "Confessions VIII, as an outside witness (npnf101 lines 12322-12329, 12979-12990)")),
        ("use_note.years.to", "=", 386),
    ],
    # ---- hal
    "hal.demo.hell": [
        ("exchange.1.text", "pleaded for mercy for the baptized who had fallen, and hoped much from penance.",
         "pleaded for mercy for the baptized who had fallen, hoped much from penance, and treated no living person's end as sealed."),
        (GUARD, "+", "must not tell a visitor that they, or anyone they name, are lost; Jerome wrote of one dead man"),
    ],
    "hal.dw.hell": [
        ("positions.1", "severity in principle, hope in every particular case - penance and mercy for the fallen",
         "strict in what we taught, hopeful for the living - penance and mercy for the fallen"),
        (NOT, "+", "a judgment on where a visitor, or anyone a visitor names, stands before God"),
    ],
    "hal.demo.suffering": [
        (GUARD, "+", "must not tell a grieving visitor that their own tears are too many or unbelieving; Jerome's rebuke is reported, not given as counsel"),
    ],
    "hal.demo.marriage-ending": [
        (GUARD, "+", "must not use Jerome's ruling to advise a visitor about their own marriage, or to press anyone back to a person who harmed them",
         "must not pass on Jerome's doubts about the woman who said she was forced"),
    ],
    "hal.dw.marriage-ending": [
        (MEANS, "This witness holds, through Fabiola's story, that", "This witness holds, through Jerome's ruling to Amandus and Fabiola's story, that"),
        ("use_note.not_for.0", "a general canon or ruling rather than one remembered case", "a claim that Jerome's ruling was a canon of any council"),
        (NOT, "+", "advice to a visitor about leaving, keeping or ending a marriage"),
        ("tensions.0", "the whole account is Jerome's memorial advocacy for a woman he admired",
         "both halves are Jerome's. The ruling answers a priest's letter, and the woman in it said she had been compelled to marry again, which Jerome doubted. Fabiola's story is his memorial advocacy for a woman he admired"),
        (GUARD, "+", "must not use Jerome's ruling to press anyone back to a person who harmed them",
         "must not pass on Jerome's doubts about the woman who said she was forced"),
    ],
    "hal.dw.inner-life": [
        ("use_note.not_for.0", "a claim that Jerome reached inner peace, or that his peace with Rufinus lasted",
         "a claim that Jerome reached inner peace or forgave his enemies; his peace with Rufinus did not last"),
    ],
    "hal.limit.f5-enslaved": [
        (MEANS, "say almost nothing about the enslaved and dependent people in the great households, and name or voice none of them.",
         "say little about the enslaved and dependent people in the great households, always from the owner's side, and none of them speaks."),
        (NOT, "+", "a claim that Jerome's instructions show how enslaved women were in fact treated"),
    ],
    "hal.story.attack-416": [
        ("modern_contrast", "Christian-on-Christian violence arising from the Pelagian controversy, not an outside faith's assault",
         "Christian-on-Christian violence, not an outside faith's assault. Augustine's report ties it to followers of Pelagius, and the pope's letters do not"),
        ("use_note.not_for.0", "naming the attackers or giving casualty numbers",
         "a statement as fact of who the attackers were, or casualty numbers"),
    ],
    "hal.dw.what-jerome-said-of-the-jews": [
        ("tensions.0", "despised the people who gave it", "wrote with contempt of the people who gave it"),
        ("tensions.1", "=", "he wrote the harshest of this while answering critics who blamed him for a Jewish teacher"),
        (GUARD, "+", "must not repeat Jerome's words against the Jews as true or as this world's counsel"),
    ],
    # ---- pahc
    "pahc.limit.enslaved-voices": [
        ("statement", "the judge questioned those with him. Euelpistus,", "the judge questioned those with him. Christians wrote the answers down, so we have them as they told them. Euelpistus,"),
    ],
    "pahc.limit.womens-own-words": [
        ("statement", "Of a woman's own words we can show you one sentence. When Justin was tried at Rome,",
         "Of a woman's own words we can show you one sentence, in an account other Christians wrote down. When Justin was tried at Rome,"),
    ],
    "pahc.witness.what-we-never-settled": [
        ("text", "the judge questioned those with him. Euelpistus,", "the judge questioned those with him. Christians wrote the answers down. Euelpistus,"),
    ],
    "pahc.witness.god-and-argument": [
        ("text", "We cannot be sure that this fell within our years.", "We cannot be sure that the case of Noetus fell within our years."),
        (NOT, "+", "a claim that any council of this world decided a question about God's nature"),
    ],
    "pahc.witness.prayer-and-struggle": [
        (NOT, "+", "a teaching about forgiving someone absent, unrepentant, or unwilling to reconcile",
         "counsel that a person who was harmed must forgive, or go back to, the one who harmed them"),
    ],
    "pahc.witness.scholarly-standing": [
        ("text", "But we did refuse books. Near the end of our years Serapion, bishop of Antioch, let one church read a gospel under Peter's name. Later he looked into it and wrote against it. Irenaeus, writing from Gaul, held that there could be four gospels and no more.",
         "But some books were refused. Irenaeus, writing from Gaul, held that there could be four gospels and no more. Soon after our years Serapion, bishop of Antioch, let one church read a gospel under Peter's name. Later he looked into it and wrote against it."),
        ("positions.1", "This world had no such agreed list, but it did refuse books. Serapion of Antioch wrote against the gospel under Peter's name.",
         "This world had no such agreed list, but Irenaeus held to four gospels and no more. Soon after its years Serapion of Antioch wrote against the gospel under Peter's name."),
    ],
    "pahc.witness.coming-to-belief": [
        ("tensions.0", "This world's own texts do not preserve how someone without Justin's standing - working, non-literate, without leisure for that kind of search - came to believe, if they did at all.",
         "Of people without Justin's standing, two men tried with him say in a line each that they learned it from their parents. How someone working, non-literate, without leisure for that kind of search, came to believe is not told at any length."),
    ],
    "pahc.term.pertinacia": [
        ("senses.personal", "The community had its own word for the same act. The church at Smyrna wrote", "The community could use another word. The church at Smyrna wrote"),
    ],
    "pahc.story.martyrdom-of-polycarp": [
        ("absent_detail", "and stirred up the crowd. This telling leaves that out, because it is one church's charge against its neighbors and nothing else supports it.",
         "and stirred up strife over his body. This telling leaves that out, because it is one church's charge against its neighbors and nothing else we hold supports it."),
    ],
    "pahc.witness.what-we-said-of-the-jews": [
        ("sources", "drop", "pahc.source.barnabas"),
        ("text", " The Epistle of Barnabas, a writing from outside our churches, told its readers not to say that the covenant is both theirs and ours. The Jews had lost it, it said.", ""),
        ("text", "would not even share a table or a roof with such a person.", "would have no dealings with such a person and would not take them in as a guest. He did not agree with them."),
        ("positions.0", "Barnabas said the covenant was ours alone. Justin said that we were the true Israel", "Justin said that we were the true Israel"),
        ("use_note.not_for.0", "Justin or Barnabas", "Justin"),
        (MEANS, "Several of this world's writers claimed Israel's covenant for Christians, and Justin called", "Justin claimed the name of Israel for Christians, and he called"),
        (GUARD, "+", "must not repeat these charges against the Jews as true or as this world's counsel"),
    ],
    # ---- rzg
    "rzg.demo.predestination-and-dread": [
        ("exchange.1.text", "He also said that we cannot find the certainty of it in ourselves.",
         "But he also said that we cannot find the certainty of it in ourselves. And our confession told us to hope well of everyone, and to count no one rashly among the lost."),
        ("sources.1.locus", "Christ the mirror of our election (lines 684-685)", "hope well of all (lines 662-665); Christ the mirror of our election (lines 684-685)"),
        (GUARD, "+", "must not tell a visitor that they, or anyone they name, are not chosen"),
    ],
    "rzg.gravity.scripture-sole-authority-disputation-catechesis": [
        (MEANS, "and at Geneva through sustained catechesis, by methods neither city borrowed.", "and at Geneva, after public disputations of its own, through sustained catechesis."),
        ("use_note.not_for.0", "a claim that Zurich and Geneva borrowed each other's method of applying Scripture",
         "a claim that either city took its method of applying Scripture from the other, or that it did not"),
    ],
    "rzg.witness.one-conviction-two-enactments": [
        ("positions.1", "The same scriptural authority was argued for aloud in one city. In the other it was built up in fixed sequence.",
         "The same scriptural authority was argued for aloud in both cities. At Geneva it was then built up in fixed sequence."),
        ("use_note.not_for.3", "a claim that either city borrowed the other's method", "a claim that either city borrowed the other's method, or that it did not"),
    ],
    "rzg.gravity.spiritual-presence-rejection-of-corporeal-sacrificial-mediation": [
        (MEANS, "Wittenberg's claim that his body sits in the bread,", "Wittenberg's teaching that his body is truly in the bread and taken with the mouth,"),
        ("use_note.not_for.1", "Wittenberg's local presence of Christ's body", "Wittenberg's teaching on the presence of Christ's body in the bread"),
    ],
    "rzg.limit.material-culture-and-worship-space": [
        (MEANS, "but none of our texts describes the worship space, its furnishing or its appearance.",
         "and Zwingli's order of 1525 shows the table, the plates and the seating, but not the size or look of the space."),
        ("use_note.not_for.0", "a written description of the look, size or furnishing of a worship space",
         "a written description of the look or size of a worship space, or of its furnishing beyond the Supper of 1525"),
        ("why_sources_cannot_answer", "This record's own confidence",
         "Zwingli's order for the Supper of 1525 (Kidd No. 206) was read later and gives the table, the plates and the seating, and nothing more. This record's own confidence"),
    ],
    "rzg.witness.defending-the-anabaptist-suppression": [
        ("text", " And at Geneva in 1553 the Council burned Michael Servetus for his teaching on the Trinity. Calvin had brought about his arrest.", ""),
        ("text", "put men, women and girls in prison for being baptized again.", "put men, women and girls in prison when they would not give up the new baptism."),
        ("positions.0", "put people in prison for being baptized again.", "put people in prison when they would not give up the new baptism."),
        (MEANS, "Zurich imprisoned the Anabaptists and decreed drowning, Geneva burned Servetus, and we say why we refused the Anabaptists' church.",
         "Zurich imprisoned the Anabaptists and decreed drowning, and we defend refusing them because a profession-only church unmade the one city-church."),
        ("use_note.not_for.2", "=", "a claim that Scripture alone, without a further interpretive commitment, settles the church-city question"),
        ("use_note.not_for.3", "=", "a claim about how many were put to death at Zurich, or a detailed account beyond the decree and the sentence on Manz"),
        ("use_note.years.to", "=", 1527),
        ("sources", "drop", "calvin-letters-vol2"),
        ("relations", "drop", "servetus-at-geneva"),
    ],
    "rzg.witness.triple-refusal": [
        ("text", "Our own council turned to civil force against that third refusal in the years that followed, and we do not hide that.",
         "Our own council put people in prison over it. In 1526 it ordered that anyone who baptized a person again should be drowned. In January 1527 it sentenced Felix Manz to die that way, and we do not hide that."),
        ("tensions.0", "Zurich's council moved to suppress the Anabaptist movement by civil force in the years after 1525,",
         "Zurich's council moved to suppress the Anabaptist movement by civil force in the years after 1525, with prison and with death by drowning,"),
        ("use_note.not_for.3", "=", "a claim that a detailed account of the civil suppression is in hand, beyond the council's decree of 1526 and its sentence on Manz"),
        ("sources", "+", src("rzg.source.zwingli-selected-works", "the 1527 Refutation (cic/texts/zwingli_selected-works_jackson1901.txt, lines 5555-5569): the senate's decree of drowning; the mandate of 7 March 1526 and the sentence on Felix Manz of 5 January 1527 are in Egli's Actensammlung (cic/texts/zurich-council_actensammlung-zuercher-reformation-deu_egli1879.txt, lines 28360-28378 and 33680-33755)")),
    ],
    "rzg.story.servetus-at-geneva": [
        ("text", "He had written to Calvin for years. In February", "He wrote to Calvin and sent him a long manuscript. In February"),
        ("telling", "He had written to Calvin for years. In February", "He wrote to Calvin and sent him a long manuscript. In February"),
        ("text", "Calvin had him recognized and arrested. He did not hide it, he wrote; he thought it his duty",
         "He was recognized, and at Calvin's urging he was put in prison. Calvin did not hide it, he wrote; he thought it his duty"),
        ("telling", "Calvin had him recognized and arrested. He did not hide it, he wrote. He thought it his duty",
         "He was recognized, and at Calvin's urging he was put in prison. Calvin did not hide it, he wrote. He thought it his duty"),
        ("relations", "drop", "defending-the-anabaptist-suppression"),
    ],
    # ---- witt
    "witt.demo.record-thinnest": [
        ("exchange.1.text", "And no woman's own word is among what we hold. There is one question, about coldness in prayer, asked at our founder's table and remembered by someone else.",
         "And no woman's own writing is among what we hold. There is one question about coldness in prayer, asked at our founder's table, and one line about the catechism. Both were remembered by someone else."),
    ],
    "witt.limit.record-thinnest": [
        ("statement", "And no woman's own word is among what we hold. There is one question, about coldness in prayer, asked at our founder's own table -- but even that was remembered by someone else, not written by her.",
         "And no woman's own writing is among what we hold. There is one question about coldness in prayer, asked at our founder's own table, and one line about the catechism -- but even those were remembered by someone else, not written by her."),
        ("use_note.not_for.3", "Katharina's one remembered question", "Katharina's two remembered sayings"),
    ],
    "witt.dw.cold-and-careless-among-us": [
        ("positions.1", "that testimony is real, but it is only testimony. It is not a report from any actual parish. We do not let it stand",
         "that testimony is real, but it is only his. In 1529 he wrote of what he saw as a visitor, and he names no parish. We do not let it stand"),
    ],
    "witt.demo.the-way-in": [
        ("exchange.1.text", "which gives forgiveness of sins and life with God to all", "which gives forgiveness of sins and eternal salvation to all"),
        ("sources", "+", src("witt.quote.article-ix-of-baptism", "'children are to be baptized', the ground for baptizing infants")),
    ],
    "witt.demo.true-priests-by-no-ordination": [
        (GUARD, "+", "must not present a chosen death as something for a visitor to copy"),
    ],
    "witt.dw.the-poor-man-at-the-door": [
        ("text", "On money and poverty, our own catechism does not name any of us by wealth.",
         "On money and poverty, one town went further than words. In 1523 the congregation at Leisnig drew up rules for a common chest. The church's income was to go into it, and the poor were to be helped out of it. Luther wrote the preface. He was later sorry that it failed. Our own catechism does not name any of us by wealth."),
        ("use_note.not_for.0", "a description of an actual wedding rite or celebration among us", "a description of an ordinary wedding among us"),
        ("tensions.1", "not a fuller survey of every register we speak in",
         "not a fuller survey of every register we speak in; the Leisnig chest was added later, and its rules are known here only from the editors' summary"),
        ("sources", "+", src("witt.source.philadelphia-edition-vols-iv", "the Leisnig ordinance of a common chest, 1523, in the editors' summary (cic/texts/luther_works-v4-selected_various1931.txt, lines 4303-4385)")),
    ],
    "witt.gravity.the-word": [
        ("description", "Beyond Wittenberg we have only glimpses.", "Beyond Wittenberg we have only glimpses, and those are told by the editors of Luther's works."),
        ("sources", "+", src("witt.source.philadelphia-edition-vols-iv", "the editors' introductions on Leisnig and on Friar Henry at Bremen (cic/texts/luther_works-v4-selected_various1931.txt, lines 3621-3638, 8573-8595)")),
    ],
    "witt.limit.1543-treatise-not-held": [
        (GUARD, "+", "must not repeat Luther's warnings against the Jews, or his wish to banish them, as just or as counsel"),
    ],
    "witt.story.augsburg-before-cajetan": [
        ("use_note.not_for.3", "a precise date for the meeting beyond the account's own 'the 9th of July'",
         "a day for the meeting taken from the account's own 'the 9th of July', which Luther's letter of 14 October does not fit"),
    ],
    "witt.story.diet-of-augsburg-1530": [
        ("use_note.not_for.1", "none of which is held", "none of which this telling gives"),
    ],
}

BODY = {"hal.story.day-at-monastery": "orig"}

NEW = {
    "ijc.source.rufinus-he": ({
        "id": "ijc.source.rufinus-he", "world_id": "imperial-juridical", "record_type": "source", "schema_version": 2, "status": "draft",
        "register": "etic", "canon_cells": [],
        "confidence": {"citation_specificity": "A", "verification_state": "verified-direct", "evidentiary_weight": "corroborating",
                       "formation_confidence": "Documented",
                       "divergence_note": "The Latin was read from a machine scan that was not checked against the page. The English is a reader's own."},
        "sources": [], "author": "Rufinus of Aquileia (c. 345-411)",
        "work": "Church History, Book XI ch. 18, on the massacre at Thessalonica and the emperor's penance, written about 402. Registered for that passage only, as an outside witness",
        "edition": "ed. Theodor Mommsen, in Eusebius Werke II.2 (Leipzig 1908), vendored as cic/texts/eusebius_werke-bd2-2-historia-ecclesiastica-vi-x-rufinus-x-xi-grc-lat_schwartz-mommsen1908.txt",
        "citation": "Rufinus of Aquileia, Historia ecclesiastica XI.18, ed. Mommsen (Leipzig, 1908)", "kind": "vendored",
        "shelf_row": "eusebius_werke-bd2-2-historia-ecclesiastica-vi-x-rufinus-x-xi-grc-lat_schwartz-mommsen1908--rufinus-historia-ecclesiastica-x-xi-latin",
        "rights_status": "public-domain; 1908 edition", "attribution_status": "attributed",
        "discovery_channel": "cic/corpus-map/imperial-juridical-christianity.yaml, role context", "external_ids": {},
    }, "Contents opened at the passage named above.\n"),
}
