#!/bin/bash
# Voice + effects + music -> out/sound.wav (needs the private audio/ folder)
set -eo pipefail; cd "$(dirname "$0")"; PY=${PY:-python3}
$PY tl.py; . ./serve.sh; node render.cjs mark
$PY sky.py; $PY cine.py; $PY mix9.py
ffmpeg -y -loglevel error -i mix9.wav -af "volume=8.0dB,alimiter=limit=0.79:attack=4:release=80:level=false" -ar 48000 out/sound.wav
