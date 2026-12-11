missed_sources: 5
row_faults: 5

# Research check: the grandsons of Jude before Domitian

Run by a fresh Opus hand on `Research.md` as it stands on 2026-12-11. `python checks/check_record.py --research <folder>` from `Engine/` prints only "the record is in step": no `look` lines. `cic/texts/INDEX.sqlite` is not built, so `shelf_leads.py` was not run. The sweep was done by file, by name and by a window search: every Library file was read for any line within twelve lines of both a form of "Domitian" and a form of "David" and "Jude/Judas" (Latin, Greek, French, Italian).

## Missed sources

1. **Michael the Syrian, Chronicle VI.3** (Syriac, in Chabot's French), `michael-the-syrian_chronique-tome1-livres-i-vii-fra_chabot1899.txt` 13310-13324 and 13392-13395. A later retelling that names Hegesippus and differs from Eusebius in order and wording:
   > "Hégésippe expose '" que l'empereur" … "Domitien, craignant que les Juifs ne ré-" … "tablissent la royauté, ordonna de tuer" … "tous ceux qui étaient de la race de David." … "On amena en sa présence les enfants de" … "Judas, le frère de Notre Seigneur," … "comme étant de la race de David. Il les" … "interrogea sur le Christ et son royaume." … "Ils répondirent : « Il n'est pas terrestre" … "comme tu le penses; mais celui qui est" … "venu^ a été crucifié, est mort, est ressu-" … "scité, est remonté au ciel, doit revenir" … "cà la fin des temps. « En entendant" … "cela, il se réjouit et ne les blâma point." … "Il les questionna sur leurs richesses ;" (13310-13324) … "et ils lui montrèrent leurs mains dur-" … "cies par le travail de la terre. Alors," … "il les laissa et fit cesser la persécution" … "des églises." (13392-13395)

   What it adds: a second, Syriac line of transmission (a later writer); the kingdom question set before the wealth question; their answer given in direct speech and as a creed (crucified, died, rose, ascended, will return); Domitian "rejoiced" rather than "despised them"; it says "children of Judas, the brother of Our Lord" without Hegesippus's qualifier. It bears on rows R4-R9, on "What came of them", on Do not say ("words given to them as direct speech", "Jude, the brother of Jesus"), and on R9's note that "no other held source tells of such a decree".

   The same chapter also holds an **opposing account of why Domitian stopped**, 13286-13287: "Domitien, en entendant cela, fut" … "saisi d'admiration et fit cesser la persécution. — Fin." Here the cause is a philosopher's word to his master about the Christians (13276-13286), not the grandsons' hearing. And 13305-13306 give Vespasian's order ("En ce temps-là, Vespasien ordonna" … "de tuer tous les descendants de la race"), a second witness to R16.

2. **The Syriac epitome of Eusebius's Chronicle** (Guidi, Chronica minora, Latin version), `chronica-minora-pars-prior-versio-lat_guidi1903.txt` 6991-6992, under its canon "Initium temporum canonum ab Abrahamo … usque ad annum [20] Constantini" (5807-5808):
   > "lussit Domitianus ut. interficerentur omnes qui essent e familia" … "Davidis, ne quis maneret successor regni Iudaeorum."

   What it adds: a second witness to Domitian's order (R20), from the Syriac line of Eusebius's Chronicle and not from Jerome's Latin. It belongs under "What came of them" and in the Dates row for the hearing.

3. **Prosper of Aquitaine, Epitome of the Chronicle**, entry 532, `prosper_chronica-minora-1-lat_mommsen1892.txt` 48893-48894:
   > "532 Domitianus eos qui dc genere David crant interfici Hier. 21 12" … "praecepit, ut nullus ludaeorum regni rcliquus foret."

   What it adds: a fifth-century Latin carrier of Jerome's line (R20), under "What came of them". Its wording is Jerome's, so it is a copy, not a new event; it is light.

4. **Hegesippus, Church History III.32.7-8, a part of S1 with no row.** `npnf201_eusebius-church-history-life-of-constantine.xml` 19412-19417:
   > "the same man, while recounting the events of that period, records that" … "the Church up to that time had remained a pure and uncorrupted virgin," … "since, if there were any that attempted to corrupt the sound norm of" … "the preaching of salvation, they lay until then concealed in obscure" … "darkness."

   The file sets III.32.1-3 and 7-8 aside together as "Symeon's martyrdom" (The sweep, last but one bullet). But §7-8 is not about Symeon. It is Hegesippus's own frame for "that period": the generation in which the grandsons "took the lead of every church" and "profound peace" held (R11). It bears on "What came after" and belongs in the S1 core table as a part, with a row. (IV.22.4's "virgin" line, which the core table cites, is a different passage.)

5. **Origen, Commentary on Matthew X.17**, `anf09_gospel-of-peter-diatessaron-origen-commentaries.xml` 30600-30607:
   > "They thought, then, that He was the" … "son of Joseph and Mary.  But some say, basing it on a tradition in" … "the Gospel according to Peter," … "or “The Book of James,”" … "that the" … "brethren of Jesus were sons of Joseph by a former wife, whom he married" … "before Mary.  Now those who say so wish to preserve the honour of" … "Mary in virginity to the end,"

   What it adds: the earliest held witness to the dispute over "brother" that R22 and R23 rate Contested (Caesarea, third century, a century before Epiphanius), and the Gospel verse it comments on names Judas among the brothers (30600). The census already uses this passage for another entry (`world-census.json` line 683).

Checked and not held, as the file says: Rufinus's Latin of Church History III (the held Rufinus in Schwartz-Mommsen is X-XI); the Syriac and the Armenian Eusebius of the Church History; Nicephorus III.10 (PG 147 holds only the later books); Syncellus; Zonaras XI (the held Zonaras is XIII-XVIII); Philip of Side's Zoker fragment (Otto's Corpus Apologetarum IX holds other Philip fragments, not this one). Sozomen (NPNF 2.2) names Hegesippus only as a source of others (22327, 26367); no passage on the Lord's family. Bede's Chronica maiora carries Domitian's persecution, not the order against David's line. Barhebraeus, Ecclesiastical Chronicle I, has the Jerusalem bishops (3776-3781) and not the grandsons. The Bollandists (Acta Sanctorum, May III, 721-735) and Ruinart (5637-5655) retell Eusebius: modern editors, not witnesses.

Not counted, for the author's eye: Africanus's own word on how far to trust the Lord's relatives as tellers, `anf06_…xml` 13128-13131 ("For the kinsmen of the Saviour after the" … "flesh, whether to magnify their own origin or simply to state the fact," … "but at all events speaking truth"). It qualifies R21 and sits in S5 just before the row's lines.

## Sides missed

- **Later writers, a differing account.** Michael the Syrian (missed source 1) gives a second reason why Domitian stopped persecuting, and a different emperor's mood at the hearing. The file has only Eusebius's line of the story and Tertullian.
- **The third reading of "brother".** R22 and R23 give two views: Joseph's sons by an earlier marriage (Epiphanius) and kinsmen (Jerome). The view Jerome writes against, that they were Mary's own sons (Helvidius), is in S7 itself and has no row. Origen (missed source 5) shows that the view that they were Mary's sons was also held, as "They thought, then, that He was the son of Joseph and Mary".
- Their own voice, opponents' and outsiders': none held beyond what the file already lists. The "heretics" who informed appear only in Eusebius and Hegesippus (R12, R13). No Roman or Jewish source tells of the hearing. The file says this plainly.

## Row faults

Rows tested at their file and lines: R1, R2, R5, R6, R7, R8, R10, R11, R13, R15, R16, R19, R20, R21, R22, R23. The ellipses in the npnf201 rows are meant to step over McGiffert's notes. Where they also drop the text's own words, that is a fault.

1. **R11: a clause dropped.** The row reads "They came, therefore, and took the lead of every church" … "and as relatives of the Lord." The text at 19380-19393 reads "took the lead of every church" [note] "as witnesses" [note] "and as relatives of the Lord." The ellipsis drops "as witnesses", the first of the two grounds Hegesippus gives. Quotes offered 6 keeps it; the row does not.
2. **R15: words dropped across the notes.** The row reads "related to the Lord according to the" … "to take counsel as to who was worthy to succeed" … "They all with one consent". The text at 16487-16509 reads "according to the" / "flesh" [note] "(for the majority of them also were still" / "alive) to take counsel as to who was worthy to succeed" / "James." The row drops "flesh", the parenthesis, and "James", the man succeeded.
3. **R16: cut off mid-sentence.** The row ends "a most terrible persecution again hung over the". The text at 16554-16555 reads "hung over the" / "Jews." The row drops the last word, so the row no longer says whom the persecution fell on.
4. **R22: cut mid-word, and the rendering reaches past the cited lines.** The Greek ends "καὶ Ἰούδαν, καὶ Σα" at 54187. The rendering gives "Salome and Mary", which stand at 54188 ("λώμην, χαὶ Μαρίαν."), outside the cited lines 54180-54187.
5. **R21: a place not in the source.** The place column reads "Galilee and Judea". Africanus at 13203-13205 says "from Nazara and Cochaba, Judean villages". "Galilee" is a modern identification of Nazara. The Do not say list rules out "farmers of Galilee" for the same reason, so the row should give "Nazara and Cochaba, which Africanus calls Judean villages".

Rows that hold: R1, R2, R5, R6, R7, R8, R10, R13, R19 (ANF 3 1841-1844, and Oehler 13015-13017 as quoted), R20 (Fotheringham 42041-42045), R23. The Routh Greek in Quotes offered 1-6 matches the cited lines (11833, 11865-11869, 11881-11897, 11900-11917, 11925-11933, 12004-12008). Each "quoted" or "retelling" label on R1-R11 matches McGiffert's division at note 724.

## Contested rows

- **R22** says how they differ: Epiphanius, Jerome, and Hegesippus's own qualifier. It does not name the third view (see Sides missed).
- **R23** refers to R22 for the difference. That is enough, since R22 names Jerome's view. The same gap applies to the third view.
- No other row is rated Contested. With Michael the Syrian held, R9 (the decree) has a differing later account of why Domitian stopped. The hand that adds missed source 1 should weigh whether R9's confidence note still stands as written.

## The home

Tested against `cic-website/data/world-census.json`:

- `post-apostolic-house-church`: start 70, end 200; regions "Mediterranean", "Middle East"; `region` "Antioch, Asia Minor, Rome" (37485-37514). Its shortDescription at 37736 is as the file quotes it. Its card timeline already holds "Under the emperor Domitian" / "The grandsons of Jude stand before the emperor" (37805-37806). The happening (Domitian, 81-96) and Hegesippus's writing (the 170s) both fall inside 70-200.
- `palestinian-church-pre-constantinian`: start 185, end 312; dates "Late 2nd century to about 311"; region "Caesarea Maritima, Jerusalem, Emmaus" (54751-54759). The happening falls about ninety years before its window opens. One point the file does not note: this entry's "influential" card gives its years as "from James to the siege under Hadrian, as Eusebius lists its bishops" (2754-2755). So that card reaches back into the first century through Eusebius's list of Jerusalem bishops. Even so, no held source places the grandsons in Palestine or at Jerusalem. Hegesippus says they led "every church" (R11), and the place of the hearing is not given.

Verdict: the home claim holds. `post-apostolic-house-church` holds this story by window, and its card already tells it. `palestinian-church-pre-constantinian` fails on window, and on place for want of a source. The ruling stays Mark's, as the file says. The "from James" line on the Palestinian card should be put before him with it.
