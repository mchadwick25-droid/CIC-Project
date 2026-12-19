Review round 1, alx record stretch revision, 2026-12-19, reviewer: independent Opus subagent
Verdict: REVISE (3 blocking)

Scope: branch `claude/records-stretch-revision`, commit 28da8c69. Records: records/alx/doctrinal_witness/alx.dw.councils.md, alx.dw.empire.md, alx.dw.god.md, alx.dw.original-sin.md; records/alx/force/alx.force.post-nicene-authority-shift.md; records/alx/term/alx.term.psyche.md; new source record records/alx/source/alx.source.athanasius-contra-gentes.md. Opened: each record in the working tree, `git diff origin/main` for each, the drafter's empire notes, and every cited line range in cic/texts/ (anf02, anf04, anf09, npnf201, npnf202, npnf204, the Lommatzsch Romans Latin), plus the headings above each range. Limits searched: "original sin" / "peccat* origin*" / "origin* peccat*" across every file the alx source records list; Eusebius VI.8 and Jerome De viris (npnf203) for Demetrius; the whole Festal Index (npnf204 64044-64500) for the departures; Socrates and npnf204 for "325"; npnf201 for the Life of Constantine on the summons.

## Findings

1. alx.dw.councils, `text`
Record: "Later he wrote against him to the bishops throughout the world. His only charge was a deed of Origen's youth."
Source: npnf201, lines 33228-33233 (Eusebius HE VI.8.5): "But Demetrius, having nothing else that he could say against him, save this deed of his boyhood, accused him bitterly, and dared to include with him in these accusations those who had raised him to the presbyterate." npnf203, lines 40535-40538 (Jerome, De viris 54): "having been ordained presbyter by Theoctistus and Alexander, bishops of Cæsarea and Jerusalem, he offended Demetrius, who was so wildly enraged at him that he wrote everywhere to injure his reputation."
BLOCKING. "Nothing else he could say" is Eusebius's own judgment, and Eusebius was not of Alexandria. The record voices it as plain fact. The same chapter shows Demetrius also accusing Origen's ordainers, and Jerome, a source of this world, gives the ordination as what enraged him. "His only charge" is a false limit.
Fix: "Eusebius says that deed of his youth was all Demetrius could hold against him. Jerome says Demetrius was angry that bishops in Palestine had ordained him."

2. alx.dw.empire, `text`
Record: "After 325 the empire stood behind the council."
Source: npnf204, lines 24819-24822 (Apologia contra Arianos 59): "he caused the Emperor also, Constantine, of blessed memory, to write to me, threatening me, in case I should not receive Arius and his fellows"; lines 60567-60569 (Ad Afros 2): "the others were got together by force, by reason of hatred and contention"; line 64366 (Festal Index XXIX): "Then Georgius entered ... and acted with excessive violence."
BLOCKING. A blanket claim for the whole period after 325. The record's own sources show the emperor pressing Athanasius to take back Arius, whom the council had condemned, and later synods held "by force" against Nicaea. The sentence also sits badly with the record's own next paragraph.
Fix: "In 325 the emperor stood behind the council. Later tellers say he called the bishops to Nicaea and sent Arius into exile by edict. But within ten years he wanted Arius taken back."

3. alx.dw.god, `positions` [4]
Record: "Clement and Origen spoke of God's Word as teacher and as physician of the soul, one who may heal slowly so the cure lasts."
Source: anf04, lines 27353-27354 (De Principiis II.10.6): "known to Him alone who is the physician of our souls"; lines 27361-27362: "God our Physician"; line 28412 (III.1.13): "so, in like manner, God also ... in much forbearance allows certain events to happen".
BLOCKING (attribution). In the passages cited, Origen's physician who delays the cure is God, not the Word. The position gives Origen's slow healing to "God's Word". The `text` gets this right ("Origen called God the physician of our souls"), so the position also contradicts the text.
Fix: "Clement called the Word our teacher and the physician of soul and body. Origen called God the physician of souls, who may wait so the cure is full."

4. alx.dw.original-sin, `text` and `use_note.means`
Record: "Our teachers believed something real went wrong at the root of humanity. Origen said all of us were in Adam's loins..." / means: "our teachers held that something went wrong at humanity's root, passing death to all."
Source: The only cited passages on Adam are Origen's (Comm. Rom. V.1, Lommatzsch lines 19690-19698; C. Celsum VII.50, anf04 59696-59698). Clement on the first man is in the vendored file but not cited: anf02, lines 18243-18251 (Protrepticus XI): "The first man, when in Paradise, sported free ... Man, that had been free by reason of simplicity, was found fettered to sins."
NON-BLOCKING. "Our teachers" stands on Origen alone as cited. "Passing death to all" is Origen's reading only, and Clement III.16 argues against part of it.
Fix: add the Protrepticus XI locus (anf02, lines 18243-18251). Change means to: "This witness says our teachers held that something went wrong at humanity's root. Origen said death passed from Adam to all. They differed on how far it touched a newborn child."

5. alx.dw.original-sin, `text`
Record: "In another book Origen wrote that a person becomes liable to sin once reason shows the difference between good and evil. From then on each of us adds sins of our own, by our own free choice."
Source: anf04, lines 23704-23706 (De Principiis I.3.6): "how long a time man is without sin, and from what period he is liable to it ... from the time they are made capable of understanding and knowledge".
NON-BLOCKING. "Adds" implies sin is already there before reason wakes. This passage says the person is "without sin" until then, which is the point of the record's own tension.
Fix: "From then on each of us sins by our own free choice."

6. alx.dw.original-sin, `positions` [2]
Record: "Clement denied that a newborn falls under Adam's curse."
Source: anf02, lines 36874-36876 (Strom. III.16, Latin): "Dicant ergo nobis, ubi fornicatus est infans natus? vel quomodo sub Adæ cecidit exsecrationem, qui nihil est operatus?"; lines 36880-36881: "et si is 'in peccatis fuit conceptus,' at non ipse in peccato, neque vero ipse peccatum."
NON-BLOCKING. The question is rhetorical and put to opponents ("Dicant ergo nobis", "let them tell us"). The flat "denied" holds only when read with the explicit sentence that one conceived in sins "is not himself in sin". Better to rest the position on Clement's own words. (I checked the record's English against the Latin: "How ... has a newborn who has done nothing fallen under Adam's curse?" is accurate.)
Fix: "Clement asked how a newborn who has done nothing could fall under Adam's curse. One conceived in sins, he said, is not himself in sin."

7. alx.term.psyche, `confidence.divergence_note`
Record: "The Athanasius lines come from Against the Heathen, which has no source record in this world yet."
Source: records/alx/source/alx.source.athanasius-contra-gentes.md exists on this branch (added in this diff) and is cited in this record's `sources`.
NON-BLOCKING (must fix). The note is out of date and false as it stands.
Fix: delete that sentence.

8. alx.term.psyche, `senses.translational`
Record: "The soul lives in the body as a guest, ready to leave when called."
Source: anf02, lines 40552-40555 (Strom. IV.26): "Now the soul of the wise man and Gnostic, as sojourning in the body, conducts itself towards it gravely and respectfully, not with inordinate affections, as about to leave the tabernacle if the time of departure summon."
NON-BLOCKING. Clement says this of the soul of "the wise man and Gnostic", not of every soul. "Ready to leave when called" describes how that wise soul behaves.
Fix: "The wise soul lives in the body as a sojourner, ready to leave when called."

9. alx.term.psyche, `senses.informational`
Record: "Origen gave the common account: a soul is a living thing that feels and moves."
Source: anf04, lines 26513-26517 (De Principiis II.8.1): "For soul is defined as follows: a substance φανταστική and ὁρμητική, which may be rendered into Latin ... sensibilis et mobilis."
NON-BLOCKING. The definition makes the soul a substance, not a living thing.
Fix: "Origen gave the common account: a soul is a substance that feels and moves."

10. alx.dw.god, `text`
Record: "Origen said we know him as we know the sun."
Source: anf04, lines 22667-22668 (I.1.1): "Because He is called light, shall He be supposed to have any resemblance to the light of the sun?"; lines 22788-22796 (I.1.6; "a sort of rays" at 22795): "Our eyes frequently cannot look upon the nature of the light itself ... the works of Divine Providence ... are a sort of rays, as it were, of the nature of God".
NON-BLOCKING. Read alone, the lead sentence says more than Origen does. He offers a "similitude" and has just denied that God is like the sun's light. The following sentences of the text are faithful.
Fix: "Origen used a likeness from the sun."

11. alx.dw.god, `text`
Record: "And the Father is never without his Son."
Source: anf02, lines 40896-40897 (Strom. V.1): "Nor is the Father without the Son; for the Son is with the Father."
NON-BLOCKING. "Never" adds a claim about all time that the sentence does not make.
Fix: "And the Father is not without his Son, for the Son is with the Father."

12. alx.dw.god, `text`
Record: "The apostles taught that the Holy Spirit shares honor and dignity with the Father and the Son."
Source: anf04, lines 22481-22483 (De Principiis, Preface 4, Rufinus): "the apostles related that the Holy Spirit was associated in honour and dignity with the Father and the Son"; the editor's endnote at lines 22486-22492 quotes Jerome: "Origen declares the Holy Spirit to be third in dignity and honour after the Father and the Son".
NON-BLOCKING. This is Origen's report as Rufinus gives it, and the same file preserves a rival report of what Origen wrote. The record's divergence note covers Rufinus in general. This sentence should carry Origen's name, as the nearby sentences do.
Fix: "Origen wrote that the apostles taught that the Holy Spirit shares honor and dignity with the Father and the Son."

13. alx.dw.councils, `text`
Record: "In 325 the bishops met at Nicaea from all the world."
Source: None of the cited loci gives a year (De Decretis 3, 19-20, 25, 27; Ad Afros 1-2; Socrates I.8: searched, no "325"). The year is supplied by the NPNF editor at npnf202, line 3915 (endnote "May 20, 325 a.d.") on Socrates I.13, lines 3911-3914: "in the consulate of Paulinus and Julian, on the 20th day of May".
NON-BLOCKING. The year is right but stands on no cited passage.
Fix: add a locus "Socrates I.13 (the synod dated in the consulate of Paulinus and Julian, 20 May; editor gives 325; cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 3911-3915)". The same applies to "After 325" in alx.dw.empire.

14. alx.dw.councils, `positions` [3] (consistency with alx.force.post-nicene-authority-shift)
Record: "Athanasius wrote that the whole world had agreed to Nicaea."
Source: npnf204, lines 60499-60500 (Ad Afros heading): "Letter of Ninety Bishops of Egypt and Libya, including Athanasius."; line 60517: "To that council, accordingly, the whole world has long ago agreed".
NON-BLOCKING. A synodal letter. The force record correctly says "With other bishops he also wrote". The two records tell the same letter two ways.
Fix: "Athanasius and the bishops of Egypt wrote that the whole world had agreed to Nicaea."

15. alx.dw.councils, `tensions` [1]
Record: "Some say a council voted Jesus into being God. Athanasius said no. The council chose its words to guard what the fathers had handed down (De Decretis)."
Source: npnf204, lines 28363-28366 (De Decretis 25): "that they did not invent them for themselves ... but spoke what they had received from their predecessors".
NON-BLOCKING. Athanasius answers the charge that the words were invented. He never meets the modern claim the tension sets up, so "Athanasius said no" puts words in his mouth. "(De Decretis)" is a citation inside a spoken field.
Fix: "Some say a council voted Jesus into being God. Athanasius said the council did not invent its words. It used them to guard what the fathers had handed down."

16. alx.dw.councils `text` and alx.dw.empire `text` ("Our later tellers say ...")
Record: "Our later tellers say the emperor called the bishops to Nicaea by letter." (councils); "Our later tellers say the emperor called the bishops ..." and "Our later tellers say soldiers brought Gregory" (empire).
Source: Socrates is the only cited basis (npnf202, 2682-2690, 2962-2966, 6125-6128). He wrote at Constantinople, after this world's window ends in 400. In-window witnesses exist in vendored files: npnf201, line 64275 (Eusebius, Life of Constantine III.6, "How he ordered a Council to be held at Nicæa"); npnf204, line 60569 (Ad Afros 2, "For the former council was summoned").
NON-BLOCKING. "Our" claims a later outsider as the community's own teller. The summons can stand on Eusebius, who lived at the time.
Fix: drop "Our" ("Later tellers say ..."). Optionally add the Life of Constantine III.6 locus for the summons.

17. alx.dw.empire, `text` (Gregory)
Record: "Our later tellers say soldiers brought Gregory to take his seat."
Source: npnf202, lines 6125-6127 (Socrates II.11): "Syrian, the military commander, and the corps of heavy armed soldiers, five thousand in number, conducted Gregory to Alexandria"; npnf204, lines 64356-64359 (Festal Index XXVIII, 355-6): "Syrianus Dux ... at night entered Theonas with his soldiers"; Athanasius's Encyclical §§2-4 (npnf204, lines 21216-21350; Gregory announced at 21225, Philagrius at 21284) names the prefect Philagrius and the mob at Gregory's entry.
NON-BLOCKING. Attributed, so not false. But the vendored texts show Socrates folding Syrianus of 356 into Gregory's arrival of 339. A first-hand account of Gregory's entry is in the file.
Fix: "Athanasius wrote that Gregory came in with the prefect behind him, and a mob did great violence." Cite Encyclical §§2-4 by its line range. If the Socrates line is kept, drop "Our".

18. alx.dw.empire, `positions` [1]
Record: "Our bishop Dionysius fled once and was sent away once."
Source: npnf201, lines 40297-40300 (HE VII.11.15): "When I was first ordered to go to Cephro ... But when I was told that I was to remove to the district of Colluthion".
NON-BLOCKING. The count "once ... once" is narrower than the source, which has a second forced move under Valerian.
Fix: "Our bishop Dionysius fled under Decius and was sent away under Valerian."

19. alx.dw.empire, `text`
Record: "The emperor gave him no hearing and sent him away into Gaul."
Source: npnf204, lines 26125-26127 (Apologia contra Arianos 87): "instead of granting me a hearing, he sent me away into Gaul"; lines 64149-64152 (Festal Index VIII): "after eight days he presented himself before the Emperor Constantine, and spoke plainly. But his enemies ... influenced the Emperor, who suddenly condemned him to exile".
NON-BLOCKING. Athanasius's own account, voiced as fact. The Index says he did speak before the emperor.
Fix: "Athanasius says the emperor gave him no hearing and sent him away into Gaul."

20. alx.dw.empire, `text`
Record: "Yet an imperial command also let Athanasius rebuild the Caesareum, which our church had received, after it burned."
Source: npnf204, lines 64488-64490 (Festal Index XL): "He [Athan.] began to build anew the Cæsareum ... having been honoured with an imperial command by Trajanus Dux."
NON-BLOCKING. "Let" turns a command into a permission.
Fix: "Yet under an imperial command Athanasius rebuilt the Caesareum, which our church had received, after it burned."

21. alx.dw.empire, `text` (close)
Record: "It brought both help and a heavy hand at once. And it shows a church learning to live with both."
Source: none of the cited passages speaks of the church learning to live with the empire.
NON-BLOCKING. The closing frame is added. The sentence before it already sums up the sources fairly.
Fix: delete "And it shows a church learning to live with both."

22. alx.dw.empire, `confidence.divergence_note`
Record: "it calls only the first an exile and the others flights or withdrawals."
Source: npnf204, lines 64417-64419 (Festal Index XXXIV): "Athanasius the Bishop returned to the Church, after his flight, by the command of Julianus Augustus, who pardoned all the Bishops and Clergy in exile".
NON-BLOCKING. The Index puts his return among those "in exile". The note is close but not exact.
Fix: "it names only the first an exile outright; the others it tells as flights or withdrawals, though it counts his return in 362 among the pardon of those in exile."

23. alx.force.post-nicene-authority-shift, `description` (first sentence)
Record: "After Nicaea our bishop wrote to hold the churches to its faith. Each year he sent a Festal Letter ..."
Source: npnf204, lines 60947-60948 (Ad Afros 10): "let the Faith confessed by the Fathers at Nicæa alone hold good among you"; lines 67404-67406 (Letter XI.13): "nor according to the teaching of the Arians". The Index heading (64063-64069) and Letters XII and XIX give the yearly letters' business as Easter, the fast and the bishops' names.
NON-BLOCKING. The purpose is true of Ad Afros and of warnings in some letters. As the lead sentence, though, it frames the whole yearly letter series as written to hold the churches to Nicaea. The record then lists other business.
Fix: "After Nicaea our bishop kept writing to the churches. Each year he sent a Festal Letter ..." Then, after the Arian sentence: "In one letter, with other bishops, he told the bishops of Africa that the faith confessed at Nicaea was enough."

24. alx.force.post-nicene-authority-shift, `manifestations` [1]
Record: "a Festal Letter each year to all the towns under our bishop."
Source: Festal Index VIII, IX, XII-XIV, XXX-XXXIII (npnf204 64151-64223, 64362-64409): "he wrote no Festal Letter", "unable to write a Festal Letter", "Neither this year did the Pope write".
NON-BLOCKING. "Each year" conflicts with manifestation [3] and the description's last sentence.
Fix: "a Festal Letter most years to all the towns under our bishop. It named the day of Easter and urged the fast."

Note on confidence: `citation_specificity: A` / `verification_state: verified-direct` on alx.dw.councils, alx.dw.empire and alx.dw.god holds only once findings 1-3 are fixed. On original-sin and psyche it holds as is, except for the stale psyche note (finding 7).

## Checked and found sound

- alx.dw.original-sin: 7 loci opened, headings confirmed (Comm. Rom. Liber V opens at Lommatzsch 19100; section 9 sits between "8." at 23088 and "10." at 24369; C. Cels. VII ch. L at 59661; Strom. III Caput XVI at 36859; Paed. I ch. II at 18734). I checked the Latin myself. "Even a child one day old ... is not clean of sin" renders "a quo mundus negatur quis esse, et si unius diei fuerit vita ejus". "the church received a tradition from the apostles, to baptize even little children" renders "ecclesia ab Apostolis traditionem suscepit, etiam parvulis baptismum dare". The Clement question is accurate. The limit "original sin is not found in our writings" holds: every hit in the world's files is an editor's note or a later writer (anf04 31318, npnf204 2869/8979/43906/53474, anf06, anf08, npnf203, npnf214). The tension on Origen's two answers is supported (I.3.6 vs Comm. Rom. V.9 and C. Cels. VII.50). II.8.3-4 is correctly framed as discussion, not dogma.
- alx.term.psyche: 6 loci opened (Paed. I.2-3; Strom. IV.26 heading at 40510; De Princ. Preface 5, I.1.5, II.8.1-5; Contra Gentes §§31-34 at 14261-14450). Matched: "neither is good or bad by nature", "diverse, not opposite", "not shut in ... small dimensions", the lyre (14296-14299), the mirror (14446-14448). "God breathed into the man, and he became a living soul" is carried by De Princ. II.8.1 (anf04 26547-26549) and echoed by Paed. I.3 (18825-18828).
- alx.dw.god: 9 loci opened. Preface 3-5 (22439-22537) matches the plain/open line and the soul's origin as an open point. II.4.1/II.5.1 headings and text match "the God of the law" claim. Clement Paed. I.8 heading matches. Comm. John II.2 (Book II ch. II at 22515) matches "the only true God" and participation. Strom. V.12 heading at 42850 and V.1/IV.25 confirmed. The physician passages II.10.6 (27353-27366) and III.1.13 ("13." at 28390) say what the loci say, with "more perfect recovery" against "a superficial cure". The Rufinus prologue in the divergence note (22338-22343) is quoted accurately.
- alx.dw.councils: 8 loci opened. De Decretis 3 (three hundred; all subscribed, Eusebians too), 19-20 (Scripture first, then "of the essence"), 25 and 27 (received from predecessors) match. Eusebius VI.3.8, VI.8.3-5, VI.29.4, VI.35 match. VII.24 matches (three days, morning till evening, not ashamed to change, Nepos loved but truth most). Ad Afros 1-2 matches. Socrates I.8 matches, and the divergence note on the five who refused is fair.
- alx.dw.empire: 9 loci opened. I counted the departures myself from the Index: VIII (exile to Gaul), XI (flight, 339), XXVIII-XXIX (escape and flight, 356), XXXV (left the city under Julian's decree), XXXVII (withdrew, 365). That is five. XXXIX is about Lucius, not Athanasius, and is correctly left out. Leonides, Cephro, Gallienus, Antony in VA 46, the corn charge (Apol. 87), Constantine's letter (Apol. 59), George "with excessive violence" (Index XXIX) and the Caesareum (Index XXXVII, XXXVIII, XL) all match. The NPNF intro (62126-62133) supports "somewhat later" for the Index.
- alx.force.post-nicene-authority-shift: 6 loci opened. The Index heading (Pentapolis to the Thebais), Letter XI.13, Letter XII to Serapion (forty days; new bishops), and Letter XIX.10 ("that ye may know to whom to write", exact at 68397) match. Ad Afros 10 (Ursacius and Valens; Nicaea alone) matches. "Often did not go out" fits the Index. `formation_confidence: Inferential-Thin` with the divergence note is an honest account: the spoken description is documented, and the note says plainly that the name, kind, cell and relations are the project's reconstruction.
- alx.source.athanasius-contra-gentes: rights from `<DC.Rights>Public Domain</DC.Rights>` confirmed. The division opens at line 12730 (`<div2 title="Contra Gentes. (Against the Heathen.)"`). "Two parts of a single work" is confirmed at 12075. The date "in or shortly before 318" is confirmed at 12090-12092, inside the cited 12082-12092.
- All six records: body after the closing `---` is empty, `use_note.status: provisional` where present, and the register speaks as the community. Across the six records, Origen's reserve about the soul (god, original-sin, psyche loci), the Word as physician (god, original-sin, psyche) and Nicaea/Athanasius are told consistently, apart from findings 3, 14 and 16.

## Disposition

Written by the build thread after the review, 2026-12-20. The three blocking findings are substantial, so the revised records go to a round 2 recheck.

- Finding 1 (blocking): applied. The text now reads "Eusebius says a deed of Origen's youth was all Demetrius could hold against him. Jerome says Demetrius was angry that bishops in Palestine had ordained him." A Jerome locus is added (De viris illustribus 54, npnf203 40535-40538).
- Finding 2 (blocking): applied by removing the blanket sentence. The text now reads "Later tellers say the emperor called the bishops to Nicaea in 325. They say his edict sent Arius into exile. Yet the emperor also turned on our own bishop."
- Finding 3 (blocking): applied as worded.
- Finding 4: applied. A Protrepticus XI locus is added (anf02 18243-18251) and use_note.means is reworded.
- Findings 5 to 12, 14, 15, 18 to 20, 22, 24: applied as worded.
- Finding 13: applied. A Socrates I.13 locus (npnf202 3911-3915) is added to alx.dw.councils and alx.dw.empire.
- Finding 16: applied. "Our later tellers" is now "Later tellers" in both records.
- Finding 17: applied from the record's existing Festal Index XI locus, with no new source record: "They say Gregory came into the city as bishop four days after one flight." The Socrates II.11 lines are no longer cited.
- Finding 21: applied. The closing sentence is deleted.
- Finding 23: applied in part. The description now opens "After Nicaea our bishop kept writing to the churches. Most years he sent a Festal Letter ...". The Africa letter sentence keeps its wording.
- After these changes alx.dw.empire's text was split in two places to stay above the reading-ease floor; no claim changed.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
