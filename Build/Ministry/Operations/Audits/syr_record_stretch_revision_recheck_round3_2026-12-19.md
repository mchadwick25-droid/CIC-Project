Review round 3 (final, targeted recheck), syr record stretch revision, 2026-12-19

Reviewer: independent Opus review, round 3 (final), targeted recheck of the diff from 0c7ddcc7 to a1d43e03

VERDICT: REVISE (2 blocking, 5 non-blocking)

Scope: `git diff 0c7ddcc7 a1d43e03 -- records/syr` (same as the syr part of `/home/claude/work/review/round3.diff`). Changed files: syr.dw.adam-grace, syr.dw.authority-lived, syr.dw.gospel-harmony, syr.dw.outsiders-empire, syr.dw.unsettled, syr.gravity.covenant-life, syr.term.catholicos, syr.term.qyama, syr.source.synodicon-orientale-chabot. Each was read whole after reading the hunks. Both blocking findings come from the one-sentence join (item B): in each, the join changed what the sentence claims, though the separate sentences were sound. Both fixes are one-clause wording changes that restore the round 2 meaning.

## Per-item table

| Item | Record | Checked against | Result |
|---|---|---|---|
| A (round 2 note 1) | syr.term.qyama `senses.informational` | Round 2 finding 1 fix text; Hallock Dem. VII §20, `cic/texts/aphrahat_demonstrations-2-7_hallock1932.txt` line 57 | Applied word for word. Sound. The parallel line in syr.gravity.covenant-life was not brought into line (finding 7a). |
| A (round 2 note 2) | syr.dw.gospel-harmony `positions[0]`, `use_note.means` | Round 2 finding 2 fix text; `cic/texts/addai_doctrine-of-addai.txt` lines 65, 79 | Applied word for word (means then joined, see B). Now agrees with `text`. Sound. |
| A (round 2 note 3) | syr.source.synodicon-orientale-chabot `work` | Round 2 finding 3 fix text; loci in syr.term.catholicos | Applied word for word. Sound. |
| B | syr.dw.adam-grace `use_note.means` | npnf213 lines 27997-28020 (Dem. XXII §1-2), 24601-24668 (Dem. I §2-4); Hallock line 38-40 (Dem. VII §1-3); npnf213 lines 22391-22410, 22587-22591, 23653-23654 (On Our Lord) | All four attributions hold. No new claim. Sound. |
| B | syr.dw.authority-lived `use_note.means` | Old three sentences | Shape only. Sound. |
| B | syr.dw.gospel-harmony `use_note.means` | Old two sentences; Addai line 79 | Shape only. Sound. |
| B | syr.dw.outsiders-empire `use_note.means` | Chronicle of Edessa (Cowper) whole file; Bardaisan locus; Sozomen II.9 locus | FAILS: the joined sentence makes the chronicle the teller of two things it does not tell (finding 1). BLOCKING. |
| B | syr.dw.unsettled `use_note.means` | Old three sentences | Shape only (colon). Sound. |
| B | syr.gravity.covenant-life `use_note.means` | Old two sentences; Hallock line 57 | FAILS: "whose" now attaches to "our church" (finding 2). BLOCKING. |
| B | syr.term.catholicos `use_note.means` | Old two sentences | Shape only; "while" adds a contrast already implied. Sound (see E). |
| B | syr.term.qyama `use_note.means` | Old two sentences | Shape only. Sound. |
| C | syr.dw.unsettled `text` | Dem. XXI.1-3 locus (npnf213 27415-27470); the syr world's vendored source list | A scoped limit ("In our writings"), true as tested. No vendored syr source is written by a Jewish author. Sound. |
| C | syr.dw.gospel-harmony `use_note.not_for[1]` | Old line | "written reports" for "records": same bar. Sound. |
| C | syr.dw.gospel-harmony `use_note.not_for[3]` | Old line; Addai line 65 and note 62 (line 219) | Same bar as before. The bar conflicts with the record's own `text` and with Addai (finding 4). Non-blocking. The conflict was already there and the reword did not cause it. |
| D | syr.dw.adam-grace `use_note.not_for` | Old 5 lines | Nothing lost: both bars are kept in the merged line. The merge left a blank line in the list (finding 7b). |
| E(1) | syr.term.catholicos `plain_meaning`, `quick_meaning`, `use_note.means`, `senses.translational` | Chabot lines 16153-16172, 16236-16237, 16752-16768, 17186-17192 | True to the cited loci. "the writings we keep" and "the word is in use" no longer claim the acts as our own voice. Sound. |
| E(2) | syr.term.catholicos, syr.dw.unsettled, syr.dw.authority-lived, and the Chabot source record | Shelf row `synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902--synod-of-mar-isaac-410-for-syriac-edessa-nisibis` (role: context), `cic/corpus-map/syriac-edessa-nisibis.yaml` lines 5636-5650 | Three places still treat the 410 acts as this community's own. All are non-blocking (findings 3, 5 and 6 below). authority-lived does not speak of 410 and is sound. |
| E(3) | "first appears in 410" | Every vendored file named by a syr source record (see What was searched) | Safe as tested. Every use of the title for a pre-410 head is either in a modern editor's apparatus or in a text that its own editor dates after 410. Details under What was searched. |
| F | (alx only) | n/a | n/a |

## Findings

1. syr.dw.outsiders-empire, `use_note.means`. BLOCKING (re-attribution).
   Record now: "We say a later chronicle of our city tells of a church lost in the great flood, that Christians met on the first day of the week in many lands, and that in Persia our bishop Symeon was charged with being a friend of Rome's Caesar."
   Before (0c7ddcc7): "We say a later chronicle of our city tells of a church lost in the great flood. Christians met on the first day of the week in many lands. In Persia, our bishop Symeon was charged with being a friend of Rome's Caesar."
   Source: `cic/texts/chronicle-of-edessa_cowper.txt`. The year-513 entry (line 53) is the only passage cited: "And they destroyed the temple of the church of the Christians." A search of the whole file (402 lines) for "Sime", "Syme", "first day", "Sunday", "Persia", "Caesar", "Shapur", "Sapor" finds no first-day meetings and no Symeon (the only Simeon is Simeon Stylites, line 181, year 771). The first-day claim rests on the Book of the Laws (`cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml` lines 68966-68990, cited). The Symeon charge rests on Sozomen II.9 (`cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml` lines 28873-28915, cited), which `text` voices as "Later tellers say the Magi and the Jews accused Symeon".
   Why it fails: in "tells of A, that B, and that C", the two that-clauses are joined to "of A" as further things the chronicle tells. The sentence now credits the city chronicle with Bardaisan's and Sozomen's claims. The old three sentences did not. The voice could tell a participant that our city's chronicle records Symeon's trial, which it does not.
   Minimal fix (one sentence; it names each teller as `text` already does, and adds no claim): "We say a later chronicle of our city tells of a church lost in the great flood, Bardaisan speaks of Christians meeting on the first day of the week in many lands, and later tellers say that in Persia our bishop Symeon was charged with being a friend of Rome's Caesar."

2. syr.gravity.covenant-life, `use_note.means`. BLOCKING (scope widened).
   Record now: "The covenant is a vowed way of life in our church, whose men took no wives and whose virgins did not marry, as Aphrahat tells it."
   Before: "The covenant is a vowed way of life in our church. Its men took no wives, and its virgins did not marry, as Aphrahat tells it."
   Source: Hallock Dem. VII §20 (`cic/texts/aphrahat_demonstrations-2-7_hallock1932.txt` line 57): "He who sets his heart upon the natural state of fellowship (i.e. in matrimony), let him become united before baptism". Aphrahat writes to "my beloved solitaries, who do not take wives" (Dem. VI.4, npnf213 lines 25835-25853, cited in syr.term.qyama).
   Why it fails: "whose" follows "our church," and the nearest antecedent is "our church". Read that way, the sentence says the men of our church took no wives. That claims a universality the cited Aphrahat contradicts: he tells those who want marriage to marry before baptism. The old "Its" pointed back to the covenant.
   Minimal fix (one sentence, the old claim): "The covenant is a vowed way of life in our church; its men took no wives, and its virgins did not marry, as Aphrahat tells it." If the gate rejects a semicolon: "The covenant, a vowed way of life in our church, was men who took no wives and virgins who did not marry, as Aphrahat tells it."

3. syr.term.catholicos, `use_note.not_for[0]`. NON-BLOCKING (E2).
   Record: "a claim that Catholicos was our own title for the Persian church's head before 410"
   Shelf row (`cic/corpus-map/syriac-edessa-nisibis.yaml` lines 5642-5646): "role: context ... The synod is the Persian church's, east of the border, and it closes the Edessa-Nisibis story's window from outside."
   Why: the guard bars the claim only "before 410", so it still implies that from 410 the title was "our own". The revision removed that implication from `senses.translational` ("From the synod of 410, the word is ours" became "the word is in use"). This guard was not changed to match. It bars a claim and makes none, so it misleads little.
   Fix: "a claim that Catholicos was a title of the Persian church's head before 410, other than in later tellers"

4. syr.dw.gospel-harmony, `use_note.not_for[3]`. NON-BLOCKING (C).
   Record: "a claim about what the harmony was called in Syriac in our own years" (before: "a source for the Syriac name of the harmony in our own years").
   Source: `cic/texts/addai_doctrine-of-addai.txt` line 65: "to the reading of the Old and New Testament, of the Diatessaron"; note 62 at line 219: "In the text of Cureton is Ditornon ... he is disposed to think that the word ought to be Diatessaron. The reading of the St. Petersburgh MS., as we see, confirms Dr. Cureton's supposition." The file header dates the Syriac text "c. 4th-5th c.". The record's own `text` voices "the reading of the Old and New Testament, of the Diatessaron."
   Why: the vendored Syriac story inside the window, as its translator reads the manuscripts, names the harmony "Diatessaron", and `text` says so. A flat bar on any claim about its Syriac name sits against both. The old wording had the same tension, so the reword did not cause it. If the guard is meant to bar a later name, such as one known only from later writers, it should say so.
   Fix: "a claim about any Syriac name for the harmony in our own years beyond the word our story of Addai uses"

5. syr.dw.unsettled, `positions[0]` and `use_note.means`. NON-BLOCKING (E2).
   Record: "rank among our clergy was a sore point in the sage's letter of 344, and again at the synod of 410"; means: "rank among our clergy was a sore point in 344 and again in 410".
   Shelf row as in finding 3 (role: context; the synod is the Persian church's and closes the window "from outside"). Chabot Canon XXI (lines 17640-17647): "Le trouble et la confusion règnent dans certains pays".
   Why: "our clergy" at the 410 synod takes the Persian synod's clergy as this community's own. `text` says it without the possessive ("Rank among the clergy was a sore point ... In 410, at the very end of our years, a synod met"), so the record is not consistent with itself. The 344 half is sound: Aphrahat is a tradition voice of this world on the shelf map.
   Fix: in both fields, "rank among the clergy" in place of "rank among our clergy".

6. syr.source.synodicon-orientale-chabot, `confidence.divergence_note`. NON-BLOCKING (E2; not changed in this diff).
   Record: "The acts of the synod of Isaac (410) are the Persian church's own, from the last year of this world's window ... The later synods in the same collection (Dadisho, 424, and after) are outside the window and are not this world's own voice."
   Shelf row as in finding 3.
   Why: setting the later synods apart as "not this world's own voice" implies the 410 acts are. The shelf ruling says the opposite (context, "from outside"). This is not a spoken field, and it was cleared in round 2, but it is the one place in the syr records that still states the claim the catholicos rewording removed. The record also has no `shelf_row` field. The alx Contra Gentes source record gained one in this diff.
   Fix: "... are outside the window. The acts of 410 stand at its edge, as the Persian church's, and are read as context, not as this world's own voice." Add `shelf_row: synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902--synod-of-mar-isaac-410-for-syriac-edessa-nisibis` if the schema expects it.

7. syr.gravity.covenant-life `manifestations[1]`, and syr.dw.adam-grace `use_note.not_for`. NON-BLOCKING (consistency and format).
   (a) covenant-life: "the preachers of the church, who spoke before baptism to those who chose to stay unwed and holy". Hallock line 57: "it is fitting for the sounders of trumpets, the preachers of the Church, to warn ... before baptism". Round 2 finding 1 changed the same reading in syr.term.qyama from reported practice to what Aphrahat says is fitting. This line still reports it as practice. Fix: "the preachers of the church, who Aphrahat says should speak before baptism to those who choose to stay unwed and holy".
   (b) adam-grace: the merge left an empty line between the second and third `not_for` items (diff line 156). The front matter still parses as 4 items (checked with a YAML load). Fix: delete the empty line.

## What was searched

- Diff: `git diff 0c7ddcc7 a1d43e03 -- records/syr`. Read whole: the nine syr files above. Read: the round 2 syr recheck and its disposition.
- Loci opened: npnf213 27997-28020, 24601-24668, 22391-22410, 22587-22591, 23653-23654, 12484-12492, 13198-13206, 13328-13336; Hallock lines 38-40 and 57; Addai lines 60-65 and 219 and the file header; Chronicle of Edessa (Cowper) line 53 and a whole-file search as in finding 1; Chabot lines 1-10, 16190-16200, and every "catholic" hit before line 16200; the shelf map row at `cic/corpus-map/syriac-edessa-nisibis.yaml` lines 5636-5650, and the roles of the Aphrahat, Sozomen, Bar Hebraeus and Chronicle rows.
- E(3) search: I listed every `kind: vendored` record in `records/syr/source/` and the `cic/texts/` file each names. That is 19 files: anf08 (Edessa-Syriac), the Hallock file, the Parisot file, `patrologia-syriaca_pars1-t2-aphrahat-dem23-bardesanes-liber-legum-regionum-syr-lat_parisot-nau-kmosko1907.txt`, npnf213, Bar Hebraeus vol. 3, npnf208 (Basil), Cowper, anf09, Addai, the Ephrem prose refutations, npnf201, npnf203, the Harris Odes file, the Clarke Palladius file, the Budge Palladius file, npnf202, Chabot and anf02. Each was searched case-insensitively for `catholic(os|us|i |o |um|orum|on)|catholique|katholikos|catholicat` (Patrologia Syriaca: for "catholic"). Results:
  - No hit in anf08, Hallock, Cowper, anf09, Addai, the Ephrem refutations, Harris or anf02.
  - Parisot: front matter only (lines 105-4238), about the Catholic Institute, catholic writers and the Chaldean liturgy. None is in Aphrahat's text.
  - npnf213: only in Gwynn's modern introduction (lines 12489, 13202, 13333-13349, 13527, 13547). Line 13202 quotes Bar Hebraeus ("in the time of Papas the Catholicus"), whom the record already voices as a later teller.
  - npnf201 lines 67098-67101 and npnf203 line 7245: the Roman fiscal officer (catholicus, "Procurator"), not a bishop. npnf208, npnf202 and Budge: modern Latin or French "catholic" in the sense of orthodox or a university name.
  - Bar Hebraeus: a 13th-century chronicle, already voiced as later.
  - Chabot: the earliest synodal text is the 410 acts (16074 on). The earlier hits (1001-1456) are Chabot's own table of contents and notes on later synods and letters.
  - Patrologia Syriaca: Kmosko's preface (57238-58233) uses the title freely as a modern scholar. In the older Martyrium of Simeon (lines 60695-63959) the Latin has no "catholic". Kmosko dates its collection before 407 (lines 58747-58750: "terminus igitur recentissimus ... annus 407 est"). The Narratio (from line 63960) calls Simeon "catholicus" (63997, 67114, 70601, 74322, 74862, 75025). Kmosko dates the Narratio after the death of bishop Saumai, whose act he dates 428/9 (lines 58844-58848), and "probabile autem est ea ante initium saeculi VI conscripta esse". The Nestorian breviary at 59802 is later still.
  - Not searched: the OCR'd Syriac script in the Parisot, Patrologia Syriaca and Chabot files. It is too garbled to search reliably. The Latin and French translations beside it were searched instead.
- YAML: the adam-grace and catholicos front matter were loaded with PyYAML (adam-grace `not_for` has 4 items).

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).

## Disposition

Written by the build thread after the recheck, 2026-12-19. This was the third and last round the process allows. Two blocking findings, both in `use_note.means` lines that the build thread had joined into one sentence for the use-note gate; the joins, not the sources, caused them.

- Finding 1 (syr.dw.outsiders-empire): the line went back to the three statements round 2 cleared, word for word, joined by semicolons: "We say a later chronicle of our city tells of a church lost in the great flood; Christians met on the first day of the week in many lands; and in Persia our bishop Symeon was charged with being a friend of Rome's Caesar." The reviewer's own fix, which names Bardaisan and the later tellers, was not used, because it adds attributions to this line that no round has read.
- Finding 2 (syr.gravity.covenant-life): the reviewer's semicolon wording was applied as worded. It is the round 2 wording with a semicolon.
- Findings 3, 4, 5, 6 and 7 (non-blocking) were applied as the reviewer worded them: the catholicos guard line, the gospel-harmony guard line, "the clergy" for "our clergy" in syr.dw.unsettled, the divergence note of the Chabot source record, the covenant-life manifestation, and the stray blank line. The `shelf_row` the reviewer mentions under finding 6 was not added: no syr source record carries one yet (that migration is waived as `m9:shelf-row/syr`), and adding one row alone would start it here.

After this round, a test that pins the count of long quotations inside non-quote records found three new ones in these records (eight or more quoted words from an old translation). Each was put in the world's own words with the same claim and the same locus: syr.term.qyama plain_meaning (the quotation now keeps only "sons of a covenant"), syr.gravity.covenant-life description ("his beloved solitaries, who do not take wives", unquoted), and syr.dw.outsiders-empire text ("the waters destroyed the temple of the church of the Christians", unquoted). No reviewer has read those three rewordings.

No fourth round was run; the process does not allow one. The two blocking lines now carry wording a reviewer has read: round 2's for the first, round 3's for the second. Whether that closes them is the project lead's call, and the draft PR says so. The other syr records stand at Cleared review.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
