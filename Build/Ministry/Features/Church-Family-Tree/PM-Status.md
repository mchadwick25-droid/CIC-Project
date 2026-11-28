# Church Family Tree: project manager status, 2026-11-28

For the project manager's first turn (`Brief-Kit/roles/project-manager.md`). Facts only. Rulings are in `Decision-Log.md`; open gaps in `Open-Gaps.md`.

## Live on `main`

- `main` is at `f71c70df2` (PR #1860: Justin Martyr and Bardaisan of Edessa released; Open-Gaps 460, 461).
- The kit on `main` has the editor's review, two equal gates and the small Sonnet thread (#1857, #1858, #1859). Era 1: 29 people and councils on the kit (`Story-Ledger.md`).

## On `claude/zen-fermi-90u0qv`, not yet on `main`

One pull request into `main` is still to come, once the paragraph times are done. It carries:

- the one-rulebook change: every check judges against the bar; the grade and blind comparison are trend measures;
- Alice as the people voice, and the loudness target;
- the recording run: 20 people in Alice, and the 4 built-world briefs in Daniel. The House Church recording now matches its current brief (Open-Gaps 454; handover item 4);
- the two-level management change, the project manager's charter and the calibration's two grade fixes (Decision-Log, 2026-11-28).
- The paragraph times for the new recordings are still being remade by another process (`cft-website/audio/tree/paragraph-times.json`; last committed at `29c936aeb`). That process also has an uncommitted edit to `Build/tools/align_tree_narration.py`. Leave both files to it.
- This branch's kit edits still need their one targeted independent check before they merge (Kit, Keeping the kit clean).

## Waits for `live` promotion

- `live` is at `03937ba75` (PR #1756, 2026-11-21). Since then, 60 merges on `main`, #1799 to #1860, are waiting. This branch joins them once it merges.
- Promotion is Mark's call, through `Build/Ministry/Operations/Standing/CiC_Promotion_Runbook.md`. The project manager may prepare it and bring it to him.

## Waits on Mark

1. **The Ephrem sample.** Whether to fix its three source faults by change order (Open-Gaps 458). He has not ruled. The other two samples also have open source faults: Moses the Black (457) and John Wesley (459).
2. **A voice reference for Daniel**, so that tradition and council runs are gated like Alice's. Measured today: about −23.1 LUFS and 137 Hz, before gain.
3. **The rest of the handover's list** (`Handover_era1_2026-11-28.md`, item 4):
   - the kit shape for traditions known only through their opponents or their own writings (Open-Gaps 456);
   - a possible change order on the 18 cards dated through a named editor (Open-Gaps 452);
   - a check by eye of the site after #1856.
4. Whether to regrade Justin Martyr or Bardaisan, or take their notes, if he wants (Open-Gaps 460, 461).

## Open items

| Item | Branch @ commit | Where it stands |
|---|---|---|
| Suetonius, recall and fix | `claude/cft-story-suetonius` @ `4ccf84717` | Mark ruled "recall and fix" (Decision-Log, "Suetonius: recall and fix", 2026-11-28). The fix is not applied on the branch: the brief still has the "later scholar" clause and the monk paragraph, and the card still has the Ruinart reference. Release session `session_01JMNsSBhLCiqoinYDig3YCK` holds a release commit, `fe293da6`, made before the recall, local and not pushed. Its local checks were unfinished. It is waiting for the manager, now archived, or for Mark himself, to confirm the recall. No pull request is open. Next: give it Mark's quoted words. Then the two cuts, the card change and one fresh Opus check come first, before the release goes into `main`. |
| Clement rework | `claude/cft-rework-clement` @ `cc2431088` | Set aside: stories at C or better wait until every D and F is done. |
| Methodius fixes | `claude/cft-release-batch12-13` @ `8e6583f11` | Held from release; the earlier live text stays (Open-Gaps 451). |
| Era 1 handover | `claude/cft-manager-handover-era1-2026-11-28` @ `b2f208b6a` | Copied onto this branch unchanged. |
| `praat-parselmouth` | — | Every recording session must have it installed (`pip install praat-parselmouth`). `Build/tools/check_narration_chunk.py` needs it for the pitch check. |

**Sessions stopped but not archived**, started by the last managers:

- `session_01JMNsSBFL1xuHWu4uoUK4q6`: Justin Martyr (trial, new kit).
- `session_01JMNsSCdV3pCkT7S3HDgAkx`: Justin Martyr (craft pass and release).
- `session_01JMNsSCr7ZSQaPAoibP1H6q`: release of Justin Martyr and Bardaisan.
- `session_01JMNsSAa1deC4rXzzS9AjJN`: Suetonius (trial 2, from scratch).
- `session_01JMNsSBkPWEcw4LP9J7pfBF`: Suetonius (grade, blind, page).
- `session_01JMNsSB5TSsR79v5JAoQnSx`: Justin Martyr (step 1).

## Next stories, era 1 order

From the handover, with Justin released. The ledger counts people and councils only, and lists none still to do in era 1. These are rebuilds, traditions and the era brief.

1. Suetonius: the recall and fix, then release (above).
2. Methodius of Olympus (whole-text D).
3. The Antiochene church, third century (whole-text D).
4. The Valentinian/Gnostic, Anatolian and Palestinian traditions (old short texts, D). First check whether the sources hold more than the live text uses.
5. The thin traditions, with their cards: Danubian Latin, Modalist Monarchianism, Bardaisanite (Open-Gaps 417, 437).
6. The era 1 brief, revised to option b.
7. Then the nine at C or better: Clement, Tatian, Pamphilus, Tacitus, Valentinus, Hippolytus, Anatolius, Origen, Lactantius. Then the tools cleanup in Open-Gaps.

The cards not yet in the new layout are listed in the handover.
