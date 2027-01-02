"""One Missile Away: every plane, launch, blast, pump tick and board flip is heard at its moment. No bed, no music."""
import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
import omsfx as O
from omwar import *
O._under_voice.__defaults__ = (.92,)
def tickup(a, b, n_, g=.2, f0=1500):
    for i in range(n_): k = a + (b - a) * i / n_; tt = Tt(.03); pan_put(norm((np.sin(2 * np.pi * (f0 + 28 * i) * tt) + .6 * hp(nz(len(tt)), 2500)) * np.exp(-tt * 150), g), k)
def ding(t, g=.25): tt = Tt(.7); pan_put(norm((np.sin(2 * np.pi * 1318 * tt) + .5 * np.sin(2 * np.pi * 2637 * tt)) * np.exp(-tt * 7), g), t)
def flap(t, g=.3):
    for k in range(7): hit(t + k * .016, g * (1 - k * .09), 300 + 40 * k, 1.6)
def lock(t, g=.2):
    for k in (0, .09): tt = Tt(.06); pan_put(norm(np.sign(np.sin(2 * np.pi * 980 * tt)) * np.clip((.06 - tt) * 60, 0, 1), g), t + k)
def powerdown(t, d=1.5, g=.5): m = int(d * SR); u = np.linspace(0, 1, m); f = 240 * (1 - u) ** 1.6 + 24; ph = 2 * np.pi * np.cumsum(f) / SR; x = np.tanh(2 * (np.sin(ph) + .6 * np.sin(2 * ph) + .3 * np.sin(4 * ph))) * np.clip((1 - u) * 3, 0, 1); pan_put(norm(x, g), t)
def riser(a, b, g=.4): m = int((b - a) * SR); u = np.linspace(0, 1, m); pan_put(norm(bp(nz(m), 300, 3500) * u ** 3 + np.sin(swp(b - a, 120 + 700 * u ** 2)) * .25 * u ** 2, g), a)
with act():
    ignite(0.0, 1.5, .95, .5, 1, 1.3); zoom(.25, 1.2, .35, (.6, -.3))
    tickup(1.6, 2.55, 22, .22); thud(1.52, .3); jet(2.66, .95, .95, (0, .2), .42, 1.4)
    tickup(3.9, 4.85, 19, .2, 1100); ding(4.88, .22)
    jet(5.05, 1.35, .9, (-.2, .2), .2, 1.2); flak(5.6, 6.4, .12)
    for t_, g_, p_ in ((6.55, .85, -.5), (6.87, .6, .2), (7.23, .85, .6), (7.8, 1.0, -.1), (8.16, .6, .4), (8.5, .8, -.6)): blast(t_, g_, 1.7, .45, p_)
    siren(6.6, 1.9, .14); jet(8.9, 1.0, 1.0, (.2, -.3), .3, 1.5, .05); jet(9.72, .7, .8, (.3, -.7), .45, 1.3); jet(10.15, 1.2, .8, (-.6, .5), .4, 1.9, .03); [clonk(10.28 + i * .12, .28) for i in range(5)]; whistle(10.6, 12.34, .5, 2100, 420)
    blast(12.34, 1.2, 2.3, 0, 0, 1.6); blast(12.45, .7, 1.8, .8, .2, 1.6); ignite(13.63, 1.1, .95, 0, 1, 1.5); ignite(13.9, .8, .5, -.5); [blast(a, .8, 1.0, .25, p, .8) for a, p in ((14.58, -.4), (14.9, .4))]
    whoosh(15.1, .7, .16); [lock(16.07 + i * .17, .17) for i in range(6)]
    horn(18.25, .2, 1.1); splash(18.9, .14); thud(19.66, .3); m_ = int(1.5 * SR); pan_put(norm(bp(nz(m_), 300, 1800) * np.sin(np.pi * np.linspace(0, 1, m_)) ** 2, .14), 19.8)
    # the missile
    ignite(21.45, 1.25, .85, .3, 1, 1.2); riser(21.9, 23.94, .5); whistle(22.55, 23.93, .5, 900, 2400); zoom(23.35, .6, .6, (.9, .1))
    thud(23.95, .8); boom(23.95, .5, 1.1, 36); [tick(24.35 + i * .36, .16) for i in range(3)]; riser(24.85, 25.46, .35)
    blast(25.47, 1.3, 2.6, 0, 0, 1.7); blast(25.55, .9, 2.4, .7, -.3, 1.7); blast(26.45, 1.0, 1.7, .1, .5); blast(26.86, .9, 1.6, .15, -.4); blast(27.25, .85, 1.5, .2, .4)
    jet(27.62, 1.3, .95, (.8, -.8), .42, 1.3); whistle(28.1, 28.6, .35, 2400, 900)
    for t_, g_, p_ in ((28.62, 1.1, .2), (28.95, 1.0, -.5), (29.25, .95, .4)): blast(t_, g_, 1.6, .08, p_)
    zap(28.7, .3); zap(28.84, .25, .2); powerdown(29.95, 1.5, .6); [clonk(30.05 + i * .17, .3 - .02 * i) for i in range(7)]
    horn(31.6, .26, 1.2); creak(32.35, .5, .12); splash(32.5, .12); horn(33.5, .09, 1.0); splash(34.2, .12); splash(34.9, .08); thud(35.2, .6); buzz(35.22, 0, .2, .4)
    beepbeep(36.45, .16, 390, -.4); beepbeep(36.95, .15, 330, .4); beepbeep(37.45, .12, 440, 0); putt(37.3, .7, .14)
    [flap(38.2 + i * .103, .3) for i in range(6)]; ding(38.14, .16)
    tickup(39.6, 40.7, 26, .2, 1100); ding(40.72, .22)
    ignite(41.3, .8, .85, -.3, 1, 1.2); thud(42.02, .8); boom(42.02, .55, 1.4, 34); riser(43.6, 44.58, .45)
for A_ in (O.L, O.R, O.L2, O.R2):                                    # time stops: everything is cut dead
    for a, b in ((23.96, 24.0),): A_[int(a * SR):int(b * SR)] *= np.linspace(1, .35, int(b * SR) - int(a * SR))
duck(.72); save()
