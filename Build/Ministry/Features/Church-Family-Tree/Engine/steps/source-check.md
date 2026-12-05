# Step: the source check

**Run by** a fresh Opus hand that has seen no draft or report. **Reads** this page, `Bar.md`, `standard/rigor.md`, `Focus.md`, `Length.md`, the research file, and the source files at the lines cited. **Makes** one report.

Do not rewrite: the author mends. Give findings as `Bar.md` says, under How findings are given.

Every report opens with these lines, then one table: each sentence, held or not held, and each finding with its bar number, its file and lines, and what is wrong.

```
sentences: <n>
not_held: <n>
findings: <n>
bars: <each bar number cited, with commas>
```

## On a plan

Read `Plan.md`. Write `Plan-Check.md`.

- Is each sentence of the short telling held by its rows (bar 1 to 9)?
- Is each claim the size of its sources (bar 25)?
- Do the center and the weights match what the research counts in their own record (bar 27)? Does an outsider's account set them?
- Is either side of the record left out (bar 28)?
- Does each piece that is out have its one home (bar 29)?
- Search the Library (`cic/texts/`) by each form of the subject's name. Is a held source missing (bar 28)?

## On a brief

Read the brief and `Evidence.md`. Write `Source-Check.md`.

1. Render each quote into today's English yourself, from its original-language line, or from the printed wording where no original is held. Then read and compare the brief's rendering. Keep your rendering in the report.
2. Test every sentence against bar 1 to 9, 15, 18, 22 and 25.
3. Test the brief as a whole against bar 27, 28 and 29.
4. Where you find a writer's error that the research left room for, add the wording to its Do not say list.
5. Run `python checks/check_brief.py work/<slug>`. For each sentence past 25 words it lists, say whether it carries a chain of events or should be recast, and for each long paragraph, whether it holds one idea. A sentence or paragraph to recast is a bar 20 finding.

## On a mend

Read the sentences `Evidence.md` lists as changed or added, with the sentence on either side of each. Write `Recheck.md`.

1. Test each with the tests above.
2. Rule on each finding listed under Disputed: it stands, or it falls, with one line of reason. A finding that stands and was not mended counts as open.

`findings` in this report counts what is still open.
