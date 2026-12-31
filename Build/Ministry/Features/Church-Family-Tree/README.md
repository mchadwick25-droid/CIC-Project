# Church Family Tree — workstream

**What this is:** the Church Family Tree, Faithways Studio's second product, on its own domain, `https://www.churchfamilytree.com`. It is a narrated tree of Christian traditions, people, councils and stories, and it opens a second door into Church in Conversation for every world that is open to the public. The site deploys from `main`.

## Start here

- **`Decision-Log.md`** — every ruling, with Mark's words and the reasoning.
- **`Open-Gaps.md`** — known gaps and open items, numbered and append-only.
- **`PM-Status.md`** — where the work stands now, kept by the project manager.
- **`Build-Plan.md`** — the chunks of work, in order, and their state.

## How briefs are made

- **`Engine/`** — the one brief engine, from the design Mark converged on 2026-12-04. Every new brief, story and card runs on it. Start with its `README.md`.
- **`Brief-Kit/`** — the earlier kit, kept as the standard of the texts written under it. A narrow factual correction to one keeps that standard; a substantive rewrite runs on the engine (`Engine/steps/changes.md`).
- **`Lessons.md`** — the engine's running list of findings, ruled on by batch.

## The work

| folder or file | what it holds |
|---|---|
| `Tradition-Briefs/` | Research, plans, checks and records behind each tradition brief, and its stories |
| `Who-Profiles/`, `Council-Profiles/` | The people and council profiles, and the bar they are written to |
| `World-Narration/` | The narrator texts for the 11 built worlds, rewritten into the tree's voice |
| `Briefs/` | The Scattered Households brief's earlier research and records |
| `Short-Descriptions/` | The built worlds' short descriptions, 2026-11-26 |
| `Story-Ledger.md` | Which stories are on the tree, and where each stands |
| `Earlier-Approved.yaml` | Stories Mark approved before the Brief Kit whose text has not reached the census |
| `Further-Support.md` | What a brief's research found that the brief does not carry, for Mark to develop or not |
| `Screenshots/`, `Voice-Research/` | Screenshots and voice notes kept as record |

The retired homes of the brief rules (Kit 3, the first brief engine, the Stage Two Kit) and the November launch prompts are in `Archive/Church-Family-Tree-Retired-Homes-2026-12-11/`.

## Where the tree's parts live

| what | where |
|---|---|
| The map | `cft-website/index.html` |
| Movement pages (generated) | `cft-website/tree/<id>.html`, from `Build/tools/generate_tree_pages.mjs` |
| The census (hand-edited) | `cic-website/data/world-census.json`, validated by `tools/validate-census.mjs` |
| Narration | `cft-website/audio/tree/` |
| Design history | `../Atlas-World-Map/` |
| License policy | `cic-website/license.html` (live) |

The census stays in `cic-website/data/` and is copied, byte for byte, into the tree's site at deploy time. The old addresses on `churchinconversation.com` redirect to the tree's domain (P1c, 2026-11-07).
