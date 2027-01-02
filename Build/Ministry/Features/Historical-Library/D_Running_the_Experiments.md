# D. Running the experiments

The code is in `Sandbox/historical-library/`. It reads `cic/texts` and writes only to the working folder you name. It makes no paid calls. The steps that need a model write plain text sheets, and any capable model (or person) can fill them in.

## Set up

Word search needs Python 3.12 and PyYAML. The prototype's comparisons and the tests also need `numpy`. Meaning search also needs `torch`, `transformers`, `sentence-transformers` and `numpy`, plus a 2.3 GB model download.

Run everything from `Sandbox/historical-library`, with `W` as your working folder.

Build the 42-file prototype (about 20 seconds):

```bash
python -m hl.cli build --db $W/lib.db
```

Check that every passage matches its original:

```bash
python -m hl.cli verify --db $W/lib.db
```

Search it, with no model:

```bash
python -m hl.find --db $W/lib.db search "captives ransom" "redeem prisoners from barbarians" --from 200 --to 350
```

Build word search over the whole Library (about 18 minutes, 2.6 GB):

```bash
python -m hl.whole build --db $W/full.db
```

Search the whole Library:

```bash
python -m hl.whole search --db $W/full.db "captives ransom"
```

Follow a research record back to its words, edition and origin:

```bash
python -m hl.trace one --db $W/full.db cappadocian.quote.basil-on-common-life
```

Run the tests, including one that alters a file and checks that the change is caught:

```bash
python -m pytest tests
```

## Repeat the comparison

1. `python -m hl.embed --db $W/lib.db --help` lists the meaning models. The heading version of bge-m3 takes about two hours on one processor.
2. Copy `evaluation/interpretations.json` and `evaluation/interpretations_cheap.json` into `$W`. They hold the restated questions we used, from a mid-priced and a cheap model.
3. `python evaluation/evaluate.py resolve --work $W` finds the quoted evidence in the passages.
4. `python evaluation/evaluate.py run --work $W` runs every search method. Q2 is the one recorded in advance. Q8 is the repaired one to build on.
5. `python evaluation/reader.py sheets ...` writes the reader's sheets; `collect` takes in the replies.
6. `python evaluation/evaluate.py pool --work $W --split dev` writes blind sheets for the judges.
7. `python evaluation/evaluate.py score --work $W --split dev` prints the table. `compare` gives the paired differences and ranges. `slices.py` breaks results down by kind of question.

Two later tests have scripts of their own. `evaluation/visitors.py` asks past failures and visitor questions of the whole Library. `evaluation/context_and_languages.py` tries neighbouring text and the sources' languages; its restated questions are in `evaluation/languages.json`.

Each script explains its own options with `--help`.

## The whole Library: catalogue, witnesses, tests and package

Run from `Sandbox/historical-library`, with `W` as your working folder and `D` as this documents folder. Each script says at the top what its readers and translators must write, and which instruction file they follow.

Build the small meaning index (about 20 minutes on four processors, needs `model2vec` and `numpy`):

```bash
python -m hl.meaning build --db $W/full.db --out $W/meaning
```

Make the catalogue searchable:

```bash
python -m hl.cards build --entries $D/catalogue/entries.jsonl --db $W/cards.db
```

Make the private site from the catalogue and the witnesses, then copy `catalogue/site/index.html` beside the data:

```bash
python catalogue/site.py --entries $D/catalogue/entries.jsonl --witnesses $D/catalogue/witnesses.jsonl --collections $D/catalogue/collections.json --out $W/site
```

Write the transfer package for the whole Library (about a minute, 4.3 GB):

```bash
python -m hl.package --db $W/full.db --inventory $D/inventory/files.csv --entries $D/catalogue/entries.jsonl --witnesses $D/catalogue/witnesses.jsonl --also documents=$D collections=$D/collections code=. --out $W/package
```

Check it, build its search and ask it something, from inside `package/data`, with only Python:

```bash
python3 library.py check
```

```bash
python3 library.py build
```

```bash
python3 library.py find "poor widow gift"
```

```bash
python3 library.py about perpetua
```

Copy the research, pictures, recordings and film files out of git into a second checked folder (about a minute, 2 GB). Every branch named in `collections/assets.csv` must have been fetched, and `--git` can be given more than once. It fails, and leaves no folder, if any file is missing:

```bash
python3 collections/carry.py --collections $D/collections --git ../.. --to $W/assets
```

| To repeat | Scripts |
|---|---|
| The catalogue | `catalogue/catalogue.py`, with `entry.md`; then `catalogue/misplaced.py` |
| The witnesses | `catalogue/witnesses.py`, with `choose.md`, `witness.md` and `check.md` |
| The search for everyday life | `catalogue/hunt.py`, with `hunt.md` and `evaluation/quests.txt` |
| How much text a question reaches | `evaluation/reach.py` |
| Three ways of searching, compared | `evaluation/compare.py`, with `trial/read.md` and `trial/judge.md` |
| The quality check | `catalogue/audit.md` |

## Run the private trial

Mark approved a private trial of about 50 real questions over the whole Library. People ask and mark on a private page, [Ask the Historical Library](https://claude.ai/artifact/M1Jdn7SCRjQRjfC5ZM1xMH). The page keeps the questions and marks. A session answers them in batches, inside the plan, with no paid call.

1. Build the whole-Library index if it is gone (command above, about 18 minutes).
2. Read the page's `questions` and take those that have no answer yet. Save them as `$H/questions.json`, a list of `id`, `question` and `before`. Save the page's current `answers.js` in `$H` too, so earlier answers are kept.
3. `python evaluation/trial.py restate --home $H`. A mid-priced model follows `trial/restate.md` and writes `$H/restated.json`.
4. `python evaluation/trial.py search --home $H --db $W/full.db`. A careful reader follows `trial/reader.md` and writes one file per question in `$H/out/`.
5. `python evaluation/trial.py answers --home $H --db $W/full.db --inventory` followed by the path to `inventory/files.csv`. This updates `$H/answers.js`. Put it back on the page as a file, so the passages are never retyped.

Keep people's questions and notes on the page. Only totals belong in this folder.

**What to report at the end:** how many questions were asked; how many helped, partly helped or did not; where the reader's verdict and the person's mark disagree; and what people said was missing.

## Where the results are

| File (in `evaluation/`) | What it holds |
|---|---|
| `judgments.csv` | All 5,844 grades, by passage address |
| `visitor_questions.csv` | The 64 visitor and past-failure questions, every passage judged, and its grade |
| `results.json` | Every score, and the first ten passages for the main methods |
| `descriptions.jsonl` | The trial descriptions, machine-written and kept apart from the texts. Four known to be misaligned are left out |
| `human_check.md`, `human_check_key.json` | A blind sheet for a historian, and its key |
| `Choice_Before_Heldout.md` | The choice recorded before the kept-back questions were graded |

The questions themselves are beside the code, in `evaluation/dev_*.yaml` and `evaluation/heldout_*.yaml`.

## Make and rebuild a portable package

```bash
python -m hl.export --db $W/lib.db --out $W/package FILE_ID FILE_ID
```

Then copy `$W/package` anywhere and run this inside it, with nothing installed but Python:

```bash
python3 rebuild.py
```

## What will not repeat exactly

Restating, reading and judging were done by AI models, and a second run will differ a little. The saved replies reproduce our figures; new replies test them.
