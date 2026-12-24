# Experiment 2, Agent B: evidence retrieval for the Latin world (`lpc`)

An isolated experiment. Nothing outside this folder is changed. Start with `Report.md`.

| Path | What it is |
|---|---|
| `Report.md` | Findings, results for all 20 questions, recommendation, costs |
| `proposed/evidence_sub_question_no_fill.patch` | The one-line engine change (not applied to `engine/`) |
| `proposed/sidecar_additions.yaml` | 21 proposed pairings for the sub-question map (not applied, not reviewed) |
| `relevance/labels.yaml` | Which offered records bear on each question, judged by one reader |
| `tools/` | `replay.py` runs every arm; `score.py` makes the tables; `turn_path.py` runs the engine's real turn path up to the voice call |
| `results/` | Saved output of the tools |
| `tests/` | Seven checks on the claims in the report |

## Run it again

From the repository root. No step calls a model.

```
python3 -m engine.m2.cli restore lpc        # rebuilds the pinned package from records (git-ignored files, about 50 s)
cd Sandbox/Experiment-2_Agent-B_2026-12-24
python3 tools/build_additions.py            # rewrites proposed/sidecar_additions.yaml
python3 tools/replay.py                     # about 20 s
python3 tools/score.py
python3 -m pytest tests -p no:cacheprovider
```

The real turn path also needs the libraries in `engine/m4/requirements.txt`. The proposed arm runs in a scratch checkout, so the production files stay as they are:

```
git worktree add --detach /tmp/e2 HEAD
cp -r packages/lpc/2026-12-17T04-28-09Z/. /tmp/e2/packages/lpc/2026-12-17T04-28-09Z/
E=$PWD/Sandbox/Experiment-2_Agent-B_2026-12-24
python3 $E/tools/extended_sidecar.py > /tmp/e2/Build/worlds/lpc/build/lpc_Answers_Sidecar.yaml
(cd /tmp/e2 && git apply $E/proposed/evidence_sub_question_no_fill.patch)
python3 $E/tools/turn_path.py $PWD /tmp/e2_base $E/results/turn_path_baseline.json
python3 $E/tools/turn_path.py /tmp/e2 /tmp/e2_prop $E/results/turn_path_proposed.json --routed
git worktree remove --force /tmp/e2
```
