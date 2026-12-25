export const meta = {
  name: 'library-context-production',
  description: 'Write Library context records on Sonnet, check every item on Opus, audit a sample independently',
  phases: [{ title: 'Write' }, { title: 'Check' }, { title: 'Audit' }, { title: 'Mend' }],
}
const F = 'Build/Ministry/Features/Library-Context'
const COUNT = { type: 'integer' }
const WROTE = { type: 'object', properties: { works: { type: 'array', items: { type: 'object', properties: { key: { type: 'string' }, passed_check: { type: 'boolean' }, claims: COUNT, passages: COUNT, note: { type: 'string' } }, required: ['key', 'passed_check', 'claims', 'passages'] } } }, required: ['works'] }
const CHECKED = { type: 'object', properties: { works: { type: 'array', items: { type: 'object', properties: { key: { type: 'string' }, passed_check: { type: 'boolean' }, items_opened: COUNT, serious_fixed: COUNT, minor_fixed: COUNT, deleted: COUNT, unusable: { type: 'boolean' }, note: { type: 'string' } }, required: ['key', 'passed_check', 'items_opened', 'serious_fixed', 'minor_fixed', 'deleted', 'unusable'] } } }, required: ['works'] }
const AUDITED = { type: 'object', properties: { works: { type: 'array', items: { type: 'object', properties: { key: { type: 'string' }, items_read: COUNT, errors: { type: 'array', items: { type: 'object', properties: { item: { type: 'string' }, severity: { type: 'string', enum: ['serious', 'minor'] }, kind: { type: 'string' }, what: { type: 'string' }, evidence: { type: 'string' }, fix: { type: 'string' } }, required: ['item', 'severity', 'kind', 'what', 'evidence', 'fix'] } }, useful: { type: 'string' } }, required: ['key', 'items_read', 'errors'] } } }, required: ['works'] }
const show = (n, one) => `Your works are printed by: python3 /tmp/claude-0/s/855528239306/scratchpad/show.py ${args.file} ${n}${one === undefined ? '' : ' ' + one}`
const common = `Work in /home/user/CIC-Project. Read ${F}/Brief.md first and hold to it. Create or change only the record files of your works (make their folder if needed). Do not commit. Do not start other agents. Texts are large: use grep -n, sed -n and line ranges, never print a whole file. One finished example to match for quality: ${F}/candidates/optatus-libri-vii-critical-ziwsa1893/decem-monumenta-vetera-ad-donatistarum-historiam-pertinentia.json`
const nums = []
for (let n = args.start; n < args.end; n += args.step) nums.push(n)
let items = 0, serious = 0, halted = false
const chain = [
  n => { if (halted) throw new Error('halted: audit bar missed')
    return agent(`${common}\nYou are the writer. Write one context record for each of your works. ${show(n)}\nIf a record file already exists and passes the check, leave it. Read each evidence pack, then the text itself. Take the pack's file name for "file" and its row ids for "row_ids". The passage questions are the point of the passages: read the question list before choosing them. Give each work its own full care; the last one matters as much as the first. Run the check until it passes, then re-read each item against its lines once more before you finish.`,
      { label: `write ${n}`, phase: 'Write', model: 'sonnet', schema: WROTE }) },
  (r, n) => agent(`${common}\nYou are the checker. Another hand wrote the records of these works; assume they hold errors. ${show(n)}\nIf a record is missing, write it yourself first. For every claim and passage in every record, open the anchored lines with enough around them (at least 40 lines each side; for a passage, the whole passage and what comes before and after) and ask: do these lines say this, does this person say it, is the size right, is any clause reversed or dropped, is anything added? Test each question link: would a reader who asked that be answered here? Check in_brief says nothing the claims do not. Look too for a dispute, transmission fact or caution the introduction gives and the record leaves out, and add it if it matters. Mend or delete in the file, then run the check until it passes. Count what you fixed by the brief's serious and minor definitions. Mark a record unusable only if it cannot be mended.`,
    { label: `check ${n}`, phase: 'Check', model: 'opus', schema: CHECKED }),
  (r, n) => {
    const i = nums.indexOf(n)
    if (i % args.audit !== 0) return { n, checked: r }
    return agent(`Work in /home/user/CIC-Project. Read ${F}/Brief.md first. You are the independent auditor. Change no file, start no agents. This record has been written and checked; judge it afresh. ${show(n, i / args.audit)}\nFor every claim and passage, open the anchored lines and what surrounds them in cic/texts/ and try to refute the item. Report each error as serious or minor by the brief's definitions, with the line that proves it and the exact fix. Report no error you cannot show from the text, and do not inflate: a matter of taste is not an error. Sound items need no comment. In "useful" say in one sentence whether the record would help a writer understand and find things.`,
      { label: `audit ${n}`, phase: 'Audit', model: 'opus', schema: AUDITED }).then(async a => {
        if (!a) return { n, checked: r }
        const errs = a.works.flatMap(w => w.errors)
        items += a.works.reduce((s, w) => s + w.items_read, 0)
        serious += errs.filter(e => e.severity === 'serious').length
        log(`audit so far: ${serious} serious in ${items} items`)
        if (serious >= 3 && serious / items > 0.01) { halted = true; log('Bar missed: no new batches start in this lane') }
        if (errs.length) await agent(`${common}\nAn independent auditor found these errors in one record. ${show(n, i / args.audit)}\nOpen the lines, confirm each error, mend it in the file and run the check until it passes. If the auditor is wrong, leave the item and say why.\n${JSON.stringify(a.works)}`, { label: `mend ${n}`, phase: 'Mend', model: 'opus' })
        return { n, checked: r, audit: a }
      })
  },
]
const out = []
let next = 0
const lane = async () => {
  while (next < nums.length && !halted) {
    const at = next++, n = nums[at]
    try {
      const written = await chain[0](n)
      const checked = await chain[1](written, n)
      out[at] = checked && await chain[2](checked, n)
    } catch (error) { log(`batch ${n}: ${error.message}`) }
  }
}
await parallel(Array.from({ length: args.inFlight || 8 }, () => lane))
return { halted, items, serious, batches: nums.map((n, at) => out[at] || { n, failed: true }) }
