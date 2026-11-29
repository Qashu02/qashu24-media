# Cel cartoon kit v2 (ANIMATIONSFILE)

Hand-inked vintage-cartoon true-story Shorts (cel-cartoon-short skill). v2 adds a generic character
builder, a story-agnostic render engine and a sound library, so a new story only writes 5 small files.

## Setup in a fresh cloud workspace
pip install --break-system-packages sherpa-onnx soundfile scipy matplotlib
mkdir models; download from github.com/k2-fsa/sherpa-onnx/releases into models/:
  tts-models/kokoro-multi-lang-v1_0.tar.bz2, asr-models/sherpa-onnx-whisper-base.en.tar.bz2 (extract both)
cp extra-us.txt models/kokoro-multi-lang-v1_0/ ; mkdir -p ~/.fonts && cp fonts/*.ttf ~/.fonts && fc-cache -f
Voices: 16 am_michael (narrator), 18 am_puck, 26 bm_george, 14 am_fenrir, 3 af_heart. Hugging Face is blocked.

## Shared files
- kit/ink.py, raster.py, rig.py, cast.py (eyes, mouths, hands, sleeves, EXPR), sets.py (rect, audience_row, legacy sets)
- kit/gen.py: gen.make(name, **spec) builds a full rig (heads per expression, body+neck, tapered arms, hands).
  spec keys: skin, coat, trousers, shirt, tie, hair, hair_style (short/cowlick/fringe_bald/bob/long/wild/tonsure),
  facial (none/moustache/beard/full/stubble/chops), hat (none/tricorn/top/mitre/biretta/cap), nose (long/bulb/hook/button),
  head_w, jaw, chin, ears, specs, jowls, gold_tooth, gap_teeth, robe, sw, belly, pattern, cheeks, stole, props={(pose, side): fn}.
  arm poses: down hip point raise chest hold fist shrug mouth out drink book.
- engine.py: Scene, camera, whips, old-cartoon finish, captions (Shorts-safe), per-shot encode.
- timing.py (reads phrases.json + SUBS from script.py), voice.py (Kokoro, lexicon check), asrcheck.py (Whisper per line)
- kit/sound.py: instruments + SFX (musicbox, pluck, piano, pad, choir, heartbeat, whoosh, sting, hit, pop, crack,
  applause, rustle, rumble, sizzle, gulp, drip, buzz, squelch, reverb, save). mix.py: duck + loudnorm -14 LUFS.
- contact.py: contact sheet of stills with the Shorts UI danger zones drawn in red.

## A new story (copy stories/ffirth as a template)
stories/<name>/ script.py (LINES + SUBS), cast_s.py (gen.make calls), sets_s.py, shots.py (STORY, TOTAL, LAYERS, SHOTS), score.py
cd stories/<name>
python3 ../../voice.py            # vo_raw.wav + phrases_raw.json (fix MISSING words in ../../extra-us.txt, copy to models)
python3 ../../asrcheck.py vo_raw.wav phrases_raw.json ; cp vo_raw.wav vo.wav ; cp phrases_raw.json phrases.json
python3 testsheet.py              # joint check of the cast
python3 ../../engine.py still 1.0 5.0 ...  ; python3 ../../contact.py /tmp/c.png stills/*.png   # look, fix, repeat
python3 ../../engine.py go 0 2 & python3 ../../engine.py go 1 2   # wait for both
ls shots | sed "s#^#file 'shots/#; s#\$#'#" > list.txt ; ffmpeg -f concat -safe 0 -i list.txt -c copy video.mp4
python3 score.py ; python3 ../../mix.py ; ffmpeg -i video.mp4 -i mix.wav -c:v copy -c:a aac -b:a 192k -shortest master.mp4
delivery: ffmpeg -i master.mp4 -c:v libx264 -preset veryfast -profile:v main -level 4.0 -b:v 4M -maxrate 5M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 192k -ar 44100 -movflags +faststart out.mp4

## Lessons
- Close-ups: camera y = headY + ~300/zoom so faces sit above the caption band (captions at ~63% height).
- Props/table layers that would cover a face go BEFORE the character.
- Escape & < > in SVG text (ink.text now does this).
- Move a changed part's cache/<story>_* PNGs aside after editing its drawing code.
- Arm prop hooks fire on every use of that pose: give story props their own pose name (e.g. "book").
