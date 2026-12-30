# Desert full-read fix pass: independent review, round 1, part 4 (term records)

Reviewer: independent Opus review, round 1

Repo: /home/claude/cic-project, branch claude/records-full-read-desert, HEAD e9c840b9db7b0e82f2606178d34493146cde403d, base d958f510fb016d07c64d430021f55b8be1db1347. Read only. Vendored texts are under cic/texts/.

VERDICT: REVISE. 5 blocking findings, 6 non-blocking findings, 0 dates to restore.

## Records reviewed

| Record | Sentences changed (spoken fields) | Result |
|---|---|---|
| desert.term.kellion | 3 senses (informational, evidential, translational) | REVISE (finding 3); non-blocking 7 |
| desert.term.koinonia | plain_meaning, 4 senses, means, not_for line 2 | REVISE (findings 1, 2) |
| desert.term.logismoi | 2 senses | REVISE (finding 5, unchanged sentence) |
| desert.term.nepsis | 3 senses | PASS WITH NON-BLOCKING (finding 6) |
| desert.term.penthos | 3 senses | REVISE (finding 5, unchanged sentence); non-blocking 10 |
| desert.term.puritas-cordis | plain_meaning, 3 senses, means, not_for line 1 | PASS WITH NON-BLOCKING (finding 10) |
| desert.term.synaxis | 4 senses, not_for lines 2-3 | REVISE (finding 4); non-blocking 8, 9 |
| desert.term.theoria | 2 senses, not_for line 2 | PASS WITH NON-BLOCKING (finding 11) |
| desert.term.xeniteia | 3 senses, not_for line 2 | REVISE (finding 5, unchanged sentence) |

Front matter in all nine: no confidence mark raised (the diff touches no `confidence` field); `use_note.status` is `provisional`; the body is empty; `use_note.means` is one sentence; `not_for` has two to three lines; no new source entry cites a source record of `kind: unvendored` (the added Sozomen, Socrates and apophthegmata entries are all `kind: vendored`). No record-talk word was found in a changed emic spoken sentence, with the exception noted under finding 3.

## Findings

### 1. BLOCKING. desert.term.koinonia, senses.informational
Words: "By his death in 346 it held nine men's houses and two women's houses."
Passage: no vendored text gives a house count. Palladius gives a head count only: cic/texts/palladius_lausiac-history_clarke1918.txt, line 404: "Now there are a number of these monasteries which have observed this rule, amounting to 7000 men. But the first and great monastery is that where Pachomius himself dwelt, which itself also is the parent of the other monasteries; it has 1300 members." The Ethiopic rules, cic/texts/pachomius_rules-ethiopic_schodde1885.txt, line 182: "they amount to five thousand men". The count rests only on desert.source.rousseau-pachomius (kind unvendored).
Why: the fixer kept it as "Not settled", but the same claim was held as unsupported in desert.figure.pachomius, desert.gravity.koinonia and desert.story.pachomius-founding in this same pass (their notes, "nine houses of men and two of women ... Searched every vendored file"). The world now tells one count in one record and withholds it in three. This is an unsupported specific, and an inconsistency.
Minimal fix (keeps the year, which the dates rule leaves alone; follows desert.gravity.koinonia's new wording): "By his death in 346 it had many houses, and the first was the parent of the others. In Palladius's day some seven thousand men kept its rule, and women kept it too."

### 2. BLOCKING. desert.term.koinonia, senses.personal
Words: "No brother kept anything, even a needle, without his teacher knowing."
Passage cited by the fixer, line 222, is a penalty: "And if there is any one who accumulates a possession, even to a needle, without his teacher knowing it, then let his penance be fifty days". The same vendored rules, line 230, say some brothers did just that: "the association of dogs which thou hast seen are those monks who, while they abide in the association, accumulate possessions for themselves, be they great or small, be they strings for musical instruments or shoemakers' awl or a needle without the permission of their teachers."
Why: the rewrite turned a rule into a fact about every brother. It is a new universal, and the source it rests on contradicts it.
Minimal fix: "A brother was to keep nothing, not even a needle, without his teacher knowing."

### 3. BLOCKING. desert.term.kellion, senses.evidential
Words: "Later diggers there found more than 1,500 buildings, from single cells to hermitages of many rooms with their own prayer rooms, and service buildings shared among them. No building can be tied to a named monk."
Passage: none vendored. The only support is desert.source.kellia-excavations (kind unvendored; its `edition` reads "No vendored file"). Searched the fifteen vendored files the desert source records name for "1,500", "excavat", "oratory" and Cellia with buildings; no hit.
Why: the fixer kept the claim under the waiver and asked the lead whether a claim, not only an entry, may stand on it. Four other fixers in this pass treated the same source as unable to carry a spoken claim and removed or rewrote it: desert.gravity.economic-embeddedness, desert.gravity.manual-labor, desert.force.economic-embeddedness-ongoing (the "excavated commercial center"), desert.gravity.withdrawal (the "excavated settlement pattern"). desert.story.kellia-day held "each with its own attached place of prayer" for want of a vendored passage, yet this record voices "hermitages ... with their own prayer rooms" on the same unvendored base. kellion is now the only desert record whose spoken words rest on the excavations. The second sentence ("No building can be tied to a named monk") is also the voice speaking of its evidence as an archivist would. Until the lead rules, this is an unsupported claim.
Minimal fix: remove both sentences. If the lead rules that the waiver covers claims, keep them and put the prayer-room wording in line with desert.story.kellia-day.

### 4. BLOCKING. desert.term.synaxis, senses.evidential
Words: "One saying also tells of brothers in the desert who sang twelve Psalms at evening and again in the night."
Passage: cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, line 1392 (Rule of Life, saying 14): "Certain brethren from the great monastery went forth and departed to the desert, and they came to one of the monks ... Now when the evening was come they sang twelve Psalms, and they did the same thing during the night, but the old man left them to rest, and he departed that he might sing and pray by himself."
Why: the singers were visitors from the great monastery, not desert monks, and the desert monk did not join them. Placed right after Cassian's claim for all Egypt, the sentence reads as a desert witness to Cassian's twelve Psalms. That is misleading.
Minimal fix: "One saying also tells of brothers from the great monastery who visited a monk in the desert. They sang twelve Psalms at evening and again in the night."

### 5. BLOCKING (by this round's gate rule). The word "modern" in emic spoken fields
- desert.term.logismoi, senses.translational: "A modern reader may hold any view about where such thoughts come from." Fix: "A reader today may hold any view about where such thoughts come from."
- desert.term.penthos, senses.translational: "The nearest modern frame is regret kept on purpose." Fix: "The nearest frame today is regret kept on purpose."
- desert.term.xeniteia, senses.translational: "The nearest modern experience is leaving your country with no ticket home". Fix: "The nearest experience today is leaving your country with no ticket home".
Why: all three records are `register: emic`. The brief rules the word "modern" in an emic spoken field a gate failure. The fixers did not change these sentences and listed them as not settled (logismoi, penthos, xeniteia notes). The puritas-cordis fixer made the same change in this pass ("For a modern hearer" became "For a hearer today"), so the set is now inconsistent. The sentences are otherwise true.

### 6. NON-BLOCKING. desert.term.nepsis, senses.evidential
Words: "whether a thought comes is not up to us, but whether it lingers is."
Passage: cic/texts/evagrius_praktikos_dysinger.txt, ch. 6, line 197: "Whether these thoughts are able to disturb the soul or not is not up to us; but whether they linger or not, and whether they arouse passions or not; that is up to us."
Why: Evagrius speaks of a thought disturbing the soul, not of its coming. The record's own Praktikos locus says "disturb". Close, but not his point.
Fix: "whether a thought troubles the soul is not up to us, but whether it lingers is."

### 7. NON-BLOCKING. desert.term.kellion, senses.translational
Words: "The elders urged a brother not to leave his cell in a time of temptation."
Passage: Budge, ch. VIII, saying 377, line 822: "If temptation cometh upon thee in the place where thou dwellest, forsake not the place in the time of temptation".
Why: the saying speaks of "the place where thou dwellest", not the cell as such. Fair, but a closer wording is free.
Fix: "The elders urged a brother not to leave the place where he dwelt in a time of temptation."

### 8. NON-BLOCKING. desert.term.synaxis, senses.personal
Words: "Apart from it, the brothers of Kellia seldom spoke together."
Passage: cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, Sozomen VI.31, lines 39710-39716: "They assemble together on the first and last days of each week; and if any monk happen to be absent ... each one in turn ... bearing whatever each has suitable for disease. Except for such a cause, they seldom converse together, unless, indeed, there be one among them capable of communicating further knowledge concerning God".
Why: Sozomen's exceptions are nursing the sick and hearing one who can teach of God, not the gathering. The sense holds, but the link is the record's.
Fix: "Otherwise, Sozomen says, they seldom spoke together, except to nurse the sick or to hear one who could teach of God."

### 9. NON-BLOCKING. desert.term.synaxis, senses.evidential
Words: "He uses the word synaxis for those offices too."
Passage: npnf211, Institutes II.10, lines 17392-17396: "When, then, they meet together to celebrate the aforementioned rites, which they term synaxes". Institutes III.2, lines 17808-17812: "except Vespers and Nocturns, there are no public services among them in the day except on Saturday and Sunday".
Why: Cassian says the Egyptians themselves called these meetings synaxes. That is stronger than his own use, and worth saying. Note also that in Cassian the synaxes include daily Vespers and Nocturns, while the record's informational sense calls the synaxis "the one fixed common point of the week". The record stays consistent only because it limits that sense to the semi-solitary settlements and the not_for keeps Cassian from Nitria, Kellia and Scetis by name. Keep that limit if the sentence is reworded.
Fix: "He says the Egyptians called those meetings synaxes."

### 10. NON-BLOCKING. desert.term.penthos (informational and evidential) and desert.term.puritas-cordis (evidential)
Words: "Cassian says compunction springs from the fear of the Lord"; "Cassian sets compunction on the climb"; "His Institutes climb from the fear of the Lord".
Passage: npnf211, Institutes IV.32, lines 19708-19716 ("an exhortation which he gave in our presence to a brother whom he admitted"), and IV.43, lines 20051-20073, the recapitulation addressed to that novice ("may be more easily stamped on your heart").
Why: the ladder closes Abbot Pinufius's charge as Cassian gives it. The quote record desert.quote.ladder-from-compunction names Cassian as speaker ("summarising what he was taught in Egypt") and its locus names Pinufius, so the records agree with it. Nothing is false; naming the elder would be truer to how Cassian tells it.
Fix (optional): "Cassian gives Abbot Pinufius's word that compunction springs from the fear of the Lord."

### 11. NON-BLOCKING. desert.term.theoria, senses.evidential
Words: "The later teller Socrates gives words from his book The Gnostic, on prudence that looks on the holy powers."
Passage: npnf202, Socrates IV.23, lines 13633-13636: "We have learned from Gregory the Just, that there are four virtues ... That it is the province of prudence to contemplate the sacred and intelligent powers".
Why: true as worded, but Evagrius gives it as what he learned from Gregory the Just.
Fix (optional): "The later teller Socrates gives words from his book The Gnostic, where he says he learned from Gregory the Just that prudence looks on the holy powers."

## Dates to restore

None. No AD year or span was removed or changed in any of the nine diffs. "By his death in 346" (koinonia), "in the 420s" and "decades later" (puritas-cordis), and every `use_note.years` stand as before.

## Rulings on the fixers' unsettled items

- kellion, the excavation sentence in senses.evidential: UNSUPPORTED by any vendored text (rests only on desert.source.kellia-excavations). See finding 3. Whether the waiver can carry a claim is under "For the project lead".
- kellion, `confidence.divergence_note` "corroboration": not a spoken field; no ruling.
- koinonia, the record's premise that "Koinonia" was the federation's name: no vendored text uses the word (searched the fifteen world files for "koinonia"; 0 hits). The narrowing from "own name" to "the name" is right. The naming itself rests on the unvendored Lives; this is a policy matter and goes to the lead. desert.gravity.koinonia uses "Koinonia here names", which is consistent.
- koinonia, "nine men's houses and two women's houses": UNSUPPORTED. See finding 1. The year 346 stays under the dates rule.
- logismoi, "A modern reader": gate failure by this round's rule, otherwise true. See finding 5.
- nepsis, "The later Byzantine teaching on watchfulness, with all its methods, is not ours.": FAIR as a horizon guard. It names no modern person or year, and no vendored text contradicts it.
- penthos, "The nearest modern frame": gate failure by this round's rule, otherwise fair. See finding 5.
- puritas-cordis, "in the 420s" and "decades later": dates rule; left as they are.
- synaxis, Cassian III.9's vigil "throughout the whole of the East" as covering Kellia: FAIR. Cassian III.9 (lines 18348-18366) sets the Sabbath vigil across the East; Budge saying 105 (line 268) has Arsenius pray through "the night of the Sabbath which would end in the dawn of Sunday"; Palladius ch. XVI (line 275) presumes an agape with offerings "when Saturday dawns". No passage names Kellia's church for the vigil, and the record does not claim one.
- theoria, the Praktikos locus note on the Chapters on Prayer: an unspoken field; no ruling.
- xeniteia, "The nearest modern experience": gate failure by this round's rule, otherwise fair. See finding 5.

## Held claims checked (over-removal)

- koinonia, "The New Testament word for fellowship, taken by Pachomius": no world file uses "koinonia" (search above). Removal warranted.
- koinonia, "housemaster, steward": replaced with the offices the vendored texts name (Palladius XXXII, line 401, "the Superior ... the second"; Ethiopic line 200, "the prior"). Warranted.
- nepsis, "Peter's call to be sober and watch": the world files cite 1 Pet. 5:8 only in Athanasius's anti-Arian writings and Festal Letter context (npnf204 lines 38148, 40079, 71105, all on the adversary going about like a lion), not on watchfulness of thoughts, plus npnf203, npnf206 and anf04 in other works. None is a desert witness to nepsis. Warranted.
- puritas-cordis, the apatheia substitution: npnf211 has no "apathe" or "passionless" (0 hits). Warranted.
- synaxis, "semi-solitary majority": no vendored count compares the two ways of life. Warranted.
- xeniteia, "the relations that make a person recognizable to themselves" and "quieter in the settled Pachomian frame": no passage. The narrowed limit ("The Pachomian rule, as our tellers give it, does not speak of it") holds: searched Palladius XXXII, Sozomen III.14 (lines 31640-31800) and the Ethiopic rules for kinsfolk, relatives, parents, exile, country and family; only "a stranger from another cloister" appears, which is hospitality, not exile.
- theoria, "the wider movement prayed the Psalter without this ladder" and "nothing like this ladder at all": contradicted by Cassian, Conference XIV.1-2 (lines 38660-38685, Nesteros: "theoretical cannot possibly be gained without practical") and III.6 (Paphnutius's third renunciation, "the contemplation of heavenly things"). Removal right.
- logismoi, "Evagrius's own systematization within one strand" and "one-author elaboration": contradicted by Cassian, Conference V.2 (lines 30125-30134). Removal right. The new limit "Our other sayings do not count the thoughts by this list" holds: Budge vols. I and II, Clarke's Palladius and Mason's Macarius have no eight-fold list (searched "eight" with thoughts, passions, vices, sins, devils, spirits, faults).
- penthos and xeniteia, "filtered through later, anonymous compilers": removed as an editor's view. The not_for guard in penthos ("Presenting sayings about it as unmediated") still keeps the point. Not an over-removal.

## Consistency

- The eight thoughts: logismoi now gives the eight as Evagrius's and as Abbot Serapion's in Cassian, and keeps the guard that the sayings do not use the list. That matches the brief's settled reading.
- Budge's collection arranged by subject: logismoi, nepsis and penthos each say "Our sayings teach it in their chapter on ...", which fits.
- Evagrius at Kellia: nepsis ("who lived at Kellia") and theoria ("taught it at Kellia") agree with Palladius ch. XXXVIII, line 459 ("he lived fourteen years in the place they call Cellia").
- The Pachomian house count (finding 1) and the excavations (finding 3) are the two places where this set tells a matter differently from the fixers' treatment elsewhere.
- "modern" in translational senses (finding 5): puritas-cordis removed it; logismoi, penthos and xeniteia kept it.

## Second read of unchanged records

The unchanged-records list for this part (desert_R4_unchanged.txt) is empty. No second read was possible.

## For the project lead

- Whether desert.source.kellia-excavations, under the waiver, may carry a spoken claim and not only a source entry (kellion; see finding 3). If yes, desert.story.kellia-day's held "attached place of prayer" should be looked at again, so the two agree.
- Whether "Koinonia" may stand as the name of the Pachomian body when no vendored text uses the word. It rests on the unvendored Lives (Veilleux, Rousseau). The Ethiopic rules call it "the association".
- Whether a term record's `senses.translational`, which speaks to a hearer today, counts as an emic spoken field for the "modern" gate. This round applied the brief as written.
- Jerome's Latin Regula Pachomii (cic/texts/jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt) has no source record in this world (koinonia fixer's note).

## For the build thread: same fault elsewhere

- desert.figure.pachomius, `dates.died`: still carries "nine houses for men and two for women, membership in the low thousands" (that fixer's note, line 33). Same unvendored count as finding 1.
- "modern" in `senses.translational` of other emic desert term records outside this set: desert.term.anachoresis, desert.term.apophthegma, desert.term.geron-abba-amma, desert.term.apotage (found by a search for "translational:" with "modern"; not read sentence by sentence).

## What was searched

- Diffs of all nine records between the base and HEAD; each record read whole in the working tree; each fixer's notes file read.
- The fifteen vendored files named by this world's source records: anan-isho_paradise-v2-sayings_budge1907.txt, palladius_paradise-v1-syriac_budge1907.txt, palladius_lausiac-history_clarke1918.txt, npnf202, npnf203, npnf204, npnf206, npnf211, anf04, anf09, origen_philocalia_lewis1911.txt, macarius_fifty-spiritual-homilies_mason1921.txt, bell_jews-christians-egypt-meletian-papyri_1924.txt, evagrius_praktikos_dysinger.txt, pachomius_rules-ethiopic_schodde1885.txt.
- Every cited line was opened: Palladius lines 225, 305, 397-404, 459; Sozomen lines 31700-31728 and 39690-39718; Socrates lines 13625-13640; Ethiopic rules lines 170-255; Budge lines 164, 178, 226, 262, 268, 330, 356, 358, 368, 388, 562, 822, 1026, 1322, 1392, 1468, 1500, 1648, 1690, 2046, 2382, 2878; Praktikos lines 150-198, 350-382, 398-402, 442; npnf204 lines 31340-31349 and 32600-32618; npnf211 lines 16440-16446, 16518-16524, 17105-17136, 17392-17400, 17725-17732, 17794-17816, 18348-18366, 19708-19722, 20051-20075, 26105-26114, 26408-26416, 28437-28490, 30120-30136, 38655-38690, 47370-47470, 47556-47592.
- Word searches: "koinonia" (all fifteen files); "eight" with thought words (Budge I-II, Palladius, Macarius); "apathe", "passionless" (npnf211); 1 Pet. 5:8 and "be sober" (all fifteen); kin and exile words in the Pachomian tellers; settlement names, "Alleluia" and sitting in Institutes II-III; "excavat", "1,500" and "nine houses" across desert records and notes; source record `kind` for every source cited in the set.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
