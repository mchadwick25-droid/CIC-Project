export const meta = {
  name: 'library-context-second-reading',
  description: 'A fresh Opus reader opens every item a checker added or rewrote',
  phases: [{ title: 'Second reading' }],
}
const F = 'Build/Ministry/Features/Library-Context'
const COUNT = { type: 'integer' }
const READ = { type: 'object', properties: { works: { type: 'array', items: { type: 'object', properties: { key: { type: 'string' }, passed_check: { type: 'boolean' }, added_opened: COUNT, serious_fixed: COUNT, minor_fixed: COUNT, deleted: COUNT, serious_notes: { type: 'array', items: { type: 'string' } } }, required: ['key', 'passed_check', 'added_opened', 'serious_fixed', 'minor_fixed', 'deleted', 'serious_notes'] } } }, required: ['works'] }
const nums = []
for (let n = args.start; n < args.end; n++) nums.push(n)
const out = []
let next = 0
const lane = async () => {
  while (next < nums.length) {
    const at = next++, n = nums[at]
    out[at] = await agent(`Work in /home/user/CIC-Project. Read ${F}/Brief.md first and hold to it. Your records and the items to read in each are printed by: python3 /tmp/claude-0/s/855528239306/scratchpad/showadd.py ${args.file} ${n}\nThese items were added or rewritten by a checker, and nobody else has read them. For each one, open the anchored lines in cic/texts/ with enough around them (at least 40 lines each side; for a passage, the whole passage and what stands before and after) and try to refute it: do these lines say this, does this person say it, is the size right, is a clause dropped or reversed, is anything added, is the confidence too high, does a question link mislead? Mend or delete in the record, add no new points, touch no other item except in_brief where it repeats a mended one. Then run python3 Sandbox/library-context/sheets.py check on the record until it passes. Count fixes by the brief's serious and minor definitions, and say in serious_notes what each serious one was. Do not commit, start no agents, and use a scratch file name of your own if you need one. Texts are large: use grep -n, sed -n and line ranges.`,
      { label: `second reading ${n}`, phase: 'Second reading', model: 'opus', schema: READ })
  }
}
await parallel(Array.from({ length: args.inFlight || 8 }, () => lane))
return nums.map((n, at) => out[at] || { n, failed: true })
