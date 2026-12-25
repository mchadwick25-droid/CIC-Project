"""  python -m library_search.cli fetch-models | build | embed | search | status | drop-layer | bench

Set LIBRARY_SEARCH_HOME to the folder that holds the index and the models, or pass --index and --models.
"""
import argparse
import json
import os
import sys
from pathlib import Path

from . import catalog, models, paths, segments, store
from .search import Searcher, Settings

HOME = Path(os.environ.get("LIBRARY_SEARCH_HOME", Path.home() / ".cache" / "library-search"))


def say(line: str) -> None:
    print(line, file=sys.stderr, flush=True)


def chosen_files(args, rows: dict) -> list[str]:
    wanted: set[str] = set(args.file or ())
    if args.records:
        wanted |= catalog.record_files()
    for name in args.entry or ():
        entry = catalog.entry_id(name)
        wanted |= {file for file, own in rows.items() if any(r.entry == entry for r in own)}
    if args.all:
        wanted |= set(rows)
    if args.indexed or not wanted:
        index = store.Index(args.index)
        wanted |= {r[0] for r in index.db.execute("SELECT file FROM files")}
        index.close()
    return sorted(f for f in wanted if (paths.TEXTS_DIR / f).is_file())


def cmd_fetch(args) -> int:
    for name in args.name or (Settings.embedder, Settings.other_embedder, Settings.reranker):
        folder = models.fetch(name, args.models)
        spec = models.SPECS[name]
        print(f"{name}: {spec.repo} at {spec.revision}, licence {spec.licence}, sha256 {models.file_hash(folder / 'model.onnx')}")
    return 0


def cmd_build(args) -> int:
    rows = catalog.load_rows()
    files = chosen_files(args, rows)
    index = store.Index(args.index)
    finished = segments.FinishedRun(args.segments) if args.segments else None
    report = index.build(files, rows, finished=finished, prune=args.prune, progress=say)
    report_words = index.rebuild_words()
    print(json.dumps({"added": len(report.added), "changed": report.changed, "removed": report.removed, "unchanged": report.unchanged,
                      "rows_refreshed": len(report.rows_refreshed), "keyword_tables_remade": report_words, "passages_cut": report.passages,
                      "seconds": report.seconds}))
    return 0


def cmd_embed(args) -> int:
    index = store.Index(args.index)
    embedder = models.load(args.model, args.models, args.threads)
    print(json.dumps(index.embed(embedder, args.source, args.lang or (), [catalog.entry_id(e) for e in args.entry or ()], args.file or (), say)))
    return 0


def cmd_search(args) -> int:
    index = store.Index(args.index)
    searcher = Searcher(index, args.models, threads=args.threads)
    languages = list(dict.fromkeys(args.lang or ["eng"]))
    if "all" in languages:
        languages = [r[0] for r in index.db.execute("SELECT language FROM passages WHERE apparatus = 0 GROUP BY language ORDER BY count(*) DESC")]
    results = searcher.search(args.question, languages, [catalog.entry_id(e) for e in args.entry or ()], args.role or (), args.file or (), args.limit)
    if args.json:
        print(json.dumps({k: v.to_dict() for k, v in results.items()}, ensure_ascii=False, indent=1))
        return 0
    for language, result in results.items():
        print(f"== {language}: {len(result.hits)} passages, {result.milliseconds:.0f} ms, match {result.confidence}"
              + (f", also searched: {', '.join(result.leads[:12])}" if result.leads else ""))
        for hit in result.hits:
            print(f"\n{hit.rank}. {hit.citation}")
            print(f"   {hit.passage_id}")
            print(f"   {hit.role or 'no role'}; {', '.join(hit.entries[:4]) or 'no entry'}{'; ' + hit.date if hit.date else ''}; found by {', '.join(hit.found_by)}"
                  + ("; found through a machine translation, source text shown" if hit.found_through_machine_translation else ""))
            for label, text in (("before", hit.before.text if args.context and hit.before else ""), ("text", hit.text),
                                ("after", hit.after.text if args.context and hit.after else "")):
                if text:
                    words = text.split()
                    print(f"   {label}: {' '.join(words if args.full else words[:90])}{'' if args.full or len(words) <= 90 else ' ...'}")
        print()
    return 0


def cmd_show(args) -> int:
    index = store.Index(args.index)
    found = index.resolve(args.passage_id)
    for passage_id in found:
        file, a, b, text = index.db.execute("SELECT f.file, p.line_start, p.line_end, p.text FROM passages p JOIN files f ON f.id = p.file_id "
                                            "WHERE p.passage_id = ?", (passage_id,)).fetchone()
        print(f"{passage_id}\n{file}, lines {a}-{b}\n{text}\n")
    if not found:
        print("no passage in the index holds those words")
    return 0 if found else 1


def cmd_status(args) -> int:
    print(json.dumps(store.Index(args.index).status(), ensure_ascii=False, indent=1))
    return 0


def cmd_drop(args) -> int:
    print(f"{store.Index(args.index).drop_layer(args.layer, args.file or ())} file(s) cleared of {args.layer}")
    return 0


def cmd_bench(args) -> int:
    from . import bench

    index = store.Index(args.index)
    searcher = Searcher(index, args.models, threads=args.threads)
    if args.items:
        queries = bench.known_items(index, args.items)
    else:
        queries = [q for w in args.world or ["lpc"] for q in bench.record_queries(index, w, searcher.lens_ids)]
    queries = [q for q in queries if q.split == args.split]
    result = bench.score(queries, bench.methods(searcher), "keyword only")
    if args.out:
        args.out.write_text(json.dumps(result, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "ranks"}, indent=1))
    return 0


def parser() -> argparse.ArgumentParser:
    top = argparse.ArgumentParser(prog="library_search", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    top.add_argument("--index", type=Path, default=HOME / "library.sqlite")
    top.add_argument("--models", type=Path, default=HOME / "models")
    top.add_argument("--threads", type=int, default=3)
    commands = top.add_subparsers(dest="command", required=True)

    def command(name, function, text):
        made = commands.add_parser(name, help=text)
        made.set_defaults(run=function)
        return made

    p = command("fetch-models", cmd_fetch, "download the pinned open models")
    p.add_argument("name", nargs="*", choices=[[], *models.SPECS])
    p = command("build", cmd_build, "add new and changed source files; with no choice of files, bring the indexed ones up to date")
    p.add_argument("--entry", action="append", help="a world code or corpus-map entry id")
    p.add_argument("--file", action="append")
    p.add_argument("--records", action="store_true", help="the files that records name")
    p.add_argument("--all", action="store_true", help="every file the corpus map names")
    p.add_argument("--indexed", action="store_true", help="also the files already in the index")
    p.add_argument("--segments", type=Path, help="reuse a finished segmenter run where the source is unchanged")
    p.add_argument("--prune", action="store_true", help="remove indexed files that were not chosen")
    p = command("embed", cmd_embed, "add missing vectors")
    p.add_argument("--model", default=Settings.embedder, choices=[n for n, s in models.SPECS.items() if s.kind == "embedder"])
    p.add_argument("--source", default="text", choices=store.VECTOR_SOURCES)
    p.add_argument("--lang", action="append")
    p.add_argument("--entry", action="append")
    p.add_argument("--file", action="append")
    p = command("search", cmd_search, "find passages for a plain question")
    p.add_argument("question")
    p.add_argument("--lang", action="append", help="eng (default), lat, grc, syr, ..., or all; repeat for more")
    p.add_argument("--entry", action="append")
    p.add_argument("--role", action="append", choices=["tradition", "context", "antecedent", "transmission"])
    p.add_argument("--file", action="append")
    p.add_argument("--limit", type=int, default=10)
    p.add_argument("--context", action="store_true", help="show the passages before and after")
    p.add_argument("--full", action="store_true")
    p.add_argument("--json", action="store_true")
    command("show", cmd_show, "print the passage of an id, also one whose file was renamed since").add_argument("passage_id")
    command("status", cmd_status, "what the index holds and what made each layer")
    p = command("drop-layer", cmd_drop, "remove one derived layer and nothing else")
    p.add_argument("layer")
    p.add_argument("--file", action="append")
    p = command("bench", cmd_bench, "score search against passages known to answer")
    p.add_argument("--world", action="append")
    p.add_argument("--items", type=Path)
    p.add_argument("--split", default="tuning", choices=["tuning", "held-out"])
    p.add_argument("--out", type=Path)
    return top


def main(argv=None) -> int:
    args = parser().parse_args(argv)
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
