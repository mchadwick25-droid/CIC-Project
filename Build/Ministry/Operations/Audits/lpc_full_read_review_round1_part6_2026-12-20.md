# lpc full-read fix pass: independent review, round 1, part 6

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-lpc`, HEAD `81991cc6e1acc831fda00c280ae6e1fece18f4af`, base `ff184f9a2bf3c43d60c46791778be095ee7ca48b`.
Set: 9 changed records (8 honest_limit, 1 ambient) and 3 unchanged records (all three read).

VERDICT: REVISE. 1 blocking finding, 7 non-blocking findings. 0 dates to restore.

## Changed records

| Record | Sentences changed or added | Result |
|---|---|---|
| lpc.limit.411-gesta-unread | statement: 5 old sentences replaced by 6; means: 1 | Pass |
| lpc.limit.apostolic-origin-undefended | means: 1 | Pass |
| lpc.limit.no-chain-of-witnesses | statement: 1; means: 1 | Pass |
| lpc.limit.ordinary-interior-life | statement: 2 changed, 2 added; means: 1 | Pass with non-blocking (finding 5) |
| lpc.limit.rural-punic-berber-life | statement: 1 changed, 3 added | Pass with non-blocking (finding 6) |
| lpc.limit.the-lapsed-own-account | statement: 2 changed, 4 added | REVISE (finding 1; also finding 3) |
| lpc.limit.the-outsiders-own-view | statement: 2 removed, 9 added; means: 1; not_for: 1 | Pass (cross-record finding 2) |
| lpc.limit.the-silent-century | statement: 1 changed, 1 added, 1 held; means: 1 | Pass with non-blocking (finding 4) |
| lpc.ambient.two-cities-scale | detail: 1 changed, 1 added | Pass |

Front matter, all nine: no confidence mark changed; `use_note.status` is provisional on all eight honest_limit records (the ambient record has no use_note); body empty on all nine (each file ends at the closing `---`); every `means` is one sentence; no `not_for` list is over four lines (silent-century has exactly four); a scan of statement, detail and means found none of the barred record-talk words.

## Findings

### 1. BLOCKING. lpc.limit.the-lapsed-own-account: "every account is a bishop's" is contradicted

Field: statement, last sentence (unchanged in this pass, but in a changed record): "Every account we have of the lapsed is a bishop's account of them, written to decide what should be done, never their own." Field use_note.means: "The lapsed left nothing in their own words, so every account of them is a bishop's, written to decide what should be done."

Source lines (cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, all in lpc.source.cyprian-epistles):
- Epistle XX, Celerinus, a confessor, to Lucian, lines 30572-30575: "grieve with me at the (spiritual) death of my sister, who in this time of devastation has fallen from Christ; for she has sacrificed". Lines 30617-30626: "those our sisters, Numeria and Candida. For this latter I have always called Etecusa ... because she gave gifts for herself that she might not sacrifice; but she appears only to have ascended to the Tria Fata, and thence to have descended. I know, therefore, that she has not sacrificed."
- Epistle XXX, "the presbyters and deacons abiding at Rome", lines 31710-31713: "having, since the departure of Fabian of most noble memory, had no bishop appointed as yet ... who can take account of those who are lapsed". Lines 31717-31719: "we should deal with the case of the lapsed."

Why: Two letters in the same collection give accounts of the lapsed by people who were not bishops: a confessor telling what his sister and Candida did, and the Roman clergy, who say themselves that they had no bishop. The fixer's own new sentence in lpc.limit.ordinary-interior-life calls Celerinus "a confessor who was not a bishop" and says his sister "had sacrificed", so the two records now disagree. The fixer's change to lpc.term.the-lapsed also calls Epistles XX-XXI "two lay confessors' own first-person voices". "Never their own" stays true.

Minimal fix:
- statement, last sentence: "Almost every account we have of the lapsed is a bishop's, written to decide what should be done. A few come from others, like Celerinus, a confessor who grieved for his sister. None is in the lapsed person's own words."
- means: "The lapsed left nothing in their own words, and nearly every account of them is a bishop's, written to decide what should be done."
- Add a source entry for Epistle XX, lines 30572-30575 and 30617-30626.

### 2. NON-BLOCKING. Cross-record: lpc.witness.blamed-for-the-worlds-troubles still reads as if no outsider speaks in his own voice

Record outside this set, unchanged in this pass. Field `tensions`: "This is one neighbor's charge, reported and answered in our own bishop's words, not kept in a stranger's own words. We still cannot tell you what an outsider would have found strangest about us, in his own voice." Also lpc.witness.constantine-did-not-corrupt, retrieval `prefer_instead`: "an outsider's own strangeness-perception of us, or whether we hid in catacombs -- those remain genuine absences" (retrieval-facing, not spoken).

Source: Letter XVI, Maximus of Madaura to Augustine, cic/texts/npnf101_augustine-confessions-letters.xml, lines 23402-23406: "who can bear to find Mygdo honoured above that Jupiter ... or the arch-martyr Namphanio (oh horror!) above all the immortal gods together?"; lines 23411-23413: "The tombs of these men ... are visited by crowds of simpletons"; lines 23428-23430: "that God whom you Christians claim as belonging specially to you, and pretend to see present among you in secret places".

Why: The fixer's new statement in lpc.limit.the-outsiders-own-view now voices Maximus's own mockery, and it rightly removed the old guard "a claim that we have an outsider's own words". The witness sentence is still literally true because "strangest" is a ranking. But "in his own voice" now pulls against the outsiders record, and a participant could hear the two as a contradiction. Not blocking because nothing in it is false.

Minimal fix for the witness `tensions` line: "We cannot rank what an outsider found strangest about us. One outsider, Maximus of Madaura, did tell Augustine in his own letter what he mocked in us." Update the `prefer_instead` line to drop "an outsider's own strangeness-perception" from the absences.

### 3. NON-BLOCKING. lpc.limit.the-lapsed-own-account: a kept universal

Field: statement, first sentence: "The lapsed are the one group our whole first crisis was actually about, and they left us nothing in their own words."

Why: The fixer removed the paired contrast ("the one group who left us nothing") as a stretch but kept "the one group our whole first crisis was actually about". The crisis also turned on the confessors' grants of peace (Epistle XXI, lines 30697-30702: "If any one, after my being called away, shall ask for peace from you, grant it in my name") and on the schism that followed. The lapsed were at its center, so the sentence is close to fair, but "the one group ... whole ... actually" is a universal.

Minimal fix: "Our first crisis turned on the lapsed, and they left us nothing in their own words."

### 4. NON-BLOCKING. lpc.limit.the-silent-century: grammar of the new sentence

Field: statement, last sentence: "It means this account gives few pastor's words of our own for them."

Why: "few pastor's words" is not grammatical, so the sentence is hard for the voice to say. The claim itself is true: Optatus, Book I.IV, cic/texts/optatus_against-the-donatists.txt, line 67: "Parmenian our brother ... Since they are unwilling to be in communion, as we are, with the whole body of Bishops", and Book II.III, line 837, the Roman list to "Siricius, who to-day is our colleague".

Minimal fix: "It means this account gives few words from our own pastors for those years."

### 5. NON-BLOCKING. lpc.limit.ordinary-interior-life: sentence order and quote case

Field: statement. After the added Celerinus sentences, the next sentence reads "Both of our own voices are otherwise bishops." Now that it follows a non-bishop, "otherwise" can be heard as if it were about Celerinus. Separately, the unchanged quote "how greatly did I weep in Thy hymns and canticles" is lower case, while the source at cic/texts/npnf101_augustine-confessions-letters.xml, line 13731, reads "How greatly did I weep in Thy hymns and canticles". The words match. Only the capital letter differs.

The added sentences themselves check out. Epistle XX, lines 30575-30579: "And for her deeds I in this day of paschal rejoicing, weeping day and night, have spent the days in tears, in sackcloth, and ashes".

Minimal fix: move "Both of our own voices are otherwise bishops." to sit right after the Confessions sentences, or reword it as "Our own two voices, Cyprian and Augustine, are bishops." Capitalize "How" in the quote.

### 6. NON-BLOCKING. lpc.limit.rural-punic-berber-life: one more glimpse is in reach

Field: why_sources_cannot_answer (review-facing) lists "beyond glimpses in Augustine's letters: Letter CCIX ... and Letter LXVI". The statement says "Beyond such glimpses", which stays true.

Source: Letter XVII, Augustine to Maximus of Madaura, cic/texts/npnf101_augustine-confessions-letters.xml, lines 23510-23522: "you could not have so forgotten yourself when writing to Africans as to think that Punic names were a fit theme for censure. For if we interpret the signification of these words, what else does Namphanio mean than 'man of the good foot' ... the country in which the cradle of this language is still warm, i.e. in which this language was originally, and until very recently, the language of the people."

Why: This is Augustine defending the Punic names of African martyrs and saying Punic was until lately the people's tongue. It is a further glimpse of Punic in church life. Nothing in the record is false. The review field reads as if the list were complete.

Minimal fix: in why_sources_cannot_answer, add "and Letter XVII (Punic names of martyrs, lines 23510-23522)" to the list. Optional in the statement: "Augustine also defended the Punic names of our martyrs."

### 7. NON-BLOCKING. lpc.ambient.council-assembly-scale (unchanged): "eighty-seven sentences"

Field: detail: "Their acts hold eighty-seven sentences, given one after another. Each bishop said what he judged. Two who could not come sent their vote with a colleague."

Source: Hartel, cic/texts/cyprian_opera-omnia-critical_hartel-csel3-pars1-2.txt, line 15551-15552: "SENTENTIAE EPISCOPORVM / NVMERO LXXXVII"; line 16407-16408: "Natalis ab Oea dixit: / 83-85 Tam ego praesens, quam Pompeius Sabratensis, quam etiam Dioga Leptimagnensis". ANF 5, lines 57597-57605 (Natalis speaking for himself and two absent bishops).

Why: The title's eighty-seven counts the bishops' judgments. Natalis gives one spoken sentence for three bishops (Hartel 83-85), so eighty-five sentences were spoken. "Eighty-seven sentences, given one after another" together with "two ... sent their vote" can be read as eighty-seven spoken turns plus two more. It is the text's own count, so this is not blocking.

Minimal fix: "Their acts give the judgments of eighty-seven bishops, one after another."

### 8. NON-BLOCKING. lpc.limit.womens-own-voice (unchanged): Perpetua's older account goes unmentioned

Field: statement: "From our own two cities, in our years from 246 to 430, we have no text a woman wrote herself."

Source: Augustine, On the Soul and its Origin (lpc.source.augustine-anti-pelagian-corpus), cic/texts/npnf105_augustine-anti-pelagian-writings.xml, line 14379: "Concerning Dinocrates, however, the brother of St. Perpetua, there is no record in the canonical Scripture; nor does the saint herself, or whoever it was that wrote the account, say ..."; line 15774: "St. Perpetua, for instance, seemed to herself in dreams to be wrestling with an Egyptian".

Why: The limit holds as worded. It is scoped to texts written in 246-430, and Perpetua's account is older (the record set already treats the Passion as before this world's start: lpc.source.gillette-augustine-and-perpetuas-words, divergence_note). But Augustine read and argued from an account he thought might be her own. A participant who asks whether the community had any woman's writing would get a thinner answer than the texts allow.

Minimal fix (optional), one added sentence: "We did read an older account of the martyr Perpetua. Augustine says it may be her own, or may be another's."

## Dates to restore

None. No AD year or span was removed or changed in this set. 411 (411-gesta-unread), 258 and 391 (the-silent-century), the 246-430 and 258-391 ranges, "About a hundred and thirty years" and "a century and a half apart" are all as they were before the pass.

## Rulings on the fixers' unsettled items

1. lpc.limit.411-gesta-unread, "the year 411 is a calendar conversion of the Gesta's own consular dating". This is a dates policy question. It goes to the project lead unchanged. The year stays as it was.
2. lpc.limit.ordinary-interior-life, the Passio of Montanus and Lucius as a further exception. Ruling on the spoken sentence: SUPPORTED as it stands. "There are a few real exceptions" is true whether or not the Passio is counted, so no rewording is needed. Whether to widen that source's license is policy, for the project lead.
3. lpc.limit.rural-punic-berber-life, Letter CCIX's disputed genuineness. Ruling on the spoken sentences ("Augustine tells of Fussala ... he sought a bishop who knew the Punic tongue"): SUPPORTED by the letter as printed. NPNF line 54468: "acquainted with the Punic language". Goldbacher CSEL 57, lines 12913-12932, prints it as Augustine's, with "qui et Punica lingua esset instructus". The single-manuscript doubt (NPNF note, lines 54425-54430) is policy, for the project lead.
4. lpc.limit.the-silent-century, the Council of Carthage under Gratus in Bruns. Ruling on the spoken sentence "few pastor's words": the claim is SUPPORTED ("few", not "none"), with the grammar fix in finding 4. Whether to voice Gratus's council, and whether to update the Optatus source record's divergence note, is policy, for the project lead.
5. lpc.limit.the-silent-century, 258 and 391. This is a dates policy question, for the project lead. Kept.
6. lpc.ambient.council-assembly-scale (unchanged record), "In September of 256". This is a dates policy question, for the project lead. See the note below.

## Second read of unchanged records

Read all three, since the set had three: lpc.limit.womens-own-voice, lpc.ambient.church-administrative-objects, lpc.ambient.council-assembly-scale.

- lpc.limit.womens-own-voice: Numidicus's wife and daughter (Epistle XXXIV), Numeria and Candida in Epistles XX-XXI, Albina and the nuns of Hippo, and Quartillosia (Passio 8, "cuius mulieris et maritus et filius ante triduum passi erant ... Vidi, inquit, filium meum") check out. "Sent to their peace" is fair. The Latin of Epistle XXI has a gap at that point ("quas *** secundum Pauli praeceptum", Hartel line 19121), and ANF supplies "shall have peace". But the letter itself says "universis pacem dimisimus" (Hartel line 19113; ANF line 30702, "have given peace to all"). No faulty sentence. One non-blocking note (finding 8).
- lpc.ambient.church-administrative-objects: every sentence stands on Possidius XXIV, cic/texts/possidius_vita-augustini_weiskotten1919.txt, lines 3460-3466 ("He never held the key nor wore his ring ... At the end of the year the accounts were read to him"). No finding.
- lpc.ambient.council-assembly-scale: the preface lines in ANF 5 (lines 56851-56856) and Hartel support the three provinces, September, presbyters, deacons and "plebis maxima parte". One non-blocking note (finding 7).

## For the project lead

- Dates: the vendored ANF editor's procemium to the Seventh Council (ANF 5, lines 56836-56838; the year is on line 56838) dates it "Kalends of September, a.d. 258". Hartel's editorial heading (line 15555-15556) gives "anno ... CCLVI". The record voices 256. Both are editors' dates. Neither is a primary text, so this is not a finding. It belongs with your ruling on editor-supplied years.
- Letter CCIX (Fussala) rests on one manuscript. Rule on whether that matters for voicing.
- Bruns's Council of Carthage under Gratus, and the council under Genethlius: whether to license them as pastoral words from the 258-391 span.
- lpc.source.optatus-against-the-donatists is marked as not drawn on for a specific claim, and lpc.limit.the-silent-century now draws on it. Lines checked: optatus_against-the-donatists.txt, lines 65-73 and 837.
- lpc.source.augustine-donatist-correspondence says Letter CLXXIII is "not independently checked". The 411 record now draws on its section 7, which I checked at npnf101 lines 53020-53026 ("met at Carthage in a conference which had repeated meetings, and was largely attended ... The proceedings of that conference were written down; our signatures are attached to the record").

## What was searched

- Each changed record: the git diff between base and HEAD, the working-tree file, and its notes file, read whole.
- Passages opened and read at the given lines: npnf101 Letter CLXXIII section 7 (53010-53032); Letter XVI (23355-23445); Letter XVII (23500-23522); Letter XLIII section 7 (27715-27732); Letter LXVI sections 1-2 (32098-32152); Letter CXVIII section 9 (43200-43214); Letter CCIX sections 1-3 (54420-54472); Confessions IX.6 (13728-13734). npnf102 City of God XXII.5 (45334-45392) and XVI.8 (30118-30123). ANF 5 Epistles XX (30560-30630), XXI (30666-30725), XXVI (31265-31310), XXVIII (31395-31428), XXX (31566-31726), LXXXI (41178-41188); Seventh Council preface and Natalis (56820-56860, 57590-57615). Hartel CSEL 3: Sententiae title (15551-15566), sententiae 82-87 (16395-16440), Epistle XXII (19100-19135), Fussala in Goldbacher CSEL 57 (12910-12934). Acta Proconsularia 1 in Hartel CSEL 3 pars 3 (41425-41462). Optatus (1-30, 60-75, 177-183, 835-838). Possidius XXIV (3455-3467). Gesta file header (pl11, 95-103).
- Limit searches. Apostolic origin: ANF 5 for "handed down", "apostolic tradition", "from the apostles". All NPNF Augustine volumes and ANF 5 for "apostle" within two lines of catechumen, penitence, penitent, repentance, reconcile, creed, symbol, lapsed or exorcism. Augustine Latin, Cyprian Latin, NPNF and ANF 5 for creed or practice "ab apostolis tradita" and "symbolum apostolorum". The De catechizandis rudibus file for "apostol" (no lpc source record names that file). Every hit was infant baptism, non-rebaptism, the Eucharistic cup ("tradition of the Lord"), Rome's customs, or editors' notes, so the limit holds.
- Punic: all NPNF Augustine volumes for "Punic". Outsiders and Madaura: npnf101 and Goldbacher CSEL 34. Perpetua: all NPNF Augustine volumes. Lapsed accounts by others: ANF 5 for Numeria, Candida, Etecusa, and "lapsed" in Epistle XXX.
- Consistency: grep of records/lpc for "largest Latin", "outside Rome", "largest single gathering", "bishop's account", "one real exception", "falls silent", "no pastor", "catacomb", "Punic". Read the related tensions and retrieval lines in lpc.witness.blamed-for-the-worlds-troubles and lpc.witness.constantine-did-not-corrupt. Read the pass diff of lpc.term.the-lapsed.
- Front matter: parsed each changed record's YAML for status, means, not_for count and barred words in spoken fields. Checked each file's ending for an empty body.
- Not checked: the Gesta acts in full (pl11), and the Bruns councils of Gratus and Genethlius beyond the fixer's line references. Both are outside what these records now voice.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 6e31db8d), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Each year or span under "Dates to restore" was put back as it stood before the pass; whether such dates may be voiced is the project lead's open question and is carried in the world's Open Gaps entry OG-181. Each record's notes file in `records_full_read_2026-12-20/lpc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items under "For the project lead" were left as they are and are carried in OG-181. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
