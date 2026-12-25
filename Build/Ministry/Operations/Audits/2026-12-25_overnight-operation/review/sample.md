# Sample and selection

- **Blocking:** all 59 (W1a 16, W1b 10, W1c 23, W4 10). W1a-044 was drawn as a major and became blocking at `b208c2d5`.
- **Majors, first draw:** seed 20261225, about one in four from each worker, spread by world or era. Script logic: shuffle the worlds, shuffle within each, take one from each in turn.
  - W1a: 007, 011, 025, 031, 032, 044, 047, 049, 056, 059, 064
  - W1b: 009, 016, 021, 029, 034, 039
  - W1c: 013, 015, 022, 026, 033, 044, 049, 057, 060, 064
  - W4: 006, 010, 028, 036, 039, 043
- **Majors, second draw:** seed 20261226, four of the 14 added at `b208c2d5` and `1e136645`: W1a-066, 067, 076, W1c-067. (The draw treated W1c-069, moved from W1c-066, as new.)
- **Majors, third draw:** seed 20261227, two of the seven added at `0843163a`: W1a-084, 085.
- **Remaining majors:** at the coordinator's request, every other major in W1a, W1b and W4 was then reviewed (75). No sampling. The claim and the source passage were read together with the worker's reasoning, so these are less blind than the first set. The two Serapeum and qyama-related points that may touch blind-review records were left unjudged.
- **W1b, third batch (`57994ced`):** all ten new blocking findings and all new majors (28). No sampling.
- **W4b, first batch (`e95c62dc`):** both blocking findings; five of ten majors, seed 20261228 (W4b-008, 010, 013, 014, 022); eight stories from its `examined-correct.jsonl`, same seed.
- **Worker controls:** seed 20261225, three from each `examined-correct.jsonl` (12).
- **Unflagged W1 records:** seed 20261225, three from each W1 worker, each from a different world, among stories, witnesses, demonstrations and limits that no finding, control or candidate names (9). Blind-review records were excluded.
- **Unflagged W4 stories:** seed 20261225 drew 21 stories of eras 1 to 7, three from each era, all marked "primary text not yet read" and not flagged. I tested the eight whose source I could open most easily. That second step was not random, so the result is a warning and not a rate.
- **Order of reading:** for blocking findings, mostly record and source first and the worker's reasoning after. For the major samples the claim and source passage were printed first, with the reasoning in the same step for some. The worker's line numbers were used to find passages, and the text around them was read.
