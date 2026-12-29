# ijc.quote.compelled-to-come-in

Sentences read: 9 | supported+fair: 7 | stretch: 1 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 1

Read whole. `text`, `speaker_or_author`, `license` not touched. `use_note.status` set from reviewed to provisional because `modern_lens_note` changed.

## Changes
1. `modern_lens_note`. OLD: "...which Augustine reads as authorizing legal compulsion into communion - the verse's whole later career in the West begins here." NEW: "Augustine reads it as a warrant for compelling people into communion by law." Class: STRETCH (an origin and development story about the verse's later use that no vendored text sets out). Held, not rewritten. The kept half is supported by The Correction of the Donatists ch. 6.24 (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 19611-19617): "For what else is the meaning of 'Compel them to come in,' ... if the power which the Church has received by divine appointment in its due season, through the religious character and the faith of kings, be the instrument by which those who are found in the highways and hedges ... are compelled to come in".
2. `modern_lens_note`. OLD: "'in its due season' means since Constantine." NEW: "'In its due season' means once kings had begun to serve Christ, as they did not in the apostles' time." Class: UNSUPPORTED SPECIFIC (Augustine does not tie the phrase to Constantine; in this treatise he names Constantine only as judge of Caecilianus' case, ch. 2.6, line 19376). Passage: ch. 5.19-20, lines 19508-19535: "they do not consider the different character of that age" ... "Seeing, then, that the kings of the earth were not yet serving the Lord in the time of the apostles" ... "But so soon as the fulfillment began of what is written in a later psalm, 'All kings shall fall down before Him'". Also ch. 6, line 19604: "she waited in the hopes of needing to compel no one, that the prediction of the prophet might be fulfilled concerning the faith of kings and peoples."
- The note was also split into short sentences for readability (grade 6.3, FRE 74.1). "'The faith of kings' means the emperors' Christianity" kept: ch. 5 speaks of "the laws of the emperors" made by kings who serve the Lord (lines 19400, 19513).
No locus added: the existing locus (chs. 6-7, lines 19616-19624) is the quoted passage and must stay first; the ch. 5 lines are given here.

## Checked and left as it is
- `text` matches the file at lines 19616-19624 (two sentences, gap marked by the ellipsis; second sentence cut at "was...").
- `modern_rendering` faithful to both kept sentences.
- `use_note.means`: "while admitting he once opposed such laws" is fair: ch. 7.25 (lines 19624-19628) "it seemed to certain of the brethren, of whom I was one, that ... we should not ask of the emperors to ordain that heresy should absolutely cease to be, by sanctioning a punishment to be inflicted on all".
- `confidence.divergence_note` matches the file's continuation at line 19624.
- `not_for` lines: plain claim lines.

## Held claims
- "the verse's whole later career in the West begins here". Searched every vendored file this world's source records name (grep for "compel them to come in" and "Luke xiv. 23" across the files named in `records/ijc/source/*.md`). Hits only in npnf104 (this treatise) and npnf101: Augustine's own Letters XCIII (line 37847) and CLXXIII (lines 53132-53144) and CCVIII (line 54399) use the verse the same way, and the editor's Prolegomena (lines 2450, 2896) mentions it; no ancient text there speaks of the verse's later career, and the editor's word may not be voiced. Would need a vendored ancient text inside this world on the verse's later use.

## Confidence
None.

## Removed body (verbatim)
The body held no `cic/texts/` path, only build talk, so it was emptied whole; the quote checker still finds the file from the source record's `edition` (quote-verbatim gate: 0 findings).
```
Verified verbatim against the vendored file at npnf104 line
19617. The two sentences are consecutive in the file with one
clause removed between them - after "find fault with being compelled"
the file continues "but consider whether they be so compelled," followed
by three sentences on the supper as the unity of the body of Christ and
on the Donatists' own compulsions, and then the chapter break at
"Chapter 7.—25." The gap between the two sentences is marked with an
ellipsis in the `text` field; the first sentence's dash spacing matches
the source's unspaced em dash ("hedges—that is... schisms—are").

The second sentence truncates at the verbatim point - "...the madness of
the Donatists was..." - with a real ellipsis marking the cut. The clause
that would continue it ("that although the madness of the Donatists was
to be checked, it should be by other means") is a paraphrase, not
Augustine's wording, and lives in confidence.divergence_note instead of
the quoted text. Verified character-for-character against the vendored
file.

WHY THIS BELONGS TO THIS WORLD AND NOWHERE ELSE.
ijc.gravity.orthodoxy-enforcement is a PRIMARY gravity whose own
divergence note concedes that its content rests more on modern
reconstruction than on surviving self-testimony, and whose three sources
were two church historians and a collection of creeds. This is the
missing thing: the mechanism defended in the first person by the man
using it.

AND THE SECOND SENTENCE IS WHY IT IS NOT PROPAGANDA. Augustine records
that he had held the opposite view, and names himself among those who
held it - "of whom I was one." The record of a change of mind about the
use of force, written by the man who changed it, is better evidence for
what the alliance did to the church than any account of it from outside.
At line 19704 he goes further and concedes the Donatists' own
description of the facts, that Catholics constrain them "by the violent
authority of the laws," disputing only the motive.

CARRIED WITHOUT ENDORSEMENT, and the world's own framing must keep it
that way: this argument is the intellectual foundation of centuries of
religious coercion in the West. It is here because it is this world's
own voice, which is exactly the point, and the discomfort is the
participant's to have rather than the record's to manage away.
```

## Not settled
- Dates: `speaker_or_author` "c. 417" and "imperial tribune Boniface" (the editor's summary at line 19307 calls Boniface "Tribune, and afterwards Count in Africa", from Epistle 220; that is the editor's word, not Augustine's in this treatise). `speaker_or_author` may not be changed; left as it is.

## Round 1 review fixes

Review: ijc_full_read_review_round1_part13_2026-12-20.md. Ruling 2 (`speaker_or_author` "c. 417", "imperial tribune Boniface"): not a spoken sentence and a field this pass may not change; left for the project lead. No other review part names this record (grep over parts 1-N). No dates to restore. Record not edited this round.

Scope check (FIX_FULL_IJC rule a-c): the record's one `sources` entry is inside its source record's `work` scope; no entry or locus clause was added by the pass; no possible widening to list.
