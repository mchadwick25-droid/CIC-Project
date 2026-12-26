# syr.dw.death-judgment

Sentences read: 20 | supported+fair: 18 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

## Changes
1. text. OLD: "and we sang the warning as urgently as the hope." NEW: "and we sang the warning alongside the hope." Class: STRETCH (comparative). Decides: Nisibene Hymns, npnf213 line 16122 ("rather ... the death of Sheol, than the life of Gehenna") and line 16846 ("gather them, into Gehenna"): warning is sung beside the hope; nothing weighs the two.
2. text. OLD: "We drew far less of a map of who exactly burns than people assume." NEW: "Our sage set out degrees of punishment, each by its deeds. But we made no list of who exactly burns." Class: STRETCH (comparison with what "people assume"; as worded it hid that the sage does set out degrees). Decides: Aphrahat, Demonstration XXII.22, npnf213 lines 28435-28450: "in respect of penalty, I say that all men are not equal ... Some shall go into outer darkness ... Others shall be cast into the fire ... every man according to his works shall receive his requital". The limit "no list of who" was tested: searched npnf213 and ephraim_prose-refutations for "Gehenna", "everlasting fire", "unquenchable"; no passage names groups who burn.
3. sources: XXII and Nisibene loci given exact lines; syr.source.bardaisan-book-of-laws added for the unchanged last sentence (anf08 lines 68966-68970).
use_note.status reviewed to provisional.

## Checked and left as it is
- Death ruled since Adam: XXII, lines 28000-28010. Sheol "receives the departed without distinction": Homily On Our Lord, line 22313.
- Death trembling, plundered: Nisibene Hymns, line 15889 ("Tremblings took hold on Death") and line 16131 ("none has plundered me like the Son of Mary").
- The Kingdom requites all and admits the invited with distinction: Homily On Our Lord, lines 22310-22314.
- "the door stands open while life lasts": XXII, line 28111 ("in that place sinners repent not"). Fair.
- Bardaisan's school line: anf08 lines 68966-68970.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Sheol idiom: Dem XXII, the death-cycle hymns, and the requites-all line.
```

## Not settled
None.

## Round 1 review fixes

- Finding 2 (blocking, sources): applied as worded. One `license: public-domain` moved up under the Nisibene Hymns entry; the Book of the Laws entry keeps one. Duplicate-key YAML load passes.
- Finding 3 (blocking, false limit): applied in other words. OLD "But we made no list of who exactly burns." NEW "Our teachers warned that some sins lead to Gehenna. But they named no man and no nation who must burn." Passages: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, On Admonition and Repentance 5, lines 23887-23889, "if it should go to Sheol with thee, thy road will be straight to Gehenna"; same homily, lines 23963-23965, "thy portion shall be with the adulterers, and thy hell with the fornicators"; Aphrahat Dem VIII.19, lines 26731-26736, "it is right for us to be afraid of the second death ... in outer darkness ... But as for the wicked who are not faithful, in the Resurrection woe to them". Why "no man and no nation" rather than the reviewer's "no person or people": the Nisibene Hymns name Satan in Gehenna (line 16899, "Sink thou in the dregs of Gehenna, O Satan!"; line 17498, "the Evil One in Gehenna") and send "the troublers" (Death, Satan, Sin and Sheol, Hymn LVI, lines 16803-16846) there, so a bare "no person" could be read as false. Searched npnf213 from line 13600 for "gehenna", "hell", "unquenchable", "shall burn": no human person or people is named as bound for Gehenna. Loci added: Aphrahat entry gains VIII.19 (lines 26731-26736); Three Homilies entry gains On Admonition and Repentance (lines 23887-23889 and 23962-23965). Text FK 3.7 / FRE 87 for the changed sentences; the field passes the gates. positions[2] ("the fate of each outsider is not mapped ... not in a roster") and use_note agree with the new wording and stay.
- Gate readability (m1_world): `positions[0]` OLD "Sheol's dominion is already broken - the hymns dramatize death's own defeat" NEW "Sheol's rule is already broken; the hymns show death's own defeat". Same claim.


## Round 2 recheck fixes

Applied from the round 2 recheck (the reviewer's minimal fix, checked against the lines the reviewer cites), by the build thread:
- OLD: "But they named no man and no nation who must burn."
  NEW: "Beyond Judas the betrayer, they named no man and no nation who must burn."


## Round 3 recheck

Round 3, the last round the cap allows, found the sentence "Beyond Judas the betrayer, they named no man and no nation who must burn." still a false limit: Aphrahat, Demonstration XXI.19, says of Jesus that "His accusers and they that crucified Him shall be burned in flames at the end" (cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 27881-27884). The build thread applied the reviewer's minimal fix, which is to delete the sentence. Nothing was written in its place. The sentence before it ("Our teachers warned that some sins lead to Gehenna.") was checked true in rounds 1 and 2. No fourth round was run; the deletion itself has had no review, and that is said in the round 3 file's disposition, the world's Open Gaps entry and the PR.
