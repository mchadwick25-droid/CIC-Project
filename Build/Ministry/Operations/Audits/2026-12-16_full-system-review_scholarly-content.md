# Full-system review: scholarly rigor and content quality, 2026-12-16

One of five parallel reviews Mark asked for on 2026-12-16. This one covers scholarly rigor and the content of the conversation product's worlds. It starts from the close-out sheet (`2026-12-15_october-review-close-out.md`) and cites that sheet's IDs rather than re-reporting them.

Read-only: no product file was changed, no model was called, no paid service was used.

**Status: reviewer findings by Opus.** The blocking finding (N1) is a reviewer's claim. It needs independent re-confirmation before it is acted on as settled (CLAUDE.md, "Governance vocabulary and closure").

## 1. Scope and method

**Commits.** `origin/main` = `45252e700`. `origin/live` = `03937ba75` (promoted 2026-11-21). Every admitted world's package pin differs between the two: `main` pins packages built on 2026-12-15, `live` pins packages from 2026-11-04 to 2026-11-18. Each finding says where `live` differs.

**Registry state.** Eleven worlds are admitted, as in October. `lpc` moved from "building" to "built", with Datus as Representative and `public_open: false` (`records/worlds/lpc.yaml`). `latap` (the Latin Apologists, 197–320) is a new candidate. No world was admitted after October.

**What I read.** `CLAUDE.md`; the close-out sheet; the 2026-12-16 Decision Log entry; October's report; `Build/Ministry/Features/Horizon-Guard/Change_Order.md` and its `sweep/witt.md` change table; the diffs of the twelve horizon-sweep commits, the readability pass (`75ec93471`) and the moral-verdict sweep (`4de748403`); `engine/m1/quote_verbatim.py`; the schema (`Build/reference/Redesign-Spec/Artifact-1-Record-Schema.md`); the corpus maps for the admitted worlds; and the records and vendored lines named below.

**Commands run, with results.**
- **Quote fidelity, all 458 quotes in the twelve packaged worlds** (the eleven admitted plus lpc). Two independent passes:
  - The engine's own sweep, called in memory (`engine.m1.quote_verbatim.fleet_report()`; its CLI writes a report file, so I did not use it): 452 verified, 6 failed. All 6 are `verified-via-authority`, which the gate skips by design.
  - My own script (scratchpad, not the engine's code). It resolves each quote to every `cic/texts/` file named in its locus, body or source record. It tests in four steps: normalized substring; ignoring punctuation and digits; word order allowing inserted source tokens (footnote and page numbers) but no substituted or dropped quote words; letters only (OCR word splits). Result: 317 exact, 22 loose, 102 with only apparatus inserted, 13 matching letters only. I read the last 4 by hand.
- **Readability:** `engine.m1.gates.grade_text` on every registry `doorway_description`, `card.summary` and `card.intro`, and on all 458 `modern_rendering` values. Sentences over 25 words by a simple split.
- **Confidence vocabulary:** grep of every `formation_confidence` value under `records/`.
- **`sources: []` with `verified-direct`:** a YAML parse of every record.
- **Sweep effects:** diffs of the 14 sweep commits, scanned for changed confidence fields, new numbers, and removed "library", "not read" and "this record" wording. About 60 changed hunks read by hand.
- **Absence claims against the Library:** greps of `cic/texts/` for what witt, rzg and don records say is not held.
- **Spot checks against cited loci:** five doctrinal_witness, story and term records (lpc, witt, don, hal, pahc).
- `python3 tools/check_live_commentary.py --surface records`: 35 REWRITE, 1 ROUTE, the same as the close-out sheet.
- "this world" counts in `cic-website/data/worlds/*.json` on `main` and `live`.

**Not checked.** Live replies (a model call; CLAUDE.md forbids it). Audio against text. Doc_01–Doc_10 prose. Rights, file by file. I did not re-run the engine tests; the free diagnostic of 2026-12-15 passed every CI job (close-out sheet, last table). Factual claims outside the vendored Library (for example how many Deo laudes inscriptions survive) are marked as a historian's knowledge, not checked against a file.

## 2. Done, with evidence

| Code | State | Rep. | Quotes found / total | via-authority | Contested | Honest limit | Doorway FK / FRE |
|---|---|---|---|---|---|---|---|
| alx | admitted | Theon | 26/26 | 0 | 5 | 4 | 7.3 / 65.7 |
| cappadocian | admitted | Chilo | 21/21 | 1 | 4 | 2 | 15.5 / 36.6 * |
| desert | admitted | Papnoute | 61/61 | 1 | 3 | 7 | 8.7 / 56.8 * |
| don | admitted | Fidelis | 5/5 | 2 | 13 | 8 | 19.4 / 24.4 * |
| gallic | admitted | Renatus | 110/110 | 0 | 5 | 2 | 8.6 / 59.4 * |
| hal | admitted | Albina | 32/32 | 1 | 7 | 4 | 7.6 / 62.1 |
| ijc | admitted | Marius | 39/39 | 1 | 7 | 7 | 7.1 / 68.4 |
| pahc | admitted | Chloe | 25/25 | 0 | 9 | 6 | 8.0 / 63.2 |
| rzg | admitted | Theophilus | 6/6 | 0 | 3 | 9 | 19.8 / 17.7 * |
| syr | admitted | Mar Yausep | 34/34 | 0 | 8 | 5 | 6.6 / 74.1 |
| witt | admitted | Nikolaus | 13/13 | 0 | 4 | 3 | 9.0 / 53.0 * |
| lpc | built | Datus | 86/86 | 0 | 4 | 9 | 8.3 / 63.0 |

`*` fails the bar (FK ≤ 10 and FRE ≥ 60).

**Proven by a file or a check:**
- **Every quote is in its vendored source: 458 of 458, with no wording errors.** That is 92 more quotes than in October, 86 of them lpc's. The four I read by hand differ only by scan noise or a gloss:
  - `cappadocian.quote.basil-on-common-life`: a footnote "1" sits inside the sentence (`basil_ascetic-works-longer-shorter-rules_clarke1925.txt:13190`).
  - `ijc.quote.ammianus-roman-luxury`: the scan reads "1 do not deny" for "I do not deny" (`ammianus-marcellinus_roman-history_yonge1862.txt:23191`).
  - The two don quotes mix Latin with an English gloss. The Latin is in Ziwsa (`optatus_libri-vii-lat_ziwsa1893-csel26-tei.txt:3357`). These are October's R10 and R11.
- **The verbatim gate is real and in CI.** `gate_quote_verbatim` (`engine/m1/quote_verbatim.py:746`) checks every `verified-direct` quote against a closed grammar of allowed differences. 451 of 458 quotes are `verified-direct`; each of the other 7 says in its `divergence_note` why it is not.
- **The confidence vocabulary is clean.** Values across `records/`: Documented 1308, Widely Accepted 972, Contested 267, Inferential-Thin 53, Dominant Modern Reconstruction 25. No other value is used in a field. The sweeps changed no confidence field, except one new gallic source record (`d0b07ae44`).
- **The October contradictions stay fixed after the sweeps.**
  - `records/hal/doctrinal_witness/hal.dw.suffering.md:50` now says grief without limit "was rebuked as unbelief".
  - `records/pahc/quote/pahc.quote.the-memoirs-of-the-apostles-are-read.md:31` keeps "are called Gospels".
- **lpc is well made.** I checked three of its records against their loci and found them faithful:
  - `lpc.story.numidicus` against Cyprian, Ep. 39 (`anf05_hippolytus-cyprian-caius-novatian.xml:32090-32118`), including Cyprian's own "burned (I should rather say, preserved)".
  - `lpc.story.the-psalms-on-the-wall` against Possidius 31 (`possidius_vita-augustini_weiskotten1919.txt:4925-4984`).
  - The same story's date, against Prosper's "V. kl. Sept." for 28 August 430 (`prosper_chronica-minora-1-lat_mommsen1892.txt:54205-54208`).
  - Datus's identity line says "not one man's biography" (`records/lpc/voice_craft/`, line 43).
- **Renderings improved.** Only 3 of 458 `modern_rendering` values fail FK/FRE, against 5 of 366 in October. Renderings with a sentence over 25 words fell from 60 of 366 to 21 of 458.
- **The moral-verdict sweep introduced no error that I found.** I read every hunk of `4de748403`. It removes later verdicts ("That was not simple justice", "We do not defend it") and keeps the events. One rewording I checked: Callinicum, 388 ("Ambrose used his power so those who burned it went free"). It is a fair summary of Ambrose's Ep. 40–41 outcome.

## 3. Changed since the close-out sheet

| Close-out item | Status then | Status now | Evidence |
|---|---|---|---|
| Scholarly R1 (records contradict sources) | Fixed | Fixed for the seven named. **A new case of the same kind**, not caught by the claim check, is N1 below. | §2; N1 |
| Scholarly R2 (no pushback evidence) | Open | Open, unchanged. No admission or pushback report is newer than October (`engine/m3/reports/`). The 2026-12-14 horizon test re-scored V7 answers offline (`Horizon-Guard/C_False_Alarm_Test.md`). | — |
| Scholarly R3 (arrival paragraph) | Partly fixed | Unchanged: six of eleven doorways fail (cappadocian, desert, don, gallic, rzg, witt). **`card.intro`, not rechecked in the sheet:** six of eleven fail (desert 8.2/54.4, hal 11.7/32.5, pahc 9.0/53.7, rzg 9.6/45.7, syr 8.4/55.4, witt 8.9/51.7), against seven in October. Three `card.summary` fail (hal, rzg, syr). Candidates obel 17.5/34.8 and meth 10.2/55.3 still fail. | `records/worlds/*.yaml` |
| Scholarly R4 ("this world") | Open | Open. 179 on `main` (170 on the eleven, 9 on lpc); 187 on `live`. | `cic-website/data/worlds/*.json` |
| `sources: []` with `verified-direct` | No ruling | **Answered below (M2).** The count is now 339, not 351. 315 are source records, where an empty list is coherent. The real defect is 24 rzg records. | YAML parse |
| October R6 (1543 treatise rests on Wikipedia) | Medium, not in sheet | **Changed.** The Contested record is gone. `witt.limit.1543-treatise-not-held` now says "we cannot say what it argued". The primary text is still not vendored. See L2. | `records/witt/honest_limit/witt.limit.1543-treatise-not-held.md:37-39` |
| October R7 (long sentences in renderings) | Medium, not in sheet | Much better: 21 of 458. | §2 |
| October R8 (commentary in records) | Medium | Partly fixed: 35 REWRITE, 1 ROUTE (40 and 5 in October). The October example is still there (`alx.quote.a-doctrine-they-would-not-have-taught`, body). | `check_live_commentary.py` |
| Two small points "not re-confirmed" | Open | **"Argued three days" (don) is a lead, not re-checked.** Two of the 411 sessions were mostly procedure, so "three days of the same books quoted against each other" (`records/don/doctrinal_witness/don.dw.scripture-and-the-african-fathers.md:42`) may overstate the record. Gallic's "one private word" was not re-checked. | — |

## 4. New risks, ranked

### Blocking

**N1. The voice now denies that its tradition held documents it famously held, and some of those documents are in the Library.** Needs independent re-confirmation.

*What happened.* Many honest limits were written in October as limits of the Library: "this library does not hold X", "X was not read". The horizon sweep of 2026-12-14 and the readability pass of 2026-12-15 rewrote them in the first person, from inside the world: "we do not hold X", "no text of ours", "nothing we hold". In a Representative's mouth, "we" is the historical community. So a gap in the project's shelf is now said as a fact about the sixteenth-century or fourth-century church.

Two things make it worse:
- the Library grew from 929 files in October to 3,382;
- no record's absence claim was re-tested against what was added.

*Scale.* First-person absence phrases ("we do not hold", "no text of ours", "nothing we hold" and similar) in the twelve packaged worlds number 113 on `main`, against 43 on `live`. witt has 67, rzg 23, don 11. The sweep commits removed 218 lines that named the Library or "this record". witt alone lost 102.

*Verified examples.*
- **Wittenberg names no Zwingli.** `records/witt/honest_limit/witt.limit.record-thinnest.md:59-61` (spoken when a participant asks where the record is thinnest) says: "No text we hold names Zwingli or the meeting at Marburg. Our founder uses one word for that side, 'Sacramentarians', once."
  - Luther's own letters in the Library say "I am also attacking the Sacramentarians" (`cic/texts/luther_letters-of-martin-luther_currie1908.txt:10737`). The file has 14 such hits and 26 for Zwingli. It is mapped to witt (`cic/corpus-map/lutheran-wittenberg-and-its-congregations.yaml:580-587`).
  - The Weimar edition vol. 30/3 is vendored, with the Marburg Colloquy reports and the signed Marburg Articles (`luther_werke-kritische-gesamtausgabe-bd-30-abt-3-deu-lat_weimar1910.txt`, header line 9; 141 Zwingli and 175 Marburg hits). It is also mapped to witt (same corpus map, lines 802-810).
  - Yet `records/witt/source/witt.source.marburg-articles.md` still says "NOT VENDORED", and `Build/worlds/witt/Open_Gaps_Tracking.md` OG-33 still says "awaiting acquisition".
  - Any Reformation historian knows Luther wrote against Zwingli by name, at length, in 1527–28.
  - This sentence is also on the public tradition page (`cic-website/data/worlds/lutheran-wittenberg-and-its-congregations.json`) and on `live`.
- **Geneva does not hold its own Ordinances.** `records/rzg/gravity/rzg.gravity.consistorial-church-discipline.md:36`: "We do not hold the 1541 Ordinances."
  - The Library holds the 1541 draft and the 1561 text (`calvin_opera-omnia-vol10-pars-prior-fra-lat_baum-cunitz-reuss1871.txt`, mapped to rzg at `cic/corpus-map/the-reformed-cities-zurich-and-geneva.yaml:183-189`).
  - It also holds the 1576 revision, whose own header says it was "acquired for the Reformed Cities … world build" (`calvin-geneva-council_ordonnances-ecclesiastiques-fra_tournes1735.txt:16-17`).
  - The sentence came in with the readability pass (`75ec93471`). Before it, the text said "still-unacquired", which was already stale. On `main` only.
- **The Saxony sentence.** `records/witt/force/witt.force.the-turk.md:38`: "no text of ours records any military event that touched Saxony." On `live` it said "no text in this library". Said by a Wittenberg voice whose window runs to 1580, it ignores the Schmalkaldic War and the surrender of Wittenberg in 1547 (historian's knowledge, not checked against a file).
- **A disclosure was removed on a sensitive subject.** `records/don/honest_limit/don.limit.fate-of-those-who-end-their-own-lives.md:27-28` now says "In our words that I know, there is no teaching on it."
  - The `live` version said Contra Gaudentium "was not read".
  - That work is vendored and quotes the Donatist bishop Gaudentius's own letters throughout (`records/don/source/don.source.augustine-contra-gaudentium.md:39`). It is the one Donatist voice known to defend a chosen death.
  - The sweep removed the only sign that the limit came from not reading.
  - This note concerns source fidelity only. The safety route is settled and not reviewed here.
- **A reconstruction became typical practice.** `records/witt/doctrinal_witness/witt.dw.the-household-we-can-describe.md:59` now calls the catechism evening "typical practice".
  - Before the sweep the same guard called it "a Tier 4 reconstruction".
  - The story it points to is `narrative_tier: 4` and Inferential-Thin.
  - The project-word removal raised the claim's strength.

*Failure scenario.* A Lutheran pastor asks Nikolaus how Wittenberg dealt with Zwingli. The voice says no text it holds names Zwingli, and that Luther used "Sacramentarians" once. The pastor knows *That These Words of Christ Still Stand* (1527). From then on he trusts nothing the voice says.

*Why blocking.* This is the class October ranked blocking: a record states as fact what sources, here the project's own vendored ones, contradict. The quote gates cannot catch it. The horizon reviews checked time-voice, not truth. The October claim check pre-dated the new files.

*Root cause.* Two things:
- an absence claim is written once and never re-tested when the Library grows;
- the horizon method had no rule for library-scope statements, so it voiced them as the world's own.

*Smallest fix.*
1. For each first-person absence phrase, re-test the claim against the world's current corpus map. Either correct it, or move it out of the voice into the Facilitator's register, where "our library does not hold" is true and honest.
2. Update `witt.source.marburg-articles`, OG-33 and the rzg Ordinances records to point at the vendored files.
3. Add a check that fails when a source record says `kind: unvendored` while its corpus map names a vendored file for the same work.

A second Opus pass should re-confirm.

### High

**N2. Donatism's honest limit on church buildings overstates absence as Widely Accepted.**
- *Evidence.* `records/don/honest_limit/don.limit.the-room-we-cannot-show-you.md:40-47` says four Deo laudes inscriptions are "the whole of what survives that you could touch". The record is tagged `Widely Accepted` (line 13). Its own source records say the archaeology row "names no author, no publication" and that Duval's corpus was "not read" (`don.source.numidian-basilica-archaeology.md:15-27`; the record's sources at lines 30-36).
- *What a historian knows* (not checked against a file): Deo laudes inscriptions in Numidia are many more than four. Excavated churches, such as the complex at Timgad tied to the Donatist bishop Optatus, are standard in the literature.
- The sentence predates the sweep and is on `live`. The sweep removed the Library scoping that went before it ("named anywhere in our own list of sources").
- *Failure scenario.* A student of North African archaeology hears "that is the whole of what survives" and concludes the voice invents certainty.
- *Smallest fix.* Re-scope the statement to what the world's sources hold, and drop the confidence to Inferential-Thin. Better: vendor or cite one public-domain survey and say what it shows.

**N3. Wittenberg's sharpest subjects rest on missing or unread primary text.**
- *Evidence.* The 1543 treatise is still unvendored (`witt.source.luther-von-den-juden-und-ihren-l.md`, `kind: unvendored`). The voice now says only that "we cannot say what it argued" (`witt.limit.1543-treatise-not-held.md:37-39`). That is honest, and better than October's Wikipedia route.
- *What remains.* A Lutheran voice of 1550 that "cannot say" what Luther's most notorious treatise argued will strike any reader as evasion. The German text (Weimar edition vol. 53) is in the public domain (not checked for a scan).
- *The wider pattern.* witt has 41 corpus-mapped files that no witt record cites, and rzg has 62. These are the worlds whose honest limits depend most on "not held" (my count from the corpus maps against `cic/texts/` paths in records).
- *Smallest fix.* Vendor WA 53. Then run a Library-thread pass on witt and rzg's mapped-but-uncited files before more absence claims are written.

### Medium

**M1. Six doorways and six card intros still fail the reading bar, and nothing gates them.** This is the close-out R3, with the card intro now measured (§3). It stays Medium here because it is October's finding. The gap is still that no gate reads registry display fields.

**M2. `sources: []` with `verified-direct`: the answer.**
- **Source records (315): coherent.** A source record is the source. Its `verified-direct` means the file and rights were checked at the cited lines (for example `alx.source.alexandrian-canonical-answers.md` and its body).
- **The 24 other records are all rzg: a defect.** They are 19 force, 3 demonstration, 1 gravity and 1 voice_craft records, each `citation_specificity: A`, `verified-direct`, mostly `Documented`, and none cites a source. Example: `records/rzg/force/rzg.force.1541-ecclesiastical-ordinances-consistory-founding.md:11-17`.
  - Their bodies point to Doc_08, not to a locus.
  - A reader cannot check "verified-direct" against nothing.
  - The schema expects a `divergence_note` when Documented rests on no verified source (`Artifact-1-Record-Schema.md:50`); these carry `null`.
- *Smallest fix.* Add the Doc_08 loci as `sources`, or lower the state to `named-not-rechecked`. Then add a gate: a non-source record marked `verified-direct` must cite at least one source.

**M3. Engine "via-authority" quotes have better witnesses on file.** `don.quote.emeritus-magno-argumento` still rests on the poor PL 11 scan, while Mansi IV carries the passage cleanly (October R10, unchanged). The engine sweep fails it (engine report, 6 failures). Low effort to fix.

### Low

- **L1. Voice horizon slips remain.** `records/witt/doctrinal_witness/witt.dw.a-death-begun-that-a-child-receives.md:59`: "What you call the rapture, in the form you know it, appears nowhere in our texts." A 1550 voice cannot know the form a participant knows. The gate lets "you" framing through.
- **L2. Stale counts in record bodies.** `alx.source.alexandrian-canonical-answers` says "Its 25 sources"; there are 26. This is commentary the clean-surfaces rule already covers.
- **L3. Card summaries below grade 8** (alx 5.4, gallic 5.0, don 5.9). A watch item, as in October.

## 5. The robustness question

**Would an outside church historian or seminary professor see this as robust, clean and well made? On quotes, yes, emphatically. On what the voice says around the quotes, not yet, and their first hour in the Reformation worlds would show it.**

**What they see in the first hour.**
- They open a quote record. The source, edition, file and line are named, and the words are really there. All 458 are.
- They see a five-level confidence scale actually used: 267 Contested and 53 Inferential-Thin tags, not everything marked Documented.
- They see Representatives written as composite voices with no invented lives.
- They read honest-limit records and are impressed that the system says what it does not know.
- Then they ask Wittenberg about Zwingli, or Geneva about its Ordinances. The voice says it holds no such text. For a specialist this is not a small slip. It is the kind of error a first-year student would not make. It makes them doubt every honest limit, because they can no longer tell honest absence from unchecked absence.

**What impresses.**
- Quote fidelity with an enforced verbatim gate.
- `not_for` lists that stop a quote being stretched.
- Contested claims modeled as data.
- Reviews logged round by round.
- A Library that is large, rights-checked and line-addressed.

**What undermines confidence.**
- Absence claims that are never re-tested as the Library grows, then voiced as the tradition's own ignorance (N1).
- Confidence tags that sometimes outrun the evidence the record itself names (N2; the 24 rzg records, M2).
- No outside scholar has read anything. Every review on file is an AI review, and the only document in `Build/Ministry/Scholarly-Review/` is an unsent draft brief.
- No pushback evidence on any current package (close-out R2).

**Ranked fixes to make the strength visible.**
1. Re-test every first-person absence claim against the current corpus map, and correct or re-voice it (N1). Add the unvendored-but-mapped check.
2. Have one outside Reformation or patristics scholar read one world. witt is the hardest test. Publish what they found and what changed.
3. Run one capped pushback set per admitted world on the current pins, and save the transcripts (close-out R2; Mark's call, since it costs money).
4. Give the 24 rzg records real citations, and gate `verified-direct` on having a source (M2).
5. Bring the six doorways and six card intros to the reading bar, and gate the registry display fields (M1).
6. Vendor WA 53 and work through witt's and rzg's mapped-but-uncited files (N3).

## 6. Best parts

1. **Quote fidelity:** 458 of 458, checked twice by independent methods, with an engine gate that would catch a single substituted word.
2. **lpc:** a new world built to a high standard. Its stories follow Cyprian and Possidius closely, and its quotes all verify (86 of 86, 67 exactly).
3. **A confidence vocabulary in real use,** with Contested and Inferential-Thin in quantity.
4. **The moral-verdict sweep:** careful, small and factually clean in every hunk I read.
5. **The renderings:** they now nearly all meet the bar, and long sentences fell by two thirds.

## 7. Questions for Mark

1. Should "we do not hold" stay in the Representative's voice, or should Library limits move to the Facilitator, where they are literally true?
2. May the fix pass re-test every absence claim against the current Library before the next promotion?
3. Will you approve one outside scholar reading Wittenberg before more worlds go live?
4. Approve one capped pushback test on the current packages (carried from October)?
5. For the 24 rzg records, add the Doc_08 citations, or lower them to `named-not-rechecked`?
