# Full-system review, 2026-12-16: the Church Family Tree

One of five parallel, independent reviews Mark asked for on 2026-12-16 (System Hub Decision Log, "Full-system review of December", 2026-12-16). This one covers the Church Family Tree as one whole system: the site, the briefs and stories, the recordings, the brief engine, the shared data, and the work in flight. October never reviewed the tree, so this is its first whole-system review. The close-out sheet (`2026-12-15_october-review-close-out.md`) does not cover the tree; where one of its items touches the tree, section 3 says so.

**Status of this report.** No finding here is ranked Blocking. Every High finding is one reviewer's claim. Under CLAUDE.md, any finding later raised to Blocking needs independent re-confirmation before it is acted on as one.

## 1. Scope and method

**Commits.** I reviewed `origin/main` = `45252e700` (the working tree). `origin/live` = `03937ba75`. The tree's site deploys from `main` (`Build/Ministry/Features/Church-Family-Tree/README.md:3`; ruled, close-out R6), so `live`'s copy of `cft-website/` is not what visitors see. Where a finding concerns shared data, I note `live`'s state. During the review `origin/main` moved to `7b1fbebb5` (PR #1998, an era 10 Who-scan supplement). It touches nothing reviewed here.

**What I read.** The tree's `README.md`, `PM-Status.md`, `Open-Gaps.md` (entries 494 to 538), the `Decision-Log.md` tail (2026-12-04 to 2026-12-15), `Brief-Kit/Kit.md`, `Engine/` (README, Lock, Rulings, `steps/coordinator.md`, `steps/thread.md`, `steps/outside-review.md`), `Lessons.md`, `Build-Plan.md` (head), `.github/workflows/ci.yml` (the census, tree-site, standard-lock and engine-lock jobs), `tools/validate-census.mjs`, `tools/build_tree_site.mjs`, `engine/m6/census_atlas_sync.py`, `engine/m1/profile_readability.py`, `Build/tools/generate_tree_pages.mjs` and `generate_tree_narration.mjs` (the parts that gate players), `cic-worker/worker.mjs` (routes and the event counter), and the site's About, Method, Data, Privacy, Terms, License, Support and 404 pages.

**Commands run, with results.** All ran with `ANTHROPIC_API_KEY`, `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` unset. No model call, no paid service, no request to production.

| Command | Result |
|---|---|
| `Engine/checks/check_pages.py`, `check_lock.py`, `replay.py`, `check_rulings.py` | pass: no page over limit; 124 locked files match; 2 standards replay; 142/142 rulings hold |
| `pytest Engine/checks/test_checks.py` | 68 passed |
| `node tools/validate-census.mjs --atlas cft-website/index.html --tree cft-website/tree …` | 628 movements, 736 edges, 10 eras: 0 errors, 4 warnings (short names over 20 characters) |
| `node --test` on the four census tests CI does not run | `modern_works` 2/2, `named_no_source` 6/6, `search_names` 6/6 pass. `validate_census_card` did not finish: stopped after 10 minutes, and again after about 25, with no result either time |
| `python -m engine.m6.cli atlas-check` (full, not `--edges-only`) | **fails**: `imperial-juridical-christianity` `end` 451 on the map, 452 in the census |
| `node Build/tools/check_narration_words.mjs --all` | 1,248 scripts in both voices say the approved words |
| `tools/build_tree_site.mjs`, copied to the scratchpad and run there | 1,800 own files, 175 shared, 0 mismatched |
| Playwright (`playwright-core`, Chrome) at 390×844, 820×1180, 1440×900, with axe-core 4 (WCAG 2.0/2.1 A and AA), from a scratch folder outside the repo | 14 pages × 3 viewports. Content pages: 0 violations, 0 console errors, no sideways scroll. Findings in Low 2 |
| Internal link check over the built site (14,765 references, audio excluded) | 0 broken |
| My own scripts: recording fingerprints against current text; released text against each brief folder; readability of every narrated text with the project's own scorer (`engine.m1.profile_readability.grade_profile_text`, names left out) | results below |

The full free diagnostic of 2026-12-15 passed every CI job (close-out, "Free local checks"). I did not repeat it.

**What I could not check, and why.**
- How a recording sounds. The brief forbids audio APIs, so recordings were checked by their stored text fingerprint and their scripts only.
- The worker-only routes (`/`, `/e`, `/region`, the unfurler preview, the 404 handling). They run only on Cloudflare. I read the code instead.
- Branch ancestry from the clone. It is shallow, so I used the GitHub compare API for branch counts.
- A full quote audit. The census carries 536 quotation entries. CI's validator checks every one against its file and lines, and it passes. I re-read nine by hand across eras 1 to 7, against the vendored files. All nine hold. My own naive matcher could not handle the scan readings and endnotes that the validator handles, so I did not use its counts.

## 2. Done, with evidence

**What is released.** On the brief engine (`Engine/`): 16 era 1 briefs that I could match to a brief folder (14 traditions, Ignatius and Polycarp; PM-Status lists the release PRs), and on 2026-12-15 four stories under the Scattered Households (PR #1994): the grandsons of Jude, the witnesses of Pergamum, the Scillitan martyrs, the Easter quarrel. Before the engine, the census already held narrated texts for every era: 616 texts of 60 words or more, of which 433 movements have a tree recording.

**Recorded.**
- Tree recordings: 433 manifest entries. 423 match their current text, 8 do not, and 2 belong to retired entries (`suetonius`, `deconstruction-and-ex-vangelical-communities`). The 8 are listed in Medium 4.
- Story recordings: 505 of 509 documented stories have one. 462 match their text and 43 do not.
- The four batch 1 stories are released unrecorded, as ruled.

**The released text is the checked text.** For those 16 engine briefs and the 4 new stories, the census text equals the brief folder's final text, word for word. Each released story folder passes `check_record.py` (exit 0).

**Readability of the engine's work.** All 23 era 1 entries that carry brief sources, and every new story, are inside the hard limits (grade 10, reading ease 60, names left out; `Brief-Kit/Kit.md:37`). Grades run 6.3 to 8.7 and ease 67 to 81. The longest sentence is 54 words (`post-apostolic-house-church`), against the Kit's aim of "under about 30" (`Kit.md:16`, a target, not a cut).

**Quotes.** I re-read nine quotations, set against their files:
- Ignatius, Romans 5;
- Martin of Tours, *Life* 4 (English and Halm's Latin);
- Toledo III, anathema 16;
- Bede, *HE* IV.23;
- Catherine of Siena, from Raymond of Capua;
- Luther at Worms;
- Teresa, *Vida* 8;
- the Scillitan Acts, three lines.

The printed wording is at the cited lines in every case. The modern renderings keep every clause. Luther's rendering uses an ellipsis that drops "my conscience is captive to the Word of God". That is permitted, but a historian would miss it.

**The site.** No broken internal link across 14,765 references. No axe violation on the eight content pages at any viewport. The 404 page is plain and helpful. Tree pages carry Open Graph tags. The Method page states, at the top, "Checked by AI, not yet by scholars" (`cft-website/method.html`), and says the narration is a synthesized voice.

**Privacy matches the code.** The event counter keeps country, region, city and browser. It uses the visitor's IP address only to skip the owner's own visits (`cic-worker/worker.mjs:145-151`), as `privacy.html` says.

## 3. Changed since the close-out sheet

The close-out sheet covers October's four lenses, not the tree. No item's status changes through this lens. Four of its items reach the tree:

- **Participant R5, page weight.** The tree does not load the 12.4 MB census at start. The site build slims the map and splits card files (`tools/build_tree_site.mjs`). A phone's first load of the map is about 2.0 MB raw (about 0.6 MB compressed). Caching is the open part (Low 1).
- **Engineering R6, the site ships from `main`.** This holds for the tree too. Every finding below is already public.
- **Market question 6 and B3, the AI notice and terms.** Medium 5 adds a tree-specific gap: the site never says that AI models write the briefs.
- **Scholarly question 12, an outside scholar.** The tree has the same gap. Its "outside review" step is Mark pasting a brief into ChatGPT or Perplexity (`Engine/steps/outside-review.md`). No human historian has read a brief.

## 4. New risks, ranked

### Blocking

None.

### High

**H1. One text in four that visitors hear breaks the tree's own hard reading limits.**
- *Evidence.* I scored all 616 narrated census texts with the project's own scorer, `grade_profile_text`, names left out.
  - 147 are past grade 10 or under reading ease 60. On `live` the count is 154 of 601.
  - Every one is recorded and live on the tree.
  - The failures sit in the older tradition texts: era 4, 15 of 22; era 7, 23 of 34; era 9, 32 of 62; era 10, 39 of 64.
  - Examples: `the-dominican-order` grade 18.1, ease 28.4; `restorationist-apocalyptic-ferment-and-adventism` 19.0 and 20.2; `the-hesychast-revival-paisius-and-the-philokalia` 21.2 and 22.1.
  - Era 1, rebuilt on the engine, has none. Person and council texts in every era have none.
- *The standard it breaks.* The Kit says it is "One kit for every text a visitor reads or hears" (`Kit.md:3`). It makes grade 10 and ease 60 hard limits (`Kit.md:37`).
- *Why CI does not see it.* The readability job grades only the Who and council profile folders (`engine/m1/profile_readability.py:40-43`). It never reads tradition texts or the census.
- *Failure scenario.* An outside reader opens the Dominican or Holiness page after Ignatius. Era 1 reads like BBC News; these read like a journal abstract, with dashes and stacked clauses. The tree's main promise, accessible and rigorous, fails on a quarter of what it narrates.
- *Smallest fix.*
  1. Log the 147 texts as one Open-Gaps entry, with their scores.
  2. Add a report-only census readability check to CI, so the count can only fall.
  3. Rewrite them through the engine by era, as Mark orders.

**H2. The release number does not identify the data, so a citation cannot either.**
- *Evidence.*
  - The data page says "The current file is release 60, dated December 5, 2026" (`cft-website/data.html:169`). It tells readers to cite that number (lines 204 and 206).
  - Since release 60 was set, 17 commits changed the census. Twelve movements changed, including nine brief texts, their quotations and timelines, three start years and the stories. The release stayed at 60.
  - The validator forces a new number only when links change (`tools/validate-census.mjs:863-864`).
  - The file's own credit line still says "release 56 (November 26, 2026)" (`cic-website/data/world-census.json:34`).
  - `live` serves release 49.
- *Failure scenario.* A teacher cites "release 60" for the Scattered Households wording. Two different files carry that number. The data page promises "a citation can name the exact version it used", and that is not true.
- *Smallest fix.*
  1. Bump the release on any change to the census's published content, not only its links.
  2. Generate the credit line from `meta.release`.
  3. Add both rules to the validator.

### Medium

**M1. The map carries a second copy of the data, and CI compares only its links.**
- *Evidence.*
  - `cft-website/index.html` embeds its own `DATA`. The tree's cards are built from that copy (`tools/build_tree_site.mjs`, `slimMap`).
  - CI runs `atlas-check --edges-only` (`ci.yml:364`). The full check fails on `main`: ijc's `end` is 451 on the map and 452 in the census, after yesterday's change order (System Hub Decision Log, 2026-12-15).
  - For built worlds the sync leaves out `why` by design (`engine/m6/census_atlas_sync.py`, `BUILT_WORLD_FIELDS`). Yet the card still prints `m.why` under "Why it is on the tree" (`index.html:173909`).
  - So the Scattered Households and Syriac cards show an older "why", with a hyphen for a dash ("held together with no fixed hierarchy and no finished New Testament - Ignatius…"). Their tree pages show the census's newer text ("held together through letters and messengers…").
  - Two more fields differ: `regions` on Montanism and on Pontius.
- *Failure scenario.* A visitor reads two different reasons for the same tradition on the map and on its page. One date disagrees by a year.
- *Smallest fix.* Run the full `atlas-check` in CI. Either sync `why` for built worlds or stop the card from printing it.

**M2. Ignatius's letter date is wrong, and the checks passed it.**
- *Evidence.*
  - The released brief says "On 23 August he wrote ahead to Rome". Its card says the letter "is dated only by its day, 23 August", and that the old Latin reads "on the day before the ninth of the Kalends of September, 23 August" (`world-census.json:124746`, `124796`).
  - The 23 August comes from the English of Ante-Nicene Fathers vol. 1. That edition's own note calls the "(that is, on the twenty-third day of August)" clause "an explanatory gloss which has crept into the text" (`cic/texts/anf01_…xml:7317-7319`).
  - The brief's own research row R140 holds Ruinart's Latin, "ante IX. Kalendas Septembris" (`…/ignatius-of-antioch/Research.md:248`). That is the ninth day before the Kalends: 24 August, the date modern editions give.
  - So the card puts the English edition's phrase in the old Latin's mouth.
- *What it shows.* The source, claims and outside checks confirm that words stand in a file. None of them asks whether a printed gloss is right.
- *Smallest fix.* Correct the date and the card line under the Brief Kit's fix rule. Re-record the sentence in the next recording run. Add one line to `standard/rigor.md` on dates converted from Roman reckoning.

**M3. Several free checks exist but CI does not run them.**

| Check | In CI? | Today |
|---|---|---|
| `validate_census_card`, `_modern_works`, `_named_no_source`, `_search_names` tests | No. `named_no_source` is in the path filter (`ci.yml:190`) but not in the run line (`ci.yml:359`) | 3 pass; `card` takes over 10 minutes |
| `check_narration_words.mjs --all` | No | pass |
| `atlas-check`, full | No (edges only) | **fails** (M1) |
| The released census text equals the brief folder's final text | No such check | holds, 20/20 |
| Readability of census and tradition texts | No (H1) | 147 fail |

- *Failure scenario.* A later release puts an unchecked edit into the census. Nothing fails.
- *Smallest fix.* Add the three fast tests and the words check to the census job. Run the slow card test nightly. Add a release-parity script that compares each engine brief's folder text with the census.

**M4. A recording is checked by which text was sent, not by what was said.**
- *Evidence.*
  - The players are well guarded. They show only when a recording's stored fingerprint matches the page text (`generate_tree_pages.mjs:337-342`; the map does the same).
  - But a fingerprint cannot hear. The live Scattered Households recording says "a Christian teachen named Justin" (Open-Gaps 535).
  - The transcript mode of `check_narration_words.mjs` exists. It has been used on two recordings (Open-Gaps 523), and it is no release step.
  - Eight tree briefs and 43 story recordings have changed text, so their players are hidden: `bagratid-armenian-christianity`, the two Byzantine entries, Coptic under early Islam, `danubian-latin-christianity`, Syriac Orthodox under Islam, `the-christian-right` and Ephrem. Visitors hear nothing there until a re-record.
- *Smallest fix.* Make the transcript comparison a release step for each new recording. Speech-to-text may be a paid service, so it is Mark's call. Then list the 51 silent items in the next recording run.

**M5. The site never says that AI models write the briefs and stories.**
- *Evidence.* The Method page says the claims are "checked by AI models" and that the narration is a synthesized voice. It says an AI model drafts each link (`cft-website/method.html`). About says "checked with AI tools". Nothing says who writes the briefs, the stories and the profiles. They are written by Opus and Fable (`Engine/steps/coordinator.md`, Who runs what).
- *Failure scenario.* A pastor learns from elsewhere that the stories are AI-written. The tree's honesty, its strongest asset with churches, looks selective.
- *Smallest fix.* Add one plain sentence to Method and About. It needs Mark's wording (Question 3).

**M6. The process is checkable, but runs through relays and churn.**
- *Evidence.*
  - **Churn.** The engine took 34 change orders in nine days, M1 on 2026-12-06 to M34 on 2026-12-14 (`Engine/Rulings.md`). Four earlier homes were retired in three weeks: the Brief Kit for new work, Kit 3, the Stage Two Kit and `Brief-Engine/`.
  - **Relays.** Many of Mark's rulings reach the log second-hand, "relayed by the production coordinator" or "through the PM thread" (`Decision-Log.md`, 2026-12-15 entries).
  - **Stale status.** `PM-Status.md` (2026-12-11) still says the engine has "M1 to M32" (line 7). It says story batch 1 is running with "no pull request yet" (line 9). That batch merged as PR #1994 on 2026-12-15.
  - **Stranded branches.** 37 tree-related branches hold commits not on `main` (GitHub compare API). They include the six reviewed river briefs (`claude/cft-river-briefs`, 2 ahead, 1,379 behind), 172 commits on `claude/lean-brief-scattered-households`, and the Kit 3 attempts. `PM-Status.md` names two of them.
- *The good half.* The design does not depend on one thread. Every hand is fresh. State lives in each brief's folder and `tally.py`. A thread hands over at 200,000 tokens (`Engine/steps/thread.md`). The lock and replay catch silent rule drift.
- *Failure scenario.* A newcomer, or a fresh thread, starts from `PM-Status.md` and acts on a state four days old. A reviewed brief on an abandoned branch is lost when branches are pruned.
- *Smallest fix.*
  1. Refresh `PM-Status.md` at each merge.
  2. List each stranded branch as keep, archive or delete, and record the river briefs' fate.
  3. Hold the engine still for one full batch before the next change order.

**M7. The councils stop at 609.**
- *Evidence.* The tree shows 12 major councils, the last the Council of Dvin (609). Eighteen more council profiles, approved to proceed in November, are held off the tree (`Council-Profiles/era4` to `era7`; Open-Gaps 266 to 278). They include Nicaea II (787), Fourth Lateran, Constance, Florence, Trent and Worms.
- *Failure scenario.* A church historian opens the Councils tab and finds no council after 609. The tree then looks unfinished to the very reader it most needs.
- *Smallest fix.* Mark's ruling on their path (Question 4).

### Low

**L1. Caching and startup weight.**
- `_headers` sets `no-store` on all HTML, on `/tree/*` and on `/data/*` (`cft-website/_headers:8, 11, 14, 33`). Every visit downloads the 1.36 MB map page again (380 KB compressed).
- The map also loads 360 KB of audio manifests at start. `audio/worlds-tree/manifest.json` alone is 205 KB, for 11 worlds.
- *Fix.* Revalidate with ETags in place of `no-store`, and slim the manifests to what the map reads.

**L2. Accessibility, small items.**
- axe flags `label-content-name-mismatch` on the player's "Back 15 seconds" and "Forward 15 seconds" buttons, on every tree page, and on `#eraStripBtn` and `.lineage-line` once a card is open.
- It flags `scrollable-region-focusable` on the notes page's `.notes-scroll` (phone).
- No device or screen-reader session is recorded for the tree (October's participant R4, same gap).

**L3. Search.**
- "Ignatios" finds nothing: there is no tolerance for misspelling.
- "Ignatius" ranks Ignatius of Loyola first, labeled "Ignatius 1521–1556". Ignatius of Antioch comes second, as "Ignatius of Antioch died in the reign of Trajan, Eusebius says".
- Each card without a notes page sends a `HEAD` request that logs a 404 in the console.

**L4. Housekeeping.**
- `Lessons.md` is an empty table that cites the retired `Brief-Engine/` path.
- `README.md:3` still says the tree "opens a second door" into each conversation. That door was removed by ruling (`Decision-Log.md:6239`).
- `CLAUDE.md` names the Brief Kit for all tree texts, while `Engine/` governs new work. The README admits the split.
- Retired entries keep manifest rows: 2 tree, 11 story.
- `check_record.py` crashes with a traceback on draft folders.
- The Scillitan story grades 6.3, under the coordinator's reading of Mark's "7 with a little flex" (about 6.5, still "pending Mark's word"; `Decision-Log.md:7976-7980`).

**L5. Two hand-kept copies of the policy pages.** `cft-website/terms.html` and `license.html` are near-copies of `cic-website/`'s (98.8% and 99.9% the same). No check keeps them in step. The License page lists "scholarly review by historians" among what fees pay for, while Method says none has happened. That is true as a plan, but it reads oddly next to Method.

## 5. The robustness question

*Would an outside engineer, and an outside church historian, see this as robust, clean and well-made? What would change their mind?*

**One line.** Era 1 and the checking machinery would impress both of them. The other nine eras do not yet read like the same product, and a release number that does not name its data would cost the engineer's trust within the hour.

**What the engineer sees in the first hour.**
- *Impresses.* Real guards, not promises:
  - every quotation is checked by script against a 4 GB library;
  - a player shows only when its recording's fingerprint matches the page;
  - generated pages must equal what the generator writes;
  - every ID is permanent, with retired lists;
  - the engine is locked by fingerprint, with a replay of two standard briefs and a check that each of Mark's 142 rulings still has its line.
  - The built site has no broken link in 14,765, and no axe violation on its content pages.
- *Undermines.*
  - **Two copies of one truth.** The map and the census disagree today (M1).
  - **A version number that lies** (H2).
  - **Gates that cover half the ground.** The readability gate skips the tradition texts, and four tests sit outside CI (H1, M3).
  - **Disorder in the repo.** 1,548 remote branches, 37 of them holding tree work not on `main`, and a status page four days stale (M6).
  - **A 9,186-line decision log and a 4,434-line gaps file.** They show care, but no one can read them in an hour.

**What the historian sees.**
- *Impresses.* The era 1 briefs are excellent.
  - Each quotation shows the modern English, the printed wording and the original, with file and lines. Uncertainty is named in plain words.
  - Ignatius's brief keeps the order of witnesses honest: "No surviving writer of his own century tells how Ignatius died."
  - The Method page says plainly that no scholar has reviewed the work yet.
- *Undermines.*
  - The tree is uneven. Era 1 reads at grade 8. Many later traditions read at grade 12 to 21, in a different voice (H1).
  - The councils end at 609 (M7).
  - All review is by models, including the "outside" review.
  - One date error passed every check (M2). An expert checks a date first, so this is exactly what an expert finds.

**Ranked: what to fix to make the strength visible.**
1. Bump the release on every data change, and generate the credit line from it (H2).
2. Run the full `atlas-check` in CI, and settle the map's built-world `why` (M1).
3. Put the readability check over every narrated text in CI, report-only at first. Log the 147 and plan their rewrite (H1).
4. Add the missing free checks to CI: the four census tests, the words check, release parity (M3).
5. Fix Ignatius's date, and add the Roman-date rule (M2).
6. Say on the site who writes the briefs (M5).
7. Clean up: stranded branches listed and pruned, `PM-Status.md` current, `Lessons.md` and the README corrected (M6, L4).
8. Put the 18 held councils on a path (M7).
9. Have one human church historian read one era 1 brief and one later-era text, and publish what they say.

## 6. Best parts

- **Released text equals checked text.** For all 20 engine briefs and stories I compared, the census holds the exact text that passed the checks.
- **The quotation record.** Each quotation shows our modern English, the printed wording, its file and lines, and often the original language beside it. The validator re-checks all of them on every census change.
- **Audio that cannot drift silently.** A changed text hides its stale player rather than playing old words.
- **The engine's own guards.** The lock, the replay and the rulings check mean a rule cannot change without Mark's named order and a trace.
- **Honest public method.** "Checked by AI, not yet by scholars" is the first line of the Method page.
- **A clean site.** No broken internal link, a clear 404, accessible content pages at three sizes, and privacy text that matches the code.

## 7. Questions for Mark

1. Should the 147 older narrated texts past grade 10 be rewritten through the engine, and in what era order?
2. Should the census release number change on every content change, not only on link changes?
3. May the Method and About pages say plainly that AI models write the briefs and stories?
4. Should the 18 held council profiles (Nicaea II to Trent) reach the tree under the Brief Kit, or wait for the engine?
5. Correct Ignatius's letter date to 24 August now, with the sentence re-recorded in the next run?
