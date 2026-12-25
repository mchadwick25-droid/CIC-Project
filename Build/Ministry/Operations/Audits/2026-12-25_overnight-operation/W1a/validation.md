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
