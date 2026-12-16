# N1 absence rule, independent review, round 3 (2026-12-16)

**Verdict: FAIL** (1 blocking, 6 non-blocking). Round 3 is the cap, so this goes to Mark.

Reviewer: independent Opus review. The reviewer did not write the work. This is a targeted recheck of round 2 (`2026-12-16_N1_Review_Round2.md`). It covers only what changed since round 2, against round 2's findings. Branch `claude/n1-absence-rule` at 3214896af. The revision is `d15b442de..3214896af`.

All three round 2 blocking findings are fixed as worded, and so are all seven non-blocking ones. I re-checked all 28 sweep corrections and 22 of the 69 kept rows against the Library. Every correction is true. Every kept row I tested holds. The new test counts reflect correct behaviour.

The FAIL rests on one thing. Round 2 told the reviser that the Peace of Augsburg "appears in the Library, in passing". That was the round 2 reviewer's own error. The reviser built on it. The Peace's own text is in the Library: Kidd No. 149, in English, in a vendored file mapped to witt. A voiced witt record still tells participants that "the library mentions it only in passing". The revision's own new wording repeats the claim in two unvoiced places. This is the same kind of error as N2-2: a false premise in the evidence, carried into what is said.

## Round 2 findings

| # | Round 2 finding | Status | Evidence |
|---|---|---|---|
| N2-1 | BLOCKING: pahc claims Barnabas as "our" writing | RESOLVED | `records/pahc/doctrinal_witness/pahc.witness.prayer-and-struggle.md:43` now reads "A writing from outside our churches, the Epistle of Barnabas, ...". This matches `pahc.source.barnabas.md:20`. |
| N2-2 | BLOCKING: gallic voices Cassian's De Incarnatione as "a title only" | RESOLVED | `gallic.dw.the-christ-who-bears-the-wounds.md:108` and `gallic.dw.one-person-two-substances.md:81` now read "are not drawn on in this answer" and "are not drawn on here". No "title only" or "only as a title" is left in any gallic voiced field. The four ledger evidence cells (ledger :315-318) now cite npnf211:48459-53488 and the map row. |
| N2-3 | BLOCKING: new absence forms not swept; witt 1525 and 1555 claims | RESOLVED as worded, but see N3-1 | The two-governments passages (`witt.gravity.two-governments.md:111-112, :117-118, :124, :129-130`), `witt.force.imperial-force-ongoing.md:60` and the three `witt.core.witt` lines carry the round 2 wording. The 103 sentences are in the ledger (:431-545) with a tested verdict each. The tally adds up: 69 + 28 + 6 = 103. witt is repinned (`packages/witt/2026-12-16T17-44-51Z`). The 1555 premise that round 2 supplied was false; see N3-1. |
| N2-4 | Gordius homily | RESOLVED | `cappadocian.source.basil-martyr-homilies-forty-gordius-julitta-mamas.md`: `edition` gives Gordius at about line 37021, and the divergence note says "four of them". Cappadocian Open Gaps :1126 has a dated addendum. |
| N2-5 | Dentière lines | RESOLVED | `rzg.source.dentiere-works.md:21`, `rzg.limit.dentiere-and-womens-voice.md:29`, `:44`. |
| N2-6 | wealth guard | RESOLVED | `rzg.limit.no-teaching-on-wealth-or-marriage.md:31`. |
| N2-7 | "Rome accused us in two documents" | RESOLVED | `witt.limit.no-outsider-witness.md:49`: "Two of Rome's documents accused us." |
| N2-8 | gate A misses unrecorded | RESOLVED | Ledger :423. |
| N2-9 | ledger errors | RESOLVED | "Listed for Mark" item 1 (:555) now points to the re-tests. :327 and :329 name `audollent_carthage-romaine-146-av-jc-698-ap-jc-fra_1901.txt`. |
| N2-10 | three long sentences | RESOLVED | `rzg.limit.what-scripture-asked-of-a-modern-reader.md`, `ijc.limit.later-questions.md:23`, `witt.figure.brussels-martyrs-john-and-henry.md:44`, each as worded. |

## What was checked

- **The 28 sweep corrections.** I opened each one against its cited lines or searched the mapped files myself. All 28 are true. None adds anything the source does not carry. Points I checked directly:
  - Jerome on Amathas and Macarius: npnf206:29750-29753, "the former of whom laid his master in the grave".
  - Socrates iii.16 on the two Apollinares: npnf202:11222-11262.
  - The Apology for the Apology survives only in Gregory's quotations: npnf205:3195-3197.
  - The Pachomian Rule: Ethiopic rules and Jerome's Regula, both desert tradition rows (`cic/corpus-map/desert-monasticism.yaml:675-692`).
  - Egeria is a context row (:450-457).
  - CTh 16.1.4, the January 386 law: `codex-theodosianus_latinlibrary.txt:6889`.
  - Paulinus on the Portian basilica: `paulinus-milan_vita-ambrosii_kaniecka1928.txt:3562-3570`.
  - First Clement 5 names Peter and Paul but not Nero or the fire: anf01:684-690.
  - Augustine Ep. 34, "coerced into": npnf101:26184.
  - Jerome Ep. 139, "completely destroyed": npnf206:28599.
  - Rufinus's Apology is vendored: npnf203:43979ff, :44271.
  - The Berthelier case: Calvin Letters vol. 2, 19726-19736.
  - Chemnitz is a witt tradition row (map :96-107). The Twelve Articles are witt tradition rows (Götze :199-203; Baumann :48-57).
- **22 of the 69 kept rows**, each by searching the mapped files:
  - #2: De Principiis chiefly in Rufinus's Latin, anf04:22124.
  - #4: Origen's one line of his letter, "we possess only this sentence", npnf201:32560-32563.
  - #12 and #24: Eustathius, Naucratius.
  - #13, #15 and #16: Macrina.
  - #21: Philostorgius's chapters on Basil and Gregory are :314-318 and :470-472. None tells the Constantinople ministry.
  - #33: Palladius ch. LXIII, "I knew a virgin in Alexandria", names no one (:589-591).
  - #39: Cresconius known only from Augustine (npnf104:10338).
  - #42: no Donatist creed.
  - #49: Optatus, "What has the Emperor to do with the Church?" (`optatus_against-the-donatists.txt:1904`).
  - #56 and #57: Innocent's "left untold the name" (npnf206:28473).
  - #69: Julius's letter to the Eusebians (npnf204:22832).
  - #72: Cyprian to the Numidian bishops, Ep. LIX/LXII (anf05:35994). No reply from them.
  - #76 and #77: First Clement only.
  - #80: Quintus (anf01:3839-3844).
  - #84: see N3-6.
  - #88: the Didascalia is not on the syriac-edessa-nisibis map.
  - #90: the "daughter of the covenant" line is undated (anf08:5403-5407).

  All hold.
- **The wording the reviser chose:**
  - the witt two-governments description and divergence note;
  - the contested record;
  - `witt.dw.what-we-have-never-settled`;
  - the rzg wealth line;
  - the 28 Fix texts;
  - the Gordius record.

  Voiced fields were checked against `engine/m1/spoken_fields.py` `voiced_fields()`. The new voiced text carries no Library or build words. The `witt.gravity.two-governments` description now says "what is told here", not "what we hold". The one problem is the 1555 premise (N3-1). It sits in the unvoiced divergence note and contested `held_against`, and it is voiced in a record that was not changed in this round.
- **The test count changes.** I replayed both runs.
  - In `eleven-world-test` ijc Q6 and `retest` ijc Q6, the newly cut sentence is the old record wording, "no such words were saved". The net's reason is "states an absence wider than the record it cites keeps". That is the absence rule, not the attribution check that the removed parametrized case guarded.
  - The record no longer says it, and the Library has Augustine's Confessions. So the cut is correct.
  - The removed case does not hide an attribution regression: the rzg and pahc "in his own words" cases remain and pass. See N3-5 for pinning the reason.
- **The open item on `basil-against-eunomius`** (task item 5). See N3-4. No participant hears anything false from it. Gate B misses it, but not for the reason the ledger gives.

## New findings

### N3-1. BLOCKING: witt voices "the library mentions [1555] only in passing"; the Peace's text is in the Library

`cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt` contains the Peace of Augsburg:

- :20568: "No. 149. The Peace of Augsburg, 25 Sept. 1555."
- :20570-20640: §§15-20 and 23-24 in English, after Kidd's introduction at :20532-20566. This is the Peace's own operative text, not a passing mention.
- The contents line is at :640.

The file is vendored and mapped to witt as a tradition row (`cic/corpus-map/lutheran-wittenberg-and-its-congregations.yaml:232-240`). No. 149 lies outside that row's locus, but the ledger's own test is the mapped files, and a search of them for "1555" finds it.

Voiced, in `records/witt/force/witt.force.absent-inputs-1525-and-1555.md` (force `name` and `description` are voice-diet):

- :38 (`name`): "and 1555 appears only in passing"
- :49 (`description`): "The library mentions it only in passing, and this record gives it no confidence level."
- :52 (`description`): "and 1555 is in the library only in passing,"

A participant can hear a false statement about what the tradition's texts hold, in Library words. The revision's own chosen wording repeats the premise, unvoiced:

- `witt.gravity.two-governments.md:16-18` (divergence note): "and which names the settlement of 1555 only in passing". The same note's "whose texts of the Peasants' War are the Twelve Articles and the founder's own writings" also leaves out Böhmer's `boehmer_urkunden-bauernkrieg-wiedertaeufer-deu_1910.txt` (Urkunden zur Geschichte des Bauernkrieges), which is in the Library.
- `witt.contested.two-governments-historical-scope.md:76-77`: "the settlement of 1555 is named in the library only in passing".
- Also unvoiced: `witt.force.absent-inputs-1525-and-1555.md:16` (divergence note), `witt.demo.record-thinnest.md:26-28` (source locus: "appears in none of the texts we hold"), and ledger "Listed for Mark" item 5 (:559).

**Fix.**

- `witt.force.absent-inputs-1525-and-1555.md`:
  - :38: replace "and 1555 appears only in passing" with "and the 1555 settlement is not described here".
  - :49: replace "The library mentions it only in passing, and this record gives it no confidence level." with "This record does not describe it and gives it no confidence level."
  - :52: replace "and 1555 is in the library only in passing," with "and 1555 is not described here,".
  - :16: replace "which the library mentions only in passing" with "whose own text (Kidd No. 149, kidd_...1911.txt:20568-20640) this record does not draw on".
- `witt.gravity.two-governments.md:16-18`: replace "from a library whose texts of the Peasants' War are the Twelve Articles and the founder's own writings, and which names the settlement of 1555 only in passing." with "from the texts drawn on here: the founder's own writings for 1525, and nothing for 1555, though the Library holds the Twelve Articles and the Peace's own text (Kidd No. 149)."
- `witt.contested.two-governments-historical-scope.md:76-77`: replace "the settlement of 1555 is named in the library only in passing" with "the Peace of 1555 is in the Library as Kidd No. 149 and is not drawn on".
- `witt.demo.record-thinnest.md:27-28`: replace "appears in none of the texts we hold" with "is in Kidd No. 149 and is not drawn on here".
- Ledger item 5: replace "The Peace appears in the Library only in passing" with "The Peace's own text is Kidd No. 149 (kidd_...1911.txt:20568)".
- Repin witt. Recompile the witt site JSON if the force record reaches it. The current JSON carries only the record id.

## Non-blocking findings

None of these is heard by a participant as false.

- **N3-2.** `cappadocian.story.famine-open-barns.md:58-59` (`absent_detail`, a guard) says "only the homilies themselves and the funeral oration for the preacher". Gregory of Nyssa also tells of Basil's giving "most of all in the time of the famine" (npnf205:3868-3872, Against Eunomius I, a cappadocian row). Write "only the homilies themselves, the funeral oration for the preacher and a line in his brother's books against Eunomius."
- **N3-3.** The rzg Consistory registers are partly in the Library. Kidd No. 307, "The Discipline in Geneva, 1542-64", prints register extracts with an ordinary member's case. Gaspard Favre was questioned on 17 June 1546 and barred from the Supper (kidd_...1911.txt:34849-34895). Kidd is an rzg tradition row (map :627-634).
  - The voiced statement in `rzg.limit.consistory-case-narrative` ("What this account does not give you ... We do not tell them here") stays true.
  - The record body (:53, "no specific case survives") is false. Write "no specific case is told here".
  - Ledger "Listed for Mark" items 3 and 4 should say that Kidd No. 307 carries register extracts.
- **N3-4.** `cappadocian.source.basil-against-eunomius`. Nothing false is voiced: `work` and `citation` are true, and `cappadocian.core.cappadocian` cautions says only "not texts we speak from here". One guard is false: `cappadocian.contested.agennetos-transmission.md:72` (`use_note.not_for`), "when only a scholarly summary and one short letter are held". PG 29 holds the Greek (`basil_opera-omnia-pg29-grc-lat_migne1857.txt`, the map row's Against Eunomius from OCR line 98130).
  - Write "Basil's Against Eunomius as a checked primary text: its Greek is in PG 29, and no record has checked it".
  - The ledger (:545) gives the wrong reason for the gate B miss. The real reasons are two:
    - `_modern_edition()` returns True, because the `edition` prose names a copyrighted translation and the `citation` has no parenthesised imprint. The gate trusts the record's own words again.
    - "Eunomius" is dropped as a map author word (`_author_words`), which leaves only generic words.
  - Correct the ledger sentence. Mark's item 11 stands.
- **N3-5.** `engine/m4/tests/test_live11_fixes.py:89-94`. Removing the ijc case is right, but nothing now pins why ijc Q6 is cut. Add one assertion that the ijc Q6 removal's `why` is "states an absence wider than the record it cites keeps", so the attribution check cannot start cutting it unseen.
- **N3-6.** Ledger row 84, the "pulpit and table placement" evidence for `rzg.limit.material-culture-and-worship-space`, misses the 1541 Ordinances: "Que les pierres ou baptistaire soit auprès de la chaire" (kidd_...1911.txt:32865). That line prescribes a furnishing; it does not describe a room. So "No source we hold describes it directly" holds. Add the line to the evidence cell.
- **N3-7.** Three voiced sentences in changed text run past the roughly 25 words that CLAUDE.md "Accessible and rigorous" sets.
  - `witt.gravity.two-governments.md:117-118`, 32 words. Write: "What is told here runs thin exactly where this world's political history was decided. That is the war of 1525, told here through the founder's own writings, and the settlement of 1555."
  - `rzg.limit.consistory-case-narrative.md:24-25`, 28 words. Write: "This account does not give you an ordinary member's case from the Consistory's own registers. It does not give the hearing, what was said, or what became of the person afterward."
  - `ijc.demo.someone-like-me.md:29-31`, 28 words. Write: "What an ordinary believer would have made of you, in their own words, we cannot show you. Our record keeps no such words, for you or for anyone."

## Check results

Keys unset; no model or paid calls.

- `python -m engine.m2.cli restore`: ran.
- `python -m engine.m10.cli records <code>`: PASS for cappadocian, desert, don, gallic, hal, ijc, lpc, pahc, rzg and witt. lpc and rzg print notes only.
- `python -m engine.m9.cli check`: "library access gate: clean - every finding is waived, every waiver is live and current". The witt readability-floor lines are reported, not failed.
- `pytest engine/m1/tests engine/m4/tests -q`: 1894 passed.
- `bash Build/tools/check_all.sh --quick`: 38 passed, 0 failed (package staleness and site staleness ok, M9 waiver check ok). A first run hit my own 10-minute background limit and was rerun in full.

## What a fix must show

- N3-1 applied as above, and witt repinned.
- The non-blocking items can ride in the same push.

Round 3 is the cap. Under CLAUDE.md, the next step is Mark's ruling, not a fourth round.
