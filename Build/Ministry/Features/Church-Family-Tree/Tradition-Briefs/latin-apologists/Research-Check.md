```
missed_sources: 20
row_faults: 5
```

# Research check: The Latin Apologists

Subject `latin-apologists`, kind tradition. Checked against `Research.md` as it stood on 2026-12-08. `python checks/check_record.py --research` printed only "the record is in step", so it gave no `look` lines, and the twelve rows below were chosen across the sources.

`cic/engine/shelf_leads.py` was not run. The sweep was done by plain search of `cic/texts/`. Note for the mender: `cic/texts/INDEX.sqlite` is now present in this checkout (6.6 GB, dated 2026-12-08), although the research file says it was not built.

## 1. Held sources the file misses

Each item gives the file and lines, the lines quoted exactly, and what they add.

**M1. Tertullian, Apology 5: their own account of which emperors persecuted.** Chapters 4-6 are marked "the same plea; no new rows". Chapter 5 is not the same plea.
`anf03_tertullian.xml` 1828-1832: "Tiberius accordingly, in whose days the Christian name made its entry into the world, … brought the matter before the senate, with his own decision in favour of Christ." (A page tag and a note tag sit inside the name at 1828.)
1835-1837: "Consult your histories; you will there find that Nero was the first who assailed with the imperial sword the Christian sect"
1850-1854: "the letters of Marcus Aurelius, that most grave of emperors, in which he bears his testimony that that Germanic drought was removed by the rains obtained through the prayers of the Christians who chanced to be fighting under him."
Adds: the subject's own telling of the persecutions (Nero first, Domitian stopping, good emperors never enforcing), and the rain-miracle story. R127 cites Eusebius for "these things" with no S1 row behind it. Its Nero claim has an outside second witness, Tacitus, `tacitus_annals-15-44_church-brodribb1876.txt` 68: "Nero fastened the guilt and inflicted the most exquisite tortures on a class hated for their abominations, called Christians by the populace."

**M2. Apology 17: "the soul by nature Christian."** This part is marked as teaching. But it is the same argument as S4's core rows (R38, R39), and it is the Apology's best-known phrase.
`anf03_tertullian.xml` 2677-2683: "“God is great and good”—“Which may God give,” are the words on every lip. It bears witness, too, that God is judge, exclaiming, “God sees,” and, “I commend myself to God,” and, “God will repay me.” O noble testimony of the soul by nature" … "Christian!"
Adds: a second witness, inside S1, to R39. It is the subject's own phrase.

**M3. Apology 35: no laurels and no lamps on the emperors' feast days.** Chapters 28-36 have only R11.
`anf03_tertullian.xml` 3679-3683: "For why do we keep the votive days and high rejoicings in honour of the Cæsars with chastity, sobriety, and virtue? Why, on the day of gladness, do we neither cover our door-posts with laurels, nor intrude upon the day with lamps?"
Adds: a daily-life act that marked them out, and the charge of "a lower sacrilege" against the emperors (3687-3689). This is the other side of R11 and R31.

**M4. Apology 42: incense, temple revenues and alms.** R24 quotes only 4114-4125 of this chapter.
`anf03_tertullian.xml` 4146-4147: "We certainly buy no frankincense."
4153-4160: "At any rate, you say, the temple revenues are every day falling off:" … "how few now throw in a contribution!" … "Let Jupiter then hold out his hand and get, for our compassion spends more in the streets than yours does in the temples. But your other taxes will acknowledge a debt of gratitude to Christians; for in the faithfulness which keeps us from fraud upon a brother, we make conscience of paying all their dues"
Adds: the pagans' complaint about lost temple income (Growth), giving in the streets, and honest tax-paying.

**M5. Apology 43-44: who loses by them, and no Christian on the criminal lists.** These chapters are folded into "chs 40-45" with no row.
`anf03_tertullian.xml` 4173-4176: "there are some who in a sense may complain of Christians that they are a sterile race: as, for instance, pimps, and panders, and bath-suppliers; assassins, and poisoners, and sorcerers; soothsayers, too, diviners, and astrologers."
4197-4199: "You find no Christian there, except simply as being such; or if one is there as something else, a Christian he is no longer."
Adds: the claim that no Christian stands in the courts for a real crime. This is a core part of the Apology's case.

**M6. Apology 50: the names they were called, and death by burning.** Only R25 and R26 come from chapters 46-50.
`anf03_tertullian.xml` 4606-4612: "Therefore we conquer in dying;" … "we go forth victorious at the very time we are subdued. Call us, if you like, Sarmenticii and Semaxii, because, bound to a half-axle stake," … "we are burned in a circle-heap of fagots."
Adds: the opponents' nicknames for them, a manner of execution, and the subject's own phrase "we conquer in dying" (Latin note: "Vicimus cum occidimur").

**M7. "The third race": the opponents' name for them.** It is not in Rows or in Words to explain.
To the Nations I.8, `anf03_tertullian.xml` 9657-9658: "We are indeed said to be the “third race” of men."
9701-9704: "Take care, however, lest those whom you call the third race should obtain the first rank, since there is no nation indeed which is not Christian."
Second witness, Scorpiace 10, `anf03_tertullian.xml` 54874-54875: "heathen assemblages with their own circus, forsooth, where they readily join in the cry, Death to the third race?"
Adds: the opponents' name for them, the cry in the circus, and Tertullian's answer to it. Book I of S2 has only R27 and R28.

**M8. Commodian, Instructions LXV-LXIX: rebuke of usurers, a false peace, schism and worldly clergy.** Poems LXIII-LXXIX have only R71.
`anf04_tertullian4-minucius-felix-commodian-origen1-2.xml` 20986-20989: "or if thou hast lent on usury, taking twenty-four per cent, thou wishest to bestow charity that thou mayest purge thyself, as being evil, with that which is evil."
21002-21008: "The arranged time comes to our people; there is peace in the world; and, at the same time, ruin is weighing us down from the enticement of the world, (the destruction) of the reckless people whom ye have rent into schism." … "A treacherous peace is coming to you; persecution is rife; the wounds do not appear; and thus, without slaughter, ye are destroyed."
Adds: wrongdoing inside the church (usury among givers, schism, worldly shepherds in LXIX). The record's "Rebuke within" theme has 4 rows. This is the only inward voice in the record.

**M9. Commodian, Song of Defense, lines 7-8: his past in magic.** These lines fall inside R74's cited range but are left out by the "…".
`commodian_carmen-apologeticum-lat_dombart1887-csel-tei.txt` 112: "Non satis; his rebus criminosus denique Marsus"
141: "Paene fni factus herbas incantando malignas." (scan slip: fni for sum)
Adds: his own word that he nearly became a Marsian charmer, chanting harmful herbs. It is part of his turning, in his own voice. The rendering must go from the original: no English is held.

**M10. Cyprian, To Demetrianus 20: Christians pray for the persecutors.** Chapters 17-26 have only R81.
`anf05_hippolytus-cyprian-caius-novatian.xml` 46157-46161: "And yet we always ask for the repulse of enemies, and for obtaining showers, and either for the removal or the moderating of adversity; and we pour forth our prayers, and, propitiating and appeasing God, we entreat constantly and urgently, day and night, for your peace and salvation."
Adds: a Carthage witness from the 250s to the prayer for the empire, beside Tertullian's (R11, R15) and Arnobius's (R91). It answers the charge in R76 directly.

**M11. Cyprian, To Demetrianus 10: plague and famine at Carthage as the bishop saw it.** This part is marked "the same argument; no new row".
`anf05_hippolytus-cyprian-caius-novatian.xml` 45889-45896: "You complain that the heaven is shut up from showers, although in the same way the barns are shut up on earth. You complain that now less is produced, as if what had already been produced were given to the indigent. You reproach plague and disease, while by plague itself and disease the crimes of individuals are either detected or increased, while mercy is not manifested to the weak, and avarice and rapine are waiting open-mouthed for the dead."
Adds: what lay behind the charge in R76, as the accused tell it: grain hoarding, and the dying left without mercy in the plague.

**M12. Lactantius, Divine Institutes V.11: a whole assembly burned in Phrygia, with a second witness.**
`anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 4897: "some were swift to slaughter, as an individual in Phrygia, who burnt a whole assembly of people, together with their place of meeting."
Second witness, Eusebius, Church History VIII.11 (S17, not rowed here), `npnf201_eusebius-church-history-life-of-constantine.xml` 44531-44537: "of Phrygia, inhabited solely by Christians, was completely surrounded by soldiers while the men were in it. Throwing fire into it, they consumed them with the women and children while they were calling upon Christ." (The chapter opens "A small town" at 44497-44498.)
Adds: a new event of the persecution with two witnesses, one of them the subject's own. The same paragraph also says governors vied in cruelty for promotion. R106 comes from the next lines (4899).

**M13. Lactantius, Divine Institutes V.13: their numbers grow in persecution, and the lapsed come back.**
`anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 4937: "But since our number is continually increased from the worshippers of gods, but is never lessened, not even in persecution itself,—since men may commit sin, and be defiled by sacrifice, but they cannot be turned away from God" … "(for these persons sometimes call it a womanish and anile superstition)" … "the faith is always much stronger which is replaced through repentance."
Adds: a Nicomedia-era witness to Growth (the theme has no row from Lactantius), what the pagans called them, and the return of those who had sacrificed.

**M14. Lactantius, Divine Institutes VI.20: no warfare and no capital charge for the just.** Book VI has only R108.
`anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 5936: "Thus it will be neither lawful for a just man to engage in warfare, since his warfare is justice itself, nor to accuse any one of a capital charge, because it makes no difference whether you put a man to death by word, or rather by the sword"
Adds: an opposing voice inside their own record to the use made of R24. The Do not say entry "Christians refused military service → Tertullian's Apology says they served as soldiers" now tells the record in part (see M20 and side 3 below). The same chapter also forbids exposing infants and going to the shows, parallel to R9, R53 and R60.

**M15. On the Deaths of the Persecutors 16: Donatus, tortured nine times.** The research gives chapters 16-52 to other homes. But Donatus is the book's addressee, a confessor at Nicomedia.
`anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 10223: "For when you had fallen into the hands of the prefect Flaccinian, no puny murderer, and afterwards of Hierocles, who from a deputy became president of Bithynia, the author and adviser of the persecution, and last of all into the hands of his successor" … "Priscillian, you displayed to mankind a pattern of invincible magnanimity. Having been nine times exposed to racks and diversified torments, nine times by a glorious profession of your faith you foiled the adversary"
Adds: a named sufferer of the Nicomedia church. It also names Hierocles, the opponent R102 and R103 leave unnamed. S12's core rows hold only the first days of the persecution.

**M16. Jerome's Chronicle on Lactantius: so poor he often lacked necessities.** S15 is used for Tertullian and Arnobius only.
`jerome_eusebii-chronici-canones-lat_fotheringham1923.txt` 44978-44985: "Crispus et Constantinus filii Constan-" … "pum Lactantius Latinis litteris erudi-" … "uit, uir omnium suo tempore eloquen-" … "tissimus sed adeo in hac uita pauper ut" … "plerumque etiam necessariis indiguerit."
Adds: a second witness for R119 (tutor to Crispus), set by the Chronicle at the naming of the Caesars. It also gives his poverty: "the most eloquent man of his time, but so poor in this life that he often lacked even what he needed."

**M17. Eusebius quotes Tertullian's Apology four more times.** S17 is used only for II.2 (R127). "What came of them" rests on the Greek Apology.
`npnf201_eusebius-church-history-life-of-constantine.xml` 13840-13842 (II.25): "The Roman Tertullian is likewise a witness of this. He writes as follows:" … "“Examine your records. There you will find that Nero was the first that persecuted this doctrine,"
16942-16948 (III.20): "Tertullian also has mentioned Domitian in the following words:" …
19556-19561 (III.33): "from the Latin Apology of Tertullian which we mentioned above." … "“And indeed we have found that search for us has been forbidden."
27916-27918 (V.5): "of the most intelligent Emperor Marcus in which he testifies that his army, being on the point of perishing with thirst in Germany, was saved by the prayers of the Christians."
Adds: the Apology's account of the emperors (M1) and of Pliny (R4) carried into Greek church history. That is the heaviest later use of any of their books.

**M18. Augustine, On Christian Doctrine II.40: Cyprian and Lactantius came out of Egypt loaded with its gold.**
`npnf102_augustine-city-of-god-christian-doctrine.xml` 51719-51722: "Do we not see with what a quantity of gold and silver and garments Cyprian, that most persuasive teacher and most blessed martyr, was loaded when he came out of Egypt? How much Lactantius brought with him?"
Adds: a second later witness, beside Jerome's Letter 70 (R123), that they were the model for using pagan learning.

**M19. Augustine, City of God XVIII.23: Lactantius's Sibyl quotations taken up.**
`npnf102_augustine-city-of-god-christian-doctrine.xml` 35532-35534: "Lactantius also inserted in his work the prophecies about Christ of a certain sibyl, he does not say which."
35552-35554: "Lactantius made use of these sibylline testimonies, introducing them bit by bit in the course of his discussion"
Adds: a later writer using the Divine Institutes. This is not in "What came of them".

**M20. The soldiering question outside the Apology: Tertullian's On the Crown 11 and the Acts of Maximilian.**
`anf03_tertullian.xml` 8251-8253: "I think we must first inquire whether warfare is proper at all for Christians."
`knopf_ausgewaehlte-maertyrerakten-lat-grc-deu_krueger1929.txt` 6460-6462: "Quid autem uis scire nomen meum? mihi non licet militare, quai) christianus" … "sum." (scan slip: quai) for quia)
6486-6487: "Dixit Dion proconsul: In sacro comitatu" … "dominorum nostrorum Diocletiani et Maximiani, Constantii et Maximi, milites" … then 6525: "Jhristiani sunt et militant."
Adds: Tertullian himself, and an African martyr act at Theveste under Diocletian, show the other side. In the Acts the proconsul's reply also bears witness that Christians served in the imperial guard. Their homes are `tertullian-s-voice` and a martyr story. The research needs them only so that its Do not say line does not tell half the record.

## 2. Sides missed

1. **Their own voice.** This side is well held for the case made to outsiders. Their inward voice is thin. Commodian's rebukes (M8), the lapsed returning (M13) and the refusal of war and capital charges (M14) are the missing inward lines.
2. **Their opponents.** Caecilius and Fronto (via Minucius) are held. Missing are the names opponents gave them: "third race" (M7), "Sarmenticii and Semaxii" (M6), "a womanish and anile superstition" (M13). Also missing are the named persecutor Hierocles (M15) and the complaint about temple income (M4). Not held: Tacitus, Histories V (the donkey's-head charge in R10 and R28), Pliny's own letter, Fronto's speech, Hierocles's books. The Not held list should name Tacitus Histories V and Pliny's letter.
3. **Outsiders.** Tacitus, Annals 15.44 is held (M1) and is not used. The Acts of Maximilian (M20) give a proconsul's own words that Christians served in the guard.
4. **Later writers.** Jerome and Gennadius are held. Missing are Augustine's two uses (M18, M19), Eusebius's four further quotations of the Apology (M17), and Jerome's Chronicle on Lactantius (M16). The Gelasian list also sets Eusebius's own History among the books "apocrypha" (`mansi_sacrorum-conciliorum-collectio-tomus-8-492-536-lat_welter-facsimile1901.txt` 17218: "Hiftoria Eufebii Pamphili, apocrypha,"). That bears on the Do not say line "The church condemned their books": "not to be received" is not condemnation.

## 3. Twelve rows tested

| Row | Source | Copied exactly? | Confidence right? | Rendering keeps every clause? | Result |
|---|---|---|---|---|---|
| R4 | S1 | yes (1574-1580) | yes | yes, for the quoted pieces | pass |
| R19 | S1 | yes (3901-3906) | yes | yes | pass |
| R30 | S3 | yes (8685-8688) | yes | yes | pass |
| R35 | S3 | yes (8837-8846) | yes | **no**: the relative clause "whom Severus knew well to be Christians" is dropped, and so is "the father of Antonine". The rendering adds "who had healed him with oil", which is from 8840 and outside the quoted pieces | **fault** |
| R48 | S5 | yes (17641-17661) | yes | yes; "(Fronto)" is supported by R54 | pass |
| R69 | S6 | yes (20884-20903) | yes | yes | pass |
| R74 | S7 | yes (lines 108-109, 145-146) | yes | yes; but see M9 for the lines it skips | pass |
| R80 | S8 | yes, English and Latin | yes | yes | pass |
| R86 | S10 | yes, English and Latin | yes | yes | pass |
| R97 | S11 | yes (4442-4446) | yes | yes | pass |
| R110 | S12 | yes (10152-10161) | **see section 4** | yes | **fault** (section 4) |
| R120 | S14 | yes (42424-42439) | yes | yes | pass |

## 4. Rows rated Contested

- **R95, fault.** The confidence cell says "Brandt prints this address". He does not. At `lactantius_divinae-institutiones-lat_brandt1890-csel-tei.txt` 285-286 the address stands in the apparatus, not the text: "post sopiamus in RSg locus hic (13) Quod opus nunc nominis tui auspicio inchoamus, Constantine imperator maxime". So it is found in manuscripts R, S and g only, and Brandt keeps it out of his text. The row's Latin citation (285-289) points into a footnote. The row should say this.
- **R110 and R111, fault (two rows).** "Whose book it is, Contested" does not say how the sources differ. In the Library the only old evidence is Jerome's list of "one book On persecution" by Lactantius (R119). The held text carries no author's name (`anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` 9967-9975: the title and "Addressed to Donatus" only). Either the row states that difference (a title in Jerome against a book with no name), or it admits that the doubt is a modern editors' judgment and words its rating to match.
- **R117, pass.** It names the Chronicle's other date (R122).
- **R122, pass.** It names the Lives' other date and the eighty-year gap. Note also: the Chronicle entry stands after Jerome's line "Huc usque historiam scribit Eusebius … cui nos ista subiecimus" (45062-45064). It is Jerome's own addition, not Eusebius's.
- **R129, fault.** "Its maker and date are Contested" does not say how. The Mansi heading gives the list to Gelasius "anno circiter 496", and the note beside it reports an Urgel manuscript naming Hormisdas (17238-17246: "a Gelafío Papa cum LXXH. Epifcopis anno circiter. 496."; "Urgellenfi codice Baluzius Hormifdz"). The row also calls the Lactantius line "too badly scanned to quote". It reads "Opuícula La&aniii *, apocrypha." (17222), no worse than the other scan slips the file quotes with a note.

## Also to mend (not counted above)

- **Quotes offered, Cyprian.** The Latin is given as "esse aut est crimen aut non est. si crimen est, quid non" at line 542. The subject word "christianum" stands at the end of line 541 (`cyprian_ad-demetrianum-lat_hartel1868-csel3-tei.txt` 540-541: "… quin potius elege tibi alterum de duobus: christianum"). The cited original lacks the word the rendering begins with. Cite 541-542.
- **The sweep's note on the index.** It says `INDEX.sqlite` is not built. It is now present. The next hand may run `shelf_leads.py` if its rules allow.
