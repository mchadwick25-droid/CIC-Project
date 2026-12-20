# syr full-read fix pass: independent review, round 1, part 3 (force records)

Reviewer: independent Opus review, round 1

Repo branch `claude/records-full-read-syr`, HEAD `db7a083a`, base `aeb86dcd`. Read-only review of the set in `syr_RS3_changed.txt` and `syr_RS3_unchanged.txt`.

VERDICT: REVISE (2 blocking, 8 non-blocking, 0 dates to restore)

| Record | Sentences changed or added (spoken fields) | Result |
|---|---|---|
| syr.force.institutional-consolidation | description 3 old sentences into 9 new; manifestations 2 replaced | REVISE (finding 1 blocking; findings 3, 9 non-blocking) |
| syr.force.rival-movements | description 4 old sentences into 5 new; manifestations 2 rewritten, 1 removed | REVISE (finding 2 blocking; findings 7, 8 non-blocking) |
| syr.force.transmission-ongoing | description 3 old sentences into 4 new; manifestations 1 rewritten, 1 removed | PASS |
| syr.force.two-empires-frontier | description 2 old sentences into 7 new; manifestations 3 rewritten | PASS WITH NON-BLOCKING (findings 4, 5, 6) |
| syr.force.yazdegerd-toleration | description 6 old sentences into 8 new; manifestations 1 rewritten | PASS WITH NON-BLOCKING (finding 8) |

Front matter, all five: no confidence mark changed (diff shows no `confidence` lines). Body removed in all five; each file now ends at the closing `---`. No force record in this world carries `use_note` (none of the 13 `records/syr/force/` files has one, and the base versions had none), so the `use_note` checks do not apply. No record-talk words, "modern", modern names or post-410 years in the new spoken words. No quote records in this set.

## Findings

### 1. BLOCKING. syr.force.institutional-consolidation, description, sentence 4: misattributed
Record: "After the persecution killed our heads, the bishops for a while set no head over themselves."
Source: the only passage given is Bar Hebraeus, Chronicon Ecclesiasticum vol. III, entry 13, `cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt` lines 2486-2489: "Tum episcopi caput sibi constituere praetermiserunt, eo quod illi quos adhuc constituerant omnes occisi fuissent." Bar Hebraeus is a thirteenth-century chronicler. Sentence 2 opens "Later tellers say", but sentence 4 starts a new matter and is voiced as the community's own memory. The sister record syr.force.authority-ambiguity-condition voices the same claim correctly: "They say the persecution killed our heads, and for a time the bishops set no head over themselves." The two records now tell the same event two ways.
Fix: "They also say that after the persecution killed our heads, the bishops for a while set no head over themselves."

### 2. BLOCKING. syr.force.rival-movements, description, sentence 5: unsupported specific from a misread line
Record: "In Ephrem's day they still gathered to pray and fast."
Source: Ephrem, Prose Refutations, `cic/texts/ephraim_prose-refutations_mitchell1912-1921.txt` line 1585: "when all the scattered groups (lit. fragments) of the followers of Marcion are gathered together they cannot keep the fast of Ezekiel, nor have they (ever) prayed, nor do they (now) pray, a prayer like that of the friends of Daniel". This is a hypothetical ("even all of them together could not"), and it calls them scattered fragments. It does not say they gathered. The same line does support that they prayed: "the Marcionites, because they pray more than Daniel, as they say". For fasting, the notes lean on line 1205, "their fast is like our fast", but in that passage the translator marks the Marcionites as an uncertain reading: "he who prays with the Marcionites (?) prays with Legion". So "gathered" is unsupported, and "fast" for the Marcionites rests on a doubtful reading.
Fix: "In Ephrem's day they were still here, in scattered groups. They said they prayed more than Daniel."

### 3. NON-BLOCKING. syr.force.institutional-consolidation, description, sentence 1: broad span, better loci exist
Record: "Rank among our bishops stayed unsettled through our years."
The cited passages show trouble at Papa's election and later (Bar Hebraeus lines 1668-1678, 1864-1872), a gap after Barba'shmin (lines 2486-2489), and trouble again in 410. Nothing cited covers the years before Papa. "Through our years" (window 200 to 410) is broader than the passages. The sentence is fair if it is narrowed, or if it rests on the stronger in-window passages that the record does not cite: Synodicon, Synod of Isaac, `cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt` lines 16405-16408 (the bishops are sent "afin que ... les disputes cessassent, les schismes et les divisions n'existassent plus") and Canon XXI lines 17639-17652 ("Le trouble et la confusion règnent dans certains pays ... chacun d'eux s'applique à ravir l'autorité à son profit"). The Synod of Dadisho (424), same file lines 18950-18978, also tells the case against Papa in the bishops' own voice. That is closer to the event than Bar Hebraeus.
Fix: "Rank among our bishops was long unsettled." Add loci for lines 16405-16408 and 17639-17652.

### 4. NON-BLOCKING. syr.force.two-empires-frontier, description, sentence 3: half the dating left out
Record: "Aphrahat wrote in Persia and dated his work by the years of the Persian king."
Source: Aphrahat, Dem. XXII.25, `cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml` lines 28556-28561: "The first ten I wrote in the six hundred and forty-eighth year of the kingdom of Alexander ... And these twelve last I wrote in the six hundred and fifty-fifth year of the kingdom of the Greeks and of the Romans, which is the kingdom of Alexander, and in the thirty-fifth year of the Persian King." He dated all twenty-two by the Greek years. He added the Persian king's year only for the last twelve. The rewrite is not false, but it drops the part that best fits a record about two empires.
Fix: "Aphrahat wrote in Persia. He dated his last discourses both by the Greek years and by the years of the Persian king."

### 5. NON-BLOCKING. syr.force.two-empires-frontier, manifestations[0]: span does not match its own dates
Record: "Nisibis's century of contest: Roman fortress from 298, surrendered in 363". From 298 to 363 is 65 years. The line was in the old text too, and the fixer flagged it under the dates rule. It is not contradicted by a vendored text, so it stays until the project lead rules. Listed here because the line disagrees with itself.
Fix, if the lead allows: "Nisibis's years of contest: Roman fortress from 298, surrendered in 363".

### 6. NON-BLOCKING. syr.force.two-empires-frontier, description, sentence 2: weak locus
Record: "Edessa lay on the Roman side."
The only cited support is Chronicle of Edessa entry 47, `cic/texts/chronicle-of-edessa_cowper.txt` line 137 ("discourses upon the coming of the Huns to the territory of the Romans"). That shows an Edessene writing about Roman land, not that Edessa was Roman. A stronger passage with a source record in this world: Socrates, HE IV.18, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml` lines 13194-13200 ("Events at Edessa ... Edessa in Mesopotamia"), where the Roman emperor Valens acts at Edessa. The sentence is fair; only the locus is thin.
Fix: add a Socrates IV.18 locus.

### 7. NON-BLOCKING. syr.force.rival-movements, sources: locus mislabels a line
The added Ephrem locus reads "Discourses to Hypatius (... the scattered groups of Marcion's followers ...; lines 632, 1205 and 1585)". Line 1585 is not in the Discourses to Hypatius, which end at line 1207 ("THE END OF WRITING THE FIVE DISCOURSES TO HYPATIUS"). It is in volume II, "AGAINST MARCION I." (heading at lines 1538-1539).
Fix: split the locus: "Discourses to Hypatius, lines 632 and 1205; Against Marcion I, line 1585."

### 8. NON-BLOCKING. syr.force.rival-movements and syr.force.yazdegerd-toleration, sources: duplicate source entries
rival-movements now lists syr.source.ephrem-prose-refutations, syr.source.eusebius-historia-ecclesiastica and syr.source.sozomen-historia-ecclesiastica twice each; the Sozomen pair has the same locus "III.16". yazdegerd-toleration lists syr.source.socrates-historia-ecclesiastica twice, both "VII.8". Nothing spoken is wrong. Merging each pair would keep the source list clean.
Fix: fold each old locus into the new exact one and drop the old entry.

### 9. NON-BLOCKING. syr.force.institutional-consolidation, fixer's notes, "Held claims": wrong statement, no over-removal
The notes say: "no vendored text says how the 410 synod bore on them" (the covenant and teacher strands). The 410 canons do touch the covenant order: Chabot's notes to the Synod of Isaac read "Litt. : «le fils de l'alliance»" (synodicon file line 17049) and "Aux : fils de l'alliance" (line 17109, for the "sanctifiés" of the canon at lines 17088-17090). The old manifestation was a false limit ("no internal settlement ... anywhere in the record"), so dropping it was right, and no supported claim was lost. The note should be corrected so the build thread does not rely on it.

### 10. NON-BLOCKING. syr.force.authority-ambiguity-condition (unchanged), description, sentence 6
Record: "The teacher who wrote it in the name of the whole church never names his own rank." Details and fix under "Second read of unchanged records" below.

## Dates to restore

None. Every AD year and span in the old text is still present: "410" (institutional-consolidation, yazdegerd-toleration), "298" and "363" (two-empires-frontier description and manifestations[0]), "399" (yazdegerd-toleration), "in the third century" (rival-movements). Count: 0.

## Rulings on the fixers' unsettled items

- institutional-consolidation, `name` "Resolved Only From Without": policy (the fixer may not change `name`). For the project lead.
- institutional-consolidation, "410": dates rule. Left.
- rival-movements, "in the third century": dates rule. Not contradicted: Socrates I.22 (npnf202 line 4634) "a little before the time of Constantine" fits. Left.
- rival-movements, the "(?)" marks at Ephrem line 1205: RULING, stretch as applied. The Marcionites' fasting rests on a reading the translator marks uncertain, and "gathered" rests on a hypothetical. Supported form: "In Ephrem's day they were still here, in scattered groups. They said they prayed more than Daniel." (finding 2).
- rival-movements, the "whole work" locus: unvoiced; no ruling needed. Non-spoken hygiene only.
- transmission-ongoing, Gennadius as a new source record: policy. For the project lead.
- transmission-ongoing, record-talk in the old loci ("the corpus that survived"): loci are not spoken; no ruling needed.
- two-empires-frontier, "298", "363", "century of contest": dates rule. Left (see finding 5 for the internal mismatch).
- two-empires-frontier, millar unvendored: nothing spoken rests on it alone. Supported as is.
- yazdegerd-toleration, "In 399" and "410": dates rule. Left.
- yazdegerd-toleration, `name` "Formal Toleration (399)": policy. For the project lead.

## Checks on the other changed sentences (no finding)

- institutional-consolidation: "Later tellers say the bishops quarreled over Papa's election as head" (Bar Hebraeus lines 1670-1672 "Oborta inter episcopos occasione electionis ejus dissensione"); "In time they brought charges against him" (lines 1864-1869 "congessere querelas, eumque praeterea criminum turpium accusarunt"); "Marutha, a bishop sent by the Roman emperor" (Socrates VII.8, npnf202 lines 19135-19138 "the Roman emperor thought proper to send Maruthas bishop of Mesopotamia ... on a mission to the king of the Persians"); "brought a letter from the western bishops" (Synodicon lines 16308-16311, a letter written "à leur frère honoré ... Mar Marouta"; line 16761 "la lettre venue du Beit Roumayè"), fair; "The King of Kings ordered our bishops to gather and hear it" (lines 16413-16419); "set the seat of Seleucia and Ctesiphon first" (lines 17716-17717); "new things were done in their generation" (lines 16499-16501, exact). Both manifestations fair.
- rival-movements: "Marcion's followers were here when Bardaisan wrote against them" (Eusebius IV.30, npnf201 lines 26527-26634, heresies "in the region between the rivers, i.e. Mesopotamia", "dialogues against Marcion's followers"); "Mani's new religion rose in Persia, close by us" (Socrates I.22 lines 4574-4575 "withdrawn into the regions of Persia, changed his name, calling himself Manes"); "Later tellers say Mani chose twelve disciples and carried his teaching from Persia into the Roman lands" (Eusebius VII.31 lines 42490-42496, "chose twelve disciples", "from Persia to our part of the world"), fair; "Ephrem answered them in prose and in song" (Prose Refutations; Sozomen III.16 lines 32094-32099), fair. Manifestations fair. Removal of the Rabbula line: warranted. I searched every vendored file named by a syr source record for "rabbul" and "rabul": hits only in the Chronicle of Edessa (lines 145, 161, bishop and builder), Bar Hebraeus (lines 3304-3317, years), Ephrem vol. II note (line 1531) and an editor's note in anf09 (line 1914, on the Gospel, not on Bardaisanites). None tells action against Bardaisanites or Marcionites.
- transmission-ongoing: "Later tellers say his songs still brightened the feasts of the martyrs" (Theodoret IV.26, npnf203 lines 15065-15066 "These songs are still used to enliven the festivals of our victorious martyrs"); "and that he wrote three hundred thousand verses" (Sozomen III.16, npnf202 lines 32070-32071 "It is said that he wrote three hundred thousand verses"); "Far less was kept from others" and "left almost no writings of their own. We hear of them mostly through others" fair. Removal of the manuscript-thread line: warranted; the counts are the editor's (npnf213 introduction), and Gennadius has no source record.
- two-empires-frontier: "Between them lay Nisibis, on the edge of both realms" (Theodoret II.26, npnf203 line 11066 "lies on the confines of the realms of Persia and of Rome"); "given over to Persia" (Socrates III.22, npnf202 line 11697 "giving up also Nisibis"); last sentence fair. Removal of the evacuation of Nisibis: warranted; in the vendored files it is only in the npnf213 editor's introduction (lines 10616, 10833). Removal of the Roman-side "scriptural-transmission shift": warranted (only anf09 editor's note, line 1914, and after 410). Chronicle locus correction confirmed: no Nisibis cession entry (Nisibis appears only at lines 77, 91, 280).
- yazdegerd-toleration: "Later tellers say that at first he too troubled the Christians. Then peace was made between him and the Roman emperor" (Bar Hebraeus lines 2702-2707 "inter Arcadium imperatorem ... et Persarum regem Izdegerdem, qui et ipse persequebatur Christianos, pax inita fuit"); "Through Marutha peace was given back to the Christians" (line 2812 "per ejus adventum pax reddita est Christianis"); "the king let him build churches wherever he wished" (Socrates VII.8 lines 19174-19175, exact sense); the king's men's words (Synodicon lines 16755-16758, exact sense); "The synod of 410 met at the king's order" (lines 16413-16419); "like seeing the dead come to life again" (lines 16421-16422 and 16499 "nous vîmes la reviviscence des morts"). Manifestation on Qayyoma (lines 2693-2700 "episcoporum nemo sese dedere voluit ... Tum ... se devovit Cajumas") and Isaac (line 2840). The removal of "first formal toleration": warranted; no vendored passage says first or formal.

## Second read of unchanged records

Only two records were left unchanged, so both were read: syr.force.authority-ambiguity-condition and syr.force.qyama-commitment.

syr.force.authority-ambiguity-condition: every sentence checked. "Rank among our clergy was a sore point in 344, and again in 410" (Aphrahat Dem. XIV.25, Parisot lines 36243-36247; Canon XXI, Synodicon lines 17639-17652). "Later tellers say ..." and "They say ..." correctly attributed to Bar Hebraeus. "Our letter of 344 grieves that men asked who was senior in ordination, not who feared God" matches Parisot lines 36245-36247 "nec nostro tempore cito reperitur vir qui roget : Quis timet Deum? sed magis : Quis est in ordinatione antiquior ?". Canon XXI sentences supported. One NON-BLOCKING point (finding 10): "The teacher who wrote it in the name of the whole church never names his own rank." Strictly true: I searched Parisot for first-person rank words ("ego ... episcop", "ego sum" with a rank, "nos pastores") and NPNF Aphrahat lines 24000-28700 for "I am a", "from us"; no self-naming. But the same letter speaks as those who ordain: Dem. XIV.25, Parisot lines 36242-36244, "cum sanctam manuum impositionem homines a nobis accipiunt" (when men receive the holy laying on of hands from us), and Dem. XIV.1 (lines 33094-33096) writes as "[nos] episcopi, presbyteri, diaconi". A listener could take the limit to mean he held no office. Suggested added sentence: "Yet the letter speaks for those who lay hands on others."

syr.force.qyama-commitment: every sentence checked. "Its first datable witness is Demonstration 6, from 337": Dem. XXII.25 dates the first ten to year 648; Dem. VII, also among the first ten, speaks to the same order, but Dem. VI stands first in that dated group, so the claim holds. "No text of ours says how much earlier it began": I searched the Doctrine of Addai (no "covenant" hit), the Chronicle of Edessa (none) and the Odes of Solomon (hits only on God's covenant, lines 5060, 7318, not the vowed order). Limit true. Dem. VI.2 and VI.4 (npnf213 lines 25797-25808, 25835-25853) support the manifestations. No finding.

## For the project lead

- The `name` fields of institutional-consolidation ("Resolved Only From Without") and yazdegerd-toleration ("Formal Toleration (399)") keep claims the fixers removed from the spoken text as unsupported. The fixers may not change `name`.
- Whether to add a source record for Gennadius, De viris illustribus (vendored in `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 42119-42170). It would carry the point that Aphrahat's work went under James of Nisibis's name. The file already backs syr.source.jerome-de-viris and syr.source.theodoret-historia-ecclesiastica, but Gennadius is a separate work with no record.
- The span "century of contest" (two-empires-frontier) under the dates rule; see finding 5.
- The Synod of Dadisho (424) in the vendored Synodicon (lines 18950-19000) tells the Papa case in the bishops' own voice, fourteen years past the window. Whether a near-window synod should be voiced as "later tellers" alongside Bar Hebraeus is a policy question.

## For the build thread: same fault elsewhere

- The fixers' notes for this set name no other record with the same fault.
- Observed in passing (outside this set, changed by another part): syr.force.synod-410, description, "The Persian state recognized the church in 410." This is supported in substance by Synodicon lines 16759-16760 ("à qui il a été agréable de l'établir chef de tous les chrétiens de l'Orient"), so it is not the same fault as "first formal toleration". Listed only so the two records' wording can be kept in step.

## What was searched

- Diffs of all five changed records from base `aeb86dcd` to HEAD `db7a083a`, and each record whole in the working tree; the seven fixer notes files.
- Bar Hebraeus vol. III lines 1655-1690, 1855-1880, 2465-2495, 2685-2712, 2800-2845; "rabbul" and "rabul".
- Synodicon (Chabot) lines 16295-16440, 16485-16510, 16745-16765, 17020-17112, 17635-17658, 17705-17725, 18950-19000; "pacte", "alliance", "qeiam", "chorév".
- Socrates/Sozomen (npnf202) lines 4568-4637, 11690-11699, 19125-19182, 32066-32104; "Nisibis", "Edessa".
- Eusebius (npnf201) lines 26518-26640, 42430-42498.
- Theodoret, Jerome, Gennadius (npnf203) lines 11063-11068, 15052-15068, 41536-41545; "Nisibis".
- Aphrahat (npnf213) lines 25795-25855, 28552-28562; "Nisibis" across the volume; Parisot lines 33090-33115, 36232-36292; first-person rank words.
- Ephrem Prose Refutations (Mitchell) lines 632, 991, 1205, 1585, and all section headings to line 1600.
- Chronicle of Edessa: "Nisib", "Jovian", "Persian", "covenant"; Doctrine of Addai and Odes of Solomon: "covenant".
- The list of vendored files named by every `records/syr/source/` record, for the Rabbula search.
- `records/worlds/syr.yaml` for the window (200 to 410); `use_note` presence across `records/syr/`.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit e6f81dc3), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Dates listed to restore were put back as they stood before the pass, except where the fixer's notes say why not; whether such dates may be voiced is the project lead's open question, carried in this world's Open Gaps entry 70. Each record's notes file in `records_full_read_2026-12-20/syr/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in entry 70. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
