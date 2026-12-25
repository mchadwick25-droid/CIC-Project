#!/bin/bash
# Gates on the three worlds at the same time. Run from the repository root.
D=$(dirname "$0")
for w in hal ijc pahc; do env -u ANTHROPIC_API_KEY -u AWS_ACCESS_KEY_ID -u AWS_SECRET_ACCESS_KEY -u ELEVENLABS_API_KEY PYTHONDONTWRITEBYTECODE=1 python3 "$D/validate.py" $w > /dev/null & done
wait
python3 -c "
import json,sys
for w in ('hal','ijc','pahc'):
    d=json.load(open('$D/validation_'+w+'.json')); print(w,d['candidates'],d['baseline_findings'],d['overlay_findings'],d['expected_draft_status'],json.dumps(d['new'],ensure_ascii=False)[:900])"
