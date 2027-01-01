# D. Running the experiments

The code is in `Sandbox/historical-library/`. It reads `cic/texts` and writes only to the working folder you name. It makes no paid calls. The steps that need a model write plain text sheets, and any capable model (or person) can fill them in.

## Set up

Word search needs Python 3.11 and PyYAML only. Meaning search also needs `torch`, `transformers`, `sentence-transformers` and `numpy`, plus a 2.3 GB model download.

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

Each script explains its own options with `--help`.

## Where the results are

| File (in `evaluation/`) | What it holds |
|---|---|
| `judgments.csv` | All 5,771 grades, by passage address |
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
