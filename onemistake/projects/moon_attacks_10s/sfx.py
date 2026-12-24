import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omsfx import *
t = T; room(.006); OPEN, TURN1, TURN2, CLOSE = 1.05, t["computer"] - .42, t["but"] - .22, DUR - .98
def ding(a, f, g=.09, d=1.2): tt = Tt(d); put((np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * f * 2.76 * tt)) * np.exp(-tt * 4) * g, a)
def pageturn(a, d=.7, g=.2): tt = Tt(d); put(bp(rng.standard_normal(len(tt)), 700, 5200) * np.sin(np.pi * tt / d) ** 1.5 * (1 + .6 * np.sin(2 * np.pi * 13 * tt)) * g, a); thud(a + d - .04, .34)
thud(.38, .75); pageturn(OPEN, .72, .22)
for i in range(12): pop(OPEN + .42 + i * .07, .26, rng.uniform(-.6, .6))
tt = Tt(TURN1 - OPEN - .6); put(bp(rng.standard_normal(len(tt)), 300, 900) * (.6 + .4 * np.sin(2 * np.pi * .8 * tt)) * .025, OPEN + .6)      # arctic wind
engine_(OPEN + 1.0, TURN1, .05); boots(t["greenland"], TURN1 - .2, .07, .2)
for k in range(5): a = t["scream"] - .05 + k * .3; tt = Tt(.2); put(np.sign(np.sin(2 * np.pi * (880 if k % 2 else 660) * tt)) * np.clip((.2 - tt) * 30, 0, 1) * .035, a)      # alarm
pageturn(TURN1)
for i in range(11): pop(TURN1 + .42 + i * .06, .26, rng.uniform(-.6, .6))
for a in (TURN1 + .95, TURN1 + 1.95): tt = Tt(.55); put((np.sin(2 * np.pi * 1180 * tt) + np.sin(2 * np.pi * 1420 * tt)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 22 * tt))) * np.clip((.55 - tt) * 9, 0, 1) * .035, a)   # phone bell
tt = Tt(TURN2 - TURN1 - .6); put(np.sin(2 * np.pi * np.cumsum(520 + 190 * np.sin(2 * np.pi * 1.1 * tt)) / SR) * np.clip(tt * 4, 0, 1) * np.clip((len(tt) / SR - tt) * 6, 0, 1) * .022, TURN1 + .5)      # siren
k = t["pct"] - .1
while k < t["pct"] + .95: tick(k, .13); k += .06
crowd(TURN1 + .7, TURN2, .05); boots(TURN1 + .8, TURN2 - .2, .09, .17); pageturn(TURN2)
for i in range(12): pop(TURN2 + .38 + i * .05, .24, rng.uniform(-.6, .6))
for i, f in enumerate((523, 659, 784, 1046)): ding(t["moon"] - .1 + i * .07, f)
stamp(t["moon"] - .05, .35)
for i in range(4): tick(CLOSE - .15 + i * .05, .1)
pageturn(CLOSE, .7, .24); thud(CLOSE + .68, .8)
save()
