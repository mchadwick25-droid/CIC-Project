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
| `Manifest.json` | What has been done and how far each work was checked. |
| `Sandbox/library-context/`, `Sandbox/library-search/`, `Sandbox/library-navigation/` | The code. |

`python Sandbox/library-context/sheets.py show <record>` prints the readable sheet. Sheets are generated and never edited.
