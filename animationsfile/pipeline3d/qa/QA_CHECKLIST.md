# QA AGENT CHECKLIST (user, 2026-12-24: "keep a QA agent that checks my earlier complaints; when an image/scene is made it checks everything, and approves only if it is right")

The QA agent is a SEPARATE agent (Agent tool, general-purpose). It did not make the video. It looks at every picture and decides APPROVE or REJECT per shot. Nothing is rendered in full, and nothing is uploaded, before every shot is APPROVED.

## What it must check in EVERY shot (all taken from the user's own complaints)
A. BODIES
 1. No half characters: nobody cut by the frame edge so that the face or most of the body is missing (a deliberate person at the edge or a crop below the knees is OK; a face cut in two is not).
 2. The main character's face is visible (not hidden behind a prop, wing, bird, caption, dial, another person).
 3. Hands complete: fingers and thumb there, no hand cut off or sunk into something, no hand raised in shot after shot.
 4. Nobody bald/half-haired by mistake, eyes normal, mouth closed when not speaking.
B. CONTACT
 5. NOTHING FLOATS: sitting = on a seat or on the ground with the hips touching; standing = feet on the ground; objects rest on tables/ground with a shadow. (Flying, falling, jumping and parachuting things are allowed when the story says so.)
 6. No clipping: nobody comes out of a table, wall, vehicle or another person.
C. SETS
 7. Doors/windows/openings show a real 3D outside, never a wall or a flat picture behind them.
 8. The background is full and makes sense: no empty wall, no half wall, no big empty plane, no weird colours, blobs or stretched/melted textures, no edge of the world.
 9. Vehicles, animals, water, clouds and trees look like the real thing.
D. FRAME
 10. Not too zoomed in: the action is readable at once, signs/boards fully inside the frame, the subject is not a tiny dot either.
 11. The caption (one word) does not cover a face or a mouth and is readable.
 12. The picture shows what the narrator is saying at that moment.
 13. No flicker/flash, no blue freeze tint, no black outlines, no blown-out white areas.
E. FLOW (whole video)
 14. (changed 2026-12-24) A clearly new angle about every 2 s, the camera always moving (circles around a person or travels from person to person), whip/zoom smear between scenes, at least 3 places with one outdoors, a twist every 6-8 s, the ending gag is visible and funny with the sound off.
 15. Fast: voice gaps short, nothing drags.
F. TRUTH: names, numbers and places match the script's fact list.

## How a run uses it
1. Build all shots, then render stills of the FIRST, MIDDLE and LAST frame of every shot (360 px wide) with qa/stills.sh and make sheets (4 shots per sheet, frame numbers printed).
2. Start the QA agent with: this file, the sheet paths, the shot list with the narration line of each shot. Do not tell it what you think is fine.
3. It answers per shot: APPROVE, or REJECT + frame + what is wrong + how to fix. BLOCKER (must fix) or MINOR.
4. Fix every BLOCKER (and cheap MINORs), render only those shots again, send them back to the SAME agent (SendMessage) until all are APPROVED. Maximum 4 rounds; if something still fails, change the shot to a simpler one.
5. Full render only after the approval. Afterwards the agent checks a contact sheet of the finished video (every 15th frame) once more; upload only after its final "APPROVED FOR UPLOAD".
6. Put the QA result (rounds, what was fixed) in the report to the user. Every new complaint of the user is added to this list the same day.

## Added from QA experience (2026-12-24)
- MOTION: open 6 consecutive frames of every shot with wheels, tracks, propellers or walking: they must turn the right way (vehicle going right = wheels clockwise) and not so fast that they seem to stand still (max about 0.1 m of roll per frame).
- THUMBNAIL is checked like a shot, and must be rendered again after every pose or set change.
- Bystanders are fully in frame from the first frame of the shot; ropes never cross a face.
- Sound: true peak of the final mp4 at most -1 dBTP.

## Added from the user's v1 feedback (2026-12-24)
- CAMERA MOVES ARE WANTED: a person who is partly in frame in the MIDDLE of a travelling shot is fine; the subject must be complete in the first and last frame of the shot, and a speaking face stays visible.
- FLICKER TEST on the rendered frames: qa/flicker.py (compares every frame with the mean of its neighbours); open the worst 10 frames outside the transitions and explain or fix each one.
- FACING: stripes or a wrong dark colour on a big smooth body = its faces are flipped (reverse the index order).
- Held things stay attached (gun, rope, broom) until the frame they are thrown; ropes go past the body, not through it.
- SOUND LIST: every visible action has its own sound at the right frame (list them with frame numbers and check the levels in the final mix).
- FUN TEST: at least one laugh every 6-8 s, a running gag, and an ending joke that calls back to an earlier line.
