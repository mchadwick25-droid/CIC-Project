# Packet: the Scattered Households (`post-apostolic-house-church`), Kit 3 gap check

Gap-check hand (Opus), 2026-11-30. Read as the brief directs: Kit 3 core, `roles/gap-check.md`, `Appendix.md`, `kinds/tradition.md`, this folder's `Card.json`, `Brief_Today.txt`, `Neighbour_Briefs.md`, `Old_Source_Sheet.md` and `Old_Outline.md`, and the held texts at the ranges they cite. The kind kit names the built world's record, so `cic-website/data/worlds/post-apostolic-house-church.json` was read too, and `cic-website/data/world-census.json` was searched for the told-once map. Every line quoted below was re-read in the file at the line given. Footnotes that the ANF prints in the middle of a sentence are left out of the quotes, and the gaps are marked "…".

Short names follow `Old_Source_Sheet.md`: anf01, anf02, anf05, anf07, anf09, npnf201, npnf204, mirbt, grc (Justin's Greek First Apology), routh, jer (Jerome's Chronicle). All are under `cic/texts/`.

Confidence uses the five levels (D = Documented, WA = Widely Accepted, DMR = Dominant Modern Reconstruction, C = Contested, IT = Inferential-Thin).

---

## 0. The starting point, checked item by item

| Claim (2026-11-30 read-only check) | Result |
|---|---|
| Verdict: wrong heart. Opens on cost in a hostile voice, centres on church order and conflict | **Holds.** The opening (110 words) is Pliny's informer, his doubt over punishment and two tortured women. The hymn is only inside it. Two of the last four paragraphs are quarrels (Corinth, 101 words; the Easter break, 97 words), and the brief ends on the break. |
| Rough share: belief 14%, life 25%, cost 18%, conflict 23%, framing 20% | **Fails as figures.** My paragraph count (`wc -w`, 677 words) gives: worship and life about 41% (Didache 96, Justin 112, the hymn clause, the Smyrna greeting, Dionysius 28); church order and conflict about 33% (Corinth 101, Easter and Irenaeus 97, Ignatius on the bishop about 25); cost about 16% (Pliny's questioning and torture, Ignatius a prisoner); framing about 9% (the essence, 59). Belief is threaded through the Two Ways and the reason for Sunday, and has no paragraph of its own. Whatever the method, the direction of the verdict stands: quarrel and order outweigh care, prayer and how they met death, and the brief never gets to care at all (care for the poor appears in none of its sentences). |
| Own voice that works / generic lines / "the Church of God which sojourns at Rome" unused | **Holds.** The name stands at anf01 519–520 and is unused in the brief. The same form also appears in Polycarp (anf01 3233–3234, "the Church of God sojourning at Philippi") and in Smyrna's letter (anf01 3749–3750). See section 3. |
| Two witnesses: "blames envy, and one or two people…" rests on Rome's letter alone; Hegesippus via Eusebius confirms only a sedition. Fails bar 6 | **Holds.** Envy: anf01 607. "a few rash and self-confident persons": anf01 533. "one or two persons": anf01 2054. No other held old source gives a motive or names instigators. Hegesippus's own words on it are not extant: Eusebius says only that "Hegesippus is a trustworthy witness" that a sedition took place (npnf201 16686–16688). Irenaeus says "no small dissension" (anf01 39832–39833). A copy counts as one, so this is one witness. |
| Told once: Pliny's dawn hymn and oath, and Justin's Sunday, belong here; Ignatius as prisoner and unity stay in `ignatius-of-antioch`; the Easter break is `polycrates-of-ephesus`'s; Irenaeus's list is `irenaeus-of-lyon`'s; Rome's letter to Corinth, the Didache and Dionysius of Corinth are told nowhere else | **Mostly holds, with three corrections.** (a) `pliny-the-younger`'s live brief still tells the dawn hymn, the oath, the meal, the clubs and the two women in full (its paragraph 4), and `justin-martyr`'s live brief still tells the Sunday in a full paraphrase (readings, presider, prayer, bread and wine, gifts, the reason for Sunday). Under the accepted split, both of those briefs must later shrink to a mention, or the event stays told twice. That is outside this brief; it is flagged for the coordinator. (b) Dionysius is told elsewhere in part: `roman-church-third-century` carries his praise of Rome's gifts on its card timeline (timeline[0], npnf201 25090–25106), though not in its brief. His Lord's-day reading of Rome's letters is told nowhere else. (c) Irenaeus's letter to Victor is already told twice elsewhere: `polycarp-of-smyrna`'s brief ends on it (Polycarp and Anicetus), and `polycrates-of-ephesus`'s brief tells Irenaeus urging Victor. Today's ending is therefore a third telling. The Didache and Rome's letter to Corinth: no other entry's text, card, timeline or stories mentions them (census search, this date). |
| Life material held and unused or thin (Didache 4, 8, 9, 14; Justin 67 and 14; 1 Clement 55; Polycarp 6; Dionysius; Hermas) | **Holds; every range verifies.** Exact lines are below. Small corrections: Didache 4's sharing is line 12827 and masters and slaves 12831–12835. The Lord's Prayer is 12941–12945. Justin's collection is anf01 16522–16526. 1 Clement 55 is anf01 2260–2265. |
| No held hymn text beyond Pliny's report (search not exhaustive) | **Fails.** Held prayers and songs exist: the Didache's thanksgivings, before and after the meal (anf07 12960–12970, 12985–12999); Rome's long prayer, 1 Clement 59–61, held only in anf09 (17547–17602), because the anf01 text lacks those chapters; Ignatius's choir image (anf01 4836–4840, told on `ignatius-of-antioch`); Justin's "invocations and hymns" (anf01 14370–14385); and a writer of about 200 whom Eusebius quotes on "psalms and hymns, written by the faithful brethren from the beginning" (npnf201 32164, 32183–32185). Polycarp's prayer at the stake belongs to `polycarp-of-smyrna`. The Odes of Solomon are held (`odes-of-solomon_harris-mingana1920.txt`) but are mapped to `syriac-edessa-nisibis`. |
| The card's sources note calls the two women "ministrae: deaconesses", which the outline's Do-not-say list bars | **Holds.** `Card.json` `sources[8].note`: "…the torture of two enslaved women called ministrae — deaconesses." For Open-Gaps; the card is not edited. More card notes are in section 10. |

---

## 1. What they believed

| # | Item | Source, lines | Printed words relied on | Conf. | Date as the source fixes it |
|---|---|---|---|---|---|
| B1 | Two ways, of life and of death; love God who made you, and your neighbour | anf07 12700–12708 | "There are two ways, one of life and one of death; but a great difference between the two ways. 2. The way of life, then, is this: First, thou shalt love God who made thee; second, thy neighbour as thyself" | D | none; writer, date and place unknown (editor, anf07 12668–12672, modern note, clarifies only) |
| B2 | Love your enemies, and you will have none | anf07 12712–12718 | "Bless them that curse you, and pray for your enemies, and fast for them that persecute you … But do ye love them that hate you; and ye shall not have an enemy." | D | as B1 |
| B3 | Rome's letter: God sent Christ, Christ the apostles | anf01 1849–1860 | "Christ therefore was sent forth by God, and the apostles by Christ … being fully assured by the resurrection of our Lord Jesus Christ" | D | near the end of the first century (Irenaeus: "in the time of this Clement", anf01 39832; WA) |
| B4 | Rome's prayer: God who lifts up the low; prayer for the afflicted, hungry, prisoners (NEW) | anf09 17537–17556 | "who 'settest the low on high and bringest low the exalted;' … the help of those in danger, the Saviour of those in despair … Those of us in affliction save, on the lowly take pity; the fallen raise; upon those in need arise; the sick heal; the wandering ones of Thy people turn; fill the hungry; redeem those of us in bonds; raise up those that are weak; comfort the faint-hearted" | D | as B3 |
| B5 | Rome prays for the rulers who could kill them (NEW) | anf09 17588–17598 | "To our rulers and governors on the earth … to them, Lord, give health, peace, concord, stability, that they may exercise the authority given to them without offence." | D | as B3 |
| B6 | Sunday: creation and resurrection | anf01 16526–16530; grc 1779–1782 | "because it is the first day on which God, having wrought a change in the darkness and matter, made the world; and Jesus Christ our Saviour on the same day rose from the dead." | D | under Antoninus Pius (grc 68–71); "one hundred and fifty years" after Christ's birth by Justin's own count (First Apology 46, anf01 15679–15681, as the `greek-apologists-second-century` card cites) |
| B7 | Baptism makes "children of choice and knowledge" (NEW, own voice) | anf01 16255–16260 | "Since at our birth we were born without our own knowledge or choice … in order that we may not remain the children of necessity and of ignorance, but may become the children of choice and knowledge" | D | as B6 |
| B8 | Not common bread | anf01 16450–16456; grc 1734–1742 | "For not as common bread and common drink do we receive these" | D (its meaning was argued by later churches: card) | as B6 |
| B9 | The Didache's after-meal prayer: gather the church from the four winds; "Maran atha" (NEW) | anf07 12985–12999 | "Remember, Lord, Thy Church … gather it from the four winds, sanctified for Thy kingdom … Let grace come, and let this world pass away. Hosanna to the God (Son) of David! If any one is holy, let him come; if any one is not so, let him repent. Maran atha. Amen." ("Maran atha": the editor glosses it "our Lord cometh", 12999, modern; clarifies only) | D | as B1 |
| B10 | Pliny's outsider view: a hymn to Christ "as to a god"; an oath against crime | mirbt 2789–2792; npnf201 19492–19498 | "carmenque Christo quasi deo dicere secum invicem seque sacramento non in scelus ahquod obstringere, sed ne furta, ne latrocinia, ne adulteria committerent, ne fidem fallerent, ne depositum appellati abnegarent" (OCR as printed) / "to sing responsively a song unto Christ as God; and to bind themselves with an oath … that they would not commit theft, nor robbery, nor adultery, that they would not break faith, nor refuse to restore a deposit" | D (that former Christians told him so) | under the emperor Trajan (mirbt 2768); Jerome sets it after Trajan's tenth year (jer 42193–42262; late) |
| B11 | Hymns "from the beginning" celebrated Christ as divine (NEW; a later witness) | npnf201 32164, 32183–32185 | "And how many psalms and hymns, written by the faithful brethren from the beginning, celebrate Christ the Word of God, speaking of him as Divine." | D (that this writer says so); the writer is unnamed, writing under Zephyrinus, about a generation after the period | early 200s, "under Zephyrinus" (npnf201 32103–32108 context) |

What they fought over (order, the thanksgiving, Easter) is in section 6 and in the told-once map.

## 2. How they lived it

### 2a. Worship and prayer

| # | Item | Source, lines | Printed words | Conf. |
|---|---|---|---|---|
| W1 | Lord's day: confess, break bread; reconcile first | anf07 13087–13095 | "But every Lord's day do ye gather yourselves together, and break bread, and give thanksgiving after having confessed your transgressions, that your sacrifice may be pure. 2. But let no one that is at variance with his fellow come together with you, until they be reconciled" | D |
| W2 | Cup first, then the broken bread "scattered over the hills" | anf07 12960–12970 | "First, concerning the cup: We thank thee, our Father, for the holy vine of David Thy servant … Even as this broken bread was scattered over the hills, and was gathered together and became one, so let Thy Church be gathered together from the ends of the earth into Thy kingdom" | D |
| W3 | Only the baptized eat | anf07 12970 | "let no one eat or drink of your Thanksgiving (Eucharist), but they who have been baptized into the name of the Lord" | D |
| W4 | Fast Wednesday and Friday; the Lord's Prayer three times a day | anf07 12937–12945 | "do ye fast on the fourth day and the Preparation (Friday)" … "Thrice in the day thus pray." | D |
| W5 | Baptism after the teaching, in living water, after fasting | anf07 12914–12922 | "Having first said all these things, baptize into the name of the Father, and of the Son, and of the Holy Spirit, in living water. 2. But if thou have not living water, baptize into other water" ("Probably running water", editor's note 12918, modern; clarifies only) | D |
| W6 | Justin: the community prays and fasts with the newcomer | anf01 16232–16240 | "are instructed to pray and to entreat God with fasting … we praying and fasting with them. Then they are brought by us where there is water" | D |
| W7 | Justin: prayer for the newly baptized and "for all others in every place"; the kiss | anf01 16406–16414 | "bring him to the place where those who are called brethren are assembled, in order that we may offer hearty prayers in common for ourselves and for the baptized [illuminated] person, and for all others in every place … Having ended the prayers, we salute one another with a kiss." | D |
| W8 | Justin's Sunday: readings "as long as time permits", the talk, prayer standing, bread, wine and water, Amen, a share sent to the absent | anf01 16502–16522; grc 1759–1773 | "all who live in cities or in the country gather together to one place, and the memoirs of the apostles or the writings of the prophets are read, as long as time permits … Then we all rise together and pray … the people assent, saying Amen; … and to those who are absent a portion is sent by the deacons." | D |
| W9 | Justin: "the wealthy among us help the needy; and we always keep together" (NEW, own voice, just before the Sunday) | anf01 16495–16502; grc 1755–1759 | "And we afterwards continually remind each other of these things. And the wealthy among us help the needy; and we always keep together; and for all things wherewith we are supplied, we bless the Maker of all" / "καὶ σύνεσμεν ἀλλήλοις ἀεί" | D |
| W10 | Justin: thanks "by invocations and hymns" for creation and the seasons (NEW) | anf01 14370–14385; grc 353 (πομπὰς) | "whom we praise to the utmost of our power by the exercise of prayer and thanksgiving for all things … to use it for ourselves and those who need, and with gratitude to Him to offer thanks by invocations and hymns for our creation … and for the changes of the seasons" | D |
| W11 | Ignatius: come together often to give thanks (NEW) | anf01 5262–5267 | "Take heed, then, often to come together to give thanks to God, and show forth His praise. For when ye assemble frequently in the same place, the powers of Satan are destroyed" | D (authorship of the letters: a modern dispute only, card) |
| W12 | Pliny: dawn meeting, hymn sung in turns | mirbt 2790–2791; npnf201 19492–19494 | quotationOriginals line (verified; see section 9) | D |
| W13 | Pliny: a later meal, "common yet harmless", given up after his ban on clubs | mirbt 2793–2795; npnf201 19498–19502 | "rursusque coeundi ad capiendum cibum, promiscuum tarnen et innoxium; quod ipsum facere desisse post edictum meum" (OCR) / "to assemble again to partake of a meal, common yet harmless … but this they had ceased to do after my edict" | D |
| W14 | Didache: prophets may give thanks as much as they wish | anf07 12999 | "But permit the prophets to make Thanksgiving as much as they desire." | D |
| W15 | Corinth reads Rome's letter on the Lord's day | npnf201 25114–25117 | "To-day we have passed the Lord's holy day, in which we have read your epistle. From it, whenever we read it, we shall always be able to draw advice, as also from the former epistle, which was written to us through Clement." | D (Dionysius's own words, as Eusebius keeps them) |
| W16 | Rome's long prayer (B4, B5): praise, confession, a prayer for peace "to us and all who dwell upon the earth" | anf09 17562–17582 | "forgive us our iniquities … Give concord and peace to us and all who dwell upon the earth" | D |

### 2b. Care for the poor, sharing, service

| # | Item | Source, lines | Printed words | Conf. |
|---|---|---|---|---|
| C1 | Share everything; call nothing your own | anf07 12827 | "thou shalt not turn away from him that is in want, but thou shalt share all things with thy brother, and shalt not say that they are thine own; for if ye are partakers in that which is immortal, how much more in things which are mortal?" | D |
| C2 | Give to all who ask; "let thine alms sweat in thy hands" | anf07 12728–12738 | "Give to every one that asketh thee, and ask it not back … Let thine alms sweat in thy hands, until thou know to whom thou shouldst give." (the verb is an editor's correction of the codex, 12738) | D (wording: the editor's emendation) |
| C3 | First fruits to the prophets, or else to the poor (NEW) | anf07 13072–13074 | "Every first-fruit, therefore, of the products of wine-press and threshing-floor, of oxen and of sheep, thou shalt take and give to the prophets … But if ye have not a prophet, give it to the poor." | D |
| C4 | Justin's collection: orphans, widows, sick, prisoners, strangers | anf01 16522–16526; grc 1773–1779 | "And they who are well to do, and willing, give what each thinks fit; and what is collected is deposited with the president, who succours the orphans and widows and those who, through sickness or any other cause, are in want, and those who are in bonds and the strangers sojourning among us, and in a word takes care of all who are in need." | D |
| C5 | Justin 14: a common stock; living with other peoples; prayer for enemies | anf01 14414–14425 | "we who valued above all things the acquisition of wealth and possessions, now bring what we have into a common stock, and communicate to every one in need; we who hated and destroyed one another, and on account of their different manners would not live with men of a different tribe, now … live familiarly with them, and pray for our enemies" | D |
| C6 | 1 Clement 55: members gave themselves up to prison or slavery to ransom or feed others | anf01 2260–2265 | "We know many among ourselves who have given themselves up to bonds, in order that they might ransom others. Many, too, have surrendered themselves to slavery, that with the price which they received for themselves, they might provide food for others." | D (that Rome's letter says so; no names) |
| C7 | Polycarp: elders visit the sick and keep the widow, orphan, poor | anf01 3403–3405 | "let the presbyters be compassionate and merciful to all, bringing back those that wander, visiting all the sick, and not neglecting the widow, the orphan, or the poor" | D |
| C8 | Polycarp: "When you can do good, defer it not" (NEW) | anf01 3511–3513 | "When you can do good, defer it not, because 'alms delivers from death.'" | D |
| C9 | Ignatius to Polycarp: widows, slaves, "seek after all by name" | anf01 8681–8699 | "Let not widows be neglected. Be thou, after the Lord, their protector and friend … Let your assembling together be of frequent occurrence: seek after all by name. Do not despise either male or female slaves … Let them not long to be set free [from slavery] at the public expense" | D ("public expense" implies a common fund used to free slaves; reading the fund's purpose any further is IT) |
| C10 | Dionysius: Rome's gifts "from the beginning", to churches and to "brethren in the mines" | npnf201 25098–25107 | "For from the beginning it has been your practice to do good to all the brethren in various ways, and to send contributions to many churches in every city. Thus relieving the want of the needy, and making provision for the brethren in the mines … which your blessed bishop Soter has not only maintained, but also added to … encouraging the brethren from abroad with blessed words, as a loving father his children." | D (own words, through Eusebius). Why they were in the mines: not given. McGiffert's note at 25086–25093 on Rome's power is modern opinion: out |
| C11 | Hermas: Grapte to teach widows and orphans | anf02 1010–1026 | "you will send the one to Clemens and the other to Grapte … And Grapte will admonish the widows and the orphans. But you will read the words in this city, along with the presbyters who preside over the Church." ("Grapte is supposed to have been a deaconess", 1012: modern guess, out) | D (that Hermas writes it; a vision) |
| C12 | Hermas: hospitable bishops who shelter God's servants and protect widows | anf02 4946–4953 | "bishops given to hospitality, who always gladly received into their houses the servants of God, without dissimulation. And the bishops never failed to protect, by their service, the widows, and those who were in want" | D (vision) |
| C13 | Hermas: elm and vine, rich and poor | anf02 2937–3016 | "the poor man, being helped by the rich, intercedes for him, giving thanks to God for him who bestows gifts upon him … Both, therefore, are partners in the righteous work." | D (parable in his book; the Latin texts differ; use the base text only) |
| C14 | Hermas: "Instead of lands, therefore, buy afflicted souls" (NEW) | anf02 2903–2910 | "Instead of lands, therefore, buy afflicted souls, according as each one is able, and visit widows and orphans, and do not overlook them; and spend your wealth … upon such lands and houses." | D |
| C15 | Hermas: on a fast day, give the price of the meal to a widow, orphan or person in need (NEW) | anf02 3233–3239 | "in the day on which you fast you will taste nothing but bread and water; and having reckoned up the price of the dishes of that day which you intended to have eaten, you will give it to a widow, or an orphan, or to some person in want" (cite 3233–3239 only; 3215–3226 is a footnote quoting Pseudo-Athanasius) | D |
| C16 | Hermas: a list of good works: widows, orphans, hospitality, restoring the fallen (NEW) | anf02 2349–2356 | "helping widows, looking after orphans and the needy, rescuing the servants of God from necessities, the being hospitable—for in hospitality good-doing finds a field … not casting those who have fallen into sin from the faith, but turning them back" | D |
| C17 | Didache: masters and slaves "who hope in the same God" | anf07 12831–12835 | "Thou shalt not enjoin aught in thy bitterness upon thy bondman or maidservant, who hope in the same God … And ye bondmen shall be subject to your masters as to a type of God" | D (keep both halves if told: bar 2) |

### 2c. Hospitality and the network

| # | Item | Source, lines | Printed words | Conf. |
|---|---|---|---|---|
| H1 | Didache 12: receive every traveller; help him; two or three days; a worker must work (NEW) | anf07 13045–13053 | "But let every one that cometh in the name of the Lord be received … If he who cometh is a wayfarer, assist him as far as ye are able; but he shall not remain with you, except for two or three days, if need be. 3. But if he willeth to abide with you, being an artisan, let him work and eat … he shall not live with you idle. 5. But if he willeth not to do, he is a Christ-monger." | D |
| H2 | Didache 11: test travelling apostles; three days or a request for money marks a false prophet | anf07 13018–13022 | "Let every apostle that cometh to you be received as the Lord. 5. But he shall not remain except one day … if he remain three days, he is a false prophet … if he ask money, he is a false prophet." | D |
| H3 | Rome praises Corinth's old hospitality and care (NEW, Rome's own praise) | anf01 540–546, 560–588 | "Who did not proclaim the magnificence of your habitual hospitality? … were more willing to give than to receive … Day and night ye were anxious for the whole brotherhood … Ye mourned over the transgressions of your neighbours: their deficiencies you deemed your own. Ye never grudged any act of kindness" | D (praise: credit Rome's letter, bar 6) |
| H4 | Philippi escorted the prisoners in chains (NEW) | anf01 3241–3246 | "ye have followed the example of true love … and have accompanied, as became you, those who were bound in chains, the fitting ornaments of saints" | D |
| H5 | Hegesippus stays "many days" with Corinth | npnf201 24641–24644 | "I conversed with them on my way to Rome, and abode with the Corinthians many days, during which we were mutually refreshed in the true doctrine." | D (own words through Eusebius) |
| H6 | Messengers and letters: Rome's three; Ignatius's request; Polycarp's carrier | anf01 2395–2398, 8854–8863, 3608–3618, 3638 | "Claudius Ephebus and Valerius Bito, with Fortunatus" / "such as are able to do so sending messengers, and the others transmitting letters" / "These things I have written to you by Crescens" | D |
| H7 | Irenaeus: Rome's elders "sent the eucharist" to visitors who kept another day | npnf201 31550–31553 | "But none were ever cast out on account of this form; but the presbyters before thee who did not observe it, sent the eucharist to those of other parishes who observed it." | D (own words through Eusebius) |
| H8 | Ignatius greets Smyrna's households, the "virgins who are called widows", Tavias, Epitropus's wife | anf01 8503–8508, 8868–8869 | "I salute the families of my brethren, with their wives and children, and the virgins who are called widows … I salute the house of Tavias" / "the wife of Epitropus, with all her house and children" ("The deaconesses seem to have been called widows", 8504–8505: modern note, out) | D |

### 2d. How they met death

| # | Item | Source, lines | Printed words | Conf. |
|---|---|---|---|---|
| M1 | Rome remembers its own dead: "a great multitude of the elect", women "weak in body" (NEW) | anf01 714–725 | "there is to be added a great multitude of the elect, who, having through envy endured many indignities and tortures, furnished us with a most excellent example. Through envy, those women, the Danaids and Dircæ, being persecuted, after they had suffered terrible and unspeakable torments, finished the course of their faith with stedfastness, and though weak in body, received a noble reward." | D (that the letter says so). "Danaids and Dircæ": the editor's note (718–722) says some read them as names and others as an interpolation: C. The link to Nero rests on modern notes and on `tacitus` (told there) |
| M2 | Pliny: those who held firm were led away to punishment | mirbt 2777–2778; npnf201 19471–19474 | "perseverantes duci iussi" / "if they have persisted, I have commanded them to be led away to punishment" | D (told on `pliny-the-younger`) |
| M3 | Justin and his companions beheaded; the faithful took their bodies | anf01 29403–29406 | "were beheaded, and perfected their testimony … And some of the faithful having secretly removed their bodies, laid them in a suitable place" | WA (anonymous account; told on `justin-martyr` and `greek-apologists-second-century`) |
| M4 | Ignatius: bound for the name; Polycarp's death; Lyon | as their briefs | — | told elsewhere |
| M5 | Aristides: they rejoice at a righteous death and escort the body "as if he were setting out from one place to another near"; they bury the poor (NEW; see the told-once tie in section 5) | anf09 19600–19602, 19616–19623 | "whenever one of their poor passes from the world, each one of them according to his ability gives heed to him and carefully sees to his burial … if any righteous man among them passes from the world, they rejoice and offer thanks to God; and they escort his body as if he were setting out from one place to another near." | D (Aristides's Syriac, English 1896); Athens, not this entry's region |

## 3. What they taught; their own names and flavour

- **Their name for themselves.** "The Church of God which sojourns at Rome, to the Church of God sojourning at Corinth" (anf01 519–520); "Polycarp, and the presbyters with him, to the Church of God sojourning at Philippi" (anf01 3232–3234); "The Church of God which sojourns at Smyrna, to the Church of God sojourning in Philomelium, and to all the congregations of the Holy and Catholic Church in every place" (anf01 3749–3755; the editor's note says the word behind "congregations", παροικίαις, gives "parishes", 3752–3754). All three are D. "Sojourns" is the image: a church staying in a city as a guest. Glossing it is plain English and needs no modern claim. "Catholic Church" in Ignatius: anf01 8286 (D). Ignatius to Rome: "which presides over love" (anf01 6872, D).
- **Ignatius's names for believers.** "God-bearers, temple-bearers, Christ-bearers" (anf01 5058, D; `ignatius-of-antioch` does not use it).
- **Teaching.** The Two Ways was taught before baptism (B1, W5). Justin: the presider "verbally instructs, and exhorts to the imitation of these good things" (anf01 16505–16507). Rome's letter as advice read again and again (W15). Polycarp sent Ignatius's letters because "they treat of faith and patience" (anf01 3617–3618). Hermas reads his book "along with the presbyters who preside" (C11).
- **Flavour lines held and unused:** "let thine alms sweat in thy hands" (C2); "ye shall not have an enemy" (B2); "a Christ-monger" (H1); "Maran atha" (B9); "the broken bread was scattered over the hills" (W2); "children of choice and knowledge" (B7); "we always keep together" (W9); "buy afflicted souls" (C14); "their deficiencies you deemed your own" (H3); "the fallen raise … fill the hungry; redeem those of us in bonds" (B4).

## 4. What they sacrificed; what they challenged and what challenged them

- **Sacrificed:** C6 (gave themselves into prison or slavery for others), M1 (Rome's dead), H4 (Philippi escorting the prisoners), C15 (fast-day savings to the poor), C10 (Rome's gifts to those in the mines).
- **Challenged:** the gods and their sacrifices (Pliny's test, M2; told on `pliny-the-younger`); old enmities between peoples (C5); the rich (C13, C14).
- **What challenged them:** the state (Pliny, Ignatius's chains, Justin's trial, M1); travellers who lived off the church (H1, H2); quarrels over who leads (Corinth; Ignatius); Easter (Victor); teachers they rejected (`marcion-of-pontus`, `montanism-the-new-prophecy` and the Valentinians, all argued against on their own entries); and members who fell (Valens, anf01 3531–3534; the charge is in section 6).

## 5. Told-once map (bar 13)

| Event, scene or quote | Home | Where it stands now | For this brief |
|---|---|---|---|
| Pliny's dawn hymn, oath, meal, two women | **here** (community's worship; split accepted by Mark) | also in full in `pliny-the-younger`'s brief, paragraph 4 | tell here; `pliny-the-younger` keeps the questioning and should drop to a mention (coordinator) |
| Pliny's questioning, the informer, the anonymous list, the punishments, Trajan's reply | `pliny-the-younger` | there | a mention at most |
| Justin's Sunday and his collection (First Apology 65–67) | **here** (split accepted) | also in a full paraphrase in `justin-martyr`'s brief and on its card timeline[2] | tell here; `justin-martyr` should drop to a mention (coordinator) |
| Justin's baptism (61) and First Apology 13–14 (hymns, common stock) | here, as shared life; never told on the tree's briefs | First Apology 13–14 not told anywhere | possible |
| Justin's trial and death | `justin-martyr` (and its card; also `greek-apologists-second-century`'s documented story) | there | mention or nothing |
| Ignatius a prisoner; unity around the bishop; the harp and the choir; Christ truly suffered; the wheat | `ignatius-of-antioch` | there | mention. The Smyrna household greeting may stay (no field of his entry names Tavias, Epitropus or the households; census search) |
| Ignatius to Polycarp: widows, slaves, "seek after all by name" (C9) | here (care for members) or `ignatius-of-antioch` (his own act); not told anywhere | none | **tie for Stop 1** |
| Polycarp's letter: elders' duties, Valens, letters sent on | the letter's opening and sending are on `polycarp-of-smyrna`'s card; the elders' duties (C7) are on this entry's card only; Polycarp's brief tells neither | — | C7 for this brief, as community practice |
| Polycarp's death, Anicetus | `polycarp-of-smyrna` | there | nothing |
| The Easter break (Victor, Polycrates) | `polycrates-of-ephesus` | there; also `irenaeus-of-lyon`'s card | mention or nothing |
| Irenaeus to Victor: Rome's elders sent the eucharist (H7) | already told in `polycarp-of-smyrna`'s brief (Polycarp and Anicetus) and in `polycrates-of-ephesus`'s (Irenaeus urging Victor) | twice elsewhere | if kept, only the elders sending the thanksgiving, as Rome's practice, and not as the quarrel; **Stop 1** |
| Irenaeus's list of Rome's bishops | `irenaeus-of-lyon` | there | nothing |
| Rome's letter to Corinth: the quarrel, the argument from the apostles, the messengers, 1 Clement 1–2, 6, 55, 59–61 | **here** | nowhere else | here |
| The Didache (all of it) | **here** | nowhere else | here |
| Dionysius: Rome's gifts (C10) | here (shared life of the Roman and Corinthian churches) or `roman-church-third-century` | on `roman-church-third-century`'s card timeline[0] (not its brief) | **tie for Stop 1**; the brief can carry it, and the other card keeps its line as the start of its own story |
| Dionysius: the Lord's-day reading of Rome's letters (W15) | **here** | nowhere else | here |
| Hermas: the two copies, Grapte | `hermas` card timeline[1] (card, not brief); a community practice | card only | possible here; the hermas brief tells his repentance only |
| Hermas: elm and vine, the hospitable bishops, buying afflicted souls, the fast-day gift | here (care) | nowhere | here |
| Hegesippus at Corinth (H5); his grandsons of Jude | the stay is here; the grandsons are a world story (late) | — | possible |
| Aristides 15 (care, burial, rejoicing at death) | **tie**: a community's life (bar 13 says "a tradition's"), but written by an apologist of Athens, and the `greek-apologists-second-century` entry holds him (named there, apology not told) | not told anywhere | **Stop 1**: either here, credited as Aristides of Athens writing to the emperor, or left to `greek-apologists-second-century` |
| Diognetus "resident foreigners" | `greek-apologists-second-century` (quoted there) | there | nothing |
| Rome's 1,500 widows (251) | `roman-church-third-century` | there | nothing (outside the window) |
| Nero's victims | `tacitus` | there | M1 is Rome's own memory and stands apart from Tacitus; mention only if told |
| Tertullian Apology 39, the common chest and burial of the poor | `latin-apologists` (its card already carries "orphans, old people … those in the mines") | there; Carthage, about 200 | nothing |
| Odes of Solomon | `syriac-edessa-nisibis` (corpus map) | — | nothing |

## 6. Charges about character, motives, morals or fate (bar 6)

| Charge | Against | Witnesses (independent old) | Count | For the brief |
|---|---|---|---|---|
| Envy and emulation caused the sedition; the young rose against the old, "the worthless against the honoured" | Corinth's movers | Rome's letter (anf01 605–615) | 1 | out |
| "a few rash and self-confident persons" kindled it; "one or two persons" | unnamed Corinthians | Rome's letter (anf01 531–535, 2053–2055) | 1 | out. That a sedition or dissension happened has two witnesses: Irenaeus (anf01 39832–39833) and Hegesippus as Eusebius reports him (npnf201 16686–16688). The act can be told; the motive cannot |
| The removed elders served "blamelessly" (praise) | the elders | Rome's letter (anf01 1941–1943) | 1 | praise: credit Rome's letter, as part of its argument |
| Valens "so little understands the place that was given him", followed by a warning against covetousness | Valens | Polycarp (anf01 3531–3534) | 1 | out (no fault is named; "covetousness" is the warning that follows) |
| "Superstition depraved and immoderate", "pertinacious and inflexible obstinacy", "insanity" | Christians | Pliny (mirbt 2797, 2778; npnf201 19476–19477, 19506) | 1 for these words (Tacitus's "deadly superstition" is about Rome under Nero, a different event) | out of the narrator's voice; it is `pliny-the-younger`'s, and is credited there |
| Pliny killed "very many Christians" | Pliny | Jerome's Chronicle (jer 42246–42248), a copy of Eusebius; late | 1 | out (Pliny's own letter says "led away to punishment") |
| Those who deny Christ's suffering are "without God" and care nothing for widows | docetic teachers | Ignatius only | 1 | told on `ignatius-of-antioch`; not here |
| Deacons who "plundered widows and orphans" | unnamed deacons, in a vision | Hermas (anf02 4908–4912) | 1 | out |
| False prophets and "Christ-mongers" | a type, not a person | Didache (anf07 13018–13022, 13051–13053) | rule, not a charge on anyone named | may be told as the manual's rule |
| Victor acted wrongly; bishops "sharply rebuking" him | Victor | Eusebius's report (npnf201 31431–31434); Irenaeus's own letter (through Eusebius) urges peace without blaming him | the act is D; blame of character: 1 | told on `polycrates-of-ephesus`; out here |
| Rome's former virtues (praise of Corinth's hospitality, H3); Soter "as a loving father" (C10); Corinth "continued in the true faith" (Hegesippus, 24633) | — | 1 each | praise: credit each witness |

## 7. Modern cross-check (named here only)

Works read: (1) "Early Christians and the Care of the Poor", Yale Divinity School *Reflections* (reflections.yale.edu/node/1500); (2) "How We Christians Worship", Everett Ferguson's annotated Justin, *Christian History* 37 (christianhistoryinstitute.org/magazine/article/how-we-christians-worship); (3) search summaries of the *Christian History* worship timeline and Rodney Stark's "The Early Church's Health Plan" (*Christianity Today*, 1998); I read only search summaries of these, not the full pages.

| What they show that the packet lacked | Trace | Action |
|---|---|---|
| Sunday collection for widows, orphans, sick, prisoners, strangers (all three) | held: Justin 67 (C4) | already in |
| Prayer in Justin as praise, thanksgiving and petition | held: anf01 14370–14385 (W10), 16406–16413 (W7) | added from the old source |
| The holy kiss for the newly baptized | held: anf01 16414 (W7) | added |
| Standing for prayer as joy, kneeling for penitence | modern only (Ferguson) | note; leave out (Justin says only "we all rise together and pray") |
| The "president" was the later bishop | modern reading | leave out; "the one who presides" |
| Didache as an agape meal "and Communion?" | Didache 10 "after ye are filled" is held (B9, anf07 12985); the link to the agape is the editor's note (12987), modern | tell only "after ye are filled"; no agape claim |
| Christians nursing the sick in the plague of 165 | no held old source for 165 (Dionysius of Alexandria's letter on the plague of the 250s is in npnf201 VII.22, outside the window) | modern only; leave out |
| Tertullian on church funds burying the poor (about 197, Carthage) | held (anf03, Apology 39); told on `latin-apologists` | told elsewhere |
| Rome feeding 1,500 widows (251) | held; `roman-church-third-century` | told elsewhere |
| Acts, 1 Timothy, Tabitha, Phoebe | New Testament; before this entry | out of scope |
| Rome sending money to Corinth (Concannon, via search summary) | held: Dionysius (C10) | already in |
| "Sharing money was not the norm" (Concannon) | modern judgement | leave out |

The outside search ran once. One real gap remained (prayer and song), and it is now closed from held texts (B4, B5, B9, B11, W10). **Nothing needs vendoring.** Every old source the modern works point to for this period is held. Not held, and not needed for this brief: the Greek of the Didache, 1 Clement and Ignatius (English only, as the old sheet records); Hegesippus's own lost words.

## 8. Sorted four ways

**For the brief** (positive side first, all D unless marked):
- Their own name, "the Church of God which sojourns at …" (section 3).
- The Didache: the Two Ways (B1); love your enemies and have none (B2); share all things (C1); masters and slaves "who hope in the same God" (C17, both halves); fasting and the Lord's Prayer three times a day (W4); baptism after the teaching (W5); the cup and the scattered bread (W2, W3); "Maran atha" and the after-meal prayer (B9); the Lord's day with confession and reconciliation (W1); the traveller received, helped and set to work (H1); first fruits to the poor (C3).
- Pliny's report of the dawn hymn and the oath (W12, B10), credited to him as a hostile outsider who heard it from people who had left. The torture of the two women (Pliny's own act, his reason given: bar 15) belongs in a sentence, but not as the opening, unless Stop 1 picks it.
- Justin: "we always keep together" (W9); the Sunday (W8); the collection (C4); the prayer for the newly baptized "and for all others in every place" (W7); the reason for Sunday (B6).
- Rome's letter: its praise of Corinth's hospitality (H3, credited); members who sold themselves to feed others (C6); its dead, "weak in body" (M1); its prayer for the hungry and the prisoners, and for the rulers (B4, B5); the quarrel told as an act only (a dissension; Rome wrote and sent three messengers), with no motive (section 6).
- Polycarp and the elders visiting the sick, widow, orphan and poor (C7); Philippi escorting the prisoners (H4).
- Ignatius greeting Smyrna household by household, and "the virgins who are called widows" (H8). A mention that he passed as a prisoner, with his home at `ignatius-of-antioch`.
- Hermas at Rome: Grapte and the widows (C11); hospitable bishops (C12); elm and vine (C13); "buy afflicted souls" (C14); the fast-day gift (C15).
- Dionysius at Corinth: the Lord's-day reading (W15); Rome's gifts "from the beginning" and to those in the mines (C10, tie).

**Told elsewhere** (mention or nothing): Pliny's questioning and Trajan's reply (`pliny-the-younger`); Justin's life and trial (`justin-martyr`); Ignatius's chains, unity, the choir, the wheat (`ignatius-of-antioch`); Polycarp's death and Anicetus (`polycarp-of-smyrna`); the Easter break and Irenaeus to Victor (`polycrates-of-ephesus`, `polycarp-of-smyrna`); Irenaeus's list (`irenaeus-of-lyon`); Hermas's one repentance (`hermas`); Nero (`tacitus`); Diognetus (`greek-apologists-second-century`); Tertullian's common chest (`latin-apologists`); the 1,500 widows (`roman-church-third-century`); the Odes (`syriac-edessa-nisibis`).

**Possible development** (documented stories, people, connections):
- A documented story, "Rome's long prayer" (1 Clement 59–61, anf09 17525–17602): the earliest long Christian prayer held outside the New Testament that prays for the rulers.
- A documented story, "The traveller at the door" (Didache 11–13).
- Hegesippus's stay at Corinth (H5) and Philippi's escort of the prisoners (H4), as small story links to `ignatius-of-antioch`.
- People: Grapte (Hermas), Crescens (Polycarp's carrier), Claudius Ephebus, Valerius Bito and Fortunatus (Rome's messengers), Tavias, the wife of Epitropus: names for the card's `people` list, by role.
- Aristides 15 (anf09 19567–19623): a candidate for `greek-apologists-second-century` if Stop 1 leaves it there.
- The eusebian "psalms and hymns … from the beginning" line (B11), for the topic "Prayer" or a new "Song" topic on the card.
- Justin's "children of choice and knowledge" (B7), for the card's Baptism topic.

**For Church in Conversation** (the Representative and world record; not this brief):
- The world record's pull quote `pahc.quote.two-female-slaves-who-were-called-deaconesses` renders ministrae as "deaconesses", and its `quiet` limit says "servants, deacons": both against the outline's Do-not-say. For Open-Gaps.
- The world record's highlights place Pliny in "Bithynia and Pontus" (modern-only placement, per the old sheet): it is a fact on the Representative's side; flag only.
- `pahc.story.didache-eucharist` is rated Inferential-Thin; the new Didache prayer lines (B9, W2) could raise the held portion. That is for the world's own review, not this brief.
- New held material for Chloe's answers on prayer (B4, B5, W10, W11), care (C3, C6, C13–C16), hospitality (H1, H3), and death (M1).

## 9. The entry's `briefSources` and `quotationOriginals`

- `briefSources`: all five files exist and carry the cited works: mirbt (Pliny's Latin, 2766–2802), npnf201 (Eusebius III–V, with Pliny in McGiffert's note, 19455–19519), anf07 (the Didache), anf01 (1 Clement, Ignatius, Polycarp, Justin, Irenaeus) and grc (Justin's Greek). Missing from it, though the brief and the card's own timeline use them: npnf204 (Athanasius), jer (Jerome) and anf02 (Hermas). anf09 is needed if 1 Clement 59–61 or Aristides is used.
- `quotationOriginals`:
  - Pliny 10.96.7: the printed Latin stands at mirbt 2790–2791 as given ("quod essent sohti stato die ante lucem convenire carmenque Christo quasi deo dicere secum invicem"); the second print at anf05 60209–60211 reads "soliti". The English stands at npnf201 19492–19494. **Verifies.**
  - Justin, First Apology 67.3: the Greek stands at grc 1759–1762, word for word; the English at anf01 16502–16505. **Verifies.**
  - Didache 1.1–2: the printed English stands at anf07 12700–12706, with footnotes between the lines. **Verifies.** Note only: the modern rendering's "and there is a great difference" turns the print's "but a great difference" into a linking word. That is not a finding.
- Card timeline references, spot-checked: all verify (1 Clement 1, 3, 42, 44, 47, 59; Didache 1, 4, 7, 9, 11, 14, 15; Pliny; Jerome; Ignatius; Polycarp; Hermas; Justin; the Martyrdom of Justin; Dionysius; Victor; Irenaeus; Athanasius 68714 and 68817–68823; the 1873 find). One note: the card's "1 Clement 59, anf01 2395–2398" is the anf01 (1885) chapter number. In the complete text (anf09) the same words stand in chapter 63–65 (anf09 17638–17640 holds the messengers' sentence of chapter 63).

## 10. Notes for Open-Gaps (the card is not edited)

1. `sources[8].note`: "ministrae — deaconesses" (barred by the outline's Do-not-say).
2. `voices[6]`: "it is the earliest outside evidence that women here held a formal title at all" is an inference beyond Pliny's "quae ministrae dicebantur" (IT).
3. `entry.summary` "No central body ruled them" and `entry.intro` "no fixed hierarchy and no finished New Testament": absence claims, which the old outline's Do-not-say also lists.
4. `sources[0].note` and `voices[0]` "c. 107–117" and `sources[1].note` "around 96": modern dates; the old sources give "under Trajan" and "in the time of Clement".
5. `entry.topics` "Martyrs … Not every church held this" and "Heresy … how widely this mattered is unclear": no held line given.
6. The tie on Dionysius between this card and `roman-church-third-century`'s timeline[0], and the doubled tellings of Pliny's worship and Justin's Sunday in two neighbouring briefs (section 0).

## 11. Bearing on Stop 1

**Key pieces (what's in, what's out, where it goes):**
- In: the Didache's daily life (W1–W5, C1, C17, H1); Justin's Sunday and its care (W8, W9, C4); Rome's letter as care and prayer, not only as quarrel (H3, C6, M1, B4); Polycarp's elders (C7); Hermas's care (C11–C15); Pliny's dawn hymn, credited; Dionysius's Lord's-day reading.
- Out or cut to a clause: the Easter break (home `polycrates-of-ephesus`; already told twice elsewhere); Irenaeus's list (`irenaeus-of-lyon`); Ignatius on the bishop (`ignatius-of-antioch`); Corinth's motive (bar 6). The quarrel itself can stay as one act: a dissension at Corinth, and Rome writing.
- Ties for Mark: Dionysius's gifts (here or `roman-church-third-century`); Aristides 15 (here or `greek-apologists-second-century`); Ignatius's care lines to Polycarp (C9); whether the Irenaeus "sent the eucharist" line stays as Rome's practice.
- Length: the record is rich. The kind's upper tier (about 675 words) is supported.

**Candidate openings (from the record, leaning positive):**
1. **The bread on the hills.** "Even as this broken bread was scattered over the hills, and was gathered together and became one, so let Thy Church be gathered together from the ends of the earth" (anf07 12966–12968). The unknown manual; scattered households gathered as one. D.
2. **Before dawn, a hymn.** Pliny's report (mirbt 2790–2791; npnf201 19492–19494), told from the singers' side and credited to the hostile governor. D. It is today's opening without the torture in front.
3. **The traveller at the door.** "If he who cometh is a wayfarer, assist him as far as ye are able … being an artisan, let him work and eat" (anf07 13045–13049). D.
4. **"We always keep together."** Justin to the emperor: "the wealthy among us help the needy; and we always keep together" (anf01 16496–16497; grc 1756–1757), leading straight into the Sunday. D.
5. **Sold to feed others.** "Many, too, have surrendered themselves to slavery, that with the price which they received for themselves, they might provide food for others" (anf01 2262–2265). A hard moment that defines them, in their own voice. D (no names, no place given).
6. **The Lord's day at Corinth.** "To-day we have passed the Lord's holy day, in which we have read your epistle" (npnf201 25114–25115). D (through Eusebius, which the opening would have to credit).

Candidate endings, on the subject: Rome's prayer, "the fallen raise … fill the hungry; redeem those of us in bonds" (anf09 17549–17553); the scattered bread (if not used to open); Dionysius's Lord's-day reading; Aristides's escort of the dead "as if he were setting out from one place to another near" (if Stop 1 brings him in).
