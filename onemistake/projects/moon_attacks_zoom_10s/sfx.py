import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omsfx import *
t = T; room(.006); OPEN, C1 = .72, t["computer"] - .72; O2, C2 = t["computer"] + .02, t["but"] - .38; O3, C3 = t["rising"] - .10, DUR - .62
def ding(a, f, g=.09, d=1.2): tt = Tt(d); put((np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * f * 2.76 * tt)) * np.exp(-tt * 4) * g, a)
def blips(a, b, f=990):
    k = a
    while k < b: tt = Tt(.05); put(np.sin(2 * np.pi * f * tt) * np.sin(np.pi * tt / .05) * .07, k); k += .1
def dive(a, d, up=False, g=.16):
    """flying down into / up out of the paper map: air that opens up, a little paper crackle, soft landing"""
    tt = Tt(d); u = tt / d; n0 = rng.standard_normal(len(tt)); lo = lp(n0, 420); hi = bp(n0, 700, 3600); w = u if not up else 1 - u; put((lo * (1 - w) * 1.6 + hi * w * .55) * np.sin(np.pi * np.clip(u, 0, 1) ** (1.5 if not up else .7)) ** 1.4 * g * 2.2, a); rustle(a + (.35 * d if not up else 0), d * .6, .2, seed=int(a * 60) + 9)
    if not up: thud(a + d - .05, .5)
blips(.1, .4, 700); dive(.05, .95); dive(C1, .4, True); dive((C1 + O2) / 2 + .1, .75); dive(C2, .38, True); dive((C2 + O3) / 2 + .06, .75); dive(C3 + .05, .55, True, .12)
for a in (OPEN, O2, O3):
    for i in range(14): pop(a + .3 + i * .06, .46, rng.uniform(-.6, .6))
    rustle(a + .28, .8, .2, seed=int(a * 31))
for a in (C1, C2, C3): rustle(a - .2, .3, .34, seed=int(a * 77))          # the figures fold down
tt = Tt(C1 - OPEN - .5); put(bp(rng.standard_normal(len(tt)), 300, 900) * (.6 + .4 * np.sin(2 * np.pi * .8 * tt)) * .022, OPEN + .5)      # arctic wind
engine_(OPEN + .9, C1, .05); boots(t["greenland"], C1 - .2, .06, .2)
for k in range(4): a = t["scream"] - .05 + k * .3; tt = Tt(.2); put(np.sign(np.sin(2 * np.pi * (880 if k % 2 else 660) * tt)) * np.clip((.2 - tt) * 30, 0, 1) * .03, a)      # alarm
blips(C1 + .3, O2); blips(C2 + .3, O3, 780)
for a in (O2 + .8, O2 + 1.7): tt = Tt(.55); put((np.sin(2 * np.pi * 1180 * tt) + np.sin(2 * np.pi * 1420 * tt)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 22 * tt))) * np.clip((.55 - tt) * 9, 0, 1) * .03, a)   # phone bell
tt = Tt(C2 - O2 - .5); put(np.sin(2 * np.pi * np.cumsum(520 + 190 * np.sin(2 * np.pi * 1.1 * tt)) / SR) * np.clip(tt * 4, 0, 1) * np.clip((len(tt) / SR - tt) * 6, 0, 1) * .018, O2 + .4)      # siren
k = t["pct"] - .1
while k < t["pct"] + .9: tick(k, .12); k += .06
crowd(O2 + .6, C2, .045); boots(O2 + .7, C2 - .2, .08, .17)
for i, f in enumerate((523, 659, 784, 1046)): ding(t["moon"] - .1 + i * .07, f)
stamp(t["moon"] - .05, .35)
save()
