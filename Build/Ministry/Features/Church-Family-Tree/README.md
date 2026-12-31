# Church Family Tree

The Church Family Tree is Faithways Studio's second product: a narrated tree of Christian traditions, people, councils and stories, at `https://www.churchfamilytree.com`. The site deploys from `main`, so a merge is public.

Its texts are being replaced, piece by piece, by new narratives with their Reference Briefs, recordings and films.

## What is here

| file or folder | what it holds |
|---|---|
| `Decision-Log.md` | The rulings that still hold, and new ones as Mark makes them |
| `Open-Gaps.md` | What is still open |
| `Recording_Settings.md` | The approved voices and settings for paid recordings |
| `World-Narration/` | The narrator texts the built worlds' recordings on the tree are made from |
| `Code-Notes_2026-11-06.md`, `Screenshots/` | Records of the site's build |

Where the narrative and film work stands now is in the newest Faithways Studio handoff in `Build/Ministry/Operations/Handoffs/`.

## How a new piece is made

1. **Writing.** The process is on the branch `faithways-narrative`: its `CLAUDE.md`, its two benchmarks and `launch.md`. It is kept apart from this branch on purpose.
2. **Recording and film.** `Build/Ministry/Features/Brief-Videos/production-tools/README.md`.
3. **Onto the tree,** on Mark's word:
   - the text goes in the entry's `longDescription` in `cic-website/data/world-census.json`, with its `briefTitle`; every change to the census is a new numbered release;
   - the film's sources text goes in `Build/tools/video_sources/`, which also makes the piece's sources-and-notes page;
   - run `python -m engine.m6.cli atlas-sync` and `node Build/tools/generate_tree_pages.mjs`, then `Build/tools/check_all.sh`;
   - after the merge, look at the page on the live site.

## Correcting a live text

A sentence its sources do not hold is logged in `Open-Gaps.md` and goes to Mark; the live text waits for his ruling. Then only the wrong words change, with any words the correction leaves untrue, and a fresh reader checks each changed sentence against its source. Write it as though the error had never been there. A recording that no longer matches its text is hidden until it is replaced. A change to the heart or order of a piece is a new piece.

## Where the tree's parts live

| what | where |
|---|---|
| The map | `cft-website/index.html` |
| The pages (generated) | `cft-website/tree/`, from `Build/tools/generate_tree_pages.mjs` |
| The census (edited by hand) | `cic-website/data/world-census.json`, checked by `tools/validate-census.mjs` |
| Recordings and film pages | `cft-website/audio/`, `cft-website/video/` |
| Design history of the map | `../Atlas-World-Map/` |
| License policy | `cft-website/license.html` |

## The earlier brief system

The Brief Kit, the Engine, their checks, the research and drafts behind the earlier texts, and the full logs of 2026-11-06 to 2026-12-31 are in `Archive/Church-Family-Tree-Old-Brief-System-2026-12-31/`. Do not use them for new work. A citation of a "Decision-Log" entry or an "Open-Gaps" number up to 567 points to the logs there.
