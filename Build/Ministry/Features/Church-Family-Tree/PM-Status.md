# Church Family Tree: project manager status, 2026-11-28

For the project manager's first turn and each hand-over (`Brief-Kit/roles/project-manager.md`). Facts only. Rulings are in `Decision-Log.md`; open gaps in `Open-Gaps.md`.

## What is on the tree site

- The tree site, churchfamilytree.com, deploys from `main` (`README.md`, status line; `Build/Ministry/Operations/Standing/CiC_Promotion_Runbook.md`, "What does not go through this": Cloudflare tracks `main`, Mark, 2026-09-20). A story is on the site once its pull request merges into `main` and the deploy succeeds.
- `main` was at `d42cd974` (PR #1862: the one-rulebook kit, the charter and this page) when this page was written. Era 1: 29 people and councils on the kit (`Story-Ledger.md`).
- Released and on `main`: Tertullian, Cyprian, Justin Martyr and Bardaisan of Edessa (#1860), the card sweep (#1855), the timeline layout (#1856), and the recordings (#1861): 21 people in Alice, and the 4 built-world briefs in Daniel. The House Church recording matches its current brief (Open-Gaps 454).
- The container cannot fetch churchfamilytree.com. Mark checks by eye. He has not checked the site since #1856.

## `live`, which the tree does not wait on

- `live` is the branch the conversation engine on Render deploys from, and Mark's "reviewed signal" of what has shipped. It does not gate the tree's pages.
- `live` is at `03937ba75` (PR #1756, 2026-11-21). Since then 91 merge commits on `main` are not on it: about 64 pull requests, #1799 to #1862, and the branch syncs inside them.
- Promotion is Mark's call, through the runbook. The project manager may prepare it and bring it to him; never does it.
- Earlier versions of this page called these merges "waiting for the live site". That was wrong for the tree.

## Running now

- **Batch 14: Methodius of Olympus, the Antiochene church (third century), the Anatolian church (third century).** Session `session_01JMNsSC6umpgjx8kHgeLS8B`, started on Mark's "yes start the first batch, cap it at $20", research on his "yes start batch 14 research". The cap is $20 for the batch. The Antiochene may be the Open-Gaps 456 shape; research flags it before any outline. The batch session reports its stops to Mark, with a one-line summary to the project manager.
- **Suetonius release.** Session `session_01JMNsSBhLCiqoinYDig3YCK`, branch `claude/cft-story-suetonius`, pushed at `3c66f9b7`. Mark's words: "recall and fix" (the line: a later writer may be named for what he did with the text, never for his argument about what happened); "c" (undo the cut and the one-phrase patch, redo the passage properly); "1, raise it to $9". The session's cap is $9 in total, about $2.8 spent when raised. It records the first cut and both recall checks (`Final_Check_Recall.md`, `Final_Check_Recall_2.md`) and keeps them. No pull request is open.
- Mark said he will work directly with these two sessions, because relaying through the project manager doubles the cost. The project manager sends no messages to them unless he asks.

## Waits on Mark

1. **The sample faults.** Ephrem (Open-Gaps 458), Moses the Black (457) and John Wesley (459). The recommendation was one change order for all three. He has not ruled.
2. **The kit shape for traditions known only through their opponents or their own writings** (Open-Gaps 456).
3. **A possible change order on the 18 cards dated through a named editor** (Open-Gaps 452).
4. **A check of the site by eye** after #1856, and the promotion of `main` to `live`.
5. Whether to regrade Justin Martyr or Bardaisan (Open-Gaps 460, 461). The recommendation was no.

## Open items

| Item | Branch @ commit | Where it stands |
|---|---|---|
| Clement rework | `claude/cft-rework-clement` @ `cc2431088` | Set aside: stories at C or better wait until every D and F is done. |
| Methodius fixes | `claude/cft-release-batch12-13` @ `8e6583f11` | Held; the earlier live text stays (Open-Gaps 451). Batch 14 rebuilds the story new. |
| `praat-parselmouth` | none | Every recording session must have it installed (`pip install praat-parselmouth`). `Build/tools/check_narration_chunk.py` needs it for the pitch check. |

Every earlier manager's session is archived. Mark archived the Suetonius grade session, the Justin Martyr sessions and the Justin and Bardaisan release session on 2026-11-28. The Justin and Bardaisan release session still showed an unpushed-work flag when archived; its pull request #1860 had merged.

Daniel's voice reference is recorded (Decision-Log, "Daniel's voice reference is recorded", 2026-11-28): −23.4 LUFS, 136 Hz, in `Build/tools/tree-narration-voice-references.json`. Tradition and council runs are gated like Alice's.

## Next stories, era 1 order

1. Suetonius (above), then batch 14 (above).
2. The Valentinian/Gnostic and Palestinian traditions (old short texts, D). First check whether the sources hold more than the live text uses. The Valentinian/Gnostic may be the Open-Gaps 456 shape.
3. The thin traditions, with their cards: Danubian Latin, Modalist Monarchianism, Bardaisanite (Open-Gaps 417, 437).
4. The era 1 brief, revised to option b.
5. Then the nine at C or better: Clement, Tatian, Pamphilus, Tacitus, Valentinus, Hippolytus, Anatolius, Origen, Lactantius. Then the tools cleanup in Open-Gaps.

The cards not yet in the new layout are listed in `Handover_era1_2026-11-28.md`.
