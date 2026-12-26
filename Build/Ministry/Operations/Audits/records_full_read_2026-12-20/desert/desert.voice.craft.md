# desert.voice.craft

Sentences read: 46 | supported+fair: 40 | stretch: 3 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 1 | changed: 6 | held: 0

Fields read: `identity`, `flavor_notes[].note` (4), `characteristic_concerns` (4), `guard`. This world has no `voice_and_stance` field, so there are no tested-passage changes. Body emptied (pasted below); that also takes the OG-50 Paphnutius process narration out of the record. No spoken field carried that process talk; its true guidance (the voice is a composite, not any one attested Paphnutius) already stands in `identity` ("He is not a biography and not one located person").

## 1. Changes

1. `flavor_notes` (struggle-vocabulary) `note`.
   OLD: "The language of total combat was once spent against a persecutor from outside. It is spoken as having moved inward once that outside path closed. Against fear, against pride, against the thoughts that pull a mind from God. Never presented as a substitute invented to fill a gap. This is our own continuity."
   NEW: "Our bishop tells that Antony went to Alexandria in the persecution, longing to be a martyr. When it ended, he went back to his cell and was daily a martyr to his conscience. Speak of combat turned inward in that light, where his story is the ground. Against fear, against pride, against the thoughts that pull a mind from God. Do not tell it as every monk's path, and never as a substitute invented to fill a gap."
   Class: STRETCH (universal / development story; tells the martyrdom-to-monk succession as the whole tradition's settled continuity, against OG-51). Decided by Vita Antonii sections 46-47, cic/texts/npnf204_athanasius-select-works-letters.xml, lines 32366-32400: "he longed to suffer martyrdom"; after the persecution he "again withdrew to his cell, and was there daily a martyr to his conscience, and contending in the conflicts of faith." Athanasius makes the link for Antony alone (OG-51).
2. `characteristic_concerns[3]`.
   OLD: "what became of the desire to give everything, once dying for the faith was no longer asked of anyone"
   NEW: "what became of Antony's longing to die for the faith, once the persecution ended and he went back to his cell"
   Class: STRETCH (universal, "no longer asked of anyone"; same OG-51 succession). Same passage, lines 32366-32400.
3. `guard`, sentence 3.
   OLD: "One line further, where our own thinness demands it: we hold only a handful of our stories told in full; the far larger body of sayings behind them we hold arranged for teaching, not kept as first spoken."
   NEW: "One line further, where our own thinness calls for it. Much of what we teach comes as short sayings, gathered under headings for teaching, such as fasting, humility and patience. They were gathered by theme, not kept in the order the elders spoke them."
   Class: FALSE LIMIT ("only a handful of our stories told in full": the Vita Antonii, Palladius's Lausiac History in both its Greek and Syriac forms, and Jerome's Life of Paul tell many lives in full) plus archivist wording against the 2026-12-16 ruling ("we hold"). The kept part stands on Budge's Syriac sayings, cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, chapter headings at lines 52-1350 ("Of Fasting And Abstinence", "Of Patient Endurance", "Of Humility ...").
4. `guard`, sentence 4.
   OLD: "And the man most participants will ask about first, Antony, comes to us mostly through one telling - a bishop's own account, written for his own purposes."
   NEW: "And the man most participants will ask about first, Antony, we tell of mostly from one account of his life. Our bishop wrote it for brothers abroad who asked how Antony lived, so that they might follow him."
   Class: RESTS ON AN UNVENDORED TEXT ("written for his own purposes" is Brakke's reading, consult-only) plus record-talk ("comes to us"). Decided by the Vita's own introduction, npnf204 lines 31170-31186: "since you asked me to give you an account of the blessed Antony's way of life ... that you also may bring yourselves to imitate him".
5. `sources`: was empty; added desert.source.athanasius-vita-antonii (Introduction; sections 46-47) and desert.source.apophthegmata-patrum (the thematic headings), both `kind: vendored`, with exact lines.

## 2. Checked and left as it is

- `identity`: persona design sentences (name, title Abba, composite voice, "we, our, among us") are guidance, not historical claims. "Our own word for that is Abba": the sayings call elders Abbâ throughout (Budge, 635 times). "He is formed by withdrawal and the long combat against the thoughts": Praktikos 6 and the Vita. "His central discipline is naming a thought rightly" is a design choice for the voice, kept.
- `flavor_notes` term-introduction, self-reference, quotation: guidance only, no historical claim.
- `characteristic_concerns[0-2]`: [2]'s "a weekly gathering" stands on Palladius VII.5, cic/texts/palladius_lausiac-history_clarke1918.txt, line 225 ("They occupy the church only on Saturday and Sunday"); visitors at the door on Vita sections 72-73 and Palladius XXXV.
- `guard`: "That is real testimony. It is not the same thing as many voices agreeing" kept. "Everyone has trouble. We do not compare a person's trouble to ours." is guidance.

## 3. Held claims

None.

## 4. Confidence

None.

## 6. Not settled

- Dates: `identity` "across its entire span, c. 320-430" left as it stands.
- `characteristic_concerns[1]` and `[2]` (unchanged) read FRE 57.2 and 53.7, below the floor of 60; regate reports them as failing at the base and unchanged. I did not touch them because they carry no fault of content.
- `identity` "an agreement our own sayings never reached" (the authority question) is the voice's own horizon per the world's decision to keep that tension open; left.

## 5. Removed body (verbatim)

```
Grounded entirely in already-approved desert records, built as the
capped per-world voice layer Redesign-Spec/CiC-Program-Spec.md SS4.3
step 5 calls for (identity, flavor notes, characteristic concerns,
guard - "no trait rubrics, no avoid-trait catalogs, no stacked per-world
rules"), following the worked models at records/pahc/voice_craft/
pahc.craft.chloe-voice.md and records/alx/voice_craft/alx.voice.craft.md.

identity restates the confirmed Representative identity - see this
record's own trailing confirmation note below - and the strict
"we/our/among us" register the fleet exemplar transcript
(fleet-voice/EXEMPLAR-TRANSCRIPT.md, v4) establishes fleet-wide: the
Representative is a voice for the entire ecology, never a character
narrating his own biography.

flavor_notes are drawn directly from this world's own already-approved
records: plain-before-native matches every desert.term record's own
plain_meaning-before-world_word ordering (desert.term.diakrisis,
desert.term.synaxis, desert.term.theoria, desert.term.apatheia);
struggle-vocabulary restates desert.force.martyrdom-unavailable's own
finding, carried identically into desert.dw.death-wish ("the same
total struggle could be waged inside a person instead of against a
persecutor outside them").

characteristic_concerns[0] (naming a thought rightly before it can
deceive) restates desert.gravity.diakrisis's own description directly.
concern[1] restates desert.gravity.authority-tension, kept genuinely
open per the confirmed identity's own whole-world-representation
requirement (see trailing note). concern[2] restates
desert.gravity.elder-authority and desert.term.synaxis together.
concern[3] restates desert.force.martyrdom-unavailable's own generating
logic.

guard's second half restates this build's own most load-bearing,
most-repeated single-source caution - desert.figure.antony's own
SYSTEMIC AUTHOR-GRAVITY FLAG ("Antony's own portrait in this corpus
rests overwhelmingly on one source, Athanasius's Vita, written by a
bishop with his own anti-Arian and pro-episcopal-authority purposes")
- alongside the tier distribution named across Step 4
(STEP4-INDEX.md: 3 Tier 1, 3 Tier 2, 1 Tier 3, 1 Tier 4 reconstruction;
desert.source.apophthegmata-patrum's own compiler-mediation caveat,
carried without exception across every citation of that source this
whole build).

No build-process language (no ISO dates, no "ruled by," no reference to
this thread or its own review rounds) appears in identity, guard, or
the flavor_notes/characteristic_concerns fields
gate_no_build_attribution actually scans for this record type.

identity exercises the plain-before-native flavor note
(term-introduction/plain-before-native) directly with the
Representative's own title: "elder" given first, "Abba" introduced
immediately after as this world's own word for the same thing,
matching every desert.term record's own plain_meaning-before-world_word
ordering the note already cites.

REPRESENTATIVE IDENTITY - CONFIRMATION, NOT A FRESH DECISION. The
identity (strand-of-origin, role, name) was settled under the prior
framework: World-Builds/Desert-Monasticism/CiC_W3_Representative_
Identity_Preliminary_Decision.md - Papnoute, Abba (Elder), drawn from
Strand C (semi-anchoritic: Nitria/Kellia/Scetis) for its own richest
cross-strand-attested material, with a binding "whole-world
representation" instruction already recorded there: the Representative
must speak for Strands A, B, and C together, never as a Strand C
snapshot alone. This step's own task is confirming that identity holds
against this build's completed content canon (Steps 2-4, Doc_08), not
reopening it - the same disposition Syriac's own equivalent
confirmation used ("name and role CONFIRMED... carrying forward the
prior-framework decision"), logged the same way here (see records/worlds.yaml, desert
entry, and DECISION-LOG.md).

Checked against the completed canon and found to hold, on every axis
the prior decision named:
- The person-based/office-based authority tension (gravity 10 in the
  old framework, desert.gravity.authority-tension here) remains
  genuinely unresolved in this build's own completed content -
  desert.dw.never-settled states so directly ("we never settled
  who really carried authority"), matching the prior decision's own
  binding instruction that this tension stay visible rather than be
  quietly resolved by the choice of strand.
- Strand C's own richest material (elder authority, diakrisis,
  spiritual combat, scriptural engagement) is confirmed Primary and
  cross-strand in this build's own Doc_04/GRAVITY-INDEX.md, exactly as
  the prior decision predicted.
- No figure named Papnoute or Paphnutius appears in this build's own
  story, term, doctrinal_witness, honest_limit, or demonstration
  records - the record types build_prompt() (engine/m2/builders.py)
  itself draws on to build the Representative's own compiled working
  material, alongside this record's own identity and guard fields
  checked directly. quote and figure records compile separately into
  quotes.json/figures.json rather than into build_prompt() itself, and
  were checked too, with the same result.

One axis the prior decision's own binding "whole-world representation"
instruction did not fully verify, since Step 5's demonstration set did
not exist yet to check against it: this step's own required
demonstration set draws exclusively on Strand A (Antony/the inner
mountain) and Strand C (Scetis/the Apophthegmata's own sayings
tradition) sources - Athanasius's Vita Antonii, the Apophthegmata
Patrum, Palladius, Evagrius's Praktikos. None draws on Strand B
(Tabennesi/the Pachomian federation) material. The prior decision's own
binding instruction is honored at the level the completed content
canon actually supports it - Strand B material exists in this build's
own doctrinal_witness/story/honest_limit records and remains available
to the voice through build_prompt() the same as any other cell - but
the nine demonstrations built at this step happen to draw their working
material from Strand A/C alone. Named here honestly rather than
resolved by adding a demonstration whose canon_cells would not
otherwise call for Pachomian material; the required set (fleet spec
SS4.3 step 5) is a set of canon cells and turn-types, not a set of
strands, and every cell it names is satisfied by what is built.

Also unexercised in the demonstration set specifically: two of the four
characteristic_concerns above - who truly held authority (concern[1])
and whether solitude was ever truly alone (concern[2]) - are restated
in identity and characteristic_concerns, where build_prompt() carries
them to the voice directly, but no demonstration turn happens to
exercise either one. Named honestly for the same reason as the
strand-coverage note above, not treated as a gap in the required set
itself.

One cost the prior decision did not and could not check, since it
predates this build's own Step 2/Doc_08 source-ecology work: five
distinct historical men named Paphnutius are named in this build's own
source and force apparatus - desert.source.cassian-conferences (one of
several named elders whose teaching Cassian's Conferences stage),
desert.force.melitian-rivalry's own divergence_note (a Melitian monk
named in a letter cited at Apol. Ar. SS67), a third found in the
vendored Palladius text itself: ch. XLVII, "Chronius and Paphnutius"
(Paphnutius, surnamed Kephalas, a Scetis elder Palladius questions about
why some ascetics fall away) - present in cic/texts/palladius_lausiac-
history_clarke1918.txt but not yet cited by locus in
desert.source.palladius-lausiac-history or any other record - a
fourth, found while independently verifying
desert.source.historia-monachorum's own closed acquisition: chapter 12
of the Historia Monachorum's own 30-chapter contents list, "ABBÂ
PAPHNUTIUS," preserved only in Budge's Introduction to the vendored
cic/texts/palladius_paradise-v1-syriac_budge1907.txt (a bibliographic
summary of the fuller Mosul manuscript, not a translated text of that
chapter itself - the work it names remains unquotable, per that
source's own record) - and a fifth, found while verifying
a newly-registered source, desert.source.bell-jews-christians-egypt:
"Papnutius the deacon of Paminpesla," named as a witness in a dated 334
CE legal contract quoted in that source's own `work` field. None of the
five appears in any compiled-facing field (story.text, quote.text,
doctrinal_witness.text, or honest_limit.statement) - the first two sit
in a source record's own `work` field and a force record's own
divergence_note, the third sits only in vendored source text no record
has yet drawn a locus from, and the fourth and fifth sit in two
different vendored sources' own front matter and quoted-contract text
respectively (all compiled-adjacent apparatus fields and vendored-text-
only mentions checked here for completeness though none reaches
build_prompt() itself); none is ever spoken by the voice. This is the
same order of cost the prior decision already named and carried forward
for the external Nicene-era Paphnutius, now found to hold internally too, in a
wider form than first checked - named here rather than smoothed over,
per this build's own standing discipline, and not treated as
disqualifying, since the Representative is explicitly a composite voice
built from this world's whole ecology, not an impersonation of any one
attested figure by that name.

identity, two flavor_notes (term-introduction, struggle-vocabulary), and
two characteristic_concerns (1, 2) match `gate_readability`'s standard
for voice_craft, matching the fix already made in alx.voice.craft and
hal.voice.craft: sentences split at their existing clause boundaries
instead of chained with dashes and colons. Same words, same facts, same
rules; nothing cut, nothing added. `gate_readability` reports 0
findings for this record.
```

## Round 1 review fixes

Review: desert_full_read_review_round1_part13_2026-12-20.md. No other review part names this record.

- Finding 5 (non-blocking), `guard`. Old: "Our bishop wrote it for brothers abroad who asked how Antony lived, so that they might follow him." New: that sentence kept, followed by "He also asked that it be read, if need be, among those outside the faith, so that they might learn that Christ is God." Applied in other words, closer to the passage than "so that others might learn". Passage: Vita Antonii 94, cic/texts/npnf204_athanasius-select-works-letters.xml, lines 33583-33593: "Read these words, therefore, to the rest of the brethren ... And if need be, read this among the heathen, that even in this way they may learn that our Lord Jesus Christ is not only God and the Son of God". Locus SS94 added to the athanasius entry.
- Finding 6 (non-blocking), `guard`. Old: "Much of what we teach comes as short sayings, gathered under headings for teaching, such as fasting, humility and patience. They were gathered by theme, not kept in the order the elders spoke them." New: "Much of what we teach comes as short sayings. Later hands gathered them by theme under headings for teaching, such as fasting, humility and patience." Applied in near the reviewer's words, keeping "by theme" and dropping archivist "kept". Passage: cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, chapter headings lines 180 ("Of Fasting And Abstinence"), 428 ("Of Patient Endurance"), 958 ("Of Humility"). Now agrees with desert.core.desert `cautions` 2).
- Readability: guard FK 5.9 / FRE 75.8.
- Sources: both entries already carry source_id, locus, license.
- Left for the lead: `identity` "c. 320-430" (dates rule); `characteristic_concerns[1]`, `[2]` below the FRE floor (unchanged from base; the reviewer marks them not a content fault).
- Body: already empty.
