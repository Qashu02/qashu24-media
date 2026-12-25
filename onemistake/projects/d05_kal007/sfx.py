import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omsfx import *
t = T
V1 = (t["invest"] - .15, t["l3"] - .05); V2 = (t["fighter"] - .75, t["l5"] - .05); V5 = (t["l6"] + .3, t["l7"] - .05); V6 = (t["gps"] - .55, 999)
boing(.05, .25, 110, .6); plop(t["dot"] - .15, 9, .45); whoosh(t["free"] + .35, .6, .12); whoosh(t["korean"] - .1, .6, .1); plop(t["korean"] - .25, 4, .35)
visit(V1[0] + .4, 4, 0); plop(t["auto"] - .2, 6, .4); clonk(t["wrong"] - .1, .4); stamp(t["wrong"] + .2, .3); flat(V1[1])
for k in ("n11", "n110", "n300"): tick(t[k] - .05, .22); thud(t[k], .22)
whoosh(V2[0] + .3, .7, .1); whoosh(t["fighter"] + .2, .8, .14)                                            # sober part: only wind, soft shots, no jokes
for i in range(5): click(t["warning"] - .05 + i * .1, .5)
whoosh(t["missiles"] + .2, .7, .16); boom(t["all"] - .05, .16, 1.6, 42)
boom(t["whatif"] - .05, .30, .9, 46); visit(V5[0] + .25, 3, 2)
n = 12
for i in range(n): tick(t["machine"] + (t["hundred"] + .2 - t["machine"]) * (i / n) ** .8, .10)
thud(t["stop"] + .15, .4); stamp(t["stop"] + .05, .25); flat(V5[1]); paper(t["white"] - .4, t["white"] - .1, .12); [plop(t["civil"] - .2 + i * .12, 5 + i * 2, .4) for i in range(3)]
visit(V6[0] + .4, 5, 3); boing(t["gps"] - .25, .26, 120, .6); plop(t["gps"] + .12, 10, .4); whoosh(t["today"] + .3, .7, .1); plop(t["ships"] - .2, 6, .4); plop(t["you"] - .15, 9, .45); stamp(t["you"] - .05, .35)
with act():                                                       # what falls, hits, explodes, drives (owner 2026-12-25)
    pass_(t["free"] + .9, 1.1, .2, 240, 170); pass_(t["korean"] + .3, 1.0, .18, 240, 170); hit(t["wrong"] - .1, .4, 190, 1.4)
    pass_(t["fighter"] + .35, .9, .28); [click(t["warning"] - .05 + i * .1, .9) for i in range(5)]; launch(t["missiles"] - .1, .3, .8)
    pass_(t["whatif"] + .6, .9, .16, 240, 170); [ping(t["machine"] + (t["hundred"] + .2 - t["machine"]) * (i / 7) ** .8, .10, 1500) for i in range(7)]
    fall(t["stop"] - .06, t["stop"] + .24, 900, 420, .14); drop(t["stop"] + .24, .5, 130); paper(t["white"] - .15, t["white"] + .1, .3); [ping(t["civil"] + .1 + i * .3, .14, 1760) for i in range(2)]
    pass_(t["today"] + .55, 1.0, .2, 240, 170); horn(t["ships"] + .1, .09, .5)
folds(skip=[(t["fighter"] - .8, t["whatif"] + .3)])
bubbles(.30, skip=[(t["fighter"] - .8, t["whatif"] + .3)]); duck(.24); save()
