# Church Family Tree: project manager status, 2026-11-29 (hand-over 5)

For the project manager's first turn and each hand-over (`Brief-Kit/roles/project-manager.md`). Facts only. Rulings are in `Decision-Log.md`; open gaps in `Open-Gaps.md`.

## How the work runs now

- Disputed, see "Open with Mark": each batch runs one stage per session, ending at each of Mark's stops (Decision-Log, "A fresh batch session at each of Mark's stops; no dollar caps; the tree leaves Church in Conversation alone", 2026-11-29). There are no dollar caps on batch sessions. Recording runs keep their credit caps.
- The project manager watches a session by its numbers alone: `get_session` gives its cost (`usage.cost_usd`) and context (`context_usage.used_tokens`). It never reads a session's transcript. It reports a session past 60,000 tokens to Mark and stops nothing.
- Mark works directly with each batch session. The project manager sends it nothing unless he asks.
- The tree goes live when a pull request merges into `main` and the Cloudflare deploy succeeds. Church in Conversation and its `live` branch are not touched.
- The container cannot fetch churchfamilytree.com. Mark checks the site by eye.

## Settled today (Mark, 2026-11-29)

- Batch 14 (Methodius, Antiochene, Anatolian) is on `main`: PR #1867 merged. The kit change order, PR #1868, merged. Mark checks the site by eye.
- The era 1 finish plan, https://claude.ai/artifact/VTgkTRdEJ2LZFXxcmcqqib: Mark answered "a" (plan as laid out), then regrouped it in the sub-threads: Valentinian/Gnostic and the Palestinian church already pass, so their cards go to the card session. Batch 15 is now Danubian Latin, Modalist Monarchianism, the Bardaisanite current and the era 1 brief (`kinds/era.md`), with their cards. There is no batch 16. The page is up to date with this.
- Mark works directly with the sub-threads. The project manager sends them nothing unless he asks.

## Running now (numbers as last read)

- **Card session** `session_01JMNsSBSXCwMUXJc2pxLXTD`: $30.39, about 200,000 tokens at 03:23 UTC. Idle, waiting for Mark's word to merge the cards into the census and open the draft pull request. Review page https://claude.ai/artifact/WL5NhDMZtyQCP3hRm8BkbU (private; needs sharing). Its title says eight cards; whether it holds the Valentinian/Gnostic and Palestinian cards is not known to the project manager.
- **Batch 15, research stage** `session_01JMNsSA7QVLy5Ydz6iDJ9kS`: blocked on Mark. It asks him to confirm "a to all" on its slate questions, and whether Praxeas and the recalled letter go in the Modalist story or stay on the card (it recommends the card). Its parent, the slate session `session_01JMNsSDEuGdxvZy2ePq2DfP`, is idle and was launched with the old three stories.

## Open with Mark

- **What a stage is.** The kit (Part 3) and the Decision-Log entry of 2026-11-29 say a stage ends at each of Mark's four stops and the next starts in a fresh session. Mark says he never said that; the entry's numbered rules are the previous manager's reading of option "A" on https://claude.ai/artifact/FbiBg7opHcEUTkbD6B6YHB, which this manager did not open. His words on stages: "it should be when the drafts are done." No change order is written. Draft one only on his word, from his words, after reading that page.
- Batch 14 recording run: Methodius in Alice, the two traditions in Daniel, under a credit cap Mark names, sample first.
- Open-Gaps 464 (Methodius, modern-only Plato claim) and 467 (Anatolian card's unsourced line, unapplied Firmilian timeline note): his rulings.
- The era brief: the 28 November handover says it is "revised to option b"; no entry in `Decision-Log.md` or `Open-Gaps.md` says what option b is. Ask him before the era brief starts.

## What is left after batch 15

1. Era recording player: nothing on the site can play an era recording yet, because the narration manifest is keyed by entry. A small code session, before the era brief is recorded.
2. Recording runs after batch 15, in Daniel, each under 25,000 credits in Mark's words, sample first.
3. Close-out: era 1 checked against the definition (Decision-Log, 2026-11-26 and 2026-11-28); Mark looks at the site; the plan page updated; hand-over.

Left out by Mark's rulings: the nine already at C or better (Clement, Tatian, Pamphilus, Tacitus, Valentinus, Hippolytus, Anatolius, Origen, Lactantius); the Ebionites ("leave it"); Novatianism (B).

## Standing cautions for the next manager

- Quote only Mark's own words as his. Check any rule a hand-over attributes to him against the Decision-Log quotes before acting on it.
- Say what is known from a record and what is a guess. Do not rank guesses as findings.
- The last manager passed 60,000 tokens of context (191,000) and should have handed over earlier.

## Usage dashboard

"Church Family Tree use", https://claude.ai/artifact/DGSeJPe9pGmkCvoZ1zLj8P. To refresh it: run `python3 tools/cft_usage_report.py <outdir> 60` (the Cloudflare host is connected in the container), upload `cft_usage.json` to the dashboard as an asset, and point every dataset's `source.url` at the new upload with `updated` set. On 2026-11-29 at 01:49 UTC the figures had not moved since the last upload (154 visits in 60 days, almost none since 27 November).

## Open items

| Item | Branch @ commit | Where it stands |
|---|---|---|
| Clement rework | `claude/cft-rework-clement` @ `cc2431088` | Set aside: C or better is not upgraded this pass. |
| `praat-parselmouth` | none | Every recording session must have it installed (`pip install praat-parselmouth`) for `Build/tools/check_narration_chunk.py`. |
