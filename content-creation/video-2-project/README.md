# Video 2 project files

Everything that draws and mixes "An AI agent makes my plan" (draft 13). Reuse it, so the character, the robot, the colours and the captions stay the same in every video. The style rules are in `CLAUDE.md`, section 12.

## What is not here

This repo is public, so these are kept out of it. Put them in a folder called `audio/`, which git ignores:

| File | What it is |
| --- | --- |
| `recording-13.wav` to `recording-17.wav`, `recording-19.wav`, `recording-20.wav`, `recording-36.wav` | Sultan's voice, after cleaning (48 kHz, mono) |
| `music.wav` | The music track (48 kHz, stereo). Without it, there is no music |
| `hehe-boy.wav`, `wow.wav` | Meme sounds. Without them, those moments are silent |

The picture can be drawn without any of them. The sound needs the voice recordings.

## Set up

Needs Node, Python 3, ffmpeg and Playwright with Chromium.

```bash
npm ci
pip install -r requirements.txt
```

## Make the video

```bash
bash make-video.sh 1.5,12,60.4   # test frames at these seconds, saved in out/
bash make-sound.sh               # out/sound.wav (needs audio/)
bash make-video.sh               # out/video.mp4
```

Run `make-sound.sh` before the last step, or the video has no sound.

## What each file does

| File | Job |
| --- | --- |
| `tl.py` | The cut list: which part of which recording, the pauses, and the time of every word. Writes `ev.json` |
| `ev.json` | The timeline. Captions, mouth, scenes and sounds all read from it |
| `page.js` | All the scenes and the captions |
| `build.py` | Styles, the agent robot and the icons. Writes `page.html` |
| `brick.js`, `bd/` | The 3D student: face, moods, hoodie and hair |
| `render.cjs`, `srv.js`, `serve.sh` | Draw the frames |
| `mix9.py` | Sound effects and the final mix |
| `cine.py` | Deep hits and swells |
| `sky.py` | Places the music, with its climax on the logo |
| `sfx/` | The effects maker, the notification sound and the short cheers |
| `ver` | 1 = black screen joke (the final version). 2 = an older "wow" version, which is not kept up to date |
| `tools/body.py`, `tools/hair.py` | Made the hoodie and hair shapes in `bd/`. Only needed to redesign him |
| `tools/clean_voice.py`, `tools/transcribe.py`, `tools/word_times.py` | Remove noise, turn speech into text, and find word times. They need speech models in `models/`, which are not saved here |

The student's moods (`m`) in `page.js` include `smile`, `smirk`, `flat` and `wob` (worried). `bu` lifts his eyebrows, `blink` closes his eyes, `wide` makes them bigger, and `shirt` changes the hoodie colour.

## Start a new video

1. Copy this folder and give it the new video's name.
2. Clean the new recordings and put them in `audio/`.
3. Write the new cut list in `tl.py`: one line for each phrase, with its words and times.
4. Change the scenes in `page.js`. Scene start times are near the top, and most are tied to a spoken word.
5. Move the sound effects in `mix9.py` to the new words.
6. Check test frames, make the sound, then render.

## Licences

- Gabarito font: SIL Open Font License, see `fonts/OFL-LICENSE.txt`.
- three.js: MIT, installed by npm.
