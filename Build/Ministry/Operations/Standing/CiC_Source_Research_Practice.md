# Source research — proactive acquisition practice

How the dedicated source-research thread works. `CLAUDE.md`, "Scaling the build", states the same practice: this page was split out of it on 2026-10-19, and the 2026-10-21 restoration of `CLAUDE.md` put the original text back there.

## Search ahead of need

- Source new worlds proactively, not reactively. Search, rights-verify, and download against upcoming worlds' time windows and regions *before* their Doc_02 stage starts.
- Add verified rows to `Build/worlds/_cross-world/download-queue-seed.yaml` (never to the generated `DOWNLOAD-QUEUE.md`) and vendor into `cic/texts/` ahead of need. `DOWNLOAD-QUEUE.md` already draws the line between its proactive half and its reactive half (`WANTS-REGISTER.md`).
- One research pass serves every future world whose window it covers, because the corpus is shared. That is higher leverage than a per-world manifest.

## Check what is already in hand first

Before searching, check `CORPUS-USE.md`'s tier method against the new worlds: named-never-opened, same time and place, same time and different region, out of window. Much of what's needed may already sit unused among the vendored files.

## Hosts a script cannot reach

The environment's network is unrestricted. Some hosts, such as HathiTrust, block automated clients themselves with a browser check. Their items are fetched by a person in a browser, and each one is logged as wanted until then.

## Keep sessions fresh

The research thread runs long and accumulates enormous context; multi-day sessions have run past a billion cached tokens. Split its work into fresh sessions per batch, one era or region at a time. An ever-larger context makes every later turn more expensive, however good the research is.

## Rewrite every note from the text

A searcher's notes on a file are a draft only: its divisions, editorial matter, other voices, line numbers and dates. Before the batch's pull request, a fresh checker who did not do the search rewrites every file header and corpus-map row from the vendored file itself. Nothing comes from outside knowledge, and every line number is opened and confirmed in the file. Era 9's first Library batch (2026-11-15) found searcher notes that carried outside facts and wrong line numbers; this step caught them. Mark made it standing practice on 2026-11-18.
