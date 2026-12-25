import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omsfx import *
t = T
V1 = (t["heir"] - .45, t["l3"] - .02); V5 = (t["anger"] + .1, t["l7"] - .05); V6 = (t["museum"] - .35, 999)
beepbeep(.08, .09); screech(t["stopped"] + .15, .45, .09); boing(t["wrong"] - .15, .34, 105, .7); [plop(t["starting"] + i * .1, i + 1, .4) for i in range(6)]
visit(V1[0] + .4, 6, 0); beepbeep(t["rode"] + .15, .07); [plop(t["six"] - .3 + i * .13, 9 - i, .36) for i in range(6)]
slide(t["l3"] + .05, .4, 500, 1100, .08); clonk(t["bounced"] + .1, .45); boing(t["bounced"] + .14, .24, 150, .45); fuse(t["bounced"] + .3, t["exploded"], .025); boom(t["exploded"], .42, 1.1, 44); debris(t["exploded"], 6)
plop(t["fix"] - .15, 5, .45); [plop(t["fix"] + .05 + i * .1, 6 + i, .32) for i in range(3)]; stamp(t["straight"] - .1, .3); [plop(t["nobody"] + .25 + i * .12, 4 + i * 2, .32) for i in range(3)]; scratch(t["nobody"] - .25, .16)
whoosh(t["l4"] + .3, .6, .12); beepbeep(t["turns"] + .1, .07); plop(t["shouts"] - .25, 7, .42); screech(t["brakes"] + .02, .5, .11); clonk(t["brakes"] + .42, .2); tick(t["still"], .2); tick(t["still"] + .25, .16)
plop(t["l5"] - .02, 2, .4); plop(t["feet"] + .55, 5, .35); click(t["pistol"] - .1, .5); shot(t["shots"], .34); shot(t["shots"] + .32, .34)
boom(t["whatif"] - .05, .30, .9, 46); visit(V5[0] + .45, 4, 1); [paper(t["everyone"] - .1 + i * .35, t["everyone"] + .12 + i * .35, .14) for i in range(3)]; boing(t["else"] + .1, .24, 110, .5); flat(V5[1])
stamp(t["month"], .25); stamp(t["declared"] - .05, .42); boots(t["declared"], t["weeks"] - .15, .12, .16); [plop(t["weeks"] + i * .1, 2 + i * 2, .4) for i in range(4)]
visit(V6[0] + .5, 5, 2); beepbeep(t["sits"] - .1, .09); stamp(t["sits"] + .02, .36); boing(t["end"] - .15, .2, 120, .6)
bubbles(); duck(.24); save()
