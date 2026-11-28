# Church Family Tree: project manager status, 2026-11-28

For the project manager's first turn and each hand-over (`Brief-Kit/roles/project-manager.md`). Facts only. Rulings are in `Decision-Log.md`; open gaps in `Open-Gaps.md`.

## What is on the tree site

- The tree site, churchfamilytree.com, deploys from `main` (`README.md`, status line; `Build/Ministry/Operations/Standing/CiC_Promotion_Runbook.md`, "What does not go through this": Cloudflare tracks `main`, Mark, 2026-09-20). A story is on the site once its pull request merges into `main` and the deploy succeeds.
- `main` was at `40b5ddda7` (PR #1864) when this page was last updated. Era 1: 29 people and councils on the kit (`Story-Ledger.md`).
- Released and on `main`: Tertullian, Cyprian, Justin Martyr and Bardaisan of Edessa (#1860), Suetonius (#1863, merge `40965a636`; 506 words, grade 8.3, option C text; Open-Gaps 462), the card sweep (#1855), the timeline layout (#1856), and the recordings (#1861): 21 people in Alice, and the 4 built-world briefs in Daniel. The House Church recording matches its current brief (Open-Gaps 454).
- The container cannot fetch churchfamilytree.com. Mark checks by eye. He has not checked the site since #1856.

## `live`, which the tree does not wait on

- `live` is the branch the conversation engine on Render deploys from, and Mark's "reviewed signal" of what has shipped. It does not gate the tree's pages.
- `live` is at `03937ba75` (PR #1756, 2026-11-21). Since then 91 merge commits on `main` are not on it: about 64 pull requests, #1799 to #1862, and the branch syncs inside them.
- Promotion is Mark's call, through the runbook. The project manager may prepare it and bring it to him; never does it.
- Earlier versions of this page called these merges "waiting for the live site". That was wrong for the tree.

## Running now

- **Batch 14: Methodius of Olympus, the Antiochene church (third century), the Anatolian church (third century).** Session `session_01JMNsSC6umpgjx8kHgeLS8B`, branch `claude/cft-batch-14`, started on Mark's "yes start the first batch, cap it at $20", research on his "yes start batch 14 research". The cap is $20 for the batch. All three are researched; it is at the hearts stop and waits on Mark for: Methodius's tier (the hand proposes Ordinary, about 450 words, at target); whether the Antiochene and Anatolian are the Open-Gaps 456 shape (both hands judged not); and a census correction for two of Methodius's modern-only claims. Outline checks wait for his answer. Cost: the session's record showed about $14.00 of the $20 before the last research hands finished (three Opus hands, about 934,000 tokens, not yet priced), so the cap is close. The batch session reports its stops to Mark, with a one-line summary to the project manager.
- **Suetonius** finished: PR #1863 merged, session cost $6.14 of the $9 cap. Its production deploy had not been seen when it reported. Session `session_01JMNsSBhLCiqoinYDig3YCK` is idle.
- Mark said he will work directly with the batch session, because relaying through the project manager doubles the cost. The project manager sends no messages to it unless he asks.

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

1. Batch 14 (above). Suetonius is released.
2. The Valentinian/Gnostic and Palestinian traditions (old short texts, D). First check whether the sources hold more than the live text uses. The Valentinian/Gnostic may be the Open-Gaps 456 shape.
3. The thin traditions, with their cards: Danubian Latin, Modalist Monarchianism, Bardaisanite (Open-Gaps 417, 437).
4. The era 1 brief, revised to option b.
5. Then the nine at C or better: Clement, Tatian, Pamphilus, Tacitus, Valentinus, Hippolytus, Anatolius, Origen, Lactantius. Then the tools cleanup in Open-Gaps.

The cards not yet in the new layout are listed in `Handover_era1_2026-11-28.md`.
