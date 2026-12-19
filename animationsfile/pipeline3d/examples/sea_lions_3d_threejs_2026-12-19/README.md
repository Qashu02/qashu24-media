# Navy sea lions (2026-12-19, three.js, 49 shots, 44.6 s)
Reuses the trumpet-train lib.js (new hats: sailor, admiral, swim; medals, sailor collar, striped swimsuits).
- lion.js = sea lion with a deformed spine (sit / swim poses, clap, salute, wink, fish in mouth) + herring
- world2.js = sea (animated water shader), quay, public baths, underwater, music-hall stage, warship, submarine, launch, rowboat, periscope
- main.js = shots, eye-dive (pull()/DIVE/IRIS), captions, window.thumb
- audio/asm.py = cut the Gemini TTS takes into phrases, speed, gaps, captions + lip-sync (data.js); mix.py = SFX + curiosity music; an.py = pitch + Whisper check
Build and render exactly like trumpet_train_3d_threejs_2026-12-18/README.md (2 processes, ~0.65 s/frame each).
Voice: Orus (narrator, pitched down 7%: median 155 Hz, p90 231 Hz), Algenib (admiral), Sadachbia (Woodward), Enceladus pitched down (submariner).

v2 (2026-12-19, user feedback): no ink, PBR materials, reflective water, cumulus sprites, lofted boats, coast/trees/lighthouse. ~1.9 s/frame per process at 1440 (two processes, ~20 min).
