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

## Result, 2026-12-25T06:52Z

```
151 candidates built (2 of them to on-hold/)
alx 38 candidates; baseline 7 overlay 41
  NEW status-ready | 34 expected status-draft findings
cappadocian 38 candidates; baseline 195 overlay 227
  NEW status-ready | 37 expected status-draft findings
desert 36 candidates; baseline 77 overlay 102
  NEW status-ready | 32 expected status-draft findings
syr 37 candidates; baseline 72 overlay 94
  NEW status-ready | 34 expected status-draft findings
151 findings 27 correct; check failures: []
```

The only new gate findings are the expected draft-status ones. New source records do not appear among them, because source records do not ship.

**About `verification_state` in the candidates.** The changed claims were read at the lines given in `sources`. The rest of each record keeps the state it already had, and that state was not re-checked here. A `verified-direct` on a candidate therefore vouches for the new sentences, not for the whole record.

**Greek and Latin.** `build_findings.py` matches Greek and Latin quotations against the scanned text, errors included. It shows that the words are at those lines. It does not check the translation.
