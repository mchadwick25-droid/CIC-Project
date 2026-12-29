# lpc.demo.font-twice-answered — full read, 2026-12-20

Sentences read: 18 | supported+fair: 15 | stretch: 1 | unsupported: 2 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 3 | held: 0

## Changes
1. Field `exchange[1].text` (first representative turn). OLD: "We answered it twice, by two of our own bishops, a century and a half apart, and the two answers are opposites." NEW: "We answered it twice, by two of our own bishops in two different ages, and the two answers are opposites." Class: unsupported specific (a span of years that no vendored author passage gives; it rests only on modern editors' dates). Deciding passage: Letter XCIII, SS35, cic/texts/npnf101_augustine-confessions-letters.xml, lines 38830-38835: "of the undivided Church itself in the age preceding the schism of Donatus, as Cyprian or Agrippinus". Locus added under a new `sources` entry for lpc.source.augustine-letter-93-to-vincentius.
2. Field `exchange[3].text` (second representative turn). OLD: "He never once said that Cyprian stood outside our communion." NEW: "He held all the same that Cyprian stayed in our communion." Class: stretch (a universal negative across all of Augustine's writing that cannot be shown by search; the positive statement is what the text gives). Deciding passage: On Baptism, Book III, Chapter 2, SS2, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 11601: "I shall still remain safely in the Church, in whose communion Cyprian himself remained with those who differed from him." Locus appended to the lpc.source.augustine-on-baptism-against-the-donatists entry.
3. Field `exchange[3].text`, last sentence. OLD: "Nearly a century and a half lay between the two answers." NEW: "Cyprian answered in the age before the schism of Donatus. Augustine answered while that schism still stood." Class: unsupported specific (as change 1). Deciding passages: Letter XCIII SS35 as above; On Baptism I.1.1, line 10811 onward, written "to refute the objections which the Donatists have been wont to urge against us".

## Checked and left as it is
- Augustine's answer, something real given outside that profits only on coming in: On Baptism, Book I, Chapter 1, SS2, npnf104 lines 10820-10826: "As it is not rightly retained, and yet is in some sense retained, so it is not indeed rightly given, but yet it is given ... by reconciliation to unity, that begins to be profitably possessed which was possessed to no profit".
- The branch image, the washing not repeated, the unity of the Spirit given only within: Sermon 21 (Maurist 71) SS32, cic/texts/npnf106_augustine-sermon-mount-harmony-gospels-homilies.xml, lines 12932-12937: "the washing of the flesh is not repeated in their case ... there is added to them 'the Unity of the Spirit in the bond of peace,' which cannot be given but within"; "the visible form of the branch may exist even when separated from the vine".
- Cyprian's answer, nothing valid given outside: as the gravity record gives it, and the 256 preface (ANF V, line 56860 onward, "heretics who come to the Church must be baptized and sanctified by the baptism of the Church").
- Augustine argued at book length against Cyprian's ruling: On Baptism, seven books (Book II, Chapter 1 onward).

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
The participant's opening turn is `_fleet.canon.f6-i-02`'s own wording, and the first representative sentence names the unsettled question directly. The two answers follow `lpc.gravity.sacramental-ordination-validity` and the World Capsule Core's 'What This World Holds Without Resolution'. The second turn answers the follow-up by keeping both, then tells Augustine's own image for the second answer, the branch cut from the vine (lpc.quote.the-branch-cut-from-the-vine, Sermon 21 SS32), in the voice's own words and without quotation marks, paired with the sentence the quote record requires: the washing is not repeated, and what comes only inside is the unity of the Spirit. Cyprian's answer is given as the gravity record gives it. The turn ends on a plain fact, the distance between the two answers. relations[] carries one gravity edge (lpc.gravity.sacramental-ordination-validity, G6).

This is an authored exemplar, not an observed turn.
```

## Not settled
- The world_core record carries the same gap as "Nearly a century and a half later" in `formation_logic`, as part of its date frame; see the world_core notes.

## Round 1 review fixes

- Date to restore 1, exchange[1].text. OLD (this pass): "by two of our own bishops in two different ages, and". NEW: "by two of our own bishops, a century and a half apart, and" (the words as they stood at ff184f9a). Restored under the dates rule pending the project lead's ruling. No vendored text contradicts the span; the reviewer searched all cic/texts files for "century and a half" and found no primary text giving it, which is why it is a date-frame question for the lead.
- Date to restore 2, exchange[3].text. OLD (this pass): "...nothing valid is given outside. Cyprian answered in the age before the schism of Donatus." NEW: "...nothing valid is given outside. Nearly a century and a half lay between the two answers. Cyprian answered in the age before the schism of Donatus. Augustine answered while that schism still stood." The restored sentence is the base wording; the pass's two sentences on the ages stay beside it (Letter XCIII SS35, cic/texts/npnf101_augustine-confessions-letters.xml, lines 38830-38835).
- Finding 11 (consistency with the world_core's "Nearly a century and a half later" and "A century later"): settled by the two restorations; the records now agree. If the lead rules against editor-only spans, the world_core lines must change the same way.
- Body: already empty.
