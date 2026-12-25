import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omsfx import *
t = T
V1 = (t["nov"] + .15, t["l3"] - .05); V2 = (t["soviet"] - .3, t["moscow"] - .1); V3 = (t["l4"] + .35, t["l5"] - .05); V5 = (t["l6"] + .3, t["l7"] - .05); V6 = (t["review"] - .35, 999)
[plop(.02 + i * .07, i, .3) for i in range(6)]; stamp(t["scariest"] - .1, .35); scratch(t["pretend"] - .3, .18); boing(t["pretend"] - .1, .3, 110, .7)
visit(V1[0] + .4, 5, 0); plop(t["archer"] - .45, 7, .4); plop(t["secret"], 5, .4); plop(t["radio"], 6, .4); scratch(t["radio"] + .3, .14); plop(t["climb"] - .1, 8, .4); [tick(t["climb"] + .1 + i * (t["highest"] - t["climb"]) / 4, .2) for i in range(5)]; aooga(t["highest"], .11); flat(V1[1])
buzz(t["real"], 1, .10, .25); visit(V2[0] + .3, 5, 2); siren_ = [buzz(t["alert"] - .2 + i * .3, 2 + (i % 2) * 2, .06, .24) for i in range(3)]; boing(t["moscow"] + .15, .28, 95, .7)
visit(V3[0] + .35, 3, 0); plop(t["leonard"] - .2, 5, .4); [paper(t["reports"] - .25 + i * .14, t["reports"] - .1 + i * .14, .14) for i in range(3)]; plop(t["boss"] - .1, 7, .4); boing(t["watches"] - .1, .22, 140, .5)
[ (tick(t[f"day{i}"] - .02, .26), plop(t[f"day{i}"], i + 2, .26)) for i in range(1, 6)]; stamp(t["ends"], .35); twinkle(t["ends"] + .1, .05)
boom(t["whatif"] - .05, .32, .9, 46); visit(V5[0] + .25, 4, 1); [plop(t["muscles"] - .3 + i * .15, i, .35) for i in range(4)]; splat(t["muscles"] + .4, .25); boing(t["proven"] - .15, .26, 100, .6); flat(V5[1])
visit(V6[0] + .3, 4, 1); stamp(t["review"] + .05, .4); clonk(t["hair"] - .1, .3); [plop(t["nobody"] - .2 + i * .08, 4 + i, .35) for i in range(5)]; stamp(t["nobody"], .35); crickets(t["knew"] + .35, t["knew"] + 1.1, .03)
bubbles(); duck(.24); save()
