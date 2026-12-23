# IN PROGRESS IN ANOTHER SESSION (2026-12-23) — the daily run must NOT redo this video
The owner's live session is finishing this video right now: Puck lines 1-5 are recorded (raw_voice/), lines 6-8 come
right after the TTS reset (~13:10 PKT), then it is scheduled for 18:17 PKT on YouTube, Instagram and TikTok.
**Daily run on 2026-12-23: do not record any TTS (that would burn the 3 requests still needed), do not make another
video; stop and report that today's video "Germany's Worst Text" is being finished and scheduled by the live session.**

# Prepared next video

Topic: Zimmermann Telegram, Germany / Britain / USA / Mexico, 1917 (facts checked: US National Archives Prologue 2016,
History.com, Wikipedia; notes inside script.json). Title (3 words): **Germany's Worst Text**. Script in the owner's new
style (188 words, 8 TTS segments in audio/segments.json). Scene, SFX and build are finished and QA'd on a voice-less
preview; only the Puck voice is missing (the TTS daily cap was spent on 2026-12-22).

Steps (skip README STEP 1-2):
1. Kit as usual (README "Kit"), then: `cd /home/claude && tar xzf qashu24-media/onemistake/next/telegram_project.tar.gz`
   (restores /home/claude/telegram and the patched scripts/make_ass.py), `cd telegram && python3 make_tex.py`.
2. Voice: one Puck request per segment of audio/segments.json (`vo` text, style prompt as in README), trim the
   read-aloud prompt (first silence), save as audio/lines/segNN.wav (mono 16-bit). Then
   `python3 $S/scripts/build_narration.py --project telegram --lead 0.15 --tail 2.2` (add `--target 59.5` only if the
   natural read is over 60 s), `cp audio/timing.json audio/timing_natural.json`, `python3 scripts/gen_T.py telegram`.
3. `bash telegram/build.sh` -> telegram/out/germanys_worst_text.mp4 (renders, SFX from T.json, mix, one-word captions).
4. QA per README, thumbnail (`render.py --t0 <t> --png --nohud` on a frame with the faces, then make_thumb with
   CONTRAST=1.0 COLOR=1.0, T1="1 SECRET TEXT" T2="= WAR LOST?" TAG="ZIMMERMANN · 1917"), host, publish, log as usual.
Description: In 1917 Britain had cut Germany's undersea cables, so Germany sent its secrets over borrowed lines that
ran through Britain. Foreign minister Arthur Zimmermann's coded telegram offered Mexico Texas, New Mexico and Arizona
for joining the war; British code-breakers in Room 40 cracked it, America published it, Zimmermann admitted it, and
the US declared war on April 6, 1917. WHAT IF he had stayed quiet? + standard footer + #Shorts #OneMistake #WhatIf
#History #WW1 #Zimmermann.

## PUBLISH PLAN (owner's instruction 2026-12-22, overrides "privacy public / post now" for THIS video only)
The owner asked to SCHEDULE this video for **2026-12-23 18:17 Pakistan time (13:17 UTC)** on YouTube, Instagram and
TikTok, all three. The voice can only be made after the TTS reset (~13:00 PKT), so: record, build, QA, host, then:
- **YouTube** (connection 0202007f-9e66-81cd-b202-29003461332e): Upload Video with privacy_status **private** and
  publish_at **2026-12-23T13:17:00Z** (plus title/description/tags/category as usual), then Update Video Thumbnail
  until shortsAspectRatio. If Zapier refuses publish_at, upload it private and use mcp__claude-code-remote__send_later
  to wake at 18:15 PKT and switch it to public (YouTube Make API Request videos.update status.privacyStatus=public),
  or if that is impossible, upload public at 18:17 from that wake-up.
- **Instagram + TikTok via Publer** (Zapier app Publer, selected_api App232404CLIAPI, connection
  02905969-beea-84ba-bd54-46b0305b1b7b, workspace 6b2a6d60b8ba8e9cad6ec5b0; accounts: Instagram "onemistake.history"
  6b2a7434b8ba8e9cad6ed3f6, TikTok "One mistake" 6b2a7608b8ba8e9cad6ed799). Publer cannot download from
  raw.githubusercontent.com: first Buffer upload_asset (org 6b0b10be9ea3ef62a35111a1) with the raw URL, then Publer
  upload_media with the returned S3 "source" URL, then ONE create_post with both account_ids, media_ids [the Publer
  media id], state **scheduled**, scheduled_at **2026-12-23T13:17:00Z**, text = caption below. Never call create_post
  twice (an interrupted call already published once on 2026-12-22 and made a duplicate reel); if a call errors, check
  post_scheduled / new_published_post before retrying.
- Caption (IG/TikTok): "Germany mailed its biggest secret through its enemy's front door 📨\n\nIn 1917 Zimmermann's
  coded telegram offered Mexico Texas, New Mexico and Arizona. Britain cracked it, America read it, and the US joined
  WW1.\n\nWHAT IF he had stayed quiet? ⚠️\n\nCountry characters are illustrations. Voice: AI.\n\n#OneMistake #WhatIf
  #History #WW1 #HistoryShorts"
- Log line: "2026-12-23 | Zimmermann Telegram 1917 | Germany's Worst Text | https://youtube.com/shorts/<id> (scheduled
  18:17 PKT; IG+TikTok via Publer)". Report in Roman Urdu with all three.
