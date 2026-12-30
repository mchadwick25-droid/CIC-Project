# Handoff — Church Family Tree: the Syriac Orthodox brief — 2026-12-29

From session: https://claude.ai/code/session_01JMNsSA5PSTozctQXgPNVGm · Workstream: Church Family Tree · Branch: `claude/video-the-potters-songs`, no pull request yet

Mark asked whether *The Potters' Songs* can replace the tree's current brief and reference section for `syriac-orthodox-west-syriac-christianity`, and whether a new thread should edit and manage family tree material as it is produced.

## 1. Done, and how it was checked

| What was done | How it was checked |
|---|---|
| Film, version 4 (11:14), approved by Mark | "Ready to upload"; `Build/Ministry/Features/Brief-Videos/Decision-Log.md`, 2026-12-29 |
| The film's sources page, `cft-website/video/the-potters-songs.html`, made from `Build/tools/video_sources/the-potters-songs.md` | `node --test Build/tools/generate_tree_pages.test.mjs`: 69 pass; seen at desktop and phone width |
| Current brief compared with the new narration | Table below |

| | On the tree now | New |
|---|---|---|
| Text | Two paragraphs, 1,248 characters: Severus's exile, Jacob Baradaeus, John of Ephesus, 636 | About 1,570 words, told through song: the potter, the women's choirs, Chalcedon from both sides, Severus's hymns, Amida, Euphemia, the convents |
| Years | 451–636 | 451–636 |
| Recording | 757,803 bytes, Daniel | `recordings/the-potters-songs.mp3` on `claude/recording-the-potters-songs`, 11:05, Daniel |
| Sources | Six works listed | A claim-by-claim table with confidence, and further reading |

**Would be lost from the brief:** the Arab king Harith's request for bishops, Theodora's backing, the church's lack of legal standing under Justinian, Jacob's speed on the road, John's fifty-eight portraits, and the battle of Yarmouk by name. Harith, Theodora, Jacob and the portraits are still told elsewhere on the same page, in its "why", people and stories.

**Would stay as it is:** the people, stories, voices and connections.

## 2. Not done

- Nothing on the tradition's page or in the census has changed.
- The narration has had its own reviews (`work/syriac-orthodox-profile/review.md` on the recording branch), not the brief engine's steps.

## 3. Re-check before you trust it

- The six sources listed now: decide which stay beside the new source table.
- The map card, teaser and summary must match a new brief (`Engine/steps/changes.md`).
- The page plays a video only when its manifest entry matches the page's text hash and recording size (`briefVideo` in `Build/tools/generate_tree_pages.mjs`).
- The recording uses four respellings, listed in `recordings/manifest.json`.

## 4. Waiting on Mark

- Whether a new thread takes this on. This session recommended yes.
- Whether the narration's own reviews are enough with a fresh source check, or it runs every engine step. A substantive rewrite of a live text normally runs every step.
- His go-ahead to merge the sources page. A merge into `main` makes it public.

## 5. Next step

Put the second question above to Mark, with the comparison table, before changing the page.

## 6. Spend

Allowance share used: not measured. Metered: none.
