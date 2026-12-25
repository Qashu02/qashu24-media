# Voice requests for days 4-10 (Zapier google_ai_studio_gemini_generate_audio, gemini-3.8-flash-lite-tts first, then gemini-3.8-flash-tts)
MAX 40 SECONDS per video (user, 2026-12-25). Only the lines that stay in the shortened videos (wN/cuts.json). Quota resets about 13:00 PKT (10 requests a day per model, 3 a minute). The other channel (One Mistake) needs 7 flash-tts requests at 13:06.
The last narrator line of each day is the question to the viewer. The Day 4 question is recorded with the Day 5 narrator.
After recording: wav to wN/a/<src>.wav (24 kHz mono), cut times with an.py, fill src/a/b in asm.py (dropped lines stay None), asm.py, b.sh, stills check, mix.py, render `cuts.py wN frames`, muxc.sh. If a video is over 40 s, raise T a little (1.36) or drop a shot.

## Day 4
- C = Algenib (colonel and grandpa): Nobody move! Nobody breathe! And nobody... touch ANYTHING! ... I blew up TANKS!
- K = Leda (kid): Grandpa! What did you do in the war?
- N = Orus: Would you believe it?

## Day 5
- N = Orus (narrator): This doctor... is about to drink a cup of germs! On purpose! And his wife... has no idea! For years everybody says ulcers come from stress! But a young Australian doctor, Barry Marshall, says... Nope! It's a germ! So in 1984 he picks a test patient! Himself! And down it goes! Day five... Not fine! Day ten! They look inside! And the germs are everywhere! Now he has to tell his wife! And she gives him... till the weekend! And he was right! And in 2005... the man they laughed at wins the Nobel prize! Would you drink it?
- E = Rasalgethi (old, laughing): Hahahaha! A germ?! ...No, thank you!
- M = Zephyr, later pitched up (tiny germs): Woohoo! New house!

## Day 6
- N = Orus (narrator): This bomb... has a pilot! And the pilot... wants corn! It's 1943! Bombs keep missing! So a professor named B. F. Skinner looks up at some birds... He puts them in front of a little screen! Peck the target... get a snack! So he builds a bomb nose... with three tiny cockpits! Then the big demo! The officials walk in... The pigeon pecks... and it's perfect! Cancelled! Six years later he shows them the target one more time... Still ready! Would you trust a pigeon?
- K = Charon: Those are not birds! Those are pilots!
- O = Algenib (gruff): So... our pilot... is a chicken? ...Hey!

## Day 7
- N = Orus (narrator): This jet is flying... with nobody inside! And it's coming... down! February 1970! Montana! Three fighter jets are playing chase... and one starts to spin! Time to go! And the jet goes... ...Oh! That's better! And flies away! Gary's hanging from a parachute... watching his own plane leave! Misses the rocks... and parks! The sheriff walks up! And the engine is still running! The only plane that did better... without the pilot! Would you have jumped?
- C = none: synthesised moo: Moo? Moo. Moo!
- W = Fenrir (radio): Gary! You'd better get back in it!
- H = Fenrir: How do I turn this thing off?!

## Day 8
- N = Orus (narrator): These soldiers... are whipping the ocean! And the ocean... is about to whip back! Xerxes! King of Persia! The most powerful man in the world! He wants Greece! But there's a sea in the way! They build it! It's beautiful! And then... Gone! One hundred! Two hundred! Three hundred lashes! So he tries again! He ties together six hundred ships! Then he loses the big battle... at sea! And his army runs home to the bridge... And it's gone! Another storm! The ocean got him back! So who won this fight?
- X = Algenib (angry king): Build me a bridge! No! It was... the sea! Punish it! ...Swim!

## Day 9
- N = Orus (narrator): Everybody... down! Because the dog said so! And the dog... is never wrong! It's 1917! A stray dog walks into an army camp at Yale! Short legs! Stubby tail! So they call him... Stubby! One soldier hides him on the ship to France! And the commander finds him! Uh oh! And Stubby... salutes! Or so the legend goes! Then one night he finds a man in the bushes! A spy! And Stubby grabs him... by the pants! And general Pershing himself gives him a gold medal! And then... his ears go up! It's only... the lunch bell! Would you duck too?
- O = Algenib (gruff): What... is that?! ...He can stay!

## Day 10
- N = Orus (narrator): This cannon is aiming... at space! And the neighbors... are not ready! So engineer Gerald Bull says... why use a rocket? He takes two giant navy guns... and welds them together! And he puts it on a beach... in Barbados! Three! Two! One! Twenty six kilometers! A hundred! Next plan? Shoot a satellite into orbit! The money runs out! And the space cannon today? Still on that beach! Rusting! Waiting for somebody... to push the button! Would you push the button?
- B = Puck: Just shoot it up there!
- H = Fenrir: My soup! Finally! Soup! No! No no no!
