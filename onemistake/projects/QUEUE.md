# One Mistake: remaining plan videos (owner 2026-12-24: "work on the rest of the 10, do not stop; after each 5-hour limit start again")
Look: dive into the map (engine/om3d.runzoom + engine/omkit.py), short ~38 s scripts in projects/<slug>/audio/segments.json, one long Puck take
per video (audio/take.txt; style prompt from README) -> om_split -> build_narration -> om_align -> om_clock -> stills.sh -> om_build.sh -> QA agent.
Work through a short symlink in /home/claude (e.g. ln -s .../d03_pearl d03). Voice quota used up: build the scene with om_clock.py --dummy, retry the voice later.
Never upload or schedule without the owner's yes. The daily 11:23 run may use a FINISHED one for its day (order of dates in plan_10_days/SCRIPTS.md).

| slug | title | voice | scene | render | QA agent |
|---|---|---|---|---|---|
| d01_sarajevo | One Wrong Turn | done | done, new look (day01_sarajevo_40s = old look, do not use) | done | APPROVED, published 2026-12-25 |
| d02_berlin | One Careless Answer | done | done | done | APPROVED, published 2026-12-26 |
| d03_pearl | The Ignored Blip | done | done | done | APPROVED, published 2026-12-27 |
| d04_u2 | Blinded By Aurora | done | done | done | APPROVED, scheduled 2026-12-28 18:17 PKT (YT + IG + TikTok) |
| d05_kal007 | One Wrong Setting | done | done | done | APPROVED, scheduled 2026-12-29 18:17 PKT (YT + IG + TikTok) |
| d06_tonkin | Torpedoes Nobody Saw | done | done | done | APPROVED, scheduled 2026-12-30 18:17 PKT (YT + IG + TikTok) |
| moon_attacks_full | The Moon Attacks | done | done | done | APPROVED, published 2026-12-24 |
| d08_kokura | Saved By Clouds | done | done | done | APPROVED, scheduled 2026-12-31 18:17 PKT (YT + IG + TikTok) |
| d09_norad | Missiles From Nowhere | done | done | done | APPROVED, scheduled 2027-01-01 18:17 PKT (YT + IG + TikTok) |
| d10_ablearcher | The Pretend War | done | done | done | APPROVED, scheduled 2027-01-02 18:17 PKT (YT + IG + TikTok) |

## Popup sound: APPROVED by the owner 2026-12-25 = "pok" (sample 5, engine/pok.wav)
bubbles() plays it once per moment; it is in d01 and d03 already and comes automatically into the other 7. Final renders may go on.

Note: Zapier blocks YouTube upload_video after about 5 uploads in a row ("throttled without retry"); 1 hour later still blocked, next day fine. Upload at most 5 a day.
