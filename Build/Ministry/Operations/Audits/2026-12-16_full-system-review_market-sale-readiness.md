# Full-system review, 2026-12-16: market view and sale-readiness

One of five parallel, independent reviews Mark asked for on 2026-12-16. This one reads both products the way a buyer's or a funder's due-diligence team would. Mark has no plan to sell. The lens is used to show what is strong and what is missing.

Reviewer: Opus 5.5. Read-only on the product. No model calls, no live tests, no paid services, no requests to the production service. This is not legal advice. Where a legal point matters, the report names the question and what the repo shows. A lawyer must answer it.

**Status.** This report raises no new blocking finding. Its High findings are one reviewer's claims. Under CLAUDE.md, none may be treated as blocking without independent re-confirmation.

---

## 1. Scope and method

**Commits.** `origin/main` = `45252e700`. `origin/live` = `03937ba75` (promoted 2026-11-21). `main` is 560 commits ahead. The clone is shallow: the earliest visible commit is 2026-12-04.

**Where `live` matters.** Both websites deploy from `main` on every merge (`CiC_Operations_Open_Items_Tracking.md`, item 23). So `live` governs only the conversation engine on Render. Every website finding below is public today. I note `live` only where it differs for the engine.

**Started from.** The close-out sheet (`2026-12-15_october-review-close-out.md`) and the 2026-12-16 entry of `CiC_System_Hub_Decision_Log.md`. October's IDs (B1–B3, H1–H5, M1–M5, L1–L3) are cited, not re-reported. The four dashboard checks are taken as confirmed by Mark.

**What I read myself.**
- `CLAUDE.md`, `README.md`, `LICENSE`, `render.yaml`.
- Both sites' `terms.html`, `privacy.html`, `license.html`, `support.html`; `cic-website/index.html`, `go-deeper.html`, `assets/go-deeper-config.js`, `assets/privacy-go-deeper.js`; `cft-website/about.html`, `data.html`; `cic-worker/worker.mjs`.
- `CiC_Operations_Decision_Log.md` (decisions 1–18) and `CiC_Operations_Open_Items_Tracking.md` (items 1–31).
- `Go-Deeper/Decision-Log.md` (rulings 80–92), the System Hub entry of 2026-10-27 on accounts.
- Church Family Tree: `README.md`, `PM-Status.md`, `Decision-Log.md` (launch and analytics entries), `Brief-Kit/Recording_Settings.md`.
- `V7-Controlled-Test/Decision_Report.md`, `2026-10-27_post-1930-files_Rights-Audit.md`, `Brand-Assets/World-Media/README.md`, `Website-V2/Decision-Log.md` (photo entries).
- `cic/texts/README.md`, `cic/engine/texts_registry.py`, `cic-website/data/world-census.json`.

**Commands run.**

| Command | Result |
|---|---|
| `python3 cic/engine/texts_registry.py --check` | OK. Every file has a header-verified rights line. README matches. `cic/texts/` is 4,023 MB, "98% of the 4GB planning trigger". 3 min 5 s. |
| Parse of `cic/texts/README.md` rights column | 3,376 rows. Of 3,367 parsed cleanly: 3,317 public domain, 41 CC BY-SA, 6 CC BY, 3 "Owner-declared free". Supplied by Claude threads 3,270, by Mark 71. 153 cited by records. |
| Count of `license` values in `world-census.json` | 1,740 public-domain; 107 "rights reserved; short quotation"; 15 "copyright Libreria Editrice Vaticana; short quotation"; 6 Holy See website; 3 CC BY 4.0 short quotation; others small. |
| `git log` authors, 2026-12-04 to 12-15 | 485 commits by Claude. 75 by Mark's account, all "Merge pull request". |
| `git branch -r \| wc -l` | 1,547 remote branches (729 in October). |
| `du -sh .git` | 5.6 GB, shallow. `cft-website/audio` 1.0 GB; `cic-website/audio` 84 MB. |

I did not re-run the test suites. The free diagnostic of 2026-12-15 passed every CI job (close-out, "Free local checks"). That also clears October's L2 (six failing tests).

**Could not check.**
- The organization papers: the IP transfer, articles, bylaws, cap table. They are held privately.
- Stripe receipts, the AWS invoice, Cloudflare and Tally figures. No usage or revenue number for December is in the repo.
- Google Gemini's terms for the portraits.
- Git history before 2026-12-04, so when the home-page photo credit was lost.

---

## 2. What the products are, in plain words

**Church Family Tree** (`churchfamilytree.com`). A free, narrated, interactive map of church history, from about 70 CE to about 2010. Each family of churches is a river. The about page says it maps 350 traditions in 15 rivers across 10 eras (`cft-website/about.html`). Every link names its sources and a confidence grade. Many cards have a short spoken brief in a synthesized voice. It launched on 2026-11-21 and has been the lead public product since 2026-11-06 (CFT `Decision-Log.md:12`, `:5053`). It costs almost nothing per visitor: static pages on Cloudflare, no model call at run time. It asks for voluntary support.

**Church in Conversation** (`churchinconversation.com`). A web app where a person talks with an AI voice, a "Representative", for one historical tradition, or with several at a "Table". Eleven traditions are admitted (`records/worlds/*.yaml`, same on `live`). Each voice is built only from that tradition's surviving writings. Quotes are checked word for word against vendored files. Accounts are on (System Hub log, 2026-10-27). Buying tokens is suspended (Go-Deeper ruling 80). Mark is holding it back from public launch: "we will not have the conversation live as it will take more time to get to the context accuracy we need" (`CiC_Operations_Decision_Log.md`, decision 9).

**Behind both: the Church Traditions Archive.** 3,376 vendored source texts with a rights line on each, mapped to traditions. It is the shared asset under both products.

**Who owns it.** Faithways Studio, Inc., a Colorado public benefit corporation (entity ID 20261918758). Mark, 2026-12-15: the company owns the IP through a transfer at formation. Whether that signing fell on or after the 2026-07-27 incorporation date is still open for a lawyer (close-out B2). The three product names are Colorado trade names of the company (decisions 3 and 17). All four domains are registered to the company (open item 27).

---

## 3. Done, with evidence

| What | Evidence |
|---|---|
| A root `LICENSE` naming the owner | `LICENSE`: "Copyright (c) 2026 Faithways Studio, Inc. All rights reserved." Software and methods reserved; site data under the license page; old texts keep their own licence. Same on `live`. Closes October L1's "no LICENSE" |
| A real license policy, the same on both sites | `cic-website/license.html` and `cft-website/license.html`: CC BY-NC 4.0 for data, writing and recordings; a Ministry and Scholarship Permission with published fees; companies by agreement; no AI training without agreement. A test keeps the two copies in step (decision 18) |
| Terms of Use on both sites | `cic-website/terms.html:94` and `cft-website/terms.html:200`, dated 2026-11-12, Colorado law, as-is, refund of support within 30 days |
| Honest review labels | License page section 11 "Checked by AI, not yet by scholars" (`license.html:189`); every census entry carries `reviewStatus`, today all "AI-checked" (`cft-website/data.html`) |
| One copyright line on every page | Decision 1; e.g. `cic-website/index.html:311`. The "ministry in formation" footers are gone (October M1, first half) |
| Names and domains held by the company | Trade names: Church in Conversation (SOS 20261933879), Church Family Tree (20268384915), Church Traditions Archive (20268385008). Domains: open item 27 |
| Narration rights settled | ElevenLabs paid plan for every recording (decision 2). Stock voices by fixed id, settings fixed on the command (`Recording_Settings.md`) |
| A rights check on every source text, in code | `texts_registry.py --check` passes on 3,376 files (run above) |
| A citable public dataset | `cft-website/data.html`: release 60 of 2026-12-05, 628 entries, 736 links, permanent IDs, a retired list |
| Measurement built for the tree | Cloudflare Web Analytics plus the tree's own events with returning visitors (CFT Decision-Log, 2026-11-21 and 2026-11-27; `cic-worker/worker.mjs:126-151`) |
| A controlled quality test with honest results | `V7-Controlled-Test/Decision_Report.md`: the new answer design "does not do what it was meant to do", so it was not promoted |
| A private account register with two named backups | Decision 15; open item 27 |

---

## 4. Changed since the close-out sheet

| ID | Close-out status | Now | Evidence |
|---|---|---|---|
| B1 remainder | Open, held by ruling | **Unchanged, but its own reopening condition is met.** Ruling 80 suspended buying "until accounts are built". Accounts went on 2026-10-27. No ruling reopens buying or keeps it shut | `Go-Deeper/Decision-Log.md:1152`; System Hub log, 2026-10-27, "Accounts: on" |
| B3 | Partly fixed | Unchanged. The terms still say nothing about accounts, which are now on, nor about AI-generated conversation, age or tokens | `cic-website/terms.html` (33 lines of text); `go-deeper-config.js:6` `accounts: true` |
| H1 | Open | **Partly changed.** The tree now measures visits and returning visitors. No figure from it, or from Stripe, is in the repo. Counting may have stopped on 2026-11-27 (open item 30, unconfirmed) | CFT Decision-Log 2026-11-21, 2026-11-27 |
| H3 | Partly fixed | **Partly fixed, with a new gap.** Fixed: narration (decision 2), Lactantius CC BY-SA quotes replaced (item 25), the LICENSE. New: a CC BY 2.0 photo shows with no credit (N1). Still missing: Gemini terms, a rights register | Section 5, N1; register in section 6 |
| M2 (Oct) | Not in close-out | **Partly fixed.** Trade names filed; domains in the company's name. No federal trademark search or filing (decision 4: no paid filings for now) | Decisions 3, 4, 17; item 27 |
| L1 (Oct) | Not in close-out | **Partly fixed.** LICENSE added. Still: the three `shot-*.png` at the root; a tracked `node_modules/.mf/cf.json` (a Miniflare cache) at the root, not in the README map; 1,547 remote branches; `render.yaml`'s long history header (lines 1–107) | `git ls-files`; README "Nothing else sits at the root" |
| L2 (Oct) | Not in close-out | **Fixed.** The 2026-12-15 diagnostic passed every CI job | Close-out, "Free local checks" |

B2, H2, H4 and H5 are unchanged from the close-out.

---

## 5. New risks, ranked

### Blocking

None.

### High

**N1. A licensed photo is shown on the home page without its required credit.**
- Evidence: `cic-website/index.html:291` shows `assets/give-photo.jpg`, the Holy Door of St Peter's. The site's own log records it as "CC BY 2.0 (commercial use and cropping both fine with attribution)" and says the credit was added to the footer's `.photo-credits` line (`Website-V2/Decision-Log.md:2817-2824`). No `.photo-credits`, "credit" or "CC BY" text appears anywhere on `index.html` today. The footer is at lines 309–321. The site deploys from `main`, so this is public now.
- Failure scenario: CC BY requires attribution as a condition of use. Without it, the licence does not cover the use. A diligence team that checks one image finds the gap and asks how many more there are.
- Also seen: eleven photos in `cic-website/assets/history-era-spanning/`, plus `history/desert.jpg` and `table-portrait.jpg`, are deployed but used by no page. I found no provenance record for the eleven. The table image is "the picture we downloaded" (`Website-V2/Decision-Log.md:2329-2335`), source not recorded.
- Smallest fix: restore the credit line under the photo or in the footer. Remove the unused images from the served folder, or record their source and licence.

**N2. The conversation product's own controlled test shows errors at a rate a buyer will price in.**
- Evidence: in the V7 test, the arm that matches production had a tier 1 error ("false or invented") in 14 of 84 answers, and a tier 1 or 2 error in 82 of 84 (`V7-Controlled-Test/Decision_Report.md:68-71`; tiers at `Rubric.md:28`). Separately, 35 of 210 answers spoke past their world's horizon, across all three worlds tested (System Hub log, 2026-12-14). Readers were AI models, ruled on by a third reader.
- Why it matters here: the product's value claim is fidelity to the sources. The project already acts on this: Mark holds the conversation back (decision 9), the horizon guard is ruled (2026-12-14), and the tree leads. A buyer would value Church in Conversation as research and development, not as a product, until a re-run shows the rate falling.
- Not new as a scholarly fact; new as evidence this lens weighs. The scholarly lens owns the content findings.
- Smallest fix: none for this lens beyond what is ruled. Record one measured re-run after the horizon guard and the record fixes, so the trend is visible.

### Medium

**N3. One payment link, three stated purposes.**
- Evidence: the same two Stripe links serve both sites, and "can't be told apart by site" (decision 13). The words around them differ:
  - "Every gift goes to the Accessibility Fund" (`cic-website/support.html:79`; `go-deeper.html:135`).
  - "Every gift helps pay the cost of running these conversations" (`cic-website/index.html:285`).
  - "Voluntary support pays for the research, scholarly review, narration, translation, hosting and people behind our work. It is not a charitable donation" (`terms.html:82`; `cft-website/support.html:185`).
- Mark's own rule for the tree was one list everywhere, and "not gifts, that sounds non-profit" (decision 14; CFT Decision-Log, 2026-11-27). The Church in Conversation pages were not brought in line.
- Failure scenario: a supporter or a funder reads a named fund as a restricted-purpose promise. The money cannot be traced to it. October's M1 raised the named fund; sharing the links with the tree makes it harder to keep.
- Smallest fix: use the Terms wording on the three Church in Conversation spots, or keep the fund and account for it. Either is Mark's wording call.

**N4. The two products are not yet separable.**
- Evidence: the tree's census lives in `cic-website/data/` and is copied at deploy (CFT `README.md`). Its license page is generated from `cic-website/license.html` (decision 18). Its feedback form posts to the conversation server, so tree feedback fails when that server is down (CFT `Open-Gaps.md:3995`). Both share one Stripe account, one contact address and one Terms text.
- Why it matters: a funder may want to back only the tree, which is free to run and launched. Today its data, legal pages and feedback path depend on the other product's site and server.
- Smallest fix: none needed now. Name the couplings in the planned two-page system overview, so a reader sees them as choices.

**N5. The library is near its own size limit, and the repo is heavy.**
- Evidence: `cic/texts/` is 4,023 MB, "98% of the 4GB planning trigger" (`texts_registry.py --check`). The ruling says acting is "overdue at 5 GB" (System Hub log, 2026-10-17). The tree's audio adds 1.0 GB. A shallow clone's `.git` is 5.6 GB.
- Failure scenario: a diligence engineer's first clone is slow or fails. The repo also republishes 3,376 full texts worldwide under a US-only public-domain rule (October H3).
- Smallest fix: take the decision the plan already names before 5 GB (`Build/worlds/_cross-world/PLAN-texts-store-scaling.md`).

**N6. The library's front page states a stricter rule than the code applies.**
- Evidence: `cic/texts/README.md:17`, generated from `texts_registry.py:459`, says "PUBLIC DOMAIN ONLY. Every file here must be out of copyright". The code clears public domain, any "cc by" licence and "Owner-declared free" (`texts_registry.py:228-244`). The library holds 41 CC BY-SA, 6 CC BY and 3 owner-declared files.
- Failure scenario: the first rights document a diligence team opens is wrong about its own contents. It undercuts the strongest part of the rights story.
- Smallest fix: change the generated header to name the three accepted bases.

**N7. The tree's privacy page now describes location tracking without retention or rights terms.**
- Evidence: since 2026-11-27 the tree keeps a one-year visitor number and records country, region and city (`cft-website/privacy.html:173-174`; `cic-worker/worker.mjs:126, 150`). The page does not say how long event data is kept, or how a visitor asks for access or deletion of it. Europe gets a consent prompt.
- This is a lawyer's question, already on the attorney list (open item 1, "whether the privacy pages meet the laws that apply"). Raised here because the collection grew after the list was written.
- Smallest fix: add one retention sentence, read from the analytics store's actual retention.

### Low

**N8. Root clutter a first-hour reader sees.** `shot-desktop.png`, `shot-ipad.png`, `shot-phone.png` and `node_modules/.mf/cf.json` are tracked at the root. The README says nothing else sits there. Fix: remove them and ignore `node_modules/`.

**N9. Open rights items from the October 27 audit are still undone.** Hallock's non-renewal basis, the Bristol Record Society's licence authority, and the Smith and Wolf header fixes (`2026-10-27_post-1930-files_Rights-Audit.md`, "Open items"). Header edits are Mark's call. Fix: one short pass, or a recorded decision to leave them.

**N10. The production model identity is still a development one.** `render.yaml:35-37`: "cic-bedrock-dev is a DEV identity - production wants its own" (October M3, unchanged). Engineering owns it. Listed because a buyer asks.

---

## 6. The rights picture: a register a buyer would want

| Asset | What and where | Rights basis recorded | Status |
|---|---|---|---|
| Source texts | 3,376 files, `cic/texts/`; 153 cited by conversation records | Header-verified per file; 3,317 PD, 41 CC BY-SA, 6 CC BY, 3 owner-declared. PD rule is US by date | **Have**, strong. Open: N6, N9, worldwide redistribution (October H3) |
| Quotes in the census | 1,740 public-domain; about 133 short quotations of in-copyright works (107 "rights reserved", 15 Vatican, 6 Holy See, others) | Marked per quote; fair use asserted, not reviewed | **Partial**. On the attorney list (item 1, "128" when written) |
| Our writing and data | Census, pages, descriptions, link notes | Company copyright; CC BY-NC 4.0 plus permission scheme | **Have** (license page). AI-drafted text: whether it is protected by copyright without enough human authorship is a lawyer's question |
| Modern renderings | `modern_rendering` fields in records; `cic/renderings/` (2 files) | Company's; Opus-authored by rule (CLAUDE.md) | **Partial**: same AI-authorship question |
| Narration audio | About 1.1 GB of MP3, both sites | ElevenLabs paid plan, user owns output (decision 2) | **Have**. Files carry no copyright tag (item 7) |
| Representative portraits | 12 in `cic-website/assets/portraits/` | Made with Google Gemini; no terms check recorded | **Missing** (October H3, unchanged) |
| Site photos | `give-photo.jpg` (CC BY 2.0); World-Media six (five CC BY-SA, "not independently re-fetched"); 13 unused images | Partly in logs | **Partial**: N1 |
| Software and methods | Whole repo, public on GitHub | All rights reserved (`LICENSE`) | **Have**, with one caveat: public code and prompts cannot be trade secrets. The private-repo question is open (item 2) |
| Names and marks | Three trade names, four domains | Colorado trade names; no federal mark; no search | **Partial** |
| Ownership of all the above | Faithways Studio, Inc. | Transfer at formation (Mark, 2026-12-15) | **Outside repo**: the date point is open (B2) |

---

## 7. Evidence of use, cost and dependence

**Use.** The repo holds no usage figure after October. The conversation's pilot log (`Pilot_Feedback_Log.md`) has no entry after 2026-10-26, and its last 30-day count was 72 messages (October H1). The tree's analytics run, and Mark gets snapshot reports as an artifact, but no number is filed. No figure for permission requests (Tally `kb97Br`) or support received is recorded. Mark must supply these.

**Revenue.** Token sales are suspended. Voluntary support goes to one Stripe account for both sites. The repo records no amount.

**Cost structure, as the repo shows it.**

| Cost | Kind | What the repo shows |
|---|---|---|
| Claude Max plan | Fixed, monthly | $200; the build's main labor (CLAUDE.md) |
| AWS Bedrock (conversation) | Per use, capped | A block at about $75 a month (`Pilot_Feedback_Decisions.md:415`). October to the 23rd: $124, mostly tests, not visitors. An RDS charge of about $11 was unexplained and is still listed open (line 420) |
| Render | Fixed | Production plan `standard`, staging `starter` (`render.yaml:115, 241`); no bill in repo |
| ElevenLabs | Fixed plus credits | Paid plan "22 or 100 a month" (decision 2); runs capped under 25,000 credits (`Recording_Settings.md`) |
| Cloudflare, Tally, domains, email | Small | Not recorded |
| Per conversation | Variable | About $0.15 for three rounds at list price (October); never checked against an invoice (H4) |
| Per tree visitor | Near zero | Static site; no model at run time |

The yearly cost and funding model is open (item 16).

**Dependence on one person.** In the visible window, all 75 of Mark's commits are pull-request merges; all 485 content commits are Claude's. Every ruling is Mark's. Two backups are named privately (decision 15). No second person has run a promotion or an incident drill. October H2 stands.

**Dependence on Claude.** Two kinds. At run time, the conversation uses two pinned Claude models on Bedrock (`render.yaml:146, 151`); the tree uses none. At build time, every record, review, brief and library intake is drafted and checked by Claude sessions. The method is written down well enough to hand over: the build skills are in the repo (`Build/reference/method/skills/`), with CLAUDE.md and the runbooks. But the throughput assumes an AI workforce. Replacing it with people would cost far more than $200 a month.

---

## 8. Due-diligence checklist

| A buyer or funder would ask for | Have / partial / missing | Note |
|---|---|---|
| Articles, bylaws, cap table | Missing from repo | Mark supplies privately |
| IP transfer to the company | Partial | Mark's word, 2026-12-15; signed copy and date point needed (B2) |
| Code licence and ownership notice | Have | `LICENSE` |
| Terms of Use | Partial | Tree-shaped; no accounts, AI, age or token terms (B3) |
| Privacy policies | Partial | Both sites; tree lacks retention (N7); never reviewed by a lawyer |
| Content licence | Have | License page, CC BY-NC plus permissions |
| Rights register | Partial | Texts strong; portraits and photos weak (section 6) |
| Trademark and domains | Partial | Trade names and domains held; no federal search |
| Users, retention, revenue | Missing | Tools exist; no figures filed |
| Unit economics against invoices | Missing | List-price estimates only (H4) |
| Vendor terms reviewed | Partial | ElevenLabs yes; Gemini, CCEL no |
| Architecture and runbooks | Have | README map; seven runbooks; a two-page overview is planned |
| Tests and CI | Have | All jobs passed 2026-12-15 |
| Independent quality evidence | Partial | V7 is controlled and honest, but read by AI; no scholar yet |
| Key-person plan | Partial | Private register, two backups, no walkthrough |
| Security policy | Missing | No `SECURITY.md` |
| Lawyer's opinion on any of it | Missing | On hold by decision 4 |

**What Mark must supply** for a real data room: the signed IP transfer with its date; articles and bylaws; any cap table or shareholder papers; Stripe totals since launch; the tree's visitor report; the November AWS invoice; and the Gemini plan and terms in force when the portraits were made.

---

## 9. The robustness question

**Would an outside expert see this as robust, clean and well-made, and what would change their mind?**

A funder's diligence lead would come away thinking the method and the library are unusually strong. They would also see a one-person company with no numbers, and a few small, visible slips that make them ask what else slipped.

**The first hour.** They read the `README`, the `LICENSE`, and both sites' license, terms and privacy pages. They open the data page and download release 60. They skim one decision log and one audit. They click around the tree.

**What impresses.**
- The license page is plain, generous and complete. It reads as a mature publisher's policy.
- Every one of 3,376 texts carries a rights line that code checks on every run.
- The data has releases, permanent IDs and a retired list. Few start-ups publish their data this carefully.
- The sites say what is not done yet: "Checked by AI, not yet by scholars."
- The V7 report says the new design failed and was not shipped. That candor builds trust.
- Every ruling is logged with Mark's own words.

**What undermines confidence.**
- No numbers: no visitors, no revenue, no invoice. Strength that cannot be measured reads as hope.
- A licensed photo on the home page without its credit (N1).
- The library's front page claims "public domain only" while holding 50 licensed files (N6).
- Three different promises about where support money goes (N3).
- Root clutter, 1,547 branches and a 5.6 GB clone.
- 7,500 Markdown files and decision logs of 7,500 and 9,000 lines. Thorough, but with no short entry point for an outsider.
- The IP date point, with no lawyer engaged.

**What would change their mind, ranked by effect for the effort.**
1. **File one monthly numbers page**: tree visitors and returning visitors, support received, AWS spend. Numbers turn rigor into evidence.
2. **Fix the three visible slips**: the photo credit (N1), the library header (N6), the root clutter (N8). Each is minutes.
3. **One wording for support** across both sites (N3).
4. **Write the rights register down** as one page, from section 6, with the Gemini answer added.
5. **Get the IP date point answered** through a free clinic (item 1 names two).
6. **Re-run the V7 measure after the horizon fixes**, so the error rate shows a trend.
7. **The two-page system overview** already planned, naming the shared parts of the two products (N4).

---

## 10. Best parts

1. **The library and its rights discipline.** 3,376 texts, each with a checked rights line and a supplier. A competitor cannot rebuild this quickly.
2. **The license policy.** Free for ordinary use, fair fees for paid teaching, firm on AI training and marks. It fits a public benefit corporation's mission and protects future curricula (decision 11).
3. **The tree as a product.** Launched, free to run, citable and honest about its review status. It is the easiest thing here to fund.
4. **Candor under test.** V7 reported its own failure, and the horizon finding came from Mark reading answers himself. The project finds its own faults.
5. **Clean ownership of names and domains.** All in the company's name, recorded with filing numbers.
6. **Decision records.** A diligence team can trace why almost anything is the way it is.

---

## 11. Questions for Mark

1. Accounts went on 2026-10-27, which meets ruling 80's condition: reopen buying, or record that it stays shut?
2. Can a monthly numbers page be filed: tree visitors, returning visitors, support received, AWS spend?
3. Restore the CC BY 2.0 credit for the home-page Holy Door photo, or replace the photo?
4. Should Church in Conversation's "Accessibility Fund" and "gift" wording follow the tree's "voluntary support" wording?
5. Will you take the IP date point, and the attorney list, to a free clinic, and when?
