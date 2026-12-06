# ANIMATIONSFILE pipeline3d — kit characters in a 3D cel world (since 2026-12-04)

The current channel format. The kit (`../cel_kit.tar.gz`) draws the characters as sprites.
Remotion + @remotion/three builds the 3D world and the camera. Read `RULES.md` first.
The worked example is "A Judge Fined a Dead Man $40" (Judge Roy Bean, 40 s, 1200 frames):
- `proj/src/`: World.tsx (sets), story.ts (positions, visibility, 24-shot camAt), Scene.tsx, Sprite.tsx, Root.tsx
- `story/`: cast_b.py (gen.make specs + prop drawers), sprites_b.py (per-frame poses -> PNG + sprites.json)
- `audio/`: gen.py (voice lines + Whisper check), sfx.py (SFX bed), script.txt, lines.json
Copy and rewrite these for each new story. Absolute paths inside are from the example
workspace, so change them to your work dir.

## Setup (fresh cloud workspace, CPU only)
1. Extract the kit: `mkdir celkit && tar xzf cel_kit.tar.gz -C celkit`.
   Replace `celkit/kit/gen.py` with `kitpatch/gen.py`. It adds hats cowboy/bowler/lady and a taller body bbox.
   Fonts: `mkdir -p ~/.fonts && cp celkit/fonts/*.ttf ~/.fonts && fc-cache -f`.
2. Python: `pip install --break-system-packages sherpa-onnx soundfile scipy numpy pillow`.
3. Voice models: GitHub releases work; Hugging Face is blocked.
   - Base URL: https://github.com/k2-fsa/sherpa-onnx/releases/download/
   - Put these in `models/`:
     - `tts-models/sherpa-onnx-zipvoice-distill-int8-zh-en-emilia.tar.bz2`
     - optional, for less robotic output: `tts-models/sherpa-onnx-zipvoice-distill-zh-en-emilia.tar.bz2`
     - `vocoder-models/vocos_24khz.onnx`
     - `tts-models/lexicon-en-us.txt`
     - `asr-models/sherpa-onnx-whisper-tiny.en.tar.bz2`
   - Convert the lexicon to plain `word phones` by dropping the `||`. Save it as `models/lexicon-en-us-plain.txt`
     and append `voice/lexicon_extra.txt`. `voice/narrate.py` (`make_tts`) loads it.
   - Spell every number out, and add each missing word (names, places) to the lexicon.
   - The voice prompt is `voice/prompt5.wav` + `voice/prompt5.txt`. These are the user's narrator clone, and the user owns them.
4. Node: copy `proj/` into the work dir and run `npm i`. Chrome is at `/usr/bin/google-chrome`.
   If Chrome is missing, run `npx remotion browser ensure` and pass that path.

## Steps per video
1. Story and script.
   - Pick the story per RULES.md and write `script.txt`, one short phrase per line.
   - Write it as storytelling, not reading.
2. Voice (`audio/gen.py`).
   - Generate each line at speed ≤ 0.98, because speed > 1 truncates. Split long lines.
   - Run Whisper on every line and regenerate any line it gets wrong.
   - Assemble per line with ffmpeg `atempo`: vary it per line (about 1.05-1.25) and vary the gaps (see RULES).
   - Write `lines.json` = [[t0, t1], ...] in seconds, plus `voice.wav`.
   - Set `DUR` to the voice length in frames plus about 0.6 s.
3. Characters. Write `cast_*.py` (gen.make) and `sprites_*.py`:
   - It sets the pose per frame for every character.
   - It dedups by pose hash and writes `proj/public/sprites/...` and `proj/src/sprites.json`.
   - Keep everyone full body. Use closed mouths except while a character speaks.
4. World and camera.
   - Write World.tsx sets and story.ts.
   - Change the shot about every 2 s. Mix angles: low tracking, push-in, aerial, orbit, whip, dutch, POV.
   - Camera = pos/yaw/pitch/roll/fov per frame. Apply as rotation order YXZ, `(pitch, yaw+π, roll)`.
5. Contact sheet first.
   - Bundle once (`npx remotion bundle src/Root.tsx --out-dir build`) and render stills from `build`: about 5 s each.
   - Sprites need the redraw fix in Sprite.tsx/Scene.tsx (window.__adv), or stills have no characters.
   - `stills.sh 0.4 <frames>`, then `sheet.py`.
   - Look at every shot with Read: no camera inside geometry, full bodies, nothing blocking the subject.
6. Render: `WORK=<dir> N=<frames> COMP=<id> proj/render_all.sh`.
   - It renders 120-frame chunks, about 4 s/frame.
   - Run it in the background with a long timeout and poll.
   - Never use `--scale`, and never `--concurrency` > 1: both give tiled garbage frames.
   - Re-render the first frame of each chunk with `npx remotion still`.
7. SFX (`audio/sfx.py` with `celkit/kit/sound.py`).
   - Real-world sounds only, NO music.
   - Bed at about -24 LUFS, sidechain-ducked under the voice. Final mix about -14 LUFS.
8. Post: `WORK=<dir> N=<frames> SMEAR="a-b,c-d" SUBS='[[["forty","dollars"],"$40"]]' python3 post.py`.
   - It adds the whip smear and captions only.
   - The picture stays clean: NO old-TV finish.
9. Encode.
   - `ffmpeg -framerate 30 -i proj/out/fin/%04d.jpg -i mix.wav -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest out.mp4`
   - Check it with ffprobe.
10. Thumbnail.
    - 1080x1920 from the strongest moment, with a closed-mouth expression.
    - Add a 2-4 word hook in Luckiest (cream and gold, dark outline) in the top 8-25%.
