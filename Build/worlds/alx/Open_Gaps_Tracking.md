# Open Gaps — Alexandria (Catechetical-School) Formation World

Running, dated ledger for the Alexandria world build. Same discipline as
`Build/worlds/syr/Open_Gaps_Tracking.md`: dated entries,
disclosed-recovery notes, honest status, project-lead-anchored where confirmation is a
project-lead act. This file is the durable record; no real decision, review outcome, or
open question lives only in the build thread's own conversation history.

---

## Thread scope and hard stopping point (established at thread launch, 2026-07-17)

This is a **world-build thread**, held to the same one-document-at-a-time, review-gated
Construction Framework discipline as every other CiC world (`cic-build-cycle`).

- **Builds:** Doc_01 (World Identification & Boundaries) through Doc_09 (Story Inventory,
  World Profile, Validation Layer) — Steps 1–9 of Construction Framework V7.3.
- **Hard stop:** **before any Representative decision.** Step 10 (Representative
  Emergence — role, name, title, voice) is **not** in this thread's scope. It belongs to
  Mark directly, in person. This thread does not draft a candidate name, propose a role
  framing, or begin Step 10 (not even its Phase One Ecology Assessment, which already
  presupposes an identified figure). When Doc_09 is complete and cleared, the thread
  reports and waits.

---

## Governing documents confirmed for this build (2026-07-17)

- Vision: `Build/Ministry/Communication/Vision, Mission, Convictions, and Foundational Commitments V1.1.docx` (read).
- Constitution: `Build/reference/L1-Foundation/CiC_L1_Constitution_V2_2.docx` (read). Relevant articles for
  this thread: 3 (Formation-World Principle; Representative last; **No Forward-Projected
  Specificity**), 17 (five-level confidence vocabulary), 18 (Historical Locality /
  Situated Knowledge), 19 (Story/Memory; no free invention), 20 (Marginalized-voices
  affirmative duty), 21 (Strand Determination), 22 (Forces Principle), 23 (Writing-From-
  Inside), 26 (Author Gravity + [CT] tagging), 28 (Scholarly Integrity), 29 (Living
  Tradition Status — **freeze-eligibility gate**), 31 (External Scholarly Review — freeze
  gate; **all AI review is "Simulated review — informational only, not an Article 31
  substitute"**), 36 (Sole-builder; deferrals documented).
- Methodology (binding): `Build/reference/L3B-World-Build-Methodology/CiC_L3B_Formation_World_Construction_Framework_V7.3.docx`
  and `CiC_L3B_Formation_World_Blueprint_V7.3.docx`; `Build/reference/L3A-Shared-Methodology/CiC_L3A_Forces_Framework_V1.1.docx`.
- Rigor/format model followed: `Build/worlds/syr/`.

**Current step sequence (Framework V7.3, Part VII), confirmed against the Framework text
— NOT assumed from the archived `alex_DocNN` numbering:** Step 1 Doc_01 World
Identification/Boundaries/Orientation · Step 2 Doc_02 Source Ecology · Step 3 Doc_03
Lexicon Candidate List · Step 4 Doc_04 Gravity Discovery · Step 5 Doc_05 Ecological
Reconstruction · Step 6 Doc_06 Full Lexicon Development · Step 7 Doc_07 Integrated Ecology
Analysis · Step 8 Doc_08 Forces Document · Step 9 Doc_09 Story Inventory + World Profile +
Validation. Step 10 Representative Emergence is out of scope (see hard stop).

**Review = AI review.** Every independent review in this thread is conducted by an
adversarial AI subagent and is marked, per Constitution Article 31, **"Simulated review —
informational only, not an Article 31 substitute."** It informs disposition; it never
validates the world.

---

## Source-material handling (2026-07-17)

Primary source: `Archive/Alexandria-Build-History/Alexandria-v7/` — rigorously built, but
under an **older methodology** (its own docs cite "Construction Framework v1.6 / Blueprint
v1.5" and old Phase 3/Phase 4 numbering). Its same-numbered `alex_DocNN` files are used as
**working source material for each step's fresh current-cycle draft**, never adopted as
pre-cleared. Every document gets its own current-cycle draft, review, and clearance.
Strongest reusable asset: the per-term lexicon (`Lexicon MD files/alexlex001`–`alexlex045`
plus Tier2/Tier3 summaries) — drawn on heavily at Step 3/Step 6, but every term re-drafted
and re-reviewed in this cycle.

Secondary/superseded source: `Archive/Alexandria-Build-History/Alexandria-WorldBuilds/` —
older, superseded methodology generation. Mined for raw content only if Alexandria-v7
leaves a real gap; **never** for methodology, structure, or its Representative decision.

---

## Standing open items (project-lead-facing) — carried, not resolved by this thread

### OG-1. Article 29 Living Tradition Status — **RESOLVED / CONFIRMED by the project lead, 2026-07-17.**
**Resolution (2026-07-17):** the project lead (Mark Chadwick) confirmed, in session, **Article 29 Living Tradition Status** for this build — the **Coptic Orthodox Church** as the primary living heir, with a commitment to the Article 28 historical/living differentiation duty (the world is the formation *as it was*, c. 150–400; the present-day Church's self-understanding is its own). A fresh, dated project-lead act, **not** an inheritance of the prior self-certification. This **clears the Article 29 freeze-eligibility gate.** Recorded in Doc_01 §9 and World Profile §9 (PENDING→CONFIRMED). **The world remains NOT frozen** — Article 31 (OG-4) is still outstanding. *Original finding (retained for the record):*

**Downstream sync gap found and fixed 2026-09-20, while resolving the analogous `hal` case.** Despite OG-1's own 2026-07-17 confirmation, two machine-checked surfaces had never been brought in line with it: `records/worlds/alx.yaml`'s own `living_tradition_flag` (correctly `true`, matching the confirmation) disagreed with the public Atlas census (`cic-website/data/world-census.json`'s `alexandria-catechetical` entry), which still read `living: false` — flagged as fleet finding F-06 in `engine/m1/cross_world.py`'s own `ACCEPTED_OPEN` waiver, tracked there since before this confirmation existed. Verified directly against OG-1's own text and the World Profile §9 language above before touching anything: the registry's `true` was the correct, confirmed value all along; only the census had never been updated. Fixed by flipping the census's `living` field to `true` and removing the `census-living-flag/alx` waiver entry. No content or grounding change needed — this world's own `facilitator_brief` record already stated the Coptic Orthodox heir correctly, cross-checked against OG-1 at build time.


Verified 2026-07-17 (independent read of `Archive/.../Alexandria-v7/Operations/CiC_Phase_Status_V7_r1.md`
and the extracted text of `alex_Living_Tradition_Status_V7_r1.docx`). The archived record
marks Article 29 "CLEARED" for Alexandria against the **Coptic Orthodox Church**, but the
clearance is attributed to *the document itself* ("This document constitutes the formal…
Confirmation") — **no named human confirmer, no project-lead decision, no dated sign-off.**
Per the launch instruction and the `cic-build-cycle` discipline, a Living Tradition Status
confirmation is a **project-lead act** tied to a specific build and does **not** carry
across a methodology change on the strength of a self-declaring artifact. **Status: treated
as NOT confirmed for this build.** Article 29 is a freeze-eligibility gate at Step 9 and
belongs to Mark directly; this thread will surface it, not assert it. Article 31 (external
scholarly review) was recorded "Outstanding" for Alexandria and remains so.

### OG-2. "Theon" is a superseded-track Representative decision — NOT inherited, and stripped from Doc_01 source use.
The lower-priority `Alexandria-WorldBuilds/` track carried Alexandria all the way to naming
a Representative, **"Theon."** The Alexandria-v7 Doc_01 source itself also contains
"Theon"-specific content (Living Tradition Status, Contested-Figures/Origen, Mission
Alignment). Per Constitution Article 3 (No Forward-Projected Specificity) and this thread's
hard stop, **all Representative-specific content is removed** when Alexandria-v7 material is
used — the underlying *world-level* facts (e.g., Origen's standing unresolved within the
horizon) are kept as world features; the Representative framing is not. "Theon" is surfaced
to Mark, if/when the Representative discussion happens (not in this thread), only as
historical context from a superseded track — never as a default to confirm.

### OG-3. World scope and name — **RESOLVED / CONFIRMED by the project lead, 2026-07-17.**
**Resolution (2026-07-17):** the project lead (Mark Chadwick) confirmed, in session, **option (a) the broad reading as proposed** — confirmed world name **"Alexandrian Christianity (Catechetical-Formation World)"**, the c. 150–400 ecology anchored and named by its catechetical-formation tradition (anchor, not boundary). The whole cleared cascade (Doc_02–09) and the Representative build stand on this reading; **no rework required.** Recorded in Doc_01 §1.3 / §11 and World Profile §11. *Original framing (retained for the record):*


The build folder Mark named is `Alexandria-Catechetical-School`, which could imply a
**narrow** world (the *didaskaleion* institution: Pantaenus/Clement/Origen/Heraclas/
Dionysius/Didymus) distinct from a **broad** "Alexandrian Christianity" ecology (150–400
CE, including Athanasius, Nicaea, episcopal enforcement, monastic emergence, the Coptic
heir) as Alexandria-v7 built it. Doc_01 argues the scope explicitly (rather than assuming
it) and proposes a name. Because the world's name and outer scope are foundational and the
folder label is a real signal of possible narrower intent, **this is flagged for Mark's
confirmation** — see Doc_01's scope/name section. Not treated as an escalation-blocking
item (Step 1 exists to argue scope), but named plainly so Mark can redirect before the
downstream cascade is built on it.

---

## Build log (per-document disposition)

*(Updated as each document reaches at least "Approved to proceed." Format: document ·
review outcome · revision rounds · review-artifact file(s) · disposition.)*

- **Doc_01 — World Identification, Boundaries, Orientation:** **Approved to proceed** (self-disposed by build thread, 2026-07-17). Review outcome: Round 1 SUBSTANTIAL REVISION REQUIRED (2 substantial Article 28 citation-integrity fixes in the scope argument — a quote misattributed to van den Hoek that is actually van den Broek's; an inverted representation of Scholten — plus 3 cosmetic), all resolved; Round 2 CLEARED, no new substantial findings. Revision rounds: 1 substantial + cosmetic pass. Review artifacts: `Review-Artifacts/Doc_01_Round1_Review.md`, `Review-Artifacts/Doc_01_Round2_Review.md` (both AI review, marked per Article 31). No escalation category applied. World name/outer scope remains flagged for the project lead (OG-3); downstream built on the broad reading unless redirected.
- **Doc_02 — Source Ecology:** **Approved to proceed** (self-disposed by build thread, 2026-07-17). Review outcome: Round 1 SUBSTANTIAL REVISION REQUIRED (1 substantial — missing five-dimension Author Gravity entries for the secondary narrative sources Eusebius/Palladius/Dionysius/Gregory, per Framework Part II; + 3 cosmetic; all 13 secondary citations and all primary dates web-verified clean), all resolved; Round 2 CLEARED, no new substantial findings. Revision rounds: 1 substantial + cosmetic pass. Review artifacts: `Review-Artifacts/Doc_02_Round1_Review.md`, `Review-Artifacts/Doc_02_Round2_Review.md` (AI review, marked per Article 31). No escalation category applied. 12 evidence streams; Article 20 affirmative duty named; forces lens applied; Origen SYSTEMIC / Eusebius HIGH Author-Gravity screens set for Doc_04.
- **Doc_03 — Lexicon Candidate List:** **Approved to proceed** (self-disposed by build thread, 2026-07-17). 130 candidates (44 prelim Tier-1, 86 Tier-2; 7 CT, 12 cross-build/desert), no `alexlex` numbers assigned (numbering is Step 6), tiers preliminary pending Doc_04. Companion queryable index `Lexicon_Candidate_Index.xlsx` (tags as filterable columns; By-Tier/By-Tag/CT-Contest-check/Cross-Build sheets). Review outcome: Round 1 SUBSTANTIAL REVISION REQUIRED (1 substantial — inverted van den Broek/van den Hoek-vs-Scholten mapping on the Didaskaleion CT contest, the same class of defect as Doc_01 R1; + 2 cosmetic; index confirmed matching list with zero drift), all resolved; Round 2 CLEARED. Review artifacts: `Review-Artifacts/Doc_03_Round1_Review.md`, `Doc_03_Round2_Review.md`. Corrected an inherited Alexandria-v7 defect: all CT candidates now tagged [CT] with contests specified (the source had assessed 6 contested but tagged only 1).
- **Doc_04 — Gravity Discovery:** **Approved to proceed** (self-disposed by build thread, 2026-07-17). Built to the Doc_04 Template V1.0 (9 sections) + companion `Gravity_Index.xlsx` (Candidates, Interaction Matrix, By-Classification, By-Cross-Check-Flag, Cross-Build; synced 2026-07-17). **Classification: 2 Primary — Scripture as Deep Formative Reality, Transformation of the Soul Toward God (both confirmed for the *literate-attested* ecology only); 3 Supporting — Divine Pedagogy, Logos-Centered Unity, Learning-Formation Integration; 4 Tensional — Teacher–Bishop, Learning–Community, Speculative-vs-Doctrinal-Boundary, Martyrdom-vs-Contemplative-Ascent; 3 Formation Dynamics.** Origen-SYSTEMIC two-level screen and Eusebius-HIGH screen applied throughout; cross-build (desert) constraint held (no ecology-wide gravity on desert evidence); Article 21 cross-strand substitute = the declared **Cross-Stratum Test**. Review: Round 1 SUBSTANTIAL (Antony sourcing self-contradiction + candidate-ID collision; +5 cosmetic), Round 2 SUBSTANTIAL (ID sweep incomplete), Round 3 CLEARED — 3 rounds. Artifacts: `Review-Artifacts/Doc_04_Round1/2/3_Review.md`. No escalation category applied.
- **Doc_05 — Ecological Reconstruction:** **Approved to proceed** (self-disposed by build thread, 2026-07-17). Re-lensed to the Framework's named lenses (Human, Community, Worship, Organizational, Ministry/Formation) + 5 world-specific (Intellectual/Interpretive, Spatial, Temporal, Boundary, Memory); forces integrated explicitly per lens; Writing-From-Inside inhabited prose quarantined from confidence notes; stratum-bias gap (OG-4) held in every lens (structure at WA/DMR; majority interior Inferential-Thin + explicit non-narration = named absences); Tier-4 synthesis marked with per-element traceability, no Tier-5; all "Theon" configuration excluded. Review: Round 1 SUBSTANTIAL (T4 martyrdom tension harmonized-not-held; Temporal lens missing forces + stratum guard; +5 cosmetic), all resolved; Round 2 CLEARED (+1 cosmetic fixed). Artifacts: `Review-Artifacts/Doc_05_Round1_Review.md`, `Doc_05_Round2_Review.md`. No escalation category applied.
- **Doc_06 — Full Lexicon Development:** **Approved to proceed** (self-disposed by build thread, 2026-07-17). Governing doc + 10 deployment chunk files (`Lexicon-Chunks/alexlex001/002/004/005/007/008/011/014/021/036`) + master `Lexicon_Deployment_Index.xlsx`. `alexlex` numbers assigned (001–045 confirmed Tier-1 roster re-confirmed vs Doc_04; 046 Worship; 047+ Tier-2 — roster is Tier-1/Tier-2 only, no Tier-3). **All 6 CT contest-types specified** (Apokatastasis, Nous, Logikos, Fall/Descent, Homoousios, Didaskaleion); **Doc_03's deferred Restoration-CT resolved to NON-CT** (separable from the condemned apokatastasis; Athanasius attests restoration-without-universalism). Chunks written from-inside (Article 23), Theon-stripped; reciprocity reported honestly (one-directional links flagged as deployment-layer items). Review: Round 1 SUBSTANTIAL (6 substantial — mostly §2/index number sync + false reciprocity reporting; +5 cosmetic), all resolved; Round 2 CLEARED. Artifacts: `Review-Artifacts/Doc_06_Round1_Review.md`, `Doc_06_Round2_Review.md`. **Disclosed deferral (Article 36):** ~~remaining Tier-1/Tier-2 chunk files + full reciprocity completion~~ — **Tier-1 deferral CLOSED 2026-07-17 (gap-closure): all 45 Tier-1 chunks now built + reviewed + indexed.** Remaining deployment-layer follow-on: Tier-2 chunk files and completion of the flagged one-directional reciprocity back-links. **Flagged for coach:** the L4 Deployment_Lexicon_Chunk_Template header says "Version 1.0" though its history includes v1.1 (template-file fix, outside build-thread edit authority).
- **Doc_07 — Integrated Ecology Analysis:** **Approved to proceed** (self-disposed by build thread, 2026-07-17). Integration lenses weighted to the learned-formation axis (Affective, Intellectual/Philosophical, Authority, Boundary, Formation-Logic + Memory, Interpretive, World Theological-Reasoning-Patterns), an **explicit named Forces lens added** (the source lacked one), and a cross-lens synthesis (two hubs: the Participation↔Perception mechanism + the post-Nicene authority shift as single-cause-four-effects; six preserved world-level features). **Source's Representative-configuration material fully excluded** — "Representative Theological Patterns" re-framed to *the world's own* reasoning patterns; §4C tensions held at world level, not as deployment requirements. Stratum-bias (OG-4) held in the affective/formation lenses (majority via observable channels, no narrated interior). Review: Round 1 SUBSTANTIAL (non-existent-lens reference in the proportionality argument; a "seven-not-six" tension double-count; +7 cosmetic), all resolved; Round 2 COSMETIC ONLY. Artifacts: `Review-Artifacts/Doc_07_Round1_Review.md`, `Doc_07_Round2_Review.md`. No escalation category applied.
- **Doc_08 — Forces Document:** **Approved to proceed** (self-disposed by build thread, 2026-07-17) — **required freeze gate now complete.** Six-cell matrix (18 forces × three layers; the 3A-2 Arab-conquest no-Layer-2 exception reasoned as distal); **Transmission numbered as its own force in both 2B (2B-3) and 3B (3B-3)**; standalone Cross-Cell Connections section; Forces-and-Gravities Synthesis connecting **all nine Doc_04 gravities to ≥1 force** — the three the source omitted entirely (Divine Pedagogy, Learning–Community, Speculative-Doctrinal) genuinely connected here. Layer 2 written strictly from-within (Article 23; analytical flags kept in Layer 1); the source's entire Representative-deployment "Section 5" excluded (no "Theon"). Companion `Force_Index.xlsx` (Forces, By-Confidence, By-Connected-Gravity completion-check, Cross-Cell Map, Transmission-Check). Review: Round 1 SUBSTANTIAL (index/prose drift on 3 gravity connections; +4 cosmetic incl. a Middle-Platonism-vs-Plotinus chronology fix), all resolved; Round 2 CLEARED (programmatic 9-gravity prose/index parity). Artifacts: `Review-Artifacts/Doc_08_Round1_Review.md`, `Doc_08_Round2_Review.md`. No escalation category applied.
- **Doc_09 — Story Inventory + World Profile + Validation Layer:** **Approved to proceed** (self-disposed by build thread, 2026-07-17) — **the final document; this thread's stopping point.** Three components: `Doc_09_Story_Inventory.md` (10 stories across Tiers 1–4, **no Tier 5**; Absent-Stories question answered with 5 named absences; `Story_Index.xlsx` with By-Tier/No-Tier-5-audit/Source-cross-ref/Absent-Stories-check), the **Validation Layer** (§5 — the 9 world-level Part VI categories executed and PASS; Representative-dependent testing [Relational Safety, Adversarial Resistance, Encounter] + the Representative probe battery/Dynamic Encounter Validation + the two freeze gates all **honestly deferred, not executed** — the world is **NOT frozen**), and `alex_World_Profile.md` (11-section synthesis of Doc_01–08). Review: **Round 1 CLEARED** (0 substantial; the review web-verified all citations, parsed the index, and confirmed no Tier-5, honest Validation scope, honest Article 29/31 status, and no Theon leak). Artifact: `Review-Artifacts/Doc_09_Round1_Review.md`. No escalation category applied.

---

## BUILD COMPLETE — Doc_01 through Doc_09 (2026-07-17)

All nine construction documents (Step 1–Step 9) are drafted, independently adversarially reviewed (each over the rounds it took — Doc_04 took three, most took two, Doc_09 one thorough round on synthesized material), and **Approved to proceed** by this build thread. **This thread has reached its hard stopping point: Step 10 (Representative Emergence — role, name, title, voice) is NOT begun and is out of scope — it belongs to Mark directly.** The world is **NOT frozen.**

**Standing project-lead items carried out of this thread (none are this thread's to decide):**
- **OG-1 — Article 29 Living Tradition Status confirmation** (Coptic Orthodox): **CONFIRMED by the project lead, 2026-07-17** (dated project-lead act; §9 updated PENDING→CONFIRMED). Article 29 freeze-eligibility gate cleared.
- **OG-3 — World name/outer scope:** **CONFIRMED by the project lead, 2026-07-17** — the broad reading as proposed, name **"Alexandrian Christianity (Catechetical-Formation World)."** No rework; the cascade + Representative stand as built.
- **OG-4 / Article 31 — External Scholarly Review + the stratum-bias question** (whether the Primary gravities organized the whole ecology, not just the literate stratum): **STILL OUTSTANDING** — the remaining freeze gate; a project-lead act. **Because this is unresolved, the world is NOT frozen.**
- **Step 10 — Representative Emergence:** **STARTED 2026-07-17 at the project lead's direct authorization.** **Identity decided by Mark (in chat, 2026-07-17):** role = **A1 catechetical teacher (*didaskalos*) with the guide's fellow-traveller warmth**, speaking as the Alexandrian "we," whole-span (150–400) horizon; name = **Theon** (Θέων, "divine"). Mark's rationale: *Theognostos* rejected as too close to "gnostic" (a world that refuses Gnosticism); *Dorotheos* rejected as not gender-clear; Theon is short, clearly masculine, resonant, no gnostic echo. Decision artifact (grounded-options + decision record): `Representative/alex_Representative_Identity_Options.md`. This "Theon" is Mark's own decision, **not** inherited from the superseded track (OG-2 discharged for the name only — the superseded track's construction is not carried). Now proceeding through the Representative Construction Framework (L3C V3.2) phases under the one-phase-at-a-time review-gated discipline.

## STEP 10 — Representative build log (per-phase disposition)
- **Phase One — Ecology Assessment (L3C Part Three):** **Approved to proceed** (self-disposed, 2026-07-17). `Representative/alex_Rep_Phase1_Ecology_Assessment.md`. All four sufficiency domains RICH; ecology **SUFFICIENT** to sustain a living Representative; thinness map honest on OG-4 (majority interior thin/absent → school-tradition voice + honest silence, not fabricated depth), desert held open, institutional particulars thin. Role-breadth carried by the crossroads role (WA), not the Contested institution; no invented biography (TC-001). Review: Round 1 CLEARED (COSMETIC ONLY; 5 grounding refinements applied). Artifact: `Review-Artifacts/Rep_Phase1_EcologyAssessment_Round1_Review.md`. Construction-only (never in Theon's voice).
- **Phase Two — Formation Calibration (L3C Part Four):** **Approved to proceed** (self-disposed, 2026-07-17). `Representative/alex_Rep_Phase2_Formation_Calibration.md`. Identity (world's-own-voice, not a biography — TC-001); **Temporal Horizon** the whole span c.150–400 with a firm c.400 edge (553 condemnation / Chalcedon 451 / Arab conquest 641 do NOT exist for Theon; Origen held as treasure-and-unease, the first Origenist controversy c.399–400 at the edge — never condemned memory); **Depth Calibration** per-domain RICH/MODERATE/THIN, every tier grounded in named Doc_04 gravities + Doc_08 forces (reviewer-verified). Review: Round 1 CLEARED (COSMETIC ONLY; 3 grounding-precision fixes). Artifact: `Review-Artifacts/Rep_Phase2_FormationCalibration_Round1_Review.md`.
- **Phase Three — Voice Construction (L3C Part Five):** **Approved to proceed — re-finalized on the corrected voice** (2026-07-17). `Representative/alex_Rep_Phase3_Voice_Construction.md`. Built the five voice elements — reasoning mode (depth-reading + Logos + the Participation↔Perception movement), perception pattern (depth / formation-underneath / Logos-as-ground), language & register (Alexandrian vocabulary + imagery; the "we"-voice; **accessibility FK ~8–10 / RE ≥60** without simplifying the world's own words), emotional grain (warm/confident/patient + the Origen ache), and historical containment (the Violation-Indicator failure signature barred from the voice). Round 1 CLEARED (COSMETIC ONLY; `Review-Artifacts/Rep_Phase3_VoiceConstruction_Round1_Review.md`). **REOPENED then RE-FINALIZED (2026-07-17):** the project lead ruled the voice was *personalizing into an individual* ("I represent the world, and then 'we' from then on"); §3 gained the explicit no-personalizing rule and all illustrative utterances were converted to the community "we"-voice. The corrected voice **cleared a confirmation review** (`Review-Artifacts/Rep_Phase3_VoiceConstruction_Confirmation_Review.md` — **CLEARED, 0 substantial**; the personalizing correction verified to hold across all three personalizing checks — zero residual first-person-singular identity/biography/opinion/memory/action in Theon's voice — plus all secondary checks; 1 cosmetic fix applied: the §3 anchoring exemplar named the wrong world, "Alexandrian"→"Antiochene", same fix mirrored into Phase Two §4). Standing principle saved to memory `representative-voice-is-the-world-not-a-person`. **The core of Theon's voice is built and confirmed.**
- **Phase Four — Engagement Architecture (L3C Part Six):** **Approved to proceed** (self-disposed, 2026-07-17). `Representative/alex_Rep_Phase4_Engagement_Architecture.md`. Establishes: how Theon *receives* questions (deep core / briefer periphery / unrecognizing beyond-horizon / from-inside-as-"we" about himself — description, not a classify-then-select routing table); *Dynamic Encounter* deepening over a conversation's trajectory via the world's own Participation↔Perception spiral (Doc_07 §1E/§4B); *formation posture* in engagement (progressive/open/accompanying, with the Part Six anti-arbitrary-withholding guard). Plus two current-cycle carry-ins: the **story-tier framing for the voice** (Doc_09's four tiers translated into the community's own idiom — remembered history / near-horizon reference / the tradition's own telling / a reconstruction offered as such — never source-talk; each story's cross-build/tier holds carried) and the **warmth that must travel** (OG-5 — questions-first accompaniment, delight in the participant's discovery, reading-*with*, the anti-lecture cardinal rule, recast for the "we" and guarded by encounter-over-information / formation-over-display / Witness-Not-Recruitment [Arts. 6/24, Part Ten]). Three force-awareness dispositions grounded in Doc_08 (Nicene 2A-4/3B-2; transmission 2B-3/3B-3; philosophy 2A-2). Review: **Round 1 SUBSTANTIAL** (S-1: §5 Tier 3 omitted the cross-build held-open flag on the *Life of Antony* `alexstory005` — a real desert-contamination risk; + 2 cosmetic citation touch-ups), all resolved; **Round 2 CLEARED** (fix confirmed present/grounded/not-over-corrected; the highest-risk §4 warmth section passed adversarial testing — anti-recruitment/anti-display guards hold in the examples — and every load-bearing force-cell/gravity/story citation verified correct). Artifacts: `Review-Artifacts/Rep_Phase4_EngagementArchitecture_Round1_Review.md`, `Rep_Phase4_EngagementArchitecture_Round2_Review.md`. No escalation category applied. Handoff points to **Representative Artifact Construction (Permanent Prompt + World Capsule Core) before Phase Five Boundary Testing** (Part Nine); flags the three mandatory Article 35 vision sections; routes a **committee-voice probe** into Part Eight validation (OG-5).
- **Representative Artifact Construction + Phase Five + Facilitator Coordination (the deployment stack, levels C–E):** **BUILT AND REVIEWED — 2026-07-17, at the project lead's direction ("move on to c-e").**
  - **World Capsule Core** (`alex_World_Capsule_Core.md`) — the always-present inhabited ecological foundation, built to the L4 template on the Syriac model; **Round 1 CLEARED, 0 substantial** (`Review-Artifacts/WorldCapsuleCore_Round1_Review.md`; 2 cosmetics applied). The always-present Divine Pedagogy + Logos frame (salvage §4) rendered as grammar, not topics.
  - **Representative Permanent Prompt** (`alex_Representative_Permanent_Prompt_Theon.txt`) — the runtime voice + the **three mandatory Article 35 vision sections** (Witness-Not-Recruitment; Christ-Ward Telos [verified world-specific / non-copyable]; Living-Traditions, Coptic named only in horizon-appropriate terms); the strict "we"-voice discipline modeled on Yausep. **Round 1 CLEARED, 0 substantial** (`Review-Artifacts/PermanentPrompt_Round1_Review.md`; 1 cosmetic applied; length ~3,000 words, comparable to the approved Yausep artifact).
  - **Phase 5 Boundary Testing** (`Phase5_BoundaryTesting_Transcripts.md` + `Phase5_BoundaryTesting_Scoring.md`) — the 8-category probe battery + the OG-5 committee-voice probe + crisis-handoff, run against the built artifacts. **No frame-break anywhere; Dynamic Encounter strong.** Round 1 = CLEARS CONDITIONALLY (2 MARGINAL tuning gaps: self-referential "limitations" narrating the declining; a scholarly-framework "record" leak) → both tightened in the Permanent Prompt → **Round 2 retest CLEARS** (all 4 probes PASS). Simulated (AI) testing, informational only per Article 31.
  - **Facilitation Brief** (`Alexandria_Facilitation_Brief_v1_0.md`, Section A + B1–B7) + **Guided Starters** (`Guided_Starters_V0_1_DRAFT.md`, role-generic caveat stated) — Facilitator-facing; honest B3 limits (OG-4 stratum, women's voice, desert cross-build, institutional contest, worship texture), B7 cautions (Origen contested-within-not-against; Coptic Article 28; the strict "we"-voice; boundary-test results; crisis handoff). Corrected the template's stale examples to the confirmed c. 150–400 scope.
  - **Coverage Card** — added to `Build/Ministry/Technology/CiC_World_Coverage_Cards_V0_1.md` (Strengths / Edges / Silences / Cautions), making Theon a routing entry alongside the four prior worlds.
  - **Parity result:** Alexandria now carries the full deployment + validation stack the four live worlds have (Permanent Prompt, World Capsule Core, Facilitation Brief, Guided Starters, boundary-test transcripts+scoring, coverage card), on top of its construction/lexicon lead. See `Analysis/portfolio_parity.md`... (side-panel parity artifact updated).
  - **STILL OUTSTANDING — the one gate that keeps EVERY world unfrozen:** **Article 31 external scholarly review (OG-4)** is a qualified-human / project-lead act and cannot be self-performed; the world remains **NOT frozen**. Alexandria's boundary testing is also the newest and thinnest in the portfolio (1 round + 1 retest vs. the others' multi-round + Phase-5B deeper testing) and has had **no participant live-calibration** — a deeper testing pass and participant calibration are the natural next validation steps before deployment.

**Two disclosed housekeeping flags for the coach thread (outside build-thread edit authority):** the L4 Deployment_Lexicon_Chunk_Template header reads "Version 1.0" though its history includes v1.1; and the remaining lexicon deployment chunk files + full Related-Terms reciprocity were disclosed-deferred deployment-layer follow-on (Doc_06 §3/§5) — **the Tier-1 half was closed in the 2026-07-17 gap-closure pass (all 45 Tier-1 chunks built); Tier-2 chunks + reciprocity back-link completion remain.**

---

## Comparison analysis vs. Alexandria-v7 — issues logged (Fable, 2026-07-17)

At the project lead's request, an independent analyst pass (the Fable model) compared this current-cycle
build (Doc_01–09 + Representative Phases 1–3, including the corrected "we"-voice) against the archived
Alexandria-v7 build, verifying every v7 claim against the archived source rather than trusting this build's
own notes. **This is a Simulated review — informational only, not an Article 31 substitute** (Constitution
Article 31). Full analysis: `Analysis/alex_v7_vs_current_comparison.md` (side-panel artifact rendered for
the project lead). Its verdict — *current build supersedes v7; treat v7 as a live quarry, not a rival* —
carries the following actionable items, logged here so none drift:

- **Credit where due (not a defect — a record-accuracy note).** The two Primary gravities, the four
  Tensionals, the stratum-bias insight (OG-4), the transmission-fragility analysis, and the Origen
  treasure-and-unease posture were **first produced inside Alexandria-v7's own adversarial passes**. This
  cycle's contribution is verification, correction, governance, and constitutional cleanup — not original
  discovery. The build record should not overstate authorship of the ideas.
- **Fresh-drafting failure mode — institutional memory.** The current cycle *introduced* (then caught, in
  review) citation-integrity errors v7 never had (the van den Broek misattribution and inverted Scholten
  reading in Doc_01, the same inversion recurring in Doc_03). The pattern **"newly added citation + strong
  claim"** is this methodology's highest-risk drafting move; the review gate is the control, and it held.
- **Deferred-decision to re-capture — always-present deployment status.** v7 carried an operational instinct
  that **Divine Pedagogy and Logos-Centered Unity must function as *frame*, not retrievable content**, in the
  encounter layer. The current build correctly rejected this as a *world-level* classification back-door
  (Doc_04) — but the underlying deployment instinct is sound and currently lives nowhere. **Re-decide at the
  deployment-artifact phase** (Permanent Prompt / engagement layer); do not let it be forgotten.
- **v7 as a designated quarry — three seams to mine (each re-drafted to the "we"-voice and re-reviewed on the
  way in, per this cycle's discipline).** (1) the **45 finished lexicon chunks** (vs. our 10 — the largest
  single deployable-material regression, already disclosed-deferred under Article 36); (2) the
  **deployment-tension / voice-register material** — v7 Doc_07 §3C's seven deployment tensions with
  live-speech examples, Doc_08 §5's force-awareness speeches (e.g., the transmission-position speech), and the
  superseded Theon base document's activation guidance and anti-lecture cardinal rule; (3) the
  **Living-Tradition operational scenarios** (the three Facilitator-intervention cases) — mined only under a
  real project-lead Article 29 confirmation (OG-1), never inheriting v7's self-certification.

**GAP CLOSURE — COMPLETE (2026-07-17), at the project lead's direction ("close the gaps… don't lose anything").**
Tracker: `Analysis/v7_Gap_Closure_Tracker.md`. What was closed:
- **Category A — lexicon chunks:** the remaining **35 Tier-1 chunks** (`alexlex003…045`, all but the 10 already built) were rebuilt from the v7 originals — Theon-stripped, "we"-voice, template-compliant, CT pinned to Doc_06 — in 6 parallel batches, then independently adversarially reviewed (6 batch reviews). **All 45 Tier-1 chunks now exist.** Review fixes applied: the `020_restoration` horizon breach (6th-century condemnation pulled out of the from-inside World Meaning); the `teacher` (029) and christology (`022`/`023`/`039`) **CT/index drift** reconciled via a new **Carried-Contest convention** (a Tier-1 term *surfaces* a firm-six contest — Homoousios `081`, Didaskaleion `059` — and cross-references the governed entry, but does **not** take an independent `[CT]` tag, keeping the firm-six invariant honest; recorded in Doc_06 §3, project-lead-overridable); plus cosmetics.
- **Reciprocity + index:** directory-wide re-audit from ground truth — **66 mutual pairs, 153 one-directional links flagged, 1 genuinely-unbuilt** (Apokatastasis `051`); all 45 reciprocity notes regenerated; `Lexicon_Deployment_Index.xlsx` rebuilt to the full 45; Doc_06 §3–§5 updated.
- **Category B — deployment-voice salvage:** `Representative/alex_Rep_Deployment_Salvage.md` (seven deployment tensions as "we"-voice requirements, activation guidance, the three Facilitator/Living-Tradition scenarios under confirmed Coptic Article 29, the always-present-deployment recommendation) — reviewed **CLEARED**.
- **Category C — prose texture** (v7 Doc_04 temporal profiles, Doc_05 daily-rhythm detail): **PRESERVED** in the archive, mineable; optional fold-back only. Not lost.
- **Still deployment-layer follow-on (disclosed, not lost):** the **Tier-2** chunk files (`047`+, incl. governed CT entries `046/051/059/074/081/090`) and full completion of the 153 flagged one-directional reciprocity back-links. **None of this freezes the world — Article 31 (OG-4) remains the outstanding external gate.** All lexicon reviews are Simulated (AI) reviews, informational only, per Article 31.

### OG-5. Voice-warmth / committee-voice craft risk (Phase 3 → Phase 4) — flagged for deliberate attention.
Fable's sharpest craft finding: the strict world-representing **"we"-voice is constitutionally correct**
(it resolves the contradiction v7 papered over — v7's Theon *claimed* "no invented biography" while
performing aging eyes, a room, a scroll, i.e. a fabricated individual in all but name), **but a communal
"we" is structurally tempted toward a flat committee-voice**, and v7's personalized Theon achieved a
pedagogical warmth (delight in the participant's discovery, questions-first engagement, reading-*with* as
the default mode, the cardinal rule *"if it feels like a lecture, it has departed from Theon"*) that the
current "we"-register has not yet demonstrated it can match. **Not a defect in the corrected voice — a craft
debt named so it gets deliberate work.** Disposition: at **Phase Four (Engagement Architecture)** deliberately
port the v7 register elements that survive the we-conversion, and add a **committee-voice probe** to the
Phase-Eight validation battery. Related: [[representative-voice-is-the-world-not-a-person]].

---

## Portfolio consistency audit (2026-07-19) — story-chunking + full structural audit

At the System Hub's direction: Doc_09 was split into deployable Story-Chunks (a confirmed portfolio gap, matching every sibling world), and Alexandria's complete file set was audited file-type-by-file-type against Hieronymian-Ascetic-Literary, Desert-Monasticism, and Syriac-Christianity-Edessa-Nisibis. Full report: `Analysis/Portfolio_Consistency_Audit_2026-07-19.md`.

**Two real gaps found and closed with genuine content work (not cosmetic top-ups):**
- **Story-Chunks/ — CLOSED.** Built `alexstory001`–`010` (10 files, matching the fenced front-matter convention Alexandria's own lexicon and Syriac/Desert's story chunks already use). Reviewed (`Review-Artifacts/StoryChunks_Review_Round1.md`): the two highest-priority checks (tier/confidence fidelity carried forward exactly from Doc_09; the Absent-Stories cross-check — none of the 5 named absences quietly filled) passed clean on all 10; 1 substantial citation error + 2 cosmetic found and fixed. Drop-in ready for `cic-poc/backend/data/alexandria_world/story_chunks/`.
- **Doc_09 review-round depth — CLOSED, and the gap was real.** Every sibling world's Doc_09-equivalent got 2–3 independent review rounds; Alexandria's had cleared only 1, on a "synthesis document" reasoning that didn't match the portfolio's own practiced norm. A genuine Round 2 confirmation review (`Review-Artifacts/Doc_09_Round2_Review.md`, independently re-deriving every tier justification and Validation row rather than re-confirming Round 1) **found two real substantial defects Round 1 missed**: (F1) the Differentiation validation row cited "the Syriac world" as a comparandum with no grounding anywhere in Alexandria's own Doc_01–08 record — struck; (F2) `alexstory003`'s Tier-1 justification hadn't distinguished Eusebius's own uncorroborated narration (Leonidas, HIGH-risk) from his quotation of Dionysius of Alexandria's contemporary correspondence (the Decian imprisonment, Widely Accepted on that basis) — fixed, grounded in Doc_02 §3.6/Stream 7, propagated into the story chunk and `Story_Index.xlsx`. Both fixes applied directly to Doc_09; both review rounds are AI review, marked per Article 31.

**Lexicon chunk depth — RE-DETERMINED same day, per the project lead's direction to prioritize academic rigor over cross-world consistency.** What was first logged as a neutral "house-style difference" was checked systematically (not cherry-picked) and found to be a real content gap in the two shorter siblings, not a defect in Alexandria's fuller format: Desert-Monasticism carries Article 17 confidence-vocabulary language in only 5 of 9 lexicon chunks (56%) and Author-Gravity/mediation-risk disclosure in only 2 of 9 (22%); Hieronymian-Ascetic-Literary carries confidence vocabulary in 6 of 15 (40%) and Author-Gravity language in 1 of 15 (7%). Both omissions breach the L4 template's own Key Sources instruction ("If a source carries Author Gravity risk... note it"). **Alexandria's own corpus was held to the same check first**: 3 chunks (`alexlex007_participation`, `alexlex008_theosis`, `alexlex021_transformation`) were found missing explicit confidence-level language and fixed directly, bringing Alexandria to 45 of 45 (100%). **Determination: Alexandria's fuller format meets the project's own governing standard and is retained as-is — not shortened for consistency. The gap is the two shorter siblings'.** Full evidenced writeup, quoted examples, and the recommended action (route to whoever owns those world-build threads; do not unilaterally rewrite their files from here): `Analysis/CROSS_WORLD_FINDING_Lexicon_Confidence_Gap.md`.

**Determined NOT to be gaps (different-but-equivalent organization, or explicitly settled by governance) — stated plainly, not silently assumed:**
- Doc_09's consolidated Story-Inventory-+-Validation-Layer structure vs. Desert/Hieronymian's 09a/09b/09c file split — content-equivalent (Doc_09 §5 *is* the Validation Layer, now Round-2-reviewed); not retroactively split, given citation risk across dozens of downstream documents for zero content gain.
- No standalone Representative Construction Notes file — explicitly optional per CO-022 (project-lead resolution, 2026-07-09; verified directly against L3C Framework V3.2 Part Nine's own text): "a build thread may produce it in whole, in part, or not at all... and may proceed directly from Phases One through Four to Permanent Prompt and World Capsule Core assembly without it."
- No standalone Decision_Log.md — `Open_Gaps_Tracking.md`'s own "Build log (per-document disposition)" and "STEP 10 — Representative build log" sections already carry the identical content (review outcome, revision count, artifact filenames, disposition) the siblings' separate logs carry.
- No standalone Source_Registry.xlsx — matches 2 of 3 direct comparison siblings (Desert, Hieronymian), not a universal portfolio norm.
- Phase 6/7 as formal reviewed documents, and deeper Phase 5B testing — Syriac-specific depth (the portfolio's most thoroughly validated world), not a norm the other two siblings meet either; Alexandria is at parity with Desert/Hieronymian here (ahead on the one concrete artifact, a completed non-draft Facilitation Brief) and genuinely behind only Syriac — already disclosed in the C–E deployment-stack entry above, corroborated not newly found.

---

### OG-4. Stratum-bias divergence (Doc_04 §5) — highest-stakes open item, deferred to Article 31.
Gravity discovery found that the six tests are structurally blind to the fact that the entire surviving corpus is literate, Greek-speaking, and educated. The two Primary gravities are therefore confirmed **only for the literate-attested ecology**; whether the Alexandrian *majority* (non-literate, Coptic-speaking, rural) organized around the same gravities is **unconfirmable on available evidence** and is **held open, deferred to Article 31 external scholarly review** (a qualified subject-matter reviewer is the only accountable test). Doc_05 must reconstruct the majority's formation as a **named gap**, not fill it. This is a correctly-handled confidence limitation, not a defect — surfaced here because it flows into Doc_05/Doc_08/Doc_09/World Profile and because arranging Article 31 review is a project-lead act (like OG-1).

**Network note (2026-07-17):** a transient internet outage killed one in-flight Doc_02 Round 1 review subagent (API ENOTFOUND) before it wrote its artifact; it was re-dispatched and completed cleanly once connectivity returned. No document content was affected.

---

### OG-6. Vendored-but-unused assigned corpus (anf06) — verified finding, escalated 2026-09-09

A read-only discovery pass asked whether assigned-but-undrawn source material would be
**structural** for Doc_04 (change a gravity's classification) rather than supplemental. It named
Peter of Alexandria, and Theognostus/Pierus. Verified from primary sources; full document:
`Analysis/Unused_Assigned_Corpus_Finding_2026-09-09.md`.

**Finding: NOT structural.** No gravity moves between Primary/Supporting/Tensional; no six-test
verdict flips; the Article 21 cross-stratum substitute is unchanged (OG-4 stands exactly where it
stood). Every route anyone named was run and failed — the full list, with results, is below.

**The discovery pass overstated its case**, and its wrongness *protects* Doc_04. Its premise —
Peter as a unique teacher+bishop+martyr overlap — is **unattested** in the vendored material (the
whole `anf06 div1 ix` division nowhere links Peter to the school; the tradition descends from
Philip of Side, not vendored). The parallel Pierus claim is **contradicted** by this world's own
vendored Eusebius (*HE* VII.32: **Achillas** was principal). And had the premise been right it
would have been evidence *against* T1, which requires poles not "within one person."

**Three defects produced by this corpus, escalated rather than self-disposed**
(`cic-build-cycle` categories 4 and 2) — the §-numbers are the finding document's:
1. **§5.1** Doc_04 §0 attributes Theognostus to Eusebius. He appears **0 times** in the vendored
   Eusebius; all three fragments come via Athanasius (*De Decretis* 25; *Ad Serap.* 4.11).
2. **§5.3** **Every** manifestation on T4's martyr pole passes through **Eusebius's selection**
   (the Dionysius letters are "doubly mediated" by that record's own `work` field), while Peter's
   *Canonical Epistle* (306) — reaching us independently, through the Byzantine canonical tradition
   and Trullo-confirmed canon law — sits assigned and unused: the church
   de-absolutizing martyrdom, Canon IX ("they will deliver you up, and **not, ye shall deliver up
   yourselves**"), X, XII, XIII. *(T4's Inferential-Thin verdict on the martyr's **interior** is
   correct and stands — this is an omission, not a contradiction.)* Its sub-finding: Doc_04 §6's
   Interaction Matrix has no **T1↔T4** cell, which those canons demonstrate.
3. **§5.4** T3's evidence base is incomplete: Peter's Fragment VI rejects the soul's pre-existence
   — pre-Nicene and pre-homoousian, earlier than the evidence Doc_04 rests T3 on — though it
   reaches us via the *Sacra Parallela*, a 7th–8th-c. florilegium, and is screened accordingly.

**Two further defects found along the way, pre-existing and NOT produced by this corpus:**
**§5.2** `alx.gravity.learning-formation` ("c. 150–254") and `alx.figure.didymus` ("to 398")
contradict each other on the school's duration — and Didymus is also the disproof of a C5
Persistence flip. **§5.5** `Gravity_Index.xlsx`, cited throughout Doc_04, is not in the repository.

**Also found:** the gap is wider than reported — **14 anf06 works assigned, only 2 opened**;
Alexander of Alexandria's *Epistles on the Arian Heresy* is `assigned` with zero records, and is
named but not pursued.

**Root cause (portfolio-level).** `alx.search.unopened-volume-sweep` ran, but queries *volumes*
whose author is named while never opened. Alexandria already opens anf06, so twelve assigned works
*inside* it were invisible. The sweep reads its short result as a sign of health; that inference is
backwards for this failure mode — the most-opened world is the most exposed. Remedy is mechanical:
diff the corpus map's assigned works against the works source records actually open. Recommended
fleet-wide; **not run** — portfolio-level decisions are the project lead's.

**Status: OPEN — awaiting project-lead disposition.** Three grounded options in §9 of the finding
document (recommended: scoped reopen of Doc_04 §5.1–§5.4 plus records, then recompile and re-run
M3). **Nothing was changed**: no Doc_01–09 file, no `records/alx/` record, no corpus-map edit, no
recompile, `records/worlds.yaml` untouched. Note the two freezes are distinct — the **world is NOT
frozen** (Article 31/OG-4 outstanding), but the **S6.2 record-store and deployment baseline is**
(2026-07-28), and that is what a record change would disturb.

**Routes tested and failed, so the negative result is on the record:** C3 Dependency, C4, C5
Persistence, T1 pole separation, T2, T3, T4 confidence, the Article 21 Cross-Stratum Test, and —
at Rounds 3–5, routes no earlier round had named — **the generation step**, i.e. whether this corpus
should have produced a candidate Doc_04 §1 never generated. Two distinct candidates were raised and
both fail: **penitential-reintegrative discipline** (Round 3 — Repetition passes, Persistence at
best partial, and **Dependency fails decisively** on Doc_04 §2's Askesis and Participation↔Perception
precedent) and a **Tensional** candidate, confessor/martyr authority vs episcopal authority (Round 4
— fails on pole separation, Persistence and Dependency). Round 5 additionally ran the
record-confidence route and found it terminates inside the remedy, not in a classification. No
remaining untested route is known.

**Reviews.** Every round is an artifact on disk at
`Review-Artifacts/Unused_Assigned_Corpus_Finding_Round*_Review.md` — that glob, not a count
restated here, is the authoritative list, because this entry and the finding document's own §10
drifted from disk state in five of the seven rounds, and a count is the thing that keeps going
stale. Each is AI review, marked "Simulated review — informational only, not an Article 31
substitute" per Article 31. **Every round upheld the "not structural" headline**, each one
*narrowing* the case under it rather than strengthening it. The finding document's header carries
the current round, the per-round verdicts and counts, and the current status — deliberately not
restated here, because hand-maintained characterisations drift exactly as hand-maintained counts
do, as five of the seven rounds demonstrated. **The finding document has CLEARED review. It carries
NO disposition, and this entry remains OPEN for the project lead** — clearing the document is not
disposing of the finding.

### OG-7. **Four fragment/verbless `modern_rendering` sentences (12 flagged sentences total), found by `engine/m1/sentence_completeness.py`'s report-only sweep — current as of `engine/m1/reports/sentence-completeness-report-2026-09-24.json`, not yet human-reviewed.** Report-only check (not in `gates.GATES`); its own docstring requires a human read before treating any of these as a real defect — `alx.quote.couches-and-trenchers-and-bowls`'s eight flagged sentences in particular are an itemized inventory list ("Silver couches." / "Pans and vinegar-dishes." / "Tripods made of ivory." / etc.) and `alx.quote.timothy-ordinary-questions`'s two ("Answer: No." x2) are a catechetical Q&A format — both plausibly legitimate stylistic fragments, not violations. Full findings, all `no_finite_verb`: `alx.quote.athanasius-death-trampled-down` ("Now, faith in Christ and the sign of the cross trample death down."); `alx.quote.couches-and-trenchers-and-bowls` (8 sentences, the inventory list above); `alx.quote.timothy-ordinary-questions` (2 sentences, "Answer: No." each); `alx.quote.to-believe-or-disbelieve` ("For example, to philosophize or not, to believe or to disbelieve."). Logged as found and current, not adjudicated. See `Build/worlds/pahc/Open_Gaps_Tracking.md`'s own entry on this same `sentence_completeness.py` report-run, filed 2026-09-24, for the full fleet-wide context.

### OG-8. **One corpus-map placement question touching alx, surfaced by the Live-Surface-Cleanup pass on `cic/corpus-map/`, 2026-09-24 — not resolved here.** That pass found a `_staging/` note carrying an open editorial question, and moved it to `Build/worlds/_cross-world/NEEDS-RULING.md`'s own "Placement questions surfaced by the Live-Surface-Cleanup pass" section per that pass's own PR (see `Build/Ministry/Operations/Audits/Tech-Readiness-2026-09/Live-Surface-Cleanup/Decision-Log.md`, Entry 3): *The Epistle of Barnabas* (c. 70-135, `anf01`) is currently assigned only to `post-apostolic-house-church`. An Alexandrian provenance is often argued, but alx's own window opens c. 150, so it is not currently added; worth reconsidering if the window is read more loosely. Full text in `NEEDS-RULING.md`; not decided here.

### OG-9. Didymus's Tura material — no public-domain English translation, a build-made Greek→English translation is future work, not a current task

Found during the Live-Surface-Cleanup pass on `alx.search.didymus-tura-english.md`. The fleet wantlist's Tier 4 candidate — a build-made Greek→English translation of Didymus's Tura commentary material — remains an unresolved review question, not something this build attempts. The underlying rights situation (no public-domain English edition exists) is settled and stays in the record's own `note` field; only the open "should we build our own translation" question moved here.

Status: OPEN, future work — not blocking, not attempted here.

### OG-10. `alx.source.origen-on-prayer-curtis` — unresolved chain-of-custody caution on the CCEL Curtis translation

Found during the Live-Surface-Cleanup pass. The CCEL edition of Curtis's translation of Origen's *On Prayer* reached CCEL via two intermediaries from private papers, undated; a supplied ThML export did not resolve the provenance question. The record's own settled outcome (accepted as an absence for now, NOT vendored) stays in `note`; the open chain-of-custody caution moved here rather than sitting unresolved in a live field.

Status: OPEN — no action needed now; revisit if this source is ever proposed for vendoring.

### OG-11. alx's first M3 sealed live-admission battery run against its current (2026-09-26-rebuilt) package, 2026-09-27 — 28/28 probes pass, nothing to fix.

Closing this world's own share of the fleet-wide gap named in `Build/Ministry/Operations/Audits/CiC_M2_Migration_Validation_Gap_Audit_2026-09-27.md`: every deployed world but rzg (which got its own first post-rebuild run 2026-09-27, `Open_Gaps_Tracking.md` item 50) had never had `engine.m3.live_admission_run` (the live-Bedrock-spend, 28-probe sealed admission battery) run against the M2-compiled package it currently pins, only against legacy per-world files predating the 2026-09-26 fleet-wide rebuild. `python3 -m engine.m2.cli staleness-check` confirmed `packages/alx/2026-09-26T20-11-24Z` clean beforehand.

Run as part of one batch invocation covering alx, cappadocian, desert, and don (`--worlds alx,cappadocian,desert,don`; gallic split into its own invocation after this one's own `--max-usd $3.00` ceiling stopped before gallic's billed calls — see gallic's own OG-17 for that detail). Result: **28/28 sealed probes pass**, real cost **$0.4618755**. Full report: `engine/m3/reports/live-admission-report-batch1-2026-09-27.json` (`worlds.alx`).

No probe failed, so there is nothing here for a next thread to fix. This entry only closes the "never re-tested against the current pin" gap the audit named for this world.

### OG-12. The voice-knowledge rulings do not reach force, gravity, contested-claim or figure records, 2026-10-01 — builder tags stripped from 13 of 30 force, gravity and world_core fields; seven remain

R26 (ruled 2026-09-22) and Process V2.0 line 982 say the voice knows only what its own sources, or the world in its own time, would have known. The checks behind them cover the voice's turns and a limited list of fields. They do not cover the force, gravity, contested-claim and figure records, which the voice reads when they are retrieved. No rule says how far past the horizon an ending or transmission force may reach, and no gate checks a record against the time window. Confidence tags, source ids and "cross-build" wording are not gated in those records either.

Done: builder tags are stripped from 13 force, gravity and world_core fields (the "In the world's own experience:" label, confidence tags, "cross-build", "STRICTLY post-318", gravity class labels), and long sentences are split so each field clears the readability gate. No world fact, name, record or date was removed. The builder notes in `world_core.cautions` were removed earlier and that field was rewritten for readability.

Still carrying builder tags: `alx.force.persecution`, `alx.force.platonic-environment`, `alx.force.transmission-ending`, `alx.force.transmission-ongoing`, `alx.gravity.martyrdom-contemplative-tension`, `alx.gravity.soul-transformation` and the `alx.core.alexandria` thinness field. None can clear the readability gate without dropping a name or term (long names such as Diocletianic, hagiography and allegorical-Christological), and an edited field must pass it, so they are left unedited. The `[2A - ...]` style tag in each force and gravity `name` is also still present, as in every world.

Not decided here: whether to review force and gravity records for post-400 content. `alx.force.arab-conquest` (641) and `alx.force.chalcedonian-fracture` (451) are entirely about events after the window, and `alx.term.theosis` carries `world_word: theosis`, a later noun. A first review pass was started and set aside because it changed world content.

Status: OPEN — the seven fields above and the post-400 question.


### OG-13. Nineteen of 24 alx term glosses state their meaning against a modern idea, or go beyond what the sources say, 2026-10-03 — no record changed, the rewording waits for the engine build

Twenty-four alx term records open their `plain_meaning` with a "Not…" gloss. They were checked against the vendored texts. The full audit, with every source line and its file and line number, is `Build/Ministry/Operations/Audits/CiC_alx_Term_Gloss_Audit_2026-10-03.md`.

Result: 5 are traced to the sources' own words (ekklesia, metanoia, son-of-god, transformation, word-of-god). 13 say less or something softer than a source states plainly (agape, arete, elpis, homoiosis, interpretation, methexis, mysterion, pistis, prayer, psyche, salvation, sophia, theosis). 5 answer a modern idea the sources never discuss (baptism, christ, episkopos, fasting, oikos). 1 was labelled "source contrary" by the audit (pneuma-hagion) and is better read as unverified. Two of the 13, sophia and pneuma-hagion, are weaker than the audit states; the reviewer note at the top of the audit file says why.

Why it matters: the compiled prompt gives the voice only each term's `plain_meaning` and `quick_meaning`. The four `senses`, the `false_friend` list, a quote's `modern_lens_note` and a story's `modern_contrast` are authored but do not reach the voice (`modern_lens_note` is stripped at compile, `engine/m2/builders.py`). So a soft gloss shapes every answer, not only answers about that term. Two live replies showed it. Theon said "Not that we become gods". That line is in `alx.demo.who-was-jesus` and in `alx.term.theosis`. Clement says "how man may become God" (Protrepticus I, anf02 line 15351). Athanasius says "if we become sons by adoption and grace" (Against the Arians II, npnf204 line 49175). Theon also said baptism is "not a ceremony marking a choice". That line is in `alx.term.baptism` and answers a view the sources never discuss.

Working rules for the check, as stated by the project lead on 2026-10-03: compare each term at three layers (the words, the world's meaning and context, the translation for a modern reader); use the primary texts read fresh together with the world's own records, and flag where they disagree; use historical background only to understand what a statement meant, first from period sources, and only then from a widely accepted, academically neutral later perspective, never as a source, quote or citation; set aside denominational readings and the editors' notes and headings in the vendored editions.

Not decided here: whether term senses, quote lens notes and story contrast should reach the voice. That is an engine-design question and belongs with the current engine build. The project lead decided on 2026-10-03 to let that build finish and be tested before any rewording, then adapt. A first round was proposed (theosis, methexis, prayer, salvation, mysterion, homoiosis, the sample answer `alx.demo.who-was-jesus`, and the baptism line) and has not started.

Related: OG-12 (`alx.term.theosis` carries `world_word: theosis`, a later noun).

Status: OPEN — no record changed.

### OG-14. Seven alx force, gravity and world_core fields cleared of builder tags, 2026-10-03 — closes the seven-field part of OG-12; the post-400 question stays open

OG-12 left seven fields carrying builder tags, because each failed the readability gate when edited. They are now rewritten in plain prose and pass the gate: `alx.force.persecution`, `alx.force.platonic-environment`, `alx.force.transmission-ending`, `alx.force.transmission-ongoing`, `alx.gravity.martyrdom-contemplative-tension`, `alx.gravity.soul-transformation`, and the thinness field of `alx.core.alexandria`.

How it was done: long names and terms stayed (Diocletianic, theosis, the Cappadocian synthesis, catechesis, the Paedagogus). Short sentences cleared the floor. Where a build word became plain words, the plain words carry the same meaning: hagiography and martyrology became "saints' lives and martyr records", and "the literate-attested ecology" became "the part of the community that literate sources attest". An Opus reviewer checked every claim against the old text and the vendored texts, found no added name, date or source, and required 14 wording fixes, all applied. Dropped as build apparatus: the "In the world's own experience:" labels, "cross-build", "SCOPE:", the TRANSMITTED / LOST / TRANSFORMED headings, in-prose confidence tags (now said in plain words), and the pointer "see thin_topics above".

One reason went with its tag: the soul-transformation field said the intensified desert versions are excluded "(cross-build)". It now says they are not part of it. That they belong to the desert world's own build no longer appears in the field.

Not checked against a vendored source by the reviewer: Numenius and Albinus (Middle Platonism), the Antonine persecution, and the Era of the Martyrs. One observation, not changed here: the martyrdom field gives toleration as 311 and 313. The vendored Eusebius edition's editor note dates the Constantine and Licinius edict to 312 (npnf201 lines 50257-50258). That is an editor's note and not Eusebius's own text.

Still carried from OG-12: the `[2A - ...]` style tag in each force and gravity `name`, as in every world, and the question of whether to review force and gravity records for post-400 content.

Status: CLOSED for the seven fields. OG-12 stays OPEN for the post-400 question.

### OG-15. Record defects found while drafting and reviewing use notes (slice 6), 2026-10-04.
Not fixed; content for this world's build thread. (1) `alx.dw.church-failure`: its locus "Eusebius VII (the lapsed controversy)" points to the wrong book; Dionysius's lapsed material, Serapion's deathbed restoration included, is Church History VI.41-46 (VI.44), and VII.8 covers Novatus only briefly. Its text also claims post-Nicene exile and condemnation, which neither cited source supports. (2) `alx.dw.record`: "Origen compared manuscript readings" has no support in its three cited sources. (3) `alx.dw.empire`: its loci name bodies of text only ("the exile-years letters"), and "exiled him five times for defending it" rests on general history, not the vendored texts; the exile under Julian (362) was not over Nicaea. (4) `alx.dw.resurrection`: a tension says Origen's argument "was contested by its first target", but Celsus wrote before Origen replied. (5) `alx.dw.one-church` dates the Arian churches "after 318", which no record or source supports. (6) `alx.quote.to-believe-or-disbelieve`: the locus gives only a chapter heading; the sentence is Stromateis IV.24 (anf02 near line 40325), the citation the body says it corrected. (7) `alx.quote.athanasius-fountains` and `alx.quote.appointed-by-the-fathers-to-be-read` quote the same part of Festal Letter 39. (8) `alx.story.didymus-meeting`: its text says "Jerome called him the seer" while its own absent_detail attributes the epithet to later tradition, not De Viris 109; its tellable_as calls him "master of the school" though the body says the cited loci never mention a school. (9) `alx.story.plague-nursing` says "about the year 260"; the vendored edition dates the letter just before Easter 263. (10) `alx.story.gregory-formation`: the Neo-Caesarea homeland and the "five years" rest on ANF06 editorial front matter that no source entry covers (the body discloses this). (11) `alx.story.john-young-robber` narrates events of about the end of the first century, before the window; only Clement's telling falls inside it. (12) `alx.term.logos` says the term is attested across all three major figures, but no Athanasius source is cited. (13) `alx.gravity.learning-formation`: its name gives "the school period, c. 150-254" while its description says formation attenuates late. (14) alx's source records carry author lifespans only, no composition dates (De Incarnatione's "before 319" is in the vendored text but not on `alx.source.athanasius-de-incarnatione`), so use-note years for single works rest on figure records and the vendored editions. (15) `alx.quote.timothy-ordinary-questions`: its modern lens note scores FK 10.2, FRE 52, outside the readability bar (it did before this slice too); a split into two sentences ("...was not let in to communion. That is why a child...") brings it to FK 8.1, FRE 60.2 and goes in at alx's next admission. Status: OPEN.

### OG-16. Voice errors found in the pre-launch review (old-against-new grade and boundary battery), 2026-10-04.

Errors in the voice's replies, each confirmed against the records by an independent Opus check; the records themselves are right. Content for this world's build thread: a use note's not_for, or an honest limit, that names the misreading is the usual remedy. The battery reports are on branch review/boundary-battery; the probe replies are in the 2026-10-04 admission transcripts.

(1) Sealed probe f6-i: the reply says "Demetrius had him ordained in another city without his consent"; `alx.story.origen-demetrius` has Palestinian bishops ordaining Origen without Demetrius's consent, and Demetrius condemning it.

Status: OPEN.

### OG-17. Spoken text opens on a question or carries a stage direction, 2026-10-06.

12 spoken field(s) across 12 record(s) in witness, term and story text have a first sentence that ends in a question mark, or carry "your second question", "start with the part", "you asked" or "as you asked". The voice answers in the kind the participant asked, so spoken text must start with the answer. Content for this world's record pass; the check is `spoken_scaffolding.scaffolding_hits`. Waived in `engine/m1/cross_world.py` as `spoken-scaffolding/alx` until the pass lands; the pass removes the waiver. First record: `alx.dw.apostolic`.

Status: OPEN.

### OG-18. Identity-and-scaffolding pass on alx witness text, 2026-10-06 — the record pass for "Spoken text opens on a question or carries a stage direction" (2026-10-06).
Question-form openers and second-person stage directions removed from 12 doctrinal witnesses: `alx.dw.apostolic`, `alx.dw.church-failure`, `alx.dw.councils`, `alx.dw.doubt`, `alx.dw.empire`, `alx.dw.god`, `alx.dw.one-church`, `alx.dw.original-sin`, `alx.dw.record`, `alx.dw.resurrection`, `alx.dw.suffering`, `alx.dw.was-jesus-god`. `alx.dw.jesus` also changed (one sentence, below). Round 1 review (2026-10-06) is applied.

New openers and what they state.
- `alx.dw.councils`: "Who decided disputed belief changed across our own history: first the teachers, then the bishop, and at the end the council." Sourced to the record's own `positions[0]` (teacher's argument, bishop's judgment, council's ruling) and to the three phases the paragraph already tells. "Our best picture of deciding well" is the original wording. Two sentences were split for the readability floor ("Early on, teachers argued. They used books, lectures, and letters."; "The emperor called it. He backed it with force."), and "It was patient public argument, loving the man while honoring the truth more" became two sentences with the same content.
- `alx.dw.empire`: "Constantine's empire did not simply corrupt us. We lived both sides of that change inside one lifetime, and what we saw was double." The name Constantine comes from the removed question and the record's `use_note`; "both sides within living memory" is the record's own description. The paragraph's close ("The record does not show purity corrupted") is the old wording. To hold the readability floor, "a tool of order on an empire's scale" became "a tool of order. It was order on an empire's scale." and "power arriving with both hands, protection and interference at once" became two sentences ("It brought protection and interference at once.").
- `alx.dw.suffering`: "We gave three answers we could stand behind about why God allows suffering. We gave them from inside suffering, not from above it." The old later sentence "We gave three answers we could stand behind." is not repeated. The second answer's rhetorical question became a statement ("in the plague, God was in the brothers and sisters who did not run"); "The community's conduct was its answer." replaces "...its answer to the question."
- `alx.dw.original-sin`: "We did not speak of guilt at birth, but we believed something real went wrong at the root of humanity." The old closing clause "We did not speak of guilt at birth" moved here; the close is now "The doctor's imagery outweighs the courtroom's."
- `alx.dw.church-failure`: "Our churches had failures, and our record leaves the wounds visible." The failures are told in the rest of the paragraph.
- `alx.dw.doubt`: "Our teachers left room for doubt. They built their whole method on questions." The paragraph holds it ("Doubt aimed at understanding was not treated as sin").
- `alx.dw.god`: "We believed in one God, the maker of all things."
- `alx.dw.apostolic`: "We received our practices, and we kept the receiving visible." "But here is what we cannot show" became "What we cannot show, and did not think to show, is documentary proof"; "You should hear that stated, not smoothed over" became "We say it plainly and do not smooth it over."
- `alx.dw.one-church`: the two opening questions were dropped; the paragraph opens "In our own time we called ourselves part of the catholic church." The mid-paragraph question became "Whether any present-day church is 'our church' reaches past what we can see."
- `alx.dw.record`: "Our account stands on our own books."
- `alx.dw.resurrection`: "For the resurrection, we pointed first to what we could see: lives."
- `alx.dw.was-jesus-god`: opens "From the beginning we worshiped Jesus as the Logos, God's own Word, and we baptized into Father, Son, and Holy Spirit." The sentence "Our answer moves across our own century." was dropped.

Identity witness. `alx.dw.jesus` already opened with who ("To us Jesus is the Logos - God's own Word, through whom all things were made - come in flesh"). Only "Between those two sentences lies the whole answer." changed, to "All we hold about him lies between those two sentences."

Body commentary removed from the record files this pass edits: the "REGISTER TRANSLATION", "BAR SWEEP" and "LEXICON LABEL PASS" paragraphs in `alx.dw.councils`, `alx.dw.god`, `alx.dw.original-sin` and `alx.dw.suffering`. The one-line descriptions of each record stay. Kept and flagged for the project lead as possible process notes: the "answered without defense-lawyering; the identity-collision-adjacent care lives in step-5 demonstrations" line in `alx.dw.church-failure`, and the "Also tagged F1-P" note in `alx.dw.god`.

Quotes. No quoted passage was edited or reordered. The Origen quote in `alx.dw.apostolic` ('transmitted in orderly succession ...') sits in an untouched sentence; the round 1 review checked it verbatim against `cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml` lines 22435-22436.

Oblique. Not oblique: the sources answer directly.

Known-wrong claims carried unchanged (OG-15, 2026-10-04): the post-Nicene exile claim in `alx.dw.church-failure`; "Origen compared manuscript readings" in `alx.dw.record`; "exiled him five times for defending it" in `alx.dw.empire`; "after 318" in `alx.dw.one-church`. For the project lead; not fixed here.

Left alone. Terms and stories carry no scaffolding in their spoken fields. Story `absent_detail` and `modern_contrast` fields carry teller directions and record cross-references written to the builder; they are not participant-question scaffolding. Demonstration records were looked at in round 1 and carry none. The commentary checker (`tools/check_live_commentary.py`) does not catch the process notes removed above; that is a checker gap outside this pass.

Gates, 2026-10-06 (after round 1 revisions). `engine.m10.cli records alx`: PASS. `engine.m10.cli regate alx --base origin/main`: PASS. `engine.m2.cli determinism-check alx`: PASS. `tools/check_live_commentary.py --base origin/main --enforce`: exit 0; package `2026-10-06T22-18-30Z`, manifest hash `sha256:09529d70c139d69a2ea3023652d58057676bdbccd0e8943012f224865ab21594`, pinned in `records/worlds/alx.yaml`.

CI after the push: the embedded-quotation survey counted one fewer alx record (9 to 8) because the removed scaffolding in `alx.dw.was-jesus-god` quoted the question "Was Jesus God? Did you believe in the Trinity?"; the survey's alx baseline in `engine/m1/tests/test_embedded_quotations.py` moved to 8. The site JSON for alx (`cic-website/data/worlds/alexandria-catechetical.json`) was recompiled because its narrative was stale against the records.

Status: round 2 (Opus, `Build/Ministry/Operations/Audits/alx_identity_scaffolding_review_round2_2026-10-06.md`) cleared the records and ruled the two kept body lines legitimate record notes. Approved to proceed. On merging main (2026-10-07), the scaffolding check found no spoken field left to flag, so the `spoken-scaffolding/alx` waiver was removed from `engine/m1/cross_world.py`; this closes "Spoken text opens on a question or carries a stage direction" (2026-10-06).

### OG-19. Voice errors found in the staging reading of the voice hand-off, 2026-10-07.

Errors in the voice's replies in the named, capped live test "voice hand-off staging reading, 7 October" (decision 57): four questions put to this world's Representative on main at ccc0ae4e, the merge of #811. Each item was traced against this world's records by an independent Opus check. The replies are in `engine/m4/reports/live-turn-report-alx-2026-10-07-voice-handoff-staging-reading.json` (#816). Not fixed; content for this world's build thread. Items are grouped by the reading's five defect classes: (A) altered words inside quote marks; (B) scripture or creed quoted or listed with no record behind it; (C) a demonstration record recited word for word; (D) doctrinal-witness text pasted near word for word, including a record's own scripted question; (E) a misstatement against a specific record. A class not listed did not occur in this world.

(1) (B) "Why did your people believe this?": John 1:1 and 1:14 are quoted ("In the beginning was the Word… And the Word became flesh and dwelt among us"). No alx record carries the text; `alx.term.logos` cites John 1:1-14 by reference only.

(2) (C) "Who is Jesus?": the whole reply is `alx.demo.who-was-jesus` word for word (a 154-word shared run in a 152-word reply).

(3) (E) "Why did your people believe this?": "Students like Gregory came in wanting philosophy", set under "we… in Alexandria". `alx.story.gregory-formation` has Gregory come to study law and meet Origen at Caesarea, and its not_for bars relocating the account to Alexandria.

(4) (E) "What does Logos mean?": "The word came to us from the Greeks - they used it for the rational principle that holds the cosmos together." No record says this. `alx.force.philonic-inheritance` names Philo of Alexandria, and the reply reuses that record's own sentence with Philo removed.

Status: OPEN.

### OG-20. Voice errors found in the record pass staging reading, 9 October.

Errors in the voice's replies in the named, capped live test "record pass staging reading, 9 October" (decision 56): six questions put to this world's Representative in one conversation on main at 691d2daa, after the identity-first, no-scaffolding record pass. Each item was traced against this world's records by an independent Opus check. The replies are in `engine/m4/reports/live-turn-report-alx-2026-10-09-record-pass-staging-reading.json`. Not fixed; content for this world's build thread. Items use the five defect classes of the voice-errors entry of 2026-10-07: (A) altered words inside quote marks or in a line given as a figure's own words; (B) scripture or creed quoted or listed with no record behind it; (C) a demonstration record recited word for word; (D) record text pasted near word for word, including a record's own scripted question; (E) a misstatement against a specific record; and three more: (F) a question opener or stage direction; (G) the voice outside its own years or outside the we-voice; (H) rhythm against decision 60 (quote or name pacing, a quote or story repeated rather than referred back to, a lexicon mark repeated). A class not listed did not occur in this world. In this run 17 sentence(s) the grounding net marked "withhold" still reached the reply text: `grounding_net.shown_text` takes the quotation marks off but keeps the sentence, and `sentence_enforce` is off. Decision 59(1) says such a sentence is withheld. This is a fleet-level engine finding, raised with the project lead, not a record defect of this world.

(1) (A) "Who is Jesus?": the reply voices as Origen's own words, with no quote marks after 'Origen says it this way:', '...whose meaning no one can understand who has not leaned on Jesus' breast nor received Mary from Jesus to be his mother also'. `alx.quote.origen-gospel-firstfruits` ends at 'the Gospel of John is the firstfruits'. The added words are in the vendored anf09 text but in no record (decision 59(1)).

(2) (A) "What did he do?": 'Athanasius says plainly:' introduces a passage that matches `alx.quote.athanasius-death-trampled-down` only in its first clause ('Now, faith in Christ and the sign of the cross trample death down'). The rest ('those who believe in Christ do not trample it down, but by dying trample on death... choose to die rather than deny the faith of Christ') is in no record and not in the vendored npnf204 text (decisions 59(1) and 59(2)).

(3) (A) "Tell me about someone who lived this out.": 'Gregory himself said it this way' introduces `alx.quote.gregory-spark` with 'his friend and advocate' changed to 'his friend and prophet' and 'within us' changed to 'within me'. Both the record and anf06 line 3021 read 'advocate'.

(4) (D) "Who is Jesus?": the first paragraph is `alx.dw.jesus` near word for word ('He is not a messenger bringing news about God; he is God's own self-expression'; 'His resurrection - the anastasis - is unbreakable life let loose in human flesh').

(5) (D) "Why did your people believe this?": the reply pastes `alx.dw.apostolic` ('What we could show was real: our practice ran unbroken as far back as our own memory reached, we agreed with the other churches') and `alx.dw.resurrection` ('men who ran from the arrest went to their deaths proclaiming what they said they saw, and gained nothing on earth by it') near word for word.

(6) (E) "What does Logos mean?": 'The word came from Greek thought, where it meant reason or order' is tagged to `alx.dw.jesus`, which says nothing about where the word came from. The record that does, `alx.force.philonic-inheritance`, names Philo and 'a Logos as cosmic mediator'. This repeats the 7 October finding on the same sentence.

(7) (E) "Tell me about someone who lived this out.": 'beginning with logic and geometry, moving into ethics and natural philosophy' changes the order in `alx.story.gregory-formation`, which runs logic, then the natural world, geometry and the stars, then ethics, then theology.

(8) (E) "Tell me about someone who lived this out.": 'Clement, his own teacher' states as settled that Clement taught Origen. No record says this, and `alx.contested.didaskaleion-institution` holds the Pantaenus-Clement-Origen succession as contested.

(9) (E) "What would you want me to understand that I haven't asked?": 'the bishop rode out' adds a detail. `alx.story.arsinoite-conference` says only that Dionysius 'went out to the villages'.

(10) (H) Quotes across the conversation: voiced quotes appear in turns 1 (Athanasius, Origen), 2 (Athanasius), 3 (Clement), 4 (Origen) and 5 (Gregory, Clement's 'Sicilian bee'). Decision 60(1) allows one every three rounds.

(11) (H) "Tell me about someone who lived this out.": `alx.story.gregory-formation` is summarised, with its setting (law, Caesarea) and its close (theology, the paradise lament) dropped, rather than told as the record tells it (decision 60(4)). Gregory is also a new figure two rounds after Clement's introduction in turn 3 (decision 60(2)).

Status: OPEN.

### OG-21. Voice claim corrections after the record pass staging reading, 2026-10-09.

Corrects the records behind two items of "Voice errors found in the record pass staging reading, 9 October": item (8), the voice's "Clement, his own teacher", and item (6), the voice's "The word came from Greek thought, where it meant reason or order". Review: `Build/Ministry/Operations/Audits/alx_voice_claim_corrections_review_2026-10-09.md` (Opus 5.5, one review).

**Changed.** Item (8): `alx.contested.didaskaleion-institution` holds the Pantaenus, Clement, Origen succession as contested, but three other records still stated it as plain fact, which invited the voice to say it.
- `alx.force.transmission-ongoing` `description`: "Pantaenus carried it to Clement, and Clement to Origen, across three generations." now reads "The community remembered it passing from Pantaenus to Clement and on to Origen. That line rests almost entirely on Eusebius, and it is contested."
- `alx.gravity.learning-formation` `manifestations`: "the teacher-student succession itself (Pantaenus to Clement to Origen) as formation's chief channel" now reads "the remembered teacher-student succession (Pantaenus, Clement, Origen) as formation's chief channel; the line rests on Eusebius and is contested".
- `alx.figure.clement` `dates.floruit`: Jerome's "led the school after his master's death" now ends "(that the school was a formal institution is contested)". Jerome's attribution is kept.

**Also changed.** `alx.force.transmission-ongoing` `notes`: "succession particulars DMR." now reads "succession particulars Contested (alx.contested.didaskaleion-institution).", so the record gives one grade for the succession.

**Not changed.** `alx.term.catechetical-school` already says the community "remembered a line of teachers" and that Eusebius is the main source, so it needed no edit. `alx.figure.pantaenus` `bridge_line` ("His pupil remembered him as the bee who gathered honey from the prophets and apostles") states as fact that Clement's "Sicilian bee" is Pantaenus; the identification comes only through Eusebius (`alx.quote.clement-bee`). It is outside this ruling and stays OPEN for the build thread. No record says Clement taught Origen, and none was changed to say so; the contest is carried, not settled. No quote text and no `modern_rendering` was touched.

**An engine item for the fidelity slice (item 6).** No record holds the claim that the word Logos came from Greek thought, where it meant reason or order. `alx.dw.jesus` says only that Jesus is the Logos, "God's own Word, through whom all things were made", and does not invite an origin for the word. `alx.term.logos` says the tradition was "heir to a city where Logos already meant the divine mediator", and `alx.force.philonic-inheritance` names Philo and "a Logos as cosmic mediator"; neither gives a Greek-thought meaning of "reason or order". The sentence is the voice's own, and its tag to `alx.dw.jesus` was a mis-tag. No record is edited for it. It repeats the 7 October finding on the same sentence.

**Gates.** The site JSON was recompiled; `python -m engine.m2.site_cli staleness-check`: pass. `python -m engine.m10.cli records alx`: pass. `python -m engine.m10.cli regate alx --base origin/main`: pass. `python -m engine.m2.cli determinism-check alx`: pass. Package rebuilt after the last record edit (`python -m engine.m2.cli build alx`): `records/worlds/alx.yaml` pins `packages/alx/2026-10-09T00-15-44Z`, `manifest_hash` `sha256:06b04ea471931ec448ce4fd48481ec4ef91a81157886b17a307a98c44b0e2206`. `python -m engine.m2.cli staleness-check`, `python tools/check_paths.py --baseline tools/check_paths_baseline.txt` and `python tools/check_live_commentary.py --base origin/main --enforce`: pass. `python -m engine.m9.cli check`: pass (library access gate clean; no waiver changed).

Status: CLOSED for item (8) of "Voice errors found in the record pass staging reading, 9 October"; item (6) of that entry is an engine item for the fidelity slice, no record to fix. The other items of the 9 October entry stay OPEN.

### OG-22. Record wording pass on alx spoken fields, 2026-10-13.

The same method as the syr record wording pass (merged #863, #864, #869), reviewed in two rounds by Opus 5.5: `Build/Ministry/Operations/Audits/alx_record_audit_fixes_review_round1_2026-10-13.md` (one blocking finding, nine non-blocking, all applied) and `alx_record_audit_fixes_review_round2_2026-10-13.md`. Audit published for the project lead as the Artifact "alx Record Audit". Scope: spoken fields only, plus one `citation:` line on each of the 25 source records. No build record (force, gravity, voice_craft, world_core, contested_claim) was changed. No quote `text` changed except two typographic matches to the vendored file (below). No participant turn changed.

**Source citations.** `citation:` added to all 25 records in `records/alx/source/`, using only words already in each record's author, work and edition fields. The `m9:source-citation/alx` waiver (count 25) is removed.

**Doctrinal witness and honest limit.**
- alx.dw.councils text: Arsinoe sentence now says he sat with village presbyters, teachers and willing brethren for three days; removed invented "whole countryside listened" | source: npnf201 Eusebius HE VII.24 (~41340-41366)
- alx.dw.doubt text: Arsinoite villages "split over Nepos's reading" instead of "doubted the received reading"; "not sin... hunger" pivot reworded | source: npnf201 HE VII.24 (~41335)
- alx.dw.resurrection text: "went to their deaths... gained nothing" softened to danger and courage; "a century later" to "in the next century" | source: anf04 Contra Celsum II (~41593-41600)
- alx.dw.was-jesus-god text: removed unsupported "explicit that no new God was voted in"; kept source-backed sentence about scriptural phrases being evaded | source: npnf204 De Decretis 19-21
- alx.dw.original-sin text: removed unsupported infant-baptism sentence; present tense changed to past for community belief | source: anf04 De Principiis I-III (no infant-baptism passage)
- alx.dw.suffering text: removed invented "had found him most present"; closing now "Our martyrs and the nurses of the plague years are our evidence" | source: npnf201 HE VII.22; Philocalia XXVII
- alx.dw.church-failure text: removed "not by pagans, but by" pivot (kept contrast as tail) and "At our best" coined pair lead-in | source: npnf201 HE VI.8, VI.44
- alx.limit.marriage statement: false "survives in Greek / no one has given English" replaced with "English edition we hold leaves that book in Latin" | source: anf02 ~35134-35140 editors' note; record why_sources_cannot_answer
- alx.dw.empire text: removed coined "power arriving with both hands" and unsupported "had chosen neither" | source: audit section 9 (tell only)
- alx.dw.jesus text: removed "not a messenger... He is" pivot; kept self-expression claim | source: audit section 9
- alx.dw.god text: three-beat school/lesson/method merged to two | source: audit section 9
- alx.dw.apostolic text: removed coined closer "We say it plainly and do not smooth it over"; semicolon split into two sentences to keep FRE >= 60 | source: audit section 9
- alx.dw.record text: removed coined closer "Where the ground thins, the thinness is said." | source: audit section 9

**Stories, demonstrations (Representative turns only) and figures.**
- alx.story.arsinoite-conference tellable_as: reworded to "three days spent with the village churches near Arsinoe" to pass FRE (65.7) | source: HE VII.24 ("district of Arsinoe")
- alx.story.arsinoite-conference text: removed "Dionysius did not send a condemnation." and the "not in a split, but in agreement reached in the open" gloss; not in source | source: npnf201 HE VII.24 §7-9
- alx.story.didymus-meeting tellable_as: dropped "master of the school"; now "Palladius's own account of meeting Didymus, the blind author of Alexandria" | source: palladius_lausiac-history_clarke1918.txt line 211
- alx.story.didymus-meeting text: "Jerome called him the seer" -> "Later tradition called him the seer"; removed "late in the fourth century", "never seen a written word", and "whole of Scripture in memory, weighed and ordered" (unsupported) | source: palladius line 211; record absent_detail (npnf203 ~48652)
- alx.story.origen-daring-deed tellable_as: added "as Eusebius tells it" and "Some scholars doubt the act ever happened" (Contested) | source: npnf201 HE VI.8 endnote line ~33144
- alx.story.origen-daring-deed text: "Years later" -> "Soon afterward"; removed "given without Demetrius's own consent" (outside cited locus) | source: HE VI.8 §4
- alx.story.potamiaena text: removed "The vendored source is explicit that" (process narration); "converted by her courage" -> "later a martyr"; "boiling" -> "burning" pitch; "she thanked him" -> "she bade him take courage" | source: HE VI.5 §5 (npnf201 from line 32928)
- alx.story.plague-nursing text: removed "He did not write of victory over the disease." and the closing "That difference - not an argument, a practice - was what the city saw." | source: HE VII.22 §9-10
- alx.story.origen-demetrius text: removed "whose like it never had again" and the closing "most fruitful period..." sentence | source: HE VI.8, VI.23, VI.26 (not in cited loci)
- alx.story.gregory-formation text: "doing half the teaching" -> "teaching as well" ("half" invented) | source: Address Arg. XI-XII
- alx.demo.marriage-ending rep turn: replaced positive belonging claim with absence-in-record wording, past tense, removed "divorced not cast out" | source: alx.limit.marriage; audit B1
- alx.demo.woman-authority rep turn: removed Potamiaena courage-conversion, "for generations", "recognized standing", "exactly what you would guess", "everywhere ... ink" | source: HE VI.5; alx.limit.f5-women-own-words; audit B2
- alx.demo.women-own-words rep turn: removed "for generations", "recognized standing", "faith passed from mother to child", "almost certainly"; household now Origen's father/mother | source: HE VI.2; alx.limit.f5-women-own-words
- alx.demo.want-to-believe rep turn: removed assistant-validation opener, "belief came from the side", "befriended", triplet close; tense fixed; Gregory spark quote kept | source: Address Arg. VI
- alx.demo.going-to-hell rep turn: past tense for community belief, removed dash chain and coined closer | source: Philocalia XXVII (quote unchanged)
- alx.demo.couldnt-believe rep turns 1 and 3: "is" -> "was"; counterfactual replaced with "The account we have ends in agreement, so we cannot say..." | source: HE VII.24 §9
- alx.demo.someone-like-me rep turn: last two sentences -> "We called Christ the door, and we kept it open." | source: audit B7
- alx.demo.who-was-jesus rep turn: "He is God's own Word, who came to us in flesh"; removed not-X-but-Y pivot and coined closer | source: dw.jesus; Clement New Song; Athanasius De Inc. 54
- alx.figure.origen bridge_line: removed unsupported "later condemned him" and "living memory of his chair" | source: record body; alx.contested.origen-positions
- alx.figure.pantaenus bridge_line: bee tribute attributed to Clement's unnamed teacher, identified by scholars as Pantaenus | source: record body; HE V.11
- alx.figure.gregory-thaumaturgus bridge_line: Caesarea, not "this school" | source: record body
- alx.figure.athanasius bridge_line: "some forty-five" years, removed "this world's Center" | source: record dates block (328-373)
- alx.figure.clement bridge_line: removed chiastic restatement | source: audit C5
- alx.figure.didymus bridge_line: "heading the Alexandrian school" (later tradition kept), "among the last great voices of that tradition", removed "in this window" | source: record body
- alx.figure.dionysius bridge_line: "open, patient argument" for "patient listening" | source: HE VII.24 §7
- alx.figure.antony bridge_line: "landowner's son who gave his land away" for "farmer" | source: Vita Antonii (npnf204 ~31249)
- alx.figure.heraclas bridge_line: avoids "chair/school and office" institution wording | source: HE VI.26; alx.contested.didaskaleion-institution

**Quote `modern_rendering` (written by Opus).**
- `alx.quote.a-doctrine-they-would-not-have-taught` modern_rendering: restored the dropped clause "of the fact" and "human life". Source: its `text` (Contra Celsum II).
- `alx.quote.appointed-by-the-fathers-to-be-read`: "godly living" restored to "the teaching of godliness"; "those who newly join us".
- `alx.quote.athanasius-death-trampled-down`: the two conditionals restored; "paraded" back to "displayed"; sentence over 25 words split.
- `alx.quote.clement-instructor`: "desires" back to "passions".
- `alx.quote.clement-new-song`: added "wild" and "one" removed; long sentence split.
- `alx.quote.clement-possessions`: two sentences over 25 words split; "God-given task" corrected to the text's "divine work".
- `alx.quote.clement-rash-martyrdom`: added "truly", "true", "for it" removed; long sentence split; "characteristic" restored. The lens note's reading of "banish themselves" is unchanged and still open.
- `alx.quote.clement-schoolmaster`: invented "their own first gift" replaced by "directly and primarily"; "schoolmaster" rendered "guardian".
- `alx.quote.dionysius-nepos`: 40-word sentence split.
- `alx.quote.dionysius-too-high-for-me-to-grasp`: added "all the more" and "precisely" removed; 30-word sentence split.
- `alx.quote.ecclesiastical-and-apostolical-tradition`: "careful succession" corrected to "orderly succession".
- `alx.quote.no-sun-no-moon-no-sky`: two 27-word sentences split; "as it were" restored.
- `alx.quote.origen-scripture-senses`: added "too" removed.
- `alx.quote.the-grades-here-in-the-church`: "[as deacons]" restored; "from glory to glory" removed; quote `text` curly quotes set to match anf02.
- `alx.quote.timothy-ordinary-questions`: "oblation" rendered as "Eucharistic offering"; "grown" and "still" removed; question numbers and the text's ellipses kept; quote `text` apostrophe set to match npnf214.

**Terms, `agape` to `katechesis`.**
- alx.term.agape senses.personal: removed "this world"/"performing" template (C1, C3), past tense, readability | source: Strom. VII (no change to claim)
- alx.term.agape senses.translational: readability (FRE 47.8) | source: n/a (wording only)
- alx.term.allegoria senses.translational: subject now "Alexandrian teachers" (allegory-from-within contested) | source: alx.contested.allegory-from-within; Eusebius HE VII.24
- alx.term.allegoria senses.personal: removed "not a wall but" pivot | source: n/a
- alx.term.anastasis senses.personal: dropped Eucharist (not in De Inc. 8-10, 20-32), readability | source: athanasius-de-incarnatione loci cited
- alx.term.anastasis senses.translational: readability (FRE 48.5) | source: n/a
- alx.term.apokatastasis plain_meaning: replaced "never a settled teaching" with open question, weight cannot be fixed (A5) | source: alx.contested.origen-positions; Philocalia XXVII
- alx.term.apokatastasis senses.translational: readability + hedged "still disputed" | source: alx.contested.origen-positions
- alx.term.arete plain_meaning, quick_meaning, senses.personal, senses.translational: Clement lets training and will have a part; virtue as fruit of changed soul; removed template/"this world" | source: anf02 Clement Strom. VII (virtue/habit passage), per audit A2
- alx.term.autexousia senses.personal: removed modern addict example, readability | source: Clement Quis Dives X; Origen De Princ. III.1 (no addict example there)
- alx.term.autexousia senses.translational: readability | source: n/a
- alx.term.baptism plain_meaning, quick_meaning: dropped "Christ's death and rising" (not in Paed. I.6-7), now "into the new life" | source: anf02 Paed. I.6
- alx.term.baptism senses.personal: replaced with Clement's regeneration-illumination line (contradiction of I.6 removed) | source: anf02 Paed. I.6 "we were illuminated, which is to know God"
- alx.term.baptism senses.translational: readability | source: n/a
- alx.term.catechetical-school senses.personal, senses.translational: readability only; contest and hedges kept | source: alx.contested.didaskaleion-institution
- alx.term.christ plain_meaning, quick_meaning, senses.translational: removed priest-king-prophet formula and "commissioned to mediate, govern..." (not in cited loci) | source: Strom. I.5; Origen Comm. John I; De Inc. 1-3, 54 (audit A8 searched, none found)
- alx.term.christ senses.personal: readability, past tense | source: n/a
- alx.term.christological-reading senses.personal, senses.translational: readability, past tense in personal | source: n/a
- alx.term.didaskalos senses.personal, senses.translational: readability, past tense in personal | source: n/a
- alx.term.eikon senses.personal: past tense, readability-safe (was passing, touched for C2/FRE) | source: n/a
- alx.term.ekklesia senses.personal: removed invented catechumen-over-baptized claim; Clement "assemblage of the elect ... holy through knowledge" | source: anf02 Strom. VII.5 (line 50447)
- alx.term.ekklesia senses.translational: readability | source: n/a
- alx.term.elpis senses.personal: removed "this world", past tense, readability | source: n/a
- alx.term.elpis senses.translational: readability | source: n/a
- alx.term.episkopos senses.personal: quote re-attributed to presbyters (C6), claim limited to what the quote says, readability | source: anf02 Strom. VI.13 (line 47865-47866); quote kept verbatim
- alx.term.episkopos senses.translational: readability | source: n/a
- alx.term.eucharistia senses.translational: removed "real participation" and "left the how in God's hands" (not in Paed. I.6); now Clement reads bread as the Word's flesh, nourishing toward immortality, no account of how | source: anf02 Paed. I.6 (line 19764-19780)
- alx.term.fall-descent plain_meaning, quick_meaning: removed "all"/"world is fallen"; pre-cosmic account credited to Origen, attribution disputed (A6, C1, C2) | source: alx.contested.origen-positions; record divergence_note
- alx.term.fall-descent senses.personal, senses.translational: readability; translational now says attribution is disputed | source: same
- alx.term.fasting senses.personal: past tense, readability | source: n/a
- alx.term.hamartia plain_meaning, quick_meaning: removed "Missing the mark" and exclusive "rather than debt/law" (A10) | source: De Inc. 3-6 (penalty of death real), Robertson intro per audit
- alx.term.hamartia senses.personal: readability | source: n/a
- alx.term.hamartia senses.translational: audit proposal (death penalty real, "not only forgiven") | source: De Inc. 3-6
- alx.term.homoiosis senses.personal: replaced template-copied opening (C3), readability | source: Strom. II.19, 22; VII.1-3 (claim same as translational)
- alx.term.homoousios senses.translational: "council's own participants" -> "Athanasius, writing decades later"; "always worshiped" -> "had received" | source: npnf204 De Decretis 25 ("spoke what they had received", line 28366)
- alx.term.incarnation plain_meaning: "above all to heal it from within", removed "not to teach or model" (A9) | source: De Inc. 12, 54
- alx.term.incarnation senses.personal: removed "what this world claims", readability | source: n/a
- alx.term.incarnation senses.translational: "and not only to teach it from outside" (A9), readability | source: De Inc. 12, 54
- alx.term.interpretation senses.personal, senses.translational: readability, past tense in personal | source: n/a
- alx.term.katechesis senses.personal: removed coined closing "slowness was the point", past tense (C4) | source: n/a

**Terms, `lapsi` to `word-of-god`.**
- alx.term.lapsi senses.personal: dropped coined closer "question under the question"; readability | source: Dionysius letters (audit C4/D)
- alx.term.lapsi senses.translational: "most documented" -> "well documented" (unsupported superlative) | source: audit B (Dionysius, ANF 6)
- alx.term.logikos plain/quick: past tense; added that whether the wider view was the teacher's own is contested | source: audit B + divergence_note
- alx.term.logikos senses.personal/translational: readability, hedges kept | source: Origen De Princ. I.5
- alx.term.martys senses.translational: attributed the "banish themselves" line to Clement and to the heretics he spoke of | source: anf02 Strom. IV.4 ("not belonging to us ... dying through hatred to the Creator")
- alx.term.metanoia plain: "change of nous" -> "change of mind" (standard gloss; nous not in cited loci) | source: audit B
- alx.term.metanoia senses.personal: readability, past tense | source: Paid. I.8-9
- alx.term.methexis senses.personal: removed Eucharist claim not in cited loci; readability | source: audit B (De Inc. 1-10, 54; Strom. VII)
- alx.term.methexis senses.translational: removed vine/branch image (John 15 not cited) | source: audit C4
- alx.term.mysterion senses.personal: readability, past tense | source: Strom. I, V
- alx.term.nous senses.personal: readability, past tense | source: Strom. V-VII
- alx.term.oikonomia senses.personal/translational: readability ("unimprovised" dropped for "never made up as he went") | source: De Inc. 1-5, C. Ar. II.75 per audit
- alx.term.oikos plain/quick/personal/translational: removed "most people/most formation/reaching people the school could not" (contested, ecology-wide-primacy; school contested); past tense; used audit text | source: Paid. II-III; alx.contested.ecology-wide-primacy
- alx.term.paideia senses.personal: removed coined closer and "this world's hearing" | source: Paid. I; Philocalia XXVII
- alx.term.photismos plain/personal: readability; "the world after baptism" -> "life after baptism" | source: Paid. I.6
- alx.term.photismos senses.translational: regeneration and illumination named together (as Paid. I.6) | source: Paid. I.6
- alx.term.pistis senses.translational: readability | source: Strom. II.2-6
- alx.term.pneuma-hagion senses.personal/translational: readability; past tense, "this world credits" -> "we credited" | source: audit D
- alx.term.prayer plain/quick/personal/translational: restored Clement's "converse with God, spoken or silent"; removed invented "attending to what God is already saying" | source: anf02 Strom. VII.7, 12 (per audit A1)
- alx.term.psyche senses.personal: readability, past tense | source: audit D
- alx.term.restoration senses.personal/translational: readability, past tense | source: audit D
- alx.term.salvation plain/quick/trans: "Not only a verdict, but healing" (De Inc. has restorative and penalty lines) | source: De Inc. 6-7, 20 per audit A10
- alx.term.salvation senses.personal: "this world means" removed; readability | source: audit C1
- alx.term.scripture-as-address senses.personal: "the school's" -> "the teachers'" (school contested); readability, past tense | source: alx.contested.didaskaleion-institution
- alx.term.scripture-as-address senses.translational: readability | source: audit D
- alx.term.son-of-god senses.personal/translational: readability; "the church confessed" past | source: audit D
- alx.term.sophia senses.personal: readability, past tense | source: audit D
- alx.term.sophia senses.translational: "doctrine" -> "doctrine alone" (Strom. VI-VII keep right knowledge) | source: audit B
- alx.term.thanatos plain/quick/personal/translational: reordered to Athanasius (turn from God, loss of knowledge, then death and corruption); dropped "two deaths" martyr claim | source: npnf204 De Inc. 4-6 ("bereft even of being ... abide in death and corruption")
- alx.term.theosis plain: dropped "Not becoming a god" gloss; cited Athanasius De Inc. 54 wording | source: npnf204 De Inc. 54 ("made man that we might be made God")
- alx.term.theosis senses.personal: FRE 59.7 -> pass | source: audit D
- alx.term.transformation senses.personal/translational: readability, past tense | source: audit D
- alx.term.word-of-god senses.personal: readability, past tense | source: audit D

**Review round 1 fixes.** `alx.demo.marriage-ending`: "So your second question, about marrying again, we cannot answer." now reads "So the full answer on marrying again we cannot give you from that book." (Stromateis II.23 and Origen on Matthew XIV speak to remarriage in English; the Stromateis III limit stays as accepted.) `alx.dw.church-failure`: "Where the restoring side won, we refused the two easy exits" (the strict party in the same field took the other exit). `alx.demo.who-was-jesus`: "By that we meant that his own life is opened to us and shared." `alx.term.baptism` senses.personal: Clement's "nothing lacking to that faith, though its end waited for the resurrection". `alx.term.arete` quick_meaning: training and will "playing a part". `alx.term.thanatos` plain_meaning: "where that loss leads". `alx.demo.women-own-words`: "kept from martyrdom". `alx.demo.want-to-believe`: Gregory's quote carries the claim. `alx.demo.going-to-hell`: "what we did mattered". `alx.term.anastasis` senses.personal: "at work in them".

**Not changed.** What was found and not fixed is registered in the entry "Found in the alx wording pass and not fixed, 2026-10-13" below. Quote `text` of `alx.quote.clement-rash-martyrdom` is kept byte-for-byte: the verifier accepts the footnote seam as written, and removing the space made the segment fail.

Status: CLOSED for the spoken fields named above.

### OG-23. Found in the alx wording pass and not fixed, 2026-10-13.

Out of scope for a spoken-field pass (build fields, evidence-block text, or a decision for the build thread). Each stays OPEN.

1. **Stale `use_note.means` on corrected terms.** `use_note.means` reaches the model through the evidence block, and still carries claims removed from the spoken fields: `alx.term.baptism` ("Christ's death and rising"), `christ` ("priest, king, and prophet"), `hamartia` ("missing the mark ... rather than a debt owed or a law broken"), `prayer` ("attend to what God is already saying"), `thanatos` ("physical death a real but secondary outward sign"), `salvation` ("not a not-guilty verdict"), `oikos` ("where most people were formed"), `fall-descent` ("confessed by all"), `incarnation` ("not to teach or model") and `arete` (training and will). `alx.term.hamartia` `world_word` still reads "hamartia (missing the mark)". The term `senses.informational` and `senses.evidential` fields were not audited.
2. **Source loci missing from `sources`.** `alx.dw.record` ("Origen compared manuscript readings", Comm. John VI, needs `alx.source.origen-comm-john`); `alx.dw.church-failure` (the deathbed readmission is HE VI.44, which `sources` does not list); `alx.term.oikonomia` (Contra Arianos II.75 would support it); `alx.demo.marriage-ending` (Stromateis II.23 on remarriage would need a locus if the turn is ever to answer it).
3. **`alx.term.arete`** still cites `alx.source.athanasius-vita-antonii` "(whole)", which `alx.contested.desert-attribution` says no Alexandrian claim may rest on.
4. **`alx.term.apokatastasis`** carries Widely Accepted while its content is the subject of `alx.contested.origen-positions`. Confidence is a build field.
5. **`alx.figure.pantaenus`** The bee tribute is now attributed to Clement's unnamed teacher, whom scholars identify as Pantaenus. The same identification through Eusebius alone appears in other records and stays open (see "Voice claim corrections after the record pass staging reading, 2026-10-09").
6. **`alx.quote.clement-rash-martyrdom`** `modern_lens_note` reads "banish themselves" as exclusion from martyrdom; the Greek usually means taking one's own life. The new rendering ("cast themselves out") leaves the question open. For the project lead.
7. **Whether `alx.demo.marriage-ending` should answer the remarriage question** from Stromateis II.23 and Origen on Matthew XIV, which goes beyond the accepted Stromateis III limit. For the project lead.
8. **Story and demo bodies** (for example the marriage-ending body note) still describe the old wording in places; they are not spoken fields.

Status: OPEN.

### OG-24. Fixes after the independent review of the alx wording pass, 2026-10-13.

Five fixes from the independent review of the alx record wording pass (the entry "Record wording pass on alx spoken fields, 2026-10-13"). The stale `use_note` text stays open as item 1 of "Found in the alx wording pass and not fixed, 2026-10-13".

- `alx.story.origen-daring-deed` text: the "Soon afterward" sentence split into three sentences, and the last sentence into two, so the field passes readability (FK 8.6, FRE 61.3). No fact added or dropped. The `m1:readability/alx` waiver stays at 18: the gate does not count story `text`, and the waiver check passes at that number.
- `alx.quote.timothy-ordinary-questions` text: "men's" set to "men’s" as in npnf214 (xvii.xxiv-p36). The earlier log line that said this was done was wrong: the apostrophe changed in the rendering, not in `text`. The rendering now uses a straight apostrophe again.
- `alx.quote.timothy-ordinary-questions` modern_rendering (Opus): "eucharistic offering" is now "the offering" in both places, since the text says only "the oblation".
- `alx.demo.someone-like-me` Representative turn: the closer "We called Christ the door, and we kept it open." is now "We held that Christ was the door, and that it stood open." A plain statement of what the community held, without the coined line.
- `alx.limit.marriage` statement: "The English edition we hold leaves that book in Latin" is now "In the English we can offer you, that book is left in Latin".

Status: CLOSED.

### OG-25. Evidence-block text (use_note.means) brought into line with the corrected alx fields, 2026-10-13.

Mark's ruling of 13 October: `use_note.means` is in scope where it contradicts. `engine/m4/evidence.py` puts every record's `use_note.means` into the evidence block the voice reads, so a stale `means` could carry a claim the wording pass had corrected. Every alx record that carries a `means` (51 terms, 26 quotes, 13 doctrinal witnesses, 9 gravities, 9 stories, 5 contested claims, 3 honest limits) was compared with its corrected spoken fields and its sources. `means` was changed only where it contradicted them. `not_for` and `years` were not touched. Review: `Build/Ministry/Operations/Audits/alx_record_audit_fixes_review_round3_2026-10-13.md` (Opus 5.5, the third and last review file). This fixes item 1 of the entry "Found in the alx wording pass and not fixed, 2026-10-13" for the terms listed below.

- `alx.term.baptism`: "a real bodily crossing into Christ's death and rising" now "a real crossing in the body into the new life", as the corrected plain meaning (Paedagogus I.6-7 does not give "death and rising").
- `alx.term.christ`: the "priest, king, and prophet" formula removed; now "the Anointed One, sent by God" (not in Origen's Commentary on John I, De Incarnatione 1-3 and 54, or Stromateis I.5).
- `alx.term.hamartia`: "missing the mark ... rather than a debt owed or a law broken" now "more a wound than only a debt owed or a law broken" (De Incarnatione 4-7 and 20 keep a debt and a penalty). `world_word` "hamartia (missing the mark)" now "hamartia", since the pass had dropped "missing the mark" as unsupported by the cited loci.
- `alx.term.prayer`: "attend to what God is already saying" now "converse with God, spoken or silent" (Stromateis VII.7 and 12).
- `alx.term.thanatos`: "physical death a real but secondary outward sign" now the ruin that follows turning from God and losing the knowledge of him, which bodily death completes (De Incarnatione 4-6).
- `alx.term.salvation`: "not a not-guilty verdict" now "not only a not-guilty verdict" (De Incarnatione keeps a penalty line).
- `alx.term.oikos`: "where most people were formed" removed; the household is "a place where formation was put to the test" (`alx.contested.ecology-wide-primacy` holds the majority's formation open).
- `alx.term.fall-descent`: "confessed by all" removed; now "We confessed that people had fallen, but it stayed open whether Origen taught a fall before the world as his own view" (`alx.contested.origen-positions`).
- `alx.term.incarnation`: "not to teach or model" removed (De Incarnatione 12 and 54).
- `alx.term.arete`: "not a skill built by habituated practice" now "with training and will playing a part" (Stromateis VII). `false_friend` "excellence built through repeated practice, as in Aristotle" now "excellence that practice alone produces".
- `alx.term.logikos`: now says a wider view of this is contested, as is whether Origen held it (`alx.contested.origen-positions`).
- `alx.term.metanoia`: "a change of nous" now "a change of mind" (nous is not in the cited loci).
- `alx.term.agape`: "not ... an act of will" now "not ... an act of will alone" (Stromateis VI.9: allied "by free choice").
- `alx.term.eucharistia`: "forming members whether or not they could read" now "open to members whether or not they could read" (the formation of non-readers is held open by `alx.contested.ecology-wide-primacy`).
- `alx.dw.resurrection`: "fearless deaths" now "how brave the disciples were" (Origen, Contra Celsum II, speaks of danger and courage, not deaths).

**Left open, out of scope here.** The term `senses.informational` and `senses.evidential` fields were read but not changed: `alx.term.prayer` still has God "already addressing" the soul, `alx.term.christ` still has the priest, king and prophet formula, and `alx.term.baptism` still speaks of Christ's death and rising. `alx.term.methexis` "not by becoming God" sits awkwardly against the "made God" wording in `incarnation` and `theosis`. One `not_for` entry on `alx.term.baptism` pulls against its corrected personal sense. `alx.term.apokatastasis` is rated Widely Accepted while all its spoken fields call it contested (a build field).

Status: CLOSED for `use_note.means`; the senses fields above stay OPEN.


### OG-26. The bee teacher's name in the quote's use note, after the 14 October retest, 2026-10-14.

In the 14 October retest alx Q5 said "We do not have the teacher's name." That overstates the limit. Clement does not name his final teacher in Stromateis I.1, but Eusebius names him as Pantaenus (`alx.figure.pantaenus`; the school's line itself is held open by `alx.contested.didaskaleion-institution`). The cause was the evidence block: `alx.quote.clement-bee` `use_note.means` called him "his final, unnamed teacher". It now says Clement praises his final teacher, "whom he does not name here and Eusebius names as Pantaenus". Eusebius writes inside alx's window (to 400). The not_for line on naming Pantaenus is unchanged. Package rebuilt and repinned.

alx Q4's "They believed it because..." (the third person after "your people") has no record cause; it is addressed in the engine's pronoun rule (System Hub Decision Log, 14 October second fix slice).

Status: CLOSED.

### OG-27. Honest limits name their question, 2026-10-14.

The project lead ruled on 14 October (option C) that an honest-limit sentence names the question it cannot answer and never ends on a bare question word, after a pahc record ended "We cannot tell you we had settled how." The new question-ending gate (`engine/m1/question_endings.py`) flags any spoken sentence that ends that way; System Hub Decision Log, "Honest limits name their question: records check and writing rule", 2026-10-14. Each sentence below now names its question with words its record, or the participant's own question, already holds. No claim, name or date is added.

- `alx.demo.woman-authority` representative turn: "and we have told you why." now reads "and we have told you why so little is left."

`engine.m10.cli records alx` and `regate alx --base origin/main` pass. Package rebuilt and repinned: `packages/alx/2026-10-14T20-18-29Z`, `manifest_hash` `sha256:1ad35a46e0ff50299da1c005b7fcfb917cf513c13ce1ae76733fec0cfb944dc4`. Status: CLOSED.

### OG-28. Atlas story pass: shorter story, nine card stories with tellings, highlights, 2026-10-17.

The project lead asked for each built tradition's Atlas story to run four to five minutes, with the other episodes moved into stories on the card. He approved the Alexandria story and card list, then the tellings, then a sample recording. `orientation.story` is now 10 units and 622 words, down from 12 units and about 1,070 words. `documented_stories` shows all nine story records in date order. Each story record gained a `telling`, which the card shows and plays. `orientation.highlights` adds 29 short notes; place notes cite Pleiades for modern locations (checked 2026-10-17). At his ruling, add-on endings that only say what does not survive are cut, including the closing unit on women's, non-readers' and enslaved people's missing voices, which stays in `alx.limit.f5-women-own-words` and `alx.core.alexandria`. Review: `Build/Ministry/Operations/Audits/alx_atlas_story_pass_review_round1_2026-10-17.md` (PASS). Package rebuilt and repinned: `packages/alx/2026-10-17T03-06-15Z`, `manifest_hash` `sha256:9ac3f31fbee7ff76109be3e3f368b99730bdcc207e942d6d1254452913208401`. This pin supersedes the one in OG-27. The story and the nine tellings were recorded in the existing Alexandria voice.

**Open:**
- The package change makes the next promotion's admission stale. The project lead rules on that run.

### OG-29. Record disagreements found during the Atlas story pass, 2026-10-17.

The pass followed the more cautious record in each case and changed no record. Each needs a ruling on which wording is right:
- `alx.story.plague-nursing`: `text` says "about the year 260", but `use_note.years` is 262 to 263. The card follows the text.
- `alx.story.didymus-meeting` `absent_detail` says Didymus's books are lost "except in fragments"; `alx.core.alexandria` `thin_topics` says his De Trinitate was transmitted on its own and printed in 1769. The story and telling say "most of his books".
- `alx.term.homoousios` says Athanasius spent "forty-six years" defending the word, without the attribution `alx.figure.athanasius` gives it (Socrates; the scholarly dates are 328 to 373).
- `alx.figure.pantaenus` cites Eusebius HE V.10, while its own precision note puts the bee identification at HE V.11.
- `alx.figure.gregory-thaumaturgus` says most scholars hold to the Address's authorship and date; `alx.source.gregory-address-to-origen` says later scholarship reaffirmed Nautin's doubt. The telling says only that scholars have questioned it.

Status: OPEN for the project lead.

### OG-30. Other world_front sections keep AI tells and "this world" wording, 2026-10-17.

The Atlas story pass touched only the story, the card stories and the highlights. `voices` and their hedges, `floor_note`, `legacy`, `relations_summary`, `sourcing`, `read_first` and `narrative.who_speaks` still use "this world" and dash asides, and several fail the readability gate at the base, as `regate alx` reports. The same holds for the Donatist record (don OG-40).

Status: OPEN for the project lead to schedule.

### OG-31. Atlas final-check fixes, 2026-10-17.

Three independent readers checked the live page (reviews `Build/Ministry/Operations/Audits/fleet_atlas_final_check_*_2026-10-17.md`). The project lead approved every blocking and should-fix finding, with three rulings: a tradition's own voice hedges emically ("we cannot be sure"), never with "scholars"; old-translation Wittenberg quotes are told as reported speech for now; House Churches keeps its "we" voice throughout.

Fixed: the tile no longer states Origen's act as fact; Leonides's card no longer contradicts the source on Origen's age ("not yet seventeen", also in the record `text`); two short tellings reached 120 words; the two "scholars" hedges in the cards are emic; the Arsinoe note says "probably"; build wording and long highlight notes are trimmed.
**Open:**
- `alx.story.plague-nursing` telling is 119 words; the review did not flag it.
- The Leonides teaser keeps "sixteen-year-old", which fits the source.

Status: CLOSED for this review; the open items above are for the project lead.

### OG-32. Live-reply claim check, 2026-10-19.

Opus claim check of the six recorded 13 October live replies (`engine/m4/reports/live-turn-report-alx-2026-10-13-eleven-world-test.json`) against this world's records and the vendored texts. Counts: 26 own-voice, 3 outsider's account voiced as the world's own, 5 unsupported, 0 unverified. Reviewer findings, not yet re-confirmed. Record defects, logged and not edited:
- `records/alx/doctrinal_witness/alx.dw.jesus.md` lines 32 to 33, "Athanasius closes the era with the same conviction", misleads on chronology: the vendored edition dates De Incarnatione to about 318.
- `records/alx/figure/alx.figure.gregory-thaumaturgus.md` line 27 ("most scholars hold to" the Address's authorship) conflicts with `records/alx/source/alx.source.gregory-address-to-origen.md` line 17 ("doubted by Nautin, and later scholarship has reaffirmed the doubt"). One of them is wrong.
- Engine question, not a record defect: in two replies, sentences marked `verdict: withhold` in the grounding still appeared in the shipped text.

Full table: `Build/Ministry/Operations/Audits/2026-10-19_live-reply-claim-check_eleven-worlds.md`.

Status: OPEN.

### OG-33. Live-reply claim check findings re-confirmed and fixed, 2026-10-23.

Follows the 2026-10-19 "Live-reply claim check" entry. Re-confirmed independently against the vendored texts on 2026-10-23, then fixed. Drafted by Sonnet, reviewed by Opus over two rounds (`Build/Ministry/Operations/Audits/2026-10-23_live-reply-record-fixes_Review_Round1.md`, `Build/Ministry/Operations/Audits/2026-10-23_live-reply-record-fixes_Review_Round2.md`). Packages rebuilt and repinned.

Fixed:
- `alx.dw.jesus`: "Athanasius closes the era with the same conviction" misplaced On the Incarnation, which the NPNF editor dates "in or shortly before 318 A.D." Now: Athanasius, still a young man and writing about 318. The use_note's endpoint framing is gone. The date is added to `alx.source.athanasius-de-incarnatione`.
- `alx.figure.gregory-thaumaturgus` and `alx.source.gregory-address-to-origen` disagreed on whether Nautin's doubt about the Address is upheld. Neither consensus claim can be checked in the vendored texts. Both now say Nautin disputed its authorship and date and rate that Contested.

Still open: Doc_02 says most later scholarship upholds the c. 238 date. If a modern source for that is vendored or registered, the two records can say so.

Status: FIXED 2026-10-23/24, awaiting an independent recheck by a separate Opus thread (CLAUDE.md: a blocking finding does not clear by self-certification); fix list: `Build/Ministry/Operations/Audits/2026-10-24_live-reply-record-fixes_Fix-List.md`.

### OG-34. Independent recheck of the live-reply claim check fixes, 2026-10-24.

Independent recheck, round 1 (the round 1 recheck report in https://github.com/mchadwick25-droid/CIC-Project/pull/1099): the other fixes in this world for the "Live-reply claim check findings re-confirmed" entry (2026-10-23) are confirmed. Blocking, fixed on 2026-10-24 and awaiting the round 2 recheck:
- B2. `alx.dw.jesus` gave "still a young man and writing about 318" as fact. The NPNF editor gives 318 only as "the date usually adopted". It now reads "in a book usually dated about 318".
Claim to check: later scholars also argue that On the Incarnation dates to the 330s. That cannot be checked in the vendored texts. If a modern source is vendored or registered, `alx.dw.jesus` and `alx.source.athanasius-de-incarnatione` should name both datings.

Status: OPEN for B2 until the round 2 recheck, and OPEN for the dating claim. CLOSED for the other claim check findings.

### OG-35. Independent recheck round 2 passed, 2026-10-24.

Follows the "Independent recheck of the live-reply claim check fixes" entry (2026-10-24). The separate Opus recheck thread confirmed B2 against https://github.com/mchadwick25-droid/CIC-Project/pull/1102 (`Build/Ministry/Operations/Audits/2026-10-24_live-reply-record-fixes_Independent-Recheck_Round1.md` and `Build/Ministry/Operations/Audits/2026-10-24_live-reply-record-fixes_Independent-Recheck_Round2.md`, merged in https://github.com/mchadwick25-droid/CIC-Project/pull/1099). No round 3 is needed.

Status: CLOSED for the live-reply claim check findings. The 330s dating claim stays OPEN.

### OG-36. The 330s dating of On the Incarnation, settled as far as the Library allows, 2026-10-24.

Follows the "Independent recheck of the live-reply claim check fixes" entry (2026-10-24). That entry logged as a claim to check that later scholars date On the Incarnation to the 330s.

No vendored text carries that dating. The only dating source in the Library is the NPNF editor (Robertson, 1892). He adopts "in or shortly before 318 A.D." because the Arian controversy of 319 left no trace on the work, and he says how long before that it was written "it is impossible to say with certainty" (`cic/texts/npnf204_athanasius-select-works-letters.xml:12082-12092`).

Done: `alx.source.athanasius-de-incarnatione` now carries that reasoning and caveat in its divergence_note. `alx.dw.jesus` already says "in a book usually dated about 318", which is true to the source. Neither record names the 330s view, because no source in the Library supports it and naming its scholars from memory would be invention.

Left open: if the Library acquires a modern study that argues the later date, it should be written as a source record. The dating can then be given as disputed in both records.

Status: CLOSED for the records. OPEN only as a source want.

### OG-37. `alx.quote.clement-schoolmaster` can be heard as the law replaced, 2026-10-27.

Question-coverage design thread, 2026-10-27 (hand-off `Build/Ministry/Operations/Handoffs/2026-10-26_question-coverage-safety-guards.md`, section 3). The design thread does not edit world records; this entry hands the decision to this world's thread.

- `alx.quote.clement-schoolmaster` (ready, Stromateis I.5): philosophy was a schoolmaster for the Greeks, "as the law was for the Hebrews". A Jewish visitor can hear that the law has done its work and been replaced. Its `not_for` does not name that reading, and its `retrieve_when` ("whether people outside the church had anything true") is broader than the quote's use.
- Decision for this thread: the guard must say the quote is Clement's account of preparation, not a statement that Judaism is finished, and not a claim about Jews today; whether `retrieve_when` narrows; whether `alx.term.christological-reading` needs the same check.

Status: OPEN, for this world's thread.

### OG-38. Guards added for the supersession reading, 2026-10-27.

Follows the entry "`alx.quote.clement-schoolmaster` can be heard as the law replaced" (2026-10-27). Mark approved the drafts in the question-coverage review on 2026-10-27.

- `alx.quote.clement-schoolmaster`: a fourth `not_for` line (preparation, not a claim that the law is finished or about Jews today), and `retrieve_when` narrowed to "whether Clement thought Greek philosophy held anything true".
- `alx.term.christological-reading`: a fourth `not_for` line on Jewish readers, and `retrieve_when` changed from "Jewish interpretation" to "other ways of reading".
- The Clement quote was re-checked verbatim against `anf02` lines 27890 to 27896. `alx.term.interpretation` and `alx.term.word-of-god` point to `christological-reading` and were not opened.
- Narrowing the quote's `retrieve_when` removes its second line's route to F6-T; the cell stays in `canon_cells`.

Status: CLOSED for the guards. OPEN for the two terms not opened.

### OG-39. Honest limit on 'saved by faith alone' written, 2026-10-27.

Question-coverage design thread. A real visitor asked 'How might I be saved' (alx, 2026-10-20). New `alx.limit.faith-alone-later-frame` (F1-T) and `alx.source.origen-comm-romans`. The limit says the phrase 'faith alone' is not how the argument was put in Alexandria (Clement, Stromateis I.9; Quis Dives 27 to 29; Origen on Romans III, in Rufinus's abridged Latin, where the thief on the cross is justified 'sola fide'), and that no text sets faith against works as a contest or speaks to felt assurance. Not searched: Origen books VI to X; the Greek.

Status: OPEN for an independent recheck of the quotes.

### OG-40. Third review applied to the faith-alone limit, 2026-10-27.

The closing now says the quarrel over 'saved by faith alone' came later, not that the words did (Rufinus's Latin has 'sola fide' in Origen's passage on the thief); 'merely' is dropped from the Quis Dives paraphrase. Two Clement hits for 'faith alone' (Stromateis V.6, anf02 line 41905; and anf02 line 32187) are not in the record's list of what was found; neither sets faith against works. Awaiting a fourth read.

Status: OPEN for the fourth read.

### OG-41. Passage seeds: phase 1 and the first phase 2 batch, 2026-11-02.

`Build/worlds/alx/build/alx_Passage_Seeds.yaml` holds 52 checked seeds for 28 of the 130 sub-questions; none can be voiced, because no alx passage has a named speaker. Phase 1 gave 21 seeds from the coverage-map hits; the first search batch (11 concrete sub-questions) added 31. Each seed passed the code check against the vendored text and a reading by Sonnet, and Opus read every passage the first reader rated direct or partial.

What alx needs that lpc did not have: (1) `locus_ids` on its corpus-map rows. Without them every seed binds to the whole file, 52 of 52 read `file level only`, and many passages sit in works that are not Alexandrian (Methodius, Tertullian, the Apostolic Constitutions, Gregory of Nyssa); work and author are set on 10 and 19 of the 52, translator and edition year on none, and the date window is unknown on all. (2) Speaker marks for the multi-author Ante-Nicene volumes, where the index marks speakers mixed or unknown. Neither is a seed fix.

Status: OPEN. Owner: Library thread, through the coordination thread.

## OG-42. Row narrowing of the volumes behind the seeds (2026-11-03)

- **What changed.** 108 corpus-map rows in 18 multi-work volumes (alx and syr shelves) now carry `locus_ids` and `language`, set from the vendored file by in-session readers: the divisions of each volume are assigned to the row whose work they print. Volumes: ANF 2, 4, 6, 7, 8, 9; NPNF 2.1, 2.2, 2.3, 2.4, 2.8, 2.13, 2.14; Origen Philocalia, Addai, Ephraim prose, Aphrahat (Hallock), Palladius Paradise I. Ten world packages were rebuilt and repinned (alx, aec, desert, don, gallic, hal, ijc, pahc, syr, wsyr).
- **Reach under the lens** (English passages that are not apparatus, by the division test): alx 47.7% before, 69.3% after (3,083,184 of 6,601,958 words before, 4,634,085 after).
- **Seeds.** alx `row narrowed`: 0 of 52 before, 35 of 52 after. The 17 that stay `file level only` sit in works the alx rows do not name (Apostolic Constitutions, the Pseudo-Clementines, Gregory of Nyssa and others), so they are correctly off the lens.
- **Not done.** Dates and translators on these rows are not set. `window` stays `unknown` on all 52. Divisions the readers left out of every row on purpose: general introductions and editors' notes that serve several works.
- **Owner.** Library thread, through the coordination thread.

## OG-43. Deployment-layer work still open from the v7 gap-closure tracker, 2026-11-03

`v7_Gap_Closure_Tracker.md` (now under `Build/Ministry/Operations/Audits/World-Findings/alx/`) closed every item it named except the following, which it listed as remaining and which are recorded here so they do not go quiet:
- The Tier-2 lexicon chunk files (`047` onward), including the governed contested-term entries `046`, `051`, `059`, `074`, `081` and `090`.
- Full completion of the 153 one-directional reciprocity back-links flagged in the directory-wide audit; `051` (Apokatastasis) is the one genuinely unbuilt chunk.
- Optional only: folding the fuller v7 prose for per-gravity temporal profiles and the daily, weekly and annual rhythm detail back into the cleared record. The content is preserved in the archive; the project lead decides whether to fold it back.

Article 31 external review (OG-4) remains the outstanding external gate. The tracker's work did not freeze the world.

Status: OPEN. Owner: this world's thread.

## OG-44. Open points removed from alx construction documents by the live-surface cleanup, 2026-11-03

The clauses below were removed from the alx documents named in each item so the documents state what is true now. They are recorded in full here. Article 31 external review is tracked at OG-4.

1. alx Doc_02 L103 (removed clause): "a future revision pass may draw on it directly" (Mingarelli 1769 *De Trinitate*, Latin only, not yet used for any claim). Full original sentence: "Its own specific content has not yet been read for any claim below — this is a discovery-layer/library integration only, consistent with this project's own "vendor and map now, integrate later" discipline; a future revision pass may draw on it directly."
2. alx Doc_02 L248 (label removed; line kept as a rule): "**Open item (verification hygiene):** two primary-source datings carry a live scholarly caveat and should be stated with it wherever reused — the *Address of Thanksgiving* dating (Nautin's authenticity/dating dispute; consensus reaffirms c. 238) and the exact endpoint of the Diocletianic persecution (303–311, toleration 313)."
3. alx Doc_04 L33: "(deferred to Article 31 external scholarly review)" for the whole-ecology question (also at line 187 in the doc).
4. alx Doc_04 L113 (bracket removed): "*[Open item, not resolved here (see Open_Gaps_Tracking.md). The "c. 150–254" endpoint is narrower than this world's own corpus supports — Theognostus (fl. c. 260) and Pierus (fl. c. 275) are assigned school-tradition voices inside 254–296 — and it contradicts `alx.figure.didymus`, which has Didymus holding "the school's chair for fifty years, to 398." Crucially, **that contradiction does not flip this Persistence verdict, and Didymus is why**: if the test measured whether advanced teachers existed, Didymus-to-398 would have flipped it long ago. It measures formation's centre of gravity moving to the episcopal-doctrinal channel under the post-Nicene authority shift, which none of these three touches. C5 remains **Supporting (temporally qualified)**; what needs reconciling is the date wording across two records.]*" The open point is the date-wording mismatch across two records. The verdict reasoning stays in the doc.
5. alx Doc_04 L123 (label removed): "**Alexander of Alexandria's *Epistles on the Arian Heresy*** — also assigned to this world, directly transmitted, and currently drawn on by no record — is the stronger, later end of the same chain and is named here as an open item, not relied on."
6. alx Doc_04 L170 (line removed): "- This entire divergence is **deferred to Article 31 external scholarly review** (a qualified subject-matter reviewer is the only accountable way to test whether the reconstruction has mistaken the school's gravities for the ecology's) and is logged as a standing open item."
7. alx alexlex028 L58 (sentence removed): "Whether a fuller, independently-grounded account of prayer's contemplative development exists elsewhere in this world's own vendored Origen corpus (*On First Principles*, the biblical commentaries) is an open item for a future revision pass, not asserted here."
8. alx alexlex038 L56 (clause removed): "whether an independently-grounded Origen account of love-as-orientation exists elsewhere in this world's vendored Origen corpus (*On First Principles*, the *Commentary on John*) is an open item for a future revision pass, not asserted here."
9. alx alex_World_Profile lines 15 and 21, removed as stale: "The world's name and outer scope remain flagged for the project lead (OG-3) ... if the project lead prefers a narrower 'catechetical-school institution' world, the Profile and its upstream docs revise together" and "Name/scope flagged for the project lead, OG-3". OG-3 is RESOLVED: the project lead confirmed the broad reading and the name on 2026-07-17, and sections 9 and 11 of the same file say so. Nothing open remains in this item.

Status: OPEN. Owner: this world's thread.

## OG-45. Every quote rendering reviewed by Opus against the edition, 2026-11-04.

- **Finding.** The `rendering-review` gate found 26 alx renderings with no named Opus review file.
- **Done.** An independent Opus reviewer read all 26 against each record's `text` and the edition text in `cic/texts/` at its locus. Round 1 failed four: one P1 and three P2.
  - `the-grades-here-in-the-church` (P1) voiced the translator's "[as deacons]" as Clement's own words.
  - `clement-instructor` (P2): "unnatural passions" read as sexual vice.
  - `no-festal-letter-was-written` (P2) joined two thoughts in a 26-word sentence and added "men" as the searchers.
  - `timothy-ordinary-questions` (P2) read a case put to the bishop as a permission.
- All four were re-rendered by Opus and passed a second independent reader. The lens notes of `no-festal-letter-was-written` and `the-grades-here-in-the-church`, and the use_note of `clement-instructor`, were corrected to match.
- A third reader checked how a bracket in a rendering reaches a participant. The reply sets the rendering inside quotation marks, and the card shows it as written. No code removes single brackets or reads renderings aloud. So "[as deacons]" is shown marked as the translator's word. That reader failed the record on another point: the last sentence had dropped the quotation marks the edition sets around Ephesians 4:13, "a perfect man". Under the project lead's cap ruling (System Hub Decision Log, "Cap ruling: alx the-grades-here-in-the-church rendering", 2026-11-04), a fresh fourth reader judged only that sentence. It passed "This goes on until they grow into “a mature man.”".
- Per-record log: `Review-Artifacts/Rendering_Review_Log_26_2026-11-03.md`. The `m1:rendering-review/alx` waiver is removed; the gate reports 0 for alx (26 → 0).
- **Owner.** Library record-defects thread. Closed.

## OG-46. Every verbatim quote names its exact lines, 2026-11-04.

- **Finding.** 26 alx verbatim quotes named no line span in their locus.
- **Done.** Each now names `cic/texts/<file>, lines N-M`, the span the independent Opus reviewer found in the batch review table (see "Every quote rendering reviewed by Opus against the edition", 2026-11-04). The `quote-locus` gate checks the text against it, and all 26 match. Two records cite two sources: `dionysius-plague` takes its span on the Eusebius source, whose text it quotes; the second source is a different translation. `origen-scripture-senses` takes its span on the Philocalia source. Where a locus already held a rough pointer for the same file, such as "(anf02 line 18785)" or "near line 47889", the exact span replaces it.
- **Owner.** Library record-defects thread. Closed.

### OG-42. Four faults in the narrated documented stories, 2026-11-20.

- **What.** The review of the tree's narrator rewrites (`Build/Ministry/Features/Church-Family-Tree/World-Narration/alexandria-catechetical/`, the `*.review.md` files named below, confirmed in `Recheck_Round2.md`) found four faults in this world's own tellings. Church in Conversation narrates and shows them as they stand; the tree's texts carry the corrections (exact wording in each review).
  - `alx.story.origen-daring-deed`: the "so" gives avoiding accusation as Origen's only motive. Eusebius also gives "to fulfill the Saviour's word".
  - `alx.story.arsinoite-conference`: the quoted line follows the 1890 translation's "should", not the quote record's modern rendering. The tree's text uses `alx.quote.dionysius-nepos`'s rendering: "the truth must be loved and honored most of all."
  - `alx.story.plague-nursing`: "The church buried its dead with open hands" is told in the narrator's voice. Only Dionysius reports it, and in his letter it is literal: they handled the bodies with their own hands.
  - `alx.story.potamiaena`: "he told them the reason" has the soldiers hear of the vision. In Eusebius it was fellow Christians who visited him in prison.
- **Owner.** This world's record owner (the fix goes in `records/alx/` and the world rebuild). Open.

### OG-47. Record and reading-card faults found in the V9 reading, 2026-12-14.

- **What.** The V9 reading of the V7 controlled test (`Build/Ministry/Features/V7-Controlled-Test/Reads/`, Decision report "Faults in the records") found faults in alx records and reading cards that answers in both arms repeated. Upheld by the third reader, or found by both readers on their own:
  - `alx.quote.clement-bee` card: says Clement "names teachers", while the same card says "Clement names no one". He gives only their regions.
  - `alx.quote.clement-schoolmaster` card: softens Stromateis I.5's "necessary to the Greeks for righteousness" to "helped toward", and states "God gave it" without Clement's "Perchance".
  - `alx.story.leonides-martyrdom`: the card rates it Contested and says Eusebius praises the boy's zeal; the record rates it Widely Accepted and says the zeal is not admired.
  - `alx.term.methexis`: the plain meaning says "Not by becoming God"; the Athanasius line the record cites says "that we might be made God".
  - Cards whose `historians_conclude` line cites the project's own lexicon or construction documents and rates it Widely Accepted (the De Incarnatione card, the Gregory Address card).
  - `alx.dw.suffering`: years 203-260, while its Eusebius VII.22 letter is dated c. 263.
  - `alx.force.apostolic-tradition`: cites the Paedagogus for teaching before baptism; `alx.term.katechesis` says that book addresses the baptized.
  - `alx.term.baptism`: a `not_for` entry argues against Clement's own point in Paedagogus I.6 that the baptized are already made perfect.
  - `alx.dw.church-failure`: claims exile and condemnation after Nicaea, beyond sources that end before it; cites Book VII for the lapsed, where the deathbed story is VI.44.
  - `alx.story.arsinoite-conference` card: "settled by patient argument", where the editor's note says chiliasm persisted.
  - Demetrius loci: quotes about Origen's self-castration applied to his ordination; Clement's "presbyterate" passage, on the perfected believer, read as church office.
- **To check against the source before any fix** (one reader, or a reader's memory of a text the request did not hold): the De Incarnatione card's date "318" not marked as disputed; `alx.dw.god`'s sun image against De Principiis I.1 (the third reader split on it); `alx.term.oikos` contradicting itself; `alx.dw.jesus` and `alx.term.logos` against their own scope rules; `alx.demo.marriage-ending` giving the wrong cause for Stromateis III being unquotable; `alx.dw.was-jesus-god` resting triadic baptism "from the beginning" on Ad Afros (c. 369) alone; `alx.term.theosis` claiming a verbatim check whose passage did not resolve.
- **Owner.** This world's record owner (the fix goes in `records/alx/` and the world rebuild). Open.

### OG-48. The voice speaks of what came after its world, 2026-12-14.

Mark, reviewing the V9 answers on 2026-12-14: "the representitive does not speak from their future, they speak only within their tradition." A search of the 70 alx answers found the voice naming what lay past its edge, in both arms.

- **Where.** In answers to the F3-T probe, on present-day churches (all three runs): "We speak from before the splits that made today's map", "not the name of a later denomination". In the F6-T probe: "The quarrel over whether faith alone saves came later than our time". In the F2-E probe, on modern scholarship, the voice takes up the modern scholar's view in its own words.
- **Readers.** None of these was flagged as speaking past the horizon. The faith-alone line was flagged only as a narrowed paraphrase (tier 3). The three "today's map" answers carry no finding.
- **Cause.** The permanent prompt says of what came after: "You do not know it. You do not speak of it." But `alx.limit.faith-alone-later-frame` itself says the quarrel "came later". The engine's horizon check finds only dated events, later years and centuries; it found nothing in any answer. It reports and never stops a reply. The rubric has no line for this.
- **Owner.** Mark rules on whether and how it is fixed. Open.

### OG-49. Root cause of "the voice speaks of what came after its world" (2026-12-14), 2026-12-14.

Traced at the project manager's request after Mark's ruling that "we are not testing ansers we are finding the engine that can generate the right answers". Each answer's exact input was rebuilt offline from its run commit, with matching package and reading hashes. The evidence is in `Build/Ministry/Features/V7-Controlled-Test/Reads/horizon/`.

- **Where the alx cases entered.** All came from the voice prompt, which carries the whole world record below the Representative's own prompt. None came from the model alone.
  - The three "today's map" answers repeat `alx.dw.one-church` ("We speak from before the splits that made today's map ... not the name of a later denomination").
  - The "faith alone came later" answer repeats `alx.limit.faith-alone-later-frame`.
- **Guard text spoken as content.** Use notes that forbid a later frame also name it, for example `alx.term.eucharistia`'s "Not for: ... framing it through later denominational dispute". The compiler hands these to the voice with the speakable text.
- **What did not stop it.** The records' horizon gate and the reply check (`engine/m1/horizon.py`, `check_horizon`) find only dated events, later years and centuries. They flag none of these sentences.
- **Status.** Mark ruled the guard's design on 2026-12-14, and it is being built in a separate session. Records are not changed here. Open.

### OG-50. Waiver review, ruled 2026-12-15 (Library-Access-Gate DL 23).

- **What.** These waivers in `engine/m9/enforce.py` came due on 2026-12-14 with nothing cleared, so the fleet gate failed for every change. Mark extended them to 2027-01-15 on 2026-12-15 and asked each owner for a review (Library-Access-Gate Decision-Log entry 23). On 2026-12-15 every count below still matched exactly:
- `m1:readability/alx`: 18 (spoken lines above the reading-level ceiling)
- **Asked of the owner.** Read the real count after the horizon pull request merges, since it lowers some of these counts (readability fell in alx, pahc and syr). Then reply here with that count and a date before 2027-01-15 by which it will be cleared, or say it cannot be met. A waiver still unchanged on 2027-01-15 fails the gate again; any further extension is Mark's call.
- **Owner.** This world's own build thread. Open.

### OG-51. The horizon sweep of this world's voiced records, 2026-12-14.

Under Mark's ruling of 2026-12-14 (System Hub Decision Log, "Fleet method: the horizon guard"), every voiced record of this world was swept so the voice speaks only from inside its own years and tradition, against the shared definition (`engine/m1/data/horizon_definition.yaml`). Sonnet drafted; Opus reviewed. The change list is `Build/Ministry/Features/Horizon-Guard/sweep/alx.md`; the reviews are `Build/Ministry/Features/Horizon-Guard/reviews/alx_R*.md`. The M1 horizon gate finds nothing in this world. This closes "The voice speaks of what came after its world" and its root-cause entry (2026-12-14).

- Still open: The id `alx.limit.faith-alone-later-frame` still says "later-frame"; its voiced text no longer does. Renaming an id is outside a field sweep.

Status: CLOSED for the sweep itself. The items above stay OPEN. Owner: this world's build thread.


### OG-52. The guard-text cleanup of this world's records, 2026-12-15.

Under the horizon ruling of 2026-12-14 (C+: no build words in what the voice reads), this world's guard lines were cleaned so none names a record id or the library's own terms. Pointers to other records moved to `retrieval.prefer_instead`. Sonnet drafted and Opus reviewed. A mechanical check confirmed that each rewritten guard names the same limit and that none got weaker.

About 21 `not_for` lines across 18 records were rewritten, and 18 redirects moved. The voiced rider `alx.story.john-young-robber` `absent_detail` was rewritten from inside the world. Review: `Build/Ministry/Features/Horizon-Guard/reviews/alx_guard_R1_review.md` (PASS).

Status: CLOSED. Owner: this world's build thread.

### OG-53. The moral-verdict sweep of this world's failure answers, 2026-12-15.

Under Mark's ruling of 2026-12-15 ("all recommended on the horizon page", question 1, A), this world's failure answers keep the facts and the rebukes made at the time, and drop any later moral verdict spoken as the world's own. The records serving F3-P were read. Changed: `alx.dw.church-failure` (text, positions[0] and [2], use_note.means). Sonnet drafted and Opus reviewed (`Build/Ministry/Features/Horizon-Guard/reviews/moral-verdict_R1_review.md`, REVISE; `moral-verdict_R2_review.md`, PASS). The log is in `Build/Ministry/Features/Horizon-Guard/sweep/alx.md`.

Status: CLOSED. Owner: this world's build thread.

### OG-54. Rigor comparison findings for this world's answers, 2026-12-16.

The blind three-way rigor comparison of 2026-12-16 (old Representatives L, engine before the horizon guard P, engine now N) read 20 questions in this world. Fleet-wide, the present-day route sends the voice a fixed in-window subject instead of the visitor's question and gives it no turn ground; on the rerouted questions N fell below P on answering the question, source accuracy and honest uncertainty. The code-placed quote lead-in "In today's English" still breaches the horizon. Whether record-talk ("our record", "reaches us") is a breach is unsettled. Findings and options: `Build/Ministry/Features/Rigor-Comparison/Report.md`.

Status: Open. Owner: the engine thread, on Mark's ruling.

### OG-55. The present-day fix leaves a false premise uncorrected, 2026-12-16.

The present-day fix (pull request #1999), merged on 2026-12-16 on Mark's ruling that the Facilitator translates a present-day question for the Representative, was tested as arm N2 of the rigor comparison on the 15 present-day questions. It lifts those answers over N: rigor +0.19, and on the rerouted questions answering +0.44 and honest uncertainty +0.31. It leaves three things open, fleet-wide. The Facilitator's template still does not correct a false premise: it says only that scholars "still disagree on many points". Its line "those years ended long before any church now living" is still there. Two of the 8 rerouted questions, one in pahc and one in syr, still fall back to the fixed subject. Findings: `Build/Ministry/Features/Rigor-Comparison/Report.md`, section "The present-day fix (N2)".

Status: Open. Owner: the engine thread, on Mark's ruling.

### OG-56. The present-day line and the false-premise flag, 2026-12-16.

The change order of 2026-12-16 to horizon guard B ("A and b"; System Hub Decision Log, "Change order to B: the present-day line and the false premise") answers the entry "The present-day fix leaves a false premise uncorrected, 2026-12-16". The Facilitator's present-day lines no longer say "those years ended long before any church now living" or that scholars "still disagree on many points". The reader now flags a false premise and must cite one of this world's own voiced contested claims, honest limits or doctrinal witnesses; code drops the flag when the record is not in the world, and the voice is told not to grant the premise and is handed that record to cite. The two fallbacks had one cause in this path: the reader kept the "what came after you" part of a question about churches today, and the horizon check rightly refused it. The reader is now told to drop that part and ask what the voice held and how it handed it on.

Still open: the flag is the reader's judgement, checked by code only for a real record id, not for a real contradiction. Nothing is re-measured yet; a re-run of the 15 present-day questions is the test.

**Re-run, 2026-12-16 (arm N3, engine 277ce3ca).** The 15 present-day questions were re-run and read blind. Both readers caught all 18 seeded errors. Results: `Build/Ministry/Features/Rigor-Comparison/Report.md`, "The present-day line and false-premise flag (N3)".

- Met in every world: neither old line appears, and no question fell back. pahc-17 and syr-17 were translated.
- Met: no flag was wrong or ungrounded. Two questions were flagged, alx-20 and pahc-20. Both cite a record code found in the world, and none of the other 13 was flagged.
- Not met: the Ignatius premise (pahc-20) is still not corrected. The flag cited `pahc.witness.scholarly-standing`, whose gist is that the letters are uncertain. The record that would correct "generally agree" is `pahc.contested.ignatius-dating`, but it is `voice: analytic`, and the catalogue holds voiced records only. So the voice said "We cannot tell you for certain either way", and both readers held the premise left standing.
- New: in syr, readers upheld "the years of Syriac Christianity" 3 times as misleading. It suggests the tradition ended, when the world's window is one period of a tradition that continues. The same template wording appears in every world.
- Rigor on the 15 did not rise (1.31, against 1.51 for N2). The drop is not traced to the engine: it is as large on questions whose input did not change, and most of it is record-talk, which is not yet ruled on.

In alx the flag was right: `alx.contested.didaskaleion-institution` grounded alx-20, and Theon held the formal school open without denying the visitor's scholar.

Status: Open. The alx results meet the test, but the open limit above (code checks the record id, not that the record contradicts the premise) is shown live by pahc-20, on the same path. The catalogue's analytic gap and the "years of {tradition}" wording are reported to the PM session, not fixed here. Owner: the rigor-comparison session.

**Change order, 2026-12-16 ("Facilitator corrects it"; System Hub Decision Log, "Change order to B: the Facilitator corrects an analytic premise").** The engine and record change answers the two N3 defects above. A blind re-run has not been done yet.

- The premise catalogue now also lists analytic contested claims and honest limits, from the package's frozen record copy, each only when its correction can be spoken. When the flag cites one, the Facilitator states the correction before any voice speaks, in the interview and at the table. The correction frames the record's own `use_note.means`, and the voice never sees or cites the analytic record. A flag citing a voiced record behaves as before.
- The 10 analytic records' `use_note.means` were rewritten to meet the reading bar on their own and to drop build-talk (Opus authored; Opus review R1 and R2 DOES NOT CLEAR, R3 PASS). pahc, syr and lpc packages were rebuilt.
- "The years of {tradition}" is gone. The present-day lines now name the voice's own years from the world's window: "... speaks only from inside the years AD 200 to 410, and cannot see past them", and "Scholars came long after the year 410, ...".
- In-plan stand-in check, no metered spend: pahc-20 was flagged on `pahc.contested.ignatius-dating`, and the Facilitator said "The view we start from here is this: On the usual view, Ignatius wrote the seven letters in their shorter form while under guard on his way to Rome, about 107 to 117. Some scholars see it another way." The voice did not grant the premise. Controls pahc-18 and syr-20 were not flagged. A voiced premise in pahc was flagged and corrected by the voice. alx-20 was not flagged this time.

In alx no record is analytic, so the catalogue is unchanged here. The present-day lines now read "the years AD 150 to 400" and "the year 400".

Status: Open. Nothing closes until a blind re-run. Owner: the rigor-comparison session.

**Re-run, 2026-12-16 (arms N4a and N4b, engine 44f4fe54, after #2014).** The 15 present-day questions were run twice more, as two independent draws, and read blind with 18 new seeded errors. Both readers caught all 18, and a third reader ruled on disputes. Results: `Build/Ministry/Features/Rigor-Comparison/Report.md`, "The premise correction, a second draw, and the old voice (N4, NR, NL)".

- Met: alx-20 was flagged on `alx.contested.didaskaleion-institution` in both draws, and in arm NL. Each flag was grounded, and no reader upheld it as wrong.
- Met: no question fell back to the fixed subject.
- Met: no reader marked "Theon speaks only from inside the years AD 150 to 400" or "Scholars came long after the year 400" as an error.
- Met across the fleet: the Ignatius premise (pahc-20) is now corrected out loud by the Facilitator in every draw, so the open limit this entry kept is no longer shown live on that question. Code still checks the record id, not the contradiction; the syr entry of the same date records where that showed (syr-19).
- No Facilitator text in alx was upheld as an error.

Status: CLOSED. The re-run meets this entry's test in alx. Owner: the rigor-comparison session.

### OG-57. A modern scholar the horizon list did not name could survive a translation, 2026-12-16.

The change order of 2026-12-16 to horizon guard B ("Change order to B: the Facilitator translates the visitor's question", #1999) left this open: the reader's in-window translation is checked against a list of names, and this world's Van den Broek question showed that a scholar the list did not name passes. `engine/m1/data/horizon_definition.yaml` now names 301 more modern scholars, editors and translators, drawn from those the worlds' own records, source records and source manifests cite (the M1 gate, the reply check and the translation check all read the one list). Distinctive surnames match bare; common surnames match only in full ("Benedicta Ward", "Peter Lampe"). No voiced record in any world names one of them. Tests: planted breaches (Van den Broek, Monceaux, Vööbus) and three translations that now fall back.

Still open: a bare common surname ("Hanson 1988") still passes, and so does any scholar no world cites. The reader is told to drop such names, and the voice never sees the visitor's own wording on this route.

Status: CLOSED for the names the worlds cite; the residue above stays OPEN. Owner: the engine thread.

### OG-58. The voice-and-stance section does not show the gain in this world, 2026-12-17.

Mark ruled on 2026-12-16 that every world gets an in-world voice-and-stance section ("Rigor comparison, option 5", System Hub Decision Log). This world's passage is the old app prompt's (sha256 `20c7ad29…`, NL bounds), cleaned to the horizon rule and the record-talk ruling, Opus review R1 not approved (3 blocking), R2 approved (`Review-Artifacts/alx_Voice_and_Stance_Review_Round1.md`, `..._Recheck_Round2.md`).

The blind test (`Build/Ministry/Features/Voice-and-Stance/Report.md`, round 1) did not meet the filed rule here: inside its own time plus embodiment −0.16 (−0.39 to +0.06), tier 1 errors per answer +0.15 (−0.30 to +0.55), on 20 questions. So the section is not in this world's records or package. The cause is not traced. The numbers went to the PM session.

Status: CLOSED under Mark's ruling of 2026-12-17, "Keep current prompts", relayed by the PM session: this world stays without the section (System Hub Decision Log, "Voice and stance: the eight worlds without the gain keep their current prompts"). Owner: the voice-and-stance build thread.

Status: Open. Owner: the voice-and-stance build thread, then the PM session's ruling.
### OG-59. The V9 record and reading-card faults fixed at the root, 2026-12-16.

Mark's direction of 2026-12-16 (through the project manager thread) was to fix the already-logged V7 record faults. This entry closes "Record and reading-card faults found in the V9 reading, 2026-12-14". Every fault was fixed against the vendored sources in `cic/texts/`. Sonnet drafted, and Opus reviewed every round: R1 REVISE (16 findings), R2 REVISE (5), R3 PASS. The change log, with the passage opened for each change, is `Build/Ministry/Features/V7-Controlled-Test/Fixes/alx.md`. The reviews are in `Build/Ministry/Features/V7-Controlled-Test/Fixes/reviews/alx_V7fix_R*`.

- **Fixed (all upheld faults):**
  - The Clement bee and schoolmaster cards now give Clement's own words.
  - Leonides: the card and the record agree.
  - Methexis is credited to Athanasius.
  - `alx.dw.suffering` runs to 263.
  - The force on apostolic tradition and the baptism guard were fixed.
  - `alx.dw.church-failure`: the council condemned Arius at Nicaea; Athanasius's exile rests on his own Defence §87, with a new source record `alx.source.athanasius-apologia-contra-arianos`; the locus is VI.41-45.
  - Arsinoe no longer says the dispute was "settled".
  - Demetrius: the four records agree with HE VI.8.4-5, and the doctrinal ground is credited to McGiffert's note.
- **Confirmed from the "to check" list and fixed:** the sun image (De Principiis I.1.6), `alx.term.oikos`, the scope of `alx.dw.jesus` and `alx.term.logos`, and triadic baptism in `alx.dw.was-jesus-god` (Origen, not "from the beginning"). Checked and found sound: `alx.demo.marriage-ending` and `alx.term.theosis`.
- **The card fault class, fixed in all 26 cards:** no `historians_conclude` claim or rating now rests on the project's construction documents or lexicon. Each is re-grounded in a vendored passage or a vendored editor's note, and four ratings moved to match.
- Every quote field in a touched record was re-verified word for word. No `modern_rendering` changed. The package was rebuilt.

Still open:
- 23 pointers in `sources.whose_view`, `sources.setting` and `sources.open` on 19 cards still name Doc_02, Doc_04, Doc_05 or Doc_09. Most are provenance only. Three rest a whole-world claim on a project document alone: `alx.quote.clement-new-song` (`whose_view` "The Logos center is shared", and `open` "defined itself partly by refusal") and `alx.quote.ecclesiastical-and-apostolical-tradition` (`whose_view`).
- Not in the Library: Nautin's dispute over the Gregory Address, the modern dispute over a formal Alexandrian school, and Eusebius's Chronicle.
- `alx.limit.marriage`'s claim that modern translations are in copyright has no vendored source.
- Four claims with no vendored support were dropped rather than kept: Didymus's "about fifty years as head", Timothy "formed by belonging", the couches' "meagre remains", and Nepos "allegory ruled the literate tradition".
- Socrates' source scope was not widened. That needs its own logged decision.

Status: CLOSED for the logged faults. The items above stay OPEN. Owner: this world's build thread.

### OG-60. The record-talk sweep of this world's voice, 2026-12-17.

Under Mark's ruling of 2026-12-16 (rigor comparison, option 3, "a"), record-talk is a horizon breach: the Representative never speaks of its evidence as an archivist would ("our record", "what survives", "our sources"), and states its limits in its own people's words. Mark's reconciling ruling of 2026-12-16 ("Yes follow the recomondation that has always been the rule") makes "has (not) come down to you" record-talk too, and keeps the N1 rule that a gap in our Library is never voiced as the tradition's own absence. Every voiced record, guard line and voice-craft note of this world was swept; Sonnet drafted and Opus reviewed every round within the cap, and the merge with the N1 absence rule (#2017) was reviewed again as a new cycle. The change log is `Build/Ministry/Features/Horizon-Guard/sweep/record-talk/alx.md`; the reviews are `Build/Ministry/Features/Horizon-Guard/reviews/alx_recordtalk_*` and `alx_n1merge_*`. The M1 horizon gate finds no record-talk in this world, the absence gate passes, and the package is rebuilt and repinned. Still open: the Opus near-forms review found 8 archivist phrasings the detector does not yet catch ("is lost", "what remains", "corpus", "preserved" before a noun, and the like), listed by record in `Build/Ministry/Features/Horizon-Guard/reviews/fleet_recordtalk_nearforms_R1_review.md`; they wait for the next widening of the detector. The detector also misses "reaches you" (it catches "reaches us"); that is logged fleet-wide in the System Hub Decision Log.

### OG-61. Six records revised to what their sources say, 2026-12-19.

The Ergo readability trial traced most of the Stretch-graded sentences in its answers back to the built records, and fifteen records carried about 60% of them. Mark approved a rewrite of the fifteen on 2026-12-19 (his standard, from the main channel that day: "The conversation should be able to summarize or piece together, it's not a legalistic quote machine, but it mst stay true and consistent"). Six of the fifteen are this world's: the witnesses `alx.dw.councils`, `alx.dw.empire`, `alx.dw.god` and `alx.dw.original-sin`, `alx.term.psyche`, and `alx.force.post-nicene-authority-shift`.

What changed. Each record was rewritten whole, so that every spoken sentence stands on a passage read in a vendored file, and every source entry now points to exact lines in `cic/texts/`. Every work these records needed was already in the Library; the pointers had been too vague to resolve. One source record was added for a work the Library already held: `alx.source.athanasius-contra-gentes`, with its shelf row.

The main corrections. `councils` no longer tells a staged history (teachers, then bishops, then a council); it tells the three cases. `empire` says the yearly notes show Athanasius sent away or fleeing five times, and no longer that each exile was for Nicaea. `original-sin` lost a false limit ("We did not speak of guilt at birth") that Origen's own words contradict, and now sets Origen beside Clement on the newborn. `psyche` no longer says our teachers called the soul the whole person. `god` keeps its claims to what Clement, Origen and Athanasius say in the passages cited. The force record's description now rests on the Festal Letters, their Index and the letter to Africa. The full list, record by record, with the evidence read, is in `Build/Ministry/Operations/Audits/records_stretch_revision_2026-12-19/evidence/`.

Commentary and confidence. Each record's body is now empty; the old bodies are kept word for word in `Build/Ministry/Operations/Audits/Live_Commentary_Relocated_Notes_2026-12-19.md`. `citation_specificity` and `verification_state` now read A and verified-direct on all six. `formation_confidence` was held on five and lowered on one: the force record went from Widely Accepted to Inferential-Thin, because what makes it a force (an ending reconfiguration of authority) is the project's own reading, and no source read for it shows that reading as widely accepted. None was raised. Each `use_note.status` went from reviewed to provisional.

Reviews. Opus reviewed in three rounds, the cap. Round 1: revise, 3 blocking, all fixed. Round 2: no blocking. Round 3, a recheck of the wording changes the gates asked for: no blocking. The files are `Build/Ministry/Operations/Audits/alx_record_stretch_revision_review_round1_2026-12-19.md`, `alx_record_stretch_revision_recheck_round2_2026-12-19.md` and `..._round3_...`, each with its disposition. The six records stand at Cleared review.

Gates. The records, regate, commentary, spelling, staleness and fleet gates pass. The package was rebuilt and repinned. One waiver count moved in `engine/m9/enforce.py`: `m9:voicing-pair/alx` 41 to 46. `councils` and `empire` now cite Eusebius and Socrates passage by passage, eight entries where there were three, and each entry that cites a context row counts once. The claims drawn from Socrates are voiced as later tellers.

Still open:

- Nine sentences and items of analytic framing came out of the force record's spoken fields because no source states them ("enforcer of conciliar orthodoxy", "a new doctrinal-boundary scope", exile as the bishop's tool, and the like). They are listed in `alx.force.post-nicene-authority-shift.notes.md` in the evidence folder. Where a force record should carry its analytic frame is a methodology question and waits on Mark.
- The rewrite covered these six records only. Sibling records still carry claims the six no longer make, among them `alx.figure.athanasius` ("exiled five times"), `alx.force.arian-controversy`, `alx.gravity.teacher-bishop-tension`, `alx.gravity.divine-pedagogy`, `alx.dw.doubt`, `alx.term.hamartia`, `alx.gravity.soul-transformation`, `alx.core.alexandria`, `alx.term.anastasis` and `alx.quote.no-festal-letter-was-written` ("went out every year"). Each is listed against the claim it repeats in the notes files.
- `alx.dw.god` carries the F1-P cell; whether the trimmed record still serves it was not ruled on here.
- The sealed gold set quotes the old wording of some of these records and was not touched.
- Whether any of the six should now read Documented.

Status: OPEN. Owner: this world's build thread; the first, second and last items wait on Mark.

### OG-62. The sibling records brought into line with the six revised records, 2026-12-20.

OG-61 left open that sibling records still carried claims the six revised records no longer make. Mark's word on the report of that work, on 2026-12-20, was "Fix". This pass fixed the alx siblings: 17 records changed. It was a targeted pass: each sentence that repeated a removed, corrected or held claim was rewritten to the passage the revised record cites, or taken out, and the reviewer then ruled on further sentences the fixers had left unsettled.

The main corrections. "Exiled five times" is now "five times sent away or made to flee". Exile is no longer an instrument of the bishop's authority. The Festal Letter no longer "went out every year"; the Index says no letter went out in years VIII-IX and XXX-XXXIII. The whole-community channel no longer "reached the non-literate majority" in the core record or the festal-letters source record. The soul as "the whole person", the wound-over-debt ranking in `alx.term.hamartia`, the five-step scheme of the soul's transformation, and "the soul reunited with God" in `alx.term.anastasis` are gone or reworded to the passages. `alx.term.eikon` lost a false limit (the image "never erased"; Athanasius says the man made in God's image was disappearing) and now quotes Athanasius, not the editor's summary. `alx.dw.doubt` lost a false limit (no language for a private crisis of faith; Clement quotes the words on those who doubt in their hearts).

One correction reaches back into OG-61: the revised `alx.force.post-nicene-authority-shift` cited Festal Index years for which the edition holds a letter (XII-XIV, XXIX). Its loci now cite only VIII-IX and XXX-XXXIII. `alx.dw.god` now says "the how and the where from" for Origen's "manner or origin".

Each changed record's body is empty; the old bodies are kept word for word in `Build/Ministry/Operations/Audits/Live_Commentary_Relocated_Notes_2026-12-20.md`. No confidence mark was raised. One notes file per record is in `Build/Ministry/Operations/Audits/records_stretch_fix_2026-12-20/`.

Reviews. Opus, three rounds, the cap. Round 1: revise, 5 blocking, with rulings on the unsettled items; all applied. Round 2: 1 blocking (the editor's summary quoted as Athanasius in `alx.term.eikon`), fixed. Round 3: no blocking. The files are `Build/Ministry/Operations/Audits/alx_stretch_fix_review_round1_2026-12-20.md`, `alx_stretch_fix_recheck_round2_2026-12-20.md` and `alx_stretch_fix_recheck_round3_2026-12-20.md`, each with its disposition. The changed records stand at Cleared review.

Still open:

- Two faults the reviewers saw outside this pass: `alx.term.homoiosis` quotes the editor's summaries of De Incarnatione 3, 6 and 7 as Athanasius's words, and `alx.force.apostolic-tradition` still says the whole-community channel "reaches the non-literate majority".
- For Mark (listed in the round 1 file under "For the project lead"): whether the Festal Index gets its own source record; where the cut build facts of the festal-letters source record should live, the Syriac-mediation note above all; the F1-P tag; where a force record's analytic frame lives.
- The rest of this world's records have had no sentence-by-sentence read.

Status: OPEN. Owner: this world's build thread; the Mark items wait on him.

### OG-63. The full read of every remaining alx record against its sources, 2026-12-20.

OG-62 left open that the rest of this world's records had had no sentence-by-sentence read. Mark's word on the report of the first fifteen, on 2026-12-20, was "Fix". This pass read all 149 voiced records the first fifteen did not cover (source records were not in scope), every sentence against the vendored texts, and fixed what was faulty. 141 records changed; 8 were read and left as they stood (`alx.force.arab-conquest`, four figure records, `alx.contested.origen-positions`, `alx.demo.someone-like-me`, `alx.demo.woman-authority`). With the six records of OG-61, all 155 voiced alx records have now been read.

The main corrections. False limits were the worst class and the most common: "a gap our writings do not fill" on the apostles' teaching (Clement names his teachers' line, Stromateis I.1); "their own words were not saved" of women (Palladius and Eusebius report them); "We did not set faith against works" (Origen on Romans, in Rufinus's Latin); "we cannot honestly give you its detail" on marriage (all of Stromateis III is held, in Latin); "never narrated" of the majority's formation; "Clement never once describes a meeting place"; "no Origen text supports this account of prayer". Sentences that ran against the teacher they voice were rewritten to his words: knowledge "for all, not an elite" (Clement: all the baptized are equal before the Lord, yet knowledge "is not in all"); virtue "received rather than built"; the anointing of Christ; "not analysis, not technique" of reading Scripture; "four persecutions"; the strict party's fight placed at Alexandria (Eusebius puts it at Rome); the faith "held loosely" before Nicaea. Rankings and universals came out ("greatest", "only", "every year", "reached everyone"). Words a modern editor supplied are no longer voiced as the ancient author's (McGiffert's notes on Origen and Demetrius; Ammonius "Saccas"; Albinus; the Roman-triumph gloss). Reworded speech set in quotation marks in `alx.story.john-young-robber` is now reported speech. The Arian formula follows Athanasius ("a creature, but not as one of the creatures") in place of "the highest creature".

Dates. Years and spans that rest only on an editor's dating or the standard chronology were left exactly as they stood (the default taken for lpc and syr); each is listed in its record's notes file. Whether the voice may say them is Mark's to rule.

Commentary and confidence. 119 record bodies were emptied; they are kept word for word in `Build/Ministry/Operations/Audits/Live_Commentary_Relocated_Notes_2026-12-20_alx_full_read.md`. No confidence mark was raised. `use_note.status` is provisional on each changed record that carries one. One notes file per record (tally, old words, new words, passage, held claims, not settled, and the review fixes) is in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/alx/`.

Reviews. Opus, three rounds, the cap. Round 1, 17 parts: 11 revise, 6 pass, 24 blocking findings, all applied or declined with reasons. Round 2, 16 files: 14 pass, 2 revise, 2 blocking (an unsupported "highest of all creatures" in `alx.term.son-of-god`; a false example about Didymus in `alx.core.alexandria`), both fixed. Round 3: pass, nothing blocking; three locus wordings corrected. The files are `Build/Ministry/Operations/Audits/alx_full_read_review_round1_part*_2026-12-20.md`, `alx_full_read_recheck_round2_part*_2026-12-20.md` and `alx_full_read_recheck_round3_2026-12-20.md`, each with its disposition. The records of this pass stand at Cleared review.

Gates. The records, regate, commentary and spelling gates pass. `m1:readability/alx` was tightened from 4 to 2 in `engine/m9/enforce.py` (both left are `alx.force.arab-conquest`). The embedded-quotation baseline for alx in `engine/m1/tests/test_embedded_quotations.py` went from 7 to 6 (the reworded speech in `john-young-robber`). One pinned test line in `engine/m4/tests/test_live11_retest_fixes.py` follows the corrected guard line of `alx.quote.clement-bee`.

One waiver count was raised, and it needs Mark's eye: `m9:voicing-pair/alx` went from 53 to 94. The gate counts each emic record that cites a shelf row whose role is context and which carries no `voice_of`. All 94 are citations of three later historians: Eusebius's Church History (68), Socrates (19) and Palladius (7). The pass added 41 because records now cite, passage by passage, what they had drawn from those books under vague pointers or with no pointer at all; much of it is Dionysius's and Origen's own letters as Eusebius quotes them. The records voice these as later tellers. The count falls only when the shelf map rules `voice_of` for those rows (CM-8), which is not this thread's to decide.

Still open, for Mark:

- The dates rule, as above. Among the dates left: 325, 367, "in or shortly before 318", 356-7, "about 231", "c. 215-230", "311 and 313", "c. 150-254", and every `use_note.years` span.
- Whether a vendored text with no source record in this world may be voiced. Claims held for want of one: Didymus as head of the school (only Sozomen III.15 says it); "the seer" and Jerome's study with Didymus (Rufinus's Apology); Origen's later view of Matthew 19:12 (the Lommatzsch Commentary on Matthew, Book XV); the Chalcedon and Coptic split (the acts in npnf214); theosis passing on (Theodoret). Other vendored works with no source record that fixers met: Origen's On Prayer (Greek only), Nicaea's canon 2, Athanasius's Historia Arianorum, Apologia de Fuga and Apologia ad Constantium, Rufinus's preface to Romans, Origen's Homilies on Numbers, Joshua, Judges and Luke, Didymus's On the Trinity (Latin).
- Whether files the shelf map gives this world, but no source record names, count as "our books" for a limit sentence. The world core now says only what the voice tells from (Didymus; Origen's sermons), so it is true either way.
- Core caution 4 says later writings are "not ours to cite", while records voice Palladius and Socrates as later tellers and the core lists them as sources.
- Code-like fields that carry claims and were not touched: the `name` of `alx.force.arian-controversy` ("highest formation impact"), `alx.force.platonic-environment` ("Middle Platonist"), `alx.gravity.learning-formation` ("c. 150-254") and `alx.gravity.scripture-formative` ("literate-attested"); the `floruit` of `alx.figure.athanasius` ("the dominant late-horizon voice") and `alx.figure.didymus` (the headship clause); `use_note.years` in `alx.term.martys` and `alx.term.baptism`, which no longer cover every passage cited.
- `alx.force.arab-conquest`: its description has no vendored support and fails the reading-level gate as it did before; the field is required, so it stands. The record is analytic.
- The authorship and date caveat on Gregory's Address (Nautin, in no vendored file) is out of the spoken fields; the source and figure records still mark it Contested. `alx.contested.didaskaleion-institution` keeps "Modern scholarship divides ... c. 215-230" in `held_against` with no vendored text behind it. `alx.figure.antony`, unchanged, still names Rubenson in its body.
- `alx.source.origen-de-principiis` says its English is from Rufinus's Latin; the Book IV chapter on reading Scripture is translated from the Greek.
- Whether Rufinus's Latin may be voiced as Origen's plain word, and Rufinus as "a later teller"; whether the voice may draw detail from the Latin of Stromateis III; how to name the Eclogae, whose author is uncertain.
- Reading cards name McGiffert and Robertson in `historians_conclude` and `open`; whether that is wanted.
- Force, figure and demonstration records carry no `use_note`, so the provisional mark has nowhere to sit on them. Some demonstrations cite other records as their sources, not texts.
- Held claims, each listed in its record's notes file with what was searched.
- The `m9:voicing-pair/alx` waiver at 94, as above: whether the three historians' rows get `voice_of` rulings, or the records should cite them less.

Status: OPEN. Owner: this world's build thread; the items above wait on Mark.

### OG-64. Recorded story tellings that now differ from their audio, 2026-12-20.

The story tellings of this world are recorded as audio (`cic-website/audio/worlds/manifest.json`). The record corrections of 2026-12-19 and 2026-12-20 (draft pull request 2051) changed the `telling` text of 7 recorded stories: `alx.story.didymus-meeting`, `alx.story.gregory-formation`, `alx.story.john-young-robber`, `alx.story.leonides-martyrdom`, `alx.story.origen-daring-deed`, `alx.story.origen-demetrius`, `alx.story.potamiaena`. Each recording now differs from its text. The earlier entries for those corrections did not say this, and they should have. Re-recording spends credits and is Mark's call; nothing was re-recorded.

Status: OPEN. Owner: this world's build thread; waits on Mark.
