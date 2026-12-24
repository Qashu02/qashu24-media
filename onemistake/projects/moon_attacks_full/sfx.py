import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omsfx import *
t = T; room(.005)
V1 = (t["greenland"] - .55, t["alert"] - .30); V2 = (t["lv3"] + .02, t["l5"] - .12); V3 = (t["newyork"] + .06, t["so"] - .16); V4 = (t["moon5"] + .02, t["l6"] - .12); V5 = (t["scary"], t["l7"] - .12); V6 = (t["radar7"] + .32, 999); W0, W1 = t["whatif"] - .08, t["anger"] - .02
def down(a, b): d = max(.35, b - a); slide(b - d + .02, d, 1500, 330, .10); splat(b + .04, .42)
def up(a, d=.36): slide(a, d, 380, 1650, .09)
def flat(a): rustle(a - .16, .26, .4, seed=int(a * 77)); [plop(a - .12 + i * .035, 7 - i * 2, .16) for i in range(4)]
def scene(a, n, step=.06, k0=0): boing(a - .30, .20, 118); run_up(a - .22, n, step, .40, k0)
# hook: missiles fly, record scratch, BOING, the moon
for i in range(4): plop(.3 + i * .22, i, .3); missl(.35 + i * .22, .35 + i * .22 + 1.5, .035)
scratch(t["attacker"] + .35, .22); boing(t["moon1"] - .18, .42, 92, 1.0); twinkle(t["moon1"] + .05, .07); [plop(t["moon1"] + .5, 5, .3)]
# 1 Thule
flat(t["l2"] + .28); down(t["l2"] + .15, V1[0]); scene(V1[0], 15); k = V1[0] + .9
while k < t["screams"] - .3: tt = Tt(.5); put(np.sin(2 * np.pi * 1250 * tt) * np.exp(-tt * 9) * .035, k); k += .75           # sonar ping
engine_(V1[0] + .4, V1[1], .035); bark(V1[0] + 1.25, .22); aooga(t["screams"] - .06, .17); boots(t["screams"] + .2, V1[1], .10, .15); beepbeep(t["missiles3"] + .15, .09); flat(V1[1])
# 2 the war room
up(V1[1] - .02); down((V1[1] + V2[0]) / 2, V2[0]); scene(V2[0], 14, .05, 2)
for i, q in enumerate(("lv3", "lv4", "lv5")): buzz(t[q] - .03, i * 2, .15)
k = t["pct"] - .2
while k < t["pct"] + .75: tick(k, .10); k += .055
stamp(t["pct"] + .8, .25)
for a in (t["lv5"] + .45, t["colorado"] - .1, t["answer4"] - .3): ring(a, .55, .075)
crowd(V2[0] + .5, t["air"] - .1, .035); boots(t["computer"], t["air"] - .2, .06, .16); scratch(t["air"] - .2, .16); plop(t["air"] - .06, 7, .5); sip(t["calm"] + .15, .16); crickets(t["air"] + .2, t["question"] - .1, .035); plop(t["question"] - .08, 9, .45); flat(V2[1])
# 3 New York
up(V2[1] - .02, .32); down((V2[1] + V3[0]) / 2, V3[0]); scene(V3[0], 15, .05, 1); beepbeep(V3[0] + .45, .13, 370, -.5); beepbeep(V3[0] + 1.25, .11, 330, .5); engine_(V3[0] + .2, V3[1], .03); plop(t["nobody"] - .08, 10, .45); flat(V3[1])
# 4 Norway
up(V3[1] - .02, .32); down((V3[1] + V4[0]) / 2, V4[0]); scene(V4[0], 13, .045, 3); slide(V4[0] + .1, 1.0, 330, 990, .07); twinkle(t["norway"] - .05, .07); baa(V4[0] + .75, 430, .12, pan=-.4); baa(t["norway"] + .1, 520, .10, pan=.1)
# what if
boom(W0, .32, 1.5, 48); up(W0, .4); missl(W0 + .2, W1 + .3, .06); missl(W0 + .4, W1 + .3, .04)
# 5 the question beats the machine
down(W1 - .1, V5[0]); scene(V5[0], 10, .055); buzz(t["scary"] + .35, 0, .09, .5); plop(t["but"] + .12, 8, .5); [boing(t["q6"] + i * .15, .10, 260, .14) for i in range(3)]; splat(t["beat"], .6); boing(t["beat"] + .02, .34, 105, .7); debris(t["beat"] + .05, 9); sadhorn(t["beat"] + .28, .055); flat(V5[1])
# 6 Thule again, the moon with a white flag
up(V5[1] - .02, .34); down((V5[1] + V6[0]) / 2, V6[0]); scene(V6[0], 12, .05, 2); splat(t["ignore"] - .1, .35); slide(t["ignore"] + .2, 1.1, 330, 1100, .06); plop(t["unarmed"] - .06, 11, .5); tada(t["unarmed"] + .55, .15); bark(t["unarmed"] + .1, .12)
save()
