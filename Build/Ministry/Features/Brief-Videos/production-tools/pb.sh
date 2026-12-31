#!/bin/bash
# pb.sh <tag> <text>: one names test in its own copy, then sounds with loudness and pitch
S=$SCRATCH; T=$S/pb-$1; rm -rf $T; mkdir -p $T; cp -r $S/rec $T/rec
python3 - "$T" "$2" <<'P'
import json,sys
p=sys.argv[1]+'/rec/cic-website/data/world-census.json'; json.dump(dict(movements=[dict(id='names-probe',name='names-probe',kind='tradition',longDescription=sys.argv[2])],eras=[]),open(p,'w'),ensure_ascii=False)
P
cd $T/rec; timeout 40 node Build/tools/generate_tree_narration.mjs --only names-probe --voice-id onwK4e9ZLuTAKqWW03F9 --model eleven_multilingual_v2 --output-format mp3_44100_64 --voice-settings '{"stability":0.95,"similarity_boost":0.68,"style":0,"use_speaker_boost":true}' --approved-run "Names test for Like a Lyre (Mark, 2026-12-30: ok the montanism is ready for recording)" --char-cap 700 > $T/log 2>&1; grep -oE "credits=[0-9]+|FAILED.*" $T/log
