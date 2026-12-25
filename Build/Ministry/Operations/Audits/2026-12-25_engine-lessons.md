# What we learned about the engine — 2026-12-25

From the overnight review and the five live stories worked through on 2026-12-25. The lessons are evidence. The changes at the end are proposals, and none is approved.

## In short

1. **Most of the faulty stories were not made by the current brief engine.** They were written first and never checked against their sources.
2. **What a script or a second reader checks word for word holds up. The sentences around it do not.**
3. **The Library already knew two of the traps we fell into.** The warnings sat in notes that no step reads.
4. **Correcting one story at a time does not scale.** Each rebuilt story became a research job of its own.

## 1. The stories came before the engine

- Of 511 documented stories in the live census, 463 are marked "from reference summaries; primary text not yet read". (The `verification` field in `cic-website/data/world-census.json`.)
- 503 documented stories were already recorded in November 2026 (Decision-Log, "2026-11-11 — Tradition briefs and documented stories recorded"). The brief engine was designed on 2026-12-04, and its first releases followed in December.
- Reading the source first makes a large difference. In eras 1 to 5 (W4b):

| How the story was made | Read | Any fault | Serious fault |
|---|---|---|---|
| "From reference summaries" | 83 | 61 (73%) | 39 (47%) |
| "Checked directly against the primary text" | 47 | 16 (34%) | 10 (21%) |

- In eras 6 to 10, 43 of 106 stories whose named text was opened have a serious fault (41%).
- **The current engine has not been tested by this review.** It puts research, a research check and a source check before release. The review touched only a few of its texts, and found small faults in at least one (Pliny and "to death", W4e-012). That is too little to call it good or bad.
- **A "checked" label is not proof either.** One in five of those stories still had a serious fault.

## 2. How the stories go wrong

The commonest pattern is a scene made neater or kinder than its source: a motive supplied, a killing left out, a paraphrase put in quotation marks, an ending improved. The five stories show it:

| Story | What the page said | What the source says |
|---|---|---|
| Constantine | After the battle of 312 the emperor stopped hunting the church | Galerius had stopped it in 311; Constantine had not hunted it |
| Migault | He refused to sign | He signed |
| Afonso | He never asked for the trade to end | He did, in July 1526; he also took part in it |
| Sabas | The emperor granted the tax relief | He agreed, but it was blocked |
| Victor | Two quotations from his chronicle | Neither is in it |

In three of the five (Migault, Afonso and Sabas), the faulty version removed a failure or a contradiction. The true version was harder and more human.

## 3. The built worlds: false silences

The quotations in the world records are mostly sound. The repeated fault is a voice that says "we have nothing on this" when the Library has it.

- It accounts for 42 of 100 root faults in Alexandria, Cappadocia, the desert and Syria (W1a), and 31 of 77 in Carthage, the Donatists and Gaul (W1b).
- **Why the gate misses it.** `engine/m1/absence.py` tests an absence only when the sentence names a work. "We have nothing on grief" names none, so nothing tests it. The file says it is built to miss before it accuses.
- **One mistake travels.** In the Donatist world, 44 mistakes stand in 104 records.

## 4. A text in the Library may not be the author's own words

This is the lesson of today's work, and the engine has no step for it.

- **Sabas.** Our Latin Life retells Cyril and changes the reason for the tax. The registry entry says it "may be the tenth-century paraphrase and not Cyril's own wording".
- **Migault.** The 1852 English has famous lines that are not in his French. The registry entry says "the French is the primary witness".
- Both warnings sat in the free-text `notes` of `cic/texts/REGISTRY.yaml`. The overnight drafts used the weaker text all the same.
- The engine's research form asks who wrote a source, when and on whose side. It does not ask whether the file is the original, a translation or a retelling. It lists sources not held, but does not stop for an original that is missing.

## 5. Checkers and correctors make the same mistakes

- **The findings were reliable.** Of 333 checked by the first reviewer, one was a false alarm.
- **The replacement texts were not.** The first four stories all changed again when the sources were reopened: the wrong text used, a quotation that was a translator's, six children where the source names five.
- **Checkers miss faults.** A second reader found faults in 7 of 40 stories that the first had passed. They also grade too hard: 41 serious faults in one batch became 27.
- **What worked:** reading the whole passage in the original, a second reader who had not seen our version, a claim-to-source table, and Mark's questions. Asking whether shame made Migault leave is what sent us to the French.

## 6. Finding evidence during a conversation

From W3, with no model run, so this shows what is offered and not how conversations go:

- The tool that builds the question maps drops 714 links between questions and records, in eleven worlds.
- About 7 in 10 records offered for a question are irrelevant.

## What this means for the Library

The Library is the right next step, for three reasons the evidence supports:

1. **Much of the answer is already there, unread.** Passages were found for 160 of 218 rows that had held text nobody had opened (W2).
2. **The engine can only be as sound as what it is told about a text.**
3. **False silences are a Library fault first:** the search was too narrow, or the text was mapped to no one.

## Proposed changes, for Mark to decide

1. **Give every Library text a plain field for its nature:** original, translation, retelling or excerpt, with the better text named where one exists. The registry has 3,376 entries. Start with the texts that stories and records already use.
2. **Make the engine read that field.** Research stops, or lowers its claim, when only a retelling is held.
3. **Test every silence.** No voice says "we have nothing on this" without a recorded search of the Library.
4. **No story goes live from reference summaries.** Decide what happens to the 463 already there.
5. **Mend at the root:** one mistake, one correction, carried to every record that repeats it.
6. **Then test the engine itself:** a small set of its own finished briefs, checked blind against the sources. Until that is done we do not know how well it works.

## Limits

- The rates are for the stories and records that were checked, not for the whole site, and are mostly minimums.
- The link between "written before reading" and the fault rate is strong, but the two groups of stories were not matched, so it is an interpretation.
- Sources: the `SUMMARY.md` files on `claude/overnight-w1a`, `-w1b`, `-w1d`, `-w2`, `-w3`, `-w4b`, `-w4c`, `-review` and `-review3`, and the claim tables in `Build/Ministry/Features/Church-Family-Tree/Live-Corrections_2026-12-25/`.
