# One Mistake: remaining plan videos (owner 2026-12-24: "work on the rest of the 10, do not stop; after each 5-hour limit start again")
Look: dive into the map (engine/om3d.runzoom + engine/omkit.py), short ~38 s scripts in projects/<slug>/audio/segments.json, one long Puck take
per video (audio/take.txt; style prompt from README) -> om_split -> build_narration -> om_align -> om_clock -> stills.sh -> om_build.sh -> QA agent.
Work through a short symlink in /home/claude (e.g. ln -s .../d03_pearl d03). Voice quota used up: build the scene with om_clock.py --dummy, retry the voice later.
Never upload or schedule without the owner's yes. The daily 11:23 run may use a FINISHED one for its day (order of dates in plan_10_days/SCRIPTS.md).

| slug | title | voice | scene | render | QA agent |
|---|---|---|---|---|---|
| day01_sarajevo_40s | One Wrong Turn | done | done, OLD look (owner found it long) | done | not re-approved; rebuild in the new look last |
| d02_berlin | One Careless Answer | missing | done + sfx (built on the dummy clock) | | |
| d03_pearl | The Ignored Blip | done | done | done | APPROVED round 2 (waiting for the owner's yes to publish) |
| d04_u2 | Blinded By Aurora | missing | done + sfx (dummy clock) | | |
| d05_kal007 | One Wrong Setting | missing | done + sfx (dummy clock) | | |
| d06_tonkin | Torpedoes Nobody Saw | missing | done + sfx (dummy clock) | | |
| moon_attacks_full | The Moon Attacks | done | done | done | APPROVED, published 2026-12-24 |
| d08_kokura | Saved By Clouds | missing | done + sfx (dummy clock) | | |
| d09_norad | Missiles From Nowhere | missing | done + sfx (dummy clock) | | |
| d10_ablearcher | The Pretend War | missing | done + sfx (dummy clock) | | |
