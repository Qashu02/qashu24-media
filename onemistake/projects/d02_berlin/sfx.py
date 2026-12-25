import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omsfx import *
t = T
V2 = (t["live"] - .1, t["l4"] - .05); V3 = (t["thousands"] + .35, t["l5"] - .06); V4 = (t["l5"] + .3, t["l7"] - .08); V6 = (t["hammers"] - .45, 999)
splat(.05, .3); plop(t["opened"] - .05, 6, .45); boing(t["homework"] - .35, .3, 110, .7); flat(t["l2"])
pops(t["fleeing"] - .7, 7, 0, .13); paper(t["gov"] - .1, t["gov"] + .3, .1); stamp(t["rule"], .3); flat(t["live"] - .35)
visit(V2[0] + .5, 6, 1); paper(t["reads"], t["reads"] + .35, .1); stamp(t["nobody"], .4); plop(t["when"] - .1, 8, .5); scratch(t["asfar"] - .3, .16); boing(t["immed"] - .1, .32, 100, .8); flat(V2[1])
visit(V3[0] + .1, 6, 2); aooga(t["open"] - .1, .13); plop(t["officer"], 5, .45); ring(t["phones"], .55, .07); buzz(t["noorder"], 0, .12, .4); pops(t["crowd"] - .1, 6, 3, .13); slide(t["raises"] - .05, .35, 300, 1000, .08); twinkle(t["raises"] + .3, .06); pops(t["raises"] + .55, 5, 5, .13); flat(V3[1])
boom(t["whatif"] - .05, .3, .9, 48); visit(V4[0], 5, 1); plop(t["tomorrow"] - .1, 9, .5)
plop(t["dontknow"] - .1, 4, .4); stamp(t["dontknow"] + .9, .3); plop(t["guessed"] - .1, 7, .45); tada(t["promise"] - .4, .10); flat(V4[1])
boing(t["country"] - .3, .3, 130, .7); visit(V6[0] + .3, 6, 2)
for i in range(6): clonk(V6[0] + .75 + i * .23, .10)
for i in range(3): plop(t["wood"] - .3 + i * .13, 7 + i, .45)
for k in range(3):
    for i in range(6): click(t["wood"] + .35 + k * .42 + i * .045, .2)
with act():                                                       # what falls, hits, explodes, drives (owner 2026-12-25)
    [whoosh(t["fleeing"] - 1.2 + i * .5, .45, .2) for i in range(2)]; steps(t["fleeing"] - .1, t["fleeing"] + .9, .14, .11)
    paper(t["gov"] - .1, t["gov"] + .25, .28); hit(t["rule"], .35); paper(t["reads"], t["reads"] + .3, .26); [click(t["when"] - .5 + i * .13, .4) for i in range(3)]
    steps(V3[0] + .35, V3[0] + 1.3, .2, .09); crowd(t["open"] - .1, t["open"] + .75, .16); ring(t["phones"], .55, .16)
    creak(t["raises"] - .1, .6, .26); hit(t["raises"] + .6, .3, 200, 1); steps(t["raises"] + .65, V3[1] - .1, .24, .08)
    [metal(V6[0] + .8 + i * .35, .16, 640 + 60 * (i % 2)) for i in range(5)]; [hit(V6[0] + .8 + i * .35, .3, 150, 1.4) for i in range(5)]
    [click(t["wood"] + .35 + k * .42 + i * .045, .5) for k in range(2) for i in range(6)]
folds()
bubbles(); duck(.24); save()
