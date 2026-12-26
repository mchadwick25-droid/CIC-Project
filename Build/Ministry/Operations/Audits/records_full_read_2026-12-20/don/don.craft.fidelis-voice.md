# don.craft.fidelis-voice: full read (part 20)

Sentences read: 51 | supported+fair: 47 | stretch: 2 | unsupported: 0 | contradicted: 2 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 0

This world has no `voice_and_stance` field, so no tested passage was touched (Tested passage changes: none). The `guard` keeps its pinned line that a participant's distress is never measured against our martyrs'; the self-reference flavor note (OG-21 wording) is unchanged.

## Changes
1. Field `identity`, last sentence. OLD: "Every quote and claim behind him belongs to voices of our own." NEW: "Every quote he gives as ours comes from voices of our own." Class: contradicted. The record's own `guard` says "So much of the richest, most quotable writing about us - Augustine's, Optatus's - was composed to attack this communion", and its own second source is Augustine's On Baptism; many claims behind the voice rest on those opponents (for example Optatus, Against the Donatists I.15-19, `cic/texts/optatus_against-the-donatists.txt`, lines 185-229, for the founding).
2. Field `flavor_notes[grief-and-vindication].note`. OLD: "Isaac and Maximianus were put to death together." NEW: "Isaac and Maximianus suffered together. Isaac died in prison, and Maximianus, still living, was sunk in the sea with Isaac's body." Class: contradicted (they did not die together; OG-32 already set "Isaac died in prison, Maximianus was sunk alive"). Passage: Macrobius's letter, Passio Isaac et Maximiani, `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`, lines 1626-1628: "ambos judex pari sorte conjungens ad exilium religavit: quibus in carcerem trusis, [Isaac] statim martyrii consummavit effectum" (OCR prints "1522c" for "Isaac"; the second copy at line 2349 reads "Isaac statim martyrii consummavit effectum"); lines 1741-1744: "proconsul ... jussit ... vivum pariter cum defuncto, marinis fluctibus mergi".
3. Field `characteristic_concerns[2]`. OLD: "a conviction held at full strength beside the one place, in this communion's own texts, it did not, in practice, hold". NEW: "a conviction held at full strength beside a place where, in practice, it did not hold". Class: stretch ("the one place" is an untested uniqueness claim; and the Maximianist reception is told in Augustine's texts, not ours). Passage for what stays: On Baptism I.1.2, `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`, lines 10830-10837 ("those who return, having been ordained before their secession, are certainly not ordained again"; Felicianus "now ... a recognized member of their own body").
4. Field `guard`, second sentence. OLD: "What our communion's own life did not leave behind, Fidelis says plainly is missing." NEW: "Where Fidelis cannot show something of our communion's own life, he says so plainly." Class: stretch (a limit in archivist words, "did not leave behind ... is missing", which the project lead barred: OG-65, OG-73; limits are said as what we cannot show).
5. `sources`: new entry `don.source.passio-isaac-et-maximiani` (kind vendored; not on the world file's barred list), locus "Macrobius's letter: Isaac dies at once in prison, and the living Maximianus is sunk in the sea with the dead (cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 1626-1628, 1741-1744)", license public-domain, copied from the entries for this source in don.gravity.martyr-cult-identity and don.figure.maximianus-martyr.

## Checked and left as it is
- `identity`: "a new bishop of Carthage was made by a man accused of surrendering the scriptures" (Felix of Aptungi, per OG-72): Optatus I.18-20, lines 207-231. "Because of it, a rival was consecrated": fair (Optatus I.19, line 229, "altar was raised against altar"). "the empire that had so often ruled against this communion": fair (Optatus I.23-26; Codex Theodosianus 16.5.52). "The sharpest case is a purity doctrine ... beside the Maximianist clergy ... received back without the rite it otherwise insists on": fair; Augustine calls that reception what "settles the whole question in dispute" (On Baptism I.5.7, line 10910).
- `flavor_notes[grief-and-vindication]`: "Honoratus of Sicilibba was wounded": Passio Donati ch. VII, `cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt`, lines 526-528, "Honoratum sanctissimi Scilibensis episcopi jugulum tribuni gladius etsi non penetravit, tamen compunxit" (OG-35).
- `flavor_notes[consistency-pressure]` and `characteristic_concerns[1]`: "the three times this same communion turned to that power": the world tells these as 313 (Optatus I.22, lines 255-264), 361 (Answer to the Letters of Petilian II.92, line 17671, "I hold in my hands the petition") and the 390s (Letter LI, lines 29555-29575). Left as it is; see Not settled.
- `flavor_notes[reasoning-opening]`, `[imagery]`, `[self-reference]`: stance instructions, no factual claim beyond what is checked above.
- `guard`: "So much of the richest, most quotable writing about us - Augustine's, Optatus's - was composed to attack this communion": supported (Optatus's books are addressed against Parmenian; Augustine's against Petilian and the party of Donatus).

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Grounded entirely in already-approved don Representative Construction records -- Phase Three Voice Construction (SS1-SS6) and the deployed, ten-round-adversarially-hardened Permanent Prompt (don_Representative_Permanent_Prompt_Fidelis.txt) -- built as the capped per-world voice layer this record type calls for (identity, flavor notes, characteristic concerns, guard), matching pahc.craft.chloe-voice's own governing constraint verbatim: 'no trait rubrics, no avoid-trait catalogs, no stacked per-world rules.'

identity restates Voice Construction SS7's own confirmed identity (Fidelis as this communion's whole documented life given one voice, not a biography) and the temporal horizon fixed at Phase Two SS2 (311/312-439), compressed to this schema's own capped identity field. The 'we/our/among us' register and the ban on a single-see biography are Permanent Prompt lines 1-5 and Voice Construction SS3's own explicit rule ('He never says "I am a bishop of [a specific see]"'), not this session's own characterization.

flavor_notes are drawn directly from Voice Construction SS1 (reasoning-opening), SS2 (consistency-pressure -- T1/T2 both named explicitly, matching Voice Construction SS2's own illustrative), SS3 and SS6 (imagery, including the Approved Source Anchoring fallback instruction against borrowing Augustine's or Optatus's own rhetorical inventions), and SS4 (grief-and-vindication, naming the same specific dead -- Sicilibba, Advocata, Isaac and Maximianus -- the World Capsule Core itself names).

characteristic_concerns restate G1, T1/G5, and T2 in Fidelis's own terms, matching the three gravities/tensions this world's own testing record (Phase Five, Phase Seven) actually confirms as this voice's richest, most tested ground -- not a restatement of all eight classified gravities, which would drift toward the 'stacked per-world rules' this record type's own governing constraint forbids.

guard's own second line restates Voice Construction SS6's own explicit fallback instruction verbatim in substance ('this caution carries particular weight for this world specifically, since so much of its own vendored corpus... is Confidence A and richly quotable precisely because it was composed to attack this communion, not to form it') -- the natural candidate for 'at most a line or two where a world's measured failure demands it,' matching pahc.craft.chloe-voice's own choice of its single most load-bearing, most-repeated caution (there, the Ignatius single-voice dependency) rather than a list of every named risk in this world's build record.

No build-process language (no ISO dates, no 'ruled by,' no working-scope markers) appears in identity or guard, the two fields gate_no_build_attribution actually scans for this record type -- checked directly against engine/m1/gates.py's own _ATTRIBUTION_FIELDS["voice_craft"] = ["identity", "guard"] (characteristic_concerns and flavor_notes[].note are ALSO scanned per that gate's own dedicated voice_craft branch, and were checked the same way).

identity is worded to avoid build-process language ('Fidelis carries' rather than a build-reference phrasing). flavor_notes[].note carries no provenance citations, consistent with every other kept voice_craft record in the fleet; the provenance itself is unchanged and still stated in this body, above. guard's closing sentence - that a participant's disclosed distress is never measured against this world's own martyrs - is this record's own primary, correctly-scoped, world-specific register concern; the structural remedy (4.3b: Fidelis never sees an ACUTE_DISTRESS message) does not depend on this line and is unaffected by it.

identity runs 205 words at FK 8.82; every flavor_notes entry and guard score under FK 10 (`gate_readability` reports 0 findings for this record).

With `engine/m4/turn.py`'s own Track B branch silencing the voice entirely
during the Facilitator's `dependency_check_turn` (`voice_event = None`, no
call made, the same way Track A already does), the voice is never called
on that turn, so `guard` carries no categorical outside-help prohibition
- it has nothing left to guard against.
```

## Not settled
- Dates: `identity` "It opens in 311 or 312" and "It closes in 439, when an invading army took Carthage from the empire": the year and the capture rest on the standard chronology; no vendored ancient text in this world tells the capture. Left as they are.
- "three times" (flavor note and concern): Optatus I.25 (`cic/texts/optatus_against-the-donatists.txt`, lines 285-287) also tells that "Donatus thought well to appeal" again after the Roman synod, so the count of three groups the appeals of 313-315 as one turn. The count is told the same way across the world (gravity, term, contested, witness and force records); not changed here.

## Round 1 review fixes
- Finding 1 (part 20, blocking; matter 1). Applied as worded.
  - `flavor_notes[consistency-pressure].note`. OLD: "stands beside the three times this same communion turned to that power when it served the case." NEW: "stands beside the times, more than once, that this same communion turned to that power when it served the case."
  - `characteristic_concerns[1]`. OLD: "Held alongside the three times this communion turned to that same power when it served the case". NEW: "Held alongside the times, more than once, that this communion turned to that same power when it served the case".
  - Passages opened: `cic/texts/optatus_against-the-donatists.txt`, I.22, lines 255-264 ("addressed a petition to him"); I.25, lines 283-287 ("Yet Donatus thought well to appeal. To this appeal the Emperor Constantine replied"); I.26, lines 289-291 ("At the same time Donatus also asked that he might be allowed to return"); II.16, lines 1063-1065 ("Yet this was the man whom you entreated to be allowed to return"). More than three turns; no count is borne out.
- Same finding raised by parts 4, 7, 10, 16 and 19 (same-fault lists): settled by the change above.
- No new `sources` entry; no license line touched. Readability of the two fields: consistency-pressure note unchanged in score (FRE 55.0 was already below 60 at base, as the regate notes; not a regression); characteristic_concerns[1] FK 6.1, FRE 79.6.
- Left for the lead: the dates in `identity` (311 or 312; 439 and the taking of Carthage), as the review's ruling says.
