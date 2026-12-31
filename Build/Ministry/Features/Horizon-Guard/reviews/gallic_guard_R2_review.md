# gallic: guard-text cleanup (C+), review round 2 (targeted recheck)

- World: gallic
- Round: 2 (targeted recheck of the R1 findings only)
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the five R1 findings in `gallic_guard_R1_review.md`, checked against `git diff HEAD` on the named records, and the "### Round 1 revisions" list in `sweep/gallic.md`.
- Verdict: **PASS**

## R1 findings against the records as they stand

1. **quote.ruricius-and-the-vote-for-tours.** The line now reads "the election as uncontested in character, when that is contested". This is the reviewer's wording, word for word. The limit (the question is open) is the same as before. Nothing new is claimed. **Closed.**
2. **term.beginning-of-a-good-will.** The line now reads "either of Cassian's two phrasings taken as his one position, when his position is contested". This is the reviewer's wording. The limit is the same. The claim that his position is contested matches the world's own record (gallic.contested.beginning-of-good-will). **Closed.**
3. **gravity.soldier-of-christ, gravity.virtus.** The lines now read "the meaning of the word itself" and "the grace of the grace argument or the meaning of the word itself". These are the reviewer's wording, and the build's term "lexicon entry" is gone from the voiced lines. The limit is the same. The `prefer_instead` entries still say "lexicon entry", which R1 allowed because they are not voiced. **Closed.**
4. **term.catholic.** The line now reads "a confessional identity; the Roman see itself is a different matter". This is the reviewer's wording, and the redirect stays in `prefer_instead` (gallic.term.apostolic-see-pope). The limit is the same. **Closed.**
5. **term.theotocos.** The `prefer_instead` entry pointing to gallic.source.cassian-de-incarnatione is gone. The record still has a valid `retrieval` block with one `prefer_instead` entry (gallic.term.the-rule). No gallic `prefer_instead` entry now points to a source record. The `not_for` line still holds the limit ("which we do not speak from here"). **Closed.**

No R1 fix claims anything absent or held, so there is nothing new to check against `cic/texts/`.

## Fleet observation from R1: the "(retrieve <id>)" form

This is settled in the engine. `engine/m4/evidence.py` now has `prefer_instead_condition`. It strips a "retrieve ..." pointer in any form (" - retrieve", "(retrieve", and so on) and then any record id. `_prefer_instead_demotes` uses it. I ran it on all 802 gallic `prefer_instead` entries. None of the conditions it returns contains "retrieve" or a record id, and none is empty. term.example-imitation's "(retrieve the story itself)" also loses its pointer. The new tests in `engine/m4/tests/test_evidence.py` cover both forms, and the suite passes (126 passed). No waiver is needed for this.

## Re-run output

`scan.py gallic`:
```
gallic 0 {}
total 0
```

`guard_check.py HEAD gallic`:
```
gallic gallic.term.example-imitation not_for: lost ['handle'] | old: the historicity of any one story, which the story records handle
checked 341 changed guard lines; 1 need a look
```
That one line was accepted in R1, since "handle" was part of the pointer. Nothing new is listed.
