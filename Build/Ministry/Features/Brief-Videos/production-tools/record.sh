#!/bin/bash
# record.sh <slug> <char cap> "<the run, with Mark's words>": one tradition or story in Daniel's voice, approved settings, in its own copy of the workflow
S=$SCRATCH; W=$S/run-$1; rm -rf $W; cp -r $S/rec $W; cd $W
node Build/tools/generate_tree_narration.mjs --only $1 --voice-id onwK4e9ZLuTAKqWW03F9 --model eleven_multilingual_v2 --output-format mp3_44100_64 --voice-settings '{"stability":0.95,"similarity_boost":0.68,"style":0,"use_speaker_boost":true}' --approved-run "$3" --char-cap $2
