# Prepared next video for 2026-12-24 — the daily run uses it (skip README STEP 1-2), then deletes this folder

Topic: USS Maine explosion, Havana 1898 -> Spanish-American War (USA / Spain / Cuba / Puerto Rico). Facts checked: Naval
History and Heritage Command H-Gram 015, Wikipedia (USS Maine 1889), History.com; notes inside script.json.
Title (3 words): **War Over Coal?**  Script in the owner's style (189 words, 7 TTS segments in audio/segments.json, second
"You see," at 66%). Scene, SFX, build and thumbnail are finished and QA'd on a voice-less preview; only Puck is missing.

1. Kit as usual, then `cd /home/claude && tar xzf qashu24-media/onemistake/next/maine_project.tar.gz`, `cd maine && python3 make_tex.py`.
2. Voice: 7 Puck requests, one per segment `vo` (style prompt as in README; trim the read-aloud prompt at the first
   silence end minus 0.05 s) -> audio/lines/segNN.wav. The rolling daily cap should leave exactly 7 free at the
   11:23 run; if a 429 arrives before all 7 are done, wait until ~13:20 PKT (send_later) and continue.
   `python3 $S/scripts/build_narration.py --project maine --lead 0.15 --tail 2.2` (add `--target 59.5` if the natural
   read is over 60 s), `cp audio/timing.json audio/timing_natural.json`, `python3 scripts/gen_T.py maine`, then
   check T.json: every key must be later than the one before it in the same line (fix a key by hand from
   silencedetect if two land on the same time, like 'whatif' did last time).
3. `bash maine/build.sh` -> maine/out/war_over_coal.mp4; re-encode to < 25 MB if needed (-b:v 2500k). QA per README.
   Thumbnail: maine/out/war_over_coal_thumb.jpg (already made, 1080x1920).
4. Host in onemistake/videos/2026-12-24/ (war_over_coal.mp4, war_over_coal_thumb.jpg).

## PUBLISH: schedule all three for 2026-12-24 18:17 PKT (13:17 UTC), as the owner asked for these videos
- YouTube (connection 0202007f-9e66-81cd-b202-29003461332e): Upload Video, privacy_status private, publish_at
  2026-12-24T13:17:00Z, category 27 etc., then Update Video Thumbnail until shortsAspectRatio.
  Description: "On February 15, 1898, the American battleship USS Maine exploded in Havana harbor and more than 260
  sailors died. Spain offered a joint investigation; the US ran its own and found a mine but no culprit, while Spain's
  inquiry blamed a coal fire. The newspapers blamed Spain anyway — "Remember the Maine!" — and in under four months
  Spain lost Cuba, Puerto Rico, Guam and the Philippines. In 1976 a US Navy study led by Admiral Rickover concluded a
  coal bunker fire was the most likely cause.\n\nWHAT IF they had waited for the facts?\n\nCountry characters are
  illustrations. Voice: AI (Google AI Studio).\n\n#Shorts #OneMistake #WhatIf #History #USSMaine #SpanishAmericanWar"
  Tags: uss maine, remember the maine, spanish american war, 1898, yellow journalism, havana, coal fire, what if,
  one mistake, history shorts.
- Instagram + TikTok via Publer (selected_api App232404CLIAPI, connection 02905969-beea-84ba-bd54-46b0305b1b7b,
  workspace 6b2a6d60b8ba8e9cad6ec5b0; Instagram 6b2a7434b8ba8e9cad6ed3f6, TikTok 6b2a7608b8ba8e9cad6ed799). Publer cannot
  fetch raw.githubusercontent.com: Buffer upload_asset (org 6b0b10be9ea3ef62a35111a1) with the raw URL -> Publer
  upload_media with the S3 "source" -> ONE create_post, both account_ids, state scheduled, scheduled_at
  2026-12-24T13:17:00Z. Never call create_post twice; check with find_post (enum lists post ids) before any retry.
  Caption: "America went to war over an explosion Spain probably never caused 💥\n\nThe USS Maine blew up in Havana in
  1898. Newspapers blamed Spain, and Spain lost Cuba, Puerto Rico, Guam and the Philippines. Decades later: most
  likely a coal fire.\n\nWHAT IF they had waited for the facts? ⚠️\n\nCountry characters are illustrations. Voice:
  AI.\n\n#OneMistake #WhatIf #History #USSMaine #HistoryShorts"
- Log: "2026-12-24 | USS Maine explosion 1898 (USA, Spain, Cuba) | War Over Coal? | https://youtube.com/shorts/<id>
  (scheduled 18:17 PKT; Instagram + TikTok via Publer 18:17 PKT)", git rm -r onemistake/next, report in Roman Urdu.
