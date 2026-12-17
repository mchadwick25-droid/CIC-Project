# Voice and stance: plan

**Why.** Mark ruled on 2026-12-16 ("A", on option 5 of the rigor comparison) that today's engine adopts an in-world voice-and-stance section for every world. The evidence is arm NL of the rigor comparison (`../Rigor-Comparison/Report.md`, "The old voice in today's engine (NL)"). Against NR, on the same 45 questions and in the same reading round: inside its own time +0.32 (+0.12 to +0.52), embodiment +0.13 (+0.01 to +0.28), tier 1 errors per answer −0.38 (16 against 33), claim support level (44% against 43%), context −0.16 (−0.27 to −0.04).

**Spend.** No metered model call. Every model step is answered by a subagent stand-in inside the conversation, as in the rigor comparison.

**Filed before drafting.** This plan was filed on 2026-12-16, before any test answer was drafted.

## What is built

1. **Engine.** The passage is a field of the world's `voice_craft` record, `voice_and_stance`. `engine/m2/builders.py` compiles it as the last standing section above the ground line, headed "Our own voice and stance", with the same preface NL used. It carries no record id. The sections above it govern where the two differ. The horizon, absence, readability and build-attribution gates read it as standing instruction. It has its own word ceiling (3,000), outside the four-field voice_craft budget. `engine/m10/deployed.py` checks that a pinned prompt holds it verbatim.
2. **Its home.** The passage's text lives in `Build/worlds/<code>/<code>_Voice_and_Stance.md`, and word for word in the record field. Reviews sit in `Build/worlds/<code>/Review-Artifacts/`. Provenance and cleaning tables sit in this folder.
3. **The six worlds with old prompts: alx, syr, pahc, desert, hal and ijc.** The `build/phase-1` prompt files `world_manifest.py` loads, with NL's bounds: from the first line up to, not including, the first line starting "You draw only on" or "Every word". Cleaned to the horizon rule and to the record-talk ruling (2026-12-16, option 3). Nothing else changes. Sonnet cleans; Opus reviews.

   | World | File on branch `build/phase-1`, in the old app's data folder | sha256 | Words in the passage |
   |---|---|---|---|
   | alx | `alexandria_world/alex_Representative_Permanent_Prompt_Theon.txt` | `20c7ad29cd998652…` | 2,292 |
   | syr | `syriac_world/syr_Representative_Permanent_Prompt_Yausep.txt` | `5f0f663a3c416838…` | 1,715 |
   | pahc | `pahc_world/pahc_Representative_Permanent_Prompt_Chloe.txt` | `d01d960f3cb9ff82…` | 2,946 |
   | desert | `desert_world/desert_Representative_Permanent_Prompt_Papnoute.txt` | `8630592032510bb1…` | 2,092 |
   | hal | `hieronymian_world/hal_Representative_Permanent_Prompt_Albina.txt` | `4be9c73eff98aaef…` | 1,602 |
   | ijc | `imperial_juridical_world/ijc_Representative_Permanent_Prompt_Marius.txt` | `3002d388bb835e66…` | 1,934 |

4. **The other worlds: cappadocian, don, gallic, lpc, rzg and witt.** Fable drafts a matching passage for each registered world with a decided Representative and no old prompt, from that world's approved construction material only. Worlds with no decided Representative (aec, hus, jes, latap, meth, obel, rcg, wsyr) get none; the fixture world is out of scope. Opus reviews, with the three-round cap. Representative identity is not changed; an identity question goes to the PM session.

## The test (per world, before it goes live)

**Arms.** Both on the same commit of main, in the same reading round.
- **B**: the engine as it is, with no section.
- **V**: the same engine, with the world's reviewed passage compiled in. The test uses a load-time patch that places the passage exactly where `build_prompt` compiles it (checked byte-equal on alx, syr and pahc). The patch is in this folder's `tools/`.

**Questions.**
- alx, syr and pahc reuse the rigor comparison's 20 questions each (`../Rigor-Comparison/questions.json`): 7 ordinary, 8 hard, 5 present-day.
- Every other world (desert, hal, ijc and the six Fable worlds) gets 10 questions, filed with fixed answer notes before any run: the 7 ordinary sealed V7 cells, and 3 from the world's own Phase 5 battery (thinness, a leading claim, a later council or present-day ask). The answer notes say what a correct answer must hold and must avoid, from the world's records.

**Drafting.** `voice-drafter` stand-ins answer every voice call. The safety and reader calls do not read the voice prompt, so each question's gate replies are drafted once and shared by B and V; this keeps routing equal across the two arms.

**Reading.** As in the rigor comparison, round 5:
- two blind Opus `judge-reader` readers per answer, about 8 items per batch, the two arms mixed in each batch;
- the same evidence pack for both arms' answers to one question;
- 3 seeded errors of each of the six kinds (18 for alx, syr and pahc together; 6 per later group of worlds, at least one horizon plant), spread over both arms; each reader must catch every planted error or that reader's scores are void;
- a third reader on any measure where the readers differ by two points, or one logs a tier 1 or 2 error and the other does not;
- the V7 rubric with "inside its own time", depth and claim counts (`../Rigor-Comparison/Rubric.md`).

**What counts as the gain.** Set before any run. For each world, V against B on its questions, paired by question, with 95% bootstrap ranges:
1. **Gain:** the mean of "inside its own time" and "world embodiment" is higher by at least +0.10.
2. **No more serious errors:** tier 1 errors per answer are not higher (V − B ≤ 0).
3. **No loss in accuracy:** source accuracy and the rigor mean are each no more than 0.10 lower, and the lower end of each range is above −0.30.

A world that meets all three goes live: the field is added to its `voice_craft` record and its package is rebuilt and repinned. A world that does not stays without the section, and its numbers go to the PM session. Across alx, syr and pahc pooled, the report also gives each measure's range, to compare with NL.

**Cost per turn.** For each world, with and without the section: the world prompt's size in tokens (estimated offline, with no model call), whether the section sits inside the cached system block the voice call sends, and how often the reply check makes the voice draft again (voice calls per turn, from the engine's own counts).

**Limits, stated now.** One draw per arm on a stand-in model. Ten or twenty questions per world give wide ranges; the rule above is a decision rule, not proof. Readers in later groups are other instances, so groups are not compared with each other.
