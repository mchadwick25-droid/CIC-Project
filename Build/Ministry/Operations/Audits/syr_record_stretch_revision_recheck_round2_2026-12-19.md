Review round 2 (targeted recheck), syr record stretch revision, 2026-12-19, reviewer: independent Opus subagent

Verdict: PASS WITH NON-BLOCKING

Scope: branch `claude/records-stretch-revision`, commit 0c7ddcc7 (round 1 reviewed 28da8c69). Records rechecked: `records/syr/term/syr.term.qyama.md`, `syr.term.catholicos.md`, `records/syr/doctrinal_witness/syr.dw.authority-lived.md`, `syr.dw.unsettled.md`, `syr.dw.god.md`, `syr.dw.adam-grace.md`, `syr.dw.gospel-harmony.md`, `syr.dw.outsiders-empire.md`, and `records/syr/source/syr.source.synodicon-orientale-chabot.md` (syr.gravity.covenant-life is not in the diff and was not reopened). Read: both round 1 syr files and their dispositions; `git diff 28da8c69 HEAD -- records/`; a word-level diff of every changed file (whitespace collapsed) to separate re-wrapping from real changes, which confirmed that every real change maps to a round 1 finding or a listed new locus. Opened: npnf213 Nisibene VI (heading 14263, stanza 26 at 14365-14368), Dem. I §3-4 (24618-24668), Dem. XXII heading (27994) and §25 (28517-28545); Hallock line 38 and line 57; Parisot XIV.1 (33095-33112); Chabot introduction (1660-1676) and file header (1-10), 410 preamble (16153-16175), Antioch line (16232-16240), officers' speech (16680-16690, 16748-16770), Canon XII (17180-17194), Canon XXI (17636-17660, 17712-17722); npnf202 Sozomen II.9 (28870-28895), II.14 (29170-29196), II.15 with note (29195-29240). All 15 front matters parse as YAML; every body after the closing `---` is empty; `use_note.status: provisional` where present.

## Recheck of round 1 findings

Part 1 (qyama, covenant-life, authority-lived, catholicos, unsettled, Chabot source record)

1. FIXED. quick_meaning: "They kept a vow, and gave themselves to fasting and prayer." No longer makes fasting and prayer the object of the vow (Parisot VI.4, 17563-17566).
2. FIXED. translational: "the stricken city says that "my virgins with their fasts" cry out to God." npnf213 14365-14367: "My elder daughters and my younger, lo! they cry before Thee; ... my virgins with their fasts". The speaker is the personified city (stanzas 24-27: "I was chaste and crowned", "my streets"). Quoted span matches. Locus description now matches.
3. FIXED. evidential: "A later Greek history counts monks and holy virgins ..." matches catholicos's "A Greek history" for Sozomen.
4. FIXED. positions[0] and use_note.means now "rank among our clergy ... in 344, and again at the synod of 410"; consistent with `text` and with catholicos.personal.
5. FIXED. divergence_note: "a collection Chabot's introduction dates to between 775 and 790". Chabot 1672-1673: "C'est donc entre l'an 775 ... et l'an 790 que le recueil a été compilé." (The vendoring header at line 2 still says "ninth-century Synodicon"; the record no longer cites it. See new finding 3 for the record's own stale `work` field.)
6. NOT APPLIED (reason holds). Optional, and round 1 judged it fair synthesis.
7. FIXED. world_word "qyama (bnay qyama)".
8. FIXED WITH NOTE. "Before baptism, the preachers of the church warned those who chose this life." The ambiguity is gone, but the sentence reports as practice what Aphrahat gives as what is fitting. See new finding 1.
9. NOT APPLIED (reason holds). CLAUDE.md line 15 lists the scale as Documented / Widely Accepted / Dominant Modern Reconstruction / Contested / Inferential-Thin, so Documented is a raise; a pass that only holds or lowers marks rightly leaves it to the lead. Widely Accepted does not overstate.
10. FIXED. plain_meaning: "In the writings we keep from our sage and our poet, the word does not appear."
11. FIXED. Preamble locus now 16155-16172 and 16236-16237 (16236-16237: "Porphyrius ), évêque, catholicos d'Antioche"); officers' locus re-described; Canon XII locus 17186-17192 says what is cited ("d'obéir en toutes choses justes et prescrites à l'évêque, catholicos, archevêque, métropolitain de Séleucie et Ctésiphon"); Dem. XXII.25 locus is right (§25 opens at 28517 under the Demonstration XXII heading at 27994; the Exhortation is the fourteenth in his list at 28540-28541: "I have written an Exhortation, on account of the dissension which happened in our days").
12. FIXED. evidential: "A chronicle written much later calls Papa catholicos. ... It says tellers differ on whether he was deposed." Matches the single Bar Hebraeus locus.
13. FIXED. informational adds "The same acts also call the bishop of Antioch catholicos." True to 16236-16237 and does not clash with quick_meaning or translational.
14. FIXED. "The same canon gives the reason. In some lands, bishops each tried to seize authority for himself." Chabot 17640-17647: "Le trouble et la confusion règnent dans certains pays ... chacun d'eux s'applique à ravir l'autorité à son profit ... C'est pourquoi il est nécessaire que nous distinguions ... les sièges". Supported.
15. FIXED. "a letter in the name of bishops, priests, deacons and the whole church, gathered together. It was written in 344 to the church of Seleucia and Ctesiphon and beyond." Parisot 33095-33108: "dum congregati sumus ... [nos] episcopi, presbyteri, diaconi, totaque ecclesia Dei ... Seleuciae et Ctesiphonte et per varia loca existenti". Supported.

Part 2 (god, adam-grace, gospel-harmony, outsiders-empire)

1. FIXED. The limiting clause is deleted; the tension ends "...in wealth, health and children." No false limit remains.
2. FIXED. "Harmonius put his own views on the soul and the body into songs." Fits Sozomen III.16 ("various opinions concerning the soul, the generation and destruction of the body ... he introduced some of these sentiments").
3. FIXED. "Only our Lord was without sin. No other son of Adam went into that contest without being struck and beaten." Hallock line 38: "there is only One innocent, that is our Lord Jesus Christ ... there is no other of the sons of Adam who, descending into the contest, has not been smitten and beaten". Locus now "every other son of Adam".
4. FIXED. The house now comes first and the works are what the indwelling King asks (npnf213 24624-24626, 24634-24660). Dropping "Each of them rests on faith" is right: the record adds nothing the disposition did not say.
5. FIXED. "Ephrem also said the Lord gave his body to be eaten." The tension's question about bread and cup is still framed as what "some ask", and not_for still bars a statement of what they become; consistent.
6. FIXED. not_for: "a claim that the resurrection rested on records or eyewitnesses alone"; tension adds "Our story of Addai also tells of an apostle who saw and heard, and of signs and healings." Matches Addai lines 31 and 47 as round 1 quoted.
7. NOT APPLIED (reason holds). The line is a not_for guard, not a spoken claim, it predates this revision, and the disposition logs the concern; nothing blocking remains.
8. FIXED WITH NOTE. `text` now "In our church the Gospel was read as one continuous story". positions[0] and use_note.means keep the wider wording. See new finding 2.
9. FIXED. "Later tellers also say that Rome's emperor, who said he came to power by faith in Christ, wrote to Shapur for the Christians of Persia." npnf202 29231-29234: "He had himself, by faith in Christ, and by the aid of Divine inclination, come forth ... and reduced to obedience the whole of the Roman world". The "So being Christian ..." link is gone. The sentence sits after the taxes, but it is voiced as the tellers' own account, and Sozomen does set it there; the divergence note names the editor's correction.
10. FIXED. "Later tellers say the Magi and the Jews accused Symeon". The reason for not adding the Edessa clause holds: II.14 (29181-29183, 29190-29195) says the Syrians wrote of Milles and counted the martyrs' names; the II.9 note (28878-28880) is the editor's guess at a source, not Sozomen's statement about the charge.
11. FIXED. "A later chronicle of our city" in text, positions[0], use_note.means.
12. FIXED. tensions[0]: "our bishop was charged as a friend of Rome's Caesar, and hard days followed". Sozomen II.9 (28886-28891): the charge, "Sapor believed these accusations, and at first, ground the Christians with excessive taxes". Supported; no claim about the emperor's letter.
13. FIXED. divergence_note now names Sozomen's misdating and the editor's correction (29213-29216: "Soz. is mistaken about its date; for it was written before Sapor had commenced his persecution").

## New findings

1. syr.term.qyama, `senses.informational`
   Record: "Before baptism, the preachers of the church warned those who chose this life."
   Source: `cic/texts/aphrahat_demonstrations-2-7_hallock1932.txt` line 57 (Dem. VII §20): "For this reason it is fitting for the sounders of trumpets, the preachers of the Church, to warn all (who are in) the covenant of God before baptism, and to those who choose for themselves virginity and holiness ... and for the preachers to warn them and say".
   NON-BLOCKING. Aphrahat says the warning is fitting; the record's past tense reports it as what the preachers did. The surrounding sentences ("He tells them ... He warns them") make it read as Aphrahat's teaching, so it misleads little.
   Fix: "Aphrahat says the preachers of the church should warn those who choose this life before baptism."

2. syr.dw.gospel-harmony, `positions[0]` and `use_note.means` (left over from round 1 finding 8)
   Record: positions[0] "the Gospel came to us as one woven story"; means "We say our Gospel was one woven story".
   Source: `cic/texts/addai_doctrine-of-addai.txt` line 65 ("the reading of the Old and New Testament, of the Diatessaron") and line 79 ("the Gospel, which ye read every day before the people"), the loci that `text` now rests on with "In our church the Gospel was read as one continuous story".
   NON-BLOCKING. `text` was narrowed to reading in church; these two fields keep the wider wording round 1 flagged, so the fields now say it two ways.
   Fix: positions[0] "in our church the Gospel was read as one woven story, and our story of Addai tells of the people coming daily to hear it read"; means "We say our Gospel was read as one woven story, with the Law and the Prophets. ..." (rest unchanged).

3. syr.source.synodicon-orientale-chabot, `work`
   Record: "Opened here for the synod's title and preamble, the king's word read to the bishops, and Canon XXI on the first seat".
   Source: Chabot 16748-16768: "nous entrâmes en leur présence ... En résumé, ils parlèrent ainsi" (the king's officers, Kosrau-Yezdegerd and Mihr-Shabur, named at 16688-16691); the catholicos record now cites this as "the king's officers speak to the bishops", and also cites Canon XII (17186-17192) and the Antioch line (16236-16237), which `work` does not name.
   NON-BLOCKING. Not a spoken field; the stale description repeats the round 1 locus error that the term record fixed.
   Fix: "Opened here for the synod's preamble, the king's officers speaking to the bishops, Canon XII on obedience to the catholicos, and Canon XXI on the first seat".

Checked and found sound in the diff beyond the findings: every other changed line in the ten syr files is re-wrapping only (word-level diff). Quoted spans in changed spoken fields match the vendored text ("my virgins with their fasts"; "the faith of the Church of God"; "the Giver of Freewill"; "And they destroyed the temple of the church of the Christians."). No leftover sentence depends on a deleted one (god tension, outsiders-empire text, adam-grace text all read whole). Cross-record: Sozomen is now "later tellers" or "a later Greek history" in god, outsiders-empire, qyama and catholicos; the 344 letter and the 410 canon are told the same way in authority-lived, catholicos and unsettled.

## Disposition

Written by the build thread after the recheck, 2026-12-19. No blocking finding. The three non-blocking findings are wording only and were applied as the reviewer worded them, with no further review round: syr.term.qyama senses.informational, syr.dw.gospel-harmony positions and use_note.means, and the work line of syr.source.synodicon-orientale-chabot. The ten syr records and the source record stand at Cleared review.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
