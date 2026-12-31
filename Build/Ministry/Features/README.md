# Build/Ministry/Features — index

One folder per in-development, not-yet-core-app feature. Each folder holds
everything about that feature — design, decision log, launch prompts, exploration
code references — until a deliberate, logged step merges it into `cic-poc/`,
`cic-website/`, or `worlds/`. Check a feature's own `Integration-Notes.md` for
exactly what has and hasn't crossed that line.

| Feature | Status |
|---|---|
| [Atlas-World-Map](Atlas-World-Map/README.md) | Live on `cic-website/`; deeper app integration built, unmerged, gated on a Tier A/B scope decision |
| [Guided-Questions](Guided-Questions/README.md) | Content-complete, no UI code yet; original gating condition (Representative Modes landing) no longer applies — Representative-Modes was dropped 2026-09-21; re-scope this row when its next step is decided |
| [Hosted-Tour](Hosted-Tour/README.md) | Archived 2026-09-21 (`Archive/Tour-Experience-Module-Phase2/Hosted-Tour-Phase1/`), Mark's call. Phase One demo built (Chloe), not integrated |
| [Full-UX-Design](Full-UX-Design/README.md) | V1.0 approved; visual identity live in `cic-poc/`/`cic-website/` |
| [Prototype-Testing](Prototype-Testing/README.md) | Active pilot program |
| [Website](Website/README.md) | Active; a held-back launch prompt awaits a world-build dependency |
| [Source-Library](Source-Library/README.md) | Design approved to proceed 2026-10-14; every citation links to the passage in our own Library. Build starts after the pilot launches, desert first |
| [Shared-Events](Shared-Events/README.md) | Exploring and sourcing, 2026-10-17: councils, gatherings and confessions told on the Atlas outside any one tradition; 77 candidates agreed, sources being found first |
| [Conversation-Chooser](Conversation-Chooser/README.md) | Design converged 2026-10-19: a hand of five cards dealt from a deck replaces the chair strips and the table launch; build plan written, nothing built |
| [Question-Coverage](Question-Coverage/README.md) | Design and research, 2026-10-25: visitor-side question repository, coverage maps across the twelve built worlds, acquisition and record worklists. Proposals only; no build, record or method change |
| [V7-Controlled-Test](V7-Controlled-Test/README.md) | Controlled test approved 2026-11-03 (Answering-From-Sources Decision-Log 75): reading cards and a switched-off B arm against the saved production baseline (fleet graded run 1) on alx, pahc and syr, with a $12 cap. Plan and specs written; no chunk started |
| [Church-Family-Tree](Church-Family-Tree/README.md) | Live at www.churchfamilytree.com. Its texts are being replaced, piece by piece, by new narratives, recordings and films; the earlier brief system went to the Archive on 2026-12-31 |
| [Brief-Videos](Brief-Videos/README.md) | Pilot approved to proceed 2026-12-10: Scattered Households, rendered by code from the brief's recording; code in `Sandbox/Brief-Videos/`. On the Faithways Studio YouTube channel; the tree page plays it with a click-to-load player once its YouTube id is entered (2026-12-14). No second episode started |
| [DeepSeek-Trial](DeepSeek-Trial/README.md) | Live test `deepseek-voice-trial` run 2026-12-17 ($5 cap, $1.75 spent): DeepSeek V3.2 and Amazon Ergo 1.0 against Sonnet 4.6 and October's Sonnet 4.5, read blind. Report filed; decisions are Mark's |

Not here: Communication/Branding, Marketplace, Organization, Funding, and
Scholarly-Review stay as their own top-level Ministry domains — they're not scattered
the way these were, so they didn't need this treatment.

Dropped 2026-09-21 (Mark's own call): Brand-Messaging-Rework (done through
another process), Representative-Modes (4-lane rollout too complex, not
valued), Backend and Front-End-Integration-Strategy (both superseded — the
project now runs on Amazon Bedrock), Increment-1-Build (`Archive/Ministry-Early-Days-2026-07/Features/Increment-1-Build/`), and Level2-Mobile-Popover (`Archive/Ministry-Early-Days-2026-07/Features/Level2-Mobile-Popover/`). Tour-Experience-Module-Phase2 moved to
`Archive/Tour-Experience-Module-Phase2/` — not dropped, just on hold for a
while and likely to come back as a different approach.
