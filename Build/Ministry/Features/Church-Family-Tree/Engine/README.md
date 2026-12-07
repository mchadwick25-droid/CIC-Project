# The brief engine

How every Church Family Tree brief is made and checked. Each file has one job; each rule, one home.

## The files

| File | Its job | Read by |
|---|---|---|
| `Foundation.md` | The witness rule, what a brief is, its readers | Every hand |
| `standard/` | How a brief is written | The author, the checks |
| `Focus.md` | Whose story a brief tells, and its weight | Research, the author, the checks |
| `Length.md` | What goes in, where the rest goes, parts | Research, the author |
| `Bar.md` | The one list of what blocks | The author, every check |
| `steps/` | One page a step; `coordinator.md` gives their order | Its hand |
| `templates/` | Blank forms | Whoever fills them |
| `checks/` | Scripts that count, check and build Mark's pages | The coordinator |
| `Lock.md` | The locked engine and its change orders | Every change |
| `models/<kind>/` | Approved briefs of a kind (`steps/batch.md`) | The author |
| `judged/` | Briefs Mark has judged (`steps/judged-set.md`) | The coordinator |
| `../Tradition-Briefs/` | Brief folders, in their tradition's (`steps/thread.md`); the waiting and lessons lists | Every hand |

## Paths

A path that begins `cic/`, `cic-website/`, `cft-website/`, `tools/`, `engine/` or `Build/` starts at the repo root. Other paths, and this folder's scripts, start here; run the repo's tools from the root.

## Where each topic lives

| Topic | File |
|---|---|
| Witness; the two readers; the six seats; the test | `Foundation.md` |
| Sources; dates; a claim's size; quotes; the evidence record | `standard/rigor.md` |
| When a source is named aloud | `standard/witness-aloud.md` |
| The narrator; their own voice; explaining; names; tells | `standard/craft.md` |
| Opening, order and ending; parts; sentences; paragraphs; the screen | `standard/telling.md` |
| Words; today's English; reading level; talking down | `standard/accessibility.md` |
| The center; weights; the whole record; each kind's row; eras and rivers | `Focus.md` |
| Homes; the part; tops; the waiting list | `Length.md` |

## Changing the engine

1. Rewrite the line the change touches, in the topic's one file. No file restates another.
2. Run `checks/check_pages.py`, `check_lock.py` and `replay.py`. A page over its limit fails, as does a locked file changed without Mark's change order (`Lock.md`).
3. Run the judged set (`steps/judged-set.md`). If the checks miss Mark's verdicts, undo the change.
4. The pages carry no history. The reason and Mark's words go in `Build/Ministry/Features/Church-Family-Tree/Decision-Log.md`, naming the file.
5. One session's changes reach `main` together, in one pull request apart from brief work.
6. Nothing changes during a batch.
7. When a test fails, change the design. Never patch it.

## Limits

`README.md` 400 words; `Foundation.md`, `Focus.md`, `Length.md`, `standard/` 600, `standard/craft.md` 630; steps 400, `steps/research.md` 420, `steps/card.md` 410; `Bar.md` 1,100. Only Mark changes a limit.
