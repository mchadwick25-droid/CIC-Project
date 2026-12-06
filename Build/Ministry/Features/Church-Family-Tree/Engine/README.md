# The brief engine

How every brief on the Church Family Tree is made and checked. Each file has one job. Each rule has one home.

## The files

| File | Its job | Read by |
|---|---|---|
| `Foundation.md` | The witness rule, what a brief is, its readers | Every hand |
| `standard/` | How a brief is written | The author, the checks |
| `Focus.md` | Whose story a brief tells, and its weight | Research, the author, the source check |
| `Length.md` | What goes in, where the rest goes, parts | Research, the author |
| `Bar.md` | The one list of what blocks | The author, every check |
| `steps/` | One page a step; `coordinator.md` gives their order | The hand that runs it |
| `templates/` | The blank forms | Whoever fills them |
| `checks/` | The scripts that count and build Mark's pages | The coordinator, the author |
| `models/<kind>/` | The approved briefs of a kind (`steps/batch.md`) | The author |
| `judged/` | The briefs Mark has judged (`steps/judged-set.md`) | The coordinator |
| `work/` | Each brief in the making, the waiting list, the lessons list | Every hand |

## Paths

A path that begins `cic/`, `cic-website/`, `cft-website/`, `tools/`, `engine/` or `Build/` starts at the repo root. Every other path starts at this folder. Run this folder's scripts here, and the repo's tools from the repo root.

## Where each topic lives

| Topic | File |
|---|---|
| Witness; the two readers; the six seats; the test | `Foundation.md` |
| Old and modern sources; dates; the size of a claim; quotes; the evidence record | `standard/rigor.md` |
| When a source is named aloud | `standard/witness-aloud.md` |
| The narrator; their own voice; explaining; names; tells | `standard/craft.md` |
| Opening, order and ending; parts; sentences; paragraphs; the screen | `standard/telling.md` |
| Words; today's English; reading level; talking down | `standard/accessibility.md` |
| The center; weights; the whole record; each kind's row; eras and rivers | `Focus.md` |
| Homes; the part; tops; the waiting list | `Length.md` |

## Changing the engine

1. Find the topic's one file and rewrite the line the change touches. No file restates another.
2. Run `python checks/check_pages.py`. A page over its limit fails.
3. Run the judged set (`steps/judged-set.md`). If the checks miss Mark's verdicts, undo the change.
4. The pages carry no history. The reason and Mark's words go in `Build/Ministry/Features/Church-Family-Tree/Decision-Log.md`, naming the file.
5. One session's changes reach `main` together, in one pull request apart from brief work.
6. Nothing changes during a batch.
7. When a test fails, change the design. Never patch it.

## Limits

`README.md` 400 words; `Foundation.md`, `Focus.md`, `Length.md`, `standard/` 600, `standard/craft.md` 630; steps 400, `steps/research.md` 420, `steps/card.md` 410; `Bar.md` 1,100. Only Mark changes a limit.
