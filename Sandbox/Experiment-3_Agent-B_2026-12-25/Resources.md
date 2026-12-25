# Resources

## Start

| | |
|---|---|
| Start time | 2026-12-25 01:01:29 UTC |
| Starting commit | `178d72eb205a54149bdbb3d827d799bf9d4894f0` |
| Branch | `claude/experiment-agent-b` |

## Development use

**Measured** from the session log, up to 01:07:23 UTC. The call that wrote this file, the commit and the closing message are not included.

| Measure | Value |
|---|---|
| Elapsed time | 5.9 minutes |
| Model calls | 19 |
| Uncached input tokens | 35 |
| Output tokens | 40,600 |
| Cache writes | 513,239 |
| Cache reads | 3,710,280 |
| Subagents, external model, audio or paid API calls | 0 |

- **Shared session.** This session had already done other work, so part of the cache use is carried-over context and not the cost of this story alone.
- **Model:** recorded in the session's own details and left out of this file, because the environment does not allow model names in pushed files.
- **Effort level:** unavailable. The session does not report it.

## The story

| Measure | Value | Basis |
|---|---|---|
| Word count | 594, without the title | Measured |
| Listening time | 3:57 at 150 words a minute; 4:14 at 140; 3:42 at 160 | Estimate from word count; no audio was made |
| Reading grade, names left out | 8.1 | Measured, project checker |
| Reading ease, names left out | 70.0 | Measured, project checker |
| Reading grade and ease, names kept | 9.6 and 60.2 | Approximate, from a simple syllable counter |
| Average sentence | 19.2 words | Measured, project checker |
| Substantive revision passes | 4 after the first draft | Counted |

## Documents consulted

- **Primary sources and scholarship:** listed in `Source-Notes.md`.
- **Project rules:** `CLAUDE.md` (source fidelity and accessibility sections).
- **Church Family Tree brief engine:** `README.md`, `Foundation.md`, `Focus.md`, `Length.md`, `Bar.md`, all of `standard/`, `kinds/story.md`, `kinds/story-shapes.md` and `steps/write.md`.
- **World records:** `pahc.quote.polycrates-to-victor` and `pahc.contested.rome-monepiscopacy-dating`.
- **Family Tree data:** `world-census.json`, for titles, people and links only.

## Not consulted

The existing telling of this story and its folder were not opened, nor was any log discussing it. Its file names and title appeared in search results. No other branch or experiment output was consulted for this work. This session wrote Experiments 1 and 2 on other subjects, and their context was present.

## Validation tools

- `Engine/checks/check_brief.py`, run on each draft: length, reading level, long sentences and stock patterns. No hard limit is broken.
- A script confirming that cited line ranges in Eusebius hold the passages claimed.
- A small script for names-kept readability and listening time.
