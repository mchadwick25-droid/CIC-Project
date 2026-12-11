# The brief engine

How every narrated brief on the Church Family Tree is made and checked. Each file has one job, and each rule one home.

## The files

| File | Its job | Read by |
|---|---|---|
| `Standard.md` | What a brief is and how it is written | The author |
| `shapes/<kind>.md` | One kind's through-line, shape and length | The author, the research hand |
| `models/<kind>/` | The fixed model brief of a kind, with its plan and evidence record | The author, the comparing hand |
| `steps/research.md` | Gathering what the sources hold | The research hand |
| `steps/plan.md` | The one-page story plan | The author |
| `steps/write.md` | Writing, the evidence record, the card handover, the mend | The author |
| `steps/source-check.md` | The rigor tests | The source checker |
| `steps/listeners.md` | The listeners' questions | The five listeners |
| `steps/compare.md` | The side-by-side with the model | The comparing hand |
| `steps/coordinator.md` | The order of work, the stops, the records | The coordinator |
| `templates/` | The blank research file, plan, evidence record and card handover | Whoever fills them |
| `checks/check_pages.py` | Holds each page to its word limit | Whoever changes a page |
| `checks/check_brief.py` | A brief's sentence lengths, reading level and tells | The author |

## Where each topic lives

| Topic | File |
|---|---|
| Life leads; witness; quotes; names; sentences; reading level; tells | `Standard.md` |
| What a through-line covers; a kind's length figures; a kind's own source rule | `shapes/<kind>.md` |
| Dates; old and modern sources; confidence levels; sorting by home; help or attack | `steps/research.md` |
| Scenes; the opening's lean; never filling or cutting to a length; mentions of what is told elsewhere | `steps/plan.md` |
| What blocks a sentence | `steps/source-check.md` |
| The listeners' questions; what goes to the author | `steps/listeners.md` |
| Who runs what; stops; when a brief passes; the mend limit; the cost trace; the planted detail; the lessons list | `steps/coordinator.md` |

## Changing the engine

1. Find the topic's one file in the table above. Rewrite the line the change touches. Add a line only where none covers it.
2. No file restates another, and none says it changes another.
3. Run `python checks/check_pages.py`. A page over its limit fails: tighten or remove something to make room. Only Mark changes a limit.
4. Test the change against the kind's model before it stands. If the result is worse, undo it.
5. The pages carry no history. The reason, and Mark's words, go in `../Decision-Log.md`, naming the file.
6. Nothing changes during a batch. Mark rules on the lessons list when the batch ends.

## Limits

`README.md` 400 words. `Standard.md` 600. Each shape 300. Each step 400. The rest have none.
