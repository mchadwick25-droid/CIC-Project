# ijc.quote.milan-edict

Sentences read: 8 | supported+fair: 7 | stretch: 0 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 1 | held: 0

## Changes
- `modern_lens_note`. OLD: "'Commonweal' is archaic English for the common good or the state; 'the Divinity' is this translation's own formal register for God, not a philosophical abstraction." NEW: "'Commonweal' is old English for the common good or the state. 'The Divinity' is a formal name for God here, not a thinker's abstraction. The same edict speaks of 'that God, who is seated in heaven'." Class: unsupported specific (no vendored passage shows that "the Divinity" is the translator's own register; the claim about the translation is dropped and the gloss now rests on the edict's own words). Passage: Lactantius, Of the Manner in Which the Persecutors Died, ch. XLVIII, cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml, line 10684: "so that that God, who is seated in heaven, might be benign and propitious to us" and "the supreme Divinity, to whose worship we freely devote ourselves". Same line as the existing locus, so the locus is unchanged.
- `use_note.status` reviewed to provisional.
- Record body emptied (build notes; see below). No sentence citing a file path was in it.

## Checked and left as it is
- `text` matches line 10684 (ch. XLVIII division at line 10676) up to "appeared best", with a declared ellipsis. Quote checker passes.
- `modern_rendering`: faithful.
- `use_note.means` and `not_for`: supported (line 10684, "When we, Constantine and Licinius, emperors"; line 10682 has Licinius command the edict to be promulgated).

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Text verified verbatim against the vendored file. The
so-called Edict of Milan's own opening, as Lactantius preserves the
promulgated text (jointly issued with Licinius; the speaker attribution
carries Constantine as the world's own figure, with Licinius named in
the text itself). The world's legal beginning in its own words:
liberty of religion first, restitution of church property following in
the same document. This quote is truncated at "appeared best"
with a trailing ellipsis, which continues "so that
that God, who is seated in heaven, might be benign and propitious to
us..." - the truncation itself is a defensible editorial choice: the
sentence's core clause is complete at that point.
```

## Not settled
- Dates: `use_note.years` 313 left as it is.
- Not a spoken field, so not changed: `retrieval.retrieve_when` reads "when it stopped being illegal". Lactantius ch. XXXIV (Galerius's edict) and `ijc.force.constantine-alliance` place the legal end of persecution earlier, in 311. The project lead may want this retrieval line reworded.

## Round 1 review fixes
Review: Build/Ministry/Operations/Audits/ijc_full_read_review_round1_part15_2026-12-20.md. Cross-set check: `grep -n <id>` over all round 1 review parts; no other part names this record.

- Finding 3 (`modern_lens_note`): applied as worded. Old: "'Commonweal' is old English for the common good or the state." New: "'Commonweal' is an old word for the common good or the state." Reason: spoken aloud, "old English" is heard as the language Old English. Passage for the rest of the note, unchanged: cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml, line 10684 (ch. XLVIII): "so that that God, who is seated in heaven, might be benign and propitious to us".
- Body: already empty; nothing removed.
- Left for the project lead: `retrieval.retrieve_when` "participant asks when it stopped being illegal and what changed" (ruling; not spoken; Lactantius ch. XXXIV gives Galerius's edict, and `ijc.force.constantine-alliance` starts the legal end in 311). `use_note.years` 313 stays.
