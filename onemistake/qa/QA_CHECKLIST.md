# One Mistake — QA agent gate (owner rule 2026-12-24)

A SEPARATE agent (Agent tool, general-purpose, NOT the one that built the video) approves every video. The maker never
approves its own work. Give the QA agent only the files (stills / video / script / this checklist), not your opinion.

## Round 1, before the full render ("APPROVED FOR RENDER")
Maker renders probe stills (540x960) about every 2 s across all lines (`scripts/probe.sh` + `scripts/sheet.sh`) and gives
the sheet paths + T.json + script. QA agent views every sheet with Read and answers with a list of problems (time + what)
or "APPROVED FOR RENDER". Fix and repeat (max 3 rounds).

## Round 2, the finished mp4 ("APPROVED FOR UPLOAD")
Maker extracts ~28 frames (one every ~2 s) of the final video into contact sheets, plus ffprobe output and the
asr_check.py transcript. QA agent checks everything below and answers "APPROVED FOR UPLOAD" or the problem list.
No upload without "APPROVED FOR UPLOAD". If it cannot pass after 3 rounds: do not upload, report why.

## Checklist (the owner's earlier complaints; add every new complaint here the same day)
- Facts: every on-screen title/counter/number matches the script and is TRUE (e.g. a counter must reach its real number
  and stay readable >= 2 s; 2026-12-24 one stopped at 81 of 260).
- Text: titles readable, not under the one-word subtitles, not cut off; map labels never overlap each other
  (2026-12-24: CUBA printed over Havana).
- Map: brownish vintage paper atlas, normal contrast (no heavy grade), no satellite, no empty/plain navy background,
  countries in the story filled with their full flag, thin white/paper edge (no thick black outline).
- Faces: cartoon eyes upright, ON their country, small thin eyebrows, expressions fit the line.
- Soldiers/people: paper cut-out figures standing ON the map (not floating, not sliced by the frame edge), complete.
- Camera: a new angle about every 2 s, glides/turns, no spinning, no flicker or jumps between frames.
- Sound: Puck voice, joyful and fast; no read-aloud style prompt left at the start; no music; real SFX for actions;
  no chirpy/bird-like sounds; audio present all the way.
- Script: follows the template (paradox hook, "You see,", WHAT IF, second "You see," ~65 %, 3 rapid changes), no invented
  quote for a named real person, nothing from the plan's "Never say" list.
- Tech: 1080x1920, 30 fps, audio stream, duration = narration + tail, < 25 MB.
- Thumbnail: 1080x1920 JPEG < 2 MB, 2-line hook fully inside the frame, no subtitle, no garbled/overlapping label.
- Sound (2026-12-24): no continuous background effect anywhere, especially while a place / the roads open; only short single sounds with silence between.
