# syr sibling stretch fix, independent review, round 1, part 2 (authority, catholicos, persecution, Bardaisan and gospel-harmony cluster)

Reviewer: independent Opus review, round 1

VERDICT: REVISE. 3 blocking findings, 10 non-blocking findings. Of 19 fixers' unsettled items on records in this set that concern spoken words, 8 are ruled faulty (rewordings given below); the rest are fair or are policy questions listed for the project lead.

Branch `claude/records-stretch-fix-2`, HEAD `a6d875b8`, compared with `64292916`. The working tree matches HEAD for every record in this set (`git diff a6d875b8 -- records/syr` is empty). The fast gates pass: `python -m engine.m10.cli records syr` gives PASS, and `regate syr --base origin/main` gives PASS (it notes only failures that were already there at the base).

## Records reviewed

| Record | Sentences changed | Checked against | Result |
|---|---|---|---|
| syr.contested.papa-primacy | held_against[0], [1], [2]; concedes (1 clause); status | Bar Hebraeus III 1668-1680, 1864-1884, 2058-2063, 2513-2519; Synodicon 16153-16172, 18945-19038; Parisot XIV.25 | Pass; non-blocking N5 |
| syr.demo.authority | representative turn, about 10 sentences | NPNF13 14945-14962, 15141-15196; Parisot XIV.1, XIV.25; Synodicon Canon XXI | Pass |
| syr.demo.unsettled | representative turn, about 12 sentences; divergence_note; one locus | Parisot XIV.25; Synodicon; NPNF13 28528-28567; Mitchell 403, 660-664, 903-909, 1045 | Pass |
| syr.dw.decides | text (4 sentences), positions[1], [2], tensions[0], means | NPNF13 28562-28567; Synodicon; Bar Hebraeus 2474-2519; Braun 6326-6333 | Pass on changed words; unsettled vacancy sentence ruled faulty (R4) |
| syr.dw.apostolic | text (4 sentences), positions[0], [2], means, not_for[1], locus | Addai lines 65, 75, 91 | Pass; non-blocking N3 |
| syr.dw.cost-distance | text (5 sentences), positions[2] removed, not_for[2], loci | Sozomen 28880-28900, 29048-29072, 29097-29106, 29138-29147; NPNF13 25835-25853 | BLOCKING B1; ruling R3 |
| syr.figure.papa-bar-aggai | names[1], dates.floruit | Bar Hebraeus 1668-1680, 1864-1884, 1960-1972; Synodicon 18945-18962 | Pass |
| syr.figure.simeon-bar-sabbae | bridge_line | Sozomen II.9-10 (28900-29035) | Pass |
| syr.force.authority-ambiguity-condition | description (8 sentences), manifestations[0], [1] | Parisot XIV.1, XIV.25; Bar Hebraeus 1864-1884, 2485-2489; Synodicon Canon XXI | BLOCKING B3; non-blocking N8 |
| syr.gravity.authority-ambiguity | description (3 sentences), manifestations[0]-[2], means, not_for[0], [1] | Parisot; Bar Hebraeus; Synodicon 16752-16768, 17186-17192, 17637-17720 | BLOCKING B2; non-blocking N8; ruling R6 |
| syr.gravity.persecution-endurance | description (1 sentence), means | Sozomen 29180-29200; NPNF13 27975-28000 | Pass on removal; non-blocking N2; ruling R10 |
| syr.story.simeon-martyrdom | text (5 sentences), absent_detail, means | Sozomen 28880-29035; Braun 1138-1160, 1300-1368 | Pass; non-blocking N6, N7; ruling R13 |
| syr.contested.bardaisan-nicene-floor | held_against[3], concedes (1 clause), means | ANF8 67888-67930, 68300-68340 | Pass |
| syr.figure.bardaisan | bridge_line | Mitchell (anti-Bardaisan discourses) | Pass |
| syr.gravity.diatessaron-normative | description (5 sentences), manifestations[0]-[2], means | Addai 65; ANF9 2195-2211; Eusebius 26420-26481; NPNF13, Parisot, Mitchell (search) | Pass; non-blocking N1 |
| syr.term.ewangeliyon-da-mhallete | plain_meaning, informational, evidential, quick_meaning, means | same as above, plus name search | Pass on changed words; non-blocking N1, N7; rulings R14, R15 |
| syr.story.edessa-flood-201 | text (3 sentences), tellable_as, means | Chronicle of Edessa (Cowper) 50-59, 365-370 | Pass; non-blocking N4 |
| syr.figure.jacob-of-nisibis (unchanged) | none | revision notes; record whole | No removed claim remains |
| syr.force.shapur-persecution (unchanged) | none | Sozomen; Braun; Bar Hebraeus notes | No removed claim remains; rulings R4, R5 |
| syr.quote.symeon-and-usthazanes (unchanged) | none | Sozomen 28873-28900 | No removed claim remains; non-blocking N10 |
| syr.demo.room-for-doubt (unchanged) | none | adam-grace notes; record whole | No removed claim remains |
| syr.dw.doubt (unchanged) | none | adam-grace notes; record whole | No removed claim remains |
| syr.dw.death-judgment (unchanged) | none | adam-grace notes; ANF8 68966-68968 | No removed claim remains |

## Findings

### B1. BLOCKING. syr.dw.cost-distance, `text`: a later Greek history voiced as the community's own word
- Record's words: "When the persecution came, our bishop was charged with being a friend of Rome's Caesar. Then we were taxed, then hunted. Priests and teachers were sought out most. Monks and holy virgins died too. Bishops died among the first".
- Source read: every new sentence stands on Sozomen, a fifth-century Greek history (`cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`). II.9, lines 28883-28890: "brought accusations before Sapor ... against Symeon ... and charged him with being a friend of the Cæsar of the Romans"; "ground the Christians with excessive taxes". II.11, lines 29054-29056: "the Magi sought diligently in the cities and villages for those who had concealed themselves". II.11, lines 29070-29071: "he directed that the teachers of religion should alone be slain". II.13, lines 29143-29145: "presbyters, deacons, monks, holy virgins, and others who served the churches".
- Why it fails: the content is fair, but the attribution is wrong. The brief requires a later historian to be voiced as later tellers. The revised authority record syr.dw.outsiders-empire tells the same events as "Later tellers say the Magi and the Jews accused Symeon ... They said he was a friend of the Roman Caesar". The sibling now states as plain fact what the authority voices as a later account, so the two records disagree in voice on the same matter.
- Minimal fix: "Later tellers say our bishop was charged with being a friend of Rome's Caesar. Then we were taxed, then hunted. Priests and teachers were sought out most. Monks and holy virgins died too. Bishops died among the first, and we learned what our promises were worth." (FK 3.9, FRE 83.5.)

### B2. BLOCKING. syr.gravity.authority-ambiguity, `description` and `use_note.means`: false limit against the 410 acts, inconsistent with the rest of the set
- Record's words: description "Who carried authority here, and by what right, is never settled in our years." and means "Authority here stays unsettled in our years". The fixer's notes list the first under "Checked and left as it is".
- Source read: `cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt`, the synod of 410, the last year of the window. Lines 17716-17720 (Canon XXI): "Le premier et principal siège est celui de Séleucie et Ctésiphon; l'évêque qui l'occupe est le grand métropolitain et le chef de tous les évêques". Lines 17186-17192 (Canon XII): all the bishops are to obey the bishop, catholicos, archbishop, metropolitan of Seleucia and Ctesiphon. Lines 16752-16768: the king's officers speak of the catholicos Isaac, whom it pleased the king to make head of all the Christians of the East.
- Why it fails: "never settled in our years" denies that anything was set within the window, but the acts of 410 set a first seat and a head inside it. The same fixer pass changed syr.demo.authority's "we never settled while we lived" for exactly this reason (its notes: "Class: false limit ... against the 410 canon"). syr.dw.decides, syr.demo.authority, syr.demo.unsettled and syr.force.authority-ambiguity-condition all now say that in 410 a synod set the seat of Seleucia and Ctesiphon first. Only this record still says "never".
- Minimal fix: description "Who carried authority here, and by what right, stayed unsettled for most of our years. In 410, at the very end of them, a synod set the seat of Seleucia and Ctesiphon first. The same canon tells of bishops who each tried to seize authority for himself." (FK 6.8, FRE 73.6.) Means: "Authority here stayed unsettled for most of our years: rank among the clergy was a sore point, Aphrahat's writings never name his rank, later tellers say Papa's own bishops opposed him, and in 410 a synod set one seat first." The 410 acts are voiced as an event, not as our own writings, which agrees with the shelf map's `role: context`.

### B3. BLOCKING. syr.force.authority-ambiguity-condition, `description`: a new claim about all our years
- Record's words: "Rank among our clergy stayed a sore point through our years."
- Source read: the two passages the record cites for rank as a sore point are dated. They are Aphrahat XIV.25 in the letter of 344 (`cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt`, lines 36246-36248: "Quis est in ordinatione antiquior ?"), and the 410 Canon XXI (Synodicon lines 17637-17656: "chacun d'eux s'applique à ravir l'autorité à son profit"). Bar Hebraeus adds complaints against Papa nine years after Nicaea (lines 1864-1870).
- Why it fails: "stayed ... through our years" spreads two or three dated moments, all on the Persian side, over the whole window from 200 to 410, Edessa included. This is the frequency or universality class, and the rewrite added it in a sentence it changed. The authority record syr.dw.unsettled says only: "rank among the clergy was a sore point in the sage's letter of 344, and again at the synod of 410".
- Minimal fix: "Rank among our clergy was a sore point in 344, and again in 410." (FK 3.8, FRE 88.9.)

### N1. NON-BLOCKING. syr.gravity.diatessaron-normative (`description`) and syr.term.ewangeliyon-da-mhallete (`senses.informational`): one reading turned into two
- Record's words: normative, "There they heard the Old and New Testament read, and the Diatessaron." ewangeliyon, "Our story of Addai tells of it read before the people of Edessa, with the Old and New Testament."
- Source read: `cic/texts/addai_doctrine-of-addai.txt`, line 65: "came to the prayer of the service, and to the reading of the Old and New Testament, of the Diatessaron".
- Why it is weak: in the story, "of the Diatessaron" stands beside "the Old and New Testament" as a further naming of what was read. "and the Diatessaron" and "with the Old and New Testament" turn it into a separate third item. The authority record syr.dw.gospel-harmony keeps the story's own shape: "There they heard the reading of the Old and New Testament, of the Diatessaron."
- Minimal fix: use the authority's sentence in both records. In ewangeliyon: "Our story of Addai tells how the people of Edessa heard the reading of the Old and New Testament, of the Diatessaron."

### N2. NON-BLOCKING. syr.gravity.persecution-endurance, `description`
- Record's words: "Later tellers say the Syrians and the people of Edessa took great care to record the martyrs' names."
- Source read: Sozomen II.14, lines 29195-29198: "to reckon off their names appeared difficult to the Persians and Syrians and to the inhabitants of Edessa, who have devoted much care to this matter."
- Why it is weak: Sozomen names the Persians first, and the record drops them. "great" and "to record" are stronger than "much care to this matter". The sentence also names Edessa, on the Roman side, just before "This holds for the Persian side only".
- Minimal fix: "Later tellers say the Syrians and the people of Edessa took care over the names of the dead." (FK 8.5, FRE 66.4.)

### N3. NON-BLOCKING. syr.dw.apostolic, `text`: two men folded into one
- Record's words: "In it, the king's scribe wrote these things down and laid them among the records."
- Source read: Addai line 91: "Labubna ... the king's scribe, wrote these things of Addai the Apostle ... Hannan also, the Tabularius, the king's Sharrir, set the hand of witness, and placed it among the records of the writings of the kings".
- Why it is weak: in the story the scribe writes and the Tabularius lays the account among the records. "records" here means the king's archive, not evidence, but the gate's record-talk list may catch it later.
- Minimal fix: "In it, the king's scribe wrote these things down, and the keeper of the king's writings laid them up."

### N4. NON-BLOCKING. syr.story.edessa-flood-201, `text`: the chronicle is not voiced as later
- Record's words: "The Chronicle of Edessa records that in the year 513 of the Greeks, about the year 201".
- Source read: Cowper's Chronicle of Edessa, lines 53-59. The entry claims it was drawn from the archives (line 59: "Mar Yahab Bar Shemesh, and Kajuma Bar Magartat, the scribes of Edessa, recorded this event"). The chronicle itself is a later compilation; the record's own modern_contrast says so ("an archival compilation made about 340 years later").
- Why it is weak: the authority syr.dw.outsiders-empire says "A later chronicle of our city tells of the great flood". The brief asks that a later chronicle be voiced as later tellers.
- Minimal fix: "A later chronicle of our city tells that in the year 513 of the Greeks, about the year 201, ..."

### N5. NON-BLOCKING. syr.contested.papa-primacy, `held_against[0]` and a new locus
- Record's words: "He also says Simeon was ordained, while Papa still lived, by bishops who had withdrawn from him." Also the new 424 locus: "the synod annuls it and proclaims Papa first".
- Source read: Bar Hebraeus III, line 2061: "Ferunt hunc Simeonem, Papa adhuc vivente, ab episcopis qui ab isto recesserant ordinatum fuisse". Synodicon lines 19019-19032: what was done against Papa was "détruit et annulé par les Pères", following "les Pères occidentaux", and "Les Pères ordonnèrent: « Mar Papa sera proclamé en tête de tous »".
- Why it is weak: Bar Hebraeus reports this as what people say ("Ferunt"), not on his own word. The locus has the 424 synod doing the annulling, but its acts report that the Fathers, after the western Fathers, annulled it and gave the order. The spoken sentence about the 424 synod is correct.
- Minimal fix: "He also reports a story that Simeon was ordained, while Papa still lived, by bishops who had withdrawn from him." Locus: "the acts report that the Fathers annulled it and ordered Papa proclaimed first".

### N6. NON-BLOCKING. syr.story.simeon-martyrdom, `text`: details removed that a vendored text does carry
- Removed words: "a crushing double tax", "refused to be its collector", "the church counted him the first of the great persecution's bishops to die for the name".
- Source read: `cic/texts/persian-martyr-acts_ausgewahlte-akten-persischer-martyrer-bkv22-deu_braun1915.txt` (the Syriac Acts of Simon, Braun's German). Lines 1313-1314: "eine List, die Christen in Persien durch doppelte Steuer zu drücken". Lines 1345-1350: "doppeltes Kopfgeld und zweifache Steuer zu erheben". Lines 1364-1367: Simon answers "daß es mir nicht zusteht, Steuer (und) Kopfgeld vom Volke Christi, meines Herrn, zu fordern". Lines 1146-1148: "Mär Simon, des Hauptes der Bischöfe und Katholikos der orientalischen Kirche, der zuerst im Orient im guten Zeugnisse Gottes sich hervortat".
- Why it is only non-blocking: the fixer's held-claims note says these details stand "only in the Syriac Acts of Simon in Braun's translation ... which has no syr source record". That is accurate, and it follows the authority record's choice to hold Braun (syr.dw.outsiders-empire notes, Held claim 1). The record is not left misleading: it is thinner, not wrong. But the brief asks that over-removal be named. The record's own `tellable_as` is "as the tradition tells it", and these Acts are that tradition. If the lead makes a source record for Braun's Acts, all three details can return, voiced as "our martyr story says". See "For the project lead".

### N7. NON-BLOCKING. Record-talk left in spoken fields of records this pass changed
- syr.dw.cost-distance `tensions[0]`: "thin in the record - what survives is the leaders' and the martyrs' price". (See ruling R3.)
- syr.story.simeon-martyrdom `modern_contrast`: "This world''s own record frames the refusal differently".
- syr.story.edessa-flood-201 `modern_contrast`: "This world''s own record is more careful".
- syr.term.ewangeliyon-da-mhallete `false_friend[1]`: "the harmony survives only in fragments and translations". (See ruling R15.)
- Why: brief item 8 bars "record(s)" as evidence and "survives" in the spoken fields of a changed record. None of these is false, and the gates pass them, so they are non-blocking. For the two modern_contrast lines, "Our own telling frames the refusal differently" and "Our own city's chronicle is more careful" would pass.

### N8. NON-BLOCKING. The removed three-paths frame survives in labels and a confidence note
- syr.gravity.authority-ambiguity `name`: "Authority-Structure Ambiguity: Covenant Standing and Episcopal Office". syr.force.authority-ambiguity-condition `name`: "The Persistent Unresolved Plurality of Authority". syr.demo.authority `confidence.divergence_note`: "the condition (unresolved plural authority) is documented".
- Why: the revised syr.dw.authority-lived guards against "a claim that bishops, the vowed and teachers were rival paths to authority". syr.gravity.authority-ambiguity now carries that same guard in its own not_for[1], while its name still sets "Covenant Standing" beside "Episcopal Office". Labels and confidence notes are not spoken text, so this is non-blocking. A name such as "Authority-Structure Ambiguity: Rank and Office" would match the body.

### N9. NON-BLOCKING. syr.dw.decides, `text` (not changed in this pass)
- Record's words: "our tradition remembers that one of them sat at the great council of Nicaea".
- Source read: the fixer cites Theodoret I.7 (`cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 6248-6253), a later Greek history. I found no line of Ephrem's Nisibene Hymns that names Nicaea.
- Why: a later Greek historian is voiced as "our tradition", which is softer than the brief's "later tellers". Minimal fix: "and later tellers say that one of them sat at the great council of Nicaea".

### N10. NON-BLOCKING. syr.quote.symeon-and-usthazanes, `modern_lens_note` (unchanged record)
- Record's words: "The cause given is institutional visibility, not belief".
- Source read: Sozomen II.9, lines 28883-28890, in the same chapter as the quote: the Jews and the Magi "charged him with being a friend of the Cæsar of the Romans".
- Why: the chapter gives a second cause, political suspicion, and the revised syr.dw.outsiders-empire puts that one at its center. No claim removed by the fifteen revisions remains in this record. This note is only incomplete. Minimal fix: "The first cause given is institutional visibility: what provoked the Magi was churches being built and clergy appointed. The same chapter adds the charge that the bishop was a friend of Rome's Caesar."

## Rulings on the fixers' unsettled items

R1. syr.contested.papa-primacy, "The 424 acts are outside the window ...". The record names them in the etic held_against as "outside this window and on Papa's side", and that is true (Synodicon 18945-19038). Fair. The question whether outside-window acts may be cited at all is listed for the lead.

R2. syr.contested.papa-primacy, `use_note.years` from 315. Policy. Listed for the lead.

R3. syr.dw.cost-distance, `tensions[0]` "what survives". The content is fair: Sozomen II.13-14 names bishops and counts others, and no vendored passage gives an ordinary member's inward cost. The wording is record-talk. Minimal fix: "the inward cost to ordinary members is thinly told; what we hold is the leaders' and the martyrs' price, and we name the difference."

R4. syr.dw.decides, "They say the persecution left the chief seat empty for about twenty years. Some count it longer." The first sentence is SUPPORTED by a vendored text, though not by the one cited. The Acts of Barba'shmin in Braun's German, `cic/texts/persian-martyr-acts_ausgewahlte-akten-persischer-martyrer-bkv22-deu_braun1915.txt` lines 6330-6333, say: "Der Principat war aus Furcht vor diesem harten Befehl ungefähr zwanzig Jahre von den Städten Seleucia und Ktesiphon genommen". So "about twenty years" is not only the Bar Hebraeus editors' report (lines 2514-2515). But the world has no source record for that file, and the record's locus cites the editors' note. The second sentence, "Some count it longer", is UNSUPPORTED as voiced: it rests only on the editors' reckoning from Elias of Nisibis (Bar Hebraeus 2515-2519 and 2529-2537), and a modern editor's note is never voiced. Bar Hebraeus's own text gives no count. It says the bishops set no head over themselves because all they had set up were killed (lines 2485-2489), and that Tamuza was chosen after Julian's death, once Shapur let the churches be restored (lines 2577-2588). Minimal true rewording now: "A later chronicle says the bishops set no head over themselves for a time. All whom they had set up had been killed. A new head was chosen only after Julian died and Shapur let the churches be rebuilt." (FK 5.8, FRE 76.5.) If the lead makes a source record for Braun's Acts: "Our martyr story says the chief seat stood empty for about twenty years." The same ruling covers syr.force.shapur-persecution `description` and `manifestations[2]`, and syr.gravity.authority-ambiguity `manifestations[3]` ("about twenty years by one count, longer by others"). syr.contested.papa-primacy is etic, and its "about twenty years in the Acts of Barba'shmin" is accurate (Braun 6330-6333).

R5. syr.force.shapur-persecution, "The Great Massacre falls in c. 344-345" and "traditionally 341". UNSUPPORTED. I searched Sozomen and Braun for the phrase "great massacre", "große", "Gemetzel" and "Mord": none. No vendored passage gives a CE year. 341 stands only in the Bar Hebraeus editors' note citing Assemani (lines 2300-2304: "Saporis 32, Christi 341"). The Acts of Simon date the start of the persecution to "Im Jahre 655 seit der Regierung Alexanders ... dem Jahre 31 der Regierung Königs Schäpür" (Braun 1303-1306), with no CE year. Sozomen II.11 (lines 29050-29053) puts the edict "the following year" after Symeon's death. Minimal true rewording: "In Persia, later tellers say, the king's edict came the year after Simeon died." (FK 6.7, FRE 71.8.) For the manifestation: "Simeon bar Sabbae's martyrdom (its year is not settled)".

R6. syr.gravity.authority-ambiguity, `manifestations[3]`. Same as R4. Minimal rewording: "the long vacancy under persecution, when later tellers say the bishops set no head over themselves: continuity itself fracturing".

R7. syr.gravity.authority-ambiguity, relation to syr.gravity.covenant-life. Not a spoken sentence. Listed for the lead.

R8. syr.gravity.authority-ambiguity, `use_note.years` from 315. Policy. Listed for the lead.

R9. syr.gravity.diatessaron-normative, "Diatessaron" as a manuscript reading. FAIR as voiced. The record voices the word only as what "our own story of Addai" calls the harmony, which matches the authority syr.dw.gospel-harmony. The variant ("Ditornon" in Cureton's manuscript) stands only in the editor's note (Addai 219-221), which is never voiced. Whether to add an etic caution elsewhere is listed for the lead.

R10. syr.gravity.persecution-endurance, "Roman-side Edessa in our years knew rivalry over doctrine, but no long persecution by the state." STRETCH, contradicted in part. Theodoret, which has a world source record, heads IV.15 "Of the persecution which took place at Edessa" (`cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml` lines 13941-13944). It tells that Valens exiled Barses, the bishop of Edessa (13916-13930), sent troops against the gathered people (13946-13956), and had "eighty of them ... arrested, and exiled to Thrace" (14000-14001). Socrates IV.18 tells the same at Edessa (npnf202 lines 13183-13230). That is state persecution at Edessa inside the window, under Valens. Whether it was "long" is not settled by the texts, but the sentence denies what Theodoret calls by name. Minimal true rewording: "Roman-side Edessa did not suffer as Persia did. Later tellers say the emperor Valens sent our bishop away. They say eighty of our clergy were sent away too." (FK 6.1, FRE 68.7.) The matching not_for line ("a claim that Edessene or Roman-side Christians faced sustained state persecution") can stay as a guard.

R11. syr.story.edessa-flood-201, id and years keep 201. The spoken "about the year 201" is fair: the chronicle gives the year 513 of the Greeks (Cowper line 53), and the editor computes 202 (line 368). The id and years are listed for the lead.

R12. syr.story.edessa-flood-201, `narrative_tier_justification` "compiled c. 540s". Not a spoken field. No ruling needed.

R13. syr.story.simeon-martyrdom, `telling` "The year of what followed is disputed, 341 or about 344." UNSUPPORTED as voiced. 341 stands only in the Bar Hebraeus editors' note (lines 2300-2304, citing Assemani). The dispute between the two years is modern scholarship (Kosinski and Burgess are unvendored; a search of cic/texts finds neither name in a relevant file). The Acts' own year 655 of Alexander (Braun 1303) has no source record. Minimal fix: drop the sentence. `absent_detail` and `not_for` ("a claim that the martyrdom's date is settled") already keep the date open. If a year line is wanted: "Tellers do not agree on the year."

R14. syr.term.ewangeliyon-da-mhallete, `senses.translational` "the four 'separated' Gospels displaced it only after this world's window closed". UNSUPPORTED. I found no vendored passage that dates the change. Rabbula's rule and Theodoret's Haereticarum Fabularum are not vendored; Theodoret's notice appears only in editors' notes (the gospel-harmony notes cite EUS 26438-26441 and ANF9 1789-1793). "only after" is a timing limit with nothing behind it. Minimal rewording: "'Was your Bible the same as ours?' The Scriptures largely yes, but the Gospel came to us as one woven story, not four books."

R15. syr.term.ewangeliyon-da-mhallete, `false_friend[1]` "a surviving book (the harmony survives only in fragments and translations)". Record-talk, and "fragments" has no vendored passage. The ANF9 Arabic harmony is vendored and is a translation; I located no fragment in the world's files. Minimal rewording: "a book we hold whole (we have the harmony only in other tongues; an Arabic copy keeps its shape)".

R16. syr.term.ewangeliyon-da-mhallete, `world_word` and whether the term should stay in the world. Policy. Listed for the lead. Tested: plain_meaning's "No writing of ours from our years calls it the Gospel of the Mixed" holds. A search of the 29 text files the world's source records and shelf map name, for mhallete, mehallete, "of the mixed", mixtorum and permixt, gave no hit for the harmony. evidential's "Of our own writings, only our story of Addai names the harmony" also holds: "Diatessar" and "Tatian" appear in Parisot, NPNF13 and Mitchell only in editors' prefaces and notes (Parisot 2253-2295 and 2906; NPNF13 12594-12603 and 13666; Mitchell 2396, 2630, 2634), and Hallock and the Chronicle of Edessa have no hit.

R17. syr.contested.bardaisan-nicene-floor, readability of etic fields. Not a truth question. The changed clauses are correct (ANF8 67910-67913: "Some days since we were calling ... to pay a visit to our brother Shemashgram"; 68333-68338: "Again we questioned him ... O Philip and Baryama"). The readability failure was there at the base. Listed for the lead.

R18. syr.figure.jacob-of-nisibis, the body spelling "Valgash". Not a spoken sentence; the body is a build note. No change is needed to spoken fields. Listed for the lead.

R19. syr.figure.papa-bar-aggai, the removed body that called the title anachronistic. Confirmed: no field of the record now speaks of the Catholicos title. Fair; nothing to fix.

Items the fixers marked "None" on records in this set (syr.demo.authority, syr.demo.unsettled, syr.demo.room-for-doubt, syr.dw.doubt, syr.dw.death-judgment, syr.figure.bardaisan, syr.figure.simeon-bar-sabbae, syr.force.authority-ambiguity-condition, syr.quote.symeon-and-usthazanes): nothing to rule. My own findings on these records are above.

## For the project lead
1. Braun's Persian martyr acts (`cic/texts/persian-martyr-acts_ausgewahlte-akten-persischer-martyrer-bkv22-deu_braun1915.txt`) have no syr source record and no shelf-map row for this world. They carry the vacancy of "about twenty years" (6330-6333), Simon's double tax and his refusal to collect it (1313-1314, 1345-1367), Simon as the first to bear witness in the East (1146-1148), and the year 655 of Alexander (1303). Do you want a source record, voiced as "our martyr stories say"? The answer decides R4, R5, R6, R13 and N6, and the open question in the syr.dw.outsiders-empire notes.
2. The authority record syr.term.catholicos (not in this set) says "In the writings we keep, this title first appears in 410" and "From the synod of 410, the word is in use". The shelf map gives the 410 acts `role: context` ("The synod is the Persian church's, east of the border ... Context", cic/corpus-map/syriac-edessa-nisibis.yaml lines 5636-5650). Every record in this set voices 410 as an event ("a synod set ...", "the same canon tells"), not as our own writings. The catholicos wording may need the same treatment.
3. `use_note.years` from 315 on syr.contested.papa-primacy, syr.gravity.authority-ambiguity and syr.dw.decides: no remaining sentence pins 315 (R2, R8).
4. syr.contested.papa-primacy: may an etic record cite acts from outside the window (the 424 synod) if it names them as such (R1)?
5. syr.dw.apostolic and "legend": the fixer followed the authority and dropped emic "legend". If emic self-labeling is a deliberate project choice, text, positions[0] and not_for[1] could go back.
6. syr.story.edessa-flood-201: the id and years keep 201, while the edition's note computes 202 (R11).
7. syr.term.ewangeliyon-da-mhallete: should the term record stay in the world, now that its spoken fields say no writing of ours from our years uses the name (R16)?
8. syr.gravity.authority-ambiguity: should the association with syr.gravity.covenant-life stay (R7)?
9. syr.gravity.diatessaron-normative: do you want an etic caution elsewhere that "Diatessaron" in the Doctrine of Addai is a manuscript reading (R9)?
10. syr.contested.bardaisan-nicene-floor: its etic fields failed readability at the base (R17).
11. syr.figure.jacob-of-nisibis: align the body spelling "Valgash" to "Valgesh" (R18)? Any edit cuts the body.

## What was searched
- Diffs: `git diff 64292916 a6d875b8 --` for each of the 17 changed records; `git diff a6d875b8 -- records/syr` (empty); a diff grep for confidence keys (none raised or changed in this set).
- Records read whole: all 23 records in the set, plus the authority records syr.term.catholicos, syr.dw.authority-lived, syr.dw.unsettled, syr.dw.outsiders-empire, syr.dw.gospel-harmony, and syr.term.qyama's not_for line.
- Notes read: the fixers' notes for all 23 records; the revision notes for syr.term.catholicos, syr.dw.authority-lived, syr.dw.unsettled, syr.dw.gospel-harmony, syr.dw.outsiders-empire and syr.dw.adam-grace (held claims, false limits, sibling lists); `_not_settled_by_fixers.txt` (matches the copy at /home/claude/work/p2/NOT_SETTLED.txt).
- Source passages opened (line ranges): Bar Hebraeus III 1664-1682, 1840-1886, 1960-1975, 2052-2066, 2290-2310, 2478-2600; Synodicon (Chabot) 18945-18962, 19015-19038, with Canon XII, Canon XXI and the 410 preamble loci checked against the authority notes; Parisot XIV.25 36235-36292 and preface 2253-2295, 2900-2910; NPNF13 14945-14962, 15141-15196, 27975-28000, 28528-28567, plus the Diatessaron/Tatian hits; Mitchell 403, 660-664, 903-917, 1045 and the "serpent" hits; Sozomen 28880-29035, 29048-29072, 29097-29106, 29138-29147, 29180-29200; Socrates IV.17-18 13170-13230; Theodoret IV.14-15 13916-14010; Addai lines 65, 75, 91; Chronicle of Edessa (Cowper) 50-60, 365-370; Eusebius HE IV.29 26420-26481; ANF9 2195-2211; ANF8 67888-67930, 68300-68340; Braun 1138-1160, 1290-1316, 1345-1368, 1636-1648, 6100-6110, 6322-6340.
- Searches: the world's file list (source record editions plus the shelf map's source_file entries, 29 text files) for the harmony's Syriac name; Aphrahat (Parisot, Hallock, NPNF13), Mitchell, Odes, Chronicle of Edessa and ANF8 for Diatessar and Tatian; Braun for vacancy terms and the double tax; Sozomen and Braun for "great massacre" terms; Sozomen and Bar Hebraeus for 341 and 344; cic/texts for Kosinski and Burgess; Theodoret for Edessa; the changed records for removed-claim terms (Aqib, c. 315, legend, Acts of Mari, anachronism, kin, all our years, quotes it, comments, settled order, one head, channel, path, precedence) and for record-talk.
- Gates run: `python -m engine.m10.cli records syr` (PASS); `python -m engine.m10.cli regate syr --base origin/main` (PASS). Readability of every proposed rewording was checked with `engine.m1.gates.grade_text`. All are at grade 10 or below with FRE 60 or above, except where a figure is given in the text above. `engine.m9.cli` was not run.
- Not checked: the Syriac script of Parisot and the Patrologia Syriaca for the harmony's name, since I searched Latin script only; and whether Ephrem's Nisibene Hymns name Nicaea anywhere outside the loci read.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 421dbfb5); each record's notes file in `records_stretch_fix_2026-12-20/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items under "For the project lead" were left as they are and are carried in the world's Open Gaps entry. The fix round went to a round 2 recheck. Finding N6 was declined and N8 left for the project lead: the details N6 would restore rest only on Braun's martyr acts, which are vendored but have no source record in this world.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
