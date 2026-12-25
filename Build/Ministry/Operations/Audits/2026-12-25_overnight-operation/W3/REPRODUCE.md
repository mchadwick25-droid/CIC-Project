# Run it again

No step calls a model or the network. Everything runs in a scratch tree, so the repository's own packages and engine are not written to. Total time is about five minutes on four cores, most of it restoring packages.

**1. Scratch tree.** From the repository root:

```
export CIC_TREE=/tmp/w3/tree W3_SCRATCH=/tmp/w3
mkdir -p $CIC_TREE
cp -r engine records packages tools $CIC_TREE/
for n in cic Build canon fixtures cic-poc CLAUDE.md README.md; do ln -s $PWD/$n $CIC_TREE/$n; done
(cd $CIC_TREE && for w in lpc alx syr rzg cappadocian desert don gallic hal ijc pahc witt; do echo $w; done | xargs -P 3 -I{} python3 -m engine.m2.cli restore {})
```

**2. Runs.** From `scripts/`, after `. ./env.sh`:

| Command | Writes |
|---|---|
| `python3 run_latin.py` | `results/latin_offers.json`: nine arms, 20 questions |
| `python3 pool.py latin`, then `python3 judge.py latin` | the blind sheet (in scratch), then `results/latin_judgments.csv` from `inputs/latin_judgments.yaml` |
| `python3 score_latin.py` | scores, question table, agreement, `shared-judgments.csv` |
| `python3 run_misroute.py` | simulated label errors, Latin |
| `python3 run_worlds.py`, `pool.py others`, `judge.py others`, `score_others.py` | the same for the 44 questions in eleven other worlds |
| `python3 run_misroute_others.py` | simulated label errors, other worlds |
| `python3 run_spill.py`, `run_types.py` | the John quote's spread; map health |
| `python3 causes.py`, `write_findings.py` | causes, proposed mappings, findings. Run `causes.py` last: it also masks records under blind review in `results/worlds_offers.json` |
| `python3 why.py` | prints what the cause table was assigned from |

The sheets are seeded, so sheet numbers in `inputs/*_judgments.yaml` keep their meaning only at the same commit (`a83ae0c1`).

**3. Tests.** The map-builder patch, applied in the scratch tree:

```
cd $CIC_TREE && patch -p1 < <this folder>/patches/build_answers_sidecar_layers.patch
python3 -m pytest -q -p no:cacheprovider <this folder>/patches/test_build_answers_sidecar.py   # 19 pass; 6 fail without the patch
```

Engine patches: apply `inputs/A_selection.patch` or `inputs/B_no_fill.patch` to a copy of the tree and run, with the libraries in `engine/m4/requirements.txt`, these files of `engine/m4/tests/`: `test_evidence`, `test_subquestion_routing`, `test_question_kind`, `test_rhythm`, `test_passage_offer`, `test_quote_speaker_offered`, `test_story_lengths`, `test_reading_context`, `test_turn_prep`, `test_fit_step`. 330 passed on the unpatched engine and on each patched one. The other engine tests were not run.
