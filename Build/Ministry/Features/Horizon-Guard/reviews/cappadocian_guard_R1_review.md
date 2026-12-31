# cappadocian: guard-text cleanup (C+), review round 1

- World: cappadocian
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: `git diff HEAD -- records/cappadocian/` (164 `use_note.not_for` lines rewritten across 120 records; new `retrieval.prefer_instead` entries) and the "Guard text cleanup (C+)" log in `Build/Ministry/Features/Horizon-Guard/sweep/cappadocian.md`.
- Verdict: **REVISE** (seven findings, each with exact replacement text below)

## Checks run

1. **Mechanical check.** `guard_check.py HEAD cappadocian`: 165 changed guard lines, 9 listed. All 9 are judged below. I also read every changed `not_for` line against the line it replaced. I then paired every record id removed from a `not_for` line with the record's new `prefer_instead` and `relations`.
2. **Nothing else changed.** Each of the 120 files was compared against HEAD. The body, every top-level key, every `use_note` key other than `not_for`, and every `retrieval` key other than `prefer_instead` are unchanged. Every file parses as YAML. The `not_for` line count is the same in every record.
3. **Redirect targets.** The diff adds 128 `prefer_instead` entries; the log says 127 (finding 7). Each names a cappadocian record that exists and is voiced. None uses a guard phrase.
4. **Pointers dropped with no home.** 22 ids left a `not_for` line without going to `prefer_instead`. 15 of the targets are in the record's `relations`. The other 7 were reasons, not redirects ("when X carries its contested authorship"). Their targets have their own `retrieve_when`, so they can still be reached. **Accepted.**
5. **Scans and gates.** `scan.py cappadocian` prints `cappadocian 0 {}`. In `gates_world.py cappadocian`, no gate is above the baseline: readability 181 to 178, cells-required 91 to 90, and horizon 16 to 0. No finding is new against the baseline, once changed readability scores are set aside.

## The nine lines the mechanical check lists

- **dw.not-later-formulas** ("a misreading that Gregory of Nyssa's own words guard against"). The limit is kept, and the claim is true of the quote it replaces. **Accepted.**
- **dw.psalms-teach-the-singer** ("which nothing we hold gives"). See finding 1.
- **dw.wealth-answerable-to-the-poor**, line 1 ("quoted wording from the famine homilies, which we have not checked"). The limit is the same: no quoted wording from those homilies. "We have not checked" is true. The Greek of the famine homily is in `basil_opera-omnia-pg31-grc-lat_migne1857.txt` (content note: OCR line 22451), but no one has verified it. The new wording is more accurate than "we do not hold" would be. **Accepted.**
- **dw.wealth-answerable-to-the-poor**, line 2 ("the refused remarriage as typical, when it was one woman's resolve"). The record cites `story.macrina-refusal` as its own source. dw.macrina-and-its-cost tells the refusal as "the founding resolve" of one woman. The guard still bars treating the refusal as typical. Moving from "the record treats it as" to "it was" asserts nothing beyond what the world's records already voice. **Accepted.**
- **gravity.contested-church** ("which survives only through opponents"). Only the pointer was cut, and the target is in `relations`. **Accepted.**
- **quote.basil-against-delaying-baptism**, line 1 ("when we hold only an editor's excerpt"). See finding 4.
- **quote.basil-against-delaying-baptism**, line 2 ("a question that nothing we hold settles"). See finding 5.
- **quote.basil-on-antiphonal-psalmody** ("on which we hold nothing"). See finding 2.
- **quote.basil-on-common-life** ("an exact character match to the scan we hold, when the text corrects a misreading in the scan"). The limit is the same, and "ocr" became plain words. The other line ("the ordered day of prayer and work") moved its pointer to `prefer_instead` correctly. **Accepted.**

## The pattern behind most findings

The drafter changed several reasons scoped to a record ("the record lacks", "the vendored volume") into reasons about the whole library ("nothing we hold", "we hold only"). The limits themselves did not move. But those reasons now compile into the voice's guard section as statements about what this world has. Checked against `cic/texts/`, several are false. A Representative that says "we have nothing on that" when the corpus holds Gregory of Nyssa saying it is making a false claim of absence. That is fabrication, so these are real defects, not style points.

## Findings

**1. dw.psalms-teach-the-singer: false claim of absence (outside the scan, a "tidy" by the drafter).** "Which nothing we hold gives" is false. PG44 is vendored, and it holds Gregory of Nyssa's Life of Moses (`gregory-nyssa_opera-omnia-pg44-grc-lat_migne1858.txt`, heading at line 21263). At lines 25094–25110 Gregory is troubled by the killing of the Egyptian firstborn: "If one looks only to the history, how will a concept worthy of God be kept? ... Where is justice? Where is piety?" That is this world's own unease with violence in scripture. The limit stays; the false reason goes. Replace:
`  - any account of how this world felt about violence in scripture, which nothing we hold gives`
with
`  - any account of how this world felt about violence in scripture, which we do not give here`

**2. quote.basil-on-antiphonal-psalmody: the same false claim.** Replace:
`    - "any view of violence in scripture, which this letter never touches and on which we hold nothing"`
with
`    - "any view of violence in scripture, which this letter never touches"`

**3. quote.basil-on-his-retreat: false claim of absence, not listed by the check.** "Neither this letter nor anything we hold on stillness supplies" is false. Basil's Letter II to Gregory is held in `npnf208_basil-letters-select-works.xml`, around line 22305 ("Quiet, then, as I have said, is the first step in our sanctification..."). It gives a practical ordering of quiet, prayer and the reading of scripture. The old line named one record only. Replace:
`    - "a method for quieting an anxious mind, which neither this letter nor anything we hold on stillness supplies"`
with
`    - "a method for quieting an anxious mind, which neither this letter nor our teaching on stillness supplies"`

**4. quote.basil-against-delaying-baptism, line 1: scope widened to a falsehood.** The old line spoke of "the vendored volume", one volume (npnf208). The new line says "we hold only an editor's excerpt". PG31 is vendored, and its content note lists "the homilies on the Holy Spirit and on baptism". The limit is the same: do not present the whole homily as checked. Replace:
`    - "the whole text of the homily as checked by us, when we hold only an editor's excerpt"`
with
`    - "the whole text of the homily as checked by us, when the volume we quote from gives only an editor's excerpt"`

**5. quote.basil-against-delaying-baptism, line 2 ("cannot settle"): too broad.** Gregory of Nazianzus, Oration 40.28, is held in `npnf207_cyril-jerusalem-gregory-nazianzen.xml`, lines 38706–38726. There he advises baptizing a child at once if danger presses, and otherwise waiting until about the third year. That does not settle what this world did in general, so the limit is right. But "nothing we hold settles" invites the voice to deny the evidence that exists. dw.baptism-and-new-birth speaks in the world's own hedge ("we cannot tell you with confidence"), and this line should use it too. Replace:
`    - "a claim that this world baptized infants or did not, a question that nothing we hold settles"`
with
`    - "a claim that this world baptized infants or did not, a question we cannot settle"`

**6. dw.holy-spirit-honored: factual error introduced.** "When Basil's letter records only its occasion" is wrong. `quote.basil-on-the-doxology-challenge` comes from *On the Holy Spirit*, ch. 1 §3, a treatise, not a letter. Replace:
`    - "the doxology challenge as the whole dispute, when Basil's letter records only its occasion"`
with
`    - "the doxology challenge as the whole dispute, when the opening of On the Holy Spirit records only its occasion"`

**7. "We do not hold" carries a stale fact into the voice (five lines), plus a log count.** The old lines said "not vendored" or "unacquired". These became true-sounding first-person claims, and they are now false. PG29 holds the three books Against Eunomius (content note: from OCR line 98130). PG31 holds the moral and famine homilies and the martyr homilies on Julitta and Mamas. PG46 (Gregory of Nyssa) is also vendored. None has been checked. "Not checked" is the true reason and keeps each limit exactly. Replace:
- quote.basil-against-eunomius-ant: `"the three-book treatise Against Eunomius, which we do not hold and which is not this letter"` → `"the three-book treatise Against Eunomius, which we have not checked and which is not this letter"`
- term.anastasis and term.martys-martyrion: `"the martyr homilies as checkable texts, since we do not hold them"` → `"the martyr homilies as checkable texts, since we have not checked their wording"`
- term.phthonos: `"the verbatim sermon text, since we do not hold it"` → `"the verbatim sermon text, since we have not checked its wording"`
- term.pleonexia: `"the homilies as checked texts, since we do not hold them"` → `"the homilies as checked texts, since we have not checked their wording"`

Also correct the log under "Guard text cleanup (C+)": "127 new redirect lines" should read **128** (the diff adds 128 `prefer_instead` entries and removes none).

The unvoiced source fields of these records still say "unacquired" (term.martys-martyrion `divergence_note`, term.phthonos `divergence_note`). That is out of scope for this cleanup. It should be registered in cappadocian's `Open_Gaps_Tracking.md` as stale after the PG29, PG31, PG44 and PG46 intake. I have not edited it.

## The drafter's open question: should "the record says it cannot document" become "what we hold"?

**My view: no, not as a blanket swap.** Findings 1–5 show why. "What we hold" is a claim about the whole corpus, and in this world it is often false. The corpus now holds the PG volumes, and their Greek is unread. "The record" in these about 18 lines reads naturally, from inside the world, as *our record*: what has come down to us. The dw texts already speak that way ("the delay pattern is what our own record actually shows us"). Some of the lines really do mean one text ("Eunomius as the named target, since the record does not name him" means the sermon). The gate does not flag them, and they make no false claim.

If Mark wants them changed for consistency, do it line by line, never with "what we hold":
- Where the line restates the record's own hedge, use the world's hedge: "which we cannot say", or "a question we cannot settle".
- Where "the record" means one text, name it: "since the sermon does not name him".
- Check any line that would claim absence against `cic/texts/` first. Example: "a Cappadocian position on inherited guilt, which the record does not develop". PG46 holds Gregory of Nyssa's work *On Infants' Early Deaths*, which bears directly on that question. Turning this line into "nothing we hold develops" would add a new falsehood.

I recommend leaving these lines as they are in this cleanup. That keeps it to the pointer-and-library-terms scope the C+ ruling set.

## Out of scope, noted only

`records/cappadocian/doctrinal_witness/cappadocian.dw.macrina-and-its-cost.md` line 81 has body text: "This record cross-references the verbatim quote record ...". That is process commentary in a canonical file, it was there before this change, and the drafter did not touch it. Flagged for the owning thread, not edited.
