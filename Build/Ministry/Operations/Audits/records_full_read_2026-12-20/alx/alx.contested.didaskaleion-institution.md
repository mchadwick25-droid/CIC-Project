# alx.contested.didaskaleion-institution

Sentences read: 11 | supported+fair: 8 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 3 | changed: 3 | held: 2

Record type: contested_claim, register etic. Fields read: claim (3 sentences), held_against (2 items, 2 sentences), concedes (4 sentences), use_note.means and not_for.

## Changes

1. held_against[0]. OLD: "Modern scholarship divides on whether any formal institution predates c. 215-230: the orderly succession derives almost entirely from Eusebius, whose Constantinian-apologetic project predisposes him toward tidy successions (the prior build carried the split as van den Broek 1995 and van den Hoek 1997 against Scholten 1995 - consult-only literature)". NEW: "Modern scholarship divides on whether any formal institution predates c. 215-230. The orderly succession derives almost entirely from Eusebius, who opens his history by saying his plan is to record successions (I.1.1). His own account also shows a gap: when Origen began, no one was left at Alexandria to give instruction, since all had been driven away by persecution (VI.3.1). The NPNF editor McGiffert calls the origin of the school obscure and its date entirely unknown, and holds that Jerome adds no tradition of his own to Eusebius (notes to V.10)." Class: rests on unvendored literature (the scholars' names and the "Constantinian-apologetic project" motive). The unvendored reason was replaced by grounds that vendored text with a source record in this world carries:
   - Eusebius, Church History I.1.1, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 6878-6880: "It is my purpose to write an account of the successions of the holy apostles".
   - Eusebius VI.3.1, same file, lines 32670-32674: "while he was lecturing in the school, as he tells us himself, and there was no one at Alexandria to give instruction in the faith, as all were driven away by the threat of persecution".
   - McGiffert's endnotes to V.10.1, same file, lines 28539-28540 ("The origin of this school of the faithful, or "catechetical school," in Alexandria is involved in obscurity"), 28564-28568 (Jerome "is evidently, however, giving no independent tradition, but merely draws his conclusion from the words of Eusebius"; "The date of the origin of the school is in fact entirely unknown"). These are a modern editor's judgments, named as his, in an unvoiced etic field (FULL_ADD item 2).
2. concedes. Added one sentence: "The NPNF editor McGiffert, while calling its origin obscure, still judges it a regular theological school by Pantaenus's time (notes to V.10)." Reason: the same vendored editor's note that the held_against now cites leans the other way on the institution question; leaving it out would make the record one-sided. Passage: lines 28555-28557, "it had already in the time of Pantænus at least become a regular theological school for the preparation especially of teachers and preachers".
3. sources[0].locus. OLD: "V.10-VI.6 (the succession scaffold - the contested construction itself)". NEW: the same, widened to VI.26 and VI.29 (the claim names Heraclas and Dionysius) with exact lines: Pantaenus had charge of the school (28538-28540, 28561-28568), Origen in his eighteenth year (32732-32733), Clement succeeded Pantaenus (33040-33042), Origen left the school to Heraclas (36332-36335, VI.26), Heraclas succeeded by Dionysius (36553-36557, VI.29); plus I.1.1 (6878-6885), VI.3.1 (32670-32674) and the editor's notes (28539-28568).
4. use_note.status reviewed to provisional (record content changed).

## Checked and left as it is

- claim: "The 'Catechetical School of Alexandria' was a formal school. It had a line of heads that did not break, from the late second century on. The line ran Pantaenus, Clement, Origen, Heraclas, Dionysius and so on." This is the contested claim stated for testing. Every name in the line is in Eusebius at the lines above; Pantaenus appears under Commodus (V.9-10). Kept. No "modern", no scholar name, no late year (horizon gate).
- held_against[1]: "Clement's own writings never describe a formal school institution he headed". A limit, tested. Searched Clement's Exhortation, Instructor, Stromata and Who is the Rich Man (anf02 lines 15090-57490) for "school", "catechetical", "succeeded", "my teacher" and read the hits. Stromata I.1 (lines 27478-27498) tells of the teachers he heard and the last one he found "concealed in Egypt", with no word of heading a school; every "catechetical school" hit is the ANF editor's footnote or elucidation (27490, 31559). The Eclogae under alx.source.excerpts-of-theodotus has one "our Pantaenus" and nothing on a school. True; kept.
- concedes, existing sentences: a tradition of learned Christian teaching in Alexandria is carried by Clement's Stromata I.1 (teachers heard), Eusebius V.10, VI.3, VI.6, VI.26, VI.29 (teachers and pupils). Fair; kept.
- use_note.means ("held open, since it rests almost entirely on Eusebius"): fair, given the passages above. not_for lines name claims; kept.

## Held claims

- Words taken out: "whose Constantinian-apologetic project predisposes him toward tidy successions" and "(the prior build carried the split as van den Broek 1995 and van den Hoek 1997 against Scholten 1995 - consult-only literature)". Searched every vendored file named by an alx source record (grep -i for "Broek", "Scholten", "van den Hoek"); the only hit is an unrelated Scholten on another question in the Eusebius notes (npnf201 line 15044). No vendored text states the "Constantinian-apologetic" motive for the Alexandrian succession. Needed: a vendored copy, with a source record, of R. van den Broek 1995, A. van den Hoek 1997 and C. Scholten 1995, or another vendored text that states the motive.

## Confidence

None changed.

## Not settled

- Dates: held_against[0], "Modern scholarship divides on whether any formal institution predates c. 215-230". Left as it is under FULL_ADD item 1. It rests only on the unvendored scholarly literature named in the held parenthesis; no vendored ancient text contradicts it. With the names held, the "divides" sentence itself now has no readable passage behind it; the project lead should decide whether it stays.
- The body's last sentence ("never of 'the School' as a documented continuous institution") was build guidance, now in the notes below; the not_for lines already carry the rule.

## Removed body (verbatim)

```
Carried from the prior build's Contested finding (its Doc_01/Doc_02
line, cleared through review), re-anchored: the HIGH author-gravity
screen on Eusebius's institutional claims IS this record. Voice
consequence for later steps: the Representative may speak of teachers
and the teaching tradition freely, but never of 'the School' as a
documented continuous institution.
```

## Round 1 review fixes

Review: alx_full_read_review_round1_part14_2026-12-20.md. No finding for this record; no change made.
The ruling on the `held_against` sentence "Modern scholarship divides on whether any formal institution predates c. 215-230" is left for the project lead, as the review directs.
