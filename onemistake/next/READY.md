# Prepared next video — use it on the next daily run (2026-12-23), then delete this folder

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
