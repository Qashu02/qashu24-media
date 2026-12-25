# One Mistake: remaining plan videos (owner 2026-12-24: "work on the rest of the 10, do not stop; after each 5-hour limit start again")
Look: dive into the map (engine/om3d.runzoom + engine/omkit.py), short ~38 s scripts in projects/<slug>/audio/segments.json, one long Puck take
per video (audio/take.txt; style prompt from README) -> om_split -> build_narration -> om_align -> om_clock -> stills.sh -> om_build.sh -> QA agent.
Work through a short symlink in /home/claude (e.g. ln -s .../d03_pearl d03). Voice quota used up: build the scene with om_clock.py --dummy, retry the voice later.
Never upload or schedule without the owner's yes. The daily 11:23 run may use a FINISHED one for its day (order of dates in plan_10_days/SCRIPTS.md).

| slug | title | voice | scene | render | QA agent |
|---|---|---|---|---|---|
| d01_sarajevo | One Wrong Turn | done | done, new look (day01_sarajevo_40s = old look, do not use) | done | APPROVED round 3 (waiting for the owner's yes to publish) |
| d02_berlin | One Careless Answer | missing | done + sfx (built on the dummy clock) | | pictures checked twice + fixed, thumbnail in videos/; full QA after the voice |
| d03_pearl | The Ignored Blip | done | done | done | APPROVED round 2 (waiting for the owner's yes to publish) |
| d04_u2 | Blinded By Aurora | missing | done + sfx (dummy clock) | | pictures checked twice + fixed, thumbnail in videos/; full QA after the voice |
| d05_kal007 | One Wrong Setting | missing | done + sfx (dummy clock) | | pictures checked twice + fixed, thumbnail in videos/; full QA after the voice |
| d06_tonkin | Torpedoes Nobody Saw | missing | done + sfx (dummy clock) | | pictures checked twice + fixed, thumbnail in videos/; full QA after the voice |
| moon_attacks_full | The Moon Attacks | done | done | done | APPROVED, published 2026-12-24 |
| d08_kokura | Saved By Clouds | missing | done + sfx (dummy clock) | | pictures checked twice + fixed, thumbnail in videos/; full QA after the voice |
| d09_norad | Missiles From Nowhere | missing | done + sfx (dummy clock) | | pictures checked twice + fixed, thumbnail in videos/; full QA after the voice |
| d10_ablearcher | The Pretend War | missing | done + sfx (dummy clock) | | pictures checked twice + fixed, thumbnail in videos/; full QA after the voice |

## Next steps (written 2026-12-24 evening)
All scenes and sound files are done and seen as stills. 7 videos only need the VOICE: d02, d04, d05, d06, d08, d09, d10.
The TTS free cap is 10 requests a day and resets about 13:00 PKT; one request per video. Then for each project (symlink /home/claude/dNN):
1. curl the returned URL to audio/raw/F.wav, copy to audio/take_F.wav (goes into git), find where the spoken style prompt ends (~4.1-4.7 s)
2. om_prep.py (only if assets/prep is missing), om_split.py <p> <take> <start> 1.13, build_narration.py --lead 0.12 --tail 0.9, om_align.py, om_clock.py (no --dummy)
3. stills.sh <p> 0.9 and look at them: the real clock moves everything; then SFXDB=-1 om_build.sh <p> <slug> (one at a time, 2 CPU cores)
4. QA agent (qa/QA_CHECKLIST.md), thumbnail from a --nohud still, copy both to videos/, commit, send to the owner. No upload without his yes.

## WAIT: popup sound needs the owner's OK (2026-12-25)
He wants to approve the popup sound from samples first. 8 samples sent (style/popup_samples/pop_1..8.wav). Do NOT render any
final film until he named a number; then put that sound into bubbles() in engine/omsfx.py, redo the sound of d01 and d03, and go on.
The voice takes, om_split / om_align / om_clock and stills can be done meanwhile.
