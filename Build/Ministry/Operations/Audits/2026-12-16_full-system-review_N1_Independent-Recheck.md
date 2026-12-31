# Full-system review 2026-12-16, finding N1: independent re-check

**Re-checker:** Opus, a fresh session. I read only N1 and its evidence in `2026-12-16_full-system-review_scholarly-content.md`, then checked every item against git and the files myself. No model calls, no network. Refs: `origin/main` 7b1fbebb5, `origin/live` 03937ba75 (promoted 2026-11-21).

**Overall verdict: PARTLY CONFIRMED, and blocking.** The defect is real and larger than N1 shows. Records on `main` deny, in the tradition's own voice, documents that sit in `cic/texts/` and are mapped to that world. But N1 gets part of the history wrong. Three of the false sentences, including the Zwingli one, predate the sweep. They were first-person since October and are already on `live`. The sweep spread the pattern; it did not start it. The readability pass only re-split sentences.

## 1. The five named items

### 1a. Wittenberg "No text we hold names Zwingli": false claim CONFIRMED, cause NOT CONFIRMED
- (a) Now on `main`: `records/witt/honest_limit/witt.limit.record-thinnest.md:28` and `:60-61`. The same sentence is in `witt.dw.one-holy-church-forever.md:52` and `witt.demo.record-thinnest.md:22,54`.
- (b) History: the sweep (32fda82c3) and C+ (d8dd5746d) did not change this sentence. It came in with the October wording pass, cd2a1d672 and ef7790872 (2026-10-13). That pass replaced a library-voice locus ("NOT RECOVERABLE from this library") with "no text we hold names Zwingli". The September statement was first-person already ("what we hold").
- (c) Vendored and mapped to witt:
  - `cic/texts/luther_letters-of-martin-luther_currie1908.txt:10737` ("I am also attacking the Sacramentarians"). The file has 14 lines with "Sacramentarian" and 26 with Zwingli (e.g. :10186, :10198). Mapped at `cic/corpus-map/lutheran-wittenberg-and-its-congregations.yaml:580-587`.
  - `cic/texts/luther_werke-kritische-gesamtausgabe-bd-30-abt-3-deu-lat_weimar1910.txt` holds the Marburg reports and the signed Articles (header line 9). It has 124 Zwingli and 260 Marburg occurrences; N1 said 141 and 175, a small miscount. Mapped at the same corpus map, lines 588-595 and 802-811.
  - So "once" and "names no Zwingli" are both false.
- (d) On `live` too: same record, line 59; `live` holds both files and the map rows. It reaches participants three ways: the public page `cic-website/data/worlds/lutheran-wittenberg-and-its-congregations.json` (on main and live), `packages/witt/2026-12-15T17-33-12Z/compiled/prompt.txt` (3 hits) and `repository.json`.
- The stale records are as N1 says. `records/witt/source/witt.source.marburg-articles.md:21-24` reads "NOT VENDORED", `kind: unvendored`. `Build/worlds/witt/Open_Gaps_Tracking.md:2053` (OG-33) says the Articles "remain unvendored, access blocked". N1's quote "awaiting acquisition" is not the actual wording, but the substance is the same.

### 1b. Geneva "We do not hold the 1541 Ordinances": CONFIRMED, cause misattributed
- (a) `records/rzg/gravity/rzg.gravity.consistorial-church-discipline.md:36`.
- (b) On `live`, this was library voice: "rests on the still-unacquired 1541 Ordinances". That was already stale. The sweep 5e6cd8486 (2026-12-14) made it first-person: "neither the 1541 Ordinances nor the Consistory's own registers are in our hands". The readability pass 75ec93471 only split that into two sentences. So the sweep caused this, not the readability pass, as N1 says.
- (c) Vendored and mapped to rzg:
  - `calvin_opera-omnia-vol10-pars-prior-fra-lat_baum-cunitz-reuss1871.txt` holds the "Projet d'ordonnances ecclésiastiques, septembre et octobre 1541" (text at :1360-1363) and the 1561 text. Mapped at `cic/corpus-map/the-reformed-cities-zurich-and-geneva.yaml:183-197`.
  - `calvin-geneva-council_ordonnances-ecclesiastiques-fra_tournes1735.txt:16-17` (the 1576 revision) says it was "Acquired for the Reformed Cities ... world build". Mapped at :421-436.
- The same false claim appears in `rzg.force.1541-ecclesiastical-ordinances-consistory-founding.md:25` ("not in our hands"; `live` said "remains unvendored") and in `rzg.core...md:89` and `:133`.
- (d) On `main` only. It is in `packages/rzg/2026-12-15T17-30-42Z/compiled/prompt.txt`. It is not on the public page.

### 1c. "no text of ours records any military event that touched Saxony": PARTLY CONFIRMED, not blocking alone
- (a) `records/witt/force/witt.force.the-turk.md:38`.
- (b) On `live`: "no text in this library". The sweep 32fda82c3 changed it.
- (c) No witt-mapped file has Mühlberg or "Schmalkaldic War" (I grepped all 53 mapped files). Two files do touch it: `kidd_documents...1911.txt` (Interim 1548, :636) and Luther's Peasants' War writings, which name Thuringia (`luther_works-v4-selected_various1931.txt:11824-11832`).
- In context the sentence is about the Turk. Read literally, it is overbroad: a 1580 Wittenberg voice would know of 1547. This is historian's judgment, not a contradiction by a file.
- (d) On `main` only. It is in `repository.json` (retrieval), not in the prompt or on the public page.

### 1d. Donatist limit on those who end their own lives: PARTLY CONFIRMED
- (a) and (b): the spoken statement did not change. `records/don/honest_limit/don.limit.fate-of-those-who-end-their-own-lives.md:27-28` reads the same on `live` (line 28).
- The sweep c91c832e5 removed "Contra Gaudentium ... was not read" from `use_note.means` and `not_for` (live lines 43 and 46). Those fields compile into the prompt. Today's `means` says "The Donatist words we know hold no teaching" (`packages/don/2026-12-15T18-52-59Z/compiled/prompt.txt`).
- N1 calls this "the only sign" of the gap. That overstates it: `why_sources_cannot_answer` (main line 38) still says Contra Gaudentium was not read, and it is in `repository.json`. But the disclosure is gone from the prompt-facing layer.
- (c) The work is vendored at `augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt`, from line 73262. Whether it teaches on the fate of the dead is still unchecked, so the claim is untested, not shown false.
- I did not review the safety route; safety is settled.

### 1e. Wittenberg household "typical practice": CONFIRMED
- `records/witt/doctrinal_witness/witt.dw.the-household-we-can-describe.md:59`.
- On `live` (line 64), the guard said "a Tier 4 reconstruction". Sweep 32fda82c3 changed that to "sits as typical practice", and d8dd5746d to "what we hold is typical practice".
- The frontmatter (:16-19) and the cited story stay Tier 4 and Inferential-Thin. The guard is in `compiled/prompt.txt`. On `main` only.

## 2. The general claim, tested

**Scale.** I searched `records/` for first-person absence phrases: "we do not hold", "no text we hold", "no text of ours", "nothing we hold", "not in our hands", "has not come down to", "we hold no", "none of our texts" and similar.
- `main` has 108 lines: witt 65, rzg 21, don 11, others 11.
- `live` has 43 lines: witt 35, don 4, rzg 2, lpc 2.
- N1 counted 113 and 43, so the scale holds.
- By commit: the sweep commits added 74 such lines and removed 12. C+ (d8dd5746d) added 3 and removed 1. The readability pass (75ec93471) added 9 and removed 8, which is a re-split, not new claims.

**Sample.** I tested 24 statements against `cic/texts/` and the world's corpus map.

| class | count | items |
|---|---|---|
| A. False: the work is vendored and mapped to that world | **12** | see below |
| B. True of the Library, false as the tradition's own word | 7 | witt 1543 treatise (`witt.limit.1543-treatise-not-held.md:38`); *On Monastic Vows* (`witt.gravity.vows-chastity-and-marriage.md:85`); the visitation protocols (`witt.force.transmission-within-the-worlds-life.md:49`); the Latin of *De sermone Domini* (`lpc.quote.many-have-learned-to-offer-the-other-cheek.md:15`); Geneva's consistory registers (`rzg.core...md:118`); Dentière's argument (`rzg.limit.dentiere-and-womens-voice.md:39`); the Antirrhetikos (`desert.term.antirrhesis.md:49`). None of these is vendored. But the community that wrote or kept these works did "hold" them. |
| C. Defensible in the voice | 3 | Macrina's own words "have not come down to you" (`cappadocian.figure.macrina.md:31`); Karlstadt's own account of 1522 (`witt.story.return-and-the-eight-sermons.md:84`; the Enders volume holds 1524-25 pamphlets, not that account); Numidian church rooms (`don.limit.the-room-we-cannot-show-you.md:40`) |
| D. Unresolved | 2 | the-turk (1c); Contra Gaudentium (1d) |

**The 12 false claims (class A):**
1. `witt.limit.record-thinnest.md:28,60-61` (plus the demo copy). Zwingli and Marburg; see 1a. Since October, on `live`.
2. `witt.dw.one-holy-church-forever.md:52`. Same claim. Since October, on `live` and on the public page.
3. `witt.dw.a-confession-answered-not-a-vote.md:58`: "we hold no direct, vendored text of the Roman Confutation". Since October, on `live`. Contradicted by `corpus-reformatorum_v27-confutatio-et-apologia-confessionis-augustanae-lat-deu_bindseil1859.txt`: the Confutatio opens at OCR line 3640 (header :9). Mapped at `lutheran-wittenberg...yaml:116-124`.
4. `witt.limit.no-outsider-witness.md:80`: "since we do not hold it". Same file contradicts it. Sweep; `live` said "since it is unvendored".
5. `witt.gravity.bodily-presence.md:83`: "since we hold no text of it". Contradicted by Weimar 30/3 (the Marburg reports). Sweep; `live` said "Our library does not hold".
6. `rzg.gravity.consistorial-church-discipline.md:36`. See 1b. Sweep.
7. `rzg.force.1541-ecclesiastical-ordinances-consistory-founding.md:25`. Sweep.
8. `rzg.core.the-reformed-cities-zurich-and-geneva.md:89,125,133`: the Ordinances, and "For Marburg we hold no first-hand narrative". Contradicted by Weimar 30/3, which has Hedio's, Collin's, Osiander's and Brenz's reports and is mapped to rzg at `the-reformed-cities...yaml:1187`. Sweep.
9. `rzg.limit.marburg-bolsec-perrinist-narrative.md:58`. The same Marburg claim. Sweep; `live` said "no primary narrative is on hand".
10. `rzg.force.synod-of-dort-international-dimension.md:21`: "Delegates from Geneva and the Swiss Reformed cantons are said to have been among them. Nothing we hold confirms it."
    - `brandt_history-of-the-reformation-in-the-low-countries-v3_1722.txt:2300-2302` names the Swiss delegates, and Geneva's: "Fohn Deodatus, and Theodore Tronchin" (OCR for "John").
    - `synod-of-dort_articles-with-history-of-events_scott1831.txt:4458-4462` gives the invitation letters to Zurich, Bern, Basel, Schaffhausen and Geneva.
    - Both files are mapped to rzg (`:90`, `:1337`).
    - Sweep; `live` said "not yet independently verified against a primary vendored source".
11. `ijc.story.tome-that-would-not-bend.md:63`: "the complete acts, which we do not hold".
    - Mansi tom. 6 and tom. 7 carry the acts of Chalcedon: sessions I-III with Actio prima at line 53711, and sessions V onward.
    - Both are mapped to ijc at `imperial-juridical-christianity.yaml:572-593`.
    - Sweep; before it the text said "this build's base does not carry".
12. `ijc.story.vigil-in-basilica.md:62`: "We do not hold the law's own text". The January 386 law, CTh 16.1.4 "Damus copiam colligendi", is at `theodosianus-16_mommsen-meyer1905.txt:83731`. Mapped to ijc at `:1442`. Sweep; `live` said "not vendorable this build".

**How the 12 split:**
- By origin: 9 were made first-person by the sweep (main only). 3 have been first-person since 2026-10-13 and are on `live`.
- Already stale on `live`: in all 12, the contradicting file was already on `live`. So the `live` wording was stale too, but it was honest in register: a library limit, not a claim about history.
- Where they reach participants: 6 of the 12 are in a compiled prompt (witt 1-2 and 4, and rzg 6-8). All 12 are in `repository.json`. Only the Zwingli claim (items 1-2) is on a public tradition page.

## 3. Rule or scattered errors?

The cause is a rule gap, then applied fleet-wide. Scattered drafting errors do not explain it.
- **The horizon definition forces the change of person.**
  - `engine/m1/data/horizon_definition.yaml:112-129` (`project_language`) bans "vendored", "unacquired", "this record", "the build", "Source Registry" and record ids in every voiced field. Under the Change Order, it also bans them in guard text (`Build/Ministry/Features/Horizon-Guard/Change_Order.md:9`).
  - The Change Order says later knowledge "stays only in unvoiced fields". It says nothing about library-scope limits, which are not later knowledge.
  - So a writer told to remove "unvendored" from a voiced field had one in-world way left to say it: "we do not hold".
  - `Build/Ministry/Features/Horizon-Guard/sweep/rzg.md` shows this. Each such rewrite is tagged `project-language`, e.g. "remain unvendored" became "are not in our hands", and "no vendored primary narrative" became "we hold no first-hand narrative".
- **The decision log has no rule either.** The 2026-12-14 ruling (`CiC_System_Hub_Decision_Log.md:7467-7486`, items C+ and E) does not separate the two kinds of absence. The 2026-12-15 entries (:7496-7536) do not touch it.
- **The October pass shows the gap is older.** The same gap shows in the October wording pass (items 1-3). That pass also turned library gaps into "we hold", before any horizon gate existed. The sweep made a latent rule gap systematic.
- **A second, independent cause: no re-test.** No step re-tests an absence claim when the Library adds a file. All 12 contradicting files were vendored and mapped before the sweep, and none of the 12 claims was corrected.

**Root cause in one line:** no rule separates a Library gap from a loss in transmission, and the horizon definition's ban on library words, applied to voiced and guard fields, forces a Library gap into the tradition's own voice. Absence claims are also never re-tested as the Library grows.

## 4. Verdict and fix

| item | verdict |
|---|---|
| 1a Zwingli | false claim CONFIRMED; "caused by the sweep" NOT CONFIRMED (October, on live) |
| 1b 1541 Ordinances | CONFIRMED; caused by the sweep, not the readability pass |
| 1c Saxony | PARTLY CONFIRMED (person change yes; falsity is judgment, not file) |
| 1d Contra Gaudentium | PARTLY CONFIRMED (prompt-layer disclosure removed; statement unchanged; claim untested) |
| 1e typical practice | CONFIRMED |
| general claim | CONFIRMED in kind, wider than N1: 12 of 24 sampled are false against the world's own mapped files; 7 more are Library gaps voiced as history |
| **N1 overall** | **PARTLY CONFIRMED (substance confirmed, history corrected). Blocking stands.** It blocks promoting `main` to `live`. Items 1-3 are already live defects. |

**Smallest correct fix.** The fix is the rule. Patching sentences would leave the rule that made them.
1. **Fix the rule.** Add to the horizon definition and the Change Order the distinction between two kinds of absence:
   - A **transmission loss** (the work is lost or never existed) may be voiced, as "has not come down to you".
   - A **Library gap** is never voiced. It stays in an unvoiced field (`why_sources_cannot_answer`, `divergence_note`, locus) or goes to the Facilitator, where "our library does not hold" is true.
   - Add a gate: a first-person absence phrase in a voiced or guard field fails unless the record marks it as a transmission loss.
2. **Undo, don't patch.** Revert the sweep's absence rewrites to their unvoiced, library-scope form. Then re-test every absence claim (the 108 lines) against the world's corpus map, and correct the 12 false claims from the files cited above.
3. **Add the re-test.** Fail a source record that says `kind: unvendored` when its world's corpus map names a vendored file for the same work. Update `witt.source.marburg-articles`, OG-33 and the rzg Ordinances records to match.
4. **Restore two guards:** the Tier 4 wording in `witt.dw.the-household-we-can-describe` and the Contra Gaudentium disclosure in the don `use_note`.
