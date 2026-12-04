# ANIMATIONSFILE — standing rules and feedback log

Every daily run reads this file first and follows every rule. When the user answers a
feedback questionnaire, add the new rules here (newest at the bottom of the log) and push.

## Format
- ONE video per day. It goes public 24 hours after the previous video, at the same
  New York time (base slot 7:47 PM America/New_York), on YouTube, TikTok and Instagram.
- 40-60 s, vertical 1440x2560 render, 30 fps. Upload private + publish_at, never public.
- Vertical 1080x1920 thumbnail on every YouTube upload (run "Update Video Thumbnail"
  after the upload until the result shows shortsAspectRatio).

## Story
- A unique, funny, little-known TRUE story (dead people only). Never a topic, person or event
  already in `animationsfile/_published.md`. Never copy a competitor's story. No gross-out.
- Fits the niche: lords, rulers, judges, officials, odd laws/lawsuits/blunders, funny history
  experiments; US and UK stories do best. Verify every fact.
- Hook in the first 2 seconds: open on the funniest/most shocking moment, then rewind.

## Picture
- The channel's own ANIMATIONSFILE kit characters (cel_kit: gen.make / char_layers sprites),
  FULL BODY in frame, inside a 3D cel-shaded Remotion world (pipeline3d/).
- Camera angle changes about every 2 seconds (cut, whip, orbit, crane, dive, push-in, dutch,
  POV, aerial). Camera never inside geometry.
- NO old-TV / black-screen finish: no grain, vignette, sepia tint, film weave, dust or
  hairlines. Clean, bright picture. (2026-12-04)
- Characters do not always have open mouths; thumbnail faces use closed-mouth expressions
  (smirk, shock with closed lips, side-eye).
- Captions on (Luckiest, cream with yellow active word), above the bottom 25%.

## Sound
- NO background music. Real-world sound effects only (footsteps, doors, crowd, wind,
  engines, gunshot, coins...), as a bed ducked under the voice. Final about -14 LUFS.
- Voice = the user's narrator clone (ZipVoice + pipeline3d/voice/prompt5.wav).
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

## Feedback log
- 2026-12-03: characters must be the kit's ANIMATIONSFILE characters, full body; no music,
  real SFX; hook first; camera change every ~2 s; no always-open mouths (thumbnail too);
  unique ideas, not copies.
- 2026-12-04: voice sounded like reading a paragraph -> expressive storytelling; remove the
  old-TV/black-screen effect; schedule one video every 24 h on YouTube, TikTok, Instagram.
