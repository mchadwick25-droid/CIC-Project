# don.contested.bishop-count-411-conference

Sentences read: 13 | supported+fair: 7 | stretch: 1 | unsupported: 1 | contradicted: 0 | false limit: 3 | rests on unvendored/editor: 1 | changed: 5 | held: 0

Fields read: claim (1), held_against (3 items, 5 sentences), concedes (4), use_note.means and not_for (3), sources loci.

## Changes
1. held_against item 2. OLD: "The corrected figure rests on one located tally, at one line (73363) of a 19th-century Migne scan this world's own Registry independently flags as 'notably poor OCR quality even by this corpus's own standards' -- legible despite that, but not a manuscript-certain reading placed beyond all doubt by the correction alone." NEW: "The Migne tally stands at one line (73364) of a 19th-century Migne scan this world's own Registry independently flags as 'notably poor OCR quality even by this corpus's own standards' -- legible despite that, but not a manuscript-certain reading. The same two figures stand in Augustine's own summary of the first day (Breviculus collationis I.14, in Petschenig's edition), so that tally is not the only one. But there the 279 counts the names on the Donatist mandate, absent bishops for whom others signed and one said to have died on the road included, not bishops seated; the 286 counts the names of the Catholics present." Classes: false limit ("rests on one located tally"), unsupported specific (line 73363; the tally is at 73364, line 73363 is blank). Passages: cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt, line 73364 ("licis  286,  et  ex  Donalislarum  parte  279."); cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt, lines 63374-63420 (Breviculus collationis, first day, ch. XIIII): "recitata sunt etiam eorum nomina ... inuenti sunt quidam, pro quibus absentibus alii subscripserunt. inuentus est etiam unus, qui ... diierunt eum in itinere esse defunctum ... respondit officium nomina Donatistarum episcoporum esse ducenta septuaginta nouem annuraeratis etiam illis, pro quibus absentibus alii subscripserant, computato et illo defuncto. catholicorum autem omnium praesentium nomina esse constitit ducenta octoginta sex"; and lines 63463-63465 ("et omnium nomina cum ipsis etiam, pro quibus alii subscripserant, ducenta septuaginta nouem subscriptio continebat"). Source: don.source.petschenig-scripta-contra-donatistas-csel51-53 (kind vendored; work "Scripta contra Donatistas, CSEL 51 and 53"; the Breviculus is not among the presence-only works in the world file's scope list).
2. concedes, last sentence. OLD: "What remains genuinely open is only the finer-grained certainty the 'simple, settled fact' framing implies -- this is the one located tally, from an editorial apparatus, on a scan of independently-flagged poor quality, not a cross-checked or independently-corroborated figure the way, for example, the Deo laudes acclamation's own epigraphic text is." NEW: "What remains genuinely open is only the finer-grained certainty the 'simple, settled fact' framing implies -- the Migne line is editorial apparatus on a scan of independently-flagged poor quality, and Augustine's Breviculus, which gives the same two figures, is his own summary of the acts rather than the acts' own roll. Neither shows 279 Donatist bishops seated: in the Breviculus the 279 counts names on the Donatist mandate, absent signers included." Class: false limit ("the one located tally ... not a cross-checked figure"). Passage: as change 1; that the Breviculus summarizes the acts: Petschenig lines 63368-63369 ("quae legat qui uoluerit in conscriptione gestorum").
3. use_note.means. OLD: "The reading with the firmest backing seats 279 Donatist and 286 Catholic bishops at the 411 Conference, but rests on one tally." NEW: "Two counts give 279 Donatist and 286 Catholic bishops at the meeting of 411, but others signed for some of the 279 who were not there." Classes: false limit ("rests on one tally"), stretch ("seats 279": the 279 are names, absent signers included). Passage: as change 1. Readability: FK 9.08, FRE 69.1.
4. use_note.not_for line 2. OLD: "a claim that any second tally backs the figure". NEW: "a claim that 279 Donatist bishops were present in person". Class: false limit (the line forbade a true claim). Passage: as change 1.
5. sources: Migne locus given its line (73364); new entry don.source.petschenig-scripta-contra-donatistas-csel51-53 (Breviculus I.14, lines 63374-63420 and 63463-63465). License public-domain, copied from the one existing entry for that source (don.force.transmission-through-hostile-hands). The record is etic, so the emic citation lists do not apply.

## Checked and left as it is
- claim: the contested position itself; left as the position held against.
- held_against item 3: the Migne line is set inside editorial matter in a two-column scan (lines 73355-73368 mix the tally with an unrelated paragraph on punishments). Fair.
- concedes, "the scan's 'Donalislarum' is a recognizable, checkable OCR error for 'Donatistarum'": line 73364 and line 73359 both read "Donalislarum". Fair. "286 Catholic figure": Breviculus line 63419-63420 agrees.
- held_against item 1 and concedes sentence 1 speak of this world's build documents, not of the texts; no passage bears on them. Left as they are.

## Held claims
None.

## Confidence
None changed. use_note.status set from reviewed to provisional because use_note.means and not_for changed.

## Removed body (verbatim)
```
Re-derived from Doc_02_Source_Ecology.md SS1's own 'Bishop-count correction at the 411 Conference' paragraph and don_Decision_Log.md's own 'World-build bishop-count correction (284 -> 279)' entry (grepped by header, not read in full at 745 lines -- the relevant paragraphs were read in full). relations[] carries the one gravity edge (G4, don.gravity.parallel-institutional-hierarchy) named in this script's own docstring under RECIPROCITY -- G4's own manifestations[] field already states this corrected figure directly. This record does not touch Cyprian, Augustine, or the rebaptism question, and does not bear on Article 29 Limb 2 in any way -- see this script's own docstring, THE TWO RESERVED QUESTIONS, item 2.
```

## Not settled
- The record's claim and several records outside this set say "279 Donatist ... bishops seated" (see return message). Augustine's Breviculus I.14 counts 279 names on the Donatist mandate, including absent bishops whose names others signed and one said to have died on the road; the Donatists present were fewer. One telling for the world is the project lead's to set.
- Dates: use_note.years 411 rests on the acts' own year; left as it is.
- held_against item 1 names build documents (Step0, Doc_01 to Doc_09, donlex015); not checked against the texts, since it makes no claim about them.

## Round 1 review fixes

- Finding 4 (Breviculus scope): no change; the reviewer (and part 9) judged the entry inside the source record's work line. Whether the Breviculus is licensed for claims is for the project lead.
- Ruling 3: the claim's own "seated" is the position held against; it stands. Other records that still say "seated" are listed in the return message.
- Matter 5: this record tells the 279 as names on the Donatist mandate and 286 as Catholics present (Petschenig lines 63415-63420, 63463-63465). Consistent. No edit made, body untouched.

## Round 2 review fixes (applied by the build thread)

- OLD "means: "Two counts give 279 Donatist and 286 Catholic bishops at the meeting of 411, but" NEW "means: "By one count, 279 Donatist and 286 Catholic bishops were at the meeting of 411, but"
- Each change answers a round 2 recheck finding for this record; the recheck file names the passage opened for it.

## After round 3 (applied by the build thread; not seen by a reviewer)

- OLD "means: "By one count, 279 Donatist and 286 Catholic bishops were at the meeting of 411, but others signed for some of the 279 who were not there."" NEW "means: "By one count, 279 Donatist bishops were named and 286 Catholic bishops were present at the meeting of 411. Others signed for some of the 279 who were not there."" Round 3 finding 1 (blocking). Passage: Breviculus I.14, cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt lines 63414-63418: "nomina Donatistarum episcoporum esse ducenta septuaginta nouem annumeratis etiam illis, pro quibus absentibus alii subscripserant ... catholicorum autem omnium praesentium nomina esse constitit ducenta octoginta sex".
- The two sentences were joined with ", and" because the use-note gate takes one sentence. Final words: "By one count, 279 Donatist bishops were named and 286 Catholic bishops were present at the meeting of 411, and others signed for some of the 279 who were not there."
