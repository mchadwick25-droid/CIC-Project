missed_sources: 24
row_faults: 4

# Research check: tertullian-s-voice

Kind: tradition (per `Record.json` and the batch order; the census entry reads person, told within latin-apologists). Checked against `Research.md` as it stands on 2026-12-09.

`python checks/check_record.py --research` printed only "the record is in step", with no `look` lines, so the twelve rows below were chosen by hand across the sources. `shelf_leads.py` was not run, as ordered; the Library was searched by plain search. Note: `cic/texts/INDEX.sqlite` now exists, so the shelf leads the research file says "remain to be run" can now be run by the hand that mends the file.

All files below are in `cic/texts/`.

## 1. Held sources the file misses

### Parts of his own sources with no row

**M1. Apology 42: Christians live, trade and serve beside their neighbours.** The core table for S1 lists ch. 1-3, 4-16, 17-21, 28-36, 37-39, 40 and 50. Ch. 22-27 and 41-49 are not tested against the book's own divisions. Ch. 42 bears directly on the subject. `anf03_tertullian.xml` 4113-4123:
"How in all the world can that be the case with people who are living among you, eating the same food, wearing the same attire, having the same habits, under the same necessities of existence? We are not Indian Brahmins or Gymnosophists, who dwell in woods and exile themselves from ordinary human life." … "So we sojourn with you in the world, abjuring neither forum, nor shambles, nor bath, nor booth, nor workshop, nor inn, nor weekly market, nor any other places of commerce. We sail with you, and fight with you, and till the ground with you"
Adds: daily life in their own voice. It is a needed weight against theme D (life apart), and a second witness on soldiering that stands against R22 and S6.

**M2. The Chaplet 11: whether warfare is proper at all for Christians.** The core table marks ch. 2-15 as "covered by R26". Ch. 11 is a separate argument, and it gives a ruling on believers already in the army. `anf03_tertullian.xml` 8251-8253: "I think we must first inquire whether warfare is proper at all for Christians." And 8288-8295: "If faith comes later, and finds any preoccupied with military service, their case is different" … "when a man has become a believer, and faith has been sealed, there must be either an immediate abandonment of it, which has been the course with many; or all sorts of quibbling will have to be resorted to in order to avoid offending God"
Adds: his own reasoning on soldiers, and his report that many left the army.

**M3. To Scapula 3-4: the first persecutor in Africa, healings, and Severus's protection.** The core table puts ch. 3-5 under R31 and R32, but no row comes from ch. 3 or 4. `anf03_tertullian.xml` 8777-8778: "Vigellius Saturninus, who first here used the sword against us, lost his eyesight." And 8832-8848: "The clerk of one of them who was liable to be thrown upon the ground by an evil spirit, was set free from his affliction" … "Even Severus himself, the father of Antonine, was graciously mindful of the Christians; for he sought out the Christian Proculus, surnamed Torpacion, the steward of Euhodias, and in gratitude for his having once cured him by anointing, he kept him in his palace till the day of his death." … "Both women and men of highest rank, whom Severus knew well to be Christians, were not merely permitted by him to remain uninjured; but he even bore distinguished testimony in their favour, and gave them publicly back to us from the hands of a raging populace."
Adds: new events in Africa, the community's healing and exorcism, and kindness from the emperor in his own report. It is also a time marker: Severus is spoken of as past and as "the father of Antonine". The Dates table lacks it.

**M4. A Treatise on the Soul 55: Perpetua's vision.** The core table puts ch. 10-58 under "teaching segment". Ch. 55 names a martyr. `anf03_tertullian.xml` 19458-19461: "How is it that the most heroic martyr Perpetua on the day of her passion saw only her fellow-martyrs there, in the revelation which she received of Paradise". The file sets aside the Passion of Perpetua because it "does not name him". This is the reverse: he names her.
Adds: a connection, with a row, to the Perpetua entry. The Connections table lacks it.

### Passages in the later sources the file already uses, with no row

**M5. Augustine, On Heresies 86 (S37): God a body, and souls turned into demons.** R107 stops at "corpus esse contendit". `augustine_arian-sermon-collatio-maximinum-pl42-lat_migne1886.txt` 2838: "neque hanc tantum, sed ipsum etiam Deum" (not only the soul, but God himself; the editor's note at 2847 gives the fuller reading "ipsum etiam Deum corporeum esse"). And 2873-2874: "Dicit sane etiam ipse animas hominum pessimas post mortem in daemones verti" (he also says that after death the souls of the worst men are turned into demons).
Adds: two further points of his teaching as an opponent reports them.

**M6. Vincent, Commonitory 18 (S39): the turn as Vincent tells it.** R109 and R110 stop at "a great trial in the Church". `npnf211_sulpitius-severus-vincent-lerins-cassian.xml` 13581-13582 and 13596-13598: "contrary to the injunction of Moses, by asserting the novel furies of Montanus" … "which arose in the Church, and those mad dreams of new doctrine dreamed by mad women, to be true prophecies, he deservedly made both himself and his writings obnoxious to the words"
Adds: an opposing account of his turn (theme H). The file's H column for others has only Jerome and Augustine.

**M7. Eusebius, Church History III.33 (S35): the Pliny and Trajan account.** Not among the four passages used. `npnf201_eusebius-church-history-life-of-constantine.xml` 19555-19556: "We have taken our account from the Latin Apology of Tertullian which we mentioned above."
Adds: a fourth use of the Apology by Eusebius (theme J, and "What came of them").

**M8. Jerome, Letter 70.5, to Magnus (same file as S34).** `npnf206_jerome-principal-works.xml` 16704-16707: "Can anything be more learned or more pointed than the style of Tertullian?" … "His Apology and his books Against the Gentiles contain all the wisdom of the world."
Adds: Jerome's highest praise of the Apology and Ad Nationes. It stands against R95 and R97, and the file holds only Jerome's colder verdicts.

**M9. Jerome, Letter 22.22, to Eustochium (same file).** `npnf206_jerome-principal-works.xml` 6133-6135: "you should read Tertullian “to a philosophic friend,” and his other treatises on virginity"
Adds: a lost work, which the Not held list lacks, and his books on virginity read in Rome in 384.

**M10. Jerome, Letter 48.4 and 48.19, to Pammachius (S34 uses only 48.13).** `npnf206_jerome-principal-works.xml` 10121-10122: "Read Tertullian, read Cyprian, read Ambrose, and either accuse me with them or acquit me with them." And 10187-10189: "among ourselves, Tertullian, Cyprian, Victorinus, Lactantius, Hilary."
Adds: his teaching on marriage used as cover by a later writer.

**M11. Jerome, Letter 61.2, to Vigilantius (same file).** `npnf206_jerome-principal-works.xml` 15120-15123: "My opinion is that we should sometimes read him for his learning just as we read Tertullian, Novatus, Arnobius, Apollinarius and some other church writers both Greek and Latin, and that we should select what is good and avoid what is bad"
Adds: how he was read after being judged a heretic (theme J).

**M12. Jerome, Letter 5.2, to Florentius (same file).** `npnf206_jerome-principal-works.xml` 4036-4040: "the old man Paul" … "writes that Rufinus has his copy of Tertullian, and urgently requests that this may be returned."
Adds: his books passing from hand to hand. The editor's note points to Letter X, to Paul of Concordia, the old man of R87. Check whether it is the same man before any tie is drawn.

**M13. Jerome, Letter 85.5, to Paulinus (same file).** `npnf206_jerome-principal-works.xml` 19519-19522: "Your second question is discussed by Tertullian in his books on Monogamy where he declares that the children of believers are called holy because they are as it were candidates for the faith". The editor's note gives the place as To His Wife ii. 2.
Adds: his teaching used as an authority, about 400.

**M14. Jerome, Against Jovinian I.13 and I.26 (same file).** `npnf206_jerome-principal-works.xml` 34849-34850: "Tertullian, while still a young man, gave himself full play with this subject." And 35625-35627: "Tertullian, more over, relates that he was sent to Rome, and that having been plunged into a jar of boiling oil he came out fresher and more active than when he went in."
Adds: a second lost early work on marriage, and his report on John (Prescription 36) carried on by Jerome.

**M15. Jerome, Against Vigilantius 8 (same file).** `npnf206_jerome-principal-works.xml` 40179-40182: "It found, however, an opponent in Tertullian, a very learned man, who wrote a famous treatise which he called most correctly Scorpiacum"
Adds: Scorpiace (S17) read and used against a new opponent.

**M16. Jerome, Lives 5, 7 and 18 (S32 uses 24, 40, 53 and 70).** `npnf203_theodoret-jerome-gennadius-rufinus.xml` 39450-39451: "either according to Tertullian to be the work of Barnabas". And 39510-39515: "Moreover Tertullian who lived near those times, mentions a certain presbyter in Asia, an adherent of the apostle Paul, who was convicted by John of having been the author of the book" … "resigned his office of presbyter". And 39883-39884: "Tertullian also in his work On the hope of the faithful, Victorinus of Petau and Lactantius follow this view."
Adds: the lost On the Hope of the Faithful, which the Not held list lacks, and his reading of Christ's reign on earth. Also a second witness that Jerome carried on R63 (the Thecla presbyter) and his view of Hebrews.

**M17. Jerome, Apology against Rufinus II (same file as S40): the Trinity book is not his.** `npnf203_theodoret-jerome-gennadius-rufinus.xml` 53841-53847: "he tells us that a book by Tertullian entitled “On the Trinity” is read as one of his works by the partisans of the Macedonian heresy at Constantinople. In this charge of his he tells two falsehoods. The book in question is not Tertullian’s, nor does it pass under the name of Cyprian. It is by Novatian and is called by his name"
Adds: a held opposing account to R111. See row fault F4.

**M18. Rufinus, Apology in Defence of Himself, and Jerome, Apology against Rufinus II and III: his view of the soul's origin, and "talent, but heresy".** `npnf203_theodoret-jerome-gennadius-rufinus.xml` 46031-46032 (Rufinus): "I think that this was the opinion of Tertullian or Lactantius among the Latins". Jerome answers at 53194-53195: "You spare Tertullian and Lactantius so as not to condemn Origen with them." And 55807-55809, Book III: "a second by Tertullian and Lactantius". And 55662-55663, Book III: "In the case of Tertullian we praise his great talent, but we condemn his heresy."
Adds: his teaching that the soul passes from parent to child, as two later writers dispute it, and a one-line verdict that sums up theme J.

**M19. Rufinus, On the Adulteration of the Works of Origen (S40), a second passage.** `npnf203_theodoret-jerome-gennadius-rufinus.xml` 45498-45501: "will understand it most fully if he will read the books of Tertullian written against Marcion."
Adds: Against Marcion (S11) read and pointed to as an authority, about 400.

### Held sources the file lacks altogether

**M20. Gennadius, Lives of Illustrious Men 15, Commodian.** `npnf203_theodoret-jerome-gennadius-rufinus.xml` 42436-42437: "Following Tertullian, Lactantius and Papias as authorities he adopted and inculcated in his students good ethical principles"
Adds: a later Latin writer who followed him. Gennadius continued Jerome's Lives, late 400s.

**M21. Augustine, City of God VII.1.** `npnf102_augustine-city-of-god-christian-doctrine.xml` 12603-12605: "In respect to which matter I do not say what Tertullian said, perhaps more wittily than truly, “If gods are selected like onions, certainly the rest are rejected as bad.”"
Adds: Augustine reading and quoting Ad Nationes II.9 or the Apology. A second Augustine voice, warmer than R108.

**M22. Augustine, On the Soul and its Origin II.9.** `npnf105_augustine-anti-pelagian-writings.xml` 14868: "I congratulate him that herein, at all events, he has kept himself uninfluenced by the ravings of Tertullian. For he insisted, that as the soul is corporeal, so likewise is God."
Adds: an opponent's verdict on R115 and R107. The file holds no opposing voice on his teaching about the soul.

**M23. Isidore of Seville, Etymologies VIII.5.60.** `isidore-seville_etymologiae-origines-lat_lindsay1911.txt` 17908-17911: "Tertullianistae dicti a TertuUiano presbytero Africanae provinciae, civitatis Carthaginensis, animam inmortalem esse, sed corpoream praedicantes, et animas hominum peccatorum post mortem in daemones verti putantes." (The Tertullianists, named from Tertullian, a presbyter of the province of Africa, of the city of Carthage. They teach that the soul is immortal but bodily, and hold that after death the souls of sinful men are turned into demons.)
Adds: the Tertullianists' name and teaching, carried into the 600s (theme J, and "What came of them").

**M24. Later Latin chronicles carrying Jerome's Chronicle entry.** `chronica-minora-2_marcellinus-victor-tunnunensis-biclaro-isidore-mgh-aa-11-lat_mommsen1894.txt`, Cassiodorus's Chronicle, 13814-13816: "Tertullianus Afer Christianorum scriptor celeberrimus habetur." (Tertullian the African is held the most famous writer of the Christians.) Isidore's Chronicle 286, 42297: "Tertullianus Afer in ecclesia insignis habetur." (Tertullian the African is held renowned in the church.) Both cite "Hier. a. 2224".
Adds: Jerome's notice, R94, carried on by later chroniclers.

Searched and found nothing new: Filastrius (`filastrius_..._csel38`) has editors' notes and a pseudo-Tertullian title only. Cassiodorus's Institutes and Isidore's other works hold editors' references. Hilary (NPNF II.9), Athanasius, Cyril, Gregory Nazianzen, Basil, Ambrose, Leo, Socrates and Sozomen, and the councils volume name him only in editors' notes or introductions. ANF 5-7 hold editors' notes, apart from Lactantius V.1 and V.4, which the file already uses. No held text by Pacian or Praedestinatus, and no pagan outsider who names him, was found.

## 2. Sides missed

- **His own voice:** well covered, but lopsided towards separation. Apology 42 (M1), The Chaplet 11 (M2) and To Scapula 4 (M3) give the side of shared daily life, Christian soldiers, healing, and the emperor's protection. Without them the record reads as "life apart" alone.
- **Opponents:** the file has Jerome's and Augustine's verdicts on his turn. It lacks Vincent's account of the turn (M6), Augustine's attack on his teaching about the soul (M22, M5), and Jerome's denial of Rufinus's Trinity story (M17).
- **Outsiders:** no held pagan or outside witness names him. This should be stated once as a limit of the record. The file implies it but does not say it.
- **Later writers:** the warm side of Jerome (M8, M11, M18) and of Augustine (M21) is missing, and so is use of his books by name (M7, M9, M10, M13, M14, M15, M16, M19, M20). The heavy weight on "his style and his error" in Their own weight comes partly from these gaps. The two lost works (M9 "to a philosophic friend"; M16 On the Hope of the Faithful) and the early work on marriage (M14) belong in Not held.

## 3. Twelve rows tested

Each row was opened at its file and lines.

| Row | Copied exactly | Confidence | Rendering keeps every clause | Result |
|---|---|---|---|---|
| R2 (S1) | yes, 1457-1459 | right | yes | sound |
| R12 (S1) | yes, 3895-3904 (ellipses mark skipped words) | right | yes | sound |
| R22 (S4) | yes, 6149-6171 (only italics markup differs) | right | none given | sound |
| R30 (S7) | yes, 8684-8688 | right | yes | sound |
| R34 (S9) | yes, 15805-15821 | right | none given | sound |
| R45 (S11) | yes, English 23458-23460; Latin Kroymann 15393-15394 | right | yes | sound |
| R57 (S16) | yes, English 51561-51569; Latin 12221-12227 | right | yes | sound |
| R74 (S26) | yes, 4806-4828 | right | none given | sound |
| R85 (S31) | yes, 11733-11737 | right | yes | sound |
| R87 (S32) | yes, English 40500-40505; Latin 55618-55625 | right | yes ("jam grandis aetatis" may go with Cyprian, as the English takes it, rather than with the notary; worth a note, not a fault) | sound |
| R103 (S36) | yes, Latin 22707-22710 | right | no: see F1 | fault |
| R105 (S37) | yes, Latin 2827-2835 | right | no: see F2 | fault |

Also opened and found sound: R66, R69, R81, R86, R109.

### Row faults

**F1. R103, rendering.** "in eloquendo parum facilis" is rendered "not fluent in speaking". Lactantius is judging his style as a writer. In modern English "speaking" means oral delivery, so it misleads. Mend: "not easy in his style" or "not fluent as a writer".

**F2. R105, rendering adds what the quote does not hold.** The quoted words skip "me autem ibi posito ante aliquot annos … omni ex parte consumpti sunt" (2831-2833) and stop at "quae nuncetiam notissima est". Yet the rendering includes "While I was there some years ago they came wholly to an end" and "handed over their basilica" ("Catholicz tradiderunt", 2835). Mend: quote every clause the rendering gives, through "tradiderunt" on line 2835, or cut the rendering to the quote.

**F3. R47, Contested on a source not held.** The row says "Irenaeus tells no such break", but Irenaeus is not in Sources held, and no file or lines are given. Irenaeus's silence is also not a differing account. Mend: either add the Irenaeus passage, with file and lines, as a held source that tells Valentinus's story another way, or rate the row "Documented (as an opponent's report; no other held source tells it)". The rest of the file handles one-witness polemic that way (R43, R44, R46).

## 4. Rows rated Contested

- **R47:** see F3.
- **R88:** says how they differ: Jerome alone gives the Roman clergy's envy as the reason, and Augustine (R106) gives none. Sound.
- **R111 (rated Documented, but held sources differ).** **F4.** Rufinus says a Trinity treatise "of Tertullian" was slipped among Cyprian's letters at Constantinople. Jerome, in the held Apology against Rufinus II (M17), answers that the book "is not Tertullian's, nor does it pass under the name of Cyprian. It is by Novatian". The row is rated "Documented (as Rufinus's report)" and does not say a held source denies it. Mend: rate it Contested and say how Rufinus and Jerome differ. Then check the "What came of them" line that rests on R111 and R92.

## Not done

The research file was not edited. The shelf leads were not run (see the note on `INDEX.sqlite` above).
