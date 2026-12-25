# One Mistake — daily Short pipeline (fully cloud)

Channel: **One Mistake** (YouTube, channel id UCIrr8QdevpMs9CKSCkTnrrQ, Zapier YouTube connection id
`0202007f-9e66-81cd-b202-29003461332e`, called "YouTube #2"; the default YouTube connection is a DIFFERENT channel,
so ALWAYS pass this connection_id). Owner is in Pakistan (Asia/Karachi). Runs entirely in the cloud: never use
computer/device/browser tools, never Google Drive sharing.

- **ACTION SOUNDS (owner 2026-12-25, newest):** whatever falls, hits the ground, explodes, shoots, drives or flies past in the
  picture must be HEARD at that exact moment: falling whistle then hit, bomb clank then explosion, planes passing, brakes,
  steps, things dropped, scenes folding flat. Write them in sfx.py inside `with act():` (fall, hit, drop, metal, explode,
  splash, pass_, prop, putt, rumble, cannon, thunder, ping, launch, steps, creak, zap, folds): that track is not pushed
  down by the voice like the rest. Each one short, never a bed. Sober films (KAL 007, Kokura): no explosion, no jokes.
- **POPUP SOUND = "POK" (owner chose it from 8 samples, 2026-12-25, newest):** engine/pok.wav (bottle cork), once per moment, no boing / plop / splat with it.
- **ONE BUBBLE (owner 2026-12-25, newest):** no run of pop-pop-pop. Everything that belongs together comes out AT ONCE and
  gets exactly ONE bubble sound, always the same note. The engine does it: `om3d.popscan()` groups the pop-ups (within
  0.45 s = one moment) and writes audio/poptimes.json; `bubbles()` in the project's sfx.py puts the single sounds
  (at least 1.5 s apart). Render the scene (or a still) BEFORE sfx.py. Hand-placed `plop`/`splat` are silent now.

## Format (standing rules from the owner, newest wins)

- **NO CONTINUOUS BACKGROUND SOUND (owner feedback 2026-12-24, newest):** never a sound that keeps running under the video (engine, crowd,
  wind, boots, sonar, room tone, long slide whistles), above all not while the roads / places open. Only short single effects with real
  silence between them: one soft landing, then at most 7 clean plops 0.115 s apart. Check: no unbroken effect longer than ~1 s.
- **SOUND (owner feedback 2026-12-24):** fun cartoon effects, no music. Every pop-up = a round "plop" (groups climb a scale), big things =
  "boing", diving in = one short soft landing (no long slide whistle), plus gags (aooga horn, sheep, taxi, sad horn, ta-da). Kit: `engine/omsfx.py`;
  end sfx.py with `duck(.24)` so the effects step back under the voice. Reference full Short: `projects/moon_attacks_full/`.
  Build order: om_prep -> voice (one long take + om_split.py) -> build_narration -> om_align -> om_clock -> stills.sh -> om_build.sh -> QA agent.
- **DIVE INTO THE MAP (owner feedback 2026-12-24, newest, replaces both opening versions below; he then asked for the full video in it):** nothing opens
  like a door or a book. The camera flies down INTO the paper map; the print gets finer until the streets, coast and town blocks of
  the place are there (same paper look), and people / houses / vehicles fold up out of that ground with true shadows. They fold flat,
  the camera rises, follows the dotted red route over the map and dives in at the next place.
  Engine `om3d.runzoom`, sample `projects/moon_attacks_zoom_10s/` + `style/popup_2026-12-24/the_moon_attacks_zoom_10s.mp4`.
- (older, rejected) **THE MAP ITSELF OPENS (2026-12-24):** no book that opens downwards. The
  paper map splits at the place of the story and its two halves fold open left and right; streets are printed inside, buildings /
  characters fold up with true shadows; they fold flat, the map closes, the camera flies over the map (dotted red route) to the next
  place and the map opens there. Loud, real paper sounds on every opening / closing (`omsfx.mapopen / mapclose / rustle`).
  Engine `om3d.runmap`, sample `projects/moon_attacks_map_10s/` + `style/popup_2026-12-24/the_moon_attacks_map_10s.mp4`.
- **POP-UP BOOK ON THE MAP (owner request 2026-12-24, newest look, sample sent, waiting for his OK):** a real book lies on the
  paper map; it opens like a copy, the street is printed on the page, buildings / characters / vehicles fold up with true shadows,
  then everything folds flat, the page turns and the next scene pops up; at the end the book closes. 3-5 spreads per Short.
  Engine `onemistake/engine/om3d.py`, sample `projects/moon_attacks_10s/` + `style/popup_2026-12-24/the_moon_attacks_10s.mp4`.
  Choose SHORT, simple topics (he found Sarajevo too long). Show him 10 s first when the look changes.
- **PAPER POP-UP MAP (owner rule 2026-12-24, newest look):** keep the paper-map animation; every character, car, building,
  soldier folds up out of the map like a pop-up book, joined at a little paper foot, with a real cast shadow lying ON the map.
  Use the red locator pin as little as possible (normally not at all). Engine: `onemistake/engine/` (omlib.py, om_prep.py,
  om_clock.py --dummy, om_ass.py, stills.sh); sample stills `onemistake/style/popup_2026-12-24/`; example `projects/day01_sarajevo/`.
- **VOICE LIMIT (owner rule 2026-12-24):** if the voice quota is used up, still build the scenes (om_clock.py --dummy) and save
  them in `projects/dayNN_<slug>/`; the voice is added later. Commit after every step so nothing is lost with a session.
- **10-DAY PLAN + QA AGENT (owner rule 2026-12-24, newest):** topics 2026-12-25 to 2027-01-03 are fixed in
  `onemistake/plan_10_days/SCRIPTS.md`: take the row for today's Pakistan date (or the next row not done), use its
  checked script, title, description, tags and "Never say" list; do NOT research another topic. Record with Puck (split the
  script into 7-8 TTS segments; fallback model see NOTE 2026-12-24). Schedule at 18:17 PKT on YouTube (private + publish_at
  13:17 UTC) and Instagram + TikTok via Publer, as in "Scheduled publish (YouTube + Instagram + TikTok)" at the end of this file. Mark the row
  "done + link" in SCRIPTS.md. Every video passes the SEPARATE QA AGENT gate in `onemistake/qa/QA_CHECKLIST.md`
  ("APPROVED FOR RENDER" before the full render, "APPROVED FOR UPLOAD" before any upload).
- **PREPARED VIDEO FIRST (2026-12-22):** if `onemistake/next/READY.md` exists, today's video is that prepared
  project: follow READY.md instead of researching a new topic, publish it, then `git rm -r onemistake/next` in the
  same commit as the log line.
- **SCRIPT STYLE (owner rule 2026-12-22, newest; replaces "~33-38 s, 8 short lines" below):** every One Mistake
  script is a 55-60 s voiceover of **175-195 words**, still a REAL, verified historical mistake + WHAT IF, written in
  this narrative shape:
  1. Paradox hook (first sentence, no greeting): a bold, absurd-sounding claim with a surprising outcome.
  2. Sentence 2 starts with "You see," and sets the real place/time and its extreme problem.
  3. Two normal fixes that failed (past tense) — the ordinary steps people took that did not stop the danger.
  4. One extreme moment in vivid PRESENT tense ("goes", "puts", "is brought"), with one short sharp line of pressure
     from the crowd/officers/generals and a calm 3-4 word reply or reaction. Honesty: never invent a quote for a
     named real person; use a real documented quote, or narrate the reaction ("Yeltsin waits. And waits.").
  5. Visual scoreboard: a concrete countable sign on screen (a counter, a clock running down, a number ticking).
  6. Then the "WHAT IF...?" line, and a second "You see," at about 65% of the words explaining the human psychology
     in simple everyday words; end on three rapid, specific changes that followed, the last one a funny visual
     detail. No moral summary, no call-to-action.
  Count the words and the position of the second "You see," with a script before recording. Voice: split the
  script into 8 TTS segments (the daily cap is 10 requests). Example: `onemistake/style/script_example.md`.
- **MAP COLOUR (owner feedback 2026-12-22, newest): brownish VINTAGE PAPER ATLAS** like his After Effects reference:
  olive-brown paper land with soft stains and grain, pale grey-blue sea, dashed dark-red borders, thin red roads,
  small serif labels (letter-spaced country names), 3D tilted camera gliding/turning, shallow depth of field (top and
  bottom soft), dotted white route, 3D red location pin dropping with a bounce, white rings. Normal contrast.
  Approved test clip + code: `onemistake/style/papermap/` (make_tex.py builds the paper texture, render.py the shot).
  Full combined look (2026-12-22, newest): `render10.py` / `one_mistake_paper_map_10s.mp4` = this paper map PLUS the
  story countries filled with their flag (multiplied into the paper so it looks printed) with the cartoon eyes popping
  up, the 3D red pin, and PAPER CUT-OUT soldiers that pop up off the map with the same bounce as the pin and march.
- **NEW LOOK (owner feedback 2026-12-22, overrides the older look rules below where they clash; the map colour above wins):**
  - contrast too high: keep a simple, NORMAL look. Final grade with no boost (`eq=contrast=1.0:saturation=1.0`, or drop
    the eq filter); thumbnail env CONTRAST=1.0 COLOR=1.0;
  - map: NOT satellite. A simple flat map: plain light-blue sea, plain sand land, thin coastlines, countries in the
    story filled with their flag + white edge + cartoon face (faces stay as they are);
  - soldiers: flat PAPER CUT-OUT soldiers (solid colour shapes, thick white paper edge, soft drop shadow, little
    fold-out stand) standing on the map, instead of the 3D pop-up soldiers;
  - camera: 3D overhead angles that turn and glide over the map (board tilted back in perspective, slow rotation and
    a new angle about every 2 s) instead of the stand-then-fall board;
  - approved style frame: `onemistake/style/one_mistake_new_style.png`, code in `onemistake/style/new_style_mock.py`
    (flat map + flags + faces + `paper_soldier()` + perspective camera) — build the next video from it.

- Niche: **WHAT IF / One Mistake** — a real historical moment (war, crisis, near-miss, disaster) where ONE mistake
  or ONE decision changed (or almost changed) history. First the true story, then "WHAT IF..." the consequence.
  Old, verifiable events; facts checked on 2+ sources. Never a topic already in `_published.md`.
- ~33-38 s, 8 short lines, hook in line 1 (first 2 s). Fast narration.
- Voice: Google AI Studio TTS (Zapier "Google AI Studio (Gemini)" generate audio), voice **Puck**, joyful/upbeat,
  model `gemini-3.8-flash-tts` (free tier: 3 req/min, 10/day; on 429 wait 25 s; if the daily cap is hit use
  `gemini-2.5-flash-preview-tts` with the same voice). One request per line; download the returned URL with curl.
  NOTE (2026-12-21): Zapier turns every model name into `gemini-3.8-flash-tts`, so the fallback shares the same 10/day
  cap; the cap resets at midnight Pacific (12:00/13:00 Pakistan time). Never burn requests on tests. The voice usually
  READS THE STYLE PROMPT ALOUD first: find the first ~0.4-1.0 s silence (silencedetect -40dB) and keep only what follows.
  Style prompt: "Say in an upbeat, energetic, storytelling YouTube Shorts voice, fast pace:".
- Look (see `football/scene.py` + `scripts/popup_render.py`, the reference build "One Match War"):
  - satellite map background everywhere (also behind the tilted board — never empty navy);
  - countries = real map shape filled with the FULL flag, thin white edge (NO thick black outline), big cartoon
    eyes with expressions (neutral/shocked/scared/angry/happy/smug/sad), THIN small eyebrows;
  - tiny code-drawn 3D "pop-up book" soldiers standing up off the map, marching from one country into another;
    everything happens ON the map (no separate scenes/panels);
  - camera: NO spinning. The map stands facing the camera, then falls flat with a bounce, soldiers walk on it;
    new angle/zoom about every 2 s;
  - light contrast only (final grade `eq=contrast=1.02:saturation=1.04`), no heavy look;
  - big condensed-caps title cards/counters at the top (fy 0.13-0.31).
- One-word subtitles (`scripts/make_ass.py`, keywords yellow); keep them clear of the titles.
- Sound: NO music. Real-world SFX only (gunfire, booms, crowd, planes, wooden thud on every map fall, glitches,
  hard cut at the end) — copy `scripts/fw_sfx.py` and retime to the new story. Mix with `--sfx-db -5`.
- No photos of real people. Real people only as names or labelled illustrations.
- Title: exactly **3 words**, curiosity hook (examples: "One Match War", "One Vote Away", "America Nuked Itself?").
  Description: 2-4 sentences of the true story + "WHAT IF..." line + "Country characters are illustrations. Voice:
  AI (Google AI Studio)." + 4-6 hashtags incl. #Shorts #OneMistake #WhatIf #History. 8-12 tags. Category 27.
- Thumbnail: vertical 1080x1920 JPEG < 2 MB, clean strong frame (map character), 2-line hook in big type,
  small tag "TOPIC · YEAR" (`scripts/make_thumb.py`, env CONTRAST=1.03 COLOR=1.05).

## Kit

`onemistake_kit.tar.gz` holds everything at the paths the scripts expect:
`/home/claude/{scripts,football,petrov,iranair,b59,gold,dl,env.sh}` and the cinematic-film skill.

```bash
cd /home/claude && tar xzf /home/claude/qashu24-media/onemistake/onemistake_kit.tar.gz
S=/root/.claude/skills/synced/89ce6567-b187-475e-b266-98447e849d88_0fd65b6b-ccea-4faa-b3bf-597ea06fc309/cinematic-film
[ -d "$S" ] || { mkdir -p "$(dirname $S)"; cp -r /home/claude/cinematic-film "$S"; }
pip install --break-system-packages skia-python soundfile 2>/dev/null | tail -1   # numpy/opencv/pillow/scipy usually present
# 2026-12-21 update, unpack AFTER the kit: newer scripts, the straydog project, atlas + water map the kit lacked
tar xzf /home/claude/qashu24-media/onemistake/kit_update.tar.gz
cp -rn football/assets/prep/{*.png,photos} straydog/assets/prep/
mkdir -p ~/.fonts && cp football/fonts/cond.ttf ~/.fonts/BebasNeue.ttf && fc-cache -f     # subtitle font
. ./env.sh      # sets $S
```

**Newest reference build = `straydog/`** (copy this one, not football). Extra helpers in the update:
- `scripts/gen_T.py <proj>`: writes `audio/T.json` from `audio/timing.json` + `audio/keys.json` ({name: [line, word index]}).
- `scripts/probe.sh <proj> <new_dir> t1 t2 ...` + `scripts/sheet.sh <dir> <abs prefix>`: pass A+B stills as contact sheets.
- `scripts/finish.sh <proj> <proj>_sfx.py <final.mp4>`: sound, mix, captions, grade. `straydog_sfx.py` reads all times from
  T.json and the thuds from the scene's tilt keys, so it follows any retime.
- `scripts/asr_check.py <proj>` (pip install pocketsphinx): rough offline transcript of each line; run it before the full render.
- `scripts/word_times.py`: word times pinned to the real pauses in the voice; used by gen_T.py and make_ass.py.
- If the natural read lands at ~33 s already, skip the tempo squeeze (Puck reads fast on its own).
- The whole scene is driven by T.json: build and check it with dummy audio while waiting for the voice.
- `popup_render.py`: `under` (countries continue past the frame edge), `red` (what-if wash), `fade_out`.
- NOTE (2026-12-22): the TTS daily cap was already spent at the morning run and only 7 lines came through after the
  13:00 PKT reset; line 8 reused a phrase cut from line 1. Generate the voice FIRST (before any building) and keep a
  plan for a line built from audio already received. Never run a second `render.py` for the same project while the full
  render runs: they share `<proj>/out/chunks` and the full render gets corrupted (pass absolute --out paths).
- NOTE (2026-12-24): `gemini-3.8-flash-tts` hit its 10/day cap after 6 requests at 14:00 PKT (other automations share it);
  `gemini-2.5-flash-preview-tts` (same Puck voice, same read-aloud prompt to trim) then WORKED, so it is a real fallback.
  QA also caught: a country label on the paper texture overlapping a city label (Havana under CUBA) and a counter shown
  for only 0.7 s after the fast-read squeeze; start counters on an earlier key word so they hold >= 2 s.
- NOTE (2026-12-22): for maps near the Arctic, extend the satellite past the pole (`y0 -= 3500` in make_sat) and clean
  Russia's outline (it wraps over the pole as a thin sliver); see the `_clean()` helper in the lostletter scene.

`petrov/ iranair/ b59/ gold/` are only there because scenes import helpers from each other
(`football/scene.py` imports `petrov/scene.py`, which imports `iranair/scene.py`). Do not delete them.

## Steps for a new video (copy the football project)

1. `cp -r football <slug>` and replace every `/home/claude/football` inside `<slug>/scene.py` with `/home/claude/<slug>`.
2. Write `<slug>/script.json` (8 lines; `text` with digits, `spoken` with numbers as words) and
   `<slug>/map.json` (albers projection centred on the region; keep = the countries involved; places for faces,
   border, cities). Run `python3 $S/scripts/make_map.py --project <slug>`, then
   `python3 scripts/make_sat.py <slug> land 20000 <lon_min> <lat_min> <lon_max> <lat_max> 4` (pad the box ~20°).
   Add any new flag painter to `scripts/map_chars.py` (see flag_honduras etc.) and uniforms to UNIFORMS.
3. Voice: one Puck TTS per line -> `<slug>/audio/lines/segNN.wav` (16-bit wav, mono). Write `audio/segments.json`
   like football's (caption, gap_after). `python3 $S/scripts/build_narration.py --project <slug> --lead 0.15 --tail 2.5`
   -> keep a copy of timing.json as `timing_natural.json`, then rerun with `--target` ~8-10% shorter than natural
   (tempo ≤ 1.15) for the fast read. Write `audio/T.json` (story clock: line starts + key words, in final seconds).
4. Rewrite the scene (`build_film` = pass A flat map items/camera; `popups()` = faces, troops, props, HUD;
   tilt keys = stand at each line start, fall on key words). Probe stills at 540x960:
   `python3 $S/scripts/render.py --project <slug> --size 540x960 --probe 1,5,9,...` and for pass B render a short clip
   then `python3 scripts/popup_render.py <slug> clip.mp4 out.mp4 <t0>`. LOOK at every still with Read and fix:
   characters upright, soldiers on the map, titles readable, nothing cut off, no navy background, light contrast.
5. Full render 1080x1920: pass A `python3 $S/scripts/render.py --project <slug> --size 1080x1920 --out <slug>/out/passA.mp4`
   (~5 min, run in background and poll), pass B `python3 scripts/popup_render.py <slug> <slug>/out/passA.mp4 <slug>/out/film_pop.mp4 0`.
6. Sound: `python3 $S/scripts/render.py --project <slug> --cues`, `python3 $S/scripts/build_sfx.py --project <slug>`,
   then your `<slug>_sfx.py` (copy of fw_sfx.py) -> `audio/sfx.wav`, `python3 $S/scripts/mix_soundtrack.py --project <slug> --sfx-db -5`.
7. Captions + finish: `python3 scripts/make_ass.py <slug> <slug>/out/subs.ass 1080 1920` (add new numbers to SPOKEN and
   new keywords to KEY), then
   `ffmpeg -i <slug>/out/film_pop.mp4 -i <slug>/audio/mix.m4a -vf "eq=contrast=1.02:saturation=1.04,ass=<slug>/out/subs.ass" -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 160k -shortest -movflags +faststart <final>.mp4`
   Keep it under 25 MB (re-encode with -b:v 4500k if needed). QA: contact sheet of ~12 frames, view it, ffprobe
   1080x1920 30 fps, audio present.
8. Thumbnail with `scripts/make_thumb.py` from a clean frame (no subtitle). View it.

## Publish (cloud only)

1. Copy `<slug>.mp4` and `<slug>_thumb.jpg` into `onemistake/videos/<YYYY-MM-DD>/` of this repo, commit, push
   (git -c user.name="Qashu02" -c user.email="124063679+Qashu02@users.noreply.github.com"; on reject: fetch, rebase,
   push; never force). Raw URL: `https://raw.githubusercontent.com/Qashu02/qashu24-media/main/onemistake/videos/<date>/<file>`;
   verify with `curl -sIL` (200 + same size; retry up to 3 min).
   Fallback host if GitHub fails: Buffer `upload_client_file` (org 6b0b10be9ea3ef62a35111a1) returns a public S3 URL.
2. Zapier YouTube "Upload Video" (selected_api YouTubeV4CLIAPI, connection_id above): video + thumbnail URLs, 3-word
   title, description, tags, category_id 27, made_for_kids false, default_language en, default_audio_language en,
   notify_subscribers true, privacy_status public (or private + publish_at for a scheduled slot).
   If it answers "throttled", wait 10 min and retry (max 3 tries), then report.
3. "Update Video Thumbnail" (upload_video_thumbnail) with the video id + thumbnail URL; repeat until the result shows
   `shortsAspectRatio`.
4. Append `date | topic | title | link` to `_published.md`, commit, push.

## Scheduled publish (YouTube + Instagram + TikTok), used by the 10-day plan
1. YouTube Upload Video (connection above): privacy_status private, publish_at = today 13:17:00Z (18:17 PKT), category 27,
   made_for_kids false, en/en, notify_subscribers true; then Update Video Thumbnail until `shortsAspectRatio` (max 3).
2. Publer (selected_api App232404CLIAPI, connection 02905969-beea-84ba-bd54-46b0305b1b7b, workspace 6b2a6d60b8ba8e9cad6ec5b0;
   Instagram 6b2a7434b8ba8e9cad6ed3f6, TikTok 6b2a7608b8ba8e9cad6ed799). Publer cannot fetch raw.githubusercontent.com:
   Buffer upload_asset (org 6b0b10be9ea3ef62a35111a1) with the raw mp4 URL -> Publer upload_media with that S3 "source"
   (upload the VIDEO ALONE: photos and videos cannot be mixed) -> ONE create_post with both account_ids, media_ids = the
   video id, state scheduled, scheduled_at today 13:17:00Z. Never call create_post twice; check with find_post first.
   Caption: hook line + emoji, 2 sentences of the true story, "WHAT IF ...? ⚠️", "Country characters are illustrations.
   Voice: AI.", 5 hashtags (#OneMistake #WhatIf #History + 2 story ones).
3. Log line: "date | topic | title | https://youtube.com/shorts/<id> (scheduled 18:17 PKT; Instagram + TikTok via Publer 18:17 PKT)".

