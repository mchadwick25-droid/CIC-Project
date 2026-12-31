# Full-system review: engineering, operations and reliability, 2026-12-16

One of five parallel, independent reviews Mark asked for on 2026-12-16. This one covers engineering, safety of operations and reliability of the conversation product. Reviewer: Opus 5.5, read-only on the product.

**Status line.** This report has no blocking finding. It has one high finding (H1). Every finding is a reviewer's claim. Before a finding is acted on as blocking, it needs independent re-confirmation (CLAUDE.md, Governance).

## 1. Scope and method

**Commits.** `origin/main` = `45252e700`. `origin/live` = `03937ba75` (PR #1756, promoted 2026-11-21). `main` is 560 commits ahead of `live`. Since the close-out sheet's commit (`a881e39e6`), only `tools/validate-census.mjs` and its test changed in the areas this lens covers.

**Main against live, in this lens.** `render.yaml`, `engine/Dockerfile`, `engine/api/requirements.txt` and `tools/live_watch.py` are identical. `.github/workflows/ci.yml` differs by 96 added lines. `engine/` differs in 55 files (+1,708, −269), none of them in `engine/api/app.py`, `deeper_*` or `provider/`. The whole branch difference is 10,417 files and about 24 million added lines, mostly vendored texts. Unless a finding says otherwise, it holds on both branches.

**What I read.** CLAUDE.md, README.md, the close-out sheet (`2026-12-15_october-review-close-out.md`), the 2026-12-16 entry in the System Hub Decision Log, and October's engineering report. Also `render.yaml`, `engine/Dockerfile`, `.dockerignore`, all four workflows, `tools/live_watch.py`, and these engine files: `engine/api/app.py` (health, startup, backup wiring), `engine/api/ratelimit.py`, `engine/api/required_secrets.py`, `engine/api/deeper_admission.py`, `engine/api/dev_server.py`, `engine/api/README.md`, `engine/deeper/config.py`, `engine/provider/route.py` and `engine/m5/failure.py`. Runbooks: Promotion, Backup and Restore, Alerting, Incident Rollback (headings), and Operations Open Items.

**Commands run.** All were free and used fakes. I made no model call and sent no request to production. Keys were unset in every shell.

| Command | Result |
|---|---|
| `git ls-remote --heads origin \| wc -l` | **1,548** remote branches (729 in October) |
| `du -sh .git` | 5.6 GB (2.6 GB in October) |
| `python -m engine.m2.cli restore` | ok, 1 min 50 s |
| `pytest -n auto engine/api/tests engine/deeper/tests engine/provider/tests engine/m5/tests` | **1,435 passed**, 0 failed, 4 min 15 s |
| `pytest` on the 8 `tools/tests` files that no CI job runs (see M2) | 96 passed (run from the repo root) |
| `python tools/check_live_commentary.py` (report only) | REWRITE: engine 5, records 35, worlds 70, reference 18, corpus-map 8, texts 7. Same as the close-out. Zero in `cic-website/`, `cft-website/`, `cic-poc/frontend/` |
| Secret scan of the tree (AWS, Anthropic, Stripe, GitHub, Slack and Google key shapes; private-key headers; long literal secrets in engine, tools, sites, worker, workflows, wrangler files) | nothing found |
| Env vars read by code, compared with `render.yaml` keys | 41 keys are read by code and not declared; triage below |

**Not repeated.** The full free diagnostic of 2026-12-15 passed every CI job (review brief). I did not rerun the whole suite.

**Not checked, and why.**
- Dashboards (AWS, Stripe, Render, Cloudflare, branch protection, R2). Mark confirmed all four on 2026-12-15.
- The live service. No request was sent.
- The real size of the production image. Docker is not available here. M3 rests on the size of what the Dockerfile copies.
- Branch merge status. The clone is shallow, so `git branch -r --merged` is not reliable.
- Anything in the safety protocol beyond one factual line (CLAUDE.md, Safety).

## 2. Done, with evidence

- **The API, payment, model-seam and gate suites pass with fakes.** 1,435 tests, 4 min 15 s on this machine.
- **The proof suite still refuses skips.** `engine/api/tests/test_deeper_proofs.py:279-300` parses each named proof. It fails if the proof is missing, skipped, marked xfail, or has no assertion. Only four skips exist in all of `engine/` and `tools/`, each for a missing fixture or checkout.
- **Startup refuses to run with missing secrets.** `engine/api/required_secrets.py:49-75` names each switch and the secrets it needs. Most keys need at least 32 characters.
- **One model route, chosen on purpose.** `engine/provider/route.py:18-25` refuses an unknown `CIC_MODEL_ROUTE` rather than falling back.
- **The claims file is now kept out of backups on purpose.** It holds plain codes for one hour (`CiC_Backup_Restore_Runbook.md:113`). This settles October's R13 point about claims.
- **Accounts files are sealed with AES-256-GCM before upload** (`CiC_Backup_Restore_Runbook.md:220-238`; `engine/api/app.py:1069-1072`).
- **The meter and claims files default to the backed-up data disk** (`engine/deeper/config.py:18-26`). None of the 41 undeclared env vars puts state off the disk. The 41 split into accounts (off), test and live-test switches, and optional tuning with safe defaults. The three Go Deeper link keys are close-out item R3.
- **The tree is clean of build debris.** No tracked `__pycache__`, `.db`, `.log` or `.env` files.
- **The live check is small and tested.** `tools/live_watch.py` is 106 lines. `tools/tests/test_live_watch.py` holds ten cases.

## 3. Changed since the close-out sheet

| ID | Close-out status | Now | Evidence |
|---|---|---|---|
| R2 | Partly fixed; needs dashboard | The budget action is confirmed by Mark (2026-12-15). The admission fault that grants the free allowance is unchanged (`engine/api/deeper_admission.py:188-193`). Whether it should refuse instead is Mark's call (Hub, 2026-12-16, item 6). | Same on live |
| R3 | Partly fixed; needs dashboard | Render env confirmed by Mark. `render.yaml` still lacks the three link keys. Startup still accepts an empty products map. | Same |
| R5 | Open | Still open, and sharper. `/health` (`engine/api/app.py:625-637`) loads no world. With staging suspended (H1), a package that compiles but fails to load would pass the deploy and live-watch. `should_page_operator` (`engine/m5/failure.py:93`) is still called only in tests. Two new gaps: live-watch probes `cic-engine.onrender.com` (`live-watch.yml:34`), not `app.churchinconversation.com`, and nothing watches either public site. | Same |
| R6 | Ruled | Unchanged. It matters more now that there is no staging (H1). | Same |

**October's medium and low findings, which the close-out left for this review:**

| Oct ID | Now | Evidence |
|---|---|---|
| R10 single process | Open | Nothing checks `WEB_CONCURRENCY` or the worker count (grep of `engine/api`, Dockerfile). |
| R11 supply chain | Open | Python dependencies have lower bounds only (`engine/api/requirements.txt`). There is no lock file. Actions are pinned by tag. There is no Dependabot (`.github/` holds only `workflows/`). `pytest` still ships in the production image. |
| R12 CI gaps | Partly fixed | `tools/tests` passes now (417, close-out). Three jobs are still `continue-on-error: true`: `check-paths`, `live-commentary` and `world-gates` (`ci.yml:443, 500, 672`). The docker filter still omits `records/`, `packages/` and `cic/texts/` (`ci.yml:288-296`). There is still no run on a push to `main` (`ci.yml:73-75`). New: M2. |
| R13 backups | Partly fixed | Claims are excluded by design (§2). The full restore (suspend, overwrite, resume) is still "Not yet run for real" (`CiC_Backup_Restore_Runbook.md:218`). Transcripts upload without encryption; only the accounts files are sealed. The tested restore is on the Hub's fix-pass list. |
| R14 admin and headers | Open | No CSP, HSTS or frame-ancestors header anywhere in `engine/api/*.py` (grep). |
| R15 hygiene | Worse | 1,548 remote branches (729). `.git` is 5.6 GB (2.6 GB). `shot-*.png` files are still at the root. New: L2. |
| R17 stale text | Worse | See M1. |
| R18 visitor secret | Open | `CIC_API_ANON_VISITOR_SECRET` has a minimum length of 1 (`required_secrets.py:49`, default `min_length: int = 1` at :31). |
| R19 commentary | Partly fixed | Engine REWRITE fell from 33 to 5. Records went from 40 to 35. |
| R8 | Settled by rule | One factual line: `engine/m5/routing.py` (+39) and `engine/m4/facilitator_turns.py` (+143) changed on `main` and are not yet on live. |

## 4. New risks, ranked

### Blocking

None.

### High

**H1. Release flow: no pre-production stage, a month-long backlog, and docs that still describe staging.**
- *Evidence.*
  - Staging was suspended on 2026-10-23: "There is no staging stage: a change goes from `main` straight to `live`" (`CiC_Promotion_Runbook.md:11-13`).
  - The blueprint still declares and configures `cic-engine-staging` (`render.yaml:224-328`).
  - README still says promotion follows "verification on `cic-engine-staging`" (`README.md:23, 84`).
  - CI never runs on `main` (`ci.yml:73-75`).
  - On a PR, the docker build runs only when the docker filter matches, and the filter omits `records/`, `packages/` and `cic/texts/` (`ci.yml:288-296`). So for a records or Library change, the first full image build happens at promotion, alongside Render's own build.
  - `/health` returns 200 without loading a world (`app.py:625-637`).
  - `live` was last promoted on 2026-11-21. The next promotion carries 560 commits and 10,417 files. In this lens the engine part is 55 files.
- *Failure scenario.* A records change compiles, but the package fails at load time in one world. It merges to `main`, and no image runs it there. Weeks later it rides in a 10,000-file promotion PR that no one can read line by line. Render's health check passes, and so does live-watch. The first visitor to that world gets an error. The only signal is a participant's report.
- *Smallest fix.*
  1. Make the docs match the decision. Either remove the staging service from `render.yaml` and README, or mark it suspended in both.
  2. Run `docker-build` on every non-draft PR into `live`, whatever the filter says.
  3. Add a startup or `/health` check that each admitted world loads. Report a count only (this overlaps R5's fix).
  4. Promote more often, and open each promotion with a short summary that separates engine and config changes from data.

### Medium

**M1. Docs a new engineer reads first contradict the running system.**
- `engine/api/README.md:1-9` calls the app a "minimal test backend", "**not** the participant-facing production system". It lists streaming and rate limiting as out of scope. All three statements are false today: it is production, `ratelimit.py` exists, and streaming is built.
- The same README's "Running it" section (lines 11-50) never mentions `engine/api/dev_server.py`, the no-spend way to run the app locally.
- `README.md:42-45` says root `tools/` holds the 6 scripts workflows run. 16 are run by workflows now. Six more (`build_answers_sidecar.py`, `cft_usage_report.py`, `check_brief_craft.py`, `check_tree_domains.mjs`, `cut_source_excerpts.py`, `verify_world_source_citations.py`) are run by no workflow and called by no other script.
- `render.yaml:103-104, 199-200` say backups are "unset until Mark completes" setup. Backups have uploaded since 2026-10-16.
- `ci.yml:284-287` and `:1207-1208` say every push to `main` builds the image. CI does not run on `main`.
- *Scenario.* A new engineer trusts the README, treats the app as a toy, and changes rate limits without care. Or they look for staging to test a promotion, and it is not there.
- *Fix.* One doc pass over these five places. CLAUDE.md says "fix the map first", and this is that.

**M2. 96 checker tests run in no CI job.** The `checker-tests` job runs six named files (`ci.yml:1184`). Eight files in `tools/tests` appear in no workflow. Among them are `test_repin_stale_worlds.py`, which tests a script that `repin-on-library-change.yml` runs, and `test_check_open_gaps_numbers.py`, which tests a checker that CI runs (`log-numbers`). Both pass today (96 passed). *Scenario:* a change to `repin_stale_worlds.py` breaks its contract, its tests would have caught it, and nobody runs them. *Fix:* have `checker-tests` run `pytest tools/tests` from the repo root.

**M3. The production image carries the whole Library, the engine's reports and pytest.**
- `engine/Dockerfile:91` copies all of `cic/texts/`: 4.23 GB in 3,382 files on `main`, 3.22 GB on `live`.
- `COPY engine/ engine/` also takes 107 MB of `engine/m*/reports/` (736 files).
- `.dockerignore` excludes only `Build/worlds/**`.
- *Scenario.* Builds and deploys slow down as the Library grows by about a gigabyte a month. A rollback waits on the same slow build. At some size, the builder's disk or time limit fails the deploy outright. I have not verified the actual image size.
- *Fix.* Add `engine/*/reports/` to `.dockerignore`. Then either copy only the texts the compile needs, or compile packages in CI and ship the packages without the texts. The second option is Mark's choice, because it changes how a world is installed.

**M4. Deploy and CI config read as a diary.** The first 107 lines of `render.yaml` and the first 124 lines of `ci.yml` narrate history: who decided what, which bill came in, what was retired, and why. `tools/check_live_commentary.py` does not scan either file. These files are the first an outside engineer opens. *Fix:* cut each header to what the file does now, and move the history to the Repo Structure tracking file. This is CLAUDE.md's rule for live surfaces, applied to the two files that define what runs.

### Low

- **L1. Branch sprawl doubled.** 1,548 remote branches (729 in October). `.git` is 5.6 GB. *Fix:* delete merged `claude/*` branches with Mark's word, and turn on GitHub's "delete branch on merge".
- **L2. Stray files at the root.** `node_modules/.mf/cf.json` is tracked. It is a Miniflare local-dev cache, and it holds the city, postal code and coordinates of the machine that ran it. The three `shot-*.png` files are tracked too. `README.md:16` says "Nothing else sits at the root." *Fix:* remove them, and add `node_modules/` and `shot-*.png` to `.gitignore`.
- **L3. The commentary scan counts git-ignored compiled packages.** After a restore it reports 39 REWRITE lines in `packages/`, which nobody can edit. The close-out did not include them. *Fix:* scan tracked files only.
- **L4. The paging helper is dead code.** `should_page_operator` (`engine/m5/failure.py:93`) is not called outside tests. Wire it in as part of R5, or remove it.

## 5. The robustness question

*Would an outside engineer see this as robust, clean and well-made, and what would change their mind?*

**Short answer.** The core is well-made. An expert who reads code will say so. But the first hour is spent on the outside of the system, and that is where it looks messy. Today an outsider would call it a strong engine inside an untidy repository with thin monitoring.

**What an outsider sees in the first hour.**
1. The root: `node_modules/`, three screenshots, a 97-line README, and a 5.6 GB clone with 1,548 branches.
2. `render.yaml` and `ci.yml`: about 230 lines of history (107 and 124) before any configuration.
3. `engine/api/README.md`, which says this is a test backend and not production.
4. Trying to run the tests: no `Makefile`, no `pyproject.toml`, five requirements files, and a 2-minute restore that must come first. The full check exists only as about 25 steps spread across CI jobs.
5. `/health`: always "ok", whatever the state of the database, the model, or the worlds.

**What impresses, once they dig.**
- 1,435 API, payment, seam and gate tests pass in four minutes, with fakes only at the provider edge.
- A proof suite that refuses to be skipped.
- Startup refuses missing secrets, and the model route refuses a typo.
- Signed webhooks, idempotent minting, hashed codes, and sealed account backups.
- One guarded model seam, so stray spend is structurally hard.
- Plain-English failure modes written into the code where each decision is made.
- A small, tested live-watch, and a real backup upload proven with row counts.

**What undermines confidence.**
- No staging, and a month-long gap between `main` and `live` (H1).
- A health check that cannot fail (R5).
- Docs that contradict the code (M1).
- Unpinned dependencies (R11).
- A restore that has never run end to end (R13).
- A 4 GB production image (M3).

**What to fix, ranked by how much visible strength each buys.**
1. **One command, `make check` or `python -m engine.check`, that restores packages and runs every CI gate locally.** It is on the Hub's fix-pass list. It is the strongest signal to an outsider.
2. **A deep health check and a real alert** (R5), plus a world-load check (H1). Then "it is up" becomes "it works".
3. **Clean the front door:** fix the five stale docs (M1), trim the two config headers (M4), remove the root strays (L2), and prune branches (L1).
4. **Run one restore drill** on a scratch service and record the time (R13).
5. **Lock dependencies** with hashes, and pin actions by SHA (R11).
6. **Promote on a rhythm,** with a docker build on every PR into `live` (H1).
7. **Slim the image** (M3).

Items 1 to 4 are mostly a day or two of mechanical work. Together they would change an outsider's first-hour verdict from "untidy" to "careful".

## 6. Best parts

1. **The model seam and its guard.** Only one place builds a client, and a test forbids any other. Spend outside a conversation needs a named live test with a cap.
2. **Test discipline on the money path.** Required proofs are parsed and checked for skips and for assertions.
3. **Fail-closed startup.** Missing secrets, short keys, an unknown route or missing mail settings all stop the process before it serves anyone.
4. **Backups built with care:** the online backup API, integrity checks, account files sealed, and a deliberate rule for the claims file.
5. **Honest operating records.** The runbooks say plainly what was never run ("Not yet run for real"). That makes them trustworthy.

## 7. Questions for Mark

1. Staging stays suspended: may the fix pass remove it from `render.yaml` and README, and build the image on every PR into `live`?
2. Will you promote `main` to `live` soon, with an engine-and-config summary kept separate from the data?
3. May a thread delete merged `claude/*` branches, and turn on "delete branch on merge"?
4. Should the image stop carrying the 4 GB Library, with packages compiled in CI instead?
5. Where should a failing-conversation alert reach you: email only, or your phone too?
