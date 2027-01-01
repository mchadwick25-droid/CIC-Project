#!/bin/bash
# loud.sh <in> <out.mp3> <kbps>: a finished recording raised to the level of the Shorts, -16 LUFS, with its peaks held down. Words and timing stay as they were; no credits.
m(){ ffmpeg -hide_banner -nostats -i "$1" -af ebur128=peak=true -f null - 2>&1 | awk '/Summary/{s=1} s&&/ I:/{i=$2} s&&/LRA:/{l=$2} s&&/Peak:/{p=$2} END{print i,l,p}'; }
read I L P < <(m "$1"); G=$(python3 -c "print(-16-($I))"); T=$(mktemp --suffix .mp3)
for k in 1 2 3; do ffmpeg -y -v error -i "$1" -ac 1 -af "aresample=176400,volume=${G}dB,alimiter=limit=0.79:attack=5:release=80:level=false,aresample=44100" -c:a libmp3lame -b:a $3k "$T"; read i l p < <(m "$T"); G=$(python3 -c "print($G+(-16-($i)))"); python3 -c "exit(abs(-16-($i))>.15)" && break; done
mv "$T" "$2"; echo "$(basename $1): $I LUFS range $L peak $P -> $i LUFS range $l peak $p"
