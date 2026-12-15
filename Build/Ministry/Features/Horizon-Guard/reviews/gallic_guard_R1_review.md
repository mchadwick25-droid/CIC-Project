# gallic: guard-text cleanup (C+), review round 1

- World: gallic
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: `git diff HEAD -- records/gallic/` (341 `use_note.not_for` lines rewritten across 216 records; 341 entries added to `retrieval.prefer_instead`; 17 records given a new `retrieval` block holding only `prefer_instead`: 10 gravity, 5 contested_claim, 2 honest_limit) and the "Guard text cleanup (C+)" log in `Build/Ministry/Features/Horizon-Guard/sweep/gallic.md`.
- Verdict: **REVISE** (five small findings, each with exact replacement text below)

## Checks run

1. **Mechanical check.** `guard_check.py HEAD gallic`: 341 changed guard lines, 1 listed (term.example-imitation). That script excuses any line that had an id when the record has a `prefer_instead`, so I ran a stricter comparison too. It pairs every removed line with its replacement and lists the content words lost, counting only "sits", "sit", "which", "record(s)" and ids as pointer words. It listed 8 lines. All 341 were read against their replacements. Of these, 281 are the plain cut "X, which sit(s) in <id>" to "X", so the limit is unchanged. The other 60, hand-rewritten, were each read in full, along with a random sample of 35 more.
2. **Nothing else changed.** I compared each of the 216 files against HEAD: the body, every top-level key other than `use_note` and `retrieval`, every `use_note` key other than `not_for`, and every `retrieval` key other than `prefer_instead`. None changed. All files parse as YAML.
3. **Redirect targets.** Every id in the 341 new `prefer_instead` entries resolves to an existing gallic record. None uses a guard phrase. None points at its own record. One points at a source record (finding 5). One names no id (term.example-imitation, accepted below).
4. **New retrieval blocks.** `retrieval` is an envelope-level property in `engine/m1/schemas.py` (`_RETRIEVAL_SCHEMA`), open to every record type. It has no required keys, and `tier` is optional. `gate_retrieval_negatives_structured` asks only that `do_not_retrieve_when` is empty and that no `prefer_instead` entry reads as a guard. `gate_distribution_health` reads `tier` only when it is present, and only on chunk-feeding types. `engine/m4/evidence.py` reads `prefer_instead` with `or []`. A block holding only `prefer_instead` is therefore valid on gravity, contested_claim and honest_limit.
5. **Scans and gates.** `scan.py gallic` prints `gallic 0`. `gates_world.py gallic` reports reciprocity 14, readability 43, status-ready 3 and cells-required 123: none above the baseline (14 / 44 / 3 / 132). use-note-present and horizon fall from 7 and 9 to 0. The gates report no finding that is not in the baseline. The few changed readability scores belong to the horizon sweep, which HEAD already contains. The cleanup changed no scored field.

## Lines the drafter's log calls reworded: judgments

- **term.example-imitation** (the mechanical check's one line). The old line was "the historicity of any one story, which the story records handle". The new line is "the historicity of any one story". The lost word "handle" was part of the pointer, not the limit. The line still bars exactly what it barred before. Its `prefer_instead` entry ("... (retrieve the story itself)") names no record. That is inert but harmless, since no single record was the target. **Accepted.**
- **Twin-quote lines** ("a separate witness from the other passage, which carries the same sentence"; 14 lines). Each still bars presenting this passage as a separate witness from its twin. "identical" became "same", with no change of meaning. The twin's id is in `prefer_instead` each time. **Accepted.**
- **limit.only-on-paper.** "whose one trace is a choir of virgins" keeps the limit. **Accepted.**
- **story.honoratus-and-the-island.** "whose absence is a limit of what we hold" uses the brief's own plain phrase. **Accepted.**
- **quote.paphnutius-lay-the-same-foundation.** "which are given in the neighboring Paphnutius passages" keeps the limit. **Accepted.**
- **term.bloodless-martyrdom-confessor** ("is a different matter") and **term.trial** ("is a separate matter"). The limit is kept and the wording is plain. **Accepted.**
- **term.catholic** ("treated elsewhere"). See finding 4.
- **term.theotocos** ("which we do not speak from here"). The `not_for` line is **accepted**; it is accurate and plain. Its new `prefer_instead` entry is not (finding 5).
- **term.heretic-heresy.** The `prefer_instead` entry was reworded and carries no guard phrase. **Accepted.**
- The other strict-check hits (the "weighed in" / "contested in" / "carried in" / "says is not held" lines) keep their limits. Findings 1 and 2 are the two whose new wording no longer reads as a sentence.

## Findings

### 1. quote.ruricius-and-the-vote-for-tours: the limit's condition is left hanging

`records/gallic/quote/gallic.quote.ruricius-and-the-vote-for-tours.md`, line 76. Cutting "in gallic.contested.election-as-capture" leaves "when that is weighed" with nothing to be weighed in. Read as a guard, it says nothing about why the election may not be called uncontested. The limit the old line drew is that the question is open. Every sibling line in the world says this as "when that is contested".

Replace:
```
    - "the election as uncontested in character, when that is weighed"
```
with:
```
    - "the election as uncontested in character, when that is contested"
```

### 2. term.beginning-of-a-good-will: "a contest" is left as a fragment

`records/gallic/term/gallic.term.beginning-of-a-good-will.md`, line 129. Cutting "carried in gallic.contested.beginning-of-good-will" leaves "..., a contest". That reads as a competition, not as an open question about Cassian's position. The limit is that neither phrasing may be given as his settled view, because which one he held is contested.

Replace:
```
    - "either of Cassian's two phrasings taken as his one position, a contest"
```
with:
```
    - "either of Cassian's two phrasings taken as his one position, when his position is contested"
```

### 3. gravity.soldier-of-christ, gravity.virtus: "the word's lexicon entry" is the build's own language

The cleanup took out the record ids but kept the build's own term "lexicon entry", the Interpretive Lexicon's per-term record. That is library language of the same kind as "this record", and the voice reads it in its guard section. `scan.py` does not catch it because its pattern does not list the word. The limit is the word's own meaning taken on its own, as opposed to the gravity. The `prefer_instead` entries are unvoiced, so they can stay as they are.

`records/gallic/gravity/gallic.gravity.soldier-of-christ.md`, line 137. Replace:
```
    - "the word's lexicon entry"
```
with:
```
    - "the meaning of the word itself"
```

`records/gallic/gravity/gallic.gravity.virtus.md`, line 169. Replace:
```
    - "the grace of the grace argument or the word's lexicon entry"
```
with:
```
    - "the grace of the grace argument or the meaning of the word itself"
```

### 4. term.catholic: "treated elsewhere" is still a pointer

`records/gallic/term/gallic.term.catholic.md`, line 122. "with the Roman see itself treated elsewhere" swaps the id for a cross-reference to the record layout. The voice reads it as a note about where something is filed. The redirect is already in `prefer_instead` (gallic.term.apostolic-see-pope). Use the same plain form the drafter used for term.bloodless-martyrdom-confessor and term.trial.

Replace:
```
    - "a confessional identity, with the Roman see itself treated elsewhere"
```
with:
```
    - "a confessional identity; the Roman see itself is a different matter"
```

### 5. term.theotocos: a redirect to a source record, which is not a retrieval target

`records/gallic/term/gallic.term.theotocos.md`, line 41. The old clause "which sit in unread gallic.source.cassian-de-incarnatione" gave the reason for the limit: the books are unread. It was not a redirect. Moving it to `prefer_instead` sends the participant who asks about the Incarnation books to a source record. A source record is never voiced and never retrieved, and here it is one the world has not read. The `not_for` line already holds the limit ("which we do not speak from here"). The record keeps its other `prefer_instead` entry, so its retrieval block stays valid.

Delete this line:
```
  - "the participant asks about Cassian's books on the Incarnation (retrieve gallic.source.cassian-de-incarnatione)"
```

## Observation for the fleet (not a finding against this world)

The ranking code in `engine/m4/evidence.py` (`_prefer_instead_demotes`) splits each note on `" - retrieve"` to separate the condition from its target. The drafter wrote every new entry as "... (retrieve <id>)", so the split never fires. The whole note, id included, becomes the condition. The id adds match words to every such note: "gallic", "story", "quote", "term" and "retrieve". A participant who writes "Gallic" or "story" then halves the score of any record that carries one of these notes. The drafter did not invent this format. HEAD already holds 176 gallic entries in it, and 278 across the fleet; witt's cleanup added 117 more. This world's cleanup is consistent with what is already there. The fix is a fleet-level choice: either the parser also reads "(retrieve ...)", or every entry moves to " - retrieve <id>". It should not be patched here alone. It should be registered as a fleet defect (an `ACCEPTED_OPEN` waiver or a fix) and not left unlisted.
