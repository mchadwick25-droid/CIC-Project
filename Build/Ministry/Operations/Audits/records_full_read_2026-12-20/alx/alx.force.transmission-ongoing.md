# alx.force.transmission-ongoing

Sentences read: 18 | supported+fair: 10 | stretch: 6 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 8 | held: 0

## 1. Changes

- `description`, OLD: "They differed in how well they held up." NEW: "Each passed on something different." Class: STRETCH (comparison of durability no text makes).
- `description`, OLD: "The ability to perceive could be passed on only by accompaniment. It was the most valuable and the most fragile." NEW: "The ability to perceive was passed on by accompaniment. Leaving his teacher, Gregory felt like Adam going out of paradise." Class: STRETCH ("only"; ranking). Passage: Gregory, Address VI-XV (life with Origen) and XVI, cic/texts/anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml, lines 4001-4012: "I am like a second Adam and have begun to talk, outside of paradise."
- `description`, OLD: "The community remembered it passing from Pantaenus to Clement and on to Origen. That line rests almost entirely on Eusebius, and it is contested." NEW: "Eusebius tells of this bond passing from Pantaenus to Clement and on to Origen. Clement speaks of his own teachers without naming them, and Origen does not name Clement." Class: RESTS ON A LATER TELLER voiced as the community's memory, plus a modern judgment ("it is contested") voiced emically. Passages: HE V.10-11, VI.6 (Eusebius); Strom. I.1, cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 27485-27494: "When I came upon the last ... having tracked him out concealed in Egypt, I found rest" (unnamed; the identification as Pantaenus is the ANF footnote). Limit tested: searched Clement's works in anf02 for Pantaenus (hits only in the editor's introduction and footnotes) and Origen's works in anf04, anf09, the Philocalia and the Latin Romans commentary for Clement (only Clement of Rome at Comm. John VI, anf09 line 27024).
- `description`, OLD: "They were more robust. They needed no teacher, and they reached everyone." NEW: "Clement tells that at the Eucharist each one of the people took a part. Each year our bishop sent a letter to all the churches to set the feast. These practices did not wait on a long bond with a teacher." Class: STRETCH (comparison; universal "everyone"; "needed no teacher" overstated). Passages: Strom. I.1, cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 27353-27356: "some in the dispensation of the Eucharist, according to custom enjoin that each one of the people individually should take his part"; Festal Index heading, cic/texts/npnf204_athanasius-select-works-letters.xml, lines 64063-64068: "The Festal Letters ... which he sent year by year, to the several cities and all the provinces subject to him".
- `description`, OLD: "It was precise and brittle." NEW: "It was precise." Class: STRETCH ("brittle").
- `description`, OLD: "The most irreplaceable thing he carried was the very thing no method could hand over." NEW: "Clement wrote that sons received the teaching from their fathers, but few were like the fathers. Gregory called his teacher's gift of opening Scripture the greatest gift, received from God. No method could hand it over." Class: STRETCH (ranking), with the supported core kept. Passages: Strom. I.1, line 27499: "the sons receiving it from the father (but few were like the fathers)"; Address XV, cic/texts/anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml, lines 3940-3966: "he gives forth only and truly by participation in the Divine Spirit"; "that greatest gift this man has received from God ... that he should be an interpreter of the oracles of God to men".
- `sources`: Gregory locus given XV and XVI lines; source entries added for alx.source.clement-stromateis (I.1) and alx.source.athanasius-festal-letters (Festal Index).

## 2. Checked and left as it is

- "This force is how we passed ourselves on among us. It worked through three mechanisms." Fair as the record's own arrangement; each mechanism has a passage.
- "The first was the teacher-student formation relationship." Supported: Gregory, Address VI-XV.
- "The second was the sacramental practices: baptism, the Eucharist, and the calendar." Supported: Paed. I.6 (baptism, illumination), Strom. I.1 (Eucharist), Festal Index (the yearly feast).
- "The third was the Rule of Faith, and later the Creed. This was formal memory." Fair: Strom. VII.16 (the ecclesiastical rule; Scripture as criterion) and the Nicene Creed (npnf214, lines 2408-2429).
- "The teacher who had truly received also knew that the giving could fail." Fair: Strom. I.1 (memoranda stored against old age, lines 27478-27479; few like the fathers).
- `manifestations`: fair.

## 3. Held claims

None.

## 4. Confidence

None.

## 5. Removed body (verbatim)

```
Cell 2B, transmission named as its own force per the transmission-
specificity discipline (never folded into another entry). Its
survivorship pattern becomes the ending-transmission force
(precondition-for alx.force.transmission-ending). Mechanisms Widely
Accepted; succession particulars Contested (alx.contested.didaskaleion-institution).
```

## 6. Not settled

None.

## Round 1 review fixes

Review file: Build/Ministry/Operations/Audits/alx_full_read_review_round1_part3_2026-12-20.md.

- F1 (blocking, false limit). Field `description`. Old: "Clement speaks of his own teachers without naming them, and Origen does not name Clement." New: "Bishop Alexander wrote to Origen of Pantaenus and Clement. He called them both his masters. In the Stromata Clement does not name his teachers. Eusebius says he named Pantaenus in another book. Origen, in a letter of his own, names Pantaenus and not Clement." Applied in other words (the reviewer's sentences split for one idea each). Passages: cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 28697-28701 (HE V.11.2): "In his Hypotyposes ... he speaks of Pantænus by name as his teacher"; lines 33981-33983 (VI.13.2): "he mentions Pantænus ... by name as his teacher, and gives his opinions and traditions"; lines 34331-34355 (VI.14.8-9): "Alexander, ... in a certain letter to Origen, refers to Clement, and at the same time to Pantænus" ... "Pantænus, the truly blessed man and master, and the holy Clement, my master and benefactor"; Alexander a bishop, line 33506 ("who was then bishop of") and 34112; lines 35258-35270 (VI.19.12-13, Origen's letter): "And in this we have followed Pantænus"; the letter as quoted names no Clement (read 35240-35300). Stromata I.1, anf02 lines 27485-27494, gives his teachers by region only. Eusebius source locus extended with these lines. Now agrees with alx.quote.clement-bee.
- F2 (blocking, universal and added link). Field `description`. Old: "Clement tells that at the Eucharist each one of the people took a part." and "These practices did not wait on a long bond with a teacher." New: "Clement tells that some, when they gave the Eucharist, let each one of the people take his own part." The second sentence was taken out (the link it draws is not in the passage). Applied as worded, plus removal of the linked sentence the finding names. Passage: anf02 lines 27350-27356 (Strom. I.1): "as also some in the dispensation of the Eucharist, according to custom enjoin that each one of the people individually should take his part." Clement stromateis locus reworded to say "some".
- F3 (non-blocking). Field `description`. Old: "Each year our bishop sent a letter to all the churches to set the feast." New: "Each year our bishop sent a letter to the churches of Egypt and Libya to set the feast." Applied as worded. Passage: cic/texts/npnf204_athanasius-select-works-letters.xml, lines 64063-64068: "which he sent year by year, to the several cities and all the provinces subject to him; that is, from Pentapolis, and on to Libya, Ammoniaca, the greater and the lesser Oasis, Egypt". Locus extended.
- Dates restored: none listed.
- Body: already empty; nothing removed.
