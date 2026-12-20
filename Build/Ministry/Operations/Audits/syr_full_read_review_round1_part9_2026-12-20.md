# syr full-read fix pass: independent review, round 1, part 9 (figure records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-syr`, HEAD `db7a083a2f9438d62af45883f0d5cc57f0918f46`, base `aeb86dcdc943a4d5455c239d1f830b43865761d9`.

VERDICT: REVISE. Blocking 2 (1 in a changed record, 1 in an unchanged record on second read). Non-blocking 2. Dates to restore 0.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| syr.figure.bardaisan | 1 (`bridge_line`); Sozomen locus added | Pass |
| syr.figure.marutha | 1 (`bridge_line`, readability only); Synodicon locus added; build body removed | Pass |
| syr.figure.papa-bar-aggai | 2 (`bridge_line`); Synodicon locus extended | Pass, with one non-blocking locus finding (N1) |
| syr.figure.rabbula | 1 (`bridge_line`); two loci added; build body removed | Revise (B1) |

Front matter, all four: no confidence mark changed (diff shows no change to `confidence`). Bodies are now empty in all four. Figure records in syr carry no `use_note` block at all (checked: `grep -l use_note records/syr/figure/*.md` finds none), so the `use_note.status`, `means` and `not_for` checks do not apply. No record-talk word from the brief's list appears in any changed `bridge_line`. No "modern", modern scholar's name or post-window year appears in a changed spoken field.

## Findings

### B1. BLOCKING. syr.figure.rabbula, `bridge_line`

Words: "the bishop just past this world's horizon, who bade every church read the Gospels set apart, not our one woven Gospel".

Source: the only vendored witness to Rabbula's rule is Hogg's introduction to the Arabic Diatessaron, section 16, `cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml`, lines 1916-1920: "A few years earlier Rabbula, Bishop of Edessa (d. 435), had said: “Let the presbyters and deacons give heed that in all the churches there be provided and read a copy of the Distinct Gospel,” i.e., not the harmonized or mixed gospel. But obviously these men were trying to suppress traditional practice". The rule names only what is to be provided and read. The contrast "i.e., not the harmonized or mixed gospel" is Hogg's gloss, and "trying to suppress" is Hogg's judgment.

Why: "not our one woven Gospel" voices the modern translator's gloss as part of what Rabbula bade. That is an added contrast link and a misattribution (an editor's note voiced as the ancient author's word). It also departs from the world's own handling of the same passage: syr.contested.diatessaron-name, `held_against`, lines 39-40: "Rabbula's canon, a few years earlier, orders the Distinct Gospel read in all the churches; the phrase mixed gospel there is Hogg's own gloss, not Rabbula's word". And syr.force.transmission-ending, `description`, line 46, voices only "ruled that the Distinct Gospel be provided and read in all the churches". The fixer flagged the gloss under "Not settled" but kept it in the spoken line. "every church" for "in all the churches" is close enough; the rule is a bishop's canon to his own clergy, so "the churches" is the truer scope.

Minimal fix: "the bishop just past this world's horizon, who bade the churches provide and read the Distinct Gospel, the Gospels set apart".

### B2. BLOCKING. syr.figure.jacob-of-nisibis (unchanged), `bridge_line`

Words: "the bishop the besieged city remembered praying on its walls".

Source: the prayer on the wall is told by Theodoret, a later Greek historian, HE II.26 (II.30 in NPNF), `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 11171-11177: "besought the divine Jacobus to mount the wall ... So the divine man consented and climbed up into a tower ... On his prayer followed clouds of mosquitoes and gnats". The city's own witness, Ephrem's Nisibene Hymns, does not tell it. The editor says so: `cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml`, lines 12141-12146: the two supernatural incidents, including "the plague of insects sent in answer to Jacob’s ... prayer", are "neither of which is affirmed or even hinted at by Ephraim". The world's own story record says the same: syr.story.jacob-deliverance, `telling`, line 53: "Ephrem's hymns sing that Nisibis was saved when it was besieged. They say nothing of gnats. The story of Jacob's prayer is a tale told of the siege, and Ephrem does not sing it."

Why: "the besieged city remembered" voices a later outside teller's story as the city's own memory. That is a misattribution (later historian must be later tellers), and it contradicts the world's own story record. The fixer's note ruled that "remembered" keeps it as what later tellers say; it does not, because the subject of "remembered" is the city.

Minimal fix: "the bishop whom later tellers remember praying on the wall of the besieged city".

### N1. NON-BLOCKING. syr.figure.papa-bar-aggai, `sources` (Synodicon locus); the fixer's note for the same

Words (locus): "the same synod tells of rebel bishops who would have no head and were rebuked by Mar Papa, lines 18885-18900".

Source: `cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt`. "ne veulent plus avoir de chef, ni de directeur" is at line 18882, outside the cited range, and it is Dadisho's own complaint about the rebels of his day ("Vous avez tous appris ... comment J'ai été délivré", lines 18883-18884). The bishops rebuked by Papa are a different group, told in Agapit's reading: "d'évèques rebelles et indociles qui, à cause de leur conduite honteuse, avaient reçu une réprimande sévère du ... fidèle Mar Papa" (lines 18898-18900). The locus joins the two.

Why non-blocking: the spoken `bridge_line` ("the bishop whose headship other bishops of the East fought in his own lifetime, as later tellers say. It is a sign our order of bishops was real, and not yet settled.") stands without it. It stands on the deposition by Miles and others "Alors qu'ils n'avaient pas le droit de se faire juges" (lines 18955-18960), on Bar Hebraeus vol. III entry 10 (dissension at his election and the complaints, `barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt`, lines 1672-1676 and 1864-1872), and on entry 11, "Papa adhuc vivente, ab episcopis qui ab isto recesserant ordinatum fuisse" (lines 2060-2063). The locus is still a misreading a later auditor would follow.

Minimal fix (locus): "the same synod tells of rebel bishops rebuked by Mar Papa, lines 18892-18900". Optionally add the Bar Hebraeus entry 11 locus (lines 2058-2063), which is the strongest support for "headship ... fought".

### N2. NON-BLOCKING. syr.figure.simeon-bar-sabbae (unchanged), `bridge_line`

Words: "and who urged his clergy on as they died before him".

Source: Sozomen II.10, `npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 28996-29000: "a hundred other prisoners ... Symeon beheld their execution, and last of all he was put to death. Amongst these victims were bishops, presbyters, and other clergy of different grades"; lines 29007-29008 "Symeon, standing by those who were to be slain, exhorted them to constancy". Only two are named as "two aged presbyters of his own church" (lines 29020-29021).

Why: "his clergy" makes all the hundred his own clergy; the text says they included bishops and clergy of different grades. Fair as synthesis; could be truer.

Minimal fix: "and who urged on the clergy who died before him".

## Dates to restore

None. The diffs change no AD year or span. Marutha's `bridge_line` keeps "410". Rabbula's removed body held "(411-435)", but it was build commentary; `names` and `dates` still carry 411-435 and 435.

## Rulings on the fixers' unsettled items

- syr.figure.bardaisan, `dates.floruit` (court of Abgar VIII; Julius Africanus met him there, 195) and `dates.died` '222': `dates` is not a spoken field (`engine/m1/spoken_fields.py`, lines 152-155, lists only `names` and `bridge_line` for a figure). Policy: for the project lead. Confirmed the court rests only on editors' notes in vendored syr files (McGiffert, npnf201 lines 9460-9461 and 26529-26531; Neander via the ANF note, anf08 lines 68960-68962).
- syr.figure.bardaisan, `dates.born` 154: dates rule; stays. The Chronicle line 49 gives "The year 465 ... Bardesanes was born", with "154 A.D." as the translator's gloss.
- syr.figure.marutha, "410" in `bridge_line` and `dates.floruit`: dates rule; stays. For the project lead.
- syr.figure.marutha, `names` "fl. c. 399-410s": `names` is spoken as a participant label. Socrates VII.8 places Maruthas under "Isdigerdes" (npnf202, line 19160, "When Isdigerdes—for that was the king’s name") and the Synodicon at the synod of Isaac. The span rests on the standard dating of Yazdegerd's reign. Dates rule; stays; for the project lead.
- syr.figure.marutha, `dates.died` "early fifth century": not spoken. For the project lead.
- syr.figure.papa-bar-aggai, `dates.floruit` see and turn-of-the-century wording: not spoken. For the project lead.
- syr.figure.papa-bar-aggai, ordination year and "sixty-nine years": dates rule; left in the locus. For the project lead.
- syr.figure.rabbula, "not our one woven Gospel" resting on Hogg's gloss: concerns a spoken sentence. Ruling: STRETCH (editor's gloss voiced as Rabbula's word). See B1 for passage and rewording.
- syr.figure.rabbula, `dates.floruit` "traditionally credited with ... the suppression of the remaining Bardaisanite and Marcionite communities": not spoken. No syr-registered vendored text supports it; Marcionites not found (searched anf09, npnf202, npnf203, chronicle-of-edessa for Rabbula/Rabula with Marcion). For the project lead and the build thread.
- syr.figure.rabbula, 411-435 / 435: dates rule; stays.
- syr.figure.rabbula, `voice: analytic` on an emic record: schema question. For the project lead.

## Second read of unchanged records

Read three: syr.figure.jacob-of-nisibis, syr.figure.simeon-bar-sabbae, syr.figure.ephrem. Chosen for specific historical claims in the `bridge_line` (a siege miracle, a martyrdom scene, a last-year claim).

- syr.figure.jacob-of-nisibis: B2.
- syr.figure.simeon-bar-sabbae: "the bishop who told the king he would not worship the sun" is supported (Sozomen II.10, npnf202 lines 28992-28994, "had reasoned most nobly with Sapor ... a determination never to worship either the king or the sun"). Second clause: N2.
- syr.figure.ephrem: "the deacon-poet" supported (Palladius XL, `palladius_lausiac-history_clarke1918.txt` line 471, "Ephraim, the deacon of the Church of Edessa"). "who taught the faith by singing it" fair (Theodoret IV.26, npnf203 lines 15063-15066). "spent his last year nursing famine victims" supported (same Palladius line: "nursed the sufferers from the famine ... when the year was completed ... he entered his own cell and died after a month"). No finding.

The unchanged records syr.figure.aphrahat, syr.figure.ephrem, syr.figure.jacob-of-nisibis and syr.figure.tatian keep build-commentary bodies. They were not changed in this pass, so the empty-body rule does not reach them.

## For the project lead

- Whether an AD year may be voiced when only an editor's or standard chronology gives it (Marutha "410" and "fl. c. 399-410s"; Rabbula "411-435"; Bardaisan "154-222"; Papa's ordination year). Left as before this pass.
- Bardaisan's court and Julius Africanus in `dates.floruit` rest only on editors' notes; the fixer suggests a source record for `patrologia-syriaca_pars1-t2` (Nau's preface).
- Rabbula's canons (Overbeck) are vendored only as Hogg's quotation; the fixer suggests vendoring them with a source record.
- `voice: analytic` on syr.figure.rabbula, an emic record.

## For the build thread: same fault elsewhere

- The fixers' notes for this set name no other record with the same fault.
- Reviewer's own observation: syr.figure.jacob-of-nisibis `dates.floruit` (not spoken) says "the city's remembered intercessor in the Persian siege tradition"; the same attribution issue as B2, in a build field.

## What was searched

- Diffs of all four changed records between base and HEAD; each record read whole; each notes file read whole.
- Sozomen III.16 and III.6 (npnf202 lines 32072-32084, 31058-31066); Eusebius IV.30 and McGiffert's notes (npnf201 lines 9455-9464, 26519-26535); Book of the Laws of Countries and its notes (anf08 lines 68955-68970, 69030-69045); Ephrem, Prose Refutations (lines 582-586, 624-628).
- Bardaisan/Bardesanes/Bardasanes across anf06, anf08, npnf201, npnf202, npnf203, npnf208, npnf213, addai_doctrine-of-addai.txt, chronicle-of-edessa_cowper.txt, for court or Abgar: only editors' notes place him at court.
- Socrates VII.8 (npnf202 lines 19128-19182); Synodicon, Synod of Isaac (lines 16222-16236, 16410-16420) and Synod of Dadisho (lines 18870-18962).
- Bar Hebraeus vol. III entries 10 and 11 (lines 1666-1682, 1862-1886, 1964-1974, 2055-2066).
- Chronicle of Edessa entries 51 and 59 (lines 143-147, 159-162); Hogg's introduction section 16 (anf09 lines 1895-1930); "Mepharr", "Distinct Gospel", "separated gospel", "Mhallete" across anf08, anf09, npnf2 files, addai, chronicle-of-edessa and Bar Hebraeus vol. III: only anf09 line 1919.
- Theodoret II.26 (npnf203 lines 11160-11180); Gwynn's introduction on the sieges (npnf213 lines 11976-11996, 12138-12150); "Jacob" in npnf213 from line 12900 on.
- Sozomen II.10 (npnf202 lines 28986-29022); Palladius XL (line 471).
- World records for consistency: syr.contested.papa-primacy, syr.contested.diatessaron-name, syr.contested.rabbula-peshitta, syr.gravity.authority-ambiguity, syr.force.authority-ambiguity-condition, syr.force.institutional-consolidation, syr.force.synod-410, syr.force.yazdegerd-toleration, syr.force.transmission-ending, syr.term.ewangeliyon-da-mhallete, syr.term.madrasha, syr.story.jacob-deliverance, syr.quote.theodoret-gnats, syr.core.syriac.
- `engine/m1/spoken_fields.py` for which figure fields are spoken.
- Not checked: Jerome's De viris notice on Ephrem's death; the Nisibene Hymns' full text line by line for any oblique mention of Jacob's prayer (searched by name from line 12900 on only).


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit e6f81dc3), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Dates listed to restore were put back as they stood before the pass, except where the fixer's notes say why not; whether such dates may be voiced is the project lead's open question, carried in this world's Open Gaps entry 70. Each record's notes file in `records_full_read_2026-12-20/syr/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in entry 70. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
