# lpc full-read fix pass: independent review, round 1, part 7

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-lpc`, HEAD `81991cc6e1acc831fda00c280ae6e1fece18f4af`, base `ff184f9a2bf3c43d60c46791778be095ee7ca48b`.

VERDICT: REVISE. 4 blocking findings, 7 non-blocking findings, 8 dates to restore.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| lpc.demo.font-twice-answered | 3 (two turns) | Changes supported. Two spans go under Dates to restore. Consistency note (finding 11). |
| lpc.demo.road-back-examined | 2 | Both changes supported. No finding. |
| lpc.contested.compel-coercion-development | 9 (use_note, claim, held_against, concedes) | Rewrites supported. Two blocking findings: an over-removal (1) and a new false limit (2). Two dates to restore. |
| lpc.contested.cyprian-death-genre | 5 | Rewrites supported. One blocking over-removal (3). |
| lpc.contested.de-unitate-recensions | 7 | One blocking over-removal (4), one non-blocking over-removal (5). Two dates to restore. |
| lpc.contested.grace-pelagius-characterization | 5 | Rewrites supported. One non-blocking finding (10). |
| lpc.core.latin-pastoral-congregational-christianity | 15 | Most changes supported. Four non-blocking over-removals (6, 7, 8, 9). Two dates to restore. |

Front matter, all seven: no confidence field changed (checked with a diff of every confidence line under records/lpc). Body is empty after the closing `---` in all seven. The four contested records have `use_note.status: provisional`, a one-sentence `means`, and three or four `not_for` lines. The two demonstrations and the world_core have no `use_note` block. No record-talk word was added to an emic spoken field. No quote record is in this set.

## Findings

### 1. BLOCKING. lpc.contested.compel-coercion-development, held_against and concedes: over-removal of the reception history

Removed (held_against[2]): "The modern historiography of religious coercion treats this same warrant as the most-cited patristic ancestor of later inquisitorial practice". Removed from concedes: "how far the pastoral-correction framing should be credited against the reception history that reads this position as an ancestor of later coercive practice."

The fixer's notes say no vendored text carries this. Two vendored files with source records in this world do.
- cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 10741 (the volume's Preface to the anti-Donatist writings; the file is the edition of lpc.source.augustine-on-baptism-against-the-donatists and lpc.source.augustine-answer-to-petilian): "Starting with a forced interpretation of the words, 'Compel them to come in,' ... he enunciates principles of coercion which, though in him they were subdued ... yet found their natural development in the despotic intolerance of the Papacy, and the horrors of the Inquisition."
- cic/texts/npnf101_augustine-confessions-letters.xml, lines 2444-2450 (Schaff's Prolegomena; the file is the edition of lpc.source.augustine-letter-93-to-vincentius): "These works are the chief patristic authority of the Roman Catholic doctrine of the church and against the sects ... Augustin defended in his later years even the principle of forcible coërcion and persecution against heretics and schismatics by a false exegesis of the words in the parable 'Compel them to come in'".

"most-cited" was a ranking and rightly went. The reading of this warrant as an ancestor of the Inquisition is a named scholar's position in a vendored text. This is an etic contested record, and that reading was one of the two open questions in concedes. Dropping it removes a supported counter-position.

Fix. Add to held_against: "Nineteenth-century editors read this warrant as an ancestor of later persecution. The preface to the English edition of his anti-Donatist writings says his principles of coercion found their natural development in the intolerance of the Papacy and the horrors of the Inquisition." Restore the end of concedes: "and how far Augustine's own framing of the compulsion as a healing correction should be credited against later readers who saw in it an ancestor of the Inquisition."

### 2. BLOCKING. lpc.contested.compel-coercion-development, held_against[1]: new false limit

New words: "The Donatist side reaches it only as Augustine quotes it, as when he sets out Petilian's charge that the Catholics persecute under the name of peace and unity (Answer to Petilian II.17.38)."

The acts of the 411 conference carry the Donatist bishops' own written words on persecution, not quoted by Augustine. cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt has a source record in this world (lpc.source.lancel-actes-de-la-conference-de-carthage-411, lines 32-38 and 41, "read against the Migne printing").
- Lines 129600-129603, the Donatist mandate read into the acts: "Januarianus et caeteri episcopi veritatis catliolicae, quye persecutionem palitur, non qu;e facit" (OCR for "catholicae, quae persecutionem patitur, non quae facit").
- Lines 129671-129674, the same heading read again: "episcopi veritatis eatbolicar, quae persecutionem paiiiur, non qu:e facit".
- Lines 126234-126236, a Donatist bishop's subscription: "una cum traditoribus et persecutoribus nostris confliximus" (OCR "persecutorihus noslris coufliximus").

So the Donatist side's own words against Catholic persecution stand in a vendored text outside Augustine's quotation. The world's honest limit lpc.limit.411-gesta-unread keeps these acts "for narrow, independently checkable facts only"; these lines are that kind of fact. The new sentence is a false limit, the worst class, and it was introduced by this pass.

Fix: "The Donatist side reaches it mostly as Augustine quotes it, as when he sets out Petilian's charge that the Catholics persecute under the name of peace and unity (Answer to Petilian II.17.38). At the conference of 411 the Donatist bishops also called their own church the one that suffers persecution and does not inflict it (Gesta of the Conference of Carthage)."

### 3. BLOCKING. lpc.contested.cyprian-death-genre, claim and concedes: over-removal of the dating

Removed from claim: "The account can be dated with fair confidence." Removed from concedes: "datable with reasonable confidence". The notes say "no vendored passage dates the work beyond its being written after the death."

cic/texts/harnack_vita-cypriani-commentary-lat-deu_1913.txt has a source record in this world (lpc.source.harnack-vita-cypriani-commentary, kind: vendored). Lines 367-381: "Wann Pontius diese Schrift verfaßt hat, läßt sich aus sorgfältiger Lectüre leicht ermitteln ... sie kann aber auch schwerlich später als ein Jahr nach dem Martyrium Cyprians niedergeschrieben sein ... Man wird daher nicht irren, wenn man das Jahr 259 als Jahr der Abfassung feststellt (dies ist auch die herrschende Ansicht)."

The claim side of this contested record argues that Pontius meets the CF author test, which includes datability. A vendored scholar supports that part directly. The removal weakens the claim side on a false premise.

Fix. In claim, after "He wrote after the death, as one who lived on.": "Harnack, in 1913, dated the account to within a year of the death, and called that the common view." In concedes, restore the element: "... writing after the death as one who outlived him, and dated by Harnack to within a year of it ...".

### 4. BLOCKING. lpc.contested.de-unitate-recensions, held_against[0] and [1]: over-removal of Chapman's position, which a vendored text reports

New words: "Chapman's study and van den Eynde's 1933 article ... are not read by this build, so this record does not say what either argued." And: "An alternative reading -- that Cyprian himself authored both recensions ... -- is not ruled out by anything this build has read."

cic/texts/vonsoden_cyprianische-briefsammlung-deu_1904.txt has source records in this world (lpc.source.von-soden-cyprianische-briefsammlung and lpc.source.von-soden-die-cyprianische-briefsammlung). It says what Chapman argued, and that others accepted it.
- Lines 1856-1862: "Cyprian änderte in dem (mit ep. 54) nach Rom gesandten Exemplar seines Traktats de unitate ecclesiae den Text des 4. Kapitels so, daß er eine Spitze gegen Novatian erhielt. Diese ... sehr ansprechende Erklärung der berühmten Interpolation jenes Kapitels hat Chapman in einem Aufsatz (LV Nr 7) gegeben und m. E. ausreichend begründet. Auch Harnack ist ihm beigetreten".
- Lines 7060-7066: "die berühmte Interpolation oder richtiger Korrektur im 4. Kapitel ... wie Chapman ausführlich gezeigt hat ... Welche Richtung älter ist, kann nicht entschieden werden".
- Lines 11318-11321: "wenn sie von Cyprian selbst stammt, wie Chapman wahrscheinlich gemacht hat".

The record's held_against side is exactly the reading that Cyprian wrote both forms. A vendored scholar in this world reports that Chapman argued it, that Harnack agreed, and that von Soden found it well grounded. Saying the record "does not say what either argued" and that the reading is merely "not ruled out" leaves the strongest supported counter-position out, and reads as if nothing read supports it. (The old words, that Chapman "first identified and argued the interpolation thesis", were wrong for the same reason, so the fixer was right to remove them.)

Fix. held_against[0], replace the Chapman sentence: "Von Soden (1904) reports that Chapman argued Cyprian himself changed chapter 4 in the copy he sent to Rome, to aim it against Novatian. Von Soden found that well grounded, and says Harnack agreed. Van den Eynde's 1933 article is named in this world's own Registry but is not read by this build." held_against[1], replace "is not ruled out by anything this build has read" with "was argued by Chapman and accepted by Harnack and von Soden, as von Soden reports."

### 5. NON-BLOCKING. lpc.contested.de-unitate-recensions, concedes: Felicissimus dropped

Removed: "written amid the Novatianist and Felicissimus crises around 251". The notes say "no vendored passage ties De Unitate to Felicissimus".

cic/texts/monceaux_histoire-litteraire-afrique-chretienne-tome2_1902.txt (source record lpc.source.monceaux-histoire-litteraire-tome2), lines 16907-16912, on what the treatise means by unity: "Felicissimus, à Carthage, s'était séparé de son évêque et allait bientôt lui opposer un rival; les Novatianistes, à Rome, en Afrique et ailleurs, commençaient à organiser des communautés distinctes." Lines 14227-14231 date the treatise: "Au printemps de 251 appartiennent le De lapsis et le De catholicae ecclesiae unitate. Ici, la date est certaine."

The record is not wrong without Felicissimus, but it is thinner than the vendored sources allow.

Fix: "That the treatise addresses schism and the one episcopate is not in dispute. Monceaux sets it against both Felicissimus's break at Carthage and Novatian's schism, and dates it to the spring of 251."

### 6. NON-BLOCKING. lpc.core.latin-pastoral-congregational-christianity, horizon, thinness, cautions item 2, thin_topics: the possible sermons from the silent century

Removed in four places: "Nine sermons may come from those years, and a manuscript names one of them as a sermon of Optatus. We have not read them, so the silence may not be complete." (with its short forms). The notes say the vendored text (Morin 1917) has no source record in this world.

A different vendored edition with a source record carries the core of the claim: cic/texts/augustine_sermones-post-maurinos-reperti-lat_morin1930.txt (lpc.source.morin-sermones-post-maurinos-reperti, kind: vendored).
- Lines 32679-32681: "DE NAT : INFANTUM (Est Optati Milevit. sermo primum in Appendice editionis meae, n. 2, postea integer ab Andrea Wilmart emissus".
- Lines 56031-56034: "Ipsum integrum, atque Optato Milevitano ep. restitutum ex vetere codice Floriacense iam dudum edidit Andreas Wilmart ... Optati revera eum esse paullo post demonstravit D. Bernardus Capelle".
- Lines 58972-58975, on another sermon: "Est auctoris profecto Afri ... saeculo igitur IV nondum ad finem vergente. De Optato haud sine quadam verisimilitudine cogitavit editor."

"Nine" is not in Morin 1930 as read here. But the point that a sermon from those years, held in our sermon collections, has been restored to Optatus is supported. The world_core still hedges ("so far as we have read"), so it is not misleading, which is why this is non-blocking.

Fix (horizon; the same short form in the other three places): "One sermon in our collections, perhaps more, has been restored by modern editors to Optatus of Milevis, a bishop of those years. We have not weighed it, so the silence may not be complete."

### 7. NON-BLOCKING. lpc.core.latin-pastoral-congregational-christianity, horizon: the day of Augustine's death

Removed: "on 28 August 430". The notes treat the day as a later teller's specific, known only through Weiskotten's introduction.

cic/texts/prosper_chronica-minora-1-lat_mommsen1892.txt has a source record in this world (lpc.source.prosper-epitoma-chronicon-mommsen1892). Lines 54203-54208, under the consuls Theodosius XIII and Valentinian III: "Aurelius Augustinus episcopus per omnia excellentissimus moritur V. kl. Sept., libris Iuliani inter impetus obsidentium Vandalorum in ipso dierum suorum fine respondens".

The day stands in a fifth-century chronicle, a later teller with a record in this world. It can return with attribution. Also listed under Dates to restore.

Fix: "Augustine fell ill in the third month of the siege, and died in the city while the siege went on. The chronicler Prosper gives the day as 28 August."

### 8. NON-BLOCKING. lpc.core.latin-pastoral-congregational-christianity, horizon: Carthage's rank

Removed: "Through most of this world's span it was the largest Latin Christian city outside Rome." The notes say no vendored text gives a ranking.

cic/texts/npnf101_augustine-confessions-letters.xml, lines 3509-3512 (Schaff's Prolegomena, citing Herodian): "Carthage ... had become, since its restoration and colonization under Augustus Cæsar, an 'exceeding great city,' in wealth and importance next to Rome." "largest" and "Christian" are not in it, so the old wording was too strong. A milder, supported form was available.

Fix: "Schaff, following Herodian, calls it a very great city, next to Rome in wealth and importance."

### 9. NON-BLOCKING. lpc.core.latin-pastoral-congregational-christianity, thin_topics (first note): "Berber" dropped from the culture note

Removed from the note: "the older Punic and Berber culture" became "the older Punic culture". The keywords of the same entry still read "Punic" and "Berber" (lines 307-308), so the entry now disagrees with itself.

Removing "Berber-speaking" from the `thinness` sentence was right: that sentence says the people are "named" in our writings, and Letter LXVI names Punic only. The thin_topics note makes no such claim. It names an older culture whose influence we cannot measure. cic/texts/monceaux_histoire-litteraire-afrique-chretienne-tome1_1901.txt (source record lpc.source.monceaux-histoire-litteraire-tome1), line 2595: "Sur ce vieux fond des dévotions puniques et berbères".

Fix: restore "How deeply the older Punic and Berber culture shaped ordinary congregational life is a question we cannot answer." in the thin_topics note only.

### 10. NON-BLOCKING. lpc.contested.grace-pelagius-characterization, held_against[2]: the added Proceedings 31 sentence leaves out how it ends

New words: "He says he had feared that Pelagius meant by grace only our nature as created with free will, and then weighs Pelagius's own answers before judging (On the Proceedings of Pelagius 31)."

cic/texts/npnf105_augustine-anti-pelagian-writings.xml, lines 9990-10000: "Now, however, since he anathematizes those persons ... it is quite evident that he really means the grace which is preached in the Church of Christ". At Proceedings 31 Augustine judged in Pelagius's favor. Later he judged the reverse from Pelagius's books (On the Grace of Christ I.3, lines 10671-10676: "is proved, notwithstanding, to hold ... no other sentiments than those which he seemingly condemned"). The sentence is true. It is stronger evidence for this held_against item if it says both.

Fix: "At the time he judged in Pelagius's favor (On the Proceedings of Pelagius 31). Later, reading Pelagius's books, he judged the reverse (On the Grace of Christ I.3)."

### 11. NON-BLOCKING. Consistency: the span between the two bishops

lpc.demo.font-twice-answered now says "in two different ages" and "Cyprian answered in the age before the schism of Donatus. Augustine answered while that schism still stood." The world_core `formation_logic`, untouched, still says "Nearly a century and a half later", and its horizon says "A century later". Restoring the demonstration's spans under the dates rule (below) removes the difference. If the project lead rules against editor-only spans, the world_core lines must change in the same way.

## Dates to restore

Each was changed only because it rests on a modern editor's dating or is not in a primary text.

1. lpc.demo.font-twice-answered, exchange[1].text. Old: "We answered it twice, by two of our own bishops, a century and a half apart, and the two answers are opposites."
2. lpc.demo.font-twice-answered, exchange[3].text. Old: "Nearly a century and a half lay between the two answers." (The new two sentences on the ages may stay beside it.)
3. lpc.contested.compel-coercion-development, claim. Old: "a narrow and unsuccessful solicitation of legal protection (Letter 185 §§25-26, earlier in his own episcopate)". The NPNF endnote gives 401.
4. lpc.contested.compel-coercion-development, concedes. Old: "Letter 185 §§25-26''s own narrow, unsuccessful solicitation of legal protection early in Augustine''s episcopate".
5. lpc.contested.de-unitate-recensions, concedes. Old: "and that it was written amid the Novatianist and Felicissimus crises around 251, is not in dispute". The new words attribute 251 to the ANF edition. Monceaux (tome 2, lines 14227-14231) also gives spring 251 as certain. Felicissimus is finding 5.
6. lpc.contested.de-unitate-recensions, held_against[2]. Old: "it predates that controversy by four to five years". The new words attribute the span to the ANF dates.
7. lpc.core.latin-pastoral-congregational-christianity, cautions item 4. Old: "Then, early in his time as bishop, he sought legal protection in a real but narrow way".
8. lpc.core.latin-pastoral-congregational-christianity, horizon. Old: "Augustine died in the city on 28 August 430, while the siege went on." Prosper supports the day (finding 7).

## Rulings on the fixers' unsettled items

- lpc.demo.font-twice-answered, the world_core's "Nearly a century and a half later". A date-frame question for the project lead. Restoring dates 1 and 2 makes the two records agree (finding 11).
- lpc.contested.compel-coercion-development, (a) the held_against opening quotes the lexicon entry's question. Fair: it names a question as the lexicon entry's and asserts no fact. (b) The lexicon entry lpc.term.compel-them-to-come-in still carries the Inquisition sentence. That sentence has vendored support (npnf104 line 10741; finding 1) if it is attributed to the nineteenth-century editors. If the entry says the earlier view is known "only through his own later account", that is a false limit against Letter XXIII §7 (npnf101 lines 24472-24480). Not in my set; for its reviewer. (c) Letter XXXIV §1 as a second statement of the earlier view. Supported: npnf101 lines 26183-26186, "my desire is, not that any one should against his will be coerced into the Catholic communion". Optional to add.
- lpc.contested.cyprian-death-genre, (a) the unvendored Delehaye source entry on Cyprian of Antioch. No spoken sentence rests on it. A policy question for the project lead. (b) Jerome's naming carried through Delehaye. Supported: Delehaye, lines 3903-3906, "c'est S. Jérôme qui nomme l'auteur Pontius diaconus Cypriani".
- lpc.contested.de-unitate-recensions, (a) whether chapter 5 also differs. Unsupported as to chapter 5. Every vendored witness places both disputed readings in chapter 4: ANF V notes at lines 42263-42278; Hartel's apparatus, cic/texts/cyprian_opera-omnia-critical_hartel-csel3-pars1-2.txt lines 7816-7832 and 7853-7860; von Soden line 7061, "im 4. Kapitel"; Monceaux tome 2 line 16946, "au chapitre 4". The use_note.means "Two chapters of Cyprian's book on the unity of the church survive in two forms" says more than the texts. Minimal true rewording: "One chapter of Cyprian's book on the unity of the church, chapter 4, survives in two forms, and whether he wrote both is still open." World_core caution 7 ("Chapters 4-5 of De Unitate are in our hands in two versions") needs the same change: "Chapter 4 of De Unitate is in our hands in two versions." (b) What Chapman argued. Settled by von Soden (finding 4): Chapman argued Cyprian himself changed chapter 4.
- lpc.contested.grace-pelagius-characterization, the statistic that 1,798 is "by a wide margin, the single highest of any term in this world's own lexicon". A count of the project's lexicon, not a claim about the world. I did not recount it. For the project lead.
- lpc.core.latin-pastoral-congregational-christianity, (a) new source records for Morin 1917 and PL 38. A policy question for the project lead. Note that Morin 1930 already has a source record and carries the Optatus restoration (finding 6). (b) The date frame of the record. A policy question for the project lead (see Dates to restore). (c) "Augustine died in the city" in 430. Prosper, which has a source record in this world, gives both the year (by consuls) and the day (finding 7).

## Second read of unchanged records

There are three unchanged records, so I read all three sentence by sentence: lpc.demo.compel-three-phase, lpc.demo.who-is-jesus-to-us, lpc.craft.datus-voice.

- lpc.demo.compel-three-phase. Every sentence checked against Letter 185 §§25-26 (npnf104 lines 19623-19635) and Letter XCIII §17 (npnf101 lines 38245-38260). No faulty sentence. Two notes, not findings. "Fear of the emperors' edicts brought it back to the one communion" is fair for "brought over to the Catholic unity" in Augustine's own frame. "By his own later account, he first held that no one should be forced" is true, but the contested record now adds that Letter XXIII §7 shows the view at the time. The demonstration does not say "only", so it does not conflict.
- lpc.demo.who-is-jesus-to-us. Checked against Sermon 88 §3 (npnf106 line 20848: "Peter ... and Paul, the rest of the Apostles, and the holy Bishops who were after them, and blessed Cyprian"), Sermon 87 §3 (lines 20614-20615: "touching the pulse of his heart"; "efface the threefold denial of fear") and Enchiridion 53 (npnf103 lines 21786-21800). No faulty sentence.
- lpc.craft.datus-voice. Every factual sentence and all nine source anchors were checked: De Lapsis §4 (ANF V line 43727, "wounded in the wound of his flock"); Life of Cyprian §15 (lines 28184-28186, "kept watch before the officer's door"); Sermon 51 (npnf106 line 9398, "this your longing expectation is a prayer for me"); Possidius XXXI (lines 4924-4927, the psalms "as they hung upon the wall"); Possidius XXVIII for the siege. No faulty sentence.

## For the project lead

1. The dates rule. Eight changes in this set rest only on editor dating (see Dates to restore). Two of them (the font-twice spans) leave the demonstration out of step with the world_core until you rule.
2. Pelagius's own Letter to Demetrias is vendored (cic/texts/pelagius_epistula-ad-demetriadem-lat_migne.txt) but has no source record in lpc. The grace record's limit, "No separate work of Pelagius has a place in this world's own record", is true as worded, but a check against Pelagius's own words is possible if you want one.
3. The 411 Gesta. lpc.limit.411-gesta-unread treats the Migne printing as not validly read. Finding 2 relies on three short, checkable lines from it (the Donatist mandate's heading and one subscription). Please confirm that this use fits the limit's "narrow, independently checkable facts".
4. Over-removal on the "no source record" test. The fixer held several sentences because a vendored text lacked a source record. In each case in findings 3, 4, 5, 6, 7, 8 and 9, a different vendored text with a source record in this world carried the claim or a milder form of it. A search across all lpc source editions before holding a claim would catch these.

## What was searched

- Diffs base to HEAD for all seven changed records. Each record read whole. Each notes file read.
- ANF V (anf05) at Epistles IX, X, XX-XXII (lines 29765-29778, 29930-29950, 30812-30842), the Life of Cyprian §§12, 15, 18-19, De Unitate with notes (lines 42100-42295), Epistle LXXI heading (line 38295), De Lapsis §4.
- NPNF I.1 (npnf101): Letter XXIII (lines 24225-24482), Letter XXXIV §1, Letter XCIII §§16-17 and §35 (lines 38230-38262, 38822-38840), Letter LXVI, Schaff's Prolegomena (lines 2430-2465, 3505-3514); grep for "Inquisition", "compel them to come in", "next to Rome".
- NPNF I.4 (npnf104): On Baptism I.1-2 and III.2 (lines 10808-10828, 11596-11604), Answer to Petilian II.17.38 (line 16106), Letter 185 §§25-26 (lines 19620-19636), the Preface (lines 10701-10745).
- NPNF I.5 (npnf105): Proceedings 16 and 31, Grace of Christ I.3 and I.45, preface line 695.
- NPNF I.3 and I.6 for the unchanged records.
- Delehaye, Les passions des martyrs, lines 3895-3915. Harnack 1913, lines 362-384 and a grep for "Abfassung", "verfaßt", "259". Von Soden 1904, grep for "Chapman" and "Kapitel". Monceaux tomes 1, 2, 4, 6, 6-7, grep for "Chapman", "interpol", "unitate", "Felicissimus", "Perpétue", "Proconsulaire", "Hippone", "berbères", "seconde ville", "après Rome". Hartel CSEL 3, grep for "primatus Petro" and lines 7815-7860.
- Prosper (Mommsen 1892), grep for "Augustinus episcopus", lines 54195-54215. Possidius (Weiskotten), lines 145-152, 2128-2135, 4140-4150, 4922-4930.
- PL 11 (Gesta of 411), grep for "persecut", lines 126228-126240 and 129590-129676.
- Morin 1930, grep for "Optat" and "Perpetu", lines 33630-33650, 56025-56040, 58965-58980, 32672-32685.
- cic/texts listing for Pelagius, Optatus, Tyconius, Donatist and Gesta files. records/lpc/source for which vendored files have source records in this world.
- All cic/texts files for "hundred and fifty", "hundred and forty" and "century and a half": no primary text gives the span between the two bishops.
- Not checked: the 1,798 count in the grace record; Morin 1917 and PL 38, which have no source record here; the full 411 acts beyond the lines cited.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 6e31db8d), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Each year or span under "Dates to restore" was put back as it stood before the pass; whether such dates may be voiced is the project lead's open question and is carried in the world's Open Gaps entry OG-181. Each record's notes file in `records_full_read_2026-12-20/lpc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items under "For the project lead" were left as they are and are carried in OG-181. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
