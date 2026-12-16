# N1 absence rule, independent review, round 2 (2026-12-16)

**Verdict: FAIL** (3 blocking, 7 non-blocking).

Reviewer: independent Opus review. The reviewer did not write the work. This is a targeted recheck of round 1 (`2026-12-16_N1_Review_Round1.md`). It covers only what changed since round 1, against round 1's findings. Branch `claude/n1-absence-rule` at 72dac0222. The revision commits are 404f52168 (gates), b51856652 (records, ledger, Open Gaps) and 72dac0222 (repin). Main's own changes, merged in 6a4c6a9cc, were not reviewed. Round 3 is the cap.

Most of the revision holds. All three round 1 blocking examples are fixed and true against their files. Every one of the 39 class J corrections I opened matches its cited lines. The gate changes add real recall without weakening anything that the records depend on. The FAIL rests on three things:

- One new sentence claims a writing as the tradition's own when its own source record says it is not.
- The class J re-test kept four gallic rows on a false premise, and two voiced gallic sentences rest on that premise.
- The absence forms added in this revision were never swept through the records. Two witt records still voice, in this revision's own scope, the 1525 and 1555 claims that it corrected elsewhere.

## Round 1 findings

| # | Round 1 finding | Status | Evidence |
|---|---|---|---|
| 1 | BLOCKING: class J never re-tested; the Scheurl example | PARTLY | The re-test was done and the counts add up (58 + 1 + 39 + 21 = 119, ledger lines 282-402). The Scheurl sentence is fixed: `records/witt/story/witt.story.letter-to-albrecht-and-theses-circulation.md:100` matches `cic/texts/luther_letters-of-martin-luther_currie1908.txt:3690-3692` ("now they are being spread abroad and translated everywhere, which I never could have credited"). All 39 corrections hold (see below). But the evidence for the four gallic kept rows (ledger :315-318) says "Cassian's Incarnation a title only", which is false. See new finding N2-2. "Listed for Mark" item 1 (ledger :433) still says the J rows are "kept, untested against the Library". |
| 2 | BLOCKING: rzg wealth and marriage limit | RESOLVED | `records/rzg/honest_limit/rzg.limit.no-teaching-on-wealth-or-marriage.md:23-24`: "We cannot tell you how ordinary people lived out their marriages ...". The Consistory registers are named as a Library gap in `why_sources_cannot_answer`. Opera X.1:2785 ("PROJET D'ORDONNANCE SUR LES MARIAGES. 10. NOVEMBRE 1545") and Institutes vol. 3:21645 ("34. Marriage not a sacrament", a contents line) are checked. The first `not_for` is replaced, and the body is corrected. One leftover is listed as non-blocking N2-6. |
| 3 | BLOCKING: witt Roman-side line | RESOLVED | `witt.force.papal-force-initiating.md:49` now reads "Luther's answers quote Alveld and Emser, and we give their words only as he quotes them". No Alveld or Emser tract is in `cic/texts/`. The map has only Luther's answers (corpus map :636, :890). Kidd No. 38 is at `kidd_...1911.txt:5388`. `witt.source.leo-bull-exsurge-domine` is vendored on the Kidd shelf row. The site JSON is recompiled and reads "We give the Roman side only as the side that answered it quotes it". That holds: `witt.dw.a-confession-answered-not-a-vote.md:19` and `witt.dw.true-priests-of-gods-own-making.md:46` give the Confutation only through the Apology. "reaches us only" is in `absence.first_person` (`engine/m1/data/horizon_definition.yaml:151`). |
| 4 | SUBSTANTIAL: gate A recall | RESOLVED | I ran 25 adversarial sentences through `gate_absence_voiced` against the real maps, on the old code (4e1954384) and on the new. All of round 1's examples that name a work are now caught: Confutation ×4 forms, Marburg Articles, Philocalia, Ecclesiastes, Consensus Tigurinus. Also caught: Hexaemeron, Forty Martyrs and the law of 381. The old code caught none of them. The misses listed in the ledger (:423-425) are real and acceptable as recorded, because the record sweep is the backstop. Two points are unrecorded; see N2-8. The tests are meaningful: 10 new positive and 6 new negative cases, the in-window year, the sentence-before guard, and three gate B tests. `pytest engine/m1/tests`: 522 passed. |
| 5 | SUBSTANTIAL: gate B misses four records | PARTLY | All four records are `kind: vendored` with shelf rows: lpc Morin, cappadocian law of 381, cappadocian martyr homilies, rzg Dentière. `rzg.limit.dentiere-and-womens-voice` now cites `rzg.source.dentiere-works`. `_modern_edition` (`engine/m1/absence.py:231`) no longer trusts the record's own words when its citation names an imprint of 1930 or earlier. Two gaps remain, both non-blocking: `rzg.source.dentiere-works.md:21` still says the attribution "rests on later scholarly identification", against Froment's note (N2-5). The martyr-homilies record says no Gordius homily is in PG 31, but it is there (N2-4). |
| 6 | SUBSTANTIAL: claimed chosen silence (class b) | RESOLVED | "not for us to say", "We will not give you an outsider's account" and "We will not speak for an outsider" are gone from `records/witt`. The 1543 treatise now reads "We name that treatise. We do not quote it, and we do not describe its argument." in all seven records. The remaining "we say so plainly" lines (`witt.dw.born-in-sin-fed-at-the-table.md:64`, `witt.force.the-turk.md:45`) do say something, so they are fine. |
| 7 | SUBSTANTIAL: rzg thinness_statement | RESOLVED | `records/worlds/rzg.yaml:35` now reads "is not yet drawn from Calvin's 1541 draft Ordinances or their 1576 revision, both in the Library, and the Consistory's own registers are not in the Library". rzg is repinned (`packages/rzg/2026-12-16T16-07-09Z`). |
| 8 | SUBSTANTIAL: Library and build words in voiced fields | RESOLVED | The "(Mansi vols. 6 and 7)" parenthesis is gone from `ijc.story.tome-that-would-not-bend.md:63`. don now reads "We cannot show you the rooms where we met in Numidia." (`don.core.donatism.md:148`, `:205`), and `don.limit.the-room-we-cannot-show-you.md:78` reads "We describe no Numidian church of ours". The horizon `project_language` patterns are now case-insensitive except for "the machine" (`engine/m1/horizon.py:125`), with four tests and a test that the place-name Ai is not caught. |
| 9 | SUBSTANTIAL: witt Open Gaps stale | RESOLVED | OG-103 now says the site JSON is recompiled, and OG-104 records the Roman-side line and its fix. |
| 10 | MINOR: Antirrhetikos guard circular | RESOLVED | `desert.term.antirrhesis.md:49`. |
| 11 | MINOR: Dentière wording and citation | PARTLY | The concessive is fixed (`rzg.limit.dentiere-and-womens-voice.md:23`, `:36`) and matches Herminjard 5:15064-15067. "Doc_07 SS7 carries the cost as a standing, disclosed gap" (`:29`) is unchanged. `Build/worlds/rzg/Doc_07_Integrated_Ecology_Analysis.md:205` still says only that her argument "is not reconstructed". See N2-5. |
| 12 | MINOR: OG-70 count | RESOLVED | OG-70 now says "two", and OG-71 adds the two records gate B found. |
| 13 | MINOR: voicing-pair transfer unexplained | RESOLVED | I ran the confinement battery: `gate_voicing_pair` gives 18 and `gate_emic_vendored_only` gives 31 for cappadocian, the counts the waivers carry. The four voicing-pair records named in the waiver owner text (`engine/m9/enforce.py:157`) are the live ones: imperial-church-arrival, term.homoousios, theodosian-settlement and gravity.contested-church. Each cites a context-role row with no `voice_of` that became vendored, so the rise is a transfer. The total falls 57 to 49, which is not new drift. The raise is justified. |
| 14 | MINOR: lpc Hartel record contradicts itself | RESOLVED | `lpc.source.hartel-cyprian-opera-omnia-csel3-standing-reference.md:30`. |

## What was checked

- **The 39 class J corrections**, each against the cited lines, opened only at those ranges:
  - Currie: 3665-3699, 10924-10931, 13696-13722, 14040-14070, 26710-26718.
  - Philadelphia Edition: v3 6335-6382 (the Magnificat dates), v4 8540-8560 and 8732-8746 (Henry of Zutphen "burned at the stake in Holstein on December 10, 1524", Tauber, George), v6 7704 and 10705.
  - Reu 2764-2776 ("the ban rested on Luther").
  - Calvin, Genesis vol. 2, 17646-17662.
  - npnf208 6066-6070 and 6318-6322 (Basil, Homily IX).
  - npnf111 40048-40050 and 40365-40369 (Homily V on Romans).
  - Paulinus, Vita Ambrosii 4100-4211.
  - npnf203 16878-16882 (Marcellus of Apamea) and 11110-11118 (Jacob at Nicaea).
  - npnf202 704-716 (Serapeum).
  - npnf101 36499-36502 and 42436-42440 (the Circumcellions near Hippo).
  - anf01 13248-13256 (Barnabas 19).
  - Audollent: "100.000 sesterces (environ 25.000 francs)" is at line 25985 of `audollent_carthage-romaine-146-av-jc-698-ap-jc-fra_1901.txt`, not of the `audollent_carthage-romaine-fra_1901.txt` that the ledger names at :327 and :329.

  Each correction is true to its file. Paraphrases are marked as paraphrase and add nothing.
- **20 kept rows, re-tested by searching the mapped files myself:**
  - witt: `witt.dw.scripture-judges-every-other-voice:46` (three rows), searched across all 53 mapped files for Copernicus, astronomer, "six thousand years" and "age of the world". There is no Genesis-as-science text.
  - witt: `witt.story.speratus-hymn-under-the-window:85`, against Bacon-Allen 105-110 and 686-692. The wanderer is unnamed.
  - rzg: `rzg.witness.what-a-stranger-would-notice:50` and `rzg.limit.material-culture-and-worship-space:28` and `:43`, searched across 74 mapped files. The one whitewash passage, Kidd p. 467, is Erasmus on Basel, not the Zurich or Geneva rooms.
  - syr: `syr.limit.f5-enslaved:33`. I searched Addai, Aphrahat (Hallock), Ephrem's Prose Refutations, the Chronicle of Edessa and the Acts of Thomas. The Acts' slave passages are Thomas's own legend and its metaphors, not an enslaved member of the community.
  - syr: `syr.demo.authority:44`, `syr.dw.authority-lived:39` and `syr.contested.aphrahat-episcopacy:38`. Aphrahat as "Bishop of Mar Mathai" appears only in the editor's discussion of a later manuscript (npnf213 13229-13235).
  - lpc: `lpc.story.celerinus-writes-to-lucian:45` (ANF05 30590-30712).
  - pahc: `pahc.limit.womens-own-words:31` and `pahc.figure.ministrae:26`. Thecla's words, in a tradition-role row, come through a male author.
  - don: `don.contested.circumcellion-character:30` and `don.gravity.circumcellion-agonistici:62`. Every file that names the Circumcellions is an opponent's, an edict or a modern study, except two passing lines in the Donatist Monumenta.
  - cappadocian: `cappadocian.story.slave-market-sermon:34` and `cappadocian.demo.hardest-true-thing:34`. No one else in the mapped files takes up the slave-market argument.
  - gallic: `gallic.dw.the-christ-who-bears-the-wounds:107`. The sentence holds, because De Incarnatione is not a treatise on the atonement, but its ledger evidence is false (N2-2).

  All 20 statements hold.
- **The new text** in the revision's 87 changed record files, against its sources and against the CLAUDE.md "Accessible and rigorous" bar.
- **The Dentière flip.** Herminjard 5 no. 785 heads at 14927-14931 ("Publiée à Genève vers la fin d'avril 1539", title page "par vne femme Chrestienne de Tornay", dedication "M. D."). Froment's note at 14962-14990 names "Marie Dentière, de Tournay, femme de Fromment" and the seizure and the jailing of the printer. The text continues to 15389. `formation_confidence: Documented` holds for the source record: the Epistre is vendored, abridged, with a contemporary attribution.
- **A sweep for the new absence forms.** I listed every voiced or guard sentence that the new `first_person` pattern matches and the old one did not: 103 sentences across 12 worlds. None of them is in the ledger. Most are true lost-work statements in the tradition's own terms. The false ones are in N2-3.

## New findings

### N2-1. BLOCKING: pahc claims the Epistle of Barnabas as "our" writing

`records/pahc/doctrinal_witness/pahc.witness.prayer-and-struggle.md:43` (`text`, voiced, new in b51856652):

> Another of our writings, the Epistle of Barnabas, tells its reader to confess his sins ...

The record this line cites says the opposite. `records/pahc/source/pahc.source.barnabas.md:20` reads: "The epistle as a whole is NOT a voice of this world". The same record gives its provenance as "often argued Alexandrian", "outside this world's three regions", and "registered as a witness row, not a Native voice". The corpus-map row note (`cic/corpus-map/post-apostolic-house-church.yaml:309-311`) says the same. A participant hears an origin claim that the world's own source record denies.

**Fix.** Replace "Another of our writings, the Epistle of Barnabas," with "A writing from outside our churches, the Epistle of Barnabas,". The same record's `positions[1]` (:36) and `pahc.witness.hard-texts.md:36` do not claim it as ours, and they hold.

### N2-2. BLOCKING: gallic voices Cassian's De Incarnatione as "a title only"; the J re-test rests on the same error

The class J evidence for four kept gallic rows (ledger :315-318) reads "Cassian's Incarnation a title only". That is false. All seven books are vendored and mapped to gallic as a tradition row:

- `cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml:48459` gives "The Seven Books of John Cassian on the Incarnation of the Lord, Against Nestorius".
- Books I-VII begin at 48543, 48991, 49658, 50618, 51318, 52258 and 53488.
- The map row is `cic/corpus-map/gallic-monastic-ascetic-christianity.yaml:273` (role tradition).

Two voiced sentences rest on the same error. The sweep missed them because "in our record only as a title" is not an absence form:

- `records/gallic/doctrinal_witness/gallic.dw.the-christ-who-bears-the-wounds.md:108` (`tensions[1]`): "the books Cassian wrote against Nestorius at the end of his life stand in our record as a title only - we can say they exist, not what they say".
- `records/gallic/doctrinal_witness/gallic.dw.one-person-two-substances.md:81` (`tensions[1]`): "the seven books Cassian wrote against Nestorius at the end of his life are in our record only as a title; what they say cannot be spoken from our own read texts".

Both tell the participant that the tradition kept only the title of the work. That is the move the ruling forbids: a gap in what the records carry, voiced as the tradition's own absence.

**Fix.**
- `:108` becomes "the books Cassian wrote against Nestorius at the end of his life are not drawn on in this answer".
- `:81` becomes "the seven books Cassian wrote against Nestorius at the end of his life are not drawn on here".
- Correct the four ledger evidence cells to cite npnf211:48459-53488 and map row :273. The four kept verdicts can stand: De Incarnatione is not a treatise on what Christ's death achieved, so `:107` still holds.

### N2-3. BLOCKING: the new absence forms were not swept, and witt still voices the 1525 and 1555 claims this revision corrected elsewhere

The revision added five absence forms to `first_person`, on round 1's advice. It ran gate A with them, but gate A only fires when a work is named. The sentences the new forms find were never inventoried or tested like the J rows. That is 103 voiced or guard sentences, none of them in the ledger. Most are true. These are not:

- `records/witt/gravity/witt.gravity.two-governments.md` (`description`, voiced):
  - :110-111: "For 1525 we hold the founder's own writings, but not the war or its settlement. 1555 falls outside every text we hold."
  - :123-124: "Its climax, in 1525, reaches us through the founder's own writings, not through a text of the war itself."
  - :128-129: "Its legal settlement of 1555 lies outside every text we hold. Its hardest test, in 1525, reaches us only through the founder's own writings of that year."
- `records/witt/force/witt.force.imperial-force-ongoing.md:60` (`description`, voiced): "this force's legal settlement of 1555 lies outside every text we hold."

The revision itself corrected these claims in `witt.force.absent-inputs-1525-and-1555`, in six places (ledger :378, "Listed for Mark" item 11). The peasants' Twelve Articles are texts of the war and are mapped to witt as tradition rows:

- `cic/corpus-map/lutheran-wittenberg-and-its-congregations.yaml:199-203` (Götze 1902).
- `:965-972` (the Pennsylvania English).

The Peace of 1555 appears in the Library, in passing (ledger :436).

- `records/witt/world_core/witt.core.witt.md`: `horizon` (from :49), `thinness` (:72) and `thin_topics` (:148). "The years after our founder's own life closed reach us only through the confession's book, gathered by 1580." Chemnitz's Examen Concilii Tridentini (1565-1573) is a tradition row of witt (`cic/corpus-map/lutheran-wittenberg-and-its-congregations.yaml:96-106`, and the German at :107). So "only through the confession's book" is false against the Library. It is the same "reaches us only" form as round 1 finding 3.

**Fix.**
- two-governments :110-111 becomes "For 1525 we give the founder's own writings, not the war's own documents. Of the settlement of 1555 we say nothing here."
- :123-124 becomes "Its climax, in 1525, is told here through the founder's own writings."
- :128-129 becomes "We do not describe its legal settlement of 1555. Its hardest test, in 1525, is told here through the founder's own writings of that year."
- imperial-force-ongoing :60 becomes "One piece is not told here: this force's legal settlement of 1555."
- In all three places in witt.core.witt, replace "reach us only through the confession's book, gathered by 1580" with "are told here through the confession's book, gathered by 1580".
- Then run the 103-sentence list once against the maps, as the J rows were, and record the verdicts in the ledger.

Repin witt. These records are already compiled, so a site JSON recompile is needed if any of them reach it.

## Non-blocking findings

These need the smallest change shown. None is heard by a participant as false.

- **N2-4.** `records/cappadocian/source/cappadocian.source.basil-martyr-homilies-forty-gordius-julitta-mamas.md:14` says "A homily on Gordius was not found in that volume". Cappadocian OG-71 and the ledger (:417) say the same. The homily is there: `cic/texts/basil_opera-omnia-pg31-grc-lat_migne1857.txt:37020-37021` reads "ΟΜΙΛΙΑ ΙΗ'. Εἰς Γόρδιον τὸν μάρτυρα". Replace the sentence with "the homily on Gordius at about file line 37021", add it to `edition`, and correct OG-71 with a dated addendum. Fix the ledger note too.
- **N2-5.** `records/rzg/source/rzg.source.dentiere-works.md:21` should read "the 1539 work was published anonymously, signed M. D.; Antoine Froment, her husband, names her as its author in his manuscript (Herminjard 5, file lines 14962-14990)". Two more Dentière lines are out of date:
  - `rzg.limit.dentiere-and-womens-voice.md:29`: "Doc_07 SS7 carries the cost as a standing, disclosed gap" becomes "Doc_07 SS7 records that her argument is not reconstructed".
  - The same record's body (:44): "her own works remain unacquired, per Doc_02 SS6" becomes "the Epistre is in the Library in Herminjard's abridgement".
- **N2-6.** `records/rzg/honest_limit/rzg.limit.no-teaching-on-wealth-or-marriage.md:31`: the guard "a claim that these cities had a recorded teaching on wealth and poverty" contradicts the statement "Our teachers did write on both". Replace it with "a claim about the cities' teaching on wealth and poverty beyond what a checked record carries".
- **N2-7.** `records/witt/honest_limit/witt.limit.no-outsider-witness.md:49`: "Rome accused us in two documents." reads as the whole of Rome's charge. Decet Romanum Pontificem (1521) and Aleander's dispatches (Kidd Nos. 39-41, mapped) are left out. Write "Two of Rome's documents accused us."
- **N2-8.** Two gate A points are unrecorded:
  - The weighting change is a small recall loss the ledger does not state. A four-digit year in the sentence before the absence used to count double, and now counts once (`own=` in `named_rows`). "Luther wrote the Smalcald Articles in 1537. No text of ours keeps them." was caught before and passes now (the old hit was on a wrong row).
  - Titles made only of common words pass, before and after: "The Augsburg Confession is lost." (witt).

  Add both to the ledger's list of honest misses (:423). No change to the code is required.
- **N2-9.** The ledger has two errors:
  - "Listed for Mark" item 1 (:433) still says the J rows are "kept, untested against the Library". Correct it to point at the re-test section.
  - :327 and :329 name the wrong Audollent file. The line is 25985 of `audollent_carthage-romaine-146-av-jc-698-ap-jc-fra_1901.txt`.
- **N2-10.** Three new voiced sentences run past the roughly 25 words that CLAUDE.md "Accessible and rigorous" sets.
  - `rzg.limit.what-scripture-asked-of-a-modern-reader.md` statement, 30 words. Write: "He judged it far more atrocious and wicked than Shechem's own act. The sons of Jacob murdered a whole people to avenge the private fault of one man."
  - `ijc.limit.later-questions.md:24`, 28 words. Write: "The nearest word is Chrysostom's, preaching on Romans. It is not right to trust in faith only, he said. Deeds are also what that tribunal will enquire into."
  - `witt.figure.brussels-martyrs-john-and-henry.md:44`, 27 words. Write: "He later named others who died for the teaching. Henry of Zutphen was burned in Holstein in 1524, Caspar Tauber at Vienna, and George the bookseller in Hungary."

## Gate code: correct, no weakening

- The gate B exemption is narrower than before. It now requires a modern imprint in the citation, so it lets nothing new through. `_modern_edition` reads only parenthesised years in `citation`. Round 1 suggested checking REGISTRY rights instead. The heuristic is weaker than that, but it catches the case that failed, and a test covers it.
- The new `names_in` reads words at the start of a sentence, except a short list of openers. It reads words both whole and by stem, and reads years from 100 to 999 only inside the world's window. Each change adds recall.
- The horizon change only widens matching.
- Run over all 13 worlds, gate A and gate B return 0 findings, as `m9 check` shows.

## Check results

Keys unset; no model or paid calls.

- `python -m engine.m2.cli restore`: ran.
- `python -m engine.m10.cli records <code>`: PASS for witt, rzg, cappadocian, desert, don, ijc, lpc, pahc and syr. rzg and lpc print notes only.
- `python -m engine.m9.cli check`: "library access gate: clean - every finding is waived, every waiver is live and current". The witt readability-floor lines are reported, not failed.
- `pytest engine/m1/tests -q`: 522 passed.
- `bash Build/tools/check_all.sh --quick`: 38 passed, 0 failed (it shows the last 23 steps, all ok, among them the M9 waiver check, package staleness, site staleness and engine/m1/tests).

## What round 3 must show

- N2-1, N2-2 and N2-3 fixed as above.
- The 103 new-form sentences tested and recorded in the ledger.
- witt repinned.

The non-blocking items can ride in the same push. Under CLAUDE.md, the three blocking findings need independent re-confirmation.
