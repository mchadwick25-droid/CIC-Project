export const meta = {
  name: 'library-context-audit',
  description: 'Independent audit of finished context records, with every confirmed error mended',
  phases: [{ title: 'Audit' }, { title: 'Mend' }],
}
const F = 'Build/Ministry/Features/Library-Context'
const N = { type: 'integer' }
const AUDITED = { type: 'object', properties: { works: { type: 'array', items: { type: 'object', properties: { key: { type: 'string' }, items_read: N, errors: { type: 'array', items: { type: 'object', properties: { item: { type: 'string' }, severity: { type: 'string', enum: ['serious', 'minor'] }, kind: { type: 'string' }, what: { type: 'string' }, evidence: { type: 'string' }, fix: { type: 'string' } }, required: ['item', 'severity', 'kind', 'what', 'evidence', 'fix'] } }, useful: { type: 'string' } }, required: ['key', 'items_read', 'errors'] } } }, required: ['works'] }
const nums = []
for (let n = args.start; n < args.end; n++) nums.push(n)
let items = 0, serious = 0
const show = n => `Your work is printed by: python3 Sandbox/library-context/batches.py show ${args.file} ${n}`
const out = await pipeline(nums,
  n => agent(`Work in /home/user/CIC-Project. Read ${F}/Brief.md first. You are the independent auditor. Change no file, start no agents. This record has been written and checked; judge it afresh. ${show(n)}\nFor every claim and passage, open the anchored lines and what surrounds them in cic/texts/ and try to refute the item. Look hardest at three faults found in this group: a view the editor only reports given as the editor's own, a disputed point given as settled when another held text disagrees, and a damaged or displaced scan read as sense. Report each error as serious or minor by the brief's definitions, with the line that proves it and the exact fix. Report no error you cannot show from the text, and do not inflate. Texts are large: use grep -n, sed -n and line ranges.`,
    { label: `audit ${n}`, phase: 'Audit', model: 'opus', schema: AUDITED }),
  async (a, n) => {
    if (!a) return { n, failed: true }
    const errs = a.works.flatMap(w => w.errors)
    items += a.works.reduce((s, w) => s + w.items_read, 0)
    serious += errs.filter(e => e.severity === 'serious').length
    log(`audit so far: ${serious} serious in ${items} items`)
    if (errs.length) await agent(`Work in /home/user/CIC-Project. Read ${F}/Brief.md first. An independent auditor found these errors in one record. ${show(n)}\nOpen the lines, confirm each error, mend it in the record and run python3 Sandbox/library-context/sheets.py check on it until it passes. If the auditor is wrong, leave the item and say why. Change no other file, commit nothing, start no agents.\n${JSON.stringify(a.works)}`, { label: `mend ${n}`, phase: 'Mend', model: 'opus' })
    return { n, audit: a }
  })
return { items, serious, out }
