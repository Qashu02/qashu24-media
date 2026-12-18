# True 3D three.js pipeline (2026-12-18, worked example)
lib.js = toon material + ink outlines + 3D caricature characters (`makeChar`, IK arms, lip-sync mouth, lids) + trumpet.
world.js = Dutch country (june/winter), station, train, modern road, cars. main.js = shots `SH` ([from,to,fn] in frames), captions, thumb.
mkdata.py = phrase timings -> one-word captions + per-speaker lip-sync envelopes (data.js).
1. `npm init -y; npm i three@0.170.0 esbuild@0.24.0`; copy Luckiest.ttf here; `python3 mkdata.py`
2. `npx esbuild main.js --bundle --format=iife --outfile=bundle.js`
3. stills: `node render.js t1 1080 20 90 ...` + `python3 sheet.py out.jpg 5 400 t1/*.jpg` (look at every shot)
4. full: two processes `SKIP=1 node render.js out 1440 0-620` and `620-1233` (~0.7 s/frame each, 41 s video = ~8 min), then ffmpeg -b:v 12M.
Camera collisions show as near-black frames: keep the camera out of trees and buildings.
