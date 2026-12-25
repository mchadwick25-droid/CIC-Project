# Validation

Candidates are laid over the real records in memory. Nothing under `records/` is written.

```
python3 Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W1a/tools/build_candidates.py
env -u ANTHROPIC_API_KEY -u AWS_ACCESS_KEY_ID -u AWS_SECRET_ACCESS_KEY -u ELEVENLABS_API_KEY \
  python3 Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W1a/tools/validate.py [world ...]
python3 Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W1a/tools/build_findings.py
```

`validate.py` runs `engine.m1.gates.run_all` on each world twice, before and after, and reports only the differences (full result in `validation-<world>.json`). A `status-ready` finding per candidate is expected: candidates are drafts. `build_findings.py` checks that each finding quotes the record and the source word for word at the cited lines.

These checks show that the files are well formed and the quotations real. They do not show that the interpretation is right. That needs the independent reviewer.

## Result, 2026-12-25T06:11Z

```
73 candidates built
cappadocian 14 candidates; baseline 195 overlay 204
  NEW status-ready | 14 expected status-draft findings
syr 26 candidates; baseline 72 overlay 90
  NEW status-ready | 24 expected status-draft findings
alx 16 candidates; baseline 7 overlay 23
  NEW status-ready | 16 expected status-draft findings
desert 17 candidates; baseline 77 overlay 92
  NEW status-ready | 16 expected status-draft findings
77 findings 26 correct; check failures: []
```

The only new gate findings are the expected draft-status ones. The new source records do not appear among them, because source records do not ship.

**About `verification_state` in the candidates.** The changed claims were read at the lines given in `sources`. The rest of each record keeps the state it already had, and that state was not re-checked here. A `verified-direct` on a candidate therefore vouches for the new sentences, not for the whole record.

After the search correction, the desert world was validated again: 17 candidates, with only the expected draft-status findings. `build_findings.py`: 77 findings, 27 correct, no check failures.
