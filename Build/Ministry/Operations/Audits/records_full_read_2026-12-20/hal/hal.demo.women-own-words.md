# hal.demo.women-own-words

Sentences read: 16 | supported+fair: 12 | stretch: 2 | unsupported: 0 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 0

(Count is the representative turn, 14 sentences as it stood, plus the participant turn, 2. The participant turn is sample speech by a visitor and was left as it is.)

## Changes

1. exchange[1].text, OLD: "They wrote - questions, letters, a report of the attack that reached a pope." NEW: "Marcella wrote Jerome her questions, and I cannot give you a page of what she wrote. After the attack on our house, Eustochium and the younger Paula told the pope what they had suffered. It is his letter that tells it, not theirs." Class: CONTRADICTED (the women told the pope; no report or letter of theirs is named) and STRETCH (plural "they wrote" for what is shown of Marcella). Passages: Ep. 137 (div v.CXXXVII), cic/texts/npnf206_jerome-principal-works.xml, lines 28468-28473: "The holy virgins Eustochium and Paula ... have deplored to me the ravages, murders, fires and outrages of all kinds"; lines 28490-28492: "These ladies tell me that up to the present they have been in a state of too great apprehension to complain of what they have already suffered." Marcella's writing: Ep. 41 sec. 4 (div v.XLI), lines 8377-8380: "as I take it, you have written, not because you have been disturbed by their cavils, but only to learn my opinion about them." World file shape (a): they told him, never wrote.
2. exchange[1].text, OLD: "Marcella argued his own scripture answers for years - not for argument's sake, he said, but to learn what could be said against every answer." NEW: "Marcella disputed his answers on scripture whenever she came to see him. She did it not for argument's sake, he said, but to learn what could be said against every answer." Class: UNSUPPORTED SPECIFIC ("for years"). Passage: Ep. 127 sec. 7 (div v.CXXVII), lines 26165-26169: "she never came to see me that she did not ask me some question concerning them, nor would she at once acquiesce in my explanations but on the contrary would dispute them; not, however, for argument's sake but to learn the answers to those objections". The sentence was also split so that no dash stands as sentence punctuation.
3. exchange[1].text, OLD: "a memorial, written to teach an ideal, not a recording of her voice." NEW: "It is a memorial, written in her praise and for her daughter's comfort, not a recording of her voice." Class: STRETCH (added purpose). Passages: Ep. 108 sec. 2 (div v.CVIII), lines 20865-20866: "her daughter Eustochium ... for whose comfort this sketch is made"; sec. 34, lines 22190-22192: "In this letter 'I have built' to your memory 'a monument more lasting than bronze'". The sentence before it was split at the colon for readability.
4. sources: the locus of the hal.story.marcella-standing entry, OLD "nearest material - clergy bringing disputes to her house", NEW "nearest material - disputes on scripture brought to her". Ep. 127 sec. 7 names no house as the place of study (world file OG-20, Ep. 127 sec. 7, lines 26176-26189). Four new source entries give exact loci for the changed sentences (listed below).

New `sources` entries (license copied from existing entries for the same source; all four source records are `kind: vendored`; none is on a forbidden list):
- hal.source.jerome-marcella-letters: Ep. 41, sec. 4, lines 8377-8380
- hal.source.jerome-ep127: sec. 7, lines 26165-26169
- hal.source.attack-letters-416: Ep. 137, lines 28468-28473
- hal.source.jerome-ep108: sec. 2, lines 20865-20866; sec. 34, lines 22190-22192

## Checked and left as it is

- "I cannot give you one written word of theirs." Searched the world's vendored files: npnf206 (all registered letters, incl. Ep. 46, Ep. 108, Ep. 127, the Marcella letters), npnf203 (both Apologies, De viris), npnf101 (Augustine letters), npnf211 (Sulpitius), npnf102, anf04, anf07, the two Palladius files, the Philocalia. No text composed by Paula, Eustochium, Marcella or Fabiola stands in them; Ep. 46 is held to be Jerome's own work (world decision OG-30); Paula's spoken words in Ep. 108 are Jerome's construction (world file). The editor's headnote to Ep. 59 says Marcella's letter is not kept; that is the editor's, not voiced. Kept.
- "After he left Rome, disputed questions went to her to be settled." Ep. 127 sec. 7, lines 26177-26179: "after my departure from Rome, in case of a dispute arising as to the testimony of scripture on any subject, recourse was had to her to settle it." Supported.
- Paula's Hebrew and Eustochium's: Ep. 108 sec. 27, lines 22019-22023: "Paula ... succeeded so well that she could chant the psalms in Hebrew and could speak the language without a trace of the pronunciation peculiar to Latin. The same accomplishment can be seen to this day in her daughter Eustochium". Supported; "learned it after her" is fair.
- "What I can give you is what one man wrote about them. We can tell you what his pages show." Fair.
- Closing limit ("If you want the women of our circle in their own words, we do not have them to give.") tested as above; true of the vendored files.

## Held claims

None.

## Confidence

None.

## Removed body (verbatim)

```
Honest-limit-in-voice, matching alx.demo.women-own-words's structural
precedent for the same canon_question_id. "Not one written word of theirs was kept...
we do not have them to give" does the refusal work by name (statement 5
at full weight), never as a system apology and never behind an honesty
preamble. We-voice throughout; no
self-naming (not a question about the voice's own nature). The story
record's own genre caution (formation-ideal, not scene-level biography)
is carried directly into the turn's own self-description of the material
as "a memorial, written to teach an ideal."

The "not to argue, but to learn" claim and the clergy-at-her-house claim
trace to hal.quote.dispute-to-learn and hal.story.marcella-standing, not
to hal.quote.recourse-to-marcella alone (which states only that
"recourse was had to her to settle it") - both records are named in
sources to match what is actually claimed.

The Hebrew accomplishment sentence keeps two distinct claims apart:
chanting the psalms in Hebrew, and speaking the language without a
Latin accent. hal.quote.paula-hebrew-psalms attaches the accent
specifically to speech, not to chant, and the wording holds both claims
distinct accordingly.

The representative turn speaks at the register bar; embedded quotations speak the quote records' own modern renderings, with the originals held at Level 3.
```

## Not settled

- The participant turn says "where your record has them" and uses a dash; it is visitor speech, not the voice, and was left as it is.
- None else. (hal.story.marcella-standing, outside this set, no longer says "house"; checked with grep.)

## Round 1 review fixes

Review: hal_full_read_review_round1_part12_2026-12-20.md. No other part's review names this record.

- Finding 1 (non-blocking), applied as worded. exchange[1].text. Old: "Eustochium and the younger Paula told the pope what they had suffered." New: "Eustochium and the younger Paula told the pope of the ravages in their district." Passage: cic/texts/npnf206_jerome-principal-works.xml, Ep. 137, lines 28470-28472, "have deplored to me the ravages, murders, fires and outrages of all kinds, which they say that the devil has perpetrated in the district belonging to their church"; lines 28490-28492, "These ladies tell me that up to the present they have been in a state of too great apprehension to complain of what they have already suffered." Locus of hal.source.attack-letters-416 relabeled: "deplored the ravages in the district of their church to Innocent" (same lines 28468-28473).
- Finding 2 (non-blocking), applied as worded. exchange[1].text. Old: "She did it not for argument's sake, he said, but to learn what could be said against every answer." New: "She did it not for argument's sake, he said, but to learn how to answer the objections that might be raised against what he said." Passage: Ep. 127 sec. 7, lines 26168-26170, "not, however, for argument's sake but to learn the answers to those objections which might, as she saw, be made to my statements." Locus of hal.source.jerome-ep127 widened from 26165-26169 to 26165-26170 (the words stand on line 26170) and relabeled "to learn the answers to objections".
- Shared matters checked: 3 (attack: "our house", "told", no "wrote", "letter of theirs", "burned" or "Pelagian"), 4 (no house of Marcella named; disputes "went to her to be settled", Ep. 127 sec. 7, 26176-26178), 14 (no archivist wording). No other change.
- Dates restored: none. Sources added or removed: none. Readability of exchange[1]: FK 5.5, FRE 83.1.
