#!/bin/bash
S=$SCRATCH; : > $S/w.txt
for t in "$@"; do P=$S/pb-$t/rec/cft-website/audio/tree/names-probe.mp3; L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $P); for a in $(seq 0 3 ${L%.*}); do echo "$P@$t $a@$a@$((a+4))"; done; done >> $S/w.txt; timeout 75 python3 $S/stress.py < $S/w.txt 2>/dev/null | sed -E 's/\(-?[0-9]+dB,([0-9]+)Hz\)/\1/g'
