#!/bin/bash
# Validate each named world in parallel, with no service keys in the environment. Run from the repo root.
D=$(dirname "$0"); python3 "$D/build_candidates.py" || exit 1
for w in "$@"; do env -u ANTHROPIC_API_KEY -u AWS_ACCESS_KEY_ID -u AWS_SECRET_ACCESS_KEY -u ELEVENLABS_API_KEY python3 "$D/validate.py" "$w" & done; wait
