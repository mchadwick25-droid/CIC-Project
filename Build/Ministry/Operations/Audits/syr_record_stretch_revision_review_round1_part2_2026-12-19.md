Review round 1, syr record stretch revision, 2026-12-19, reviewer: independent Opus subagent

Verdict: REVISE (5 blocking)

Scope: branch `claude/records-stretch-revision`, commit 28da8c69. Records: `records/syr/doctrinal_witness/syr.dw.god.md`, `syr.dw.adam-grace.md`, `syr.dw.gospel-harmony.md`, `syr.dw.outsiders-empire.md` (working tree, with `git diff origin/main`). Every cited locus opened with `sed -n` in: `cic/texts/ephraim_prose-refutations_mitchell1912-1921.txt`, `cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml`, `cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml`, `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, `cic/texts/aphrahat_demonstrations-2-7_hallock1932.txt`, `cic/texts/addai_doctrine-of-addai.txt`, `cic/texts/chronicle-of-edessa_cowper.txt`, `cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml`; division headings checked (div titles, discourse headings, chapter order). Source records `syr.source.chronicle-of-edessa.md`, `syr.source.doctrine-of-addai.md` read for dating. Searches for limits listed under each finding.

## Findings

1. syr.dw.god, `tensions[2]`
   Record: "On free will we stand near the dialogue of Bardaisan's school, and we say so. Both call freedom God's gift. But the dialogue still gives Fate a hand in wealth, health and children, and the charges we hold from Ephrem against Bardaisan fall on creation, Space, the soul and the body."
   Source: `cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml` lines 11261-11286 (Ephrem's anathemas against Bardaisan, quoted in the Ephrem prolegomenon): "Cursed be our trust [if it be] on the Seven ... Anathema [be he] who says, as he said: that from them descend the rain and the dew! ... Anathema who confesses, as he taught: that from them are summer and winter! ... Cursed be he who reproaches his Creator: and ascribes dominion to the Seven!" The dialogue itself names the stars "the Seven": `anf08...xml` lines 68352-68355 "the governance of those stars which are called the Seven", and line 68995 "the compulsion of the Seven".
   BLOCKING. The clause implies Ephrem's charges stop short of the stars and their rule, which is a false limit: a vendored text has Ephrem cursing Bardaisan's teaching that the Seven rule rain, seasons, famine and plenty, the very ground the dialogue's Fate covers. (Search: "Fate", "stars", "zodiac", "horoscope" in the Mitchell file gave no Ephrem charge on Fate; "Bardai|Bardes" in npnf213 found the anathemas.)
   Fix: delete the limiting clause. Replacement: "On free will we stand near the dialogue of Bardaisan's school, and we say so. Both call freedom God's gift. But the dialogue still gives Fate a hand in wealth, health and children. And Ephrem cursed Bardaisan for giving the Seven rule over rain and the seasons." (Last sentence only if the npnf213 prolegomenon passage, lines 11261-11286, is added as a locus; otherwise stop after "children.")

2. syr.dw.god, `text`
   Record: "Later tellers say Bardaisan's son Harmonius put some of his father's errors into songs."
   Source: `npnf202...xml` lines 32090-32094 (Sozomen III.16): "as Harmonius was not altogether free from the errors of his father, and entertained various opinions concerning the soul, the generation and destruction of the body, and the regeneration which are taught by the Greek philosophers, he introduced some of these sentiments into the lyrical songs which he composed."
   NON-BLOCKING. Sozomen says Harmonius shared his father's errors, but what he put into the songs are "these sentiments", the Greek philosophers' opinions on soul and body; the record makes the songs carry the father's errors.
   Fix: "Later tellers say Bardaisan's son Harmonius put his own views on the soul and the body into songs."

3. syr.dw.adam-grace, `text` (and Hallock locus description)
   Record: "No son of Adam went into that contest without being struck and beaten." Locus: "every son of Adam smitten in the contest".
   Source: `cic/texts/aphrahat_demonstrations-2-7_hallock1932.txt` line 38 (Dem. VII §1): "Of all those who are begotten, who have put on a body, there is only One innocent, that is our Lord Jesus Christ ... Furthermore, there is no other of the sons of Adam who, descending into the contest, has not been smitten and beaten".
   NON-BLOCKING. Aphrahat's sentence is "no other", after excepting Christ; the record drops the exception and makes the claim wider than the source.
   Fix: "Only our Lord was without sin. No other son of Adam went into that contest without being struck and beaten." Locus: "every other son of Adam smitten in the contest".

4. syr.dw.adam-grace, `text`
   Record: "On faith the whole building rises. Fasting, prayer, love, alms and meekness are part of it, and more besides. Then the believer becomes a house, a dwelling-place for Christ. A king will not lodge in a house that is empty of good things. So the King who dwells there asks for these works."
   Source: `npnf213...xml` lines 24620-24626 (Dem. I §3): "first a man believes, and when he believes, he loves. When he loves, he hopes ... And when his whole structure is raised up, consummated, and perfected, then he becomes a house"; lines 24634-24636 (§4): "And when the house has become a dwelling-place, then the man begins to be anxious as to that which is required for Him Who dwells in the building"; the list (fasting, prayer, love, alms, meekness ...) follows at lines 24651-24660.
   NON-BLOCKING. "Then" sets the works before the believer becomes a house; Aphrahat puts the list after the house is a dwelling, as what the indwelling King requires (though §4 ends "men that are built up in these works").
   Fix: "On faith the whole building rises, and the believer becomes a house, a dwelling-place for Christ. A king will not lodge in a house that is empty of good things. So the King who dwells there asks for fasting, prayer, love, alms and meekness, and more besides. Each of them rests on faith."

5. syr.dw.adam-grace, `text` and `tensions`
   Record: "As for the bread and cup, we taught that the Lord gave his body to be eaten." Tension: "Some ask ... what the bread and cup become."
   Source: `npnf213...xml` lines 23653-23654 (On Our Lord §48): "For as He gave His body to be eaten, that when eaten It might quicken to life them that ate Him"; lines 22587-22591 (§11): "in that which can be eaten, mortals eat Him." A search of On Our Lord (lines 22296-23824) for "bread", "cup", "mysteries" finds no bread or cup.
   NON-BLOCKING. The cited passages never name the bread and cup; the frame adds the link. The reading is the natural one, but it is the record's, not Ephrem's words.
   Fix: "Ephrem also said the Lord gave his body to be eaten. When it is eaten, it gives life to those who eat it."

6. syr.dw.gospel-harmony, `use_note.not_for[1]` and `tensions[0]`
   Record: not_for "a claim that we argued the resurrection from old records or from people who were there"; tension "We did not see the Lord with our own eyes. Our certainty came by hearing and believing, as the Lord blessed Abgar for believing without seeing."
   Source: `cic/texts/addai_doctrine-of-addai.txt` line 31: Abgar asks Addai to recount the miracles "which thou hast seen with the rest of thy companions", and Addai: "Those things which we saw and heard from Him, which He did and taught, we confidently preach before all men", the preaching taking in that He "gave life to the dead by being Himself slain ... and ascended". Line 47: "although ye were not present at the time of the suffering of Christ, yet because of the sun, which was dark, and ye saw it, learn and understand"; and "we are able to show the healing powers upon the sick". Line 91: Labubna the king's scribe "wrote these things of Addai the Apostle ... and placed it among the records of the writings of the kings".
   BLOCKING. Our own story of Addai, which this record voices, has an apostle who saw and heard preaching the death and rising, points hearers to a sign they saw, and presents itself as kept among the royal records; the not_for forbids exactly that, a false limit, and "Our certainty came by hearing and believing" narrows the grounds the story itself gives.
   Fix: not_for → "a claim that the resurrection rested on records or eyewitnesses alone". Tension → "We did not see the Lord with our own eyes. We believed what was preached to us, as the Lord blessed Abgar for believing without seeing. Our story of Addai also tells of an apostle who saw and heard, and of signs and healings."

7. syr.dw.gospel-harmony, `use_note.not_for[0]`
   Record: "a claim that the Abgar correspondence is a written eyewitness account"
   Source: `addai_doctrine-of-addai.txt` line 25: the envoys "saw Christ" and "Hannan, the keeper of the archives, read before him all which he had written and brought with him"; line 29: "Hannan ... related to him everything which he had heard from Jesus, as His words were put by him in writing."
   NON-BLOCKING. As a historian's guard it is sound, but in an emic voice it can lead the voice to deny what our own story says: that Hannan heard Jesus and wrote His words down.
   Fix: "a claim that the Abgar correspondence proves the story to outsiders; our story says Hannan heard Jesus and wrote down His words"

8. syr.dw.gospel-harmony, `text` (first sentence) and `positions[0]`
   Record: "The Gospel we knew was one continuous story, with the Gospels woven into one."
   Source: cited loci show the harmony read in church: `addai_doctrine-of-addai.txt` line 65 "to the reading of the Old and New Testament, of the Diatessaron"; line 79 "the Gospel, which ye read every day before the people"; `anf09...xml` lines 2195-2211 (harmony opens John 1, runs into Luke 1). None of them says this was the only Gospel form known ("we knew").
   NON-BLOCKING. "Knew" is wider than "read in church"; nothing in the window contradicts it, and uncited vendored text supports it (`npnf213...xml` Dem. I, line 24765, quoting "the beginning of the Gospel of our Saviour:—In the beginning was the Word", the harmony's own opening).
   Fix: "In our church the Gospel was read as one continuous story, with the Gospels woven into one."

9. syr.dw.outsiders-empire, `text`
   Record: "He laid heavy taxes on the Christians, killed priests, and pulled down churches. By then Rome's emperor called on Christ, and he wrote to Shapur asking mercy for the Christians of Persia. So being Christian could be made to sound like being Rome's friend."
   Source: `npnf202...xml` lines 29213-29216 (II.15, inside the cited range), the editor's note: "Soz. is mistaken about its date; for it was written before Sapor had commenced his persecution of the Christians." Lines 28878-28882 (II.9 note, cited range): "The persecution began under Shapur II. a.d. 343." Same file line 1302: "the church under Constantine the Great (306–337)". II.9 (lines 28886-28893) gives the charge and then the taxes, with no link to Rome's emperor; II.15 follows as a later chapter.
   BLOCKING. "By then" places the letter after the taxes and killings, which the cited note says is Sozomen's error (Constantine's reign ended in 337, before the 343 start). "So being Christian could be made to sound like being Rome's friend" is an added causal link stated by no passage; in Sozomen's own order the charge came before the letter.
   Fix: replace the two sentences with "Rome's emperor, who said he came to power by faith in Christ, had written to Shapur. He asked him to be kind to the Christians of Persia." Delete the "So ..." sentence.

10. syr.dw.outsiders-empire, `text`
    Record: "Our tellers say the Magi and the Jews accused Symeon ..."
    Source: `npnf202...xml` lines 28868-28890 (Sozomen II.9), a Greek church history that speaks of the Syrians from outside: II.14, lines 29181-29183, "attested by the Syrians, who have written an account of his actions"; the note at 28878-28881 says his source for chs. 9-14 is a translation of Persian acts "which the Syrians, especially those of Edessa, made". Compare syr.dw.god `text`: "Later tellers say Bardaisan's son Harmonius ..." for Sozomen III.16.
    BLOCKING. A later Greek writer is voiced as the community's own tellers; the two records voice the same writer two ways.
    Fix: "Later tellers, using records kept by the people of Edessa, say the Magi and the Jews accused Symeon ..."

11. syr.dw.outsiders-empire, `text`, `positions[0]`, `use_note.means`
    Record: "Our city's chronicle tells of the great flood in the year 513." / "The city's chronicle tells of our church in the same story as the king's palace."
    Source: `cic/texts/chronicle-of-edessa_cowper.txt` line 4: "Anonymous (Syriac, composed c. 540s CE)"; `records/syr/source/syr.source.chronicle-of-edessa.md`: "the flood report is archivally-derived secondhand testimony written ~340 years after the event". Line 59 says the scribes of Edessa recorded the event and the archivists kept it.
    BLOCKING. A sixth-century compilation is voiced, in the present tense, as the chronicle of a community whose years end at 344; the voice should not hold it as its own contemporary record.
    Fix: text: "We were not a hidden people. A later chronicle of our city tells of the great flood in the year 513." positions[0]: "in Edessa our worship had a building of its own. A later chronicle of our city tells of our church in the same story as the king's palace". use_note.means: "A later chronicle of our city tells of a church lost in the great flood. ..."

12. syr.dw.outsiders-empire, `tensions[0]`
    Record: "On the Persian side, our hard days came after Rome's emperor called on Christ"
    Source: no cited spoken passage dates the two; the order stands only on editors' notes (II.9 note line 28881 "a.d. 343"; II.15 note lines 29213-29216, letter before the persecution). No cited passage links them.
    NON-BLOCKING once finding 9 is fixed: the time order is true on the vendored notes, but beside the deleted "So ..." sentence it read as cause.
    Fix: "On the Persian side, our hard days came years after Rome's emperor had turned to Christ."

13. syr.dw.outsiders-empire, `confidence.divergence_note`
    Record: `divergence_note: null`
    Source: II.15 note, lines 29213-29216: "Soz. is mistaken about its date".
    NON-BLOCKING. The cited source carries a recorded divergence on the dating of the letter; the field should name it.
    Fix: `divergence_note: "Sozomen places Constantine's letter after the persecution began; his editor notes it was written before."`

## Checked and found sound

- syr.dw.god: 11 loci opened (26 line ranges), all present and in the named division (Dem. I Of Faith; Against Marcion I at 1538-1649, III at 1833-1888; Discourses to Hypatius I at 221-380, III at 581-737, V at 952-1207; Against Bardaisan stanzas I, XXXII, XXXV, XL, XLVIII at 1940/2008/2014/2024/2041; Book of Laws div ix.xvi; Eusebius IV.30 chapter at 26519; Sozomen III.16 by chapter count from 30707). All cited lines are Ephrem's translated text, not apparatus; reports of Marcion, Bardaisan and Mani are voiced as Ephrem's. Quotes "the faith of the Church of God" (24995-24996) and "the Giver of Freewill" (295) match. Book of Laws: narrators' "we" (67908-67925), "O Philip and Baryama" (68337), Fate over wealth, health, sickness, children (68430-68443), freedom "given them by God ... opposed to that Fate" (68606-68612). Sozomen voiced as later tellers. Bardaisan dialogue described the same way as in outsiders-empire. Body empty; years 200-373 fit.
- syr.dw.adam-grace: 5 loci opened; Dem. XXII §1-2, Dem. I §2-4, Hallock Dem. VII §1-3 (lines 38-40), On Our Lord §3, §11, §48 confirmed. "Its sting still remains, and it will be broken at the end" and "the medicine of penitence" match line 38-39. Medicine of life and Death's sickness (22391-22410) match. not_for on inherited wound: searched On Our Lord and npnf213 Ephrem/Aphrahat for Adam with wound/sick/disease; nothing contradicts. Years 337-373 fit (Hallock dates VII to 336-337).
- syr.dw.gospel-harmony: 9 loci opened; Addai lines 27, 29, 47, 65, 75, 79 say what is cited; Eusebius IV.29.6, Arabic harmony opening and both subscriptions, Dem. XVII §9, Dem. I §2 and §19, Dem. VIII §1-3, Dem. XXI §23 ("which (is) our honour" is Aphrahat's gloss after the Hebrews quote), On Our Lord §1 all confirmed. "Our own story of Addai" is honest for an Edessene text dated late 4th to early 5th century inside the 410 window.
- syr.dw.outsiders-empire: 6 loci opened; quoted sentence "And they destroyed the temple of the church of the Christians." matches line 53 exactly. Bardaisan dialogue (68966-68990) supports first-day assembly and the brethren in Persia under Christ's law. Sozomen II.9, II.11 (edict, search, voluntary surrender "lest they should appear, by their silence, to deny Christ"), II.14, II.15 content confirmed; Aphrahat XXI §23 confirmed. use_note.years 201-344 fits the passages kept (Aphrahat XXI dated 344 at npnf213 line 27525).

## Disposition

Written by the build thread after the review, 2026-12-20. The five blocking findings are substantial, so the revised records go to a round 2 recheck.

- Finding 1 (blocking): applied by deleting the limiting clause. The tension now ends at "wealth, health and children." No new locus is added.
- Findings 2, 3, 5, 8, 13: applied as worded.
- Finding 4: applied, without the reviewer's closing sentence "Each of them rests on faith", which would add a claim.
- Finding 6 (blocking): applied as worded, in not_for and in the tension.
- Finding 7: not applied. The line is unchanged from main and carries the project's standing ruling on the Abgar correspondence (syr.contested.edessa-origins). The reviewer's concern is logged in the world's Open Gaps entry for this revision.
- Finding 9 (blocking): applied with a wording that sets no order in time. The two sentences are replaced by "Later tellers also say that Rome's emperor, who said he came to power by faith in Christ, wrote to Shapur for the Christians of Persia." The "So being Christian ..." sentence is deleted.
- Finding 10 (blocking): applied as "Later tellers say ...". The clause "using records kept by the people of Edessa" is not added: Sozomen II.14 says that of the martyrs' names, not of the charge in II.9.
- Finding 11 (blocking): applied in text, positions and use_note.means ("A later chronicle of our city ...").
- Finding 12: applied with a wording that makes no claim about time: "On the Persian side, our bishop was charged as a friend of Rome's Caesar, and hard days followed".

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
