# What is in this package

Plain files that any software can read. Nothing here depends on a database, a search engine or an AI provider.

| File | One row is | Key fields |
|---|---|---|
| `originals/` | a source file, byte for byte as the Library holds it | file name |
| `editions.csv` | one of those files | `edition_id`, `sha256`, language, title, rights, where it came from |
| `sections.jsonl` | a chapter, letter, homily or heading in an edition | `edition_id` + `n`; `path` is the edition's own labels |
| `passages.jsonl` | an address in an edition | `id` = `edition:start-end`, counted in characters of the original file read as UTF-8 |
| `shelves.csv` | an edition placed on a shelf | `shelf`, `role` |
| `relations.csv` | two editions of one work | `relation` |
| `evidence.jsonl` | a research record and the passages it cites | `record_id`, `passages` |
| `annotations.jsonl` | a machine-written description of a passage (W3C Web Annotation shape) | `target` is a passage id. A search aid, never evidence |

Passage text is not stored twice. To read one, cut `[start:end)` from the original, then clean it with the
`clean` rule in `rebuild.py`; `text_sha256` confirms the result. `attribution` values marked
`assigned-for-experiment-unchecked` are working aids, not checked scholarship.

`python3 rebuild.py` (Python 3, nothing to install) checks every file, every passage and every link, then builds
a searchable database from this package alone. `python3 rebuild.py "poor widow gift"` searches it.
