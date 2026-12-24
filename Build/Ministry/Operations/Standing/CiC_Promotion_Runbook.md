# Promotion Runbook — `main` → `live`

**Reviewed 2026-09-21 (Tech-Readiness Package 2, Operations):** checked
against today's `render.yaml` and `README.md` — still current, no drift
found. The one-time setup section below (GitHub branch protection, Blueprint
sync, staging secrets) could not be re-verified as *done* from this sandbox
(Render/GitHub dashboard state isn't readable here, same egress restriction
this file already names); it is left exactly as this runbook already stated
it rather than asserted complete without evidence.

**Staging is the release step for a new version of Church in Conversation.** A new version
deploys to `cic-engine-staging` (which deploys `main`) and is checked there before it is
promoted to `live`. The service stays suspended in the Render dashboard while work centres on
the Church Family Tree; Mark resumes it in the dashboard before the next Church in
Conversation release. A smaller change that is not a new version (Family Tree data, a fix)
goes from `main` to `live` with CI on the pull request as the check.

D3's promotion model (`CiC_Repo_Structure_Tracking.md`, Decisions 2026-09-14; executed
phase 3, 2026-09-15): `main` is the integration sandbox — every merge deploys to
`cic-engine-staging`. `live` is the protected branch production actually deploys from.
Nothing reaches participants without a deliberate, logged promotion through this file's
own procedure. `render.yaml` carries the two services; this file carries the process
around them.

## What this replaces

Before phase 3, `main` deployed straight to the one production service. Every PR merge
this project has run so far — code, records, docs — went live the moment it merged.
**That stops here.** From this point on, merging to `main` only reaches staging. Reaching
participants requires the promotion step below, every time.

## One-time setup (Mark's own dashboard actions — not executable from a build thread)

None of the four steps below can be done from this sandbox: Render and GitHub's branch-
protection settings are both dashboard-only, and Render's own API is unreachable from
here (egress-blocked, confirmed 2026-09-15).

1. **GitHub — protect `live`.** Settings → Branches → Add rule → branch name pattern
   `live`. Require a pull request before merging (0 required approvals is fine — a
   solo-operator promotion is still logged and reviewable, just not blocked on a second
   person). Disallow force pushes. Disallow deletions. The `live` branch already exists,
   created at `main`'s tip the same day this file was written — zero drift at creation.
2. **Render — sync the Blueprint.** Dashboard → the `cic-engine` Blueprint → Sync. This
   is what actually creates `cic-engine-staging` from `render.yaml`'s new second service
   entry, and picks up `cic-engine`'s new `branch: live` pin.
3. **Render — set `cic-engine-staging`'s secrets.** Same three `sync: false` keys as
   prod (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `CIC_API_ADMIN_TOKEN`), but their
   own values — never prod's. A scoped, separate AWS identity is worth setting up here
   rather than reusing prod's; nothing about staging needs prod's own blast radius.
4. **Confirm the real cost.** `cic-engine-staging` is pinned to Render's `starter` plan
   in `render.yaml` (cheaper than prod's `standard`) precisely because it never carries
   real participant load — reduce further or pause it between verification passes if the
   monthly cost isn't worth carrying continuously.

Until these four are done, `render.yaml`'s new service and `branch:` pins describe the
intended state, not the live one — `cic-engine` keeps deploying from whatever branch
Render's dashboard already has it connected to (almost certainly still `main`) until
step 2 actually flips it.

## The promotion procedure itself (every time, once set up)

1. Check that CI is green on `main`'s latest commit. For a new version of Church in
   Conversation, also check it on `cic-engine-staging` (resume the service first if it is
   suspended). For a smaller change, the check on the running service comes after the
   merge, at step 4.
2. Open a PR from `main` into `live`. Title it plainly ("Promote: <one-line summary of
   what's shipping>"). The diff is the promotion's own record — no separate log entry
   needed, the PR itself is the deliberate, logged act D3 asks for.
   CI builds the server image (`Docker build (engine/Dockerfile)`) on every pull request
   into `live`; do not merge one whose image build failed.
3. Mark reviews and merges it himself. This is the verification step D3 names — not a
   formality, the actual gate between `main` and participants.
4. Render deploys `cic-engine` from the new `live` tip automatically on merge, the same
   way `main` always deployed to prod before this file existed. Confirm it went live:
   `https://cic-engine.onrender.com/health` reports the commit it runs, and it should be
   the new `live` tip. The Live watch workflow (`.github/workflows/live-watch.yml`) checks
   the same thing every 15 minutes and fails, emailing you, if an older build is still
   serving 30 minutes after the merge.
5. Rollback, if ever needed: revert the promotion PR (a normal `git revert` PR into
   `live`, reviewed the same way) rather than force-pushing or hand-editing `live`
   directly — `live`'s branch protection (setup step 1) blocks a direct push regardless.

## A named, capped run (decision 56)

The engine refuses any model call outside a conversation unless the command carries
both `--live-test "<name>"` and `--cap-usd <dollars>`; without them it prints the rule
and exits before a client exists. To get one:

1. The thread that needs a run stops and asks Mark in the conversation, giving the
   command, what it will measure, the models and the route (Bedrock regional or global
   profile, or the Anthropic API), and a proposed cap. The ask states the
   purpose, the estimated cost and the maximum authorized exposure (CLAUDE.md,
   "Usage/credit discipline").
2. Mark approves it by name with a dollar cap, once. The approval is logged in the
   System Hub Decision Log before the run starts, so the monthly reconciliation can
   match each charge to it.
3. The run starts from the live-tests environment, for example
   `python -m engine.m3.live_admission_run --live-test "<name>" --cap-usd <n> ...` plus
   the command's own arguments. Before its first call it prints the name, the cap,
   every model id and the route. Check that print against the approval.
4. It stops before any call that could carry the priced total past the cap, and writes
   the name into every usage record. Every call is also appended to a ledger file
   (`CIC_LIVE_TEST_LEDGER`, else `cic-live-test-ledger.jsonl` in the temp directory; the
   header prints its path): a `hold` line before the call and a `settle` line with the
   priced usage after it. A call is refused if the ledger cannot be written. Run the
   command with its output going to a file, never into a pipe that can close, and keep
   the ledger when the session ends. A live-turn report carries the name, cap, route,
   priced total and per-call usage, and the admin dashboard lists it under named live
   tests as internal.

Test conversations on the live engine are conversations and need no flags.

## What does not go through this

`cic-website` (the public site, Atlas) deploys via Cloudflare Workers Build, a separate
pipeline this runbook does not touch. Cloudflare already builds a preview per branch
(D3's own text notes this). Its *production* deployment stays on `main`, not `live` —
settled, not an open question: Mark tracks `live` as the deliberate, reviewed signal for
what has actually shipped; Cloudflare tracking `main` directly is how the public site
stays current in the background without needing its own promotion step (Mark, 2026-09-20).
