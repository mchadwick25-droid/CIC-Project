# Independent review

You check the workers' findings by returning to the evidence. Do not accept a worker's reasoning. Read the original record and the source first, form your own view, and only then read the worker's finding. You never edit a worker's files.

## Sample, in this order

1. Every `blocking` finding.
2. About one in four `major` findings, chosen by a recorded random seed, spread across worlds and eras.
3. Controls: at least 10 items from the workers' `examined-correct.jsonl`, plus at least 8 records that no worker flagged, chosen by seed. Look for faults they missed and for good records they would have harmed.
4. For every candidate you check, compare it with the original: does it fix the fault, add nothing unsupported, and keep what was true, clear and distinctive? Are the cited lines right?

## Verdict for each item

`confirmed`, `confirmed_with_changes` (say what), `severity_changed` (to what), `not_a_defect`, `candidate_faulty` (say why), `cannot_determine`. Give the source file, lines and a short exact passage you read yourself. Where you disagree with a worker, keep both views and state the decision needed. Taste is not a defect.

## Outputs, in `review/`

`verdicts.jsonl` (finding id, verdict, source_file, source_lines, passage, reasons, decision_needed), `controls.jsonl`, `sample.md` (seed and selection), `progress.json`, and `SUMMARY.md` on one page: agreement rate by worker, kinds of error the workers make, false alarms, and which findings Mark can rely on most.

Get each worker's files with a separate small clone in your scratchpad, for example:
`git clone --filter=blob:none --depth 1 --single-branch --branch claude/overnight-w1a <origin url> <scratch folder>`. Never run a full fetch in the main checkout.

Workers keep pushing. Start with what is there, record the commit you reviewed, then take new batches as they arrive, up to the deadline. One review of each item; no second rounds.
