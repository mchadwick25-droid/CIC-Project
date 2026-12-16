# N1 absence rule, independent review, round 1 (2026-12-16)

**Verdict: FAIL** (3 blocking, 6 substantial, 5 minor).

Reviewer: independent Opus review under the ruling "2026-12-16 - Fleet method: a gap in the Library is never voiced as the tradition's own absence (project lead)", item 4. The reviewer did not write the work. Branch `claude/n1-absence-rule` at 5aa6c25c1, compared with `origin/main`. Blocking findings below need independent re-confirmation before they are closed.

Most of the work holds. The 58 class c corrections I opened are true to the vendored files, the five source flips are the right editions, and the records gates pass. The failures are three N1-class statements that are still false in voiced fields, one of them made worse by the fix, plus gate recall that would not have caught the original N1 sentences.

## What was checked

- **Every changed record (75 files in the diff).** All 58 class c rows, all 44 class b rows and the 8 class a rows whose text changed were read in the record after the edit. The cited evidence was opened at its file:line in `cic/texts/` for:
  - Weimar 30/3: 7649, 6967-7030, 9888, 10531, 11059, 11161, 12366, 12478-12492, 12665, 12693.
  - Currie, *Letters of Martin Luther*: 3665-3712, 10186, 10737, 11214, 11254.
  - Corpus Reformatorum 27: 3649-3655 and 12881-12885.
  - Herminjard t. 5: 14935-15010, plus the 15065 passage.
  - Brandt v3: 2290-2306.
  - Scott, *Articles of the Synod of Dort*: 4448-4470.
  - Calvin, *Opera* X.1: 1355-1372, 1815-1830, 2785 and 6752-6765.
  - *Consensus Tigurinus* (Beveridge): 30-50, 95-125 and 212-228.
  - Theodosianus 16: 83725-83736.
  - *Patrum Nicaenorum nomina*: 4776-4790.
  - Petschenig, *Contra Gaudentium*: 73258-73266.
  - Gregory of Nyssa, PG 44: 46109, 56134 and 89025, with the corpus-map row.
  - Book of Concord (Jacobs): 18426-18446.
- **Class J: a sample of 36 rows** drawn at random (seed 1216), not the first 36. Ledger row indices: 8, 12, 16, 18, 21, 35, 36, 39, 41, 42, 52, 56, 62, 64, 66, 73, 74, 76, 84, 86, 100, 110, 117, 122, 123, 136, 141, 164, 167, 188, 190, 201, 233, 234, 237, 239. I also tested four further J-adjacent lines against the Library.
- **Gate logic.** I read `engine/m1/absence.py`, the two gates in `engine/m1/gates.py`, the `engine/m9/enforce.py` wiring, the 16 tests, and the CI job (`.github/workflows/ci.yml`, the "M2 staleness + M9 confinement" job). I ran 19 adversarial sentences through `gate_absence_voiced` against the real corpus maps. I ran `unvendored_matches` over all 294 remaining `kind: unvendored` source records, with and without the modern-edition exemption.
- **The five vendored flips**, against their files and map rows.
- **The waiver changes**, against the live finding lists.
- **Records integrity**, with model keys unset and no model calls:
  - `python -m engine.m2.cli restore`: ran.
  - `python -m engine.m10.cli records` on cappadocian, desert, don, ijc, lpc, rzg, syr and witt: PASS ×8.
  - `python -m engine.m9.cli check`: exit 0, "every finding is waived". `m1:absence-voiced` and `m1:unvendored-mapped` both return 0 findings in every world.
  - `python -m engine.m1.cross_world`: ran clean (observations only).
  - `pytest engine/m1/tests/test_absence.py`: 16 passed.

## Findings

### 1. BLOCKING: Class J was never re-tested, and a false voiced absence survives in it

`Build/Ministry/Operations/Audits/2026-12-16_N1_absence-statements-ledger.md:278` ("Listed for Mark" item 1) says the J rows are "kept, untested against the Library". Every one of the 119 J rows carries "a generic silence, not tested against the Library". Ruling item 3 says every first-person absence statement in `records/` is "re-tested against `cic/texts/` and the corpus maps, and each false one is corrected". So 119 of 262 rows are outside what the ruling ordered. The independent re-check that kept N1 blocking found 12 of 24 false.

The sample shows the risk is real. `records/witt/story/witt.story.letter-to-albrecht-and-theses-circulation.md:100` (`absent_detail`, which the voice reads as an evidence rider) says:

> No account of ours says how, or whether, the wider public first learned of the Theses' contents.

The Library holds the answer. `cic/texts/luther_letters-of-martin-luther_currie1908.txt:3665-3699` is Luther to Scheurl, 5 March 1518. Scheurl had sent him "my Latin and German propositions", and Luther writes that "now they are being spread abroad and translated everywhere ... From the rapid spread of the theses I gather what the greater part of the nation think". The file is mapped to witt (`cic/corpus-map/lutheran-wittenberg-and-its-congregations.yaml:580`). The ledger classes this row J (row index 233).

**Fix.** Re-test the J rows against the Library, at least those in the eight touched worlds. A full-text search of the world's mapped files is enough for the subject each sentence names. Correct this sentence against the Scheurl letter, for example: "Our founder wrote in March 1518 that the theses were being spread and translated everywhere, which he had never expected." Record each J verdict in the ledger.

### 2. BLOCKING: The fix turns a Library-form sentence into a voiced tradition absence, and leaves a guard false against the newly vendored file

`records/rzg/honest_limit/rzg.limit.no-teaching-on-wealth-or-marriage.md:23` (`statement`, voiced):

> And no account tells how ordinary people lived out their marriages, or lived with wealth and want.

Before the edit it read "nothing we hold shows ...", which was a Library claim. The ledger (row 120) re-classes it as class a, "generic silence on ordinary lay life". But the same branch says, in this world's voice, that Geneva's Consistory "kept its own registers, and the cases are written in them" (`records/rzg/honest_limit/rzg.limit.consistory-case-narrative.md:30`). It also classes those registers as a Library gap (ledger rows 99, 101, 130, 134).

Those registers are the main record of how ordinary Genevans lived out their marriages, because marital and sexual cases make up much of their business. So the rewrite says the tradition left no account, where the truth is that the Library lacks it. That is the move the ruling forbids, and this branch introduced it.

The guard in the same record is also false. Line 38 reads "a claim that these cities had a recorded teaching on marriage". But the file this branch has just flipped to vendored, `cic/texts/calvin_opera-omnia-vol10-pars-prior-fra-lat_baum-cunitz-reuss1871.txt`, carries Geneva's "PROJET D'ORDONNANCE SUR LES MARIAGES" at line 2785 (listed at :202 as 1545). The statement itself also now says "Our teachers did write on both". The `why_sources_cannot_answer` field and the body ("A genuine, checked absence across the entire corpus") are likewise false against that file.

**Fix.**
- Keep the line about ordinary lives out of the absolute form, for example: "We cannot tell you how ordinary people lived out their marriages, or lived with wealth and want."
- Put the Consistory registers' marriage cases in `why_sources_cannot_answer`, in Library form.
- Replace the first `not_for` with "a claim about Geneva's marriage ordinance beyond what a checked record carries".
- Correct `why_sources_cannot_answer` and the body to name Opera X.1:2785 and Institutes IV.19 as in the Library but carried by no record.

### 3. BLOCKING: A first-person Library-gap claim the implementer found and left in a voiced field

`records/witt/force/witt.force.papal-force-initiating.md:49` (`description`, voiced). After naming the Alveld and Emser tracts and the bull *Exsurge Domine*, it says:

> All of this reaches us only as quoted by the side that answered it, so what we hold is one-sided by its very structure, and we say so openly.

Ledger "Listed for Mark" item 9 (line 286) records this sentence and says it was "Not rewritten: the line is etic site text outside the first-person scope". The sentence is in `records/`, in a voiced field, in the first person ("reaches us", "what we hold"). It is inside the ruling's scope.

It is also false. The bull's own Latin is in `cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt:5388-5420` ("No. 38. The Bull 'Exsurge Domine'"). That file is mapped to witt as a tradition row (`cic/corpus-map/lutheran-wittenberg-and-its-congregations.yaml:240`). The compiled public page repeats the claim: `cic-website/data/worlds/lutheran-wittenberg-and-its-congregations.json` reads "The Roman side reaches this record only as quoted by the side that answered it." Gate A misses it because "reaches us only as quoted" is not in the `absence.first_person` pattern (see finding 4).

**Fix.**
- Correct the sentence against Kidd No. 38, for example: "The bull's own words survive, and so do our answers to it."
- Check Alveld and Emser against the map, as the ledger's own note says was not done.
- Recompile the site JSON.
- Add "reaches us only as quoted" to the absence pattern.

### 4. SUBSTANTIAL: Gate A would not catch the original N1 sentences

The gate holds up as wired. It runs from `engine/m9/enforce.py:251-252`, and CI runs `engine.m9.cli check` on any `cic/**`, `records/**` or `engine/**` change (`.github/workflows/ci.yml:1110`), so a Library change re-tests it. Its recall is the problem. I ran these sentences against the real maps:

- `We do not hold the Confutation.` (witt): **passes**. One name word, and `named_rows(..., need=2)` at `engine/m1/gates.py:1783` needs two.
- `The Marburg Articles have not come down to you.` (witt): **passes**. "articl" is carried by five rows, over `_MAX_DF = 4`, so one word remains.
- `The Philocalia has not come down to you.` (cappadocian): **passes**. The title word opens the sentence, and the `names_in` look-behind at `engine/m1/absence.py:78` skips sentence-initial words.
- `Gregory's homilies on Ecclesiastes have not come down to you.` (cappadocian): **passes**, though PG 44 is mapped and vendored.
- `Rome's Confutation does not survive.`, `... is lost.`, `No account tells what Dentiere argued.`, `We cannot show you the Consensus Tigurinus.`: **pass**. None of these forms is in `absence.first_person`.
- Years: `\b1\d{3}\b` at `engine/m1/absence.py:64` and `:78` only matches 1000-1999. "381", "451" and "325" never count, so in the patristic worlds a year never names a work.

The ruling's own `library_gap` examples are only shown to be absence sentences (test_absence.py:132-137). No test sends a single-word title through the gate. The ledger says the gate is "built to miss before it accuses" and that the sweep closes the misses. But the sweep left 119 rows untested (finding 1). The gate is what has to hold when the Library grows.

**Fix.**
- Accept one shared word when its document frequency in the map is 1-2, or when it matches the row's `source_file` or `row_id` slug.
- Read sentence-initial capitalized words, minus a short list of sentence openers.
- Take years as `\b\d{3,4}\b` only when they sit inside the world's window.
- Add "is lost", "does not survive", "no (account|text|writing) tells", "reaches us only" and "cannot show/give" to `first_person`.
- Add a failing-then-passing test for each.

### 5. SUBSTANTIAL: Gate B misses four `kind: unvendored` records in touched worlds that the Library holds

- **`records/lpc/source/lpc.source.morin-sermones-post-maurinos-reperti.md:22, :25`.** The edition says "in copyright, never vendored" and `kind: unvendored`. But `cic/texts/augustine_sermones-post-maurinos-reperti-lat_morin1930.txt` is vendored ("Rights: Public Domain (pd-us-by-date: published 1930)") and mapped as a tradition row (`cic/corpus-map/latin-pastoral-congregational-christianity.yaml:1073`). The gate skips it because `_MODERN_EDITION` (`engine/m1/absence.py:159`) matches the record's own stale "in copyright" text. A false rights claim exempts itself.
- **`records/cappadocian/source/cappadocian.source.imperial-communion-law-of-381.md:50`.** It is `kind: unvendored`, although its own edition says the Latin was "read directly ... in Mommsen-Meyer 1905". That file is vendored and mapped (`cic/corpus-map/cappadocian-nicene-pastoral-monastic-tradition.yaml:920`). It is missed twice:
  - The exemption fires on "copyrighted" (the Pharr translation).
  - Without the exemption, it shares 4 title words of 13, under the "half of the record's words" rule.
- **`records/cappadocian/source/cappadocian.source.basil-martyr-homilies-forty-gordius-julitta-mamas.md`.** The edition says "No open edition acquired" and the kind is unvendored. But `cic/texts/basil_opera-omnia-pg31-grc-lat_migne1857.txt` carries the Julitta homily (17124), the Forty Martyrs (38427) and Mamas (44695). The world's own `cappadocian.source.basil-moral-famine-homilies` edition field says so (lines 27-31). The map row's title names only the famine homily, so no title test can find it.
- **`records/rzg/source/rzg.source.dentiere-works.md:21, :31`.** It says "No edition is held or named ... returns no match for Dentiere or the Epistre tres utile" and `kind: unvendored`. But Herminjard t. 5 no. 785 is vendored and mapped (`cic/corpus-map/the-reformed-cities-zurich-and-geneva.yaml:602`). This branch's `rzg.limit.dentiere-and-womens-voice` now rests its statement on that text, yet still cites `rzg.core` rather than a source record. Line 23-24 ("its attribution to Marie Dentiere rests on later scholarly identification, not the work's own title page") also no longer matches the vendored Froment note at Herminjard 14977-14985, a contemporary attribution by her husband.

**Fix.**
- Flip all four to `vendored` with their shelf rows, and correct the edition text. Dentiere's record should say "abridged".
- Point `rzg.limit.dentiere-and-womens-voice.sources` at `rzg.source.dentiere-works`.
- In the gate, test the exemption against `cic/texts/REGISTRY.yaml`'s rights for the mapped file, not the record's own wording.
- Weight shared words by rarity rather than requiring half of a long title.

### 6. SUBSTANTIAL: Class b rewrites swap the true reason for a claimed choice to stay silent

The rule takes the Library gap out of the voice. Several rewrites put a stated choice in its place, which no source supports. The worst cases are on the 1543 treatise:

- `records/witt/world_core/witt.core.witt.md:78` (`thinness`): "We name that treatise and stop there. What it argued is not for us to say here, and we do not quote it. We say so plainly."
- The same wording, or close to it, appears at:
  - `records/witt/honest_limit/witt.limit.1543-treatise-not-held.md:37`
  - `witt.core.witt.md:85` and `:132`
  - `records/witt/doctrinal_witness/witt.dw.what-we-have-never-settled.md:69`
  - `records/witt/demonstration/witt.demo.record-thinnest.md:56`
  - `records/witt/voice_craft/witt.voice.craft.md:26` and `:37`

"Not for us to say" presents the silence as the tradition's choice. These records also say "we do not hide it" and "We do not soften either fact by silence" (`witt.dw.what-we-have-never-settled.md`). On the founder's antisemitic treatise, a chosen silence reads as evasion, which is the opposite of what these records promise. The pre-existing guard (`not_for`: "characterizing what the treatise argued") already bars description, so the voice has no need to claim a motive.

The same pattern, more mildly:
- `records/witt/doctrinal_witness/witt.dw.true-priests-of-gods-own-making.md:46`: "We will not give you an outsider's account of our worship", where no such account is held.
- `records/witt/honest_limit/witt.limit.no-outsider-witness.md:50`: "We will not speak for an outsider".

**Fix.** Use plain wording that claims no motive, for example "We name that treatise. We do not quote it, and we do not describe its argument." Drop "We say so plainly" where nothing is said. Leave the Library gap to the Facilitator, as the ruling provides. If plain wording cannot stay honest on this record without the reason, the record is a case for Mark under the ruling, not for a choice the voice invents.

### 7. SUBSTANTIAL: The rzg registry text says the Consistory claims rest on texts no record uses

`records/worlds/rzg.yaml:35` (`thinness_statement`, compiled into `packages/rzg/2026-12-16T02-08-45Z/compiled/frame.json`) now says Geneva's Consistory detail "rests on the 1541 Ordinances and their 1576 revision, both vendored". This is false in two ways:

- `records/rzg/source/rzg.source.ecclesiastical-ordinances-1541.md` (body) says "no claim rests on this text yet (Confidence E)". `rzg.source.ordonnances-ecclesiastiques-1576.md` says "No record cites this file yet".
- The vendored 1541 text is Calvin's September-October draft ("PROJET D'ORDONNANCES ECCLESIASTIQUES", Opera X.1:1362-1364), not the ordinances as adopted. The source record keeps this distinction; the registry text drops it.

**Fix.** "... is not yet drawn from Calvin's 1541 draft Ordinances or their 1576 revision, both in the Library, and the Consistory's own registers are not in the Library". Then repin rzg.

### 8. SUBSTANTIAL: The rewrites put Library and build words into voiced fields

- `records/ijc/story/ijc.story.tome-that-would-not-bend.md:63` (`absent_detail`, an evidence rider the voice reads) now names "(Mansi vols. 6 and 7)". Mansi is an 18th-century edition, in a world whose window ends in 452 (`records/worlds/ijc.yaml:4`). The horizon rule bars modern editions from voiced fields, and the gate did not catch it.
- `records/don/world_core/don.core.donatism.md:148` (`thinness`) and `:205` (`thin_topics[].note`): "This record does not describe the rooms where we met in Numidia." "This record" is the build's own word, spoken in the Representative's voice.
- `records/don/honest_limit/don.limit.the-room-we-cannot-show-you.md:78` (`use_note.means`): "This record describes no Numidian church of ours".

**Fix.**
- ijc: drop the parenthesis. The citation belongs in an unvoiced field.
- don: "We cannot show you the rooms where we met in Numidia." This keeps the record's existing emic "We cannot show you the room".

### 9. SUBSTANTIAL: A known-false public line has no tracking entry, and the witt gap entry is stale

`Build/worlds/witt/Open_Gaps_Tracking.md` OG-103 lists as still open "the public site JSON carries the Zwingli claim until it is recompiled". The site JSON was recompiled in 5aa6c25c1 and now reads "In 1529 our founder met Zwingli ...". Meanwhile the Roman-side line of finding 3 is live and false on the public page, and it is not in OG-103. The ledger's "Listed for Mark" does not count as an Open_Gaps entry.

**Fix.** Close the Zwingli item in OG-103 and add the Roman-side line, or fix it as in finding 3.

### 10. MINOR: The Antirrhetikos guard now gives a circular reason

`records/desert/term/desert.term.antirrhesis.md:49`: "Quoting Antirrhetikos wording, since we do not quote it". The guard's reason is now circular.

**Fix.** "Quoting Antirrhetikos wording, which no checked text here supports", or drop the clause.

### 11. MINOR: Small wording and citation slips in the Dentière record

`records/rzg/honest_limit/rzg.limit.dentiere-and-womens-voice.md`:

- `why_sources_cannot_answer` says "Doc_07 SS7 carries the cost as a standing, disclosed gap". `Build/worlds/rzg/Doc_07_Integrated_Ecology_Analysis.md:205` carries "her own argument is not reconstructed", not the cost. Correct the reference.
- The statement's paraphrase of Herminjard 15065 ("combien que [ne] nous soit permiz de prescher ...") drops the concessive "though". The "[ne]" is the editor's insertion. This is acceptable, but "though women may not preach ..., nothing forbids them ..." is closer.

### 12. MINOR: OG-70 miscounts its own records

`Build/worlds/cappadocian/Open_Gaps_Tracking.md` OG-70 says "three source records" but names two. Correct the count, and add the two missed cappadocian records from finding 5.

### 13. MINOR: The voicing-pair waiver rise is a transfer, but the waiver does not say so

The `m9:voicing-pair/cappadocian` waiver rose from 14 to 16, and `emic-vendored-only/cappadocian` fell from 43 to 39. I confirmed the live counts are 16 and 39. The two new voicing-pair findings are `cappadocian.force.imperial-church-arrival` and `cappadocian.term.homoousios`. Both cite `cappadocian.source.nicaea-325-subscription-lists`, now vendored on a context-role row with no `voice_of`. Each is the same record moving from one waived defect class to another, and the net falls from 57 to 55. It is not new drift, and the raise is justified.

**Fix.** Note the two records in the cappadocian Open Gaps entry, so the next CM-8 ruling on that row finds them.

### 14. MINOR: One lpc source record contradicts itself

`records/lpc/source/lpc.source.hartel-cyprian-opera-omnia-csel3-standing-reference.md:29-30` is `kind: unvendored`, while its `rights_status` says "vendored in cic/texts/". It is a deliberate reference row, but the kind contradicts the record's own text.

**Fix.** Either mark it vendored with the row-191/194 shelf rows, or say in `edition` why the reference row stays unvendored.

## Checked and found correct

- **The five vendored flips match their works and editions.**
  - Gregory of Nyssa, PG 44: the map locus gives Ecclesiastes, Song of Songs and the Beatitudes.
  - Gelzer, Hilgenfeld and Cuntz 1898: the Latin lists begin at 4780, and "Iacobus Nisibenus" is at 6664.
  - Calvin, *Opera* X.1: "PROJET D'ORDONNANCES ECCLESIASTIQUES ... SEPTEMBRE ET OCTOBRE 1541" at 1362, and the 1561 text at 6759.
  - Weimar 30/3: "Die Marburger Artikel" at 11161, article 15 at 12366, the disagreement clause at 12483-12485, and Zwingli's signature at 12665 and 12693.
  - Corpus Reformatorum 27: "RESPONSIO PONTIFICIA / CONFUTATIO" at 3651, and the German at 12883.
- **Corrections checked verbatim against the text.**
  - Dort: Brandt 2300-2302, "On the behalf of the City of Geneva, were John Deodatus, and Theodore Tronchin", and the Swiss delegates named. Scott 4458-4462 confirms the invitations.
  - The Marburg reports: Hedio, the Anonymus and Collinus are described at 6969-7023, Osiander at 9888, Brenz at 10531.
  - "Sacramentarians" appears in more than one Currie letter (10737, 11214, 11254 and later).
  - The *Consensus* prefatory letter and the Zurich reply (95-122, 215-225) do say why it was made.
  - CTh 16.1.4 is at Theodosianus 83728.
  - The Small Catechism preface is at Jacobs 18435-18446.
  - *Contra Gaudentium* begins at 73262.
  - Dentière's Epistre, with the seizure and the printer's arrest in the Froment note, is at Herminjard 14935-15010.
- **No formation_confidence tag is now wrong** among the changed records. The "Documented" tags on the corrected rzg and witt statements are supported by the files above.
- **No quote was altered.** The new verbatim fragments match their files.
- **The don Contra Gaudentium disclosure** is restored as ordered, and the safety routing is untouched.
