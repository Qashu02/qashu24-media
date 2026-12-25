import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omsfx import *
t = T
V1 = (t["l2"] + .75, t["l3"] - .05); V2 = (t["l3"] + .55, t["l4"] - .1); V3 = (t["planes"] - .45, t["l5"] - .08); V4 = (t["l5"] + .28, t["l6"] - .1); V5 = (t["l6"] + .45, t["l7"] - .1); V6 = (t["plaque"] - .1, 999)
pops(.05, 5); plop(t["n53"] - .1, 6, .45); ring(t["n53"] + .1, .35, .05); boing(t["told"] - .1, .22, 120, .6)
flat(t["l2"] + .1); visit(V1[0], 7); beepbeep(t["at702"] - .1, .09); boing(t["biggest"] - .1, .34, 95, .8); plop(t["blip"] + .3, 9, .4); flat(V1[1])
visit(V2[0], 5, 1); ring(t["phone"] + .55, .5, .07); splat(t["breakfast"] - .2, .4); sip(t["breakfast"] + .35, .14); ring(t["call"] - .05, .5, .07); plop(t["call"] + .12, 6, .5); plop(t["tyler"] + .05, 5, .45); plop(t["tyler"] + .55, 7, .45); [plop(t["bombers"] - 1.25 + i * .13, i, .35) for i in range(3)]; boing(t["dont"] - .06, .30, 110, .7); flat(V2[1])
for k in ("c53", "c40", "c20"): stamp(t[k] - .03, .32); tick(t[k] + .25, .12); tick(t[k] + .5, .12)
visit(V3[0], 5, 2); boom(V3[0] + 1.3, .22, .8, 44); flat(V3[1])
boom(t["whatif"] - .05, .30, .9, 48); visit(V4[0] + .55, 4, 3); flat(V4[1])
visit(V5[0], 5, 1); boing(t["giant"] - .1, .32, 100, .8); twinkle(t["good"] - .1, .07); plop(t["good"] + .05, 10, .4); flat(V5[1])
boom(t["war"] - .1, .32, 1.0, 42); visit(V6[0], 7, 2); splat(t["plaque"] + .05, .35); [plop(t["dock"] - .45 + i * .1, i, .35) for i in range(3)]; beepbeep(t["dock"] + .25, .10); tada(t["end"] + .02, .08)
with act():                                                       # what falls, hits, explodes, drives (owner 2026-12-25)
    prop(.1, 1.3, .16); [tick(t["n53"] + i * .16, .3) for i in range(8)]
    ping(t["at702"] + .1, .2); ping(t["biggest"], .26, 1320); rumble(t["l2"] + 1.4, .7, .14)
    prop(t["bombers"] - 1.1, 1.2, .16); [paper(t["c40"] - .5, t["c40"] - .2, .16)]
    prop(V3[0] + .2, 1.1, .22); pass_(V3[0] + 1.5, .9, .24, 210, 120, 150, 1500)
    [buzz(V4[0] + .55 + i * .3, 3 + (i % 2) * 3, .1, .28) for i in range(3)]; ping(t["brain"] - .4, .18); ping(t["giant"] - .1, .24, 880)
    fall(t["dock"] - .62, t["dock"] - .36, 1300, 700, .12); drop(t["dock"] - .36, .4, 140); drop(t["dock"] - .1, .3, 170)
folds()
bubbles(skip=[(32.0, 32.3)]); duck(.24); save()
