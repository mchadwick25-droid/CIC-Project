# syr full-read fix pass: independent review, round 1, part 5

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, HEAD `db7a083a2f9438d62af45883f0d5cc57f0918f46`, base `aeb86dcdc943a4d5455c239d1f830b43865761d9`.
Set: six changed records (list `syr_RS5_changed.txt`); the unchanged list `syr_RS5_unchanged.txt` is empty.

VERDICT: REVISE. 2 blocking, 4 non-blocking. 1 date to restore. 6 rulings on unsettled items.

| Record | Sentences changed | Result |
|---|---|---|
| syr.gravity.persecution-endurance | 2 (1 removed, 1 rewritten) | Pass. Non-blocking finding 3; one date to restore |
| syr.gravity.raza-shrara-method | 7 (1 held) | Pass. Non-blocking finding 4 |
| syr.term.anti-jewish-polemic | 1 | Pass. Non-blocking finding 5 |
| syr.term.madrasha | 4 | Pass. No finding |
| syr.term.raza-shrara | 4 | REVISE. Blocking finding 1 |
| syr.term.tahwyata | 3 | REVISE. Blocking finding 2; non-blocking finding 6 |

All six: no confidence mark changed; `use_note.status` is provisional in all six; body empty in the five non-quote records (checked the file ends); `use_note.means` one sentence in each; `not_for` three lines in each. Every added locus names a source record that exists under `records/syr/source/`.

## Findings

### 1. BLOCKING. syr.term.raza-shrara, `senses.translational` (card-page spoken field, rewritten in this pass)
Words: "The modern word ''symbol'' is the false friend here."
The field was rewritten in this pass and kept this sentence. Under this world's addendum, the word "modern" in an emic spoken field is a gate failure. `senses.translational` is a spoken field (engine/m1/spoken_fields.py, line 109: "senses.translational": SpokenField("card-page", ...)).
Fix: "The word 'symbol' as people use it today is the false friend here."

### 2. BLOCKING. syr.term.tahwyata, `senses.evidential` s2 (rewritten in this pass)
Words: "Ten of the twenty-three exist in public-domain English, and the first twenty-two can all be read in Parisot's public-domain Latin; beyond these, modern copyrighted translations are consulted but never voiced verbatim."
The new sentence keeps a false limit. It implies the twenty-third piece is open only through copyrighted translations. Demonstration XXIII is vendored in Parisot's public-domain Latin: `cic/texts/patrologia-syriaca_pars1-t2-aphrahat-dem23-bardesanes-liber-legum-regionum-syr-lat_parisot-nau-kmosko1907.txt`, header line 9 ("Aphrahat, Demonstration 23 (De acino), Syriac with Parisot's Latin"), line 247 "DEMONSTRATIO XXIII", line 8137 "Explicit Demonstratio de Acino"; header line 5 "Rights: Public Domain (pd-us-by-date: published 1907)". The world's own source record names this file: `records/syr/source/syr.source.aphrahat-demonstrations-parisot.md`, lines 58-60 ("Demonstration XXIII (De acino) is not in this file. It is in cic/texts/patrologia-syriaca_pars1-t2-...").
Fix: "Ten of the twenty-three exist in public-domain English, and all twenty-three can be read in Parisot's public-domain Latin. Modern copyrighted translations are consulted but never voiced verbatim." Add a locus for XXIII (tomus II, lines 247-8137) to `sources`.
(This field is card-only, not voiced. It is blocking because the rewritten sentence states a limit a vendored text contradicts.)

### 3. NON-BLOCKING. syr.gravity.persecution-endurance, `manifestations[2]`
OLD: "the years without a head". NEW: "the time when the bishops set no head over themselves".
The new words are true (Bar Hebraeus, Chronicon Ecclesiasticum III, `cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt`, lines 2485-2487: "Turn episcopi caput sibi constituere practermiserunt, eo quod illi quos adhuc constituerant omnes occisi fuissent"). But the change is thinner than the text allows. Bar Hebraeus's next entry gives the end of the gap in his own words: lines 2577-2582, "Cum autem impius Julianus ... interiisset ... jussitque dirutas in Perside ecclesias restitui. Turn episcopi congregati Tamuzam elegerunt atque catholicum ordinarunt." Sister records already voice this: syr.gravity.authority-ambiguity line 71 ("until after Julian died"). Two records now tell the same gap at two lengths. See also "Dates to restore".
Fix: "the martyr memory: Simeon and his clergy, the named bishops, and the time when the bishops set no head over themselves, until after Julian died". Add lines 2577-2588 to the Bar Hebraeus locus.

### 4. NON-BLOCKING. syr.gravity.raza-shrara-method, `manifestations[1]` (new)
Words: "the same reading turned on rivals: Ephrem says Bardaisan made the names of the months mean what he wished"
The second half is supported (`cic/texts/ephraim_prose-refutations_mitchell1912-1921.txt`, line 2494: "as far as these things assist Bardaisan, so far he draws them after his will"). The first half says Ephrem's own way of reading was "turned on" Bardaisan. The passage shows Ephrem rejecting a rival's allegory by a test: types set by God would run through all the months (line 2496: "if from God allegories had been placed in the names of the Months, in all the Months of the year he would have designed allegories and types"). That is a judgment of a rival's reading, not the method used as a weapon. A listener could take it either way.
Fix: "the same reading used to test rivals: Ephrem says Bardaisan bent the names of the months to his will, and that types set by God would run through all the months".

### 5. NON-BLOCKING. syr.term.anti-jewish-polemic, `use_note.means` (rewritten) and the new Ephrem loci
Words: "In Aphrahat and Ephrem we argue against Jewish practice from one side, and the Jews in it speak only as our writers tell them."
The sentence is true. But the two Ephrem loci the fixer added do not show argument against Jewish practice: The Pearl II.1 (npnf213, line 21868, "reproach the Jewish women that have thee hung upon them") and Homily On Our Lord 32 (lines 23119 and 23154-23155, "closed up by Jewish contentiousness"; "the signs manifested to the external eyes of the Jews, profited them not") are about unbelief. A vendored Ephrem passage that does argue against a practice exists: Epiphany Hymn III, `cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml`, lines 20336 ("the former seal of circumcision; but by the seal of anointing") and 20452-20454 ("The steel circumcised alike, the gainsayers and the sons of Hagar. If circumcision be the sign of the sheep, lo! by it the goats are signed"). Source record `syr.source.ephrem-epiphany-hymns` exists.
Fix: add a locus for syr.source.ephrem-epiphany-hymns, Hymn III.4 and III.25, lines 20336 and 20452-20454. No word change needed.

### 6. NON-BLOCKING. syr.term.tahwyata, `use_note.not_for[1]` against the rewritten `senses.evidential`
Words: "a claim that all twenty-three can be quoted verbatim from public-domain translations".
After the rewrite (and after finding 2), the record says all of them can be read in Parisot's public-domain Latin, which is a translation. The guard now reads as if it denies that. It means English.
Fix: "a claim that all twenty-three can be quoted verbatim from public-domain English translations".

## Dates to restore
1. syr.gravity.persecution-endurance, `manifestations[2]`. Old words: "the years without a head". The notes say it was changed because "the only duration, 'annos circiter viginti', is in the Abbeloos-Lamy editors' footnote". That is a span changed because only an editor gives its length. Per the dates rule it stays as it was until the project lead rules. Note for the lead: Bar Hebraeus himself (lines 2577-2582) carries the gap to after Julian's death, so the plural "years" has some footing in the primary text beyond the footnote (finding 3 gives a wording that uses it).

No other AD year or span was removed or changed in this set.

## Rulings on the fixers' unsettled items
1. persecution-endurance, "Shapur II" in `description` and `use_note.means`. The king is named in the vendored texts, and Aphrahat ties his writing to that king's persecution in his own words: Demonstration XXIII colophon, tomus II file, lines 8113-8122 ("Epistolam hane ad te scribebam, amice, in mense Ab, anno sexcentesimo quingquagesimo sexto regni Alexandri ... qui est annus trigesimus sextus Saporis, regis Persae, qui persecutionem excitavit"); also XXII.25 (npnf213, lines 28556-28561, "the thirty-fifth year of the Persian King") and Sozomen II.9-14. "Aphrahat writes his later Demonstrations while Shapur persecutes the church": supported. The numeral "II" and `years` 337-350: dates question, for the project lead.
2. raza-shrara-method, Syriac words raza and shrara not in any vendored file: policy, for the project lead (unchanged below).
3. raza-shrara term, the same: policy, for the project lead.
4. tahwyata, "twenty-three" and "23 in August 345". The fixer says a twenty-third piece and its date appear only in editors' notes and that tomus II is not vendored. That is contradicted. Tomus II is vendored (finding 2), and Demonstration XXIII dates itself in Aphrahat's own words: month Ab, year 656 of Alexander, the thirty-sixth year of Sapor (lines 8113-8121), after "capita illa priora viginti duo, singula in litterarum ordine disposita" (lines 8126-8127). Ruling: "twenty-three" supported; "August" supported as Ab; the AD year 345 is the standard conversion and stays as it is (dates question). `use_note.means` "twenty-three reasoned teaching letters, composed in dated phases between 336 and 345": supported, with the AD years for the lead.
5. tahwyata, Syriac word tahwyata not in a vendored file (Latin "Demonstratio", English "demonstration"): policy, for the project lead.
6. tahwyata, `citation_specificity: A` / `verified-direct`: with XXIII found in the vendored tomus II, every kept sentence now has a vendored line. No change needed.
(anti-jewish-polemic and madrasha: their "not settled" items are only `use_note.years` standard dates and unvoiced record-talk words in `senses.evidential`/`senses.informational`, which are not spoken fields per engine/m1/spoken_fields.py lines 106-112. No ruling needed.)

## Second read of unchanged records
The unchanged list for this set is empty. No second read was possible.

## For the project lead
- Dates rule: the one span listed above ("the years without a head").
- The Syriac world words raza, shrara and tahwyata occur in no vendored file; they rest on unvendored scholars (Brock, Murray). Kept as names and world words. Policy question unchanged.
- "Shapur II" and the AD years in `use_note.years` across this set rest on the standard chronology; the king's name and the regnal years in the Seleucid and Persian reckoning are in Aphrahat's own text.

## For the build thread: same fault elsewhere
- The fixers' notes for this set name no other record with the same fault.
- The fixer's notes for syr.term.tahwyata state that Demonstration XXIII is "not vendored". Any other note or record in this world that relies on that claim should be checked against the tomus II file. A search of `records/syr/` (excluding source records) for "twenty-third", "XXIII", "23rd", "Demonstration 23" found no other record that states it.

## What was searched
- `git diff` base..HEAD for each of the six records; each record read whole in the working tree.
- Fixer notes for all six in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/syr/`.
- Passages opened and read at the cited lines: npnf213 (Pearl I.1-4 lines 21794-21855, Pearl II.1 line 21868, Homily On Our Lord lines 23113-23157, Aphrahat I.1 line 24590, VI end 26368-26374, X end 27075-27082, XVII.1 27098-27107, XXI.1-2 27418-27442, XXI.9 27630-27645, XXII.25 28514-28565, Epiphany Hymn III lines 20313-20454); Prose Refutations lines 250-254, 669-672, 2492-2497; Sozomen III.16 (npnf202 lines 32080-32105); Theodoret IV.26 (npnf203 lines 15055-15067); Chronicle of Edessa line 137; Bar Hebraeus III lines 2460-2600; Parisot tomus I lines 1-5, 4433-4436, 56690-56693; Parisot tomus II header lines 1-9, Dem XXIII lines 215-304 and 7980-8140.
- Searches: Sozomen file for Barbasceminus and vacancy wording; npnf213 Ephrem sections (lines 13699-24525) for sabbath, circumcision, passover; every vendored file this world's Ephrem and Aphrahat source records name for Ephrem with commentary, Diatessaron or harmony (only editors' introductions in anf09 lines 1780 and 1799, npnf213 lines 12601 and 13552, and Mitchell's notes; the held claim stands); tomus II for the XXIII colophon; `records/syr/` for "without a head", "no head", "twenty years", "vacan", "never blur", "XXIII", "twenty-third", and "modern" in the six records; engine/m1/spoken_fields.py for which fields are spoken.
- Not run: no engine CLI, no gates, no network.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit e6f81dc3), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Dates listed to restore were put back as they stood before the pass, except where the fixer's notes say why not; whether such dates may be voiced is the project lead's open question, carried in this world's Open Gaps entry 70. Each record's notes file in `records_full_read_2026-12-20/syr/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in entry 70. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
