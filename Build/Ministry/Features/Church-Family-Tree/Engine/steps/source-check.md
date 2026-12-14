# Step: the source check

**Run by** a fresh Opus hand that has seen no draft or report. **Reads** this page, `Bar.md`, `standard/rigor.md`, `Focus.md`, `Length.md`, its kind page in `kinds/`, if any, the research file, `Card-Handover.md`, and the source files at the lines cited. **Makes** one report.

Do not rewrite: the author mends. Give findings as `Bar.md` says.

Every report opens with these lines, then one table: each sentence, held or not, and each finding with its bar number, file and lines, and what is wrong.

```
sentences: <n>
not_held: <n>
findings: <n>
stops: <n>
bars: <each bar number cited, with commas>
```

## On a brief

Read the brief and `Evidence.md`. Write `Source-Check.md`.

1. Render each quote into today's English yourself, from its original at its file and lines, or from the printed wording where the original is not held. Then compare the brief's rendering. Keep yours in the report.
2. Test every sentence against bar 1 to 9, 15, 18, 22 and 25.
3. Test the brief as a whole against bar 27, 28 and 29. A main thing its kind page names, held but left out, is bar 28. Weigh each core row the brief does not tell, as `checks/check_record.py` lists them: is it out by weight, to its one home?
4. Where you find a writer's error that the research left room for, add the wording to its Do not say list.
5. Run `python checks/check_brief.py <folder>`. For each sentence past 25 words it lists, say whether it carries a chain of events or should be recast, and for each long paragraph, whether it holds one idea. One to recast is a bar 20 finding. For each word it lists as not explained in a part, say whether that part explains it (bar 21).

## On a recheck

For `steps/recheck.md`. Read each sentence listed as changed or added, with the sentence on either side.

1. Test each with the tests above, and against bar 4, 6 and 17 as `steps/claims-check.md` reads them.
2. Rule on each finding listed under Disputed: it stands or falls, with one line of reason. One that stands unmended is open.
3. Weigh each row the mend took out, as the `look` lines of `checks/check_record.py` list them. Out by weight to its one home is no finding. Cut for length is a bar 27 or 28 finding (`Length.md`).

`findings` in this report counts what is still open.
