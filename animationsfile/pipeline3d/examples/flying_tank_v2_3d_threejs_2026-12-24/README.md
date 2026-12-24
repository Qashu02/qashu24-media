# Flying tank v2 (2026-12-24) = the current standard for every video (RULES.md "2026-12-24 (2)")
Copy this folder for the next video. 36 shots, 1765 frames, 58.8 s.

| File | What it does |
|---|---|
| main_jet.js | engine: renderer, sky, lights, helpers (`ext`, `put`, `rel`, `C`, `spr`, `puffs`, `smk`...) + the motion blur pass `MBP` |
| body3.js | cast (`mk(name,{...})`) and props (`prop(name,mesh)`); `brd` = the staring bird |
| helpers3.js | helpers of this story: `TK` tank, `DR` driver, `BM` bomber, `OR` camera orbit, `BRD`/`BH` bird, `ropes`/`curl`, `wreck`, `cook`, `smk` |
| shots3.js | `[startFrame,(f,u)=>{...},'l'|'r'|'u'|'d'|'z']` = shot + the direction of the whip transition INTO it |
| trans3.js | transitions (camera whip + smear) and TRUE motion blur (every shot function is called at f-0.33 and f+0.33, a velocity pass, then a blur pass) |
| thumb3.js | thumbnail |
| build3.py, b.sh | join the parts into main.js and bundle (b.sh returns an error code when there is NO error: use `;` not `&&` after it) |
| a/asm.py | cuts the voice clips, tempo (narrator T=1.31, characters 1.0-1.14), gaps for the big sounds, captions (short words merged), lip sync data |
| a/mix5.py | all sounds: `ev` = loud event bus, `put` = background bus; whistle, crash, clang, honk, boing, tweet, backfire... |

Order: voice clips -> asm.py -> build3 -> qa/stills.sh -> QA agent -> full render (2 processes, about 5 s per frame together) -> qa/flicker.py -> mux -> QA agent again.
A shot function must depend only on (f,u): it is called three times per frame.

## Voices (Gemini TTS, 3 requests per minute, 10 per day)
Narrator Orus (one request), General Algenib, Antonov Achird, Sergei Zubenelgenubi (+ a second request for the scream "AAAAAAAAAAAAAAH! ... Woohoo! I'm ALIVE!"), soldier and bomber pilot Sadachbia.

## Script as spoken
-   0.1 s Narrator: THIS TANK... HAS WINGS!
-   1.6 s Narrator: AND ANY SECOND NOW... IT'S GOING TO FALL OUT OF THE SKY!
-   3.9 s Narrator: IT'S 1942!
-   4.9 s Narrator: SOVIET SOLDIERS CAN JUMP OUT OF PLANES!
-   6.3 s Narrator: BUT THEIR TANKS?
-   8.1 s General: MY TANK!
-   9.3 s Narrator: YEAH... NOT SO MUCH!
-  10.6 s Narrator: SO THEY TRY A PARACHUTE!
-  11.6 s Narrator: THE TANK LANDS HERE!
-  12.7 s Narrator: AND THE CREW LANDS... WAY OVER THERE!
-  14.5 s Soldier / bomber pilot: HEY! HAS ANYBODY SEEN A TANK?
-  16.1 s Narrator: SO A DESIGNER NAMED OLEG ANTONOV GETS A CRAZY IDEA!
-  18.6 s Antonov: GIVE THE TANK WINGS!
-  20.3 s General: ARE YOU... FEELING OKAY?
-  22.0 s Narrator: BUT WITH WINGS, IT'S TOO HEAVY!
-  23.3 s Narrator: SO OUT GOES THE GUN!
-  24.6 s Narrator: THE AMMO!
-  25.6 s Narrator: THE HEADLIGHTS!
-  26.5 s Narrator: EVEN MOST OF THE FUEL!
-  27.7 s General: SO NOW IT'S A TANK... THAT CAN'T SHOOT?!
-  30.1 s Antonov: BUT IT CAN FLY!
-  31.3 s Narrator: TEST DAY!
-  31.8 s Narrator: A GIANT BOMBER PULLS...
-  33.0 s Narrator: AND PULLS...
-  33.9 s Narrator: AND IT'S FLYING!
-  34.9 s Narrator: UNTIL THE BOMBER'S ENGINES START COOKING!
-  36.7 s Soldier / bomber pilot: YOU'RE TOO HEAVY! BYE BYE!
-  38.6 s Sergei: BYE BYE?! BYE BYE?!
-  40.3 s Narrator: NO ROPE!
-  40.8 s Narrator: NO PROPELLER!
-  41.4 s Narrator: JUST SERGEI... IN SEVEN TONS OF FALLING TANK!
-  43.5 s Sergei: AAAAAAH!
-  44.6 s Narrator: SO HE DOES SOMETHING CRAZY!
-  45.8 s Narrator: HE STARTS THE TRACKS... IN THE AIR!
-  47.6 s Narrator: AND HE LANDS IT! PERFECTLY!
-  49.1 s Sergei: I'M ALIVE!
-  50.1 s Narrator: HE DROPS THE WINGS...
-  51.2 s Narrator: AND JUST DRIVES HOME! HAHA!
-  52.3 s Narrator: AND THEY NEVER FLEW IT AGAIN!
-  53.5 s Narrator: WHY?
-  54.0 s Narrator: BECAUSE THE TANK WAS GREAT!
-  54.8 s Narrator: IT WAS THE PLANE... THAT WAS TOO WEAK!
-  56.8 s Sergei: HEY! NEED A RIDE?
