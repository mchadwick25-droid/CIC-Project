# alx full-read fix pass: independent review, round 1, part 14

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-alx`, HEAD `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`, base `6a47f10fec1d786618199a196adf3dbeee11e809`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 3 non-blocking findings; 0 dates to restore; 2 rulings; 2 items for the build thread)

## Records reviewed

| Record | Sentences changed | Result |
|---|---|---|
| alx.contested.didaskaleion-institution | held_against[0] rewritten (4 sentences), 1 sentence added to concedes, locus widened, status to provisional, body removed | Pass. All new passages checked and true. |
| alx.demo.couldnt-believe | 4 sentences changed or added across both turns, 2 sources added, body removed | Pass with one non-blocking finding (1). |
| alx.demo.going-to-hell | 2 sentences changed, 2 sources added, body removed | Pass. |
| alx.demo.marriage-ending | 1 sentence replaced by 7, 1 sentence reworded, sources widened, body removed | Pass with one non-blocking finding (2). |
| alx.demo.want-to-believe | 2 sentences changed, 2 sources added, body removed | Pass. One note on the held claim under rulings. |
| alx.demo.women-own-words | 2 sentences changed (one became two), 2 sources added, body removed | Pass with one non-blocking finding (3). |

Front matter, all six: no confidence mark changed (diff shows no `confidence` lines). The contested record's `use_note.status` moved from reviewed to provisional; `means` is one sentence; `not_for` has three lines. The five demonstrations in this world carry no `use_note` block at all, before or after this pass (grep of `records/alx/demonstration/` finds none), so the status rule has nothing to act on there. Every body is now empty. No record-talk word ("source(s)", "survives", "evidence", "attested", "documented", "preserved", "reach us") and no "modern" or scholar's name appears in any changed emic spoken field. The contested record's `claim` has no "modern", no scholar name and no late year.

## Findings

1. alx.demo.couldnt-believe, exchange[3].text. NON-BLOCKING.
   Words: "The bishops there condemned Arius, and later tellers say the emperor sent into exile those who would not sign."
   Passage: Socrates I.8, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 2952-2954 name five who would not receive the creed ("Eusebius bishop of Nicomedia, Theognis of Nice, Maris of Chalcedon, Theonas of Marmarica, and Secundus of Ptolemaïs"); lines 2964-2966 name whom the edict exiled: "an edict of the emperor sent Arius himself into exile, together with Eusebius and Theognis and their followers".
   Why: "those who would not sign" reads as all who refused. Socrates names two of the five as exiled (with Arius, who was not a signer). The synod letter in the same work (lines 3198-3200) says Theonas and Secundus "suffered the same condemnation", which is condemnation, not the edict. The sense is close, but the sentence says a little more than the passage.
   Fix: "The bishops there condemned Arius, and later tellers say the emperor sent him into exile with some who would not sign."

2. alx.demo.marriage-ending, exchange[1].text. NON-BLOCKING.
   Words: "He counted it as adultery to marry again while the other spouse still lived."
   Passage: Clement, Stromata II.23, `cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml`, lines 34980-34983: "the Scripture counsels marriage, and allows no release from the union ... and it regards as fornication, the marriage of those separated while the other is alive."
   Why: Clement gives this as what Scripture "regards", and his word is "fornication", not "adultery". "Adultery" is Origen's word (anf09 lines 37793-37797, "a woman is an adulteress ... while the former husband is still living"). The meaning holds; the wording blends the two teachers.
   Fix: "He said Scripture counts it as sexual sin to marry again while the other spouse still lives."

3. alx.demo.women-own-words, exchange[1].text. NON-BLOCKING.
   Words: "But none of their own writings were kept."
   Passage: the fixer's own check (notes, "Changes" 1) shows only that no writing by an Alexandrian woman is among the world's vendored files. No passage says such writings existed and were lost. I searched the Palladius files and anf08 for "Amma", "Syncletica", "Syncletice" and found none.
   Why: "were kept" implies there were writings that were then not kept. That is a small added claim the texts do not make. The limit record now says it more plainly ("The writings we have are men's").
   Fix: "But we have no writings by any of them."

No blocking findings. Every other changed sentence was checked against the lines given and holds:
- couldnt-believe: "called together the elders and teachers of the villages, and anyone else who wished could come" (npnf201 lines 41345-41347, "presbyters and teachers of the brethren in the villages,—such brethren as wished being also present"); "three days, from morning till evening" (lines 41354-41355); "if the teacher behind it were there in person, talk by question and answer would have been enough" (lines 41322-41324); "He loved and honored the teacher he answered, though he said the truth must be loved most of all" (lines 41312-41318, "I approve and love Nepos ... I hold him in the more reverence ... But the truth should be loved and honored most of all"). Later historian voiced as "later tellers": correct.
- going-to-hell: the verbatim Origen line matches Philocalia line 436 exactly. "Our teachers said something hopeful" is plural and holds: Clement Instructor I.8 (anf02 lines 20341-20343) and also Stromata VI.6 (anf02 lines 46499-46501, "God's punishments are saving and disciplinary, leading to conversion"). "Origen hoped further still: the apokatastasis" holds (anf04 lines 24234-24248). Narrowing from "Some among us ... Origen most boldly" was warranted: Clement's Stromata VII.2 "salvation of the universe" (anf02 lines 49951-49952) and VI.6 speak of saving punishment and preaching, not the restoration of all.
- marriage-ending: Clement II.23 (lines 34980-34983); Origen XIV.23 (anf09 lines 37713-37722: "some even of the rulers of the church have permitted a woman to marry, even when her husband was living, doing contrary to what was written ... not indeed altogether without reason ... this concession was permitted in comparison with worse things"). The voice does not call those rulers Alexandrian. The removed sentence "It is also silent on how we received them" was a false limit as the fixer says, because the participant asked about marrying again and both texts answer it. The kept first sentence ("No text of ours names a rule that closed baptism or the bread ...") holds: Timothy's Answer XV (npnf214 lines 44181-44184) calls it adultery but names no exclusion; Theophilus (lines 44230-44232) concerns a priest; the penance canons at lines 43465ff. are Basil's.
- want-to-believe: "some of us began" (Eusebius VI.3.1, npnf201 lines 32670-32674, "some of the heathen came to him"); Against Celsus III.51 (anf04 lines 44836-44846) supports testing and private teaching before admission.
- women-own-words: "Where they speak in our pages at all, others are telling what they said" (Palladius line 215, Melania reports Alexandra's words; Eusebius VI.5.3, npnf201 lines 32970-32974, Potamiaena's words told by others).
- didaskaleion-institution: I.1.1 (npnf201 lines 6878-6880, "It is my purpose to write an account of the successions of the holy apostles"); VI.3.1 (lines 32670-32672, "there was no one at Alexandria to give instruction in the faith, as all were driven away by the threat of persecution"); McGiffert's notes (lines 28539-28540 "involved in obscurity"; 28555-28557 "it had already in the time of Pantænus at least become a regular theological school"; 28564-28568 Jerome "giving no independent tradition, but merely draws his conclusion from the words of Eusebius"; "The date of the origin of the school is in fact entirely unknown"). Each line in the widened locus says what the locus says (32732-32733, 33040-33042, 36332-36335, 36553-36557). The editor is named as the editor, in etic fields only.

## Dates to restore

None. No AD year or span was removed or changed in these six records. "c. 215-230" and "from the late second century on" in the contested record are unchanged.

## Rulings on the fixers' unsettled items

- alx.contested.didaskaleion-institution, "Modern scholarship divides on whether any formal institution predates c. 215-230." This is in `held_against`, an etic field that is not voiced, so it is a policy item, not a spoken sentence. My reading: with the scholars' names held, no vendored text states the "c. 215-230" line or a split among scholars; McGiffert's note says the date of origin is "entirely unknown" and leans toward a school by Pantaenus's time. The sentence is unsupported by vendored text but is not contradicted by it. Moved to "For the project lead".
- alx.contested.didaskaleion-institution, the removed body sentence (voice never speaks of "the School" as a continuous institution). Build guidance, not spoken; the `not_for` lines carry it. Fair as handled.
- alx.demo.marriage-ending, the pointer in alx.limit.marriage. Not a spoken sentence in this record. See "For the build thread".
- alx.demo.women-own-words, the false limit in alx.limit.f5-women-own-words. Already fixed in this same diff: its `statement` now ends "When a woman speaks in them, it is a man who tells what she said." and its `means` says "men tell what they said". The demo and its limit record now agree. Settled.
- alx.demo.want-to-believe, held claim "sometimes for years". Removal stands, but the fixer's search missed one passage. Eusebius VI.30, npnf201 line 36681: Gregory and Athenodorus, "Remaining with him five years, they made such progress in divine things". That supports walking with a teacher for years. It does not say they waited years before baptism, and it was at Caesarea. So the old link "for years, before ever coming to the water" stays unsupported. Ruling: removal warranted; not an over-removal. If wanted, a true addition is "Gregory stayed with his teacher five years."

## Second read of unchanged records

The unchanged list for this part is empty. No second read was owed.

## For the project lead

- Whether "Modern scholarship divides on whether any formal institution predates c. 215-230" stays in the contested record's `held_against`, now that the scholars it rested on are held and no vendored text states it.

## For the build thread: same fault elsewhere

- alx.dw.doubt (not in this set, not changed in this pass), `witness` lines 49-51: "the bishop's answer was three days of open argument, not a condemnation." This is the added contrast the couldnt-believe fixer removed as a stretch (Dionysius did write against the teaching: npnf201 lines 41301-41303, "Dionysius opposes this in his books on the Promises"). The demo cites alx.dw.doubt for this story, so the two now tell it two ways.
- alx.limit.marriage (changed by another fixer): its `nearest_material` still lists only alx.quote.clement-possessions, alx.term.eucharistia and alx.dw.church-failure. Stromata II.23 and Origen's Commentary on Matthew XIV.23-24 carry English marriage teaching that the demo now voices. Not wrong; its `not_for` already guards against presenting the gap as absence.

## What was searched

- Diffs base to HEAD for the six records; the full working-tree text of each; each record's notes file.
- Every line range cited in the changed loci, read in the vendored files: npnf201 (6876-6886, 28536-28570, 32668-32676, 32730-32734, 32917-32923, 32952-32978, 33038-33043, 33199-33203, 36330-36336, 36551-36558, 36676-36690, 41284-41385), npnf202 (2950-2970, 3192-3202), anf02 (20336-20345, 27886-27894, 34976-34986, 40928-40934, 46495-46503, 49940-49960, 51750-51759, 52778-52790), anf04 (24230-24250, 44834-44848), anf06 (808-814, 2993-3023), anf09 (37708-37724, 37768-37800), npnf214 (44176-44186, 44226-44234), Palladius Lausiac History line 215, Philocalia line 436.
- grep in npnf202 for "Secundus", "Theonas", "would not subscribe", "banish".
- grep in anf02 for "salvation of the universe", "disciplinary", "chastisement" (Clement on restoration).
- grep in npnf201 and anf06 for "five years", "five whole years", "eight years", "Athenodorus" (the held "for years" claim).
- grep in npnf214 for "adulter" across the Alexandrian canons range.
- grep in the Palladius files and anf08 for "Amma", "Syncletica", "Syncletice"; grep in Palladius for women's writings.
- The current text of alx.limit.f5-women-own-words, alx.limit.marriage, alx.dw.doubt and alx.dw.councils, and the diff stat for related records.

Nothing in this set could not be checked.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
