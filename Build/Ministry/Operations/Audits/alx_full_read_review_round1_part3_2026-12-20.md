# Review of the full-read fix pass, world alx, part 3 (force records)

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-alx`, HEAD `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`, base `6a47f10fec1d786618199a196adf3dbeee11e809`.

VERDICT: REVISE. Blocking findings: 5 (3 in changed records, 2 in an unchanged record). Non-blocking findings: 8. Dates to restore: 0.

## Changed records

| Record | Sentences changed (spoken fields) | Result |
|---|---|---|
| alx.force.johannine-logos | 3 (description 2, manifestations 1) | Pass |
| alx.force.knowing-impulse | 1 (manifestations) | Pass |
| alx.force.neoplatonic-challenge | 9 (description 8, manifestations 1) | Pass with non-blocking (F6, F9, F13) |
| alx.force.persecution | 3 (description 2, manifestations 1) | Pass |
| alx.force.philonic-inheritance | 4 (description) | Revise (F8 blocking; F7 non-blocking) |
| alx.force.transmission-ending | 6 (description 4, manifestations 2) | Pass with non-blocking (F4, F5) |
| alx.force.transmission-ongoing | 8 (description) | Revise (F1, F2 blocking; F3 non-blocking) |

Front matter in all seven: no confidence mark raised (the diff touches no `confidence` key). Force records carry no `use_note`, so the status, means and not_for checks do not apply. Every body was emptied (each file ends at the closing `---`). No record-talk word from the list appears in a changed spoken field. No AD year or span was removed or changed by the diff.

## Findings

### F1. BLOCKING. alx.force.transmission-ongoing, `description`
Words: "Clement speaks of his own teachers without naming them, and Origen does not name Clement."

Why: the first half is a false limit as worded. It is true of Stromata I.1 alone, but Eusebius, whose History has a source record here, says twice that Clement named Pantaenus as his teacher in another work:
- cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 28697-28701 (HE V.11.2): "In his Hypotyposes ... he speaks of Pantænus by name as his teacher."
- same file, lines 33981-33983 (HE VI.13.2): "In them he mentions Pantænus ... by name as his teacher, and gives his opinions and traditions."

A letter of the time also names both men as masters. Bishop Alexander writes to Origen, same file, lines 34352-34355 (HE VI.14.9): "Pantænus, the truly blessed man and master, and the holy Clement, my master and benefactor ... through whom I became acquainted with thee". So the pair of sentences leaves the reader thinking the line rests on Eusebius's say-so alone, which the vendored texts do not bear out. The record also now disagrees with alx.quote.clement-bee, whose locus and use_note say "Eusebius says Clement names Pantaenus as his teacher elsewhere".

The second half holds as far as I could test. Origen's own letter in HE VI.19.13 (same file, lines 35266-35270) names Pantaenus ("we have followed Pantænus") and not Clement.

Minimal fix: "Eusebius tells of this bond passing from Pantaenus to Clement and on to Origen. Bishop Alexander, writing to Origen, called both Pantaenus and Clement his masters. In the Stromata Clement does not name his teachers, but Eusebius says he named Pantaenus in another book. Origen's own letter names Pantaenus, not Clement."

### F2. BLOCKING. alx.force.transmission-ongoing, `description`
Words: "Clement tells that at the Eucharist each one of the people took a part."

Passage: cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 27350-27356 (Strom. I.1): "as also some in the dispensation of the Eucharist, according to custom enjoin that each one of the people individually should take his part. One's own conscience is best for choosing accurately or shunning."

Why: the rewrite drops "some", so a custom that Clement gives for some who serve the Eucharist reads as the practice of all. Clement's point is also different. He is talking about each person testing himself and choosing, not about the rite reaching everyone. The rewrite then uses that sentence to show that the practices "did not wait on a long bond with a teacher". That adds a link the passage does not make. It is the same universal ("they reached everyone") that the fixer removed as a Stretch.

Minimal fix: "Clement tells that some, when they gave the Eucharist, let each one of the people take his own part."

### F3. NON-BLOCKING. alx.force.transmission-ongoing, `description`
Words: "Each year our bishop sent a letter to all the churches to set the feast."

Passage: cic/texts/npnf204_athanasius-select-works-letters.xml, lines 64063-64068 (Festal Index heading): "which he sent year by year, to the several cities and all the provinces subject to him; that is, from Pentapolis, and on to Libya ... the upper and middle Thebais".

Why: "all the churches" can be heard as every church anywhere. The text names the churches under the bishop of Alexandria. Minimal fix: "Each year our bishop sent a letter to the churches of Egypt and Libya to set the feast."

### F4. NON-BLOCKING. alx.force.transmission-ending, `description` (consistency inside the record)
Words: the opening still reads "This force covers what passed beyond the horizon, what was lost, and what was transformed." The second part now reads "Second, what could be lost."

Why: the fixer softened part two but not the line that introduces it, so the record still claims a loss in its first sentence. Minimal fix: "This force covers what passed beyond the horizon, what could be lost, and what was transformed."

### F5. NON-BLOCKING. alx.force.transmission-ending, `manifestations[0]` (consistency with the fixer's own change)
Words: "the robust sacramental/creedal inheritance surviving"

Why: in alx.force.transmission-ongoing the fixer removed "They were more robust" and "precise and brittle" as Stretches, because no text compares how well the mechanisms held up. Here the same comparison stays in a manifestation. Minimal fix: "the sacramental and creedal inheritance carried on".

### F6. NON-BLOCKING. alx.force.neoplatonic-challenge, `description`
Words: "Celsus, the critic Origen answered, pointed to Plato as the better teacher about God. Celsus said that God could not come down among men."

Passages: both sentences hold. cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml, lines 59328-59329 (Contra Celsum VII.42): "Celsus next refers us to Plato as to a more effective teacher of theological truth"; lines 46740-46746 (IV.14): "But if he come down among men, he must undergo a change ... God, then, could not admit of such a change."

Why: the record is named the Neoplatonic challenge, c. 200-350, and the rewrite now sets Celsus inside it. Origen himself calls him "this Epicurean Celsus" (same file, line 47905) and answers a book written before Porphyry. A listener may take Celsus for one of the Neoplatonists. Minimal fix: "Before them, Celsus, the critic Origen answered, had pointed to Plato as the better teacher about God."

### F7. NON-BLOCKING. alx.force.philonic-inheritance, `description` (over-shrinking)
Old words: "It read allegorically through Platonic categories." New: "It read the law of Moses as allegory." The "Platonic" side is gone; only "Greek philosophy" remains.

Why: removing the causal link ("through Platonic categories") was fair. But Philo's tie to Plato in particular is supported by two texts with source records here:
- cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 10537-10540 (HE II.4): "he is reported to have surpassed all his contemporaries in the study of Platonic and Pythagorean philosophy".
- cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 39679-39682 (Jerome, De viris XI): "Either Plato philonized, or Philo platonized ... so great is the similarity of ideas and language."

Minimal fix: "It joined Jewish Scripture and Greek philosophy, above all the teaching of Plato."

### F8. BLOCKING (gate). alx.force.philonic-inheritance, `manifestations[0]`
Words: "Clement's demonstrated dependence on and reshaping of Philo (the specialist finding: van den Hoek 1988, consult-only)"

Why: the record is `register: emic`, and `manifestations` is one of the force fields the reader pipeline carries (engine/m3/v7_read.py, line 83: `"force": ("name", "kind", "description", "manifestations")`). A modern scholar's name and a year after the window in that field is a gate failure under this brief. The line was there before this pass; the fixer flagged it as Not settled. The claim itself stands on Strom. I.5 (anf02, lines 27975-27986). Minimal fix: "Clement's use of Philo's readings, and his reshaping of them (Stromata I.5)".

### F9. NON-BLOCKING. alx.force.neoplatonic-challenge, held claim "under Plotinus"
Why: the fixer held the whole clause "The Platonic current matured under Plotinus and Porphyry." Holding the development story was right; the rivalry and the maturing come from McGiffert's note (npnf201, lines 34861-34868, "Plotinus was the greatest master and Porphyry the chief expounder"). But Socrates, who has a source record here, shows that within the horizon philosophers taught from Plotinus beside Plato: cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, line 8376 (II.35): "who expound the writings of Plato and Plotinus". A thinner true line could return if the build wants Plotinus named. Possible wording: "Later tellers say that the philosophers of the time taught from the writings of Plato and Plotinus." Removal leaves nothing false, so this is not blocking.

### F10. BLOCKING. alx.force.septuagint-inheritance (unchanged record), `description`
Words: "They were our primary formative text."

Why: this is a ranking. Clement's own statement of the source of teaching joins the prophets with the Gospel and the apostles and ranks none first: cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 52571-52574 (Strom. VII.16): "we have, as the source of teaching, the Lord, both by the prophets, the Gospel, and the blessed apostles". Origen, whose Commentary on John has a source record here, ranks the Gospels as the first fruits of all the Scriptures: cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml, lines 20574-20576 (Comm. John I.6): "the Gospels are the first fruits of all the Scriptures, but that of the Gospels that of John is the first fruits." The record's sentence ranks the Greek Old Testament first, against that. The fixer of alx.force.johannine-logos used the same Origen passage as the world's ranking.

Minimal fix: "With the Gospel and the apostles, they were the Scripture through which the Lord taught us."

### F11. BLOCKING. alx.force.septuagint-inheritance (unchanged record), `description`
Words: "They were the ground under everything."

Why: a universal. The fixer of alx.force.johannine-logos removed "It was the hinge on which everything turned" as a Stretch (ranking and universality). This sentence makes the same kind of claim for a different text, so the two records now disagree about what was central. Strom. VII.16 (lines 52580-52592) supports a narrower claim: Scripture is the "criterion in the discovery of things" and the "indemonstrable first principle". Minimal fix: "Clement used Scripture as the first principle and the test of all teaching."

### F12. NON-BLOCKING. alx.force.arab-conquest (unchanged record), `description`
Words: "The conquest ended the institutional infrastructure that had sustained the ecology - Greek-speaking cultural dominance, the episcopal and school-sustaining environment."

Why: no vendored text reaches 641. I searched npnf202, npnf203, npnf204 and npnf214 for "Saracen", "Arab", "Amr" and "Amrou", and found no account of the conquest. The record is `voice: analytic` and has `sources: []`, so it is not voiced. As general history it also overstates: the see of Alexandria went on after 641, and the school had no known head long before then. The fixer is right that no passage can carry it. This is for the project lead (see below). The description also carries build talk and a dash used as punctuation.

### F13. NON-BLOCKING. alx.force.neoplatonic-challenge, `manifestations[0]` (unchanged line in a changed record)
Words: "Porphyry's attack on Christian allegory, naming Origen (HE VI.19, npnf201 ~lines 34975-34991 - the pagan critic within the horizon)"

Why: an edition file label and line numbers sit in a reader field, with a dash as punctuation. The lines are right (inside 34958-35050). Minimal fix: "Porphyry's attack on Christian allegory, naming Origen (Eusebius, History VI.19)".

## Checks that passed

- alx.force.johannine-logos. The quoted phrases hold in Comm. John I.6, anf09 lines 20554-20576: "I deem the first fruits of the Gospels to be ... the Gospel of John"; "none of these plainly declared His Godhead, as John does". "The Word through whom all was made had entered flesh" holds in Protrepticus I, anf02 lines 15281-15282 and 15297-15298. Removing "built on it more fully here than in any other community" and "the hinge on which everything turned" was warranted. I found no passage making either claim.
- alx.force.knowing-impulse. Strom. VII.10, anf02 lines 51355-51357: "the first saving change is that from heathenism to faith ... and the second, that from faith to knowledge. And the latter terminating in love". The old third stage, "wisdom", is not in it. I searched anf02 for "faith, knowledge", "to faith, knowledge" and "faith ... wisdom". The only staged list is lines 51313-51315: "to faith, knowledge; and to knowledge, love; and to love, the inheritance". The new wording fits it.
- alx.force.neoplatonic-challenge. Every Porphyry sentence matches HE VI.19.2-8 (npnf201 lines 34959-35050): "who lived in Sicily in our own times and wrote books against us"; "the plain words of Moses are enigmas, and regard them as oracles full of hidden mysteries"; "slander Origen, whom he says he knew in his youth"; "having been a hearer of Ammonius"; "he was continually studying Plato". The words are voiced as Eusebius's telling, a later teller. "Origen answered that the Word was made flesh to show all people what Plato said could not be shown to all" and "Human nature cannot seek God or know Him clearly without His help" match Contra Celsum VII.42 (anf04 lines 59348-59365). The words "the philosopher" for Porphyry are fair from HE VI.19.1 ("The Greek philosophers of his age ... even Porphyry"). The text of Eusebius does not use that title; only the editor's note does.
- alx.force.persecution. The old count of four is contradicted by HE VII.10 (npnf201 lines 39917-39928), where Dionysius writes to Hermammon about Valerian: "both of these things occurred under Valerian". The new list is not a closed count, so leaving out Gallus and Maximinus is not a fault. The Antoninus line comes from the V preface (lines 26706-26707). That persecution is told of Gaul, but the old record already said "Antonine", and the new words claim no place. The Diocletian era holds in the Festal Index, npnf204 lines 64069-64091 ("the 44th ... year of the Diocletian Era"; "This was in the 45th of the Diocletian era") and lines 64500-64503 ("the eighty-fifth year of the Diocletian Era"). "Era of the martyrs" appears only in the editor's note (line 64071), so the hold was warranted. The new source entry, alx.source.athanasius-festal-letters, names this edition. The manifestation credits the Festal Index, not Athanasius himself.
- alx.force.philonic-inheritance. Contra Celsum IV.51 (anf04 lines 48711-48728): "allegorical explanations of the law of Moses ... the works of Philo"; "even Grecian philosophers would have been captivated by their explanations". "Clement took up Philo's reading of Hagar and Sarah. In the same passage he found in Isaac a type of Christ" holds (anf02 lines 27975-27986: "And Philo interprets Hagar ... Isaac is shown to mean 'self-taught;' wherefore also he is discovered to be a type of Christ"). The held claim about Philo's Logos is warranted. I searched anf02 for every "Philo" outside footnotes (lines 27949-44667) and found no passage on Philo's Word or mediator. Robertson's introduction in npnf204 is editorial.
- alx.force.transmission-ending. "Gregory, leaving Origen, felt like Adam going out of paradise" rests on Gregory's own words, anf06 lines 4005-4006: "I am like a second Adam and have begun to talk, outside of paradise". It does not rest on the editor's heading at lines 3990-3993. The Socrates IV.26 lines (npnf202, 13910-13917) and VI.7 lines (17563-17610) say what the locus says. The held theosis clause: I searched npnf204, npnf214 and npnf202 for "deified", "deification" and "made God". The hits speak of Christ's humanity, of pagan deification, or of editor notes, and none shows the hope carried past the horizon. The hold stands.
- alx.force.transmission-ongoing. "Gregory called his teacher's gift of opening Scripture the greatest gift, received from God" holds at anf06 lines 3960-3963: "that greatest gift this man has received from God ... that he should be an interpreter of the oracles of God to men". "No method could hand it over" is fair from lines 3949-3950: "he gives forth only and truly by participation in the Divine Spirit". "Clement wrote that sons received the teaching from their fathers, but few were like the fathers" holds at anf02 lines 27497-27499.

## Dates to restore

None. The diff changes no AD year or span in these seven records. The years 249 to 251, 303 to 311, 284, c. 165-311, c. 200-350, c. 20 BCE-50 CE and c. 399-400 all stand as before.

## Rulings on the fixers' unsettled items

- alx.force.neoplatonic-challenge, dates in `name` ("c. 200-350"): policy. Sent to the project lead under the dates rule, unchanged.
- alx.force.persecution, dates ("c. 165-311", "249 to 251", "303 to 311", "284"): policy, unchanged. Note that Eusebius gives the seventeenth year of Antoninus Verus for the Gaul persecution (npnf201 line 26706), so no vendored text contradicts "c. 165".
- alx.force.philonic-inheritance, dates ("c. 20 BCE-50 CE"): policy, unchanged.
- alx.force.philonic-inheritance, `manifestations[0]` naming van den Hoek 1988: ruled a gate failure in a reader field (F8). The claim itself is supported by Strom. I.5. Rewording given in F8.
- alx.force.transmission-ending, Theodoret's "salvation and deification" (npnf203 line 23578) as a possible new source record: policy. Sent to the project lead.
- alx.force.transmission-ending, dates ("c. 399-400"): policy, unchanged.
- alx.force.arab-conquest, `description` (fixer left it for the project lead): unsupported by any vendored text, and it overstates (F12). It is not voiced. The fixer was right that holding it would empty a required field.
- alx.force.septuagint-inheritance, Stromata loci missing from the source entry: policy on loci. But two of the sentences the fixer ruled fair are Stretches (F10, F11).

## Second read of unchanged records

The unchanged list has two records, so I read both: alx.force.arab-conquest and alx.force.septuagint-inheritance.

- alx.force.septuagint-inheritance: "The Greek Scriptures were produced in Alexandria centuries before" is fair. Clement gives it as "It is said" (Strom. I.22, anf02 lines 30722-30729, the king "ambitious of adorning the library he had at Alexandria"). "They were received from outside, and they carried Jewish interpretive questions with them" is fair (I.22, the seventy elders sent from Jerusalem). "The Scriptures were simply there, in the tongue the city spoke. They were already the place where God was to be met. They were not chosen but given" is fair (I.22, lines 30737-30741: "it was the counsel of God carried out for the benefit of Grecian ears ... make it as it were Greek prophecy"). "They were our primary formative text" and "They were the ground under everything" are Stretches (F10, F11).
- alx.force.arab-conquest: analytic, not voiced, no sources. See F12.

## For the project lead

- Dates rule: all dates in these seven records were left as before. Nothing to restore.
- Theodoret (npnf203) has no source record in alx. One would be needed to bring back "the horizon of theosis passed on".
- alx.force.arab-conquest has no passage that can carry it. Decide whether the record stays as analytic context, or is cut to a bare terminus line with no historical claim.
- alx.force.septuagint-inheritance cites only "Protrepticus passim". The sentences lean on Stromata I.22 and VII.16, which have no locus in the record.
- The record name "The Neoplatonic Philosophical Challenge" uses a later scholars' label in the `name` field. It was not changed in this pass. Whether `name` counts as a spoken field is a policy question.

## For the build thread: same fault elsewhere

- The fixers' notes for these records name no other record with the same fault.
- Related consistency: alx.quote.clement-bee (locus and use_note) says Clement named Pantaenus elsewhere. alx.force.transmission-ongoing now says Clement does not name his teachers (F1). Fix the force record, not the quote.

## What was searched

- The diff base..HEAD for all seven changed records. The full working-tree text of all nine records. The notes files for all nine.
- Every passage the notes give, read at the cited lines in anf02, anf04, anf06, anf09, npnf201, npnf202, npnf204.
- npnf201 for "Pant" (all hits). This found HE V.11.2, VI.6, VI.13.2, VI.14.8-9 and VI.19.13.
- anf02 for "Philo" outside the footnotes, and for staged lists of faith, knowledge, love and wisdom.
- anf04 for Celsus as an Epicurean.
- npnf202 and other files for "Plotinus".
- npnf204, npnf214 and npnf202 for "deified", "deification" and "made God".
- npnf203 for Jerome on Philo and Plato.
- records/alx for "four persecutions", "era of the martyrs", "Coptic identity", "Logos as cosmic mediator", "most valuable and the most fragile", "precise and brittle", "Hypotyposes" and "name Clement".
- engine/m3/v7_read.py for the force fields the reader carries.
- No git command that changes anything was run. Nothing outside this file was written.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
