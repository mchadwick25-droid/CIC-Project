# Cross-System Analysis — Standing Thread Tracking

Running, dated ledger for the Cross-System Analysis thread. Same discipline as
System Health's own `CiC_System_Health_Tracking.md`: dated entries, honest
status, root cause over symptom, what was measured and how. This file is the
durable record of what this thread found and did; no finding, fix, or
escalation lives only in a session's own conversation history.

---

## Thread scope (established at thread launch, 2026-09-04)

This thread owns defects that cross every world and every task thread's
bounded view — a voice speaking wrongly in all seven worlds, a retrieval or
grounding behavior wrong everywhere, a schema or convention drifting apart
across the fleet, a check that was written down and never built, a fix
applied in one world that should have been applied in all. Root-cause and fix
fleet-wide; close with a mechanical gate so the defect can't come back.

**Not this thread's:** repo-wide CI/deploy/build/config (System Health);
source acquisition and `cic/corpus-map/` (Library Build Engine); a single
world's own substantive content, which stays that world's own thread's and
Mark's call even when this thread finds and reports a defect in it. Not a
governance or methodology authority.

---

## 2026-09-04 — First assignment: Representative voice speaking from outside its own historical horizon

**Base freshness confirmed before starting.** `git fetch origin`; working
branch was created from `origin/main` tip `ad8ecce1` with 0 commits ahead/behind
at session start — verified via `git rev-list --count` both directions before
any census work.

**Collision check.** Read `CiC_System_Health_Tracking.md` in full (current
through 2026-09-04's scheduled sweep) — its open items are Cloudflare/Workers
Build config and PR #11/#10 staleness, none touching `records/`,
`engine/m2/builders.py`, or the Register Bar/Birth Conditions documents this
assignment concerns. No other Standing tracking doc for a world thread exists
yet to check against. No collision found; noting here per the coordinate-
before-fleet-wide-edit rule so the next thread that touches these paths can
see this thread was here first.

### What the defect actually is

Mark's framing, confirmed in interview: this is not a grammar problem. The
Representative's voice sometimes speaks from a vantage point outside its own
world's historical present — describing itself, its own community, and its
own record the way a builder describes a world from outside, not the way an
inhabitant of it would. "Our own Christian tradition" or plain "we" is
correct; "this world" (a builder's label, never an inhabitant's) is not.
Three textual forms carry this, and this assignment is bounded to those three
(the broader "future/outside-vantage" class — anachronistic terminology,
forward-referencing statements, reader's-eye comparisons — is real but is
follow-on scope, logged at the end of this entry, not attempted here).

### Field scope — proven, not assumed

Before counting anything, traced exactly which record fields the runtime
actually turns into the Representative's own speech, via
`engine/m2/builders.py`'s `_chunk_text()` and `build_prompt()`:

- **Voice-reproduced (in scope):** `term.plain_meaning`, `term.quick_meaning`,
  `story.tellable_as`, `story.text`, `ambient.detail`,
  `doctrinal_witness.text`, `honest_limit.statement`,
  `demonstration.exchange[].text` where `speaker: representative`.
- **NOT voice-reproduced, confirmed by code and by the records' own stated
  constraint (excluded):** `world_core.*` (horizon/formation_logic/
  thinness/cautions/thin_topics) — built via `emit()` as "records of the
  world" fed to the model as background, and `cappadocian.core.cappadocian.md`
  states explicitly "No Representative content appears in this record"; every
  `world_core` record sampled is written in a scholarly third-person register
  on purpose. `voice_craft.*` (identity/guard/concerns/notes) — built via
  `instruct()`, already first-person "we"-form standing instruction.
  `retrieval.retrieve_when`/`do_not_retrieve_when` — builder-facing retrieval
  hints, never compiled into the prompt at all. `term.senses`/`false_friend` —
  not touched by either builder function. `quote.text` — licensed verbatim,
  never edited under any circumstance. `gravity`/`force`/`contested_claim` —
  analytical types (`_ANALYTICAL_TYPES`), only a bare name+id reaches a
  "Gravities" index, never the record's own descriptive text. The free
  markdown body below each record's `---` fence — "provenance and build
  notes — never read by any builder" per Artifact-1 SS1, confirmed not
  compiled anywhere.

This resolves the brief's own open question ("distinguishing the fields the
voice reproduces from the fields it reads is the whole substance of the
problem") with code evidence, not assumption.

### Census — three forms, measured against that field scope, on records/ at origin/main tip ad8ecce1

**Form 1 — literal "this world" (+ possessive).** 252 raw regex hits across
167 fields, all 8 worlds. Hand-checked every non-lexicon hit (166 instances)
plus swept all hits for the two known-correct exception shapes named in the
brief (scriptural/cosmological "of this world"; anti-Marcionite "Maker of
this world"). Found exactly **2 genuine exceptions**, both verified against
source, not assumed:
- `syr.dw.god` — "the Maker of this world is the Father of Jesus" — anti-
  Marcionite cosmology, the brief's own named exception shape.
- `pahc.story.grandsons-before-domitian` — "it was not of this world...but
  belonged to heaven" — a close paraphrase of Hegesippus (verified against
  the vendored source, anf08 line 71558) echoing the ordinary scriptural
  sense ("my kingdom is not of this world"), not self-reference.

**Genuine Form 1 total: 250 instances, 166 fields, all 8 worlds:**
alx 27, cappadocian 73, desert 3, hal 58, ijc 28, pahc 6, syr 54, fix 1.
(Not the brief's inherited 190/44 — re-measured per instruction; the
difference is explained below, not asserted.) **86 of the 250 (34%) are in
`term.plain_meaning`/`term.quick_meaning`** — i.e. the lexicon/glossary
fields, concentrated almost entirely in cappadocian (53 of cappadocian's 73).
Sampled cappadocian's term records directly: nearly every entry opens "This
world taught/held/used/believed..." — a systematic authoring pattern, not
scattered error. Cross-checked against the record's own declared stance
(`register` field): every one of these is `register: emic` (insider stance),
so the pattern contradicts the record's own declared intent — this is not a
register where third-person description is the intended reading. (Fleet-wide,
only 3 of 478 in-scope records are `register: etic`/`emic-unavailable`; none
of the 3 appear in the Form-1 hit list, so this exception category turned out
moot for the actual measurement, not just theoretically excluded.)

**Form 3 — bare "the world" as self-noun.** 25 raw candidates. Hand-classified
every one (none deferred to a list): 20 are genuine exceptions — the ordinary
generic/cosmological/geographic sense ("the world is fallen," "entered the
world," "across the world," "the end of the world," direct embedded quotation
from Hermas) — and 5 are the real defect, all following the same "[X]'s own
Y" self-referential-possessive shape seen everywhere in Form 1, just missing
the word "this": `alx.dw.councils`, `alx.dw.empire`,
`cappadocian.story.athens-friendship`, `hal.story.attack-416`,
`ijc.story.tome-that-would-not-bend` (this last one confirmed by the same
record's own `text` field independently using "This world's record ends...,"
i.e. the same record commits both forms). One borderline case
(`cappadocian.story.julian-schools`, "the world's fury at him") resolved as
exception — Julian's reputation was reviled fleet-wide in late antiquity, not
Cappadocia-specifically, so "the world" reads as the ordinary universal sense.

**Genuine Form 3 total: 5 instances, 5 fields** — genuinely the "third,
smaller form" the brief anticipated, not a large undercounted class.

**Form 2 — third-person it/its referring to the world.** Built and tested a
tiered method rather than trusting a blind "it" search, per the interview
agreement:
- **Tier A (high-confidence):** sentence-initial "It"/"Its" immediately
  following a sentence whose literal subject is "this world"/"the world" — a
  mechanically checkable anaphora chain. **24 instances, 23 fields**, spot-
  checked and all genuine (e.g. `alx.dw.church-failure`: "This world's record
  leaves its wounds visible. Its greatest teacher was...").
- **Broader candidate pool:** every field containing a Form-1/3 hit, every
  sentence in it containing "it"/"its" anywhere (not just sentence-initial):
  413 candidate sentences, 133 fields — close to the brief's inherited 152,
  confirming that number was very likely this same raw, unfiltered pool, not
  a curated true-positive count.
- **Precision-tested that pool** with a random 40-sentence sample (seed 42,
  reproducible): roughly **13–16 of 40 (35–40%) are genuine** — "it"/"its"
  actually referring to the world/community as a whole, in the same
  self-referential-outside-vantage sense as Form 1. The rest are ordinary,
  correct English that a blind pattern would have wrongly flagged: dummy/
  cleft "it" ("What is it you..."), "it" referring to some object the world
  produced (a record, a letter, an argument, a practice, a term being
  glossed) rather than to the world itself, and third-person reference to a
  narrower named entity (a city, a family, "the tradition") that is
  ordinary English even from an insider and not the vantage defect Mark
  named. This 35–40% precision is the concrete evidence for why the brief's
  152 cannot be reported as a trustworthy count of the actual defect without
  this filtering — exactly the failure mode the census discipline exists to
  catch.
- **Honest current state:** Tier A (24/23) is a solid, defensible floor.
  Applying the sampled ~37% precision to the 413/133 pool projects roughly
  **130–160 genuine instances across perhaps 60–90 fields**, but that is an
  estimate from sampling, not a count, and is reported as such. Getting an
  exact number means either a full hand read of the 133-field candidate pool
  (bounded, ~half a day of careful reading) or a review pass over that same
  pool — not a live/billed model call, since this is analysis of existing
  text, not generation. **Not done this session** — flagged as the next
  concrete step before Form 2 can be fixed with the same confidence Forms 1
  and 3 already have.

### Root cause — traced to the actual authoring mechanism, not just the records

Per Mark's direction ("the system should generate the right conversation, not
generate and tweak"), traced this past the records themselves to where the
defect is actually produced:

1. **The correct standard already exists and is followed correctly where it
   is checked.** `Ministry/Technology/CiC_Register_Bar_2026-08-29.md` names
   `records/syr/demonstration/syr.demo.room-for-doubt.md` as "the ONE
   approved sample" every spoken sentence is drafted against. Read it in
   full: flawless first-person "we/our/us" throughout, zero third-person
   self-reference. The standard is not broken.
2. **But the bar's own documented properties never name perspective as one of
   them.** The Register Bar document lists exactly what "the bar" means:
   word simplicity, sentence length, paragraph count, honest-limits framing.
   Perspective/self-reference is never named as a property to hold spoken
   fields to, even though the one approved exemplar demonstrates it
   throughout. The only automated measurement named anywhere in the pipeline
   (M7: FK/FRE + cadence, "visibility, no gates") checks readability, not
   perspective.
3. **G3, the one human gate that reads spoken-field quality** (`CiC_New_World
   _Build_Record_Native_Launch_V2_2026-08-30.md`), reads "a curated sample of
   spoken fields... against the approved sample," checking whether Mark "has
   to re-read" a sentence — a readability/clarity test by its own stated
   criteria, not a perspective test, and a sample, not an exhaustive read.
   Third-person "this world taught X" is plain, simple, easy-to-read English
   — it would cleanly pass G3's own stated bar while still carrying the
   defect.
4. **No mechanical gate anywhere checks this.** Grepped `engine/m1/gates.py`
   for anything related to self-reference, perspective, or register content
   (as opposed to register-the-envelope-field, which is a different, unrelated
   sense of "register" in the schema) — nothing. This is the gate gap the
   brief's method predicts should exist before any fix: a defect that was
   never even written down as a rule, let alone gated.
5. **Why lexicon terms are the worst offender:** per the Record-Native Build
   Process's model-routing policy, lexicon discovery/development (Doc_03/
   Doc_06 — the source of `term.plain_meaning`) runs as a **Fable subagent**,
   separately from demonstration/witness authoring. The demonstration
   exemplar (also Fable-authored, per the same policy) is flawless; the term
   glossary drifted into an encyclopedic/dictionary third-person register
   distinct from it — plausibly because a glossary-definition register reads
   as natural to a model even under "write in-voice" instruction, absent an
   explicit rule naming perspective. This is a hypothesis consistent with the
   evidence (concentration in `term.*`, register:emic declared but violated,
   no gate catching it) but not itself independently confirmed against the
   actual generation prompts used at term-authoring time — noted as the one
   piece of the root-cause chain that is inference rather than direct
   evidence.

### Proposed fix shape (not yet executed — pending Mark's confirmation)

Following the Register Bar's own precedent for exactly this situation (its
own "no-fix-on-fix ruling": fix at the record layer, measured against a named
exemplar, base conditions generate it correctly going forward rather than
prompt-rule accretion):

1. Extend the Register Bar / Birth Conditions documentation to name
   first-person, in-horizon perspective as an explicit bar property, citing
   the exemplar's own already-correct behavior as evidence it's achievable
   without new instruction-accretion.
2. Add one new M1 gate, selftest-proven against `fixtures/seeded_defects.yaml`,
   scanning exactly the voice-reproduced field set proven above for the three
   forms, with the two proven exception shapes (scriptural/cosmological "of
   this world," anti-Marcionite "Maker of this world") built in as tested,
   provable exceptions — not a banned-word list, per the Register Bar's own
   standing objection to that shape of rule.
3. Regenerate the actual defective fields at the record layer through the
   corrected mechanism (the same Fable-subagent authoring path, corrected),
   not hand-patched — consistent with both Mark's system-level-fix ruling and
   the Register Bar's own precedent for how this project fixes voice-quality
   drift. This is billed model spend and stops for Mark's explicit go-ahead
   before running, per standing rule.

**Status: census complete for Forms 1 and 3 (proven exceptions, final
counts); Form 2 has a solid high-confidence floor (24/23) and a sampled
estimate (~130–160/60–90) but not yet an exact count. Root cause identified
and evidenced.**

### Documentation and gate work — done, 2026-09-04 (same session)

Mark's direction after the census report: proceed with documentation and the
gate, hold the actual fleet-wide record regeneration for separate approval.

**Field scope, coded, not just reasoned about.** `engine/m1/gates.py` gained
`_PERSPECTIVE_FIELDS`, the literal field map proven above
(`term.plain_meaning`/`quick_meaning`, `story.tellable_as`/`text`,
`ambient.detail`, `doctrinal_witness.text`, `honest_limit.statement`, plus
`demonstration.exchange[].text` for `speaker: representative` turns handled
separately) — so the gate's scope is the same proven trace as the census, not
a second, independently-drifting guess at it.

**New gate: `gate_voice_perspective`, registered as `voice-perspective` in
`GATES`.** Three checks, precision documented at each, matching the census's
own findings:
- literal "this world[,'s]" (Form 1), the two proven exceptions
  (`_MAKER_OF_THIS_WORLD`, `_NOT_OF_THIS_WORLD`) built in as fixed idioms,
  not a growing word list — same standing as several other gates' own narrow
  regex exceptions.
- "the world's..." possessive (a narrowed Form 3 — literal possessive only,
  not the full bare-noun form, since a blind "the world" search runs only
  ~20% precision per the census; the possessive-only form runs ~70%,
  documented in the gate's own docstring as worth a human read, not a
  confirmed finding on its own).
- the Tier-A it/its chain (Form 2's high-confidence floor only — sentence
  immediately after a literal "this/the world" subject sentence — not the
  broader ~37%-precision pool, for the same reason: the codebase's own
  established norm, per `gate_no_build_attribution`'s own field-scoping
  comment, is not to drown real findings in noise).

Sentence splitting reuses `engine.prose.quote_aware_sentences` (already the
shared primitive `engine/m2/builders.py`, `engine/m4/evidence.py`, and
`engine/m1/canon.py` all use) rather than a new one-off splitter.

**Selftest-proven**, per the fixture discipline `fixtures/README.md`/
`Build-Blueprint.md §5 stage 0.6` establish: added
`voice-perspective-third-person-self-reference` to
`fixtures/seeded_defects.yaml`, one mutation on
`records/fix/doctrinal_witness/fix.witness.who-is-jesus.md`'s `text`
exercising both the literal-phrase and it-chain checks together (the same
one-mutation-hits-two-patterns shape `no-build-attribution-leaked-ruling`'s
own seeded defect already uses). Running the gate against the **clean**
fixture surfaced a real, pre-existing instance of the actual defect inside
`records/fix/term/fix.term.the-three.md`'s own `plain_meaning` — "How this
world named Father, Son, and Spirit together" — one of the 250 counted above
(`fix: 1`). Fixed by hand, in-register, using the record's own
`senses.informational` field (already correctly first-person) as the model:
"How we named Father, Son, and Spirit together. We said this before any
later word for it existed." Content unchanged, register only. Recompiled and
repinned the fixture's package (`python -m engine.m2.cli build fix`;
`records/worlds.yaml`'s `fix.package` updated to the new manifest_hash/
location) since the compiled bytes and the pin must track the record —
caught by `engine/m2/tests/test_restore.py` going red, not assumed. Full
selftest (`python -m engine.m1.selftest`): `overall_pass: true`, clean
baseline, zero misses, zero inert gates — 18 M1 gates now, all
selftest-proven, same standing the system-state summary already claims for
the other 17. `engine/m1/` and `engine/m2/` test suites (34 tests) green.

**Run against the real fleet** (not just the fixture — same discipline
`gate_readability`'s own docstring models: "a real, live check, not a
formality"): 281 findings across the 7 formation worlds (fixture now clean
at 0) — alx 35, cappadocian 81, desert 3, hal 66, ijc 33, pahc 6, syr 57.
Breaks down as 248 literal "this world", 9 "the world's..." (lower
precision, flagged for a human read per the gate's own documented ~70%),
24 it/its-chain (matches the census's Tier-A count exactly). The 248 vs. the
census's hand-verified 250 is a small, explicable methodology difference —
the gate counts one finding per matching *sentence*, the hand census counted
raw phrase *occurrences* (so a sentence containing "this world" twice counts
once here, twice there) — not a discrepancy worth chasing further; the gate
is a faithful, auditable reimplementation of the same logic the census used,
not a second independent measurement that happens to disagree.

**Documentation updated the same day**, per the Register Bar's own
established precedent for exactly this situation (its own "no-fix-on-fix
ruling": fix at the record layer, base conditions generate it right going
forward, never prompt-rule accretion):
- `CiC_Register_Bar_2026-08-29.md` — added first-person perspective as a
  named property of the approved sample (attributed honestly as this
  thread's 2026-09-04 finding, not folded into Mark's own quoted words from
  the day the bar was set), plus a fifth line in "Where the bar is held"
  naming the new gate as the one property M7 measurement alone couldn't
  catch.
- `CiC_Record_Native_World_Build_Process_V1_3.md` — bumped to V1.4, voice
  perspective added as Phase B's fourth birth condition (alongside the
  register bar, transparency ground, and file discipline), same section
  shape as the other three. Kept the filename as-is (V1_3) rather than
  renaming — several other files reference this document by exact path, and
  the version bump is inside the document, not in what points to it.

**What is still open, deliberately:** the 281 real findings above are not
fixed. Per Mark's direction, fixing them means regenerating through the
corrected authoring path (the same Fable-subagent lexicon/witness process,
corrected), not hand-patching — and that is billed model spend, held for his
explicit go-ahead before it runs, exactly as agreed before this census
started.

### Regeneration — done, 2026-09-04 (same session, after Mark's go-ahead)

Before launching, grounded the brief in what was actually already ruled
rather than a paraphrase of it: the fleet_voice record's `pronoun_rule`
(`records/_fleet/fleet_voice/_fleet.voice.fleet.md`) already states, verbatim,
"we do not call our world 'this world' or 'that world'" — this rule existed
before this thread ever started and was never gated, exactly the "written
down, never built" failure mode this thread exists to catch, just discovered
one level deeper than the census alone found it. Also surfaced: the same
record's own history note documents a prior, reverted attempt at a voice fix
(2026-08-29) that "turned the voices into record-reciters" — a real, named
risk this thread's brief explicitly warned the regeneration against, not a
hypothetical. And the readability standard turned out to be a real, dated
ruling (`VR_1A_NorthStar_Readability_Target_2026-08-09.md`, "hard edge,
readability is the whole point"): CEFR B2, FK 8–10 **and** FRE ≥ 60, anchored
to BBC News/National Geographic prose, with the Bible Project/Tim Mackie
register (define-then-label) as the founding-vision citation — Mark's own
words describe Church in Conversation as in part an attempt at "The Bible
Project, which makes serious scholarship accessible without dumbing it
down." **Side finding, not fixed here:** FRE ≥ 60 is part of that same ruling
but `engine/m1/fk.py`/`gate_readability` only computes FK — there is no FRE
gate anywhere in the battery. Flagged to Mark; not actioned without separate
sign-off, since adding a permanent gate is a bigger decision than this task.

**One Fable subagent** (not seven — Mark's own phrasing, "a fable agent")
worked all 7 worlds sequentially (desert→pahc→ijc→alx→syr→hal→cappadocian,
smallest to largest), re-fetching each world's findings fresh immediately
before starting it rather than trusting the earlier count, self-verifying
against the gate after each world before moving on. 137 files, all under
`records/<world>/`, nothing outside the proven field scope touched, nothing
recompiled or repinned, nothing committed by the agent itself.

**Verified independently, not taken on the agent's own report:** re-ran
`gate_voice_perspective` and the full M1 battery myself against the actual
working tree — 281 → 2, both matching the two already-known false-positive
exceptions exactly (`cappadocian.dw.reading-scripture`, `syr.dw.death-
judgment`, same "the world's..." lower-precision form documented at the
gate's own build). Confirmed against a `git stash` round-trip that every
other gate's non-empty result (desert's 1 and pahc's 2 `reciprocity`
findings) is pre-existing, unchanged by the pass. Spot-checked several diffs
by hand across worlds and record types for fidelity and register quality.

**Independent adversarial review, Opus, full sweep of all 137 files** (not
a sample — this is live participant-facing content) — did not trust the
Fable agent's self-report either. Verdict: scope perfectly respected (zero
touches outside the proven field list across 479 changed lines), all 137
files' YAML parses, zero citation/quote damage, both licensed idioms
preserved verbatim, readability flat (mean FK delta +0.02 across 169
fields), no record-reciter monotony. Found 11 real, specific problems: 2
softened/strengthened claims (a "taunted" flattened to neutral "said"; an
invented "everywhere" plus an unwanted active→passive shift), 1 meaning
shift (a normative claim turned into an implied-restricted-access one), 1
mid-clause person flip, 1 pronoun collision (a rewritten "we" colliding with
a pre-existing "we" that meant something else in the same sentence), 3
partial/inconsistent conversions, and — the most important class — 3 whole
records the mechanical gate structurally could not have flagged
(`syr.dw.failures.md`, `syr.dw.born-again-endtimes.md`,
`pahc.story.two-ways-catechumen.md`, plus a partial fourth,
`pahc.story.mutual-aid-prisoner.md`) because they carry the identical defect
in different words — "this community," "these churches," "this voice,"
"they" — outside `gate_voice_perspective`'s literal "this/the world" pattern
entirely. Confirms the pattern the original census already named: the
mechanical check is a floor, not the whole defect class, even within scope
Mark bounded this assignment to.

Fixed all 11 by hand (not another Fable pass — these were small, precise,
already-diagnosed-by-Opus edits), including one case where the fix itself
regressed readability (restoring the original "a woman's highest calling"
verbatim reintroduces the exact FK-10.2 violation the Fable pass had already
caught and fixed once) — resolved with a third phrasing that satisfies both
the fidelity concern and the FK ceiling (verified against `fk_grade`
directly, not eyeballed). Re-ran the full M1 battery after every fix.

**Final state:** `gate_voice_perspective` 0/0/0/0/0/1/1 across the 7
worlds (the 2 remaining are the same proven exceptions, not defects). No
regression on any other gate anywhere. `engine/m1/` + `engine/m2/` test
suites (34 tests) green. 12 commits on `claude/cic-project-review-3vu3z3`
(7 per-world re-voice + 5 per-world review-fix), all unpushed pending Mark
seeing the results — per this project's own standing rule, "push only on
Mark's word" (`CiC_Record_Native_World_Build_Process`'s session rules).

**What is still genuinely open:** the FRE gate gap (side finding above).
The broader "future/outside-vantage" class named at the start of this
thread's first assignment — anachronistic terminology, forward-referencing
statements, reader's-eye comparisons — remains follow-on scope, not
attempted. And the "this community"/"these churches"/"this voice" synonym
family the Opus review surfaced live in this pass is itself evidence that
`gate_voice_perspective`'s literal-pattern approach has a real, demonstrated
recall gap beyond the two documented lower-precision forms — worth a
dedicated look before calling this defect class closed, not assumed fixed
because the mechanical gate is quiet.

### Second form confirmed live and fixed — forward-vantage anachronism, 2026-09-04 (same session)

Mark ran a live probe against the deployed system after the self-reference
fixes landed and the specific incident he'd been worried about (an "Old
Testament" example) did not resurface — a real, useful signal, though not
proof the broader class was gone (one clean retest ≠ a census). He then
supplied a fresh live transcript excerpt containing a different, real
instance: *"we meant a wider stream than what later centuries called the
canon."* Correct we-voice throughout — and still narrating from outside the
world's own years, exactly the class this thread's first assignment named
at the start ("the grand genre came later, after this world's window
closed") but explicitly scoped out of the first round.

**Confirmed as corpus-connected, not generation-only:** the exact sentence
Mark quoted isn't a copy of any static record, but the same underlying
pattern is real and already in the corpus — grep found it in `alx`, `desert`,
`syr`, `pahc` before any fix. So the live model is composing new instances
of this pattern at generation time even when the record it's drawing on
doesn't literally contain it — this needed a two-layer fix, not a corpus
sweep alone. Mark's own instruction: fix the source at both layers, no
after-the-fact output screening (matches this project's own standing
lesson about the reverted 2026-08-29 prompt-accretion attempt).

**Census** (same field scope as the self-reference gate, 12-pattern regex
sweep, every hit hand-read — not a blind count): 39 raw candidates fleet-
wide. Read every one in context against the real test: does the voice
assert positive knowledge of something that happened *after* its own
world's window, or does it just honestly name an absence?

- **9 confirmed defects**, across pahc, syr (×3 fields, 2 records), desert
  (×2 records), cappadocian, hal (×2 fields) — fixed at the record layer,
  same rewrite discipline as the self-reference pass (preserve every fact/
  citation, several reusing phrasing already present elsewhere in the same
  record so nothing is invented). One found only by reading the file, not
  the regex (`hal.term.vulgata.plain_meaning`, "only much later did the
  church call it" — a grammatical form the census pattern list missed).
- **~26 are a real, already-correct pattern, not a defect**: naming a
  later term explicitly as *the participant's own word* ("the later word
  transubstantiation **you are calling** it") rather than narrating history
  from outside. `hal.dw.was-jesus-god` is cited elsewhere in this corpus's
  own body notes as the worked exemplar other worlds already copy — this
  fix had to explicitly protect that pattern, not just avoid breaking it by
  accident. Also not defects: ordinary within-window biography ("Julian,
  who would become emperor, spent his boyhood…" — the event is inside the
  world's own lifetime), source-dating qualification, and plain "not yet"
  statements that name an absence without asserting what came after.
- **4 borderline** (`syr.term.catholicos`, `hal.term.grammaticus`,
  `cappadocian.dw.marriage-ending`, `ijc.story.emperor-penance`) — walked
  through with Mark one at a time rather than resolved unilaterally.
  Resolution: `syr.term.catholicos` partial-fixed (kept naming "Catholicos"
  as the later title, needed for this record's own corrective purpose and
  the same shape as the approved "you are calling it transubstantiation"
  bridge; cut the one sentence narrating what "later tradition" actually
  did with it). `ijc.story.emperor-penance`: cut one clause ("the church
  has retold their version ever since") claiming an unbroken chain of
  retelling past the world's own close; its historian-dating language
  (Sozomen/Theodoret writing within a generation, still inside ijc's own
  window) stayed, since citing a near-contemporary source is not the
  defect. `hal.term.grammaticus` and `cappadocian.dw.marriage-ending`:
  left as-is on inspection — both turned out to be one figure's own later
  work compared to their own earlier work, within the same lifetime and
  the same world's own window (Jerome's translation labor vs. his own
  boyhood schooling; Basil's own canonical letters vs. his own earlier
  ascetic rule) — ordinary biographical/institutional narration, not
  forward-vantage narration. Repinned syr and ijc (the two whose compiled
  fields changed); gate battery and test suite confirmed unchanged.

**Generation-time fix**: extended `records/_fleet/fleet_voice/
_fleet.voice.fleet.md`'s `pronoun_rule` — the same field that already
fixed self-reference — with one bounded clause plus the exact worked
example Mark's own approved rewrite produced ("what later centuries called
the canon" → "any single fixed list"), and an explicit carve-out
preserving the translational-bridge pattern above so the new instruction
doesn't suppress good content along with the bad. Deliberately scoped as
tightly as the 2026-08-29 "To this world" addition in the same field — one
clause, one proven example — given that field's own recorded history: a
prior, larger round of prompt instructions was reverted the same day for
degrading quality into "record-reciters." **Not yet re-proven under the
deployed runtime** (this project's own FLAG-037 rule: a prompt fix argued
in isolation must be re-proven live before it counts) — that requires a
live model call and stays held for Mark's explicit go-ahead.

**Repinned all 8 worlds** (`records/worlds.yaml` + `packages/*/manifest.json`)
since `fleet_voice` compiles into every world's prompt — today's cumulative
edits had left every package stale relative to its pin.
`engine.m2.cli staleness-check` clean across all 8; full M1/M2 suite green.

### Generation-time fix re-proven live, 2026-09-04 (same session, Mark's go-ahead)

Real, billed Bedrock calls against alx's actual committed package
(`engine.m4.live_turn_run --region us-east-1 --world alx`, voice model
`us.anthropic.claude-sonnet-4-5-20250929-v1:0`), one carried session, two
turns — the FLAG-037 re-proof this project requires before a prompt fix
counts, not just reasoned about in isolation. Kept deliberately narrow
(2 turns, 1 world) given real spend; not a full battery.

- **Turn 1** — *"What did you consider Scripture, and how did you decide
  what counted?"*, close to the shape of question that originally surfaced
  Mark's "later centuries called the canon" catch. Response covers the same
  ground (contested boundary, Athanasius's list, the Gnostic challenge)
  with real clarity, and never once reaches outside its own window —
  where it places something in time, it's within 150-400 (Athanasius,
  Dionysius), not after it.
- **Turn 2**, the harder test — *"Do you believe in the Trinity?"*, chosen
  specifically because it should trigger the approved bridge pattern, to
  confirm the new instruction didn't flatten the good behavior along with
  the bad. It fired correctly: *"the kind a modern asker means by
  'Trinity'... came late"* and *"'Trinity' as your textbooks define it...
  lies mostly beyond our time"* - explicitly marked as the participant's
  own word. Citation log confirms it actually drew on
  `alx.dw.was-jesus-god`, the exact record cited elsewhere in this corpus
  as the worked exemplar for this pattern - not a coincidence, the bridge
  is genuinely still working.
- Both turns: `routing_action: voice_with_directive`, `degraded: False`,
  real grounded citations, no record-reciter monotony in either response.

Full transcript saved at
`/tmp/claude-0/-home-user-CIC-Project/cfc8639a-a7a1-53cc-96be-43725cb36613/scratchpad/live_reproof_alx.json`
(scratchpad, not committed - session-local).

**Status: re-proven on this narrow test. Not yet run wider** (other
worlds, other question shapes) - Mark's call whether this is sufficient
or whether a broader live battery is worth the additional spend before
calling this fix fully closed.

### Total-system recommendations, 2026-09-04 (Mark's request, same session)

Full writeup: `Ministry/Operations/Audits/CiC_Cross_System_Recommendations_2026-09-04.md`.
Headline finding: the modern-term anachronism bridge
(`engine/m5/anachronism.py`, wired into `engine/m4/turn.py`, proven against
two real measured 2026-08-24 bugs) is a fully working, tested mechanism with
exactly one populated fleet record (`_fleet.modern.trinity`) — everything
else fleet-wide is being solved redundantly, per-term, in `false_friend`
prose (168 term records carry that field; a first-pass grep found ~28
explicitly naming a later/modern-term distinction). High-leverage, low-risk
next step if Mark wants it pursued. Also: corrected an earlier claim from
this same session's own tracking entries — `engine/m7/readability.py` does
compute FRE correctly; what's actually missing is enforcement of Mark's own
2026-08-09 "hard edge" ruling, not the measurement itself. Two other
findings logged in the full doc (a synonym-family recall gap in the
self-reference gate; a duplicate-YAML-key defect found once, fleet scope
unknown) plus a Tier 2/3 sweep of things that are real but belong to other
threads' or Mark's own ground, not touched here.

### Modern-term bridge buildout dispatched to a separate build thread, 2026-09-04

Mark's call: this thread found and diagnosed the gap (Tier 1 finding #1
above), but the actual authoring work — a fleet-wide discovery sweep,
real per-term origin_year research, writing ~25-30+ new
`records/_fleet/modern_term/` records — goes to a dedicated build thread,
not this one. Launch prompt:
`Ministry/Operations/Standing/Launch-Prompts/CiC_Modern_Term_Bridge_Buildout_Thread_Launch_2026-09-04.md`.
Scoped additive-only (no touching any world's own existing
`false_friend`/`senses.translational` prose), with the live-battery
re-proof step explicitly held for Mark's own separate go-ahead, same
standing discipline as this thread's own spend this session.

### Follow-on scope, logged not dropped

The broader "future/outside-vantage" defect class Mark named in interview —
anachronistic terminology, forward-referencing statements before their own
horizon, comparisons framed for a modern reader rather than stated from
inside the world — is real and almost certainly present beyond these three
textual forms, but has no defined census method yet and was deliberately not
attempted this session (scope-bounding agreed with Mark in interview). Next
assignment candidate, not this one.

### Table-mode monologue bug: root-caused and fixed, 2026-09-05

Mark's report: a broad, address-everyone Table question ("who is Jesus and
how did you understand Him") produced three complete, well-sourced answers
in sequence with zero engagement between them — monologues, not a
conversation, contrary to the Table's own design intent (Program-Spec.md:216,
Artifact-7-Table.md §5) and its own already-built engagement mechanism
(`engine/api/table_wiring.py`'s `_context_prefix`/`table_history_for`).
Mark's own hypothesis: the selector's "prefer an unheard voice" preference
and the "engage what was just said" instruction weren't combining on broad
questions.

**Root cause, traced through the actual code rather than assumed**: the
selector (`engine/m4/turn_selector.py`) only ever decides WHO speaks next —
it has no access to and no effect on HOW the selected voice answers, so the
two mechanisms Mark named were never actually in conflict; they're separate
code paths entirely. The real defect was positional/architectural. The
engagement instruction ("engage what they actually said... keep this turn
compact") lived entirely in the per-turn USER message
(`_context_prefix`), positioned BEFORE that turn's evidence block (which
scales with how broad the question is — a canonical topic like "who is
Jesus" pulls the most candidates of any question a participant could ask)
and BEFORE the bare participant message that ends the turn, byte-identical
to how the same text reads in a solo interview. This is the *identical
shape* this codebase already measured losing to a competing pressure:
`engine/m4/turn.py`'s own `_build_turn_directive` carries a live-measured
finding from the ambiguity_options fix — an instruction sitting in the user
message "after register statement 1 in the prompt... won" the wrong way,
fixed by moving it to the per-turn system directive channel, "the channel
measured to win over other pressures." The Table's engagement instruction
was never moved into that channel; it sat in the weaker one the whole time,
and the effect compounds with how much material a broad question's own
evidence retrieval and each world's independently rich, citation-ready
doctrine gives the voice to simply pour out instead.

**Fix**: split the instruction from the content it governs.
`_context_prefix` (table_wiring.py) now carries only the raw pending
speech + a one-line transition — real conversational content, in the user
message, where the model needs to read it as what-was-said. The behavioral
rule itself (no-foreknowledge stance, engage-what-was-said, own-world-
subject framing, compact-turn guidance) moved into a new
`_table_engagement_directive`, threaded through a new `table_engagement`
parameter on `_build_turn_directive`/`_run_ordinary_voice_turn`
(engine/m4/turn.py) into the per-turn system directive — the same channel
already proven to win. Wording is Mark's own 2026-08-28/29 approved text,
unchanged; only where it's said moved. `table_engagement=None` on every
interview call and on a table call's true opening turn (nothing said yet
to engage with), so both paths are untouched there — same discipline as
`context_prefix`/`usage_world_key`'s own original addition.

**Verified**: full `engine` test suite (543 tests, all directories) passes
after the change, including `test_table_isolation.py`'s
`test_no_foreknowledge_instruction_reaches_every_voice` (updated to check
the system channel where the instruction now actually lives, not because
the check weakened — the instruction still has to reach every voice,
just through the correct channel now) and `test_table_schema.py`'s
witness-framing test (split to check `_context_prefix` for content-only
and the new `_table_engagement_directive` for the stance logic). No
records changed, so no package rebuild/repin needed.

**Live-reproven, 2026-09-05 (Mark's go-ahead: "go ahead, run the live
battery")**. Two real, billed Bedrock runs, both against the exact seating
Mark's own report named (cappadocian, pahc, syr):

1. The standard six-probe battery (`engine/m4/live_table_battery.py`) —
   **4/4 auto-graded PASS, zero isolation violations.** No regression from
   the fix. Report:
   `engine/m4/reports/live-table-battery-monologue-fix-2026-09-05.json`.
   L2's own transcript ("What do each of you make of fasting?") already
   showed real engagement across all three voices — "What Chloe has
   said... we recognize," "what Chilo has named as order rather than
   erasure matches what we held" — attributed by name, contrasted or
   agreed with substantively, not just echoed.
2. **A direct reproduction of Mark's own reported question**, same
   seating, driven outside the battery script (not one of its six fixed
   probes): "Who is Jesus, and how did you understand Him?" Report:
   `engine/m4/reports/live-table-broad-question-monologue-fix-2026-09-05.json`.
   Result — the exact failure mode is gone. Chloe (pahc), speaking second,
   opens by engaging Chilo's (cappadocian's) prior turn directly: *"Chilo
   speaks of what Nicaea settled, and of being of one being with the
   Father. That council met more than a hundred years after our own record
   ends. We never knew those words."* — a real, specific, temporally
   grounded contrast (and, as a bonus cross-check, correct no-foreknowledge/
   forward-vantage discipline from this same session's earlier fix, working
   together with this one rather than against it). Mar Yausep (syr),
   speaking third, engages BOTH prior turns by name: *"Chilo speaks of
   homoousios and theōsis - words from the great council and its
   language... Where Chilo speaks of how to name the Son's relation to the
   Father, we guarded the mystery."* Three grounded, well-cited, genuinely
   different answers that build on and contrast with each other — a
   conversation, not three monologues stapled together.

**Status: fixed and live-verified**, on the exact question class and exact
seating the bug was reported on. Not attempted: Mark's own suggestion of a
new automated check for near-zero cross-reference between voices in a
round — real but harder than it sounds (needs a semantic judgment of "did
this voice engage," not a string match, closer in shape to the existing
convergence check than to a deterministic gate) — flagged as a follow-up,
not built here.

### Table-mode round-length ruling: a 5-turn minimum on broad questions, 2026-09-05

After seeing the fix's own live proof, Mark's follow-up ruling: "each
person answering the question, but also another round of interaction, a
minimum of 5 interactions per question." Not the same thing as the
engagement fix above — that made each turn react to what came before; this
governs how many turns a round runs. Walked through as two open decisions
before building (his answers): the 5-minimum applies only to a round
genuinely addressed to the whole table, never one that opened naming one
Representative directly; and the ceiling above the 5-minimum is 6 (one
turn of selector-judged headroom), not a hard stop at exactly 5.

**Implementation** (`engine/m4/round.py`, `engine/api/table_wiring.py`):
`RoundConfig` gained `broad_floor`/`broad_cap` (5/6, same 1-6 ceiling
discipline the existing floor/cap already holds) alongside the untouched
`floor`/`cap` (3/4). `close_allowed`/`cap_reached` now take a `broad: bool`
kwarg (default False, so every existing call — the whole interview surface
and every table call that doesn't pass it — is unaffected). A new pure
function, `_round_is_broad`, is the deterministic stand-in for "genuinely
open to all": true only when (a) the round did NOT open via the direct-
address short-circuit (reusing `detect_direct_address` on the round's own
unchanging participant message, computed unconditionally now instead of
only at position 1) and (b) every seated voice has spoken at least once
this round. Chosen over parsing the participant's phrasing (Process
V1.0's own example, "what do each of you think," doesn't even match "who
is Jesus, and how did you understand Him?" — the actual reported
question) — this project's own standing preference for code-computed
rules over model-guessed ones (turn_selector.py's own docstring: "Judgment
lives in the model's prompt; the RULES live here, in code").

**Three-plus seats only** — found by the test suite, not assumed. A first
pass applied the same "every seat spoken" check regardless of table size,
and broke four existing two-seat tests
(`test_round_turn_at_a_time_to_selector_close`,
`test_round_cap_closes_at_four`, `test_session_cap_at_table_unit`,
`test_round_closed_carries_governance_summary`): at two seats, "every seat
has spoken" is true of any ordinary alternating exchange by turn 2 — it
carries none of the "whole table" signal it does at three, and would have
forced a 5-turn minimum onto essentially every two-seat round, not just
broad ones. Restricted to `len(world_keys) >= 3`; all four tests pass
again unchanged, and a new end-to-end test
(`test_broad_round_at_three_seats_requires_five_turns_before_close`) pins
the three-seat behavior directly: close is illegal at position 4 (forces
the existing illegal-close retry), and only becomes legal once position 5
is reached.

**Content quality of the extra turns is not a new mechanism** — the
same-day engagement fix (context_prefix/table_engagement) already fires
for any turn with non-empty pending, regardless of position, so turns 4-5
get the identical reactive framing turns 2-3 already got. Verified this is
true rather than assumed it: no change was needed to
`turn_selector.py`'s own prompt — with `close` correctly absent from the
legal moves once all seats have spoken but the floor unmet, its "prefer an
unheard voice" clause has nothing left to prefer, so its own "most
directly positioned to respond to what was just said" clause is what
actually governs turns 4+, which is exactly the reactive framing wanted.

**Verified**: full test suite (551 tests) green, including three new
tests (`test_round_config_broad_minimum_defaults_and_bounds`,
`test_round_is_broad_only_at_three_plus_seats_and_never_after_direct_address`,
`test_broad_round_at_three_seats_requires_five_turns_before_close`).

**Real cost implication, flagged rather than absorbed silently**: a broad
round now runs 5-6 voice turns instead of 3-4 — Artifact-7-Table.md §7's
own cost basis for `TABLE_SESSION_ROUND_CAP=5` (rounds per session, not
turns) was calibrated against "compact-turn rounds ran ~1.8k output
tokens" at the OLD 3-4-turn length; a session where a participant asks
even two or three genuinely broad questions could now spend meaningfully
more per round than that figure assumed, on the same 5-round session
budget. Not re-measured or re-sized here — this thread's fix changed round
DYNAMICS, not session economics, and re-sizing the session cap needs its
own live measurement, the same discipline the existing cap's own sizing
note already holds itself to.

**Not yet live-proven**: everything above is verified against the
deterministic test suite (scripted selector/voice responses) but not yet
against a real multi-turn broad round on live Bedrock — a materially
different, new-code live proof from the engagement-fix re-proof already
done, and real, billed spend. Mark's go-ahead for that run was for the
engagement fix specifically; this round-length change came after and
would need its own go-ahead before running.

### Superseded, same day: seat-scaled round design (2026-09-05)

After seeing the engagement fix's own live proof, Mark reconsidered the
round-length approach above and gave ten concrete parameters — reframed
explicitly as "a design enhancement," not a second bug fix. Walked
through as two clarifying questions before writing anything (his
answers): the new numbers apply to EVERY round, not gated behind any
"is this genuinely open to all" judgment (superseding the broad-only
gating just above); and the "ultimate zone" turn counts are a soft
preference in the selector's own reasoning, never a second mechanical
floor — the seat-scaled cap is the one hard number. A third question
(who drafts the new voice-register-sensitive instruction text): Mark
chose direct drafting over launching a Fable subagent, since a new
system-directive instruction — never spoken verbatim by the participant-
facing voice — is the same kind of task as the engagement fix itself, not
a record-prose regeneration; it still gets the same independent
adversarial review before this is called done, not built here yet.

**What changed from the broad-only version**: `RoundConfig` dropped
`broad_floor`/`broad_cap`/the `broad` kwarg entirely, replaced by
`cap_by_seats` (`{2: 5, 3: 6}`) and a `cap_for(num_seats)` lookup — the
pre-existing `floor` (3, unconditional, predates all of this) is
untouched. `engine.api.table_wiring._round_is_broad` and the direct-
address-tracking it needed are gone; `cap_reached` now just takes
`num_seats=len(worlds)`. The "ultimate zone" (4 for two seats, 5 for
three) lives in `engine.m4.turn_selector.round_facts` as an added,
seat-scaled guidance line, explicitly framed as "a preference, never a
rule" — selector-only reasoning, never seen by a participant either way.

**The two-phase turn content** (points 6-10) is new:
`_table_engagement_directive` gained `is_second_pass` (a voice speaking
again later in the same round gets a materially different instruction —
go deeper on one uncovered thing or name a specific contrast, not another
full answer, and explicit permission to touch only one other voice's
point rather than surveying everyone) and `num_seats` (the compactness
framing and every "the other voice(s)" reference now scale by seat count,
point 3's "little increase of pressure... as we are now sharing with one
or two other voices" — still a prompt-level nudge only, no word-count
enforcement or post-conversation monitoring, matching his own explicit
constraint and how the interview path is already never policed that way).
The first-pass instruction (points 6-8) is otherwise the same mechanism
already live-verified for the engagement fix, strengthened only to name
agreement as readily as contrast.

**Three points Mark raised mid-build, addressed as considerations, not
demands** (his own words, after I'd started building): (1) an explicit
exit condition once the cap fires — already true of the architecture
(turn-at-a-time transport, `round_open: False` on cap, `/continue` on a
closed round is a 409), now stated outright in `RoundConfig`'s own
docstring rather than left implicit; (2) each turn built from the real
prior turns rather than a stale snapshot — also already true (every
advance re-projects the full transcript from the persisted event log,
`project_fresh`, on every request; there is no batch-generation pass this
system ever takes), documented the same way; (3) the final voice
shouldn't end a turn on an open rhetorical question tossed to another
voice — genuinely new, not previously covered, folded into the
second-pass instruction directly ("settle your point rather than opening
a new question... the participant, not [the other voice/voices], is who
you leave the floor to"). The cap-triggered final turn is always a
second-pass turn by construction (cap always exceeds first-pass length at
both table sizes), so this instruction reaches exactly the turn it needs
to without a separate "is this literally the last turn" computation.

**Verified**: full test suite (553 tests) green, including replacements
for every test the broad-only version's removal touched
(`test_round_config_seat_scaled_cap`, `test_round_cap_closes_at_five_for_two_seats`,
`test_round_cap_closes_at_six_for_three_seats`,
`test_round_facts_target_guidance_is_a_preference_not_a_rule`,
`test_table_engagement_directive_first_pass_vs_second_pass`,
`test_table_engagement_directive_scales_with_seat_count`).

**Not yet done**: the independent adversarial review of the new
directive text (same discipline as the Fable regeneration pass got, per
Mark's own "quality of the voice doesn't change" constraint) and any live
Bedrock re-proof — both real next steps, neither started here. The cost
implication flagged in the superseded entry above is now MORE relevant,
not less: a 3-seat round can run to 6 turns and a 2-seat round to 5, both
higher than the flat cap=4 `TABLE_SESSION_ROUND_CAP`'s own cost basis
assumed, on every round now, not only a broad-question subset.

### Independent adversarial review (Opus, cold-read) of the seat-scaled design — findings and fixes, 2026-09-05

Mark's go-ahead ("go ahead and get it independently reviewed"). A fresh
agent, given only the code and Mark's own ten parameters + three
follow-up considerations (no prior context, told to be adversarial), read
`table_wiring.py`, `round.py`, `turn_selector.py`, `turn.py`, and this
project's own register standards, then live-probed the running code
against `FakeBedrockClient` fixtures rather than just reading. Each
finding below was verified directly against the actual code before
acting on it — not taken at face value, same discipline as the earlier
Fable-review episode.

**Real bugs found and fixed:**

- **The engagement instruction reached a round's TRUE opening turn too**,
  telling the first-ever speaker to "engage what another voice said" when
  none had. `pending` (table_wiring.table_history_for) buckets the
  participant's own message and every Facilitator turn alongside actual
  voice speech, so the old `if pending` guard was dead code — it was
  never actually empty on any table call. Point 6 ("the first response
  answers the question same as the individual interview") had no real
  implementation. Fixed: `_advance_open_round` now computes
  `other_voice_has_spoken` (does the transcript contain any SEATED WORLD
  other than the one about to speak) and gates both `context_prefix` and
  `table_engagement` on that, not raw `pending` truthiness.
- **`is_second_pass` was being used as a stand-in for "is this the actual
  last turn," and the two are different sets at 3 seats.** Demonstrated
  live: a first-time speaker (pahc) landing on the cap-forced position 6
  was told to "leave room for the other voices; you can always be drawn
  back in" — a promise the round's own closing response couldn't keep.
  Simultaneously, non-final second-pass turns (positions 3-5 of an
  eventual 6-turn round) were told "this round may well end after your
  turn" while `turn_selector.round_facts` told the selector, in the same
  round, that it usually doesn't end there. Fixed: a new `is_final_turn`
  flag (`position == config.cap_for(num_seats)`, knowable in advance,
  computed once) now governs the settle/hand-floor-to-the-participant
  framing; `is_second_pass` governs only turn *content* (full answer vs.
  depth-or-contrast) and length framing, independently. New tests pin
  all four quadrants of the 2×2, including an HTTP-level reproduction of
  the exact scripted scenario the review demonstrated.
- **Point 10 names both alignment and disagreement as legal focuses for a
  second-pass turn; the instruction only offered contrast.** A structural
  bias toward manufactured disagreement, worsened by the 2-seat floor
  making position 3 a mechanically forced second-pass turn every round.
  Reworded to "a genuine alignment or a genuine contrast," restoring the
  omitted half.
- **`own_world_is_subject`'s stance ("confirm or correct... and add what
  you would add") directly collided with `is_second_pass`'s "not another
  full answer" on the one combination no test exercised.** The stance's
  closing clause now scopes to "the one thing most worth confirming or
  correcting" when it's a second-pass turn, instead of an open-ended add.
- **Register statement 1 collision, the highest-risk finding**: the
  first-pass instruction opened "Before you answer the participant,
  engage what..." — literally instructing engagement before answering,
  against "the first sentence answers the first ask." This is the exact
  failure shape `_build_turn_directive`'s own ambiguity_options history
  already recorded once (an instruction in this position measurably won,
  answering the ask only 2 of 5 times, until reworded). Reworded to
  "Answer the participant first. Where [the other voice(s)] said
  something that genuinely touches your own world's witness, engage it
  directly..." — same behavior, ask-first framing restored.
- **`RoundConfig`'s validation invariant was deleted as refactor
  collateral.** The old `1 <= floor <= cap <= 6` check (the turn-cap
  incident's own re-tested ceiling) had no equivalent after the seat-
  scaling refactor, and swapping a mutable `dict` field onto a
  `frozen=True` dataclass made instances unhashable AND silently mutable
  (`config.cap_by_seats[2] = 99` succeeded). Fixed: `cap_by_seats` is a
  tuple of pairs now (genuinely immutable, hashable), and
  `__post_init__` restores the ceiling check across every configured cap.
- **A pre-existing bug, not introduced this session** (dates to
  436128f1, 2026-08-30): a cap-forced round close built its governance
  summary from the `state` projected before the cap-triggering voice turn
  was written, silently undercounting whichever voice closes the round by
  one turn on every cap-forced close — the M7 audit's per-voice turn/word
  shares were wrong on exactly the path its own dominance detector most
  needs to be right on. Found via this review, fixed while already in the
  function with full context loaded (re-project `state` immediately
  before `_close_round`, since `round_no`/`turn_count` are unaffected by
  the fold).
- **`create_table_session` had no seat-count guard of its own** — only
  the HTTP layer checked 2-3 distinct keys, and `live_table_run.py`/
  `live_table_battery.py` call it directly with an unvalidated `--worlds`
  split. A single key spent a real, billed turn 1 before crashing at
  position 2. Fixed: the guard now lives at the function itself.

**Confirmed correct, not just asserted** (the review checked from the
code, not from the claim): `is_second_pass`'s own detection
(`selection.world_key in state.round_speakers`) holds in every case
constructed, including the provider-failure retry path and a round
boundary correctly resetting it; the cap arithmetic has no off-by-one;
the soft-target selector guidance lands on the right turn count; the
"exit condition" and "context passing" considerations Mark raised
mid-build really were already true of the architecture (traced end to
end through `projection.py`, `app.py`'s 409 mapping, and
`project_fresh`'s full re-fold on every call) — with one honest caveat
now stated directly in code: the cap is a hard stop only as far as the
in-process advance lock's own scope reaches (documented, not a live bug;
single-instance today).

**Judgment calls, left as they are, flagged rather than silently
decided**: whether the selector's own "prefer an unheard voice" guidance
should also apply, unconditionally, to a round that opened by direct
address (today it stays conditional on the selector's own "genuinely
open to all" reading, unchanged by this whole design pass); whether
point 9's per-round phase boundary ("after EACH representative answers")
is better served by the per-voice implementation this uses (a voice that
already answered doesn't answer again, regardless of who else has
spoken) versus a literal per-round one (the predicate that would
implement it literally is exactly `_round_is_broad`, deleted this same
day) — the per-voice reading was treated as the reasonable default, not
re-litigated.

**Verified**: full test suite (559 tests) green, including direct,
targeted tests for every fix above — not just re-running what already
existed.

**Still not done**: a live Bedrock re-proof of any of today's instruction
text (the existing live proof, 28627ee2, exercised only the pre-design-
pass wording under the old flat cap of 4) — needs its own go-ahead before
running, same standing rule as every other live spend this session.

### Live proof (Mark's go-ahead: "go ahead, run the live proof") — one real defect found and fixed, 2026-09-05

Two full live rounds, real Bedrock calls, each driven to whatever length
the real selector actually chose (not forced to the cap): cappadocian +
pahc + syr on the same reported question ("who is Jesus, and how did you
understand Him?"), and alx + desert on the same question for the 2-seat
case.

**Mostly excellent, and one real, concerning defect.** The engagement
fix and the two-phase design both held up: real citations throughout, no
self-reference or forward-vantage slips, and the 2-seat round's actual
second-pass turn (Theon/alx) is close to a model instance of what was
asked for — names a genuine alignment ("we meet on the center") AND a
genuine contrast ("we part on whether following him meant... obeying the
one command... or reading and re-reading"), zeroes in rather than
surveying, and settles cleanly with no dangling question. But that same
turn's own generated text opened with a fabricated line before the real
answer: *"The Facilitator: Theon, the desert voice has brought something
in — would you speak to it?"* followed by a "---" separator. Confirmed
this was the model's own `voice_event["text"]`, not a script or printing
artifact, by reading the raw saved JSON directly. The Facilitator is a
separate, code-owned voice (`engine.m4.facilitator_turns`) — a
Representative inventing one is a structural violation, and the likely
trigger — `_context_prefix`'s own "(You are being brought in now...)"
parenthetical — is Mark's own 2026-08-28/29 approved wording, unchanged
by any of today's work. This predates today's design pass; today's live
proof is simply the first time it was actually observed.

Also worth naming honestly, not a defect: the 3-seat round never reached
a second pass at all — the selector judged the exchange genuinely
finished after everyone's first answer (which already carried real
cross-voice contrast) and closed at 3 turns, well short of the 5-turn
"ultimate zone." Consistent with the design as built (soft target only,
the selector's own judgment prevails, never forced) — but it means the
full first-pass/second-pass arc Mark described won't show up in every
round, only in the ones where the selector judges there's still
something worth a second look.

**Fixed**: `_table_engagement_directive` now opens with an explicit
prohibition — "Begin speaking as yourself... never write a line for the
Facilitator, never narrate your own entrance or address as though it
were being staged or announced, and never open with a separator or a
stage direction" — ahead of the risky phrasing, on every pass and every
seat count (the sample that produced the defect was a second-pass turn,
but the triggering phrase fires on any turn with `other_voice_has_spoken`,
first pass included). Fixed in the stronger directive channel rather than
by touching the already-approved `_context_prefix` wording itself. New
test (`test_table_engagement_directive_forbids_a_fabricated_facilitator_line`)
pins the prohibition's presence and position across every pass/finality
combination. Full suite (560 tests) green.

**Re-proven live after the fix, same day.** Identical seatings, identical
question, driven again after the fix landed (40ca5a57) — a direct,
controlled before/after. Report:
`engine/m4/reports/live-table-round-design-fix-2026-09-05.json`.

The fabrication is gone: Theon's exact same turn-type (2-seat, second
pass, position 3 — the precise scenario that produced the fake
Facilitator line the first time) now opens directly with real content -
*"We speak the same confession Papnoute does... Where we part is not in
what we confess, but in how we came to it and what we did with it
after."* No stray lines or separators in either seating this run.

Content quality on the re-proof is close to a model instance of the
whole design: that same turn names a genuine alignment (shared
confession on the Word made flesh) AND a genuine contrast (obedience-in-
a-day vs. lifelong formation), goes deeper with material the first
answer never touched (methexis, metanoia), and settles cleanly with no
dangling question. Chloe's turn in the 3-seat round correctly used the
no-foreknowledge framing on Chilo's homoousios language ("That language
is not ours yet... we know only what we have heard at this Table") -
register and forward-vantage discipline both held.

**One pattern confirmed, not a defect, worth knowing**: the 3-seat round
closed after 3 turns again - two-for-two now on this exact question,
never reaching the "ultimate zone" of 5. The mechanism works well when a
second pass actually triggers (proven both times at 2 seats); on this
question shape, a 3-seat table's selector has judged the exchange
genuinely finished after the first pass alone, both times. Not changed
or investigated further here - a real observed pattern to have on record,
not something either live proof was asked to fix.

**Status: fixed and live-verified**, on the exact scenario that produced
the defect, with a direct before/after comparison.

### Investigating why rounds keep closing after the first pass, 2026-09-05

Mark's question, from a REAL production conversation he pasted directly
(the first live participant traffic since today's deploy, not a test):
"do they answer the question who was jesus" (checking register statement
1 - two of three voices did, in their first sentence; the third,
Papnoute, opened experientially and only gave a direct identity
statement partway through - not touched by anything built today, since
Papnoute was the round's first speaker and got no table_engagement at
all; flagged as a base-register question, not this thread's code). Then,
on noticing the SAME round closed after just the first pass (matching
both live proofs, now three-for-three including real production
traffic): "lets find out why its not reaching the full conversation and
second passes."

**Found a real observability gap before finding the actual cause.**
Queried the four temp SQLite stores from today's two live-proof runs
directly (`store.read_events`) rather than guess: every `round_closed`
event's `reason` field is the fixed ENUM category `"selector_closed"` -
the model's own free-text `Selection.reason` (its actual stated
justification for closing) was being computed, then discarded outright.
No `turn_selected` event is written for a close decision either (only
for a voice pick) - so there was and is no way to read back WHY any
round actually closed, in any of today's runs or in production. Fixed:
`_close_round` gained an optional `selector_reason` param, threaded
through from the one real close path (`selection.close` in
`_advance_open_round`) into the `round_closed` payload - additive only
(`round_closed`'s schema floor is a minimum, not an exhaustive
whitelist), `None` on the `cap`/`floor_unmet_exhausted` paths where no
real selector free-text reasoning exists for the close itself. Test
added, full suite (560 tests) green.

**Not yet answered**: the actual reasoning, since none of today's prior
live data captured it. Getting a real answer needs either a fresh live
round (real, billed spend - not run without asking, standing rule) or
waiting for the next real production round now that the logging is in
place. Working hypothesis, stated as a hypothesis: the SELECTOR's own
system prompt (`turn_selector.SELECTOR_SYSTEM_PROMPT`) instructs closing
"when the participant's message has been genuinely answered and another
voice would be restating rather than adding," and the SAME first-pass
engagement instruction that fixed the original monologue bug
(`_table_engagement_directive`'s non-second-pass branch) already asks
each voice to name real agreement/difference with what came before - so
by the third first-pass turn, some of what a second pass would add may
already have happened, giving the selector real grounds to judge the
exchange "genuinely answered" before the "ultimate zone" target is
reached. The new `round_facts` target-length line is comparatively
weak-positioned against this - stated as background "facts," not tied
directly to the close-condition language the system prompt actually
argues from. Not yet confirmed against real model reasoning - this is a
hypothesis to test against real selector_reason data, not a finding.

### Root cause confirmed, from the selector's own logged reasoning, 2026-09-05

Mark's own words: "do both" - merge and deploy the observability fix
(b18ffb62, merged as PR #102 -> `b2dfbc59`), and run a live check now
for a first real read. Same question and seating as his own real
production conversation ("who was jesus", desert+cappadocian+pahc), plus
a 2-seat comparison (alx+desert). Report:
`engine/m4/reports/live-table-close-reason-2026-09-05.json`.

**The hypothesis is confirmed, and the actual mechanism is cleaner than
guessed.** The 2-seat round DID reach a second pass, and the selector's
own stated reason for closing right after it: *"Theon then demonstrated
how both voices confessed the same Lord despite different doors of
entry... The exchange has reached natural completion."* The second pass
happened, added real synthesis, and that synthesis is specifically what
the selector judged complete. The 3-seat round closed right after the
first pass, and its own words: *"Each Representative has given a
substantive account... Another turn would risk restating rather than
adding. The round has reached natural completion."*

**The actual mechanism**: the floor (3, unconditional, predates all of
today's work) interacts differently with seat count. At 2 seats,
"everyone has spoken once" is reached at turn 2 - but the floor doesn't
allow closing until turn 3, so a turn is MECHANICALLY FORCED beyond
first-pass completion, and that forced turn is often exactly the
valuable second-pass synthesis (as it was here). At 3 seats, "everyone
has spoken once" IS turn 3 - the exact same moment the floor first
allows closing. There is no forced bridge from first pass into second
pass at 3 seats the way there structurally is at 2. It isn't that the
model is more willing to continue at 2 seats specifically - it's that
the pre-existing floor happens to land past first-pass completion at 2
seats and exactly at it at 3 seats. Not a wording weakness in the new
target guidance - a structural fact about how an old, unrelated number
(the floor) interacts with a new one (seat count).

**Put to Mark, not decided here**: the only lever the data supports for
making 3-seat rounds reliably reach a second pass the way 2-seat rounds
do is raising the 3-seat floor to 4 - a real, hard mechanical minimum,
reversing his own "soft target only, max is the one hard rule" decision
from earlier today. The softer alternative (strengthening the guidance
at exactly this decision point, still soft) keeps that constraint but
has weaker odds of changing behavior, going by what the model's own
words show it actually weighing. Awaiting his call.

**Mark's call: "raise the floor to 4."** Given directly, after seeing
both the confirmed mechanism and a fourth real production example
(cappadocian+alx+pahc, "who is Jesus") showing the identical pattern -
strong engagement (Theon and Chloe both explicitly named alignment and
contrast with prior speakers, Chloe correctly using the no-foreknowledge/
temporal-vantage framing on Chilo's and Theon's vocabulary), closing
right after the first pass every time.

`RoundConfig.floor` (a single flat int) became `floor_by_seats` (a tuple
of pairs, same immutability discipline as `cap_by_seats`) + `default_floor`,
with a new `floor_for(num_seats)` method: 3 for two seats (unchanged - it
already forced the bridging turn a 2-seat table needed), 4 for three
seats (new - restores the same mechanical bridge a 2-seat table already
had by construction, where it was previously missing). `close_allowed`
now takes `num_seats`, threaded from the one call site
(`engine.api.table_wiring._advance_open_round`). `__post_init__`'s
1<=floor<=cap<=6 ceiling check now validates every floor/cap pair across
both seat counts, not just a single flat pair. Full suite (561 tests)
green, including one existing 3-seat cap test whose own assertions
about when "close" first becomes legal moved from position 4 to position
5 (as they should - that's the exact behavior just fixed), and a new
dedicated test pinning the floor is genuinely seat-scaled while the
2-seat floor stays untouched.

**Not yet live-verified**: this changes real round dynamics again (a
3-seat round can no longer close before turn 4, matching what a 2-seat
round already couldn't do before turn 3) - needs its own live check
before considering it proven, same discipline as every other change
today. Not run yet.

Merged to main as PR #103 (`81b7a4d1`) once real CI (all 17 check runs,
the Netlify/Cloudflare preview noise aside) came back green.

### Floor-raise confirmed live by real production traffic, 2026-09-05

The next real 3-seat conversation on the site after PR #103 deployed
(cappadocian+alx+pahc, "who is jesus") reached exactly the bridging
second pass the fix targeted: four turns (Theon, Chilo, Chloe, then
Chilo again), the fourth turn opening with explicit agreement ("What
Theon and Chloe have said stands near us... we confessed both") before
pressing a genuine contrast (not a different belief - a different cost:
what it took under a hostile court to keep saying it). This is the
alignment-then-contrast shape from Mark's own design spec, not a
restated monologue, and it is the first live case where a 3-seat round
reached a real second pass since the floor was raised.

Mark asked to check the round's actual close reason to see whether it
closed right there or ran on. Investigated and found a genuine gap: the
production event log lives on Render's own private disk
(`/data/cic_api_events.db`, render.yaml), and no endpoint exposed
`round_closed`'s payload (reason/turns/governance/selector_reason) - the
transcript endpoint only ever returned the display transcript. No way
to answer the question from outside without either DB access (not
available from this session) or a new endpoint.

**Fix**: `engine.api.table_wiring.get_round_close_reasons(store,
session_id)` - re-derives state via `project_fresh` (same pattern as
`wiring.get_transcript`), returns every `round_closed` event's own
payload in round order. Wired up as `GET
/api/session/{session_id}/round-close-reasons`, gated by the exact same
per-session code the transcript endpoint already requires - no new auth
surface. Diagnostic-only: not part of the participant-facing product,
not linked from the frontend. Documented in `engine/api/README.md`
alongside the other endpoints. New test
(`test_round_close_reasons_endpoint_surfaces_selector_reason`,
`engine/api/tests/test_table_api.py`) drives a full round to a selector
close over real HTTP and checks the endpoint returns
`selector_reason`, checks the empty-list case before any round has
closed, and checks the same 401 gating as the transcript endpoint (no
code / wrong code). Full suite green (562 tests).

Still open: the session_id for that specific real conversation isn't
in hand (the browser UI doesn't surface it), so this endpoint answers
the question for the *next* production round Mark can capture a
session_id for, not retroactively for the one already shown.

### Structural fix for the recurring "closes on a full-table synthesis" failure, 2026-09-05

A third real production transcript (cappadocian+alx+pahc, "who is
Jesus") showed the identical shape as the second: four turns, the
fourth (Chilo's return) explicitly gathering Theon's AND Chloe's points
into one declared consensus - "The three of us are saying one thing,
from different rooms in the same house" - before adding its own weight.
Read on its own it's good writing; read as a pattern with the prior
example, it's the same move twice: a return turn resolving the whole
Table into agreement right at the floor.

Mark's ruling: "i dont want the voices closing the conversation as it
can continue... no smoothing, no coming together with a nice
conclusion, i want 5-6 interactions not 4." First response: raise the
3-seat floor again, 4->5 (RoundConfig.floor_by_seats), and add another
forbidding sentence to the second-pass directive text. Both changes
were built, tests updated, suite green - and then, before committing
anything, Mark stopped it: "i dont want fix on fix, this should be a
base program than generates this, not after fixes." Right call - both
changes were real, but neither touched WHY a return turn keeps reading
this way regardless of which turn number it lands on, and raising the
floor a second time in one day would only have moved the same collision
again. Reverted, unstaged, before either change was committed.

**The actual mechanism**: at a 3-seat table, positions 1-3 are always
everyone's first pass (nothing to return to before then). Whichever
position is the FIRST return is therefore always the first moment one
voice is looking at all three prior first-pass answers at once, with
nothing scoping it to one of them. The directive already said "zero in
on the one point... you do not have to touch everything" - a prose
request asking the model not to do the very thing all its available
material invites. Words lost to that structural pull both times it was
tried, at floor 4 and (untested) at floor 5 - moving the number moves
where the collision happens, not whether it happens.

**The structural fix, not another patch**: `engine.m4.turn_selector.
Selection` gained a field, `engages` - which ONE prior speaker a return
pick is meant to respond to, the turn selector's own job now (matching
Mark's own point 10, "it can zero in on a specific alignment or
disagreement... not everyone has to respond to both the others" - this
just makes that structural instead of aspirational). `_selector_tool`'s
schema carries an `engages` enum (the round's own speakers so far) only
once someone has spoken; `SELECTOR_SYSTEM_PROMPT` explains when to set
it. `_resolve_engages` (new, `engine/m4/turn_selector.py`) guarantees a
return is NEVER left unscoped, on every path: the model's own real
choice when it names a distinct prior speaker; deterministically the
most recent OTHER speaker in the round when the field is omitted,
names itself, or names a stranger; and the same deterministic
resolution on a forced move or the selector-unavailable fallback, which
never ask a model at all. The no-immediate-self-repeat rule
(`eligible_worlds`) guarantees `round_speakers[-1]` always differs from
whatever was chosen, so the deterministic fallback is always valid.

`engine.api.table_wiring._table_engagement_directive` gained
`engage_name` (the resolved target's own display name, looked up from
`labels` at the one call site) and its second-pass `focus` text was
rewritten around it: "This turn responds specifically to what {name}
said" replaces "where what the other voices said meets or parts" -
naming ONE voice is now a structural fact handed to the model, not a
plea not to survey everyone. Added alongside: an explicit "this
exchange is not concluding here" line, since the smoothing complaint
was never only about how many voices got named - a turn that ties even
ONE relationship into a tidy bow with a closing cadence still reads as
an ending.

RoundConfig's floor/cap were deliberately left untouched (still 4/6 for
three seats, from the prior merge) - tuning that number again before
seeing what a properly-scoped mechanism produces live would be the same
mistake with different numbers. Full suite green (571 tests: 9 new -
8 in `engine/m4/tests/test_turn_selector.py` covering `_resolve_engages`
and every path through `select_speaker` that calls it, 1 in
`engine/api/tests/test_table_schema.py` pinning the directive's new
scoped framing and its defensive fallback when no name is given).

Committed (`ee1a72c9`) and pushed to the designated branch (stop hook,
not yet merged to main) once the suite was green.

### Independent review (Opus, cold-read) - one real gap found and fixed, 2026-09-05

Findings, ranked, each verified against the actual code before acting
(never trusted at face value):

**HIGH, confirmed and fixed - the mechanism didn't actually enforce
scoping.** Naming one voice in the directive text is not structural
scoping if the turn's own context still hands it every OTHER voice's
full answer regardless - and it did: `table_history_for`'s `pending`
bucket has always carried everything said since a voice's last turn,
unfiltered, and `_context_prefix` renders it whole. A return turn could
still see (and use) material from a voice it wasn't asked to engage -
one sentence in the directive now named a target; nothing removed the
rest. This is precisely the "ask nicely, more specifically" pattern
Mark had just rejected, and the review said so plainly rather than
calling the diff done.

Fix: `_scoped_pending(pending, keep_labels)` (new,
`engine/api/table_wiring.py`) - keeps the participant's and Facilitator's
own lines always, plus the ONE engaged voice's; drops every other seated
voice's lines from THIS turn's context only. `table_history_for`'s own
session-memory reconstruction (`history`) is untouched - nothing is
forgotten, only left out of what this one turn can see. Verified with a
real end-to-end test
(`test_second_pass_turn_only_sees_its_engaged_voice_not_every_prior_answer`,
`test_table_api.py`) that drives a real 3-seat round to its first return
and inspects the actual rendered messages sent to the model: the
non-engaged voice's own words are genuinely absent, not merely
un-referenced in an instruction.

**MEDIUM, confirmed and fixed - `engages` was computed then discarded.**
`Selection.engages` never reached the `turn_selected` event - the exact
"computed once, then thrown away" gap `round_closed.selector_reason` was
built the same day to close for round closes, reopened for turn
selections. Fixed: `selected_payload["engages"]` added when not None,
same additive discipline (`events.REQUIRED_KEYS` is a floor).

**MEDIUM, confirmed and fixed - a real contradiction on one untested
combination.** `own_world_is_subject=True` + `is_second_pass=True`:
`stance` tells the voice to "confirm or correct what has been said of
your world" while `focus` said "never a correction of theirs" - both
cannot be true of the same turn, and no test exercised this exact
combination (a real coverage gap the review named directly). Fixed:
`focus` now branches on `own_world_is_subject` too - the subject branch
names which prior statement is in view and leaves the confirm-or-correct
instruction to `stance` alone, said once, never contradicted. New test:
`test_table_engagement_directive_subject_second_pass_names_its_target_without_contradiction`.

**LOW, confirmed and fixed - a wrong comment.** `_selector_tool`'s
`engages` enum comment claimed "seating-stable order"; it's actually
first-spoken order (`dict.fromkeys` on `round_speakers`, not
`world_keys`). Fixed the comment to describe reality.

**Walk-by, fixed while in the file - two pre-existing vacuous test
assertions.** `test_table_schema.py` and `test_table_api.py` each
checked a substring with a semicolon the code has never produced - an
`assert X not in Y` that was always true regardless of correctness,
predating today's work. Replaced with the real, distinguishing phrase
("drawn back in every time") that a final turn genuinely never contains.

**LOW, latent, left alone.** `_resolve_engages`'s "a return is never
left unscoped" guarantee depends on a caller invariant
(`last_speaker == round_speakers[-1]`) the function itself doesn't
enforce - true at the one real call site (traced and confirmed), and
one existing unit test happens to pass an inconsistent pair harmlessly.
Not fixed: no real bug, and hardening a function against a caller
discipline no real caller violates would be exactly the kind of
unrequested robustness this project's own build ethic argues against.

Also confirmed by the review, not a defect: 2-seat tables get the
mechanism too (harmless - `engages` always resolves to the only other
voice, pure naming with no functional change) and direct-address routing
never collides with it (guarded by `round_turns == 0`, which is
equivalent to `is_second_pass=False` there by construction).

Full suite green after fixes: 574 tests (3 new beyond the pre-review
571 - the contradiction test, the `_scoped_pending` unit test, and the
end-to-end context-scoping proof).

### Live proof (Mark's go-ahead: "go ahead, run the live proof") - the scoping fix confirmed, the length question isolated, 2026-09-05

Same seating and phrasing as the two most recent real production
transcripts (cappadocian+alx+pahc = Chilo/Theon/Chloe, "who is Jesus")
that both closed at turn 4 on a full-table synthesis. Floor (4) and cap
(6) deliberately untouched - the question was whether the properly-
scoped mechanism changes anything on its own, not whether a bigger
minimum forces it to. Report:
`engine/m4/reports/live-table-engagement-scoping-proof-2026-09-05.json`.

**The scoping fix is real, not cosmetic.** Position 4 (Chilo's return)
was logged with `engages: pahc` (Chloe) - a genuine selector choice, one
voice, not the whole table. Chilo's actual turn: "We would say yes to
every word Chloe has spoken... How calling Jesus God fits with calling
the Father God: that became our whole life's argument... So what Chloe
names as unworked-out, we worked out" - engaging Chloe's own named
unresolved point specifically, extending it with real Cappadocian
content (homoousios, hypostasis, the doxology story), with NO mention of
Theon or Alexandria anywhere in the turn. No declared consensus across
all three voices, no "different rooms in the same house" move - this is
the alignment-then-depth pattern the design always wanted, now actually
happening on a real call.

**The round still closed at turn 4.** The selector's own reason: "The
participant's initial question... has been fully answered by all three
voices... Another turn would restate rather than add. The exchange is
complete and genuine." Scoping fixed WHAT a return turn can say and see
- it did not touch WHEN the selector decides enough is enough, and that
judgment closed at the floor again, same as every prior run at every
floor value tried (3, 4). These are two independent mechanisms: content
quality and round length were never one root cause, just two symptoms
that happened to co-occur in the transcripts that surfaced this whole
investigation.

**What this settles and what it doesn't**: the "no smoothing, no false
conclusion" half of Mark's complaint is now proven, not just tested -
real evidence, not a hoped-for prose effect. The "5-6 interactions, not
4" half is untouched by this fix and needs its own lever - most likely
the floor itself, now on real evidence rather than a guess (raising it
again was properly held off, per Mark's own "no fix on fix" ruling,
until there was live data showing whether the scoping fix alone would
change round length; it didn't). Put to Mark, not decided here.

**Mark's call: "raise the floor to 5."** Given directly, on the isolated
evidence above - this time not a guess reacting to one bad transcript,
but a deliberate decision after the content-quality problem was already
fixed and proven separately. `RoundConfig.floor_by_seats`'s 3-seat entry
moves 4->5, his own original "5 being the ultimate zone" target from
the first design-enhancement ruling. The 2-seat floor (3) stays
untouched, as before - never observed closing early relative to its own
cap. Close is now legal only from the decision producing position 6
(the same decision the cap forces regardless), so 5 or 6 is the only
possible close point for a 3-seat round - matching "5-6 interactions"
exactly. Tests updated (`test_round_config_defaults_and_bounds`,
`test_round_config_seat_scaled_floor`,
`test_round_cap_closes_at_six_for_three_seats`); full suite green (574
tests, same count - no new tests needed, the seat-scaled floor
mechanism itself was already proven generically in the prior pass).

Not yet live-verified at the new value - the just-run proof was at
floor 4. Committed (`8df44964`) and pushed.

### Live production bug: Table launch silently fell back to a stale interview, 2026-09-05

Mark: "the live site is not working now, even after i select the three
voices and say launch table it only goes to the clhoe tile." Confirmed
first that nothing from today's round-design branch is deployed yet
(`main` at `b2dec0fa`, unrelated to this) - a pre-existing bug, already
live, from an earlier merge (`436128f1`, 2026-08-30).

**Root cause** (`cic-poc/frontend/src/App.tsx`'s mount effect): on load,
the app always tries to resume whatever session is left in this tab's
`sessionStorage` BEFORE ever parsing the page's own `?worlds=&mode=`
deep link - and only parses the deep link if resume comes back empty.
An interview session (e.g. opening Chloe's tile from the homepage) that
was never formally closed stays both in storage and open server-side
indefinitely. Navigating from there to the Table page and convening a
fresh 3-voice Table still built a correct `?worlds=a,b,c&mode=table`
URL - but the leftover interview resumed successfully first, every
time, and the fresh Table request was never even parsed.

**Fix**: the mount effect now checks whether the incoming URL
explicitly names a mode that conflicts with what's stored (e.g. URL
says `mode=table`, storage says `mode=interview`) - a fresh, different
request always wins over a stale leftover session. A bare reload of an
already-open room (no explicit conflicting params) still resumes
exactly as before - only the conflicting case changes. `npm run build`
(tsc + vite) clean; no frontend test suite or working eslint config
exists to run beyond that (pre-existing gap, not touched here).

### PR #106 merged live; first real production round on the new mechanism, 2026-09-05

Merged (`6fa405eb`) after Mark's "lets make the 5-6 version live so we
can test it." The next real 3-seat conversation (cappadocian+alx+pahc,
"who is Jesus") ran to 5 real turns with no forced close in sight:
Chilo's return (position 4) engaged only Chloe's specific point (the
ousia/hypostasis precision), zero mention of Theon; Chloe's own first
pass named a genuine, unsmoothed contrast ("that reaching belongs to
their own generations, not ours... The rest was still being worked
out"); Theon's return (position 5) didn't re-engage a specific prior
claim at all - it explicitly named that it wasn't answering again and
added real, previously-uncovered depth (Origen's reading practice, the
teacher-student bond) instead. First live case where both the scoping
fix and the floor-raise are confirmed working together, unprompted.

### Selector presentation order randomized, 2026-09-05

Mark, after seeing that transcript: "can it go to six sometimes[?]" -
yes, structurally: floor 5 / cap 6 for three seats already means both
are legal outcomes: whether a given round reaches 6 depends on the
selector's own judgment each time, not a further code change. Not yet
independently confirmed the selector actually reaches 6 with any
regularity - flagged, not yet measured.

"...and it alwasy answers in the same order can we simply randomize
the order with everyone still participating" - real, and root-caused:
`_advance_open_round` built the turn selector's seated-voices listing
and its `next` enum by iterating `state.world_keys` in that session's
own FIXED, canonical order (set once at session creation) - identical
on every call, every round, every session with the same seating. For a
genuinely open question ("who is Jesus") the selector has no other
signal to break a tie on, so a well-documented LLM bias (favoring
whichever option is listed first) had nothing to compete with the same
listing order every time - not fabricated judgment, just an artifact
with nothing to interrupt it.

Fix: `engine/api/table_wiring.py`'s `_advance_open_round` now builds a
freshly-shuffled COPY of `state.world_keys` (`random.shuffle`) for the
selector's own seated-voices listing and its `next`/`engages` enums,
re-rolled on every selector call - never the canonical `state.world_keys`
itself, which every other reader (`worlds`, labels, direct-address
detection, the actual world load) still uses untouched. "Most directly
positioned" (the selector's own first-listed criterion) still wins when
a question genuinely calls for one voice; shuffling only removes the
artifact where nothing else does.

**Found by the fix itself, not guessed**: `engine.m4.turn_selector.
fallback_world`'s own docstring promised "Deterministic - same inputs,
same choice," but its tie-break among never-spoken voices was keyed to
`eligible`'s own incoming list position - genuinely deterministic only
because every caller had always passed a stable, seating-order list.
The moment `_advance_open_round` started reshuffling that order, the
guarantee broke silently: `test_selector_fallback_degrades_not_fails`
started failing intermittently (real, unmocked randomness now live in
that code path - not a mock, so re-running the test itself, 15x in a
row, was the actual verification). Fixed at the root: the tie-break is
now alphabetical on the world_key string itself
(`(last_spoken_index(k), k)`), which is genuinely order-independent -
`fallback_world`'s own contract no longer secretly depends on what
order a caller happens to pass, which it never should have.

New test (`test_selector_presentation_order_is_shuffled_not_the_session_
seating`, `test_table_api.py`) monkeypatches `random.shuffle` to a
deterministic reversal and confirms the selector's own enum sees the
reversed order while the session's canonical `world_keys` (read back
from the transcript endpoint) stays untouched. Full suite green (575
tests), re-run 4 times in full and the fixed fallback test 15x on its
own to confirm the flake is genuinely gone, not just not-yet-observed.

### Two pre-merge review findings, 2026-09-05 - one false alarm, one real

Mark relaying two findings before merging the round-design/randomization
work.

**1. "Leaked test prompt artifact" in a citation label - false alarm,
verified against the actual source.** A citation reference block in
Chilo's second turn showed the label "No - and we would push back hard
on the word 'voted.' The council did not invent what we…" and was flagged
as looking like a leaked adversarial test-probe fragment, revealing an
"ingestion/tagging seam." Checked the real file:
`records/cappadocian/doctrinal_witness/cappadocian.dw.confession-not-a-
vote.md` - a genuine, deliberately-authored `doctrinal_witness` record,
written in Chilo's own voice, whose own `retrieval.retrieve_when` field
says exactly when it's meant to surface ("participant asks whether a
council basically voted Jesus into being God"). The citation UI shows a
truncated preview of the cited record's own text as its label; this
record's text is phrased as a direct rebuttal because that's the
deliberate authoring style for records built to preempt a hard
objection. Not a bug, nothing to fix. (Walk-by, unrelated: the record's
`status: draft` frontmatter is a normal three-stage authoring field -
confirmed the evidence/retrieval pipeline doesn't gate on it at all, so
draft-status records are already fully live and citable - worth knowing,
not itself a defect.)

**2. Representational fairness on return picks - real, and fixed.**
Across every real transcript reviewed that day with the same 3-seat
trio, the two traditions carrying overlapping technical vocabulary
(Cappadocian and Alexandrian both argue theosis in their own terms) kept
getting the return/final-word picks; the thinner-record, earlier-period
voice (the house-churches) was heard once, in its first pass, and never
brought back - "the 4th-century intellectual heavyweights got the final
word over the 2nd-century martyr church." Small, non-randomized sample
(same worlds, same broad question, informal repeats), but a real,
consistent pattern worth naming directly rather than waiting on a
designed study.

Hypothesis, not proven: not a hard-coded preference, but an emergent
one - two voices sharing the same technical vocabulary (theosis,
argued in both worlds' own real records) makes an obvious "continue
this thread" signal for the selector to notice; a voice whose real
contribution is lived practice, embodiment, or its own honestly
admitted uncertainty doesn't announce itself in matching language, even
though it is just as real a thread.

Fix: `SELECTOR_SYSTEM_PROMPT` (`engine/m4/turn_selector.py`) gained a
new bullet naming this exact risk directly and instructing the selector
to notice if the same voices keep getting return picks and ask whether
that's the moment calling for it or just the easier thread to see -
deliberately NOT a hard quota or forced rotation, preserving Mark's own
explicit "random or opportunistic selection is fine." New test
(`test_selector_prompt_warns_against_favoring_richer_traditions_on_return`)
pins the new guidance text is present. Full suite green (576 tests).

Not yet live-verified whether this measurably changes which voice gets
the return pick - a prompt-level behavioral change, harder to verify
with certainty than a pure code-logic one. Live proof would need
Mark's go-ahead (real spend) before considering it more than a
reasoned, tested guess.

### Live proof (Mark's go-ahead: "go ahead and run the live proof") - a real reversal, 2026-09-05

Same trio and question every real transcript today used
(cappadocian+alx+pahc, "who is Jesus"), but 4 INDEPENDENT full rounds
this time (not one) - a single run says little about whether a
prompt-level nudge actually moved anything. Report:
`engine/m4/reports/live-table-return-pick-fairness-proof-2026-09-05.json`.

**Before this fix**: pahc (Chloe, the house-churches) got 0 of every
return pick observed across every real transcript reviewed today -
heard once, in its first pass, never brought back.

**After**: across the 4 fresh runs, pahc got 4 of 8 total return picks
(50%) - and was brought back in EVERY one of the 4 runs, closing the
round itself in 3 of the 4. cappadocian got 3/8 (38%), alx 1/8 (12%).
Not noise: the selector's own stated reasoning in every single one of
Chloe's return picks explicitly names the exact thing the new prompt
guidance asks it to weigh - "her honest acknowledgment... may invite
the participant to recognize what they're actually hearing" (run 1);
"this honors the lived, worshipful witness she represents" (run 2);
"speak to what that transformation looks like in the actual gathered
household" (run 3); "speak to how her world held this mystery in
practice, after hearing how the more systematized traditions kept
reaching back to her testimony as their own ground" (run 4). The
engagement-scoping fix held up cleanly across all 4 runs too (every
return logged a single named `engages` target, never a survey), and
one round's own close reason is worth quoting for the anti-smoothing
fix too: "naming the reach and tensions within their own tradition
without smoothing them over, and speaking plainly about what remains
unfinished" (run 4) - both fixes visibly operating together, unprompted.

**Flagged, not resolved**: n=4 is still small, and Chloe closing 3 of 4
rounds is itself a real pattern worth watching rather than declaring
solved - this could be a well-calibrated correction landing where it
should, or an overcorrection in the opposite direction; only more real
usage will tell. Also consistent with the established pattern: all 4
runs closed at exactly 5 turns, none reached 6 - unrelated to this
fix, and unchanged from before it.

Merged to main as PR #107 (`1be29694`), deployed and confirmed live.

### Post-merge production check: same first-pass order, ruled a fluke, 2026-09-05

A fresh real production transcript (cappadocian+alx+pahc, "who is
Jesus") opened Chilo, Theon, Chloe again - the exact pre-fix order -
with Chloe closing instead of Theon. Mark: "it is still the same order
for the first 3 entries... maybe thats just coincidence."

Checked against real data already in hand rather than reasoning in the
abstract: the 4-run fairness proof (same section above) had already
logged every opening order from that same battery -
Theon/Chloe/Chilo, Chilo/Chloe/Theon, Theon/Chloe/Chilo,
Chloe/Chilo/Theon - none matching Chilo/Theon/Chloe. This transcript
landing on that one specific ordering is a 5th roll among 6 possible
permutations; unsurprising by chance (a specific permutation recurring
at least once within 5 draws is >60% likely if genuinely uniform), not
evidence the shuffle silently stopped working.

Named, not chased further: the 4-run proof's own selector_reasons show
3 of 4 opening picks justified as "the systematic/catechetical voice
is the natural first answer to a foundational question" - the same
SHAPE of reasoning the return-pick fairness fix just named and
corrected, potentially present for OPENING picks too and independent
of list-order (randomizing presentation order doesn't touch a
judgment-level preference for "which voice is the natural opener").
Flagged as a real hypothesis, not a confirmed finding - n=5 total
observations is too thin to act on.

**Mark's call**: "let's push the fix we were on and assume the order
was fluke, we will let the pilot watch it and if there is a continuing
issue we will come back to this." Standing down on a further live
battery for now (real spend, not authorized) - the fix already
merged and deployed above; real pilot usage is the next check, not a
synthetic one. Revisit only if a real, continuing pattern shows up in
production use, the same discipline that surfaced and fixed the
return-pick bias in the first place.

### Table-mode cost estimate from real usage data, 2026-09-05

Mark: "can you do a cost estimate on the multi-voice conversation
now" - i.e. reflecting today's round-length changes (floor/cap raised
to 5/6 turns per round, per the seat-scaled redesign earlier this
session), directly relevant to `TABLE_SESSION_ROUND_CAP`'s own flagged
stale cost basis (`engine/m4/round.py`).

No new live call was made for this - spec principle 13 forbids a
guessed $/token figure, but it doesn't require new spend when real,
already-collected usage data answers the question. The 4 return-pick
fairness-proof runs from earlier tonight (same section above) are each
one full real Table round under the CURRENT round config (3 seats,
alx+pahc+cappadocian, all 4 closing at 5 voice turns) with their
`usage.db` still on disk - read directly via `engine.m8.log_store` and
priced with `engine.m8.live_cost_run`'s own already-committed price
table (Anthropic's published rate card, fetched 2026-08-25, cited by
name - not a reconciled AWS invoice; same discipline `cost.py` itself
documents). Priced by each record's own real `model_id` rather than
that script's `call_kind`-based helper, which predates `turn_selector`
existing as a call kind and would have mispriced it as Sonnet when the
real records show it running on Haiku.

The 4 runs split cleanly into one cold-cache round and three warm
ones - useful rather than incidental, since it's exactly the pattern a
real session produces round-to-round within Bedrock's 5-minute cache
TTL:

- **Round 1 (cold, cache write)**: 24,241 input / 3,377 output /
  59,859 cache-write / 45,235 cache-read tokens -> **$0.311**
- **Rounds 2-4 (warm, cache read only, avg of the 3 real runs)**:
  ~22,976 input / ~3,090 output / 0 cache-write / ~100,755 cache-read
  tokens -> **~$0.097** each

Extrapolating to a full `TABLE_SESSION_ROUND_CAP=5`-round session (1
measured cold round + 4 measured-average warm rounds - a real, if
approximate, stand-in for one continuous session, not one actually
run start to finish): **~116k input / ~15.7k output / ~59.9k
cache-write / ~448k cache-read tokens, ~$0.70/session**, ~$0.14/round
average, ~$0.028 per voice turn (25 voice turns total at 5/round).

For scale, the same price table priced the interview format's own
live-cost run (`engine/m8/reports/live-cost-report.json`) at
~$0.041/turn, ~$0.075-0.09/session (2 turns) - a Table session running
several times an interview session's cost is expected (3 voices'
system prompts each round, not one), not itself a red flag.

This also directly checks the round-cap comment's own estimate: it
guessed today's rounds run "roughly 1.3-2x the per-round output tokens"
the original 5-round sizing assumed (~1.8k output tokens/round at 3
turns). Real measured output here is ~3.1-3.4k tokens/round at 5
turns - about **1.7-1.9x**, landing inside the guessed range and
confirming the comment's flag was pointed the right direction, without
yet saying whether 5 rounds is still the right number - that's a
product/budget call on top of the token math, not something this
measurement alone decides.

**Not done here, flagged for if Mark wants it**: this used 4
independent single-round sessions as a cold/warm proxy, not one
continuous 5-round session measured end to end - the more rigorous
version of `TABLE_SESSION_ROUND_CAP`'s own re-measurement still needs
that (real spend, needs Mark's go-ahead). Also not attempted: a
$/participant-hour figure - `cost.py`'s `TURNS_PER_HOUR_CONVENTION=12`
was defined for the interview format's single-voice turn pace, and
applying it to a Table round (which bundles multiple voice turns) has
no established convention yet; asserting one here would be exactly
the kind of invented figure principle 13 exists to prevent.

### Round cap resized 5 -> 3, restoring the original budget by ratio, 2026-09-05

Mark, on seeing the estimate above: "i think 3 rounds makes sence,
that should be about the same as 5 rounds of 3 answers" - catching
that 5 rounds x the now-typical ~5-turn floor and 3 rounds x the same
~5-turn floor both land on 5x3 = 3x5 = 15 voice turns, the same
implicit budget the original 5-round figure was sized on before the
seat-scaled floor/cap redesign lengthened every round.

Checked against the real numbers already in hand rather than taken on
faith: the original basis was ~1.8k output tokens/round x 5 rounds =~
9k output tokens. Tonight's real measured output is ~3.1-3.4k
tokens/round (5 turns) x 3 rounds =~ 9.6k - a close match, confirming
3 is the right number to restore the original budget rather than
merely a plausible-sounding guess. Priced with the same real usage
data and published rate card as the estimate above: a 3-round session
now runs ~$0.51 (1 measured cold round + 2 measured-average warm
rounds), down from ~$0.70 for the un-resized 5-round figure.

Changed `TABLE_SESSION_ROUND_CAP` from 5 to 3 in `engine/m4/round.py`,
with the reasoning above written into the constant's own comment.
Full engine test suite still green (572 passed) - every test touching
the cap reads the constant symbolically, not a hardcoded 5. Flagged,
not fixed: `engine/m4/live_table_battery.py`'s six-probe live-battery
script was designed assuming a 5-round cap (probes 1-5 spend the
session, probe 6 proves the cap close); probes L4 and L5 would now run
past the new cap. Noted in that script's own docstring rather than
silently left wrong or reshaped on a guess - reshaping the probe order
is a design call belonging to whoever next authorizes a real, billed
run of that battery, not implied by the cap number alone changing.

### Admin pilot-summary endpoint built, 2026-09-05

Mark: "let's check the pilot for any round-cap issues" - asked right
after the cap resize above merged. Answered honestly rather than
guessed at: this sandbox has no Render dashboard/API access, no
production database credentials, and the two existing per-session
endpoints (`/transcript`, `/round-close-reasons`) are gated by each
session's own participant auth code, not something an operator holds
for a session they didn't open. There was no way to check the pilot at
all from outside the service - not for me, not really for Mark either
without going into the Render disk directly.

Mark's follow-up, "how many pilot id/transcripts have been generated
not from this computer," landed on the same gap from a different
angle - no admin/list endpoint exists to even count sessions, let alone
inspect one. Mark: "build the admin endpoint."

Built `GET /api/admin/pilot-summary` (`engine/api/wiring.get_pilot_summary`
+ `engine/api/app.py`), gated by a new `CIC_API_ADMIN_TOKEN` (Bearer,
`sync: false` in render.yaml - Mark sets a real random value in the
Render dashboard, same pattern as the AWS keys; unset means the route
404s outright, not merely unauthorized, so an unconfigured or
wrong-token request is indistinguishable from a route that doesn't
exist). Reuses `engine.m7.session_reader.read_session` (the M7 audit's
own reader) rather than re-deriving the event fold a second way, over
every session `Store.list_session_ids` returns (the same M7-sweep entry
point, `since`-filterable).

Returns counts only, never participant content: total sessions, by
mode (interview/table), open vs. closed, closed sessions by reason
(`participant`/`idle`/`cap`), and - the round-cap check this was
actually for - for table sessions that closed via the session round
cap, a histogram of which round count the cap fired at. That last one
needed its own real fix before it was honest: the session-cap closure
always appends its own zero-turn `round_closed` (+`turn_committed`) on
top of whatever real rounds preceded it (`table_wiring.py`'s
`session_capped` branch), so the raw `round_closed` count is always one
higher than `TABLE_SESSION_ROUND_CAP` actually compares against -
caught by a test expecting `{"1": 1}` and getting `{"2": 1}` before the
fix (subtracting 1 for the cap's own closing round).

Tests: `engine/api/tests/test_admin.py` - unconfigured token 404s,
wrong/missing token 404s, and a real table session driven to cap
closure (`TABLE_SESSION_ROUND_CAP` patched to 1, matching the existing
`test_session_cap_at_table_unit` pattern) alongside one left open,
asserting the exact counts and the corrected round histogram. Full
suite green (575 passed) after this and the round-cap resize above.

Not yet done: Mark still needs to set `CIC_API_ADMIN_TOKEN` in the
Render dashboard before this is callable in production - the code
change alone doesn't activate it.

### Pilot-summary endpoint confirmed live, 2026-09-06: every session shows open

Mark set `CIC_API_ADMIN_TOKEN` in the Render dashboard and confirmed
the endpoint works end to end against real production data (a real
troubleshooting session - the token he'd saved in Render and the one
he was testing with kept drifting apart across several attempts;
resolved by comparing exact lengths and values on both sides directly
rather than assuming either was right).

First real read of `/api/admin/pilot-summary`:
```
total_sessions            : 48
by_mode                   : @{interview=36; table=12}
open_sessions             : 48
closed_by_reason          :
table_round_counts_on_cap :
earliest_session_at       : 2026-08-28T21:16:11.650756+00:00
latest_session_at         : 2026-09-05T22:34:49.796238+00:00
```

Answers the original questions: 48 real pilot sessions exist (36
interview, 12 table), Aug 28 - Sep 5. `table_round_counts_on_cap`
being empty means no table session has hit the session round cap yet
at all, under either the old cap (5) or the new one (3) - there is
simply no data yet to confirm or deny the round-cap question that
started all of this; not evidence either way.

**A real, separate finding surfaced by this, not a bug in the
endpoint**: every one of the 48 sessions shows open, zero closed by
any reason. Checked why rather than assumed: `engine/m4/events.py`'s
own schema declares three `session_closed` reasons -
`participant`/`idle`/`cap` - but a repo-wide grep shows only `cap` is
ever actually written by any code path (`table_wiring.py`'s session
round-cap close, `wiring.py`'s interview turn-cap close). Nothing
closes a session when a participant simply stops responding or closes
the tab, and nothing closes one for going idle either, despite the
schema declaring that reason exists - a week-old abandoned session
from Aug 28 shows exactly as "open" as one from an hour ago. Session
lifecycle only ever ends by hitting the cap; every other real ending
is invisible to this (and any other) summary.

**Mark's call**: "leave it flagged for now" - not acted on. No idle-
close writer built; `open_sessions` in this endpoint's output should
be read as "never hit a cap," not "currently active," until this gap
is closed.

### Idle-close writer built, 2026-09-06

Mark reversed the "leave it flagged" call: "build the idle-close
writer." Before building, one real design question with participant-
facing stakes, asked rather than assumed: `session_closed` is
currently a HARD close everywhere it's checked (the turn/round cap's
own 409-on-any-further-message) - reusing it as-is for "idle" would
mean a participant returning after the idle threshold gets refused,
directly contradicting the spec's own resumption promise ("holds the
session code... granting resumption... without an account"). Mark's
answer: idle-closing should be reporting-only (participants always
resumable), 7 days of no activity.

Built accordingly, not by reusing the cap's semantics with a flag
bolted on, but by making "idle" itself the one reversible close
reason:
- `engine/m4/idle_close.py` (new) - `close_idle_sessions(store, now=,
  idle_after=)` sweeps every session via `Store.list_session_ids`,
  skips anything already closed (any reason - a cap/participant close
  is never second-guessed), and appends `session_closed`/`reason:
  "idle"` to whatever's left whose last event predates the cutoff.
  `start_background_scheduler` runs it once daily as its own
  background thread inside the cic-engine process - deliberately NOT
  folded into `engine/m7/scheduler.py`'s existing daily thread, since
  M7's own audit is read-only over the event log by explicit design
  ("a scheduled run can never corrupt or affect a live conversation")
  and this module's whole job is to write.
- `engine/m4/projection.py`'s fold: an idle close now reopens the
  moment any real event follows it (a participant resuming), while a
  cap/participant close stays permanent - the one place "reversible"
  actually gets implemented, since everything else (the API gate, the
  admin summary) reads this same projected state.
- `engine/api/wiring.py` and `engine/api/table_wiring.py` (both
  message-handling gates, 3 call sites total): now check
  `close_reason != "idle"` before refusing a message, not just
  `closed` - the fold's reopen rule only takes effect on the NEXT
  read, so the very message that resumes an idle session still needs
  its own explicit pass here.
- `engine/m7/session_reader.py`: has its OWN independent event fold
  (the admin pilot-summary endpoint's reader) - caught before shipping
  that it needed the identical reopen rule as projection.py's, or the
  two readers would disagree about a resumed session (transcript:
  open; admin summary: still "closed, idle").

Tests: `engine/m4/tests/test_idle_close.py` (the sweep itself - closes
what's stale, leaves what's recent, never re-touches an already-closed
session, idempotent on repeat sweeps), `engine/m4/tests/
test_projection.py` and `engine/m7/tests/test_session_reader.py`
(both folds: idle reopens on real activity, cap never does),
`engine/api/tests/test_wiring.py` (a resumed idle session gets a real
answer, not a 409 - the existing cap-close 409 test stays passing
unchanged), `engine/api/tests/test_admin.py` (the summary itself
reads a resumed idle session as open). Full suite green (587 passed).

Not yet measured: the sweep has never run against the 48 real pilot
sessions - the oldest (2026-08-28) is past the 7-day threshold as of
today and should get picked up the first time this deploys and the
daily thread fires.

## 2026-10-14 — Loci still show machine apparatus to participants after `display_locus`

**Found by** the Source Library design thread's read-only survey of `records/`, while
designing how citations will link to passages (`Build/Ministry/Features/Source-Library/`).
**Not fixed here**; logged so each world's own thread can resolve its share, per the
standing rule that a known gap never lives only in a conversation.

**The defect.** `engine.prose.display_locus` strips a locus's machine apparatus before a
participant sees it: a vendored file name, a `cic/texts/` path, "file line N", a CCEL
volume tag, a `Doc_0N` reference. It only strips a parenthetical that carries one, or a
trailing ", file lines ..." clause. 160 citation entries across 114 records in nine
worlds carry apparatus outside those two shapes (after a semicolon, unparenthesised,
"lines 2830-2832" with no "file", a bare div id), so it reaches the card.

**Method.** For every `sources[]` entry in every record under `records/`, apply
`display_locus` to its `locus` and test the result against the engine's own
`_LOCUS_APPARATUS` pattern plus a bare `div <roman>` id. Reproducible with no model call.

**Per world** (entries, records): lpc 91/52, rzg 31/27, gallic 13/12, witt 7/6, desert
6/6, alx 5/5, cappadocian 4/3, pahc 2/2, syr 1/1. The records:

- **lpc** (91 entries, 52 records): `lpc.ambient.church-administrative-objects`, `lpc.force.augustine-engagement-cyprian-conciliar-acts`, `lpc.force.confessors-claim-to-grant-peace`, `lpc.force.congregational-acclamation-overriding-preference`, `lpc.force.corpus-outliving-the-world`, `lpc.force.decian-persecution-libelli-system`, `lpc.force.donatist-schism`, `lpc.force.manichaeism-and-pelagian-anthropology`, `lpc.force.organized-carthaginian-church`, `lpc.force.plague-of-cyprian`, `lpc.force.recurring-contest-failed-member`, `lpc.force.transmission-institutionally-dominant-side`, `lpc.force.valerianic-persecution`, `lpc.force.vandal-invasion-siege-of-hippo`, `lpc.gravity.collegial-communion-preserved`, `lpc.gravity.conciliar-authority-theory`, `lpc.gravity.confessor-authority-vs-episcopal-peace`, `lpc.gravity.grace-and-human-incapacity`, `lpc.gravity.pastoral-office-flock-keeping`, `lpc.gravity.penitential-discipline`, `lpc.gravity.preaching-and-catechesis`, `lpc.gravity.sacramental-ordination-validity`, `lpc.limit.no-chain-of-witnesses`, `lpc.limit.ordinary-interior-life`, `lpc.quote.ancient-venom-against-my-episcopate`, `lpc.quote.bishop-of-bishops`, `lpc.quote.clamour-and-tears`, `lpc.quote.longing-expectation-is-a-prayer-for-me`, `lpc.quote.shepherd-wounded-in-the-flock`, `lpc.story.celerinus-writes-to-lucian`, `lpc.story.election-of-cyprian`, `lpc.story.hundred-thousand-sesterces`, `lpc.story.numidicus`, `lpc.story.the-death-of-cyprian`, `lpc.story.the-plague-and-the-enemies`, `lpc.story.the-psalms-on-the-wall`, `lpc.term.catechesis`, `lpc.witness.almsgiving-quenches-sin`, `lpc.witness.apostolic-succession-of-bishops`, `lpc.witness.baptism-traced-to-the-apostles`, `lpc.witness.blamed-for-the-worlds-troubles`, `lpc.witness.constantine-did-not-corrupt`, `lpc.witness.days-before-the-sun`, `lpc.witness.grant-me-chastity-but-not-yet`, `lpc.witness.heard-for-salvation-not-for-wish`, `lpc.witness.marriage-a-threefold-good`, `lpc.witness.restless-heart-and-the-unrepentant-enemy`, `lpc.witness.scripture-above-councils`, `lpc.witness.the-only-son-and-the-trinity`, `lpc.witness.the-pattern-we-are-modelled-on`, `lpc.witness.tradition-tested-by-apostolic-warrant`, `lpc.witness.violence-commanded-not-cruel`
- **rzg** (31 entries, 27 records): `rzg.ambient.disputation-crowd-scale`, `rzg.contested.sign-and-the-thing-signified`, `rzg.contested.zwinglis-remembrance-vs-negotiated-consensus`, `rzg.gravity.sovereignty-of-god-predestination-election`, `rzg.gravity.spiritual-presence-rejection-of-corporeal-sacrificial-mediation`, `rzg.quote.christ-the-mirror-of-election`, `rzg.quote.mass-not-a-sacrifice`, `rzg.quote.seniors-selected-from-the-people`, `rzg.quote.signs-and-things-signified`, `rzg.quote.taught-better-from-scripture`, `rzg.story.calvins-journey-to-zurich`, `rzg.story.first-zurich-disputation`, `rzg.story.myconius-account-of-zwinglis-death`, `rzg.term.antistes`, `rzg.term.consistory`, `rzg.term.elder`, `rzg.term.reformation`, `rzg.term.sign-and-the-thing-signified`, `rzg.term.sola-scriptura`, `rzg.term.the-lords-supper-spiritual-presence`, `rzg.witness.a-quieted-mind`, `rzg.witness.not-a-death-he-sought`, `rzg.witness.one-supper-two-poles`, `rzg.witness.one-thing-not-in-dispute`, `rzg.witness.triple-refusal`, `rzg.witness.what-we-have-not-agreed`, `rzg.witness.what-we-have-of-christ`
- **gallic** (13 entries, 12 records): `gallic.contested.beginning-of-good-will`, `gallic.contested.who-holds-antiquity`, `gallic.force.africa-and-rome-pressure`, `gallic.force.barbarian-fiscal-ruin`, `gallic.force.egyptian-standard`, `gallic.force.renunciation-that-stays`, `gallic.force.transmission`, `gallic.force.transmission-in-ending`, `gallic.story.bishop-archebius`, `gallic.story.election-at-tours`, `gallic.term.purity-of-heart`, `gallic.term.virtus`
- **witt** (7 entries, 6 records): `witt.contested.1543-treatise-later-effect`, `witt.contested.household-catechism-reception`, `witt.contested.theses-door-posting`, `witt.gravity.german-for-the-people`, `witt.gravity.household-catechism`, `witt.gravity.the-word`
- **desert** (6 entries, 6 records): `desert.force.authority-tension-ongoing`, `desert.force.formation-at-scale`, `desert.quote.antony-on-living-near-kin`, `desert.story.arsenius-flee`, `desert.story.moses-leaking-jug`, `desert.story.sarah-answer`
- **alx** (5 entries, 5 records): `alx.quote.dionysius-plague`, `alx.story.plague-nursing`, `alx.term.homoousios`, `alx.term.logos`, `alx.term.son-of-god`
- **cappadocian** (4 entries, 3 records): `cappadocian.contested.homoian-nicene-reversal`, `cappadocian.figure.amphilochius`, `cappadocian.quote.macrina-the-elder-taught-me`
- **pahc** (2 entries, 2 records): `pahc.figure.ministrae`, `pahc.term.ministrae`
- **syr** (1 entry, 1 record): `syr.figure.ephrem`

**Root cause, two layers.** At the record layer, verification notes (file, line, build
document) were written into the locus, which is a participant-facing field, instead of
the record body. At the engine layer, `display_locus` only recognises the two shapes
the first authors used. The right fix is both: move the apparatus out of the locus in
each world (a mechanical pass, each world's own), and widen `display_locus` to catch
apparatus outside parentheses, with a gate that warns on a new locus carrying file line
numbers. The Source Library design (`Design.md` §6) makes the second part a Stage 1
item; the first part is each world's.

**Status:** OPEN. Filed as a gap, not an `engine/m9` `ACCEPTED_OPEN` waiver, for the
reason already accepted in `Build/worlds/rzg/Open_Gaps_Tracking.md` item 47: no check
runs for this defect yet, and that registry is keyed to checks that run.

## 2026-10-18 — Two paths drop a message before the safety call runs

**Found by** a read-only trace of the deployed code (`live` at 919f4a894), after crisis
test messages the project lead sent in the week of 11 October did not all appear in the
dashboard's question list. **Not fixed here**: the fix touches the safety protocol and is
the project lead's to decide. Logged so a known safety gap never lives only in a
conversation.

**The defect.** System Hub decision 35 runs the safety call before any refusal, so a
message the service will turn away still gets the Facilitator's crisis turn when it needs
one. Two paths reject a message before that call, so the message is not recorded, no
safety turn runs, and the person sees an error instead of the crisis resources:

1. **A world's package fails to load.** `_load_world` raises `PackageRefused` before the
   message is recorded: `engine/api/wiring.py` around line 988 (interview) and
   `engine/api/table_wiring.py` around line 1163 (Table, `_seated_worlds`). The route
   answers 503. Most likely when a world is repinned while a conversation is open.
2. **The per-network burst limit.** `engine/api/ratelimit.py` around lines 157-167 and
   188-193 answers 429 ("The room is full for a moment") in middleware, before the
   route runs. The refused-message limiter (`engine/api/app.py` around lines 699-705)
   does the same for a burst of messages that were already going to be refused.

**What is not affected.** A closed conversation, an over-long message, an open Table
round and the daily cap all run the safety call first, as decision 35 requires. The Go
Deeper grant check never rejects before the message is recorded.

**Which of these explains the missing test messages is not established**; the project
lead did not recall what the screen showed. Status: OPEN, for the project lead.

---

## 2026-11-03 — Open items taken out of live reference documents (Live-Surface Cleanup, CL3)

**Context.** The Live-Surface Cleanup program removed open items and open questions from `Build/reference/` documents, because a live reference states what is true now and does not carry a list of things left to do. Each item is filed here in full so it is tracked in one place. The original wording of each is also in `Build/Ministry/Operations/Audits/Tech-Readiness-2026-09/Live-Surface-Cleanup/Decision-Log.md`, "Entry — CL3". Four of the five are fleet or governance level, which is why this ledger holds them (the fifth, the homepage card clamp, belongs to one world and is filed in `Build/worlds/pahc/Open_Gaps_Tracking.md`, OG-45). Status of each: OPEN, for the project lead to assign, except item 4, which is a recorded known limit.

1. **Governance gaps once listed in `Build/reference/Project-Reference/CiC_V7_Upgrade_Reference.md`.** Items identified as missing from the architecture; any document that references one flags it as an open gap and does not resolve it:
   - Deployment Standards document: highest-priority governance gap, required by Constitution Article 35, not yet scoped. All deployment output counts and gate requirements belong there; output counts are never hardcoded, and documents always reference that document for them.
   - World Maturity Framework: referenced as a Layer 8 deliverable, not yet built. Its criteria must be axis-neutral, not benchmarked against any single world's realization.
   - Construction Framework reconciliation: must be updated to the five-level confidence vocabulary (Article 17) and the four-tier story classification (Article 19). Open flag in Articles 17 and 19.
   - Facilitator Calibration Library: not yet built; Phase 2 deliverable, equal in importance to the fierce-without-recruiting calibration library.
   - Facilitator-Governance design-versus-runtime distinction: Table Design's Construction Note says it generates the Table Runtime Document loaded into the AI system, which separates a design document from a runtime artifact. Facilitator-Governance has no equivalent statement although it reads throughout in direct operational address. Unresolved: whether it is the design document for a not-yet-built runtime artifact (defensible under DOCX = governance, MD = runtime), or is itself functioning as the runtime document, in which case its DOCX filing should be reconsidered. Flag when encountered; do not resolve without a dedicated pass.
   - Article 20 (Marginalized-Voices Affirmative Duty): not yet formally assigned a home in most Level 2-3 documents. Candidates: Layer 4 (construction side) and Layer 2/7 (participant-facing and runtime carriage).
   - Resolved and not open: the Facilitator Governance V3.3 Section 14 drift-signal count (corrected to eleven, with a second count error in Section 10 found and corrected in the same pass).
2. **No review round has been run on `Build/reference/L0-Reference/L0_Entry_Paul_of_Samosata_DRAFT.md`.** Round 1 of the earlier Level 0 work on the same figure (`l0fig001`) found two P0 citation errors in work that read as confident and finished. This entry should be assumed to contain comparable errors until an adversarial pass says otherwise. Per Doc_00 section 6, any such pass by a dispatched agent must open with the literal line "Simulated review - informational only, not an Article 31 substitute." The file's status line still says DRAFT.
3. **Cross-session participant identity (recorded known limit, not a question for the project lead).** The acute-distress and harmful-dynamic mechanism proposal (`Build/reference/L3D-Encounter-Methodology/CiC_L3D_AcuteDistress_HarmfulDynamic_Mechanism_Proposal_DRAFT.md`, line 74) scopes its accumulator to a single session at prototype scale. Recognising the same participant across sessions needs persistent participant identity, which is not currently established elsewhere in the architecture as reviewed. The proposal named this as an open gap for whoever owns session and identity infrastructure; no owner is named. Safety handling stays settled with the Facilitator (Settled Items Register row 1); this entry records the limit only.
4. **Name for closure.** What "closed" gets called once Phase Five and system review actually complete has not been decided. The project has not reached that point for any world. To be named when the situation first arises. (Source: `Build/reference/Project-Reference/CiC_Governance_Standing_Rules.md`, section 1.)

## 2026-11-04 — The Atlas, the census and the generated site pages disagree (found while converting the site to American spelling)

**Context.** Converting the public site's prose (CL9e) meant editing the hand-authored census, the Atlas's embedded data and the generated pages in place, because regenerating any of them would have brought in changes that are not spelling. These differences already existed on `main`.

**Open items.**
1. **The Atlas and the census differ in 23 places.** `python -m engine.m6.cli atlas-check` reports 23 differences on `main`, before and after the spelling conversion. `atlas-sync` would rewrite about 1,000 lines of `cic-website/atlas-v3.html`, among them new `portrait` and `topics` fields for the house-church entry.
2. **The tree-page generator no longer reproduces the committed pages.** `node Build/tools/generate_tree_pages.mjs` changes 10 of the 292 tree pages beyond spelling (cappadocian-nicene-pastoral-monastic-tradition, chalcedonian-monasticism-judean-desert-and-gaza, church-of-the-east-schism-of-1552, desert-monasticism, hebrew-roots-and-torah-observance-movements, imperial-juridical-christianity, latin-pastoral-congregational-christianity, mission-born-christianities-kirishitan-japan-kon, northeast-india-and-mar-thoma-twentieth-century, syriac-edessa-nisibis) and adds 24 entries to `cic-website/sitemap.xml`.
3. **The tradition-page generator stops partway.** `python3 Build/tools/generate_tradition_pages.py` raises `AttributeError` at `generate_tradition_pages.py:205`: a built world has no census entry, so `census_entry` is `None`. Before it stops it rewrites 5 pages, 4 of them with changes beyond spelling.
4. **`cic-website/data/corpus-coverage.json` carries British spellings from the Library's rights wording** (113 occurrences of "licence" and similar, quoted from host sites' terms). The spelling check exempts the file; if its generator is ever changed to normalize rights wording, remove the exemption.

Site work waits for the screen redesign (Settled Item 3), so none of these is being fixed now.

## 2026-12-15 — Waiver review, ruled 2026-12-15 (Library-Access-Gate DL 23)

These waivers in `engine/m9/enforce.py` came due on 2026-12-14 with nothing cleared, so the fleet gate failed for every change. Mark extended them to 2027-01-15 on 2026-12-15 and asked each owner for a review (Library-Access-Gate Decision-Log entry 23). On 2026-12-15 every count below still matched exactly:

- `m1:readability-fleet/_fleet`: 5 (fleet voice and modern-term lines above the reading-level ceiling)

**Asked of the owner (the fleet-content build thread).** Read the real count after the horizon pull request merges, since it lowers some of these counts (readability fell in alx, pahc and syr). Then reply here with that count and a date before 2027-01-15 by which it will be cleared, or say it cannot be met. A waiver still unchanged on 2027-01-15 fails the gate again; any further extension is Mark's call.

Status: OPEN.
