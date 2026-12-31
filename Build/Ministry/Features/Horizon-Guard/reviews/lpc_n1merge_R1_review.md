# lpc - N1 / record-talk merge resolution, review round 1

Reviewer: Opus
Date: 2026-12-16
Cycle reset: the N1 merge and Mark's reconciling ruling are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.

Scope: `git diff HEAD -- records/lpc` and `git diff MERGE_HEAD -- records/lpc`, every voiced and guard line, against rulings 1-4 and checks (a)-(g). Window 246-430. No conflict markers remain.

## Changed records

| record | field | verdict | note |
|---|---|---|---|
| lpc.limit.the-silent-century | statement | PASS | Main dropped "We have not yet weighed them". That limit is build status, and it stays in `why_sources_cannot_answer` ("No ordinary-pastoral voice from in between has been assessed. Nine tractatus in Morin ..."), which is unvoiced. Not lost. |
| lpc.quote.a-hundred-thousand-sesterces, lpc.story.hundred-thousand-sesterces | claim_guards | PASS | "no source of ours" removed; the guard is still whole. |
| lpc.quote.many-have-learned-to-offer-the-other-cheek | use_note.not_for | PASS | |
| lpc.source.hartel-..., lpc.source.morin-... | source fields | PASS | unvoiced. The Morin file exists at cic/texts/augustine_sermones-post-maurinos-reperti-lat_morin1930.txt. |
| lpc.term.compel-them-to-come-in | use_note.not_for item 2 | PASS | main's fact (an earlier letter against coercion). |
| **lpc.term.compel-them-to-come-in** | use_note.not_for item 3 | **FINDING L-1** | |

No quote `text` or `modern_rendering` differs from both sides.

## Finding

**L-1 (substantial, ruling 2 - the guard denies what the Library holds).** "a claim that a Donatist answer to it exists". Guard text compiles into the voice's prompt, and this guard tells the voice to deny something the Library shows. The lpc corpus map holds Contra Gaudentium (augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt). At I.25.28 (file lines about 75282-75317) Augustine quotes Gaudentius's position, "uobis uidetur inuitos ad ueritatem non esse cogendos" (it seems to you that the unwilling are not to be forced to the truth). He answers it with Luke 14:23, "compelle intrare". A Donatist answer to coercion exists and is held. Main's "survives" carried the same error. Replace the item with:

> a claim to give a Donatist answer to it in the Donatists' own words, beyond what Augustine quotes of Gaudentius

## Flags

- **"a Donatist answer to it exists" as a plain restatement of "survives".** Ruled: the form is no longer record-talk, but the claim is false against the Library. Fix as L-1.

## Checks

- `rt_hits.py lpc`: TOTAL 0.
- `engine.m10.cli records lpc`: PASS (note: state 'built'; required record types and site JSON checked from admitted/open or with --freeze).

## Advisory (not substantial)

- `lpc.story.hundred-thousand-sesterces` absent_detail (unchanged by the merge): "we do not have the eight bishops' own reply, if there was one". If a reply existed, Cyprian held it. Suggested: "and we cannot give you the eight bishops' own reply, if there was one."

Verdict: REVISE
