import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omsfx import *
t = T
V1 = (t["compass"] - .55, t["drifts"] - .1); V3 = (t["fuel"] - .3, t["l5"] - .06); V5 = (t["l6"] + .25, t["l7"] - .08); V6 = (t["back"] - .1, 999)
splat(.05, .3); plop(t["pilot"] - .1, 5, .4); scratch(t["lost"], .16); twinkle(t["sky"] - .3, .08); twinkle(t["beaut"], .05); plop(t["charles"] - .2, 3, .4)
visit(V1[0] + .15, 5, 1); boing(t["compass"], .24, 150, .6); splat(t["useless"] - .1, .4); [plop(t["stars"] - .3 + i * .12, 6 + i, .28) for i in range(5)]; twinkle(t["lights"] - .4, .09); scratch(t["washed"], .14); flat(V1[1])
[plop(t["drifts"] + i * .16, i, .26) for i in range(6)]; aooga(t["union"] - .1, .15); [plop(t["chase"] - .55 + i * .12, i, .36) for i in range(3)]; [plop(t["america"] - .15 + i * .14, 5 + i, .4) for i in range(2)]; buzz(t["nuclear"] - .05, 0, .12, .35)
visit(V3[0] + .3, 4, 1); buzz(t["fuel"] + .5, 1, .10, .2); buzz(t["fuel"] + .85, 1, .10, .2); clonk(t["off"] - .1, .3); splat(t["off"], .3); slide(t["glides"] - .05, .5, 900, 500, .05); flat(V3[1])
boom(t["whatif"] - .05, .32, .9, 46); visit(V5[0] + .2, 4, 2); stamp(t["accidents"] - .1, .4); plop(t["every"] - .1, 7, .4); boing(t["plan"] - .4, .3, 105, .7); flat(V5[1])
visit(V6[0] + .25, 5, 2); plop(t["numb"] - .45, 8, .45); [thud(t["giant"] - .45 + i * .22, .45) for i in range(3)]; boing(t["giant"] - .5, .3, 80, .8); slide(t["lift"] - .2, .4, 300, 900, .07); tada(t["cockpit"] + .3, .12)
with act():                                                       # what falls, hits, explodes, drives (owner 2026-12-25)
    pass_(1.0, 1.2, .2, 300, 200); [tick(t["compass"] + i * .07 * (1 + i * .12), .28) for i in range(9)]; whoosh(t["drifts"] + .2, .9, .28)
    pass_(t["chase"] + .15, .9, .28); pass_(t["america"] + .55, .9, .28, 520, 300)
    buzz(t["fuel"] + .5, 1, .18, .2); buzz(t["fuel"] + .85, 1, .18, .2); hit(t["off"], .45, 170, 1.4); fall(t["off"] + .1, t["off"] + .75, 420, 70, .2)
    launch(t["whatif"] + .15, .3); launch(t["whatif"] + .5, .24)
    [hit(t["giant"] - .45 + i * .26, .6, 70) for i in range(3)]; [creak(t["lift"] - .1, .4, .14)]
folds()
bubbles(); duck(.24); save()
