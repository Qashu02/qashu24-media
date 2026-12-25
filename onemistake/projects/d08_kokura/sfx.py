import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omsfx import *
t = T
# sober film: paper, wind, soft thuds; no jokes, no explosion
V1 = (t["factory"] - 1.0, t["naga"] - .45); V5 = (t["l6"] + .3, t["l7"] - .05); V6 = (t["luck"] - 1.0, 999)
soft = lambda a, n=4, g=.22: [pop(a + i * .11, g, -.4 + .8 * i / max(1, n - 1)) for i in range(n)]
whoosh(.5, .9, .10); [pop(t["cities"] - .35 + i * .22, .3) for i in range(2)]; whoosh(t["bomber"], .9, .08); whoosh(V1[0] + .4, .7, .12); soft(V1[0] + .45, 5)
paper(t["orders"] - .3, t["orders"] + .1, .14); stamp(t["orders"], .25); whoosh(t["l3"] + .4, 1.2, .16)
for k in ("1", "2", "3"): whoosh(t["r" + k] + .2, .7, .10); stamp(t["x" + k] - .02, .34)
pop(t["pump"] - .15, .3); clonk(t["pump"] + .05, .18)
for i in range(6): tick(t["falling"] - .5 + i * .16, .14)
for i in range(6): thud(t["fire"] - .6 + i * .2, .20)
whoosh(t["turns"] + .5, 1.3, .16); boom(t["whatif"] - .05, .22, .9, 46); whoosh(t["clear"] - .3, .9, .12); twinkle(t["clear"] - .1, .03)
whoosh(V5[0] + .3, .7, .10); soft(V5[0] + .35, 4); whoosh(t["morning"] + .3, 1.2, .16)
for i in range(6): tick(t["l7"] + .2 + i * (t["days"] + .1 - t["l7"]) / 6, .16)
paper(t["surrender"] - .7, t["surrender"] - .3, .16); whoosh(V6[0] + .4, .8, .10); soft(V6[0] + .5, 5); whoosh(t["luck"] + .6, 1.2, .12); stamp(t["chance"] - .15, .3)
bubbles(.30); duck(.24); save()
