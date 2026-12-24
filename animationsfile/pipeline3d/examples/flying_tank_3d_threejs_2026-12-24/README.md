Flying tank A-40 (2026-12-24, day 1 of the 10-day plan). BEST STARTING POINT for the next videos (jet-train engine + QA-approved shots).
- Setup: copy this folder, `npm i three@0.170 esbuild`, fix the paths in b.sh. b.sh = build3.py (head + helpers of main_jet.js + body3.js cast/props + shots3.js + thumb3.js -> main.js) + esbuild.
- russ.js: tank() with moving tracks, wings(), bomber4() with 4 props, chute(), sets field(), airbase() (closed hangars with a real interior), bureau() (office with real 3D windows).
- shots3.js: helpers TK/DR (driver in the hatch, hands on the rim)/BM/PI_/rope/lines/jump/cook/clouds, 50 shots. One narration line = one or two shots.
- Voice a/asm.py (T=1.22, squeeze .13), sound a/mix4.py. Kit for sound: celkit/kit/sound.py.
- QA: ../../qa/stills.sh <workdir> shots3.js <NF>, then the QA agent (../../qa/QA_CHECKLIST.md), then `node render.js out 1080 0-NF:2` and `1-NF:2` in parallel.
