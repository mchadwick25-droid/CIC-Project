# The brief engine

How every narrated brief on the Church Family Tree is made and checked. Each file has one job, and each rule has one home.

## The files

| File | Its job | Read by |
|---|---|---|
| `Foundation.md` | The witness rule, what a brief is, who it is for | Every hand |
| `standard/rigor.md`, `craft.md`, `accessibility.md` | How a brief is written | The author, the checks |
| `Focus.md` | Whose story a brief tells, and what sets its weight | Research, the author, the source check |
| `Length.md` | What goes in, where the rest goes, parts and tops | Research, the author |
| `Bar.md` | The one list of what blocks | Every check |
| `steps/` | One page for each step | The hand that runs it |
| `templates/` | The blank research file, plan, evidence record and card handover | Whoever fills them |
| `models/<kind>/` | Two or three approved briefs of a kind, one of them a thin record, each with its plan and evidence record | The author |
| `judged/` | The judged set: briefs Mark has judged, good and failed, with his verdicts | Whoever changes the engine |
| `checks/` | The scripts that count, and that build Mark's pages | The coordinator, the author |

## Where each topic lives

| Topic | File |
|---|---|
| Witness; the readers; the six seats; the test | `Foundation.md` |
| Old and modern sources; dates; naming a witness; the size of a claim; quotes | `standard/rigor.md` |
| The narrator; explaining; names; opening, order and ending; tells | `standard/craft.md` |
| Words; sentences; paragraphs; reading level; talking down | `standard/accessibility.md` |
| The center; weights; the whole record; each kind's row; eras and rivers | `Focus.md` |
| Homes; the part; tops; the waiting list | `Length.md` |
| Order of work; who runs what; passing; rounds; proving and running; a batch | `steps/coordinator.md` |

## The judged set

Every check must reach Mark's verdicts on the judged set. It is run again after every change to the engine. A check that cannot reach them is changed or dropped. The writer never sees a failed brief.

## Changing the engine

1. Find the topic's one file. Rewrite the line the change touches. Add a line only where none covers it.
2. No file restates another.
3. Run `python checks/check_pages.py`. A page over its limit fails: tighten or remove something to make room. Only Mark changes a limit.
4. Run the judged set. If the checks no longer reach Mark's verdicts, undo the change.
5. The pages carry no history. The reason, and Mark's words, go in `../Decision-Log.md`, naming the file.
6. Nothing changes during a batch.
7. When a test fails, change the design. Never add a line to patch it.

## Limits

`README.md` 500 words. `Foundation.md` 300. Each standard page 650. `Focus.md` 550. `Length.md` 450. `Bar.md` 950. Each step 620. The templates and scripts have none.
