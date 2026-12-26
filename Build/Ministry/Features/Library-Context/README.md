# Library-Context

Context and navigation for the texts the Library already holds, so that story writers, brief writers, record builders and search can find a passage and understand it. Ordered by Mark on 2026-12-25 as a five-hour production run, isolated from everything live.

**Status: candidates.** Nothing here is canonical, approved or used by any product. The run is an isolated exception to the ruling of 2026-11-16 on bulk finding guides. It does not change that ruling. No record here may be quoted, shown to a visitor or given to a Representative.

| Where | What |
|---|---|
| `candidates/<text>/<work>.json` | One context record per work: who, when, to whom, why, whose view, disputes, and the passages that answer visitors' questions. Every item points to words in a held text. |
| `navigation/` | A section map per text, built by code. |
| `search/` | The multilingual search report and benchmark. |
| `Brief.md` | How a record is written and checked. |
| `Audit/` | Independent checks of finished records, with every error found. |
| `Conflict-Check.md` | The test of the search for held texts that disagree with a claim. |
| `Conflict-Diagnosis.md` | Why that search missed 20 serious cases, and which layer to mend. |
| `Phase-1/` | The connected release: how it was judged, the sealed cases and the results. |
| `Production-Comparison/` | Whether the Library improves real production: plan, results, data. |
| `Subject-Lookup/` | Ask the Library by question: how, what it covers, what it cannot say; whose book and whose voice. |
| `Subject-Retrieval-Assessment.md` | What already lets us find evidence by subject, and what is not joined. |
| `Open-Gaps.md` | What is unresolved, paused or proposed, the passage-finding change among it. The current handoff is `Build/Ministry/Operations/Handoffs/2026-12-25_library-context-run.md`. |
| `Manifest.json` | What has been done and how far each work was checked. |
| `Sandbox/library-release/`, `Sandbox/library-context/`, `Sandbox/library-search/`, `Sandbox/library-navigation/` | The code. |

`python Sandbox/library-context/sheets.py show <record>` prints the readable sheet. Sheets are generated and never edited.

## Three layers, kept apart

| Layer | Where | How to replace it |
|---|---|---|
| Source text | `cic/texts/` only. A record copies no more than the few words of each anchor. | The Library's own intake. |
| Generated context | `candidates/`, `navigation/`. `Manifest.json` stamps each record and each text with its sha256. | Rewrite one record; nothing else depends on its file. |
| Machine translation | None here. Any the search tries is a labelled, rebuildable index layer outside the repository, never shown or quoted. | Drop the layer and rebuild. |

**Identity.** `Identity.json` gives each edition (`ED-0001`), each work in it (`LW-00001`) and each passage (`LW-00001/p3`) a permanent identity that says nothing about where a file sits. A renamed or relocated text keeps it (`identity.py moved`). A fingerprint (sha256, in `Manifest.json`) is a different thing: it says whether the content has changed. Whether two editions give the same ancient work is a historical judgement, held in `cic/corpus-map/WORKS.yaml`, and is not guessed here. Line numbers are locations: `manifest.py stale` lists records whose text has changed, and `manifest.py refind` moves their anchors to where the same words now stand, reporting any it cannot find.

**Review states** in `Manifest.json`: *draft* (the script's check only), *checked* (an Opus reader opened every item against the text and corrected it, and a second read what that reader added), *checked and audited* (a second Opus reader then tried to refute it). A draft is never counted as finished.

**Rerun.** `packs.py` gathers the evidence and `batches.py make` splits the work. `production.workflow.js` runs write, check, audit and mend. `batches.py added` with `second_reading.workflow.js` sends every point a checker wrote to another reader. `audit.workflow.js` audits a chosen list. `manifest.py collect` and `build`, then `identity.py mint`, record the result. `export.py` writes flat files for a search platform.
