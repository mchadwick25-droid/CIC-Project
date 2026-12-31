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
3. **Onto the tree,** on Mark's word, as below.

## Putting a finished piece on the tree

Pull request 2075 is the worked example.

1. **Text.** In `cic-website/data/world-census.json`, the approved text goes in the entry's `longDescription`, in American spelling with no word changed, and its title in `briefTitle`.
2. **Old fields.** Remove the old piece's `briefParts`, `briefSources`, `briefReferences` and `quotationOriginals`, and any listing in `tools/quote_renderings.json` for a quotation that is gone. Keep the timeline, people, stories, open questions and summaries. Read them against the new piece, and log in `Open-Gaps.md` what now disagrees.
3. **Recording.** The mp3 goes to `cft-website/audio/tree/<id>.mp3`, with its entry in `manifest.json` there. The fingerprint is of the text as it stands in the census. Then `python Build/tools/align_tree_narration.py --only <id>`.
4. **Film.** The sources text goes in `Build/tools/video_sources/<film>.md`, the poster in `cft-website/video/`, and the entry in `cft-website/video/manifest.json`. That entry's `text_sha256` and `audio_bytes` must match the recording's, or the page leaves the film out. Its `sources` names the sources text, which makes the sources-and-notes page.
5. **Release.** Raise the number and date in `meta.release`, and the credit line to match.
6. **Build and check.** `python -m engine.m6.cli atlas-sync`, `node Build/tools/generate_tree_pages.mjs`, then `Build/tools/check_all.sh`. Look at the page: Watch, Listen, the title, the notes link.
7. **After the merge,** look at it on the live site. A merge into `main` is public and needs Mark's word.

## Correcting a live text

1. A sentence its sources do not hold is logged in `Open-Gaps.md` and goes to Mark. The live text waits for his ruling.
2. An Opus hand changes only the wrong words, with any words the correction leaves untrue, and writes as though the error had never been there. A different, fresh reader checks each changed sentence against its source.
3. The page hides a recording that no longer matches its text, and its film with it. Map stories have no such check: hide theirs by hand.
4. Release, build, check and merge as in steps 5 to 7 above.

A change to the heart or order of a piece is a new piece.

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
