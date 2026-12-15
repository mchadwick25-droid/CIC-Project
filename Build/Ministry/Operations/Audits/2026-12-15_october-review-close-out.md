# Close-out of the October full-system review, 2026-12-15

This sheet records where each blocking and high finding of the four full-system reviews of 2026-10-23 stands today. It is the first part of the next full-system review, which Mark set on 2026-12-15:

- The review keeps October's four angles and adds a fifth, for the Church Family Tree.
- It reads `main` and notes where `live` differs. Nothing is promoted first.
- This sweep ran in the week of 2026-12-15. The five reviews run early in the week after the Friday reset.

The five reviewers start from this sheet, so they do not find October's problems again.

## Scope and method

**Commits.** `origin/main` = `a881e39e6`. `origin/live` = `03937ba75`, last promoted on 2026-11-21. `main` is 416 commits ahead of `live`.

**Reports swept.**
- `2026-10-23_full-system-review_engineering-safety.md`
- `2026-10-23_full-system-review_market-sale-readiness.md`
- `2026-10-23_full-system-review_participant-experience.md`
- `2026-10-23_full-system-review_scholarly-content.md`

Only blocking and high findings were swept. Medium and low findings are left for the five reviewers.

**How.** Four read-only Sonnet agents swept one report each. I re-checked each report's key claims in the source myself:
- the empty buy-page slots;
- the privacy and terms text;
- the free grant left by an admission fault;
- the missing `render.yaml` keys;
- the corrected hal record;
- the independent recheck files;
- the doorway reading scores, recomputed with `engine.m1.gates.grade_text`;
- the count of "this world".

No model calls, no paid services, no change to any product file. The clone is shallow, so a few changes could not be traced to their commit. Those cite the current file and the ruling instead.

**Status words.**
- **Fixed**: the problem is gone in the current file.
- **Partly fixed**: some of it is gone; the rest is named.
- **Open**: still present.
- **Ruled**: a recorded ruling covers it.
- **Needs dashboard**: only a dashboard can tell. The note names what to look at.
- **Outside repo**: a legal or company matter held privately.
- **Settled by rule**: the finding is about the safety protocol, which CLAUDE.md records as settled. Its status is noted and nothing more.

## Summary

| Report | Fixed | Partly fixed | Open | Ruled | Settled by rule | Outside repo |
|---|---|---|---|---|---|---|
| Engineering and operations (7) | 0 | 2 | 1 | 1 | 3 | 0 |
| Market and sale-readiness (8) | 1 | 4 | 2 | 0 | 0 | 1 |
| Participant experience (5) | 1 | 1 | 2 | 0 | 1 | 0 |
| Scholarly rigor (4) | 1 | 1 | 2 | 0 | 0 | 0 |

The market report's B1 is counted as fixed, for the buy page. Its open remainder is listed separately in its table below.

All the October blocking findings that reached participants are fixed:
- the contradicted records;
- the privacy page that denied payment;
- the live buy buttons.

What remains falls into four groups:
- dashboard checks only Mark can make;
- legal and company questions held outside the repo;
- open product work: reading level, wording, page weight and monitoring;
- questions put to Mark in October that have no recorded answer.

## Engineering and operations

| ID | Finding | Sev | Status | Evidence | Live |
|---|---|---|---|---|---|
| R1 | No redirect when the safety check cannot run | Blocking | Settled by rule | Ruled 2026-10-24 (`Pilot_Feedback_Decisions.md:395`). `engine/m5/failure.py:44` now gives the fixed Facilitator line with the redirect. | Same |
| R2 | No proven global spend stop | Blocking | Partly fixed; needs dashboard | A block at about $75 a month was ruled, and Mark tested `DenyBedrockInvoke` on 2026-10-24 (`Pilot_Feedback_Decisions.md:415`). No record shows the budget action was attached after 1 November (lines 416-417). An admission fault still gives the free grant (`engine/api/deeper_admission.py:188-193`). | Same |
| R3 | Purchase delivery unproven; product keys not in the blueprint | High | Partly fixed; needs dashboard | An unlisted payment is now recorded (`engine/api/deeper_routes.py:218-231`). `render.yaml` still has no `CIC_DEEPER_PRODUCTS`, `CIC_DEEPER_GIFT_LINKS` or `CIC_DEEPER_PILOT_LINKS`. Startup does not refuse an empty products map (`deeper_routes.py:142-146`). No purchase has been proven. Buying is suspended (Go-Deeper ruling 80), which lowers the urgency. | Same |
| R4 | Safety classifier accuracy not shown against its floor | High | Settled by rule | — | — |
| R5 | Failures in real conversations would go unseen | High | Open | `/health` checks neither the database nor Bedrock (`engine/api/app.py:625-637`). `should_page_operator` (`engine/m5/failure.py:93`) is called only in tests. | Same |
| R6 | Public site ships from `main` with no promotion gate | High | Ruled | `CiC_Promotion_Runbook.md:101-107` (2026-09-20); reaffirmed in `CiC_Operations_Open_Items_Tracking.md` item 23 (2026-11-13). | Same |
| R7 | Classifier output not checked against a schema | High | Settled by rule | — | — |

## Market and sale-readiness

| ID | Finding | Sev | Status | Evidence | Live |
|---|---|---|---|---|---|
| B1 | Money taken ahead of the project's own gates | Blocking | Fixed on the site; ruled | All three `PAYMENT_LINKS` slots are empty (`cic-website/go-deeper.html:166-170`), and the page says codes are not on sale. Go-Deeper ruling 80 (2026-10-24, "Buying is suspended until accounts are built"). | Same |
| B1, remainder | Stripe stored-value answer, expiry and refund line, legal and tax questions | Blocking | Open, held by ruling | No Stripe answer is recorded (Go-Deeper Decision-Log, lines 600-602). The expiry and refund line waits for a lawyer (ruling 79). No lawyer for now (Operations Decision Log, 2026-11-12, decision 4). | — |
| B1, dashboard | Are the three Payment Links still active in Stripe? | Blocking | Needs dashboard | Ruling 80 left the links active in Stripe; only Mark can switch them off. | — |
| B2 | IP assignment dated before incorporation | Blocking | Outside repo: ownership answered by Mark; date point open | Mark, 2026-12-15: Faithways Studio owns the IP; "we did a transfer when we formed faithways Studio". His answer does not say whether the signing fell on or after 2026-07-27, the incorporation date. A lawyer should confirm that point before a sale or due diligence. | — |
| B3 | No Terms of Use | Blocking | Partly fixed | `cic-website/terms.html` exists (dated 2026-11-12, Colorado law at line 93). It does not yet cover AI-generated content, age, the token licence and expiry, or refunds on tokens. The lawyer's review is on hold. | Same |
| H1 | Little evidence from real users | High | Open | The Pilot Feedback Log has no entry after 2026-10-26. Tally submissions were not checked. | — |
| H2 | One person holds everything | High | Partly fixed; outside repo | A private register names two backups (Operations Decision Log, 2026-11-13, decision 15). The plan for a trusted second person is still open (open item 12). | — |
| H3 | Rights to portraits, voices, texts and photos | High | Partly fixed | Voices are settled (Operations Decision Log, 2026-11-12, decision 2). The CC BY-SA share-alike question, the portrait tool's terms and a rights register have no record. | — |
| H4 | Margin never checked against a bill | High | Open; needs dashboard | `Pilot_Feedback_Decisions.md:413-417`. No invoice has been compared with `engine/m8/reconcile.py`. | — |
| H5 | Design for minors ruled without a lawyer | High | Ruled; partly fixed | Go-Deeper ruling 48 (2026-10-22). Privacy page has the 18-or-over line (`privacy.html:103`). The terms page has no age statement. | Same |

## Participant experience

| ID | Finding | Sev | Status | Evidence | Live |
|---|---|---|---|---|---|
| R1 | Privacy page said no payment; buy page took payment | Blocking | Fixed | `cic-website/privacy.html:88-89` corrected (PR 1921). The buy page says codes are not on sale (ruling 80). Left over: the privacy page still says "You can buy more tokens" while buying is suspended. | Same |
| R2 | Crisis turn looks like other Facilitator turns | High | Settled by rule | — | — |
| R3 | Conversation app lacks accessible structure; focus is lost | High | Partly fixed | Input label and refocus after sending are fixed (`ChatInput.tsx:60-68, 104`; Go-Deeper ruling 78). The Conversation and Table screens still have no `<main>` and no `<h1>`. | Same |
| R4 | Never tried on a real phone, tablet or screen reader | High | Open | No device or VoiceOver session recorded since 2026-10-23 (`Conversation-Chooser/Build-Plan.md:56, 60`). | — |
| R5 | Landing page too heavy for a phone | High | Open, worse | `cic-website/assets/chooser.js:537` loads the whole `world-census.json` before any card shows. It is now 12.5 MB on `main` (3.4 MB in October; 8.8 MB on `live`). Card faces load full-size portraits (`chooser.js:180`). | Same pattern |

## Scholarly rigor

| ID | Finding | Sev | Status | Evidence | Live |
|---|---|---|---|---|---|
| R1 | Live records contradict their own sources | Blocking | Fixed | The seven named records are corrected (PR 1094, PR 1102). Independent recheck: `2026-10-24_live-reply-record-fixes_Independent-Recheck_Round1.md` and `_Round2.md`, all seven cleared. Of about 43 findings on the 19 October claim-check list, 42 are fixed; the one left is below. | Same |
| R2 | No pushback evidence on the current packages | High | Open | The only later runs are single-turn: fleet graded run 1 (2026-10-28) and V7 (2026-11-04). Decision 36 is unamended. | Same |
| R3 | Arrival paragraph fails the reading bar | High | Partly fixed | `doorway_description`, FK grade / reading ease on `main`: rzg 19.8/17.7, don 19.4/24.4, cappadocian 15.5/36.6, desert 8.7/56.8, gallic 8.6/59.4, witt 9.0/53.0 fail. Six of eleven fail, down from nine. syr is fixed on `main` (2026-12-07). No gate checks it. `card.intro` was not rechecked. | syr still fails on `live`, so seven fail |
| R4 | "this world" said to participants | High | Open | 170 times across the eleven tradition pages on `main` (176 in October), plus 9 on lpc. No wording ruling. | 176 |

**Left from the claim-check list.**
- 19 force records and 1 gravity record in rzg carry `sources: []` while marked `verified-direct`; 351 records fleet-wide have both. This is logged in `Build/worlds/rzg/Open_Gaps_Tracking.md` (entry "Live-reply claim check, 2026-10-19"). The follow-on handoff, `Build/Ministry/Operations/Handoffs/2026-10-24_live-reply-claim-check-follow-ons.md`, marks it as a methodology question for Mark. There is no ruling.
- Two small points were not re-confirmed: gallic's "the one private word in our books is Martin's" and the 411 conference's "argued three days".

**Seen in passing, outside October's scope.** Two worlds built since October also fail the doorway bar: obel 17.5/34.8 and meth 10.2/55.3.

## October's questions for Mark that have no recorded answer

Each October report ended with five questions. Answered or overtaken: the fixed line when the safety check fails, the live buy buttons, and the order of fixes. Still without a recorded answer:

**Engineering and operations**
1. Add the three Go Deeper keys to `render.yaml` and refuse to start without the products map?
2. Should the public site keep publishing from `main` now that it carries payment pages? The general ruling predates the payment pages.

**Market**
3. Where are the signed copy of the IP assignment and the bylaws? (Ownership answered by Mark, 2026-12-15; see B2.)
4. Did Stripe answer the stored-value question, and was the restricted-category flag cleared?
5. How many people have been interviewed since August, and will their words be written down?

**Participant experience**
6. Should the AI notice also sit near "Free to start", and should a lawyer check the notice rules?
7. Should tokens be shown as "about N questions"?
8. Will someone spend 30 minutes on an iPad and a phone with VoiceOver?

**Scholarly rigor**
9. Does "admitted" still mean a live admission report on the pinned package (decision 36)?
10. Approve one capped pushback test on the current packages?
11. Should participants hear "tradition" everywhere, never "world"?
12. Should an outside scholar read one world before more go live?

## For Mark before the five reviews: dashboard checks

- **AWS Billing, Budgets.** Does "CiC Monthly Cost Budget" have its budget action attached? Is the alert email verified? What did the November invoice show?
- **Stripe, Payment Links.** Are the three token links inactive? Is there a written reply on stored value?
- **Render, Environment.** Are `CIC_DEEPER_PRODUCTS`, `CIC_DEEPER_GIFT_LINKS` and `CIC_DEEPER_PILOT_LINKS` set? Is each Payment Link id a key in the products map?
- **Cloudflare, GitHub branch protection, R2 backups.** The current settings.

**Mark's answer, 2026-12-15:** "We are good on all 4." That covers the four checks above: AWS, Stripe, Render, and Cloudflare with branch protection and backups. The repo holds no figures or screenshots for them. The reviewers take these four as confirmed by Mark and do not list them as gaps. Where a finding depends on a figure, the reviewer asks for it.

## Free local checks, run on `main` on 2026-12-15

| Check | Result |
|---|---|
| `python -m pytest tools/tests -q` | 417 passed |
| `python tools/check_paths.py --baseline tools/check_paths_baseline.txt` | 0 new; 968 cited, all in baseline |
| `python -m engine.m1.cross_world` | exit 0; observations only |
| `python -m engine.m9.cli check` | clean: every finding waived, every waiver live and current; readability-floor items reported, not failed |
| `python tools/check_live_commentary.py` (report only) | 143 REWRITE and 35 ROUTE lines: `Build/worlds` 70 and 21, `records` 35 and 1, `Build/reference` 18 and 1, `cic/corpus-map` 8 and 2, `cic/texts` 7 and 10, `engine` 5 and 0. None in `cic-website/`, `cft-website/` or `cic-poc/frontend/`. October counted 33 REWRITE in `engine` and 40 in `records`. |

The gates pass, so no fix or waiver was needed. The commentary scan does not fail a run. Its lines are older clean-up work: each pull request that edits one of those files removes them (CLAUDE.md).
