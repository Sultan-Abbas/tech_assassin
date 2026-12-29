#!/bin/bash
# Draws every frame -> out/video.mp4, with sound if out/sound.wav exists
# Test frames only: bash make-video.sh 1.5,12.0,60.4   (saved as out/test_00.jpg ...)
set -eo pipefail; cd "$(dirname "$0")"; . ./serve.sh
if [ -n "$1" ]; then node render.cjs test "$1"; exit; fi
N=$(python3 -c "import json;print(round(json.load(open('ev.json'))['dur']*30))"); rm -f out/seg*.mp4 out/list.txt; i=0
for a in $(seq 0 150 $((N-1))); do b=$((a+150)); [ $b -gt $N ] && b=$N; echo "$i $a $b"; i=$((i+1)); done | xargs -P "${JOBS:-4}" -L 1 node render.cjs seg
for k in $(seq 0 $(( (N-1)/150 ))); do echo "file seg$k.mp4"; done > out/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i out/list.txt -c copy out/silent.mp4
if [ -f out/sound.wav ]; then ffmpeg -y -loglevel error -i out/silent.mp4 -i out/sound.wav -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart out/video.mp4; else cp out/silent.mp4 out/video.mp4; fi
echo "done: out/video.mp4"
