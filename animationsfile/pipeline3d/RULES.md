# ANIMATIONSFILE — standing rules and feedback log

Every daily run reads this file first and follows every rule. When the user answers a
feedback questionnaire, add the new rules here (newest at the bottom of the log) and push.

## Format
- ONE video per day, every 24 hours, at 7:11 PM Pakistan time (Asia/Karachi) = 9:11 AM
  New York, on YouTube, TikTok and Instagram (set 2026-12-04; the first was made public at
  7:11 PM PKT that day). Start making the video 4 hours before the slot so it is finished,
  checked and scheduled before the slot.
- (2026-12-07, overrides 40-60 s) About 40 s (38-43 s), vertical 1440x2560 render, 30 fps. Upload private + publish_at, never public.
- YOUTUBE CONNECTION (2026-12-06): Zapier's DEFAULT YouTube connection ("YouTube #3") is a different
  channel (Little Helpers Club). Always pass connection_id 02dc40c3-46ba-896e-8643-3a7d9a66ddfb (titled
  "YouTube" = ANIMATIONSFILE, UCGWTvFVyi17U-p5tmeNE2Jw) to every YouTube action, and check the upload
  result says channelTitle ANIMATIONSFILE. Playlist "Crazy True History, Animated 📜" = PLdIsdqtJ2pJk.
- Vertical 1080x1920 thumbnail on every YouTube upload (run "Update Video Thumbnail"
  after the upload until the result shows shortsAspectRatio).
- TITLES (2026-12-18, user: "titles are too lengthy", OVERRIDES every longer curiosity-title rule): 3-5 words + one emoji + " #shorts"
  on YouTube (e.g. "Trumpets on a Speeding Train 🎺 #shorts"). Use the same short title + emoji (without #shorts) on TikTok and Instagram.

## Story
- A unique, funny, little-known TRUE story (dead people only). Never a topic, person or event
  already in `animationsfile/_published.md`. Never copy a competitor's story. No gross-out.
- Fits the niche: lords, rulers, judges, officials, odd laws/lawsuits/blunders, funny history
  experiments; US and UK stories do best. Verify every fact.
- Hook in the first 2 seconds: open on the funniest/most shocking moment, then rewind.
- (2026-12-05) Pick stories with real stakes: war, power, rulers outsmarting or fooling people.
  Roman emperors at war are a preferred theme. The story must be little-known and hard to find
  on competitor channels (search YouTube Shorts titles for it first). No fluffy food/party trivia:
  the user called the Andrew Jackson cheese-party topic a bad idea.
- (2026-12-05, 3) Prefer the DEADLIEST wars (huge real wars) with an absurd true cause or twist.
- (2026-12-05, 2) The story must be a REAL WAR: actual battles, invasions, sieges, with a funny true
  twist inside the war. Not a non-war (the Domitian "fake prisoners" story was rejected as "so bad").
- (2026-12-06) EVERY story needs a real TWIST: a surprising true reveal near the end that flips what the
  viewer expected (not just "and then he did something else"). Write the twist in one line before scripting;
  if the story has none, pick another story. Set it up early, hold it back, land it in the last 5-8 s.

- (2026-12-10) STORY THEME (user): WW1 stories where the hidden, UNEXPECTED ENEMY is an ANIMAL or nature that attacks or kills
  soldiers (bees, hippos, lions, rats, snakes...), or a so-called MIRACLE of the war (Angels of Mons, the Miracle of the Marne...).
  Still true, little-known, with a twist; propose the story and script for approval first when the user is present.

- (2026-12-18, TOP PRIORITY, user: channel is ~1 month old with only 17 subscribers, "you have only one chance") THREE TWISTS per story:
  a twist in the HOOK (first 3 s show a shocking/unexpected fact, not an establishing line), a MID twist at about 45-55% of the video
  ("But here's what nobody expected..."), and the FINAL twist in the last 5-8 s. Before scripting, write the 3 twists as 3 one-line beats;
  if a story cannot give 3 real, verified surprises, reject it. Research properly: compare at least 3 candidate stories (web search) and pick
  the one with the most surprising beats, not the first one found.
- (2026-12-18) EXCITEMENT ("excitement is low"): every line must push the story forward (no slow setup lines like "Okay, so. Place, year.");
  faster, more energetic delivery (atempo 1.25-1.4, shorter gaps, 0.3-0.5 s pause only right before a twist), a new shot every 1-1.5 s,
  an SFX hit + punch-in zoom or shake on every reveal word, constant movement in frame (people doing things, smoke, birds, flags).

## Picture
- The channel's own ANIMATIONSFILE kit characters (cel_kit: gen.make / char_layers sprites),
  FULL BODY in frame, inside a 3D cel-shaded Remotion world (pipeline3d/).
- SIGNATURE TRANSITION (user's example, 2026-12-04): the camera pushes into a character's
  face and right into his EYE (fast accelerating push, eye fills the frame, a dark pupil
  wipe), and the next scene opens out of that eye/pupil (reverse pull-out). Use eye-dives
  (or other motivated match transitions: through a keyhole, a coin, a hat, a window) for the
  main scene changes, at least 2-3 per video; keep plain hard cuts for the minority.
  Every shift must feel motivated and connected, like the reference shorts, not random angles.
- EYE-DIVE = MEMORY ONLY (2026-12-05, 2): use it once per video, when the main character is
  thinking back: hold on his face as he remembers, push into his eye, and the past opens out of the
  pupil; at the end of the memory pull back out of his eye to the present. Never use it as a
  generic scene change. All other scene changes: match cuts, whips, objects (a coin, a door, a
  map), smoke, cranes.
- Camera angle changes about every 2 seconds (cut, whip, orbit, crane, dive, push-in, dutch,
  POV, aerial). Camera never inside geometry.
- (2026-12-06) PERSON-TO-PERSON camera: most shot changes must travel from one character to the other
  (follow a look, a pointing hand, a handed/thrown object or a line of dialogue from speaker to listener:
  a continuous pan/dolly/whip that starts on person A and lands on person B, an over-the-shoulder hand-off,
  a rack from A in the foreground to B behind). Avoid shots that just jump to a new angle on the same person.
- (2026-12-06) VARY THE CAMERA STYLE per video: the user noticed the same effects every time (push-in,
  orbit, dutch, aerial crane, eye-dive). Before planning shots, read the camera log at the bottom of this file
  for the last 3 videos and choose a different main set (e.g. long one-take follow, split-diopter two-shot,
  top-down chessboard, mirror/reflection reveal, shadow reveal, foreground-object wipes, speed ramp, handheld
  chase, slow zoom-out reveal, silhouette). Reuse at most 2 moves from the previous video. After publishing,
  append "<date> <slug>: <moves used>" to the camera log.
- (2026-12-06) NO FLICKER: the user saw the screen/background flickering. Never put two surfaces in the same
  plane (floor tiles, wainscots, signs, decals, roads on ground: offset at least 2 cm, polygonOffset on decals);
  keep the sun's shadow camera FIXED per scene (do not move it with the camera every frame; snap it to
  shadow-map texels); camera.near >= 0.05 except in the eye-dive. QA: render 4 consecutive frames at 3
  static-camera moments and diff them; the background must not change.
- NO old-TV / black-screen finish: no grain, vignette, sepia tint, film weave, dust or
  hairlines. Clean, bright picture. (2026-12-04)
- Characters do not always have open mouths; thumbnail faces use closed-mouth expressions
  (smirk, shock with closed lips, side-eye).
- (2026-12-18) BUSY, FULL SETS ("background was not full of things"): no near-empty plates. Every shot needs 3 filled depth layers:
  FOREGROUND props near the lens (sandbags, crates, barrels, carts, wheels, lamps, wire, rubble, flags), MIDGROUND extras (a crowd of 6-12
  people DOING things: carrying, digging, pointing, running, horses/vehicles), BACKGROUND landmarks + life (smoke columns, birds, banners,
  distant buildings, searchlights). At least ~8 distinct objects visible per frame; QA: reject any frame where the background is mostly
  empty sky/wall/ground.
- (2026-12-18) HANDS DOWN BY DEFAULT ("the character's hand is up in every shot, not good"): idle/talking pose = arms down, hip, hold
  (rifle/prop) or chest. Raised/pointing/up arms (raise, upF, up2, wave, point) ONLY on the one beat where the action needs it (a cheer at
  the end, one point at the target), max once per character per video. QA: check every character's arms in the contact sheet.
- (2026-12-18, replaces the old 3-word captions) CAPTIONS = ONE WORD AT A TIME, big (Luckiest ~170 px, cream/yellow, thick dark outline),
  timed to each spoken word, never phrases or paragraphs. A caption must NEVER cover a face or mouth ("subtitles were on the character's
  mouth"): place it in a clear area per shot (default y 74-80% of the height, just above the bottom 25%; if a face/body is there, move it to
  the clearest band) and QA every shot for caption/face overlap.
- BACKGROUNDS (2026-12-05, 3): rich, colourful, MEANINGFUL sets, never dry/empty: every set must
  say where we are (landmark buildings, flags/banners, lanterns, crowds of extras, props of the
  story, distant mountains/city skyline), saturated colour palette per place, a dramatic sky
  (sunset, storm, golden hour), ground detail (tiles, paths, grass tufts, puddles), depth layers
  (foreground prop, midground action, background landmark). No big blank walls or bare floors.

- (2026-12-07, 3) CAMERA RHYTHM: the user said the angles were "satisfied but not best". Every shot change travels
  PERSON TO PERSON (from the speaker to the listener, from the shooter to the target, from a face to the thing it
  reacts to). ALTERNATE the speed of transitions: a FAST move (whip, snap push-in, speed-ramp track) followed by a
  SLOW move (slow lateral dolly, slow creeping push, slow pan, slow crane), never several of the same speed in a row.
  NO circling/orbiting camera at all (no orbit moves, no rotating top-down).

- (2026-12-10) CHARACTER STYLE (user's reference stills): bold caricature historical figures in the style of the user's
  pictures: thick dark ink outlines, long exaggerated heads, big noses, heavy-lidded half-closed eyes, small smug smiles
  with visible teeth or closed lips, flat warm colours with one soft shadow tone, detailed period costume (wigs, hats,
  collars, medals, buttons). Draw ORIGINAL characters in this style for each story (never copy another channel's exact
  characters). Riders on horses MUST show both legs straddling the horse with feet in stirrups.
- (2026-12-10) HORSES/ANIMALS: correct anatomy (long legs with knees and hooves, deep chest, arched neck, proper head
  and ears, tail); compare the silhouette with a real horse photo before rendering; no blob or stretched shapes.
- (2026-12-10) BACKGROUNDS NOT "AI SLOP": hand-painted graphic sets like the user's reference video: simple bold
  shapes, clean flat colour planes with soft gradients (sunset orange/pink sky, deep blue shadow side), crisp ink edges
  on buildings and props, a few purposeful details, atmospheric haze for distance. No noisy over-detailed textures,
  no random clutter, no melted/warped shapes, no generic stock look.
- (2026-12-10) CAMERA (user's reference video, 39 s, ~34 cuts = a new shot every 1.1-1.5 s): low-angle hero shots of
  riders coming at camera; extreme close-up inserts of hands/props (a gun drawn, a gun handed over); the PROP POINTED
  INTO THE LENS in the foreground with the face behind it; tight reaction close-ups that hold 2-3 beats of changing
  expression; wide shots with the character small in a big set; over-the-shoulder two-shots between speaker and
  listener; crowd shots from behind the crowd toward a speaker; a training montage of short wide shots changing time of
  day. Mix these; no orbiting.

## Sound
- (2026-12-10) TRANSITION SOUNDS: the user disliked the whoosh/swish noise on transitions. NO synthetic whoosh on cuts. Leave
  plain cuts silent (the music and room tone carry them); for a whip or big move use a soft real-world sound that belongs to the
  scene (a wave splash, a sail flap, a door, footsteps, a gust of wind) at a low level, never a generic white-noise swoosh.
- (2026-12-07, OVERRIDES the old no-music rule) The user asked for CURIOSITY BACKGROUND MUSIC that hooks the viewer:
  a mysterious ticking/pizzicato bed in the hook, a heartbeat/tick build in the middle, a drop to silence before the
  big reveal, a sting/twinkle on the twist, a playful resolve at the end (synth it with kit/sound.py, see
  audio/music_k.py of the Dec 7 video), sidechain-ducked under the voice (about -25 LUFS before ducking), PLUS real SFX.
- (old, replaced for music) NO background music. Real-world sound effects only (footsteps, doors, crowd, wind,
  engines, gunshot, coins...), as a bed ducked under the voice. Final about -14 LUFS.
- (2026-12-18, OVERRIDES the ZipVoice clone / Kokoro voice rules) ALL VOICES = GOOGLE AI STUDIO (Gemini TTS), because the user finds the
  clone and Kokoro robotic. Use Zapier app "Google AI Studio (Gemini)" (selected_api GoogleMakerSuiteCLIAPI), action generate_audio (model
  gemini TTS default, voiceName per character), one call per line, then stitch with ffmpeg. Narrator voice Fenrir (backup Puck); German officers
  Algenib / Sadachbia; shocked/breathless characters Enceladus. If the Zapier connection is missing or fails, STOP and notify the user before
  falling back to Kokoro.
  HOW (tested 2026-12-18): the action reads the prompt WORD FOR WORD, so never put style instructions in it ("Say joyfully:" was spoken
  aloud); carry the joy with punctuation (!, ..., CAPS) and the voice choice. Free tier = 10 requests/day PER MODEL (gemini-3.8-flash-tts
  and gemini-3.8-flash-lite-tts each; 503 "high demand" happens, retry once), so make ONE request for the whole narrator part (lines joined
  with " ... ") plus one per character line, then split the narrator file on its pauses. Check every take with action audio_understanding
  (model gemini-3.5-flash-lite: exact transcript + tone). The audio URL host zapier-dev-files.s3.amazonaws.com must be on this
  environment's network allowlist to download the files; if the download is refused, notify the user.
- (2026-12-18, OVERRIDES "Narrator voice Fenrir (backup Puck)") NARRATOR = CLEARLY MALE + FULL OF JOY. The user said the trumpet-train voice
  sounded like a girl. Measured: the Fenrir narrator sat at a median pitch of ~185-230 Hz (female range), peaks above 300 Hz.
  * Use a deeper male Google AI Studio voice: try Orus first, then Charon, then Algenib; do not use Fenrir or Puck for the narrator.
    Male characters also get male voices; keep a female voice only for a female character.
  * CHECK before rendering: median pitch (f0) of the narrator must be about 100-150 Hz and the 90th percentile under ~230 Hz. If it is higher,
    try the next voice. Never raise the pitch in editing (no asetrate lift); speed up with atempo only.
  * The joy must stay: lively pitch movement, smiling delivery, "Haha!", "Yep!", "!" and CAPS in the script. Deep but flat/serious = also rejected.
    Generate 2 voices for the first lines, check both with audio_understanding ("male or female? joyful or flat?"), keep the male, most joyful one.
- (2026-12-18) TONE = JOYFUL: the narrator sounds happy and bubbly, laughing his way through the story (audible smile, little laughs), never
  serious or dark; scripts are written with playful asides ("Yep.", "Nope!", "Seriously.").
- Voice = the user's narrator clone (ZipVoice + pipeline3d/voice/prompt5.wav), ALWAYS with
  the fp32 ZipVoice models (text_encoder.onnx/fm_decoder.onnx, the less robotic ones), never
  int8 alone. The user said twice it sounds robotic/like reading (2026-12-04), so:
  - NATURAL SCRIPT: write it the way a friend tells a story out loud, not like an article.
    Contractions (he's, didn't, you'd), casual openers ("Okay, so...", "Here's the thing.",
    "Picture this."), talk to the viewer ("you"), reactions ("Yeah. Really."), no long
    sentences, no written-style clauses, no lists of facts.
  - Before rendering, generate the voice two ways: the clone, and Kokoro am_michael
    (speaker 16, kit voice.py) with the same directed lines; keep whichever sounds more like
    a real person telling a story (rhythm and pitch movement, not monotone); the clone wins
    a tie. Check pitch movement: if a line's pitch range is flat, regenerate it.
- The narration must sound like STORYTELLING, not like reading a paragraph (2026-12-04):
  - write for the ear: very short lines, questions, exclamations, asides ("...and then?"),
    a pause before every reveal;
  - one phrase per generated line; vary speed per line (0.85-0.98 for suspense,
    0.98 + faster atempo for excitement), never one flat atempo for the whole file;
  - vary the gaps: 0.05 s inside a run of action, 0.4-0.7 s before a punchline;
  - lift the key word of each punchline (+2-3 dB, tiny pitch lift with
    asetrate/atempo), drop the volume for asides and whispers;
  - if several takes are possible, generate 2-3 per line (different seeds/speeds) and keep
    the most lively one that Whisper still transcribes correctly;
  - listen to the result as a whole: if it still sounds flat, re-direct before rendering.

## After every video
- Send the user a feedback questionnaire covering: story/topic, hook, title, thumbnail,
  voice/storytelling, characters, camera angles, sets/graphics, captions, sound effects,
  length/pacing, ending. Record answers below and apply them from the next video on.

## Narrator + lip-sync + shot list (2026-12-07)
- The narrator (voice clone) tells the story; whenever a character speaks, that character's face is ON SCREEN and the
  mouth is lip-synced to the line (mouth shape from the line's loudness per frame: closed/open/wide/o), with a separate
  character voice (Kokoro: sheriff am_onyx, wife af_bella, etc.). Keep the kit's hand-inked 3D-cel look the user liked.
- Camera: plan the video as a timestamped SHOT LIST like the user's pasted example (one line per ~2 s beat: shot type +
  move + subject + who speaks), e.g. low-angle frontal push-in hook, rotating top-down, whip-pan up to the next person,
  crane-down establishing, boot-level tracking, OTS fly-through a door crack, pan from listener up to the speaker,
  OTS push-in on the reply, macro insert, Dutch snap push-in, 90-degree profile two-shot with shake, floor-level tracking
  of a sliding object, alternating counted cuts. The Dec 7 story.ts is the worked example.
- (2026-12-07, 3) HOOK + MIDDLE HOOKS that force viewers to keep watching: the first line shows the shocking moment AND
  the first 3 s open a loop that only the ending closes ("But wait till you hear how he says sorry."). Put at least two
  more open loops in the middle ("And what he says next? Saves his life.", "But here's the crazy part...") right before
  the turn and before the twist.
- Hook AND middle must create curiosity: a flash-forward hook + a question ("So how does that even happen?"), and a
  mid-video tease ("Now watch the thief's eyes... Big mistake.") before the turn.

## Feedback log
- 2026-12-03: characters must be the kit's ANIMATIONSFILE characters, full body; no music,
  real SFX; hook first; camera change every ~2 s; no always-open mouths (thumbnail too);
  unique ideas, not copies.
- 2026-12-04 (2): publish slot moved to 7:11 PM Pakistan time daily, make the video 4 h
  before; camera transitions must be motivated, e.g. the push into a person's eye that opens
  the next scene; voice still robotic -> natural spoken script + fp32 / best-sounding voice.
- 2026-12-04: voice sounded like reading a paragraph -> expressive storytelling; remove the
  old-TV/black-screen effect; schedule one video every 24 h on YouTube, TikTok, Instagram.
- 2026-12-05: Jackson cheese-party topic = "bad idea" -> no fluffy food/party trivia; pick hidden,
  low-competition stories with stakes; user asked for a funny Roman-emperor WAR story (made the same
  day: Domitian's fake triumph over the Chatti with bought "prisoners", Tacitus, Agricola 39).
- 2026-12-05 (2): Domitian video "so bad" -> real wars only (battles/invasions/sieges) with a funny
  true twist; eye-dive only as the main character's memory flashback (once, in and back out), not
  for every scene change. Domitian video replaced by a real-war video in the Dec 6 slot.
- 2026-12-05 (3): backgrounds "dry" -> colourful, detailed, meaningful sets (see BACKGROUNDS);
  story -> the deadliest wars (chose: Taiping Rebellion, started by a man who failed an exam 4 times).
- 2026-12-06 (Lazarus dogs video): background/screen flickering (see NO FLICKER); story had no twist (see TWIST);
  camera moves must go from one person to the other (see PERSON-TO-PERSON); camera effects are always the same
  across videos (see VARY THE CAMERA STYLE).

- 2026-12-07 (live request): copy the user's pasted shot-list camera style; 3D like the previous characters; narrator +
  lip-sync when characters speak; curiosity hook + curious middle; curiosity BACKGROUND MUSIC (see Sound).

- 2026-12-07 (3, after the sheriff video): camera angles "satisfied but not best": person-to-person moves, mix fast and
  slow transitions, no circling camera (see CAMERA RHYTHM); videos about 40 s; the middle of the story must also hook and
  the hook must force viewers to keep watching (see HOOK + MIDDLE HOOKS). Asked for a Genghis Khan hidden/untold story
  (made: Jebe shoots Genghis' horse in 1201, confesses, is spared and named "Arrow", later sends white-muzzled horses).

- 2026-12-10 (live, after the Genghis/Jebe video): camera angles OK, but the background still looks like AI slop
  (see BACKGROUNDS NOT "AI SLOP"); the horse shape was weird (see HORSES/ANIMALS); the rider had no legs; use the
  characters in the user's attached pictures (see CHARACTER STYLE) and the camera style of the user's reference video
  (see CAMERA, 2026-12-10). Next topic: an unknown World War 1 story; the user approves the story and script first.

- 2026-12-10 (2, after the Sea Devil video): transition noise "not good" (see TRANSITION SOUNDS); story wish: the unknown enemy
  as an animal killing soldiers, or a miracle (see STORY THEME).
- 2026-12-14 (live): HANDS must always be complete. A pointing/long arm pose was clipped by the body raster box (half hand / half
  telegram) and the old hand looked like thin claws. Fixed in toon.py: BODY_BOX widened to (-600,-1060,1200,1090), new hand() with a
  round palm, 4 chunky round-tipped fingers + thumb, and props are drawn BEFORE the hand so fingers grip them. Clear cache_toon/ after
  any toon.py change. In QA, zoom on every hand in the contact sheet. Sample realistic sets + cinema grade (look still pending the
  user's decision): examples/cinema_look_2026-12-14.
- 2026-12-14 (live, 2): NEW LOOK. Backgrounds = real Unsplash photos (search + download_asset, crop to 9:16, slight blur) with the kit
  characters composited on top (contact shadows, ground matched per photo), then the cinema grade (examples/gevaudan_2026-12-14_unsplash/
  grade_mod.py: natural slightly desaturated colour, soft directional light, shallow depth of field, subtle motion blur, lens softness,
  4% 35mm grain; no oversharpening/neon). This 4% grain REPLACES the old "no grain/old-TV finish" rule (no vignette-heavy TV look though).
  Change the camera angle ~every 2 s. Animals in a story = drawn as a big hand-inked creature (beast.py) when the user asks for a "giant".
  Stories: user wants the best-hooked story with spicy "if this happened today..." lines and a funny twist ending.
  Encode at -b:v 12M so the MP4 stays < 100 MB for GitHub (grain inflates the size). ANIMATIONSFILE = Zapier YouTube connection
  "YouTube" (02dc40c3-...), NOT the default "YouTube #3" (Little Helpers Club): always pass connection_id.
- 2026-12-14 (live, 3): the user rejected small push/pan-only moves on the photo plates ("change it as you did on the previous videos").
  KEEP the earlier camera language on every video: cranes up/down, camera travelling from person to person, whip pans with motion
  smear across cuts, snap/whip-ins, low hero angles, POV/over-the-shoulder, a mix of fast and slow moves, ONE eye-dive memory
  (into the main character's pupil, next scene opens from the iris), no orbit. Photo backgrounds do not change this.
- 2026-12-14 (live, 4) v3 feedback -> STANDING RULES (examples/gevaudan_2026-12-14_v3/shots3.py):
  * A REAL new camera angle every ~2 s = a new SHOT: different framing (wide / medium / close-up / extreme close-up / low angle /
    over-the-shoulder / dutch / reverse) AND a different background photo (or a clearly different part of it) for every shot.
    No sliding/panning photo plates and no characters drifting across the frame; inside a shot the camera only pushes in gently.
  * Characters TALK TO EACH OTHER: give them short dialogue lines in their own Kokoro voices (narrator am_michael 16; e.g. bm_george 26,
    am_onyx 17, am_puck 18, bm_lewis 27, bm_fable 25, am_fenrir 14) with lip-sync from per-speaker envelopes (assemble.py env.json),
    cut shot / reverse-shot between speakers in close-up.
  * WHITE sticker outline (~9 px) around every character and animal (outline() in shots3.py).
  * Animals must be well drawn with real anatomy (beast2.py: deep chest, maned shoulders, jointed legs, paws, long snout, bushy tail).
  * Use 2+ Unsplash photos per location so reverse/other angles change the background.
- 2026-12-14 (live, 4) feedback on the Gevaudan v2 video ("still not good"):
  - REAL VIEW-ANGLE CHANGE every ~2 s: each new shot must look from a genuinely different viewpoint (front / reverse /
    side / high / low / close-up), with a DIFFERENT background photo or crop that matches that viewpoint. Never just pan or
    zoom the same flat photo for consecutive shots; panning one plate does not count as an angle change.
  - Characters must not drift/slide around the frame; they stand (or walk only when the story says so), and the camera
    does the moving between angles.
  - Characters TALK TO EACH OTHER: give them short dialogue lines in their own voices (Kokoro voices per character),
    face to face, lip-synced, shot / reverse-shot, alongside the narrator.
  - WHITE OUTLINE (sticker outline, ~8-10 px) around every character and animal on photo backgrounds.
  - Animals must be well drawn (proper anatomy: deep chest, jointed legs with paws, real wolf head and fur texture);
    check them against a reference before rendering. The Gevaudan beast was judged not good enough.

- 2026-12-15 (live, during the daily run): the Unsplash-photo version of the Mimi/Toutou video was rejected: "the camera angles and other
  things were bad, the background should work as well, it should be like the previous videos' camera angles like the France taxis".
  STANDING RULES from now on (override the 2026-12-14 Unsplash-photo look):
  * Use the PAINTED PARALLAX pipeline (examples/taxis_2026-12-13_parallax + scenes from luckner/tanga/mons) for every video: hand-painted
    layered sets at real depths so the camera moves THROUGH the set with parallax. No flat stock-photo backgrounds, no cinema grade/grain.
  * Camera language = the taxis video: low tracking with speed ramps, prop/newspaper sliding into the lens, straight top-down map with an
    animated route/arrows, slow lateral dollies along a line of people, snap push-ins on faces, crane-downs, pans person-to-person, a
    silhouette shot against a giant moon, POV, sunburst inserts, ONE eye-dive memory (in and back out), slow zoom-out ending. No orbit.
  * Keep from 2026-12-14: a new shot about every 1.5-2 s, characters talk to each other with lip-sync, white sticker outline on
    characters/props in the foreground, complete hands. Worked example: examples/mimi_toutou_2026-12-15_parallax/shots2.py.

- 2026-12-16 (live, during the daily run): the user said the painted backgrounds are "not good" and asked for the REALISTIC look of the
  2026-12-14 cinema-look sample (examples/cinema_look_2026-12-14: the right-hand taxi frame + the office frame): STANDING RULE from now on:
  * Backgrounds = realistic procedural plates (numpy fbm textures, light falloff, haze, soft focus), built as PARALLAX LAYERS so the camera
    language stays (sky z9000 / mountains z6200 / hills or town z3200-3400 / ground z1250, interiors = bg_office plate at z1900).
    Worked example: examples/salonika_2026-12-16_real (plates.py + realism.py: depth-grouped soft focus, contact shadow under characters,
    warm key light, natural desaturated grade, 4% grain).
  * Characters and props stay the channel's cartoon style, crisp, with the white sticker outline, in front of the realistic plate.
  * Objects/props (cars, boats, carts...) must be drawn carefully and look good ("the car should also be good").
  * Make plate boxes big enough for every camera (sky to y -22000, hills/town down to y +3000) and QA the frame edges for bands.

- 2026-12-18 (after the Leaning Virgin of Albert video; channel ~1 month, 17 subscribers, "you have only one chance"): excitement still low
  (see EXCITEMENT); backgrounds not full of things (see BUSY, FULL SETS); English subtitles sat on the characters' mouths and must be ONE word at
  a time (see CAPTIONS); a character's hand was up in every shot (see HANDS DOWN BY DEFAULT); stories need a twist at the start, in the middle
  and at the end, and stories must be researched better (see THREE TWISTS). Applies from the next video.
- 2026-12-18 (2): make the videos JOYFUL, and generate every voice with Google AI Studio (see ALL VOICES = GOOGLE AI STUDIO).

- 2026-12-18 (3, live, after the first trumpet-train video: "why are you not using three.js... the character or background in the frame is not
  complete, make it more engaging"). STANDING RULES, override the parallax/realistic-plate pipeline and the old "low-poly 3D" ban:
  * Build every video as REAL 3D in THREE.JS: examples/trumpet_train_3d_threejs_2026-12-18 (3D caricature characters, ink outlines, toon light,
    real sets and a real 3D camera). Reuse its lib.js and write new sets/props per story.
  * COMPLETE FRAMES: the main character is fully in frame (hat to shoes; captions may cover the legs), vehicles are not chopped off, and no shot is ever
    empty while waiting for something to enter. QA the first, middle and last frame of every shot for cut-off subjects.
  * Every set is filled in depth (foreground fence/props, action, landmarks, sky with clouds/birds/stars).
- 2026-12-18 (4, live): titles too long -> 3-5 words + emoji + hashtag (see TITLES in Format).
- 2026-12-18 (5, live, applies from the next video): narrator sounded like a girl -> clearly male, fully joyful voice (see NARRATOR = CLEARLY MALE).
- 2026-12-19 (live, trumpet-train video: "the angle does not change every 2 sec, it must change person to person, character to character").
  STANDING RULE for every video: NO shot longer than ~45 frames (1.5 s; hard limit 60), so a 41 s video has ~35-42 shots. Each new shot moves to
  ANOTHER character (speaker -> listener -> crowd -> hero...), from a clearly different side/height; never just a push-in on the same person.
  Wide shots are the minority (about 1 in 4). Put a fast whip pan (4th SH value 1/-1 = direction) on about a third of the cuts, not all.
  Worked example: examples/trumpet_train_3d_threejs_2026-12-18/main.js, array SH (41 shots) with helper sf(base,ry,azimuth,dist,t): dist 3.9-4.3
  keeps a character full body in frame. Before rendering, print the longest shot and look at the first + last frame of every shot.
- 2026-12-19 (2, live, navy sea lions v1: "why is the outer so black, the eyes look like a sketch, make it normal, look at a picture first, 3D only"; then
  "make the water more watery, clouds like clouds, the boat and its bow prettier"). STANDING RULES for every video from now on (override the ink-outline /
  toon-light look of 2026-12-18):
  * NO BLACK OUTLINES and no toon/cel shading on characters, props or sets. Smooth real 3D: MeshStandard/MeshPhysical materials, soft shadows, environment
    reflections (text captions keep their dark outline).
  * EYES = normal 3D eyes: round glossy eyeball with a coloured iris, pupil, catchlight and skin-coloured lids. Animals get their REAL eye type (a sea lion
    has big, fully dark, shiny eyes with no white).
  * REFERENCE FIRST: before modelling any animal, vehicle, boat or landmark, search real photos (Unsplash), LOOK at them, then model the shape from them.
  * WATER = realistic: planar reflection, fresnel, moving ripples, turquoise-to-deep colour, sun glints, foam along hulls (water() in world2.js).
  * CLOUDS = fluffy cumulus sprites lit from above (makeCloudTex), never grouped balls. BOATS = lofted curved hulls (hull()) with a raised raked bow,
    varnished wood, teak deck, chrome details; never flat extruded blocks.
  * BACKGROUND LIFE must look good too ("the mountains, the birds above, everything"; "trees and the lighthouse still not good; use a lovely colour theme"):
    rolling smooth hills with soft field colours (coast()), full leafy trees + pines + blossom trees (treeGeos/plant), cottages, a detailed lighthouse
    (lighthouse()), anatomical gulls with bent tapered wings (gull()), cobbles and brick textures, sandy seabed. No lumpy noise hills, no plain cylinders.
  * COLOUR THEME: warm pastel (sky blue to peach horizon, cream clouds with lilac shade, turquoise water, fresh greens, coral red accents).
  * Keep plants/props out of the camera's foreground; check the first and last frame of every shot.
  * Worked example: examples/sea_lions_3d_threejs_2026-12-19 (lib.js, lion.js, world2.js, main.js).
- 2026-12-20 (live; the user sent 8 stills of a 3D history channel: "I want backgrounds like this", and "add effects like time stopped, things frozen in
  the air while the person keeps moving, but only when needed"). Sample made: examples/cinematic_background_2026-12-20 (sample.jpg). STANDING RULES:
  * BACKGROUND LOOK (overrides the warm-pastel / smooth plain surfaces of 2026-12-19): cinematic late-afternoon or blue-hour light. LOW sun with LONG shadows
    across the ground, deep blue sky going to peach with stretched cirrus, haze in the distance, ambient occlusion, slight bloom, warm/cool grade. REAL SURFACE
    TEXTURES with bump + roughness on everything (cracked concrete slabs, brick, planks, rust, canvas). Accurate detailed machines (rivets, plates, cables,
    wires). Foreground, middle and far props in every frame, small life (birds, weeds, pebbles). Vary light per story: golden hour, snowy blue shadows, dusk lamps.
  * Take only the lighting/texture/detail level from references. Sets, vehicles and characters stay our own original designs.
  * TIME-STOP EFFECT: freeze everything in the air (splashes, debris, birds, confetti, smoke, thrown objects) while ONE character keeps walking/talking, the
    camera glides slowly through the frozen scene, sound drops to a low hum, then time snaps back with a hit. Only when the story has a real moment for it
    (a reveal, an impact, a "wait, stop" beat); at most once per video, never as decoration.
- 2026-12-20 (2, live, after the 5 s harbour test: "now generate scenes like this; the voice was too fast, fix it; keep the old rules, change every 2 sec; save
  it"). STANDING RULES:
  * EVERY video = the cinematic look of examples/cinematic_background_2026-12-20 (textured PBR sets, low sun, long shadows, cirrus sky, AO + bloom + grade). The
    look is APPROVED.
  * VOICE SPEED (overrides "atempo 1.25-1.4"): natural storytelling pace. Total speed-up of the Google voice at most ~1.05-1.12, keep its own pauses, 0.15-0.3 s
    between sentences, 0.4-0.6 s before a twist. Target about 2.3-2.6 words per second over the whole video: so write SHORT scripts (95-110 words for ~43 s)
    instead of speeding up the voice.
  * Camera rule unchanged: a really different angle / person at least every 2 s (best 1-1.6 s).
  * Render at 1080x1920 (about 5 s/frame per process, two processes, about 1 hour for 45 s): start the render at least 1 h 45 min before the slot.
- 2026-12-20 (3, live; the user stopped the Emden video: "change the story... why use Unsplash... make an experiment-type video done by some military for the first
  time in the world... voice normal, medium fast... improve the texture and background colours of the last scene... first take approval of the story from me"):
  * STORY THEME now: real MILITARY EXPERIMENTS that were tried for the FIRST TIME in the world (funny, true, with the three twists).
  * When the user is in the chat: propose the story + script and WAIT for approval before any voice or render work.
  * Unsplash stays allowed (the user only asked WHY it is used): look at real photos as shape/colour REFERENCE only; never put a photo in the video.
  * VOICE = medium: not slow, not rushed (about 2.6-2.9 words per second; total speed-up about 1.1-1.18).
  * Textures and background colours must be better than the 2026-12-20 harbour test scene: finer, cleaner surfaces and richer colours.
- 2026-12-20 (user, on the bat bomb v1): "screen is flickering", "background poora ana chahiye, sab cheezein manage karo, itna zoom nahi karna". RULES: (1) frame wide: whole background readable, whole characters or at least waist-up, every sign/board/text fully inside the frame, faces about 30% of the width, never an extreme close-up; (2) camera moves stay small and slow (no strong push-ins, no whip pans); (3) no flicker: no white flash frames, no blinking lights, never two boxes on the same plane (kit.js box() now adds a tiny random size so faces cannot z-fight), render at 1.33x and scale down to 1080; (4) before publishing run examples/bat_bomb_3d_threejs_2026-12-20/flick.py: shots without fast action should stay under about hf 4.
- 2026-12-20 (user, after bat bomb v2; applies from the NEXT video on, overrides any earlier line it conflicts with):
  * TIME STOP: no "freeze effect". The picture keeps its NORMAL colours and light: no cold blue tint, no vignette, no flash, no desaturation (leave gradeU.fz at 0; the blue tint in the 2026-12-20 code is what he disliked). Simply, every moving thing stops where it is, and the CAMERA SWINGS AROUND the frozen scene in one continuous smooth move (about 90-180 degrees) and settles on the next person, then everything moves again. Still at most once per video, only when the story needs it.
  * OBJECT SOUNDS: every visible physical action gets its own real sound on the exact frame: something falls, a box or tin drops and rolls, a door creaks, footsteps, a stamp hits, paper rustles, metal clinks, cloth moves. Before mixing, go through the shot list and write one sound per action; put small falling/dropping gags in the story so there is something to hear. Real foley, no generic whooshes.
  * CAMERA PERSON TO PERSON: the camera must visibly travel from one character to the other (a smooth pan or dolly that starts on person A and lands on person B), not only hard cuts to a new angle. Use it in most scenes with two or more people. Keep the frame wide and the move smooth, so it neither flickers nor zooms in.

- 2026-12-21 (live, user, in Roman Urdu: "every time you take an idea related to the same thing... take an idea like joining a train and an airplane, or putting
  car wheels on a train; once you have done one, change the topic"). STANDING RULES, override every earlier single-theme rule (WW1, animals, military experiments):
  * CHANGE THE TOPIC EVERY DAY: never the same KIND of story as any of the last 5 lines in _published.md (not war after war, not experiment after experiment, not
    train after train). Before choosing, write the category of the last 5 videos and pick a different one.
  * PREFERRED KIND OF IDEA: true, crazy MASH-UPS where people joined two things that do not belong together (train + plane, car + boat, bus + aeroplane, bicycle + rail...),
    explained with a real person, a real problem and three twists. One mash-up, then move to another topic category.
  * Accuracy still comes first: real people, dead people only, two or more sources.

- 2026-12-22 (user: "work on these recommendations", after YouTube Studio's channel report; "lock the audio of the bat bomb video and do it in every video").
  STANDING RULES from the next video on (override any earlier line they conflict with):
  * AUDIO LOCKED = the Bat Bomb video (examples/bat_bomb_3d_threejs_2026-12-20/a/asm.py + a/mix.py). Copy both files and change ONLY the lines/timings:
    - narrator: Google AI Studio voice ORUS (gemini TTS), one request for the whole narration, the same joyful "!"/"..." writing style; never Charon/Fenrir/Puck
      for the narrator again (the 2026-12-21 Charon voice is NOT the standard). Character lines: male voices as before (e.g. Algenib), female only for women.
    - assembly: T=1.08 tempo, pitch factor PD narrator .975 (asetrate+atempo exactly as in asm.py), same trim/squeeze, same gaps (.05-.3 s, .4-.55 s before a twist), TAIL .75.
    - mix: voice -15 LUFS, SFX bed -22.5, light curiosity music (the ost() plucks + ticks of mix.py) -27, sidechain duck d=1-.5*clip(env/.07), final -14 LUFS with
      the same soft limiter. Real object foley on every action stays.
  * TOPIC QUEUE (from YouTube Studio, use one per day in this order unless the user asks otherwise; still verify every fact, 3 twists, dead people only):
    1. Cher Ami, the WW1 pigeon that saved the "Lost Battalion" (Argonne, Oct 1918, ~194 survivors).
    2. The Great Emu War (Western Australia, Nov-Dec 1932, Major Meredith, machine guns vs emus).
    3. The Ghost Army's inflatable tanks (US 23rd Headquarters Special Troops, WW2).
    4. Unsinkable Sam, the cat of three shipwrecks (Bismarck, HMS Cossack, HMS Ark Royal, 1941). Historians doubt it: tell it as "the legend of" and say so in the
       description, or swap it for a fully documented story.
    After the queue, pick stories like these: bizarre military history, animals in war/history, strange "hard to believe it's real" true events, rotating categories.
  * HOOK: the first 2 seconds show the wildest visual/twist of the story (no setup line, no establishing shot), with the caption saying the shocking fact.
  * LOOP ENDING: the last line leads back into the first line (e.g. last line ends "...and that's why" / the first frame is the same moment), so the Short rewatches.
  * FOLLOW PROMPT: the last ~1.5 s add a short, subtle spoken + caption line, e.g. "Follow for more crazy true history!", before the loop line; keep it under 6 words.
  * PACING: no shot over 1.5 s in the middle third, an SFX or visual beat every second, keep 40-45 s.

- 2026-12-22 (2, live, on the first Cher Ami version: "the girl is coming out from inside the table"; the user sent a reference video: "make it like this for the camera angle and
  background; characters stay my old ones, but background, texture and saturation like my reference video"). STANDING RULES from this video on:
  * BACKGROUND LOOK (overrides the plain low-poly trees, bare hills and pale skies): deep complementary colours, cobalt-blue / violet dusk sky with stars + orange-peach horizon, warm practical lights
    (glowing windows, lanterns) against blue shadows, visible surface texture on EVERYTHING (cracked mud, stone, bark, canvas, planks), leaf-card trees, grass tufts, fallen leaves,
    snow mountains and a village on the skyline. Grade: saturation about 1.2 + warm highlights / blue shadows. Two moods per story at least (dusk + sunset, or night + lamplit interior).
  * CAMERA (from the reference): low angle, waist-up to knee-up, wide lens close to the subject (fov 50-58), small Dutch tilt (.03-.07 rad, alternating), a prop near the lens (sandbags, wire, a gun
    barrel pointing INTO the lens, a held-up note), slow continuous push inside every shot, a new angle about every second.
  * Keep the channel's own 3D characters. Take only light, texture, colour and camera language from references, never another channel's characters or sets.
  * NO CLIPPING: nobody may intersect furniture, walls or props. A lady's skirt is .58 wide: keep her at least .7 from a table edge. Check every character near a prop in the contact sheet.
  * ANIMAL FACES: check the hero animal's eyes at full size before the long render (the first pigeon's eyes were buried in its head).
  * FACTS: open at least 2 sources and check EVERY claim before the voice is made (the first script said "lost an eye" and "two pigeons shot down", which the sources do not support). Doubtful
    famous stories get a spoken "or so the legend goes".
  * Worked example: examples/cher_ami_3d_threejs_2026-12-22 (front.js = textured ground, forest(), grass(), mountains(), village(), pigeon(); shots.js = moods SK/FW and all shots).
    Google TTS quota: gemini-3.8-flash-tts and gemini-3.8-flash-lite-tts have separate 10-a-day limits; use the lite model when the first says 429.

- 2026-12-22 (3, user, in Roman Urdu, on the finished Cher Ami video: "the topic was not fun, it was boring at the end; look for something good, experiment-based, hooked stories; the ending was no
  fun"). STANDING RULES from the NEXT video on (newest wins):
  * TOPIC = FUNNY REAL EXPERIMENTS on people or animals with a visible, physical gag (someone gets zapped, jumps, barks, floats...). These come BEFORE the 2026-12-22 YouTube Studio queue; the Emu War,
    inflatable tanks and Unsinkable Sam stay only as backups. The setting, country and kind of experiment must still differ from day to day.
  * ENDING = THE BIGGEST LAUGH. The Cher Ami ending failed because the twist was only INFORMATION (a card saying "male"), told in a quiet lab. The final twist must be something that HAPPENS on screen, to
    a character we know, as payback or a role reversal, with a reaction shot and a real sound. Test before scripting: "is the last 6 s funny with the sound off?" If not, pick another story.
  * ENERGY MUST RISE: no calm explaining scene after 70% of the video. Biggest action at 75-95%, then punchline. The follow line goes OVER the final gag (max 1.5 s), never in a separate calm scene.
  * NEXT TOPICS, facts already checked in the sources:
    1. BEN FRANKLIN'S TURKEY (do on 2026-12-23, the exact anniversary: 23 Dec 1750). He wants to kill a turkey by electricity from two big glass jars in front of guests, says such birds "eat uncommonly
       tender"; the company chats, he gets distracted, holds the chain and takes the whole shock himself: a flash, a crack "as loud as a pistol", he hears nothing, shakes all over, his hand goes white
       like "dead flesh". On Christmas Day he writes that he is ashamed of "so notorious a blunder" and asks that it not be made public (his own letter survives, so everybody knows). Do NOT say what
       happened to that turkey (not recorded). Sources: founders.archives.gov/documents/Franklin/01-04-02-0028, Smithsonian Magazine.
    2. 200 ELECTRIC MONKS (Abbe Nollet, 1746): about 200 Carthusian monks linked by wires, one jar, all jump at once; King Louis XV finds it so funny that he has it repeated on 180 of his own guards.
       Sources differ on numbers and order: say "about 200". Sources: heise.de/-10518680, ethw.org/Nollet_Electrifies_Royal_Guard.
    3. THE CHIMP RAISED AS A SISTER (Winthrop Kellogg, 1931-32): baby chimp Gua raised with his son Donald for 9 months to become human; she beats him on many tests; then the BOY starts copying the
       chimp's noises. Why it stopped is not certain. Keep it light, nothing about Donald's later life. Source: Smithsonian Magazine.

- 2026-12-22 (4, user: "you have to write the script like this"). SCRIPT TEMPLATE for every video from the next one on (overrides the follow prompt, the spoken loop line and older script shapes):
  1. PARADOX HOOK: first sentence = a bold, absurd-sounding claim with a surprising outcome. No greeting, no intro.
  2. PIVOT: second sentence starts with "You see," and introduces the place/person with an extreme problem.
  3. TWO FAILED NORMAL FIXES, past tense, both realistic.
  4. ONE EXTREME FIX, switch to vivid present tense ("goes", "puts", "says"), one shocking visual action, one short sharp line of crowd backlash, then a calm 3-4 word reply.
  5. VISUAL SCOREBOARD: a countable sign on screen that it worked (a counter ticking up from zero).
  6. LATE REVEAL: "You see," again at about 65%, the real human psychology in simple words; then three rapid, specific examples of changed behaviour, the last one a funny visual detail. No moral, no
     call-to-action, no follow line.
  LENGTH asked for: 175-195 words, 40-50 s. That is about 4 words/s; at the locked voice pace (2.6-2.9) it runs 60-70 s. Until the user decides, keep the structure and the locked pace and cut to
  about 125-135 words.
  TRUTH: the user's template allows a fictional town. On a TRUE story keep every fact real and use the template only as structure (a step the sources do not support is dropped, never invented). A made-up
  town is only for psychology videos the user asks for, and those must not carry "true story" titles, hashtags or playlist.

- 2026-12-22 (5, user): only TRUE stories from the niche, told in the SCRIPT TEMPLATE above (no fictional towns). He picked the CHIMP story as the next video (2026-12-23), before Franklin's turkey and the
  monks. Script + checked facts: examples/chimp_daughter_draft/script.md.

- 2026-12-23 (user, in Roman Urdu, before the daily run: "today write a real REVENGE type, like: the king ordered him thrown to the dogs, but the dogs loved him because he used to feed them; crazy
  stories like that"). TOPIC TYPE from today: true, crazy POETIC-JUSTICE / REVENGE stories: someone powerful treats a small person unfairly, and it comes back at him in a way nobody expected. Still true (niche:
  rulers, lords, officials), in the SCRIPT TEMPLATE, ending on a visual gag. A famous ancient tale that cannot be proven must be told as "the Romans swore this really happened".
  * TODAY 2026-12-23: examples/chimp_daughter_draft/script.md. FINAL choice of the user (he rejected the shoemaker for today). He wants a TWIST that makes people watch to the END: open a question in the
    hook, mislead the viewer, answer it only after 70%, and keep one more gag for the very last word.
  * Queue after it: the shoemaker captain (examples/kopenick_captain_draft), Caesar and the pirates (38 days captive, raises his own ransom from 20 to 50 talents, jokes he will come back for them, and does; keep the
    punishment off screen), Androcles and the lion (closest to his dog story; Gellius, Attic Nights 5.14, a legend), Franklin's turkey, the electric monks.

- 2026-12-23 (2, live, user on the chimp video v1, in Roman Urdu: "look how slowly it runs... the voice and video are so slow... add twists like he went outside to play, put a school in the middle...
  characters are half, look at the hands, look at the door: outside at the end there is a wall... they are sitting in the air"; then on the door fix: "the outside background is so weird, make it like the inside you built with code").
  STANDING RULES from now on (override the locked T=1.08 tempo and any line they conflict with):
  * PACE = FAST: narrator total tempo about 1.22 (asm.py T=1.22) and every gap about 0.6x the old ones; target ~45-48 s. Never a slow, calm delivery. Cuts follow the faster voice.
  * PLACE TWISTS: the story must MOVE between several lively locations, not stay in one room: e.g. home -> classroom/school -> outside garden/street/park, with the change of place used as a mini twist in the middle ("so they took the test to school...", "then they went outside to play..."). At least 3 different sets per video, at least one outdoors.
  * NOTHING FLOATS: a sitting character always sits ON something at the correct height (chair seat, high chair, floor/grass with hips on the ground). Check feet/seat contact in every shot of the contact sheet.
  * NO FLAT PICTURES IN OPENINGS: what is seen through a door or window must be a REAL 3D set built in code (cut a hole in the wall, build the outside: ground, fence, trees, sky). Never a painted image plane behind a door/window, and never a wall behind an open door.
  * Whole bodies and clean hands in frame (repeat of the earlier rules: no half characters, check every hand).
  * Worked example: examples/chimp_daughter_3d_threejs_2026-12-23 (home.js: home() with a real door hole + 3D garden outside, school(), garden(); shots2.js: SCH()/GAR() helpers, frame warp WARP so a re-timed voice reuses the shot list).

- 2026-12-23 (3, user: "the train-and-jet video was liked, so make videos twisted like that"). STANDING RULE from the next video on: the MODEL VIDEO is
  2026-12-21 "They Put JETS on a Train" (examples/jet_train_3d_threejs_2026-12-21, script in a/P.json). Copy its recipe every time:
  * HOOK = the absurd picture itself, said in 2-3 punchy shouts ("THIS TRAIN... HAS JET ENGINES! ON THE ROOF! YEP!"), then one line of WHY (the real problem).
  * A CHAIN OF 4-5 TWISTS, one every 6-8 s, each one a surprise that flips the last (boss says "fine, put a plane ON the train" -> only 30 days -> wife the artist says
    put them on the front and she is RIGHT -> record speed while he was already SLOWING DOWN -> jets taken off, normal train again -> jets become a snow blower that
    also blows away the rocks). No calm explaining stretch between twists.
  * A climbing COUNTER at the big moment (100! 150! 183!), and an IRONIC FINAL GAG that happens on screen (the snow blower blasting the track gravel) + "HAHA!".
  * Every line short and shouted with "!", asides "YEP!" / "HAHA!", ~45 s, 35+ shots, many places (yard, wind tunnel, track, station, snow yard), smooth person-to-person pans.
  * Before scripting, write the twist chain as 5 one-line beats and check each against sources; if the story cannot give that many real surprises, pick another story.
  * (That video's narrator was Google Charon on flash-lite, lively, pitch lowered 6%; the current narrator rule is Orus at T=1.22.)

- 2026-12-24 (user: "make the 10 days reels and use the Orus, this is the content plan" + YouTube Studio's 10-day plan). STANDING RULES:
  * TOPIC QUEUE 2026-12-24 to 2027-01-02 = plan_10_days/SCRIPTS.md. Take the row for today's Pakistan date: the script, title, facts and sources are ready there. Do NOT search for another story. If a day was missed, do the
    oldest unfinished row. This queue comes before every older queue (monks, turkey, shoemaker, Caesar, Emu War...), which continue after 2027-01-02.
  * NARRATOR = ORUS, confirmed by the user (not Charon), at the fast 2026-12-23 pace (T=1.22, gaps x0.6). This also overrides the ZipVoice/Kokoro step in the daily task text.
  * The scripts already use the jet-train recipe (absurd hook, chain of twists, counter, ironic last gag). Keep them; only fix a line if a source contradicts it.
  * "Dead people only" is relaxed ONLY for day 5 (Barry Marshall) and day 7 (Gary Foust), because the user chose them: documented facts only, friendly tone, no invented lines in their mouths.

- 2026-12-24 (2, live, user in Roman Urdu: "keep a QA agent too, that checks my earlier mistakes I highlighted, like the character not being complete, sitting in the air; as soon as an image/scene is made the QA checks everything, and
  approves it if it is right"). STANDING RULE, every video:
  * A SEPARATE QA AGENT (Agent tool, general-purpose, not the maker) checks stills of every shot against qa/QA_CHECKLIST.md BEFORE the full render, and the finished video before the upload. Steps, message format and the approval gate are in that file;
    qa/stills.sh makes the sheets. No full render without "APPROVED FOR RENDER", no upload without "APPROVED FOR UPLOAD". Plan about 25 minutes for 2-3 rounds: start the run's modelling right away.
  * Add every new complaint of the user to QA_CHECKLIST.md the same day.
  * What it caught on day 1 (do not repeat): hangar with an open gap between roof and doors (sky visible through the building), arms going through the hatch wall (use DR's rim pose), parachutists without hands, hands inside fuel cans, hands-on-head pose hiding
    the face, wings lowered with no rope, people sliced by the frame edge.

## 2026-12-24 (2) USER FEEDBACK ON THE FLYING TANK v1 ("not interesting") = THE NEW STANDARD FOR EVERY VIDEO, overrides older rules
(engine and example to copy: examples/flying_tank_v2_3d_threejs_2026-12-24)
- FUN SCRIPT: add my own jokes, character dialogue and running gags between the true facts. At least 5-6 short character lines by 3-4 different voices (tank v2: "My TANK!", "Are you... feeling okay?",
  "So now it's a tank... that can't SHOOT?!", "But it can FLY!", "You're too HEAVY! Bye bye!", "Bye bye?! BYE BYE?!", a real scream, "I'm ALIVE!", "Need a ride?"). Imagined lines: say so in the description; never in the mouth of a living person.
- ONE RUNNING GAG through the whole video (tank v2: a small bird stares at the pilot, watches him fall, lands on his head and stays there).
- TWISTS IN THE STORY: the hook promises trouble ("any second now it's going to FALL out of the sky!"), a new turn every 6-8 s, the villain's line comes back as the last joke.
- SOUND FOR EVERY ACTION: whatever is seen is heard. Falling = falling whistle, then a big CRASH with debris; metal = CLANG; glass, wood creak, rope snap, engine, backfire, tracks, horn, cheering, birds, wind. NO whoosh on the transitions (user, 2026-12-10).
  Leave a silent gap in the voice for the big ones. Events are a separate bus at about -19.5 LUFS (ducked only 35%), beds -26, music -28, voice -15 (a/mix5.py).
- CAMERA: a new angle about every 2 s and the camera never stands still: it CIRCLES around a person (60-120 degrees) or TRAVELS from one person to the next inside the shot. This cancels "no orbit" and the 0.8-1.5 s cuts.
- TRANSITIONS: scene to scene with a camera whip + motion smear (5 frames out, 4 frames in; left/right/up/down/zoom, trans3.js), never a bare hard cut.
- NO SCREEN FLICKER. Causes found in v1: 50 cuts in 43 s, flames/smoke/wind sprites with random values per frame, propellers turning > 0.5 rad per frame, tracks moving > half a link per frame, shadow stripes on flipped faces,
  fine ribbed/bumpy textures seen from far away, caption words popping for 3 frames. Rules: 35-37 shots per minute at most, only smooth (sin/phase) sprite motion, propeller 0.42 rad/frame and no see-through disc, track/wheel phase max 0.055 m per frame,
  bump scale faded out when the camera is high (HB in trans3.js), captions stay at least 9 frames and touch each other (asm.py merges short words).
- SCRIPTS for days 2-10 in this style: plan_10_days/SCRIPTS_V2.md (use them instead of the texts in SCRIPTS.md).
- MOTION BLUR: always on (trans3.js); it makes fast camera moves smooth instead of strobing.
- LENGTH: up to about 60 s is OK when it is full of jokes and events (tank v2 = 58.8 s).

## Camera log (moves used per video; vary from the last 3)
- 2026-12-07 lazarus_dogs_seesaw: push-ins, orbits, dutch angles, aerial crane-downs, whip pans, seesaw
  ride-along POV, top-down insert, newspaper spin-in, eye-dive flashback, iris wipes.
- 2026-12-07 sheriff_hogtied_horse_thief_wife: low-angle frontal push-in, rotating top-down, whip-pan floor->doorway,
  eye-dive flashback in/out of the tied sheriff's eye, crane-down over spruces, boot-level side tracking, OTS fly-through
  door crack, high 3/4 ease-out, low pan thief->sheriff, OTS push-in on the wife, macro insert, Dutch snap push-in,
  profile two-shot crash with shake, floor-level tracking of the sliding gun, alternating count cuts, floor POV through
  the open door (gallop away), crane-up ending.
- 2026-12-08 genghis_jebe_horse_apology: hilltop low-angle push-up on the archer + fast whip down, slow lateral dolly person-to-person,
  snap push-in, slow high crane over the armies, fast 3/4-front low tracking of the charge, OTS from the shooter -> follow-the-arrow
  -> ground-level fall with shake, slow dolly along the prisoner line, hero low angle, whip to the line + slow drift, OTS behind the
  listener, creeping suspense push, slow pan listener->speaker, 90-degree profile two-shot, low insert + fast tilt, speed-ramp
  front tracking, slow crane reveal, macro tracking on a muzzle, pan horse->face, crane-up aerial ending. No orbits, no eye-dive.
- VOICE NOTE (2026-12-08): the ZipVoice clone inserted junk words ("win wire", "had") in most lines this time; Kokoro am_michael
  won. Kokoro needs lexicon entries for OOV words (lexicon-us-en.txt, e.g. genghis, makes, khan's, here's): check the OOV log.
- SPRITE NOTE (2026-12-08): pipeline3d Sprite.tsx must notify EVERY instance when a texture loads (the example
  genghis_2026-12-08/Sprite.tsx), or extra copies of the same sprite (crowds) vanish in stills/renders.
- 2026-12-10 sea_devil_fake_wife (NEW 2.5D painted parallax pipeline, examples/luckner_2026-12-10_parallax, ~0.7 s/frame): low-angle hero push,
  slow lateral dolly wide, CU side-eye + whip, whip landing on a coy wave, flash-forward OTS-style megaphone foreground, crane-down harbour,
  macro prop-into-lens (cannon muzzle under sliding lumber), snap push on a speaking face, water-level push on a warship, pan person->person
  in a cabin, slow dolly on a lying figure, snap push reveal, sunburst CU speed ramp, pan host->guest, sombre slow push, pull-out + whip,
  crane-down atoll, zoom-out tiny boat on ocean, dutch-to-level push on the shouter, empty-deck pan reveal, two-shot end push. No orbit, no eye-dive.
- PIPELINE NOTE (2026-12-10): the user disliked the low-poly 3D world (blocky horses, cone mountains). Use the painted parallax pipeline
  (toon.py caricature cast in the reference style + sets/scenes.py flat painted layers + engine.py camera) from now on. Rasterize atomically
  (two workers), keep architecture as sharp polygons (sshape), give each cached layer a depth-specific key, and keep image caches small
  (a worker was OOM-killed at 3.3 GB).
- 2026-12-11 angels_of_mons_fake_miracle (parallax pipeline): low-angle push-up on a glowing angel, CU awe push, pull-back reveal of a
  newspaper page, crane-down battlefield at dusk, low dolly along the German line, fast tracking retreat, office push, page slides into the
  lens, ghost-archer low push, pan archers->Germans with arrows, sunburst speed ramp, church crane-down, pan lady->gent, preacher snap push,
  street pan, poster insert, walk-in tracking, snap push on the confession, low angle on the angry crowd, dutch two-shot, pull-out with a
  faint angel, end push. No whooshes.
- 2026-12-12 battle_of_the_bees_tanga (parallax pipeline, examples/tanga_2026-12-12_parallax): low-angle swarm chase at camera, bee-in-the-lens CU, slow lateral dolly
  shore->sulking general, ONE eye-dive memory (into Aitken's eye on the ship, past opens from the pupil; back out of his eye after the rout), crane-down
  over the fleet, low tracking landing, snap push on the boast, slow crane over a marching column, pan column->Lettow-Vorbeck behind foreground leaves, tilt up
  face->hives, macro hive insert, muzzle-flash snap, slow creeping push as bees pour out, dutch shake shout, speed-ramp rout, slow push on a stung face,
  newspaper slide-in over a reader, sunburst speed ramp, pan askari->Lettow swatting, fast beach tracking, crane-up reveal of the captured loot + end push. No orbit, no whooshes.
- 2026-12-13 taxis_of_the_marne_meter (parallax pipeline, examples/taxis_2026-12-13_parallax): low tracking speed-ramp convoy, CU through the cab window with streaming lamps, meter prop-into-lens insert, straight top-down war map with creeping arrows, slow lateral dolly on marching Germans, snap push on a pointing officer, slow pan window->Gallieni, snap push, OTS on the order, crane-down over the cab rank, comic squeeze side shot, pan poilu->driver, whip to the 2nd driver, side-by-side race tracking, meter-in-foreground push, SILHOUETTE convoy across a giant moon, POV over the bonnet following a tail light (zoom push), pan poilus->German, newspaper slide-in over a sunburst, ONE eye-dive memory (into the old driver's eye at dawn, the meter spinning to 70,012 opens from the pupil, back out), pan driver->Gallieni with the bill, slow zoom-out payout reveal. No orbit, no whooshes.
- 2026-12-15 mimi_toutou_navy_boats (painted parallax, shots2.py): low tracking speed-ramp beside the boat, snap push on a laughing German,
  pan from the hull name up to a face, crane-down over the lake port, slow lateral dolly along the German crew, whip into London + low hero,
  tilt face->skirt, pan to a shocked sailor, shaking torpedo flash, slow dolly two-shot at the HOTEL, newspaper slide-in, top-down Africa map
  with the route drawing + stamps, SILHOUETTE crew dragging the boat past a giant moon, ONE eye-dive memory (jungle -> Admiralty -> back out),
  OTS + reverse snap push dialogue, slow pan boat->enemy steamer, OTS gun flashes, sunburst name inserts with a whip, crane-up hero ending,
  seagull landing on the deadpan prisoner.

- 2026-12-16 gardeners_of_salonika (realistic plates + parallax): low tracking speed-ramp along diggers, snap push on Clemenceau, dutch flash-forward
  push on Ludendorff, crane-down over Salonika bay, slow lateral dolly along the landing army, low shovel-into-lens, slow pan along trenches, tilt up
  to a gardener with a cabbage, newspaper slide-in, slow pan along the Bulgarian line, mosquito slide-in over a sunburst (whip), dolly along the
  hospital queue, 1-vs-20 stamp, OTS dialogue, ONE eye-dive memory (dawn trench -> laughing Paris office -> back out), top-down map with arrows,
  low charge tracking, shaking explosions, snap push surrender, telegram slide-in, dutch shake NEIN, pan Ludendorff->Kaiser, slow zoom-out ending.
- 2026-12-17 leaning_virgin_of_albert (realistic plates + parallax, examples/albert_2026-12-17_real): crane UP a tower from marching soldiers to the
  sideways statue, slow creeping push on the statue in smoke, creeping push on the old Tommy looking up, ONE eye-dive memory (1918 -> 1915 opens
  from the pupil as a crane-down from the upright statue -> back out after the moon shot), shell flash + shake on the dome, slow push as the statue
  tips over, tilt from the engineer up the chain to the statue, OTS snap push on the Aussie, whip Aussie->Tommy, slow lateral dolly along the
  Germans, stamp over a red sunburst, SILHOUETTE of the sideways statue against a giant moon, low speed-ramp tracking of the German charge, gun
  flash beside the pointing officer, dome hit with shake, slow-motion fall following the statue down, dutch snap push on the officer, newspaper
  slide-in above cheering soldiers, slow zoom-out to the empty tower top. No orbit, no whooshes. NOTE: newspaper/telegram fg layers: dx must be
  about cam.x + 640 (layer x0 -760, s 0.15), or the paper ends up off-screen; encode at -b:v 12M (crf 18 gave 666 MB).
- 2026-12-18 trumpet_train_doppler (realistic plates + parallax, examples/trumpet_train_2026-12-18): low speed-ramp tracking beside the wheels, snap push on the trumpeters, platform POV whoosh-past, footplate medium on the shouting scientist, crane-down to the platform, Doppler ring graphic over a sunburst (rings bunch up ahead), slow dolly along the waiting listeners, hailstorm crane + shaking close-ups, whip into June, hero close-up of the charging engine, listener double-take with the train streaking behind, ring graphic on the real train, confetti cheer, creep at dusk, tilt up to a starry sky, snap push head-shake, radar-gun medium, speeding car + stamp. No eye-dive this time.
- 2026-12-18 trumpet_train_doppler_3d (three.js): 3/4 front of the charging train -> dolly back along it to the band, side tracking of the band, OTS behind the platform
  crowd, snap push on the footplate, crane-down along the platform, high 3/4 with 3D sound rings, push on the listeners, winter crane-down, shaking snow push,
  snap push on the frozen trumpeter, whip pan into June, low trackside charge, reverse angle behind the listener with the train passing, side-on ring shot,
  rear 3/4 ring shot, low confetti push, dusk creep, night tilt up to the stars, head-shake push, roadside cop push, road pan following the car to the stop.
- 2026-12-19 trumpet_train_doppler_3d_v3 (three.js, 41 shots): character singles hopping scientist -> band -> crowd -> scientist -> band -> whispering couple ->
  reverse on the scientist, whip pans between people, low side singles on a trumpeter, front/reverse on the shouting listener, OTS of the cop, car-mounted shot, wide stop.
- 2026-12-19 navy_sea_lions (three.js, 49 shots, examples/sea_lions_3d_threejs_2026-12-19): low water-level shot of leaping sea lions, side tracking, deck line-up, low angle on the U-boat captain, single -> over-the-sea-lions reverse, ONE eye-dive memory
  (into the admiral's pupil -> rowboat + periscope -> back out of his eye), hammer raise from below + crash shake, walk-in, side-eye three-shot, underwater sound rings and chase, pool wide -> water-level double-take, READY/SET/GO cutting person to person,
  underwater charge at camera, dusk waiting gag, chalkboard reveal, from behind the audience -> reverse on the audience, poster push, zoom-out ending.
- 2026-12-20 Bat Bomb (examples/bat_bomb_3d_threejs_2026-12-20): 38 shots in 43.4 s, every shot under 1.7 s; low cart push-in, side tracking with the trolley, top-down hatch opening, hero bat close-up, whip pans at 7 cuts only, stamp macro with shake, low cave angle, sky falling shots, over-the-shoulder, ONE time stop (frames 822-892) with the dentist walking through frozen bats (user disliked its blue freeze look: see the 2026-12-20 rules), explosion wide, car blow-up with pull-back, ending group shot with slow rise. Sets are rebuilt per story but kit.js materials, the sky and the fire sprites can be reused.
- 2026-12-21 jet_engines_on_a_train (three.js, examples/jet_train_3d_threejs_2026-12-21): 35 shots in 45.5 s; 3/4 front tracking of the train, side-high roof tracking, bomber banking over the
  camera, conductor with an airliner passing over, desk toy smash, about 12 smooth person-to-person pans (boss->Don, Don->jets, Don->Ruth, Don->boss in the cab, reader->boy, Don->tarp...), driver's cab
  looking back, speedometer insert, ONE time stop with normal colours (hats frozen in the air, camera swings ~90 degrees from behind the crowd to the train's nose), crane lift, snow blast, rock-on-the-head ending.
  No whip pans, no eye-dive, no flashes.
- 2026-12-22 cher_ami_pigeon (three.js, examples/cher_ami_3d_threejs_2026-12-22): 47 shots in 46.9 s; bird flying at the lens with flak, side tumble, table-level two-shot, sandbags in the lens, crane-down through
  barbed wire, low angle up at the ridge, shell bursts with shake, cannon barrel into the lens, over-the-hands note, note insert, basket push-in, rifle profile, aerial glide, 4 person-to-person pans, low museum
  push-ins, result-card slam. Alternating small Dutch tilts, no orbit, no whip pans, no eye-dive, no time stop.
- 2026-12-23 chimp_raised_as_daughter (three.js, examples/chimp_daughter_3d_threejs_2026-12-23): 41 shots in 55 s, one 1931 house set; low front single on Gua in the high chair, person-to-person pans (Kellogg->Gua, Gua->Donald, Luella->Kellogg, the silent 'who barked?' pan), snap reaction close-ups, top-down notebook insert, floor-level shoe tilt-up, night nursery push, blackboard scoreboard with ticks, floor-level crawl tracking, clipboard-drop gag + smug wave ending. No whip pans, no eye-dive, no time stop.
- 2026-12-24 flying_tank_a40 (three.js, examples/flying_tank_3d_threejs_2026-12-24): 50 shots in 43 s, 3 sets (countryside/sky, airfield, design office); 3/4 front and rear fly-alongs, low under the bomber, parachute drop, fast person-to-person cuts, props thrown at the lens (gun, ammo, headlights), high wide of the tow, dial insert, rope snap with shake, track close-up, touchdown shake, propeller falls off as the last gag. No whip pans, no eye-dive, no time stop.
- 2026-12-24 flying_tank_a40 v2 (examples/flying_tank_v2_3d_threejs_2026-12-24): 36 shots in 58.8 s, every one a moving camera: face -> big reveal pull-back, orbit with the staring bird, pilot -> parachutists, crash behind a proud general, wreck circle, flight from the tank to the lost crew,
  office half circles, throw-away props from thrower to ground, crane over the bomber, engine -> pilot, half circle around Sergei after the snap, fall seen from above, bounce landing, tank -> farm girl, propeller drop, pilot -> tank -> both. Whip/zoom smear at every cut.
- 2026-12-25 MOTION BLUR BUG (looked like flicker in fast pans): the blur shader limited a pixel's own speed to 110 px but not its neighbour's, so every sample was rejected and the FASTEST frames came out sharp (strobing). Fixed in main_jet.js (limit 380 px for both, up to 44 samples). Check: qa/flicker.py; in frames of a fast pan the picture must be smeared, never sharp. Also: rb/bundle.js must be a fresh copy of bundle.js (compare with diff before a render).
- 2026-12-25 LENGTH + COMMENTS (the user forwarded YouTube Studio's advice on Cqp7KQkcPJQ, "Recommendation ko follow kro"): 59 s got 67% stayed-to-watch but only 57.5% average viewed (people leave at about 33 s, before the punchline), 0 comments. So from Day 3 on: FINAL LENGTH MAX 40 s (the user, 2026-12-25: "Videos k chota rkho max 40 sec"; hard limit, 1200 frames), a short setup/middle, the climax early; the LAST line is a short yes/no question to the viewer (spoken by the narrator and as a caption that covers no face), and every delivery includes a pinned comment with the same question. Tool: common/cuts.py (drops whole shots by index, joins picture, captions and sound), common/muxc.sh.
- 2026-12-25 SIGNS THAT SWITCH TEXT smeared for one frame (object visible in only one of the motion-blur half steps got a false speed). Fixed in trans3.js: fixV().
- 2026-12-26 ants_microphone (examples/ants_microphone_3d_threejs_2026-12-26, whole video in one afternoon). FEEDBACK on the pig trial: "not fun, look for a new interesting idea, a weird experiment like 'They put...', but not a train or a tank", then "make it today, 'what if you' or a unique idea that is not on YouTube yet". HOW IT WAS CHECKED: youtube_find_video with 3+ different queries per idea. Beavers with parachutes, chicken glasses, upside-down goggles, 200 electric monks, Darwin's worms on a piano, Galton's spy horses and drunk ants were ALL already there; ants + Bell's microphone was not found. Do this check BEFORE recording voices, and never tell the user "not on YouTube" after one query.
  Reusable: ants.js = makeAnt() (six legs with boots, up:1 stands, hat, shade), hallN() inside the nest, outN() looking out through the glass with a man 9 times bigger (BIG), nestBox(), micro(), violin(), candle(), disco(). Party lights must FADE between colours (a hard switch every 10 frames looked like flicker). Sunglasses: no blinking (lids poke through).
- 2026-12-27 lion_silver_teeth (examples/lion_dentist_3d_threejs_2026-12-27). FEEDBACK on the ants video: "story not fun; an interesting experiment-type story, medical, with a fish or a lion", then on the first script "make more funny". The user approved the script before production. QA found on round 1: a planned gag shot that never played, a person cut off, a floating drill, a detached tongue: check every planned shot in the final contact sheet.
- 2026-12-28 cow_town (examples/cow_town_full_3d_threejs_2026-12-28), first 'In this town' fiction. FEEDBACK: "not too many closeups, giant things do not look giant; the opening shot should come from the air and stop on the cow so that it looks large". So for giants: low wide angles, whole body in frame, tiny trees/houses/roads at the feet, people small in front, camera falls from ~500 m and stops. Check ideas on YouTube first (rubber duck city, lie = float, shadow, 10 s rewind were all taken).
- 2026-12-28 the_edge (examples/the_edge_3d_threejs_2026-12-28). FEEDBACK on cow_town: "homes much smaller and far more of them; no fur; giant footsteps with realistic sound, people thrown up; the people do not know what they live on, one goes out and sees the truth; a false saying on both sides; darker, scarier, one man vanished and sent a message that the books lie". Tools: micro() = 3,400 tiny houses + 5,000 people on the cow, NITE() night light, FOGB() fog banks (sprites near the camera now fade in trans3.js), STEP/HOP/QK giant steps, a/mix.py gstep, gmove, rattle, scream, drone, strings, heart, sting2. Never let a light flicker quickly over the whole picture.
- 2026-12-28 the_edge_long (examples/the_edge_long_3d_threejs_2026-12-28). FEEDBACK: "show how they live, what they do, how day and night work, weird things, people run when they hear sounds; the bell rings, all jump and go home, the brother goes out at night; up to 1 minute is OK, narration fast". Pattern that works: 5-6 strange rules of daily life early, each one explained by the reveal at the end.
- 2026-12-29 rolling_pin_ship (examples/rolling_pin_3d_threejs_2026-12-29). The user sent 6 techniques (detailed geometry, PBR textures, planar reflections, emissive bloom, volumetric fog, colour grading + rain) and wants them in every new video, inside a funny true "They put..." story like the tank with wings (not a bare tech demo, and this time a vehicle or boat, not an animal). TOOLS: roll.js = SKYS presets (nite, gold, day, dawn, dusk, storm, ice) with LK(), lake() mirror water / ice / wet road, rship(), duck(), crowd(), town(), pier(), cabin(), engine(), under(), rain2(), snowfall(); rain.js = fog and grade passes. LEARNED: whole giant ship in a portrait frame = show it almost end-on (ry about -1.1) from 28-37 units; sc.fog.far must be set in every scene (near > far = white picture); lanterns must not stand in front of faces; lightning = slow swell (max 0.42, 9 frames up), never a jump; captions must not cover sign boards; SSF 1.1 gives about 20 frames a minute with 2 processes.
- 2026-12-30 STANDING RULE (the user approved the dog car preview, "is rule ko ok krlo"): the 6 techniques (detailed geometry, PBR textures, planar reflections, bloom, volumetric fog, colour grading; rain only when the story needs it) go on the BACKGROUND, sets and vehicles ONLY. CHARACTERS KEEP THEIR OWN CLEAN COLOURS: no grading, no fog, no coloured light on them. Tool: chInit() / chPre() in helpers.tpl (characters are drawn again in neutral white light and laid over the finished picture). CAMERA: a clearly new angle about every 2 seconds (no shot much longer than 60 frames; side, front, low, high, behind, top-down, wide in turn). Show ONE visual first when the look is new.
- 2026-12-30 dogs_in_the_wheels (examples/dogs_in_the_wheels_3d_threejs_2026-12-30), 35 shots in 39.7 s. Tools: paris.js (street, cyno() car, atelier(), fair(), makeCat()), makeDog({v2:1}) = floppy ears + patches (the old pointed ears and stripes read as a CAT), PAR(f,z,'dusk'|'gold'|'nite'), ATL, FAI, CYN, SEATD, MEN. QA catches: raised characters need something solid under them; a gag shot needs 15+ frames; heads must not hide behind the wheel rim; keep running noise low under spoken lines.
- 2026-12-30 USER (standing): "no elephant-like sound effect": NEVER use honk(), toot(), fanfare(), horn() or the tuba bass in ost() (use bells, plucks, clicks, claps). "Next videos: keep making and storing them; strange ideas; not all on one single thing or one scene, each one different; if voices are not available, go on without waiting." So: every video another subject, another place, several different sets; prepare the scenes while the voice quota is empty; store finished videos in animationsfile/videos/<date>/ with thumbnail and text, and note them in _published.md as READY.

## 31 Dec 2026, learned while making bat hotel, spider socks, ocean airports
- Only 2 renders at once (8 GB memory, 2 cores); do test stills before the full render, not beside it. Use common/loop.sh (40 tries), not 6.
- Shots shorter than ~40 frames get a shorter whip (trans3.js).
- Put things into real hands with INH() (G.hands in lib.js), never at a guessed point.
- Characters in water: set LKM to the water height, else the clean character pass shows the part under the water.
- A camera under y=0.25 needs CU(), because C() lifts it.
- Ladies have no legs: do not use sit:1 for them (it turns an arm).
- Unused texture inits cost memory: only init the modules a video needs.
- Checked and taken by many videos: beavers with parachutes, goldfish car, camel corps, goat gland doctor, gyro monorail, hippo bill, pneumatic subway, ferret in the atom smasher, pigeons and the Big Bang, giant cheese, tortoises round the Moon.

## 31 Dec 2026, CHANNEL AUDIT RULES (the user: the channel's work must follow everything in the audit; full doc https://claude.ai/artifact/NBfKtJFDKtoKVKbn9KE2Lb)
Newest rules: they win over older ones for topic, hook, title, captions and length.
- TOPIC: a machine or animal doing a job it shouldn't, a crazy real invention, animal soldiers (about 1,190 median views; people/politics about 810). No horror, no fiction, no abstract politics.
- One human to root for, who is humiliated or wins (likes and comments come from that).
- FIRST SECOND: frame one = the weirdest picture of the story; line one names that picture in UNDER 8 plain words. Year, name and place come later.
- Mini-payoff by second 8-12 (first test works or fails). A reaction shot of the person about every 10 s. Main reveal at about 65%, not in the last 5-10 s. The last line flows back into the first line (loop).
- LENGTH 35-40 s (audit says 35-45, the user's own maximum is 40).
- TITLE 3-5 words: who + did the absurd thing + to which object + one emoji + #shorts. A 10-year-old sees it in one second. No "...", no unknown names, never hide the object.
- THUMBNAIL: the object + one surprised face, at most 3 words, same scene as frame one.
- DESCRIPTION starts with the search words, 1-2 sentences, then always #shorts #history #funnyhistory #truestory + one topic tag. 5-8 tags.
- PINNED COMMENT: one easy either-or question.
- CAPTIONS: top third or above the chest line, never over faces or mouths (drawCap in main_jet.js used 77% of the height until now: MOVE IT for the next video and frame the shots for it).
- VOICE: lively in the first 3 seconds, no flat start.
- ONE LOOK: stay with the 3D look, do not change the style again.
- PLAYLIST per series: They Put X on Y (machines), Animal Soldiers, Kings and Rulers Did What.
- Checked topics: Project Habakkuk ice ship (hot now), Avrocar flying saucer 1959, Bob Semple tank 1941, Tsar Tank 1915. Skip Panjandrum and Lizzie the elephant; Project Pigeon only with a new twist.
- (31 Dec, ice warship) Before a full render: check that both render logs show frames (a range is written `0-527`, never `0-527/2`). Hand props: put them where both palms touch, never on the head. A thing that stands (bill, sign) needs legs. Thumbnail: hero + the object of frame one together (own still with a big hero on the ship works).
- (1 Jan, spy cat) Put text that rises (PURRR) above the heads, never across faces. Nobody stands inside a table or behind an open door: check agent position against every prop. Meows come from a TTS voice recording, not from a synth tone (synth sounds like a horn). A static set with 3 different places needs at least 8 clearly different camera sides.
