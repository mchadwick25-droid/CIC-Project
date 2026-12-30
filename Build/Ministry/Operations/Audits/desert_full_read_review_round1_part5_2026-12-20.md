# Desert full-read fix pass: independent review, round 1, part 5

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`. Read-only review. Set: six changed records (all `force`, all `register: etic`); the unchanged list was empty.

VERDICT: REVISE (2 blocking, 3 non-blocking; 0 dates to restore; 1 ruling; 0 unchanged records read, list empty)

| Record | Sentences changed (spoken fields) | Result |
|---|---|---|
| desert.force.authority-tension-ongoing | description 2 passages (8 new sentences); manifestations 2 | REVISE (finding 1) |
| desert.force.authority-tension-vulnerability | description 2; manifestations 1 | PASS WITH NON-BLOCKING (finding 5) |
| desert.force.centralization-trend | description 2 rewritten into 8 sentences; manifestations 1 removed | PASS WITH NON-BLOCKING (findings 3, 5) |
| desert.force.economic-embeddedness-ongoing | description 3; manifestations 3 | REVISE (finding 2; also finding 5) |
| desert.force.evagrian-intensification | description 4 (one added); manifestations 2 | PASS WITH NON-BLOCKING (finding 4) |
| desert.force.formation-at-scale | description 3 passages; manifestations 2 | PASS |

Checked in every record: bodies are now empty (count of non-blank body lines: 0 in all six); no confidence field changed (the diffs touch no `confidence` line); none of the six records has a `use_note`, and none had one at the base, so the `use_note` checks do not apply; no quote record is in the set; every added `sources` entry names a source record whose `kind` is `vendored` (jerome-letter-22, cassian-institutes, sozomen, socrates, palladius-lausiac-history, bell-jews-christians-egypt, athanasius-vita-antonii, jerome-de-viris, apophthegmata-patrum); no unvendored-kind entry was added or removed.

## Findings

### 1. BLOCKING. desert.force.authority-tension-ongoing, `description` (second paragraph) and `manifestations[1]`

Words: "Even Pachomius, who founded the office-based model, is remembered in the language of elder authority. His rule is given as the command of the holy Abba Pachomius. It bids a brother not reach for food before the one who is older. Later tellers say the houses held the rulers of the mother house as their fathers. Cassian says the thousands at Tabenna obeyed one Elder." The manifestation repeats the last two under the lead "Pachomius himself remembered in father-elder terms".

Passages: Sozomen III.14 (`cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 31755-31763): "in process of time increased so vastly, that they reached to the number of seven thousand men ... They regarded the community established in the island of Tabenna as their mother, and the rulers of it as their fathers and their princes." Cassian, Institutes IV.1 (`cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`, lines 18541-18545), of the monastery in the Thebaid in his own day: "more than five thousand brethren under the rule of one Abbot; and the obedience with which the whole number of monks is at all times subject to one Elder".

Why: each sentence is true, but neither passage is about Pachomius. Sozomen speaks of the rulers of the mother house as the federation grew; Cassian speaks of the abbot of his own time, long after Pachomius. Set directly under "Even Pachomius ... is remembered", and in the manifestation under "Pachomius himself", a hearer will take Pachomius to be the "one Elder" whom the thousands obeyed. That misattaches the evidence. (The first two new sentences, from the Ethiopic rules, Part II, lines 188 and 194, "An ordinance and command of the holy Abba Pachomius" and "no one shall put down his hands on the table before him who is older", are about Pachomius and stand.)

Minimal fix (description): "His rule is given as the command of the holy Abba Pachomius. It bids a brother not reach for food before the one who is older. Those who led his houses after him were spoken of the same way. Later tellers say the houses held the rulers of the mother house as their fathers. Cassian says the thousands at Tabenna obeyed one Elder." Manifestation: "Pachomius himself remembered in father-elder terms even within the Rule's own formal structure. His rule is the command of the holy Abba Pachomius. Those who led his houses after him were held the same way: later tellers say the rulers of the mother house were held as fathers, and Cassian says the thousands at Tabenna obey one Elder."

### 2. BLOCKING. desert.force.economic-embeddedness-ongoing, `description`, new sentence (and `manifestations[2]`)

Words: "But they tell it only in passing, as the setting of some other lesson." Manifestation: "the sayings' own passing notices of brothers selling handiwork in the city and reaping for hire".

Passages (`cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt`): line 708, Chapter VIII, saying 320: "whilst other monks would give a pledge for the palm leaves when they wished to buy, he would never give any pledge whatsoever, but whensoever he required leaves he would send the price of them"; the old man makes his disciple return leaves taken on another man's deposit. Line 1944, Chapter XIV, saying 280: the men of the Thebaid say "We work day by day with our hands, and we sell [what we make], and buy food for ourselves in the market"; the elder answers "My market is my cell". Line 1476, Chapter XIV, saying 51: the old man says God must protect the sieve-maker "because he hath to sell them in the villages".

Why: in these sayings buying and selling are the matter of the lesson, not only its setting. "Only" is a limit the sayings contradict, the worst class. The fixer's own sayings 416 and 422 (lines 902, 914) do fit "in passing", so the fix is to soften, not to remove.

Minimal fix: "But they mostly tell it in passing, as the setting of some other lesson. A few sayings turn on buying and selling itself." Manifestation: "the sayings' own notices of brothers selling handiwork in the city and reaping for hire, mostly in passing, set inside a literary voice that stresses withdrawal". Add saying 320 (line 708) or saying 280 (line 1944) to the `apophthegmata-patrum` locus.

### 3. NON-BLOCKING. desert.force.centralization-trend, `description`

Words: "Later tellers say that Theophilus, bishop of Alexandria, condemned Origen's books when monks pressed him. They say he then had synods of bishops condemn the books as well."

Passage: Socrates VI.7 (`npnf202_...xml`, lines 17600-17614): the monks say "anathematize Origen's book"; Theophilus answers "I will readily do what you require ... I myself also disapprove of Origen's works", and so "succeeded in appeasing and sending away the monks at that time". The condemnation itself comes in VI.10 (lines 17893-17898): "he caused a like sentence of condemnation to be pronounced on the writings of Origen".

Why: at the moment the monks pressed him, Socrates has him promise and disapprove, not condemn; the formal condemnation is the synod. "As well" then counts one condemnation twice. Nothing false in substance.

Minimal fix: "Later tellers say that Theophilus, bishop of Alexandria, promised to condemn Origen's books when monks pressed him. They say he then had synods of bishops condemn the books."

### 4. NON-BLOCKING. desert.force.evagrian-intensification, `sources[0].locus`

Words: "ch. 1, the Kingdom of Heaven as apatheia with true knowledge".

Passage: `cic/texts/evagrius_praktikos_dysinger.txt`, lines 170-174: "[1] Christianity is the teaching of our Savior Christ consisting of asctical practice, the [contemplation of] nature, and theology." "[2] The Kingdom of Heaven is apatheia (dispassion) of the soul together with true knowledge of beings".

Why: the Kingdom of Heaven line is chapter 2, not 1. A locus, not spoken; the line range is right.

Minimal fix: "ch. 1, Christianity as ascetical practice, nature and theology; ch. 2, the Kingdom of Heaven as apatheia with true knowledge".

All spoken changes in this record were checked and stand: Sozomen VI.30, line 39667 ("He had philosophized and studied the Sacred Scriptures under Gregory"); Palladius XXXVIII, line 457 ("skilled in argument against all heresies") and line 459 ("fourteen years in the place they call Cellia"); Socrates VI.7, lines 17664-17681 ("the greater part of whom were quite illiterate"; "Such as had a cultivated mind ... still adhere to Dioscorus and Origen"); Palladius XI, line 251 (Ammonius had by heart passages of "Origen, Didymus, Pierius and Stephen", and Evagrius "gave testimony"); Praktikos prologue 8-9 and ch. 6, lines 158-188; Budge saying 108, line 274 ("after the manner of Saint Anthony"). Dropping "only" in "In that setting only" and "this world's only systematic account" agrees with Cassian, Conference V (division at line 30091, "Conference of Abbot Serapion. On the Eight Principal Faults") and Institutes V.1 (lines 20076-20093).

### 5. NON-BLOCKING. Consistency: `divergence_note` left pointing at removed content (three records)

- desert.force.authority-tension-vulnerability: "this record's own conjunctural synthesis (below) is offered as reasoned interpretation". The body that held that synthesis was removed (the notes keep it verbatim); nothing is "below" now.
- desert.force.centralization-trend: "The specific claim that this trend directly produces the more centrally governed federation model associated with Shenoute's White Monastery is Inferential/Thin". The Shenoute manifestation was held; the record no longer makes the claim the note grades.
- desert.force.economic-embeddedness-ongoing: "Documented for Kellia's material infrastructure specifically ... its editors' own 'intermediary' organizational reading". The Kellia and Nepheros manifestations were replaced; the `nepheros-archive` and `kellia-excavations` source entries still carry the old loci ("the excavated commercial center corroborating ongoing trade activity").

Why: not spoken fields, and the fixers flagged two of the three, but each record now grades or points at content it no longer has. Minimal fix: in each note, drop or reword the clause about the removed content (for example "This record offers its reading as reasoned interpretation, not settled fact."). Removal of the two unvendored source entries in the economic record is a source-kind matter for the project lead; leave them until he rules.

## Checks that passed (changed and removed sentences)

- authority-tension-ongoing: "The Pachomian rule speaks of superiors and of a prior. A brother may do little without the prior's knowledge." Ethiopic rules Part II, `cic/texts/pachomius_rules-ethiopic_schodde1885.txt`, line 196 ("except what is given to him by his superiors") and lines 200-204 ("without the knowledge of the prior", many times). "Writers on the Egyptian houses also name deans set over ten men, and a steward." Jerome, Letter XXII.35, `npnf206_jerome-principal-works.xml`, lines 6660-6667 ("each tenth man has authority over nine others"; "except the deans") and 6700-6702 ("brought to the steward"); Cassian, Institutes IV.6-7, line 18679 ("consigned to the care of the steward") and line 18730 ("another Elder, who is placed over ten of the juniors"). Jerome's "first principle of union is to obey superiors" (lines 6660-6661) matches "first bond". Held "housemaster": I searched every vendored file for "housemaster"; it occurs only in four unrelated mission-review volumes. Removal warranted.
- authority-tension-vulnerability: "We do not tell of it as a coming crisis ... We tell only of the two ways living on side by side, unresolved." Limit wording now follows the 2026-12-16 ruling. Palladius VII (line 225, "allowed to live alone, or with another, or with a number of others") and XXXII (line 405, "amounting to 7000 men") support coexistence late in the span. I found no vendored passage that frames elder against office authority as a coming break. Held "what it left this world unable to do": warranted; no passage says it.
- centralization-trend: the false limit "Not directly attested within this world's own closing boundary" was rightly narrowed; Socrates VI.7 and VI.10 (lines 17563-17690, 17853-17900) tell the episcopal and synodal condemnations inside the window. Held Shenoute manifestation: Shenoute appears in vendored files only in editors' introductions, which I did not re-search beyond the fixer's lines; the removed wording ("centrally governed, civically assertive") is in neither. Warranted.
- economic-embeddedness-ongoing: Palladius VII, line 225 ("seven bakeries"; "doctors and confectioners. And they use wine and wine is on sale."; "All these men work with their hands at linen-manufacture, so that all are self-supporting"). Palladius XXXII.8-9, line 405 ("to sell their produce and buy necessaries"; "with their surplus output they provide for the needs both of the women's convents and the prisons"). Bell, `cic/texts/bell_jews-christians-egypt-meletian-papyri_1924.txt`, lines 4745-4746 ("when buying loaves for our sustenance I bought at 14 talents the artaba of wheat") and 5803-5806 ("his creditors have carried off his children into slavery"), line 5810 ("Whatsoever you can collect in money pay it over"). Dropping "least confidently" (ranking) and "total" was right. Held Kellia excavations and the Nepheros "intermediary" reading: no vendored text; warranted.
- formation-at-scale: Life of Antony 14, `npnf204_athanasius-select-works-letters.xml`, lines 31598-31602 ("for nearly twenty years he continued training himself in solitude ... when many were eager and wishful to imitate his discipline"). Gennadius VII, `npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 42255-42258 ("founder of the Egyptian monasteries, wrote an Order of discipline ... which he received by angelic dictation"); the editor's "Born about 292, died 348" is not voiced. Palladius XXXII.1 quote "collect all the young monks and dwell with them" matches line 399 exactly; XXXII.7, line 403 ("even the little ones keep the rule ... the perfect have no need of legislation"). Budge saying 109, line 276 ("lived together in the same religious house ... they possessed nothing whatsoever except the fear of God"). Sozomen III.14, lines 31760-31761 ("one and the same rule of life, and possessed everything in common"). Held "the first" cenobitic monastery, "his brother John", "joined immediately": I searched the vendored Palladius (Clarke and Budge volume 1), Sozomen, Cassian and Gennadius; only Schodde's introduction (line 142, "the first monastery proper") says "first", and that is the editor's. Saying 109 names Abba John without kinship. Warranted.
- Consistency inside the set: formation-at-scale and authority-tension-ongoing now tell the offices the same way (prior and superiors from the Ethiopic rules; deans and steward only for Egyptian houses generally, from Jerome and Cassian). The evagrian record does not make Evagrius the sole author of the eight thoughts, and neither it nor any record in the set touches the martyrdom link, the Budge arrangement, discretion, the Pachomian numbers, Palladius's women, or Origen's condemnation against the passages. Centralization-trend tells Origen's condemnation as by bishops Theophilus called together (Socrates VI.7, VI.10), as the world's shared handling requires.

## Dates to restore

None. No AD year or span was removed or changed in the six diffs. "c. 430", "(451)" (centralization-trend), "399-400" (its divergence_note) and "c. 385" (evagrian locus) all stand.

## Rulings on the fixers' unsettled items

Most "Not settled" items are policy (source-record kind, new source records, dates) and go to the project lead below. One concerns a spoken sentence:

- desert.force.centralization-trend, "Bishops and their councils claimed more say over what monks held and how they lived." FAIR. Within the window it stands on Socrates VI.7 (Theophilus forcing Dioscorus into a bishopric "by the exercise of his authority as bishop", lines 17625-17632) and VI.10 (two synods forbidding Origen's works). Its extension past c. 430 toward Chalcedon rests on standard history, not on a vendored text with a source record here; it is kept under the dates rule and stated as a trend in an etic record. No rewording needed.

## Second read of unchanged records

The unchanged list (`desert_R5_unchanged.txt`) is empty. No unchanged record was assigned, so none was read.

## For the project lead

- Source-record kind: `rousseau-pachomius` (`kind: unvendored`) stays in authority-tension-ongoing and formation-at-scale with loci that still name "housemaster, steward" and Doc_02, which the spoken fields no longer use. `nepheros-archive`, `kellia-excavations` and `goehring-ascetics` (all unvendored) stay in economic-embeddedness-ongoing; the spoken claims that leaned on the first two now rest on vendored Palladius and Bell.
- Possible new source records: Jerome's Latin Regula Pachomii (`cic/texts/jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt`, vendored, no source record in this world) and the canons of Chalcedon (`cic/texts/npnf214_seven-ecumenical-councils.xml`, vendored, no source record here).
- The removed body of authority-tension-vulnerability held the record's own synthesis on internal and external causes of the world's close. It is kept verbatim in the notes, not in any field.
- Dates: "c. 430" and "Chalcedon (451)" in centralization-trend, and "c. 385" in the evagrian locus, rest on standard chronology; kept pending your ruling.

## For the build thread: same fault elsewhere

- desert.figure.pachomius, `floruit` (line 36): "founded the first cenobitic community at Tabennesi ... joined immediately by his brother John and then by further companions". formation-at-scale held "the first" and "his brother John" for want of a vendored passage. The two records now tell the founding two ways.
- desert.gravity.authority-tension, `sources` locus (line 30): "the Latin Rule tradition's office-content (housemaster, steward)". A locus, not spoken, but it names the office the set's force records held.

## What was searched

- Read in full: the brief, the world file, both assignment lists, all six diffs, all six records in the working tree, all six notes files.
- Opened and read at the cited lines: Ethiopic rules (lines 140-206); Palladius, Clarke (VII 223-227, XI 247-251, XXXII 397-405, XXXVIII 453-459); Budge Paradise vol. 2 (lines 274-276, 540-548, 902, 914, chapter heads); Praktikos (155-196); Socrates IV.23 (13527-13548), VI.7 (17563-17690), VI.10 (17853-17900); Sozomen III.14 (31677-31686, 31700-31712, 31755-31765), VI.30 (39660-39669); Cassian Institutes IV.1, IV.6-7 (18516-18545, 18671-18731), V.1 (20076-20093), Conference V heading (30091); Jerome Letter XXII.35 (6659-6702); Life of Antony 14 (31598-31606); Gennadius VII (42250-42259); Bell, P. Lond. 1914 and 1915 (4735-4760, 5795-5822).
- Searched every file in `cic/texts/`: "housemaster" (only four unrelated mission volumes); Pachomius near "brother" or "John" (only saying 109 and Budge's own vol. 1 introduction, no kinship); "first monastery", "first cenobitic", "first and great monastery" (only Palladius line 405 and Schodde's introduction).
- Searched the Budge sayings for sell, sold, price, wages, hire, market, merchant (gave sayings 320, 280 and 51 against the "only in passing" limit).
- Searched `records/desert/` for "housemaster", "first cenobitic", "his brother John", "only systematic", "Kellia's excavated", "silent on economic", "near-total silence", "trained in Greek philosophy".
- Checked the `kind` and `edition` of every source record cited in the six records.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
