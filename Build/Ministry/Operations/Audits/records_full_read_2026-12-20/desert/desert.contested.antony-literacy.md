# desert.contested.antony-literacy

Sentences read: 11 | supported+fair: 6 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 4 | changed: 1 | held: 0

## Changes
1. `held_against[0]`. OLD: "The seven Letters attributed to Antony, if authentic, are the only surviving material in Antony's own voice rather than Athanasius's - Rubenson reads them ..." NEW: "The seven Letters attributed to Antony, if authentic, are the only writings set down under Antony's own name; his other words come reported in Athanasius's Life or in the sayings collections - Rubenson reads them ..." Class: FALSE LIMIT (the sayings give Antony's words outside Athanasius's book, e.g. cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, saying 39, line 1452, and saying 180, line 1732). Added desert.source.jerome-de-viris (kind vendored): npnf203 lines 41173-41180, "Anthony the monk ... sent seven letters in Coptic to various monasteries". `use_note.status` reviewed -> provisional.

## Checked and left as it is
- `claim`: "could not endure to learn letters" matches npnf204 Vita SS1, line 31221 (an editor's note sits between "learn" and "letters" in the file). SS72-73 (lines 32983, 32995-33008): "he had not learned letters"; "Whoever, therefore, hath a sound mind hath not need of letters". SS93 (lines 33566-33570): "not from writings, nor from worldly wisdom ... but solely from his piety". Supported.
- `held_against[1]` "Jerome's independent mention of seven Antonian letters": supported by De Viris LXXXVIII.
- `concedes` last sentence (withdrawal and elder authority attested across the sayings and the Pachomian record): fair (Budge vol. II chapters I and VII; Pachomian rules).
- `use_note` lines: true guards.

## Held claims
None.

## Confidence
None changed.

## Removed body (verbatim)
```
Re-derived from Doc_01 SS10, SS11 item 4 (source-level flag) and Doc_04
SS3 (the Confidence/Gravity Cross-Check treatment, routed specifically
to candidates 1 and 3 - see those gravity records' own body notes for
how each carries the "does not threaten classification" finding). This
record is the full contested_claim treatment those upstream documents
promised and multiple already-cleared step-3a/3b records cite by name
(desert.term.apatheia; desert.gravity.withdrawal;
desert.gravity.elder-authority) without yet having anywhere to point.

The claim as stated is deliberately the Vita's own portrait, not a
straw version of it - SS1 and SS72-73 are both verified directly
against the vendored file, not paraphrased from secondary description.
The held_against bullets are the two independent grounds this build's
own registered sources supply for doubting that portrait: the Letters'
own content (Rubenson) and the Vita's own compositional motive
(Brakke, desert.source.brakke-athanasius). The concedes clause narrows
to what this build can actually stand behind: authenticity, yes;
Origenist-influence specifically, genuinely contested, per Gould.

Register etic, matching alx.contested.origen-positions and
alx.contested.desert-attribution - a contested_claim record states and
weighs a scholarly disagreement in this build's own analytic voice, not
in a formation participant's voice, so no in-world speaker register
applies here.

concedes is worded in plain language rather than the controlled
formation_confidence enum term. David Brakke's reading, load-bearing in
held_against[2], is registered in sources[] above. desert.contested.alexandria-continuity's
own concession is built on this record's Rubenson/Letters thread rather
than on a claim about Evagrius (see that record's own body note),
matching the relation declared here.
```

## Not settled
- Rests on unvendored sources, left in place because holding them would empty the contested record: held_against[0] (Rubenson's reading), held_against[1] (manuscript attribution, Shenoute and Besa, Apophthegmata echoes), held_against[2] (Brakke), concedes (authenticity "reasonably well-supported"; Gould's counter-position). Source records desert.source.rubenson-letters, desert.source.brakke-athanasius, desert.source.gould-desert-fathers and desert.source.antony-letters are kind unvendored. For the project lead.

## Round 1 review fixes

Review: desert_full_read_review_round1_part12_2026-12-20.md. No finding against this record ("Passes").

- Sources slips only: four entries had no `license` line (antony-letters, rubenson-letters, gould-desert-fathers, brakke-athanasius, all kind unvendored). Added "license: in-copyright-consultation" to each. No spoken field changed.
- Left for the lead: the four unvendored-based elements (review, rulings).

- Lead, on license lines: a note above says `license: in-copyright-consultation` was added to entries for unvendored sources. Those lines were taken out again before the round 1 fixes were committed. At the base those entries had no license line, and they have none now. Whether such entries should carry one is with the project lead.
