"""Night Over Iran: every plane, launch, falling bomb and blast is heard at its moment. Short effects, no bed, no music."""
import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
import omsfx as O
from omsfx import *
from scipy.signal import fftconvolve
O._under_voice.__defaults__ = (.92,)
env = lambda m, pts: np.interp(np.linspace(0, 1, m), [p[0] for p in pts], [p[1] for p in pts])
def ir(d=1.6, f=2600, s=3): r = np.random.default_rng(s); m = int(d * SR); x = r.standard_normal(m) * np.exp(-np.arange(m) / SR * 4.2 / d); x = lp(x, f); return x / np.sqrt((x ** 2).sum())
IR = ir()
def pan_put(x, t, p0=0., p1=None):
    p = np.linspace(p0, p0 if p1 is None else p1, len(x)); i = int(t * SR); j = min(n, i + len(x))
    if i < 0: x = x[-i:]; p = p[-i:]; i = 0
    O.L[i:j] += (x * np.sqrt(.5 * (1 - p)))[:j - i]; O.R[i:j] += (x * np.sqrt(.5 * (1 + p)))[:j - i]
def norm(x, g): return x / (np.abs(x).max() + 1e-9) * g
def jet(t, d=1.5, g=.6, p=(-.8, .8), at=.35, low=1., whine=.12):
    """fast jet: rising hiss, tearing roar at the pass, deep crackling tail with falling pitch"""
    m = int(d * SR); tt = np.arange(m) / SR; u = tt / d; a = env(m, [(0, 0), (at * .6, .22), (at, 1), (at + .1, .85), (.75, .3), (1, 0)]); w = nz(m)
    hi = bp(w, 1400, 7000) * env(m, [(0, .7), (at, 1), (at + .15, .25), (1, .04)]); mi = bp(w, 180, 1300) * env(m, [(0, .3), (at, 1), (1, .8)]) * 1.7; lo = lp(nz(m), 150) * env(m, [(0, .1), (at, .9), (.7, 1), (1, .5)]) * 4.2 * low
    cr = np.maximum(0, lp(nz(m), 900)) ** 2 * bp(nz(m), 300, 2500) * env(m, [(0, 0), (at, .8), (.6, 1), (1, .3)]) * 9; f = 1900 * (1 - .42 / (1 + np.exp(-(u - at) * 26))); wh = np.sin(swp(d, f)) * env(m, [(0, .6), (at, 1), (at + .12, .1), (1, 0)]) * whine * 3
    pan_put(norm(np.tanh((hi + mi + lo + cr + wh) * a * .9), g), t, *p)
def blast(t, g=.8, d=2.0, far=0., p=0., deep=1.):
    """explosion: crack, body, sub drop, rolling echo; far = 0 near .. 1 distant"""
    m = int(d * SR); tt = np.arange(m) / SR; x = bp(nz(m), 900, 8000) * np.exp(-tt * 42) * 1.5 * (1 - far) + lp(nz(m), 1500 - 1000 * far) * np.exp(-tt * (7 - 3 * far)) * 2.1 + lp(nz(m), 200) * np.exp(-tt * 2.6) * 4.6 * deep + np.sin(swp(d, 30 + 95 * np.exp(-tt * 10))) * np.exp(-tt * 3.4) * 1.5 * deep
    x *= np.clip(tt * (900 if far < .5 else 90), 0, 1); x = np.tanh(x * 1.25); y = fftconvolve(x, IR)[:m]; y = y / np.abs(y).max(); x = x / np.abs(x).max() + y * (.35 + .5 * far); pan_put(norm(x * np.clip((d - tt) * 3, 0, 1), g), t, p)
    if far < .4:
        for i in range(9): hit(t + .35 + rng.uniform(0, .9), g * rng.uniform(.04, .11), rng.uniform(160, 500), 1.3)
def ignite(t, d=1.6, g=.6, p=0., up=1., lowg=1.):
    """rocket motor lights: crack, then a tearing roar that leaves"""
    m = int(d * SR); tt = np.arange(m) / SR; w = nz(m); a = env(m, [(0, 0), (.02, 1), (.12, .75), (.3, 1), (.7, .55), (1, 0)]); k = np.maximum(0, lp(nz(m), 1200)) ** 1.5 * 3.5 + .5
    x = (bp(w, 250, 2400) * k * 1.5 + bp(w, 2400, 7500) * env(m, [(0, .9), (.4, .5), (1, .1)]) * .6 + lp(nz(m), 140) * 4.4 * lowg) * a + bp(nz(m), 800, 7000) * np.exp(-tt * 40) * 1.2; pan_put(norm(np.tanh(x), g), t, p)
def zoom(t, d=.55, g=.4, p=(0, 0)):
    """small fast missile"""
    m = int(d * SR); u = np.linspace(0, 1, m); w = nz(m); x = bp(w, 900, 5200) * env(m, [(0, 0), (.06, 1), (.4, .6), (1, 0)]) + np.sin(swp(d, 500 + 1100 * u)) * .12 * (1 - u); pan_put(norm(x, g), t, *p)
def whistle(a, b, g=.3, f0=2300, f1=620, p=0.):
    m = int((b - a) * SR); u = np.linspace(0, 1, m); tt = np.arange(m) / SR; f = f0 * (f1 / f0) ** (u ** 1.1) * (1 + .006 * np.sin(2 * np.pi * 7 * tt)); ph = 2 * np.pi * np.cumsum(f) / SR; x = (np.sin(ph) + .3 * np.sin(2 * ph) + .5 * bp(nz(m), 700, 3200)) * (.2 + .8 * u ** 1.3) * np.clip(tt * 15, 0, 1) * np.clip((b - a - tt) * 70, 0, 1); pan_put(norm(x, g), a, p)
def props(a, d, g=.4):
    m = int(d * SR); tt = np.arange(m) / SR; x = sum((2 * ((tt * f) % 1) - 1) * w for f, w in ((68, 1), (68.9, .9), (136.5, .5), (34.2, .7))); x = lp(x, 1100) * (1 + .35 * np.sin(2 * np.pi * 17 * tt)) + bp(nz(m), 200, 1500) * .5; pan_put(norm(x * env(m, [(0, 0), (.15, .9), (.6, 1), (1, 0)]), g), a, .3, -.3)
def siren(a, d, g=.2):
    m = int(d * SR); tt = np.arange(m) / SR; f = 330 + 230 * np.sin(np.pi * np.clip(tt / d, 0, 1)) ** .8; ph = 2 * np.pi * np.cumsum(f) / SR; x = np.tanh(1.6 * (np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3 * ph))); x = lp(x, 2200); x = x + fftconvolve(x, IR)[:m] * .5; pan_put(norm(x * np.clip(tt * 5, 0, 1) * np.clip((d - tt) * 3.5, 0, 1), g), a, .2)
def flak(a, b, g=.2, step=.1):
    k = a; i = 0
    while k < b: m = int(.16 * SR); tt = np.arange(m) / SR; pan_put(norm(lp(nz(m), 1700) * np.exp(-tt * 38) + np.sin(2 * np.pi * 95 * tt) * np.exp(-tt * 30) * .8, g * rng.uniform(.7, 1)), k, -.5 + .9 * (i % 3) / 2); k += step * rng.uniform(.9, 1.2); i += 1
def wind(a, d, g=.06): m = int(d * SR); pan_put(norm(bp(nz(m), 250, 900) * np.sin(np.pi * np.linspace(0, 1, m)) ** 1.5, g), a, -.3, .3)
with act():
    # 1-2 Tehran
    jet(0.0, 1.45, .95, (-.2, .1), .12, 1.2); blast(1.0, .5, 1.3, .7, .5); blast(1.28, .45, 1.2, .75, -.5); flak(.55, 1.5, .13)
    for t_, g_, p_ in ((1.68, .8, -.5), (1.95, .55, .2), (2.25, .8, .6), (2.72, .95, -.1), (3.02, .6, .4), (3.3, .75, -.6)): blast(t_, g_, 1.7, .5, p_)
    flak(1.75, 3.5, .15, .09); siren(1.7, 1.9, .16)
    # 3 map
    whoosh(3.78, .6, .16); jet(4.1, 1.3, .32, (.7, -.2), .4, .6); jet(4.7, 1.5, .32, (-.8, .3), .4, .6); thud(6.3, .22)
    # 4 carrier
    jet(6.72, 1.45, .95, (.1, -.3), .36, 1.5, .05); clonk(7.1, .4); metal(7.12, .25, 260); m_ = int(.9 * SR); pan_put(norm(hp(nz(m_), 2500) * env(m_, [(0, 0), (.05, 1), (1, 0)]), .25), 7.1, .3)
    jet(7.93, 1.0, 1.0, (.3, -.8), .42, 1.4)
    # 5 tomahawk
    clonk(8.9, .3); ignite(8.95, .95, .9, -.1, 1, 1.3); jet(9.72, 1.0, .7, (-.7, .8), .35, .6, .5)
    # 6 formation
    jet(10.62, 1.5, .8, (.6, -.7), .5, 1.1); jet(11.5, 1.35, .6, (.7, -.5), .45, 1); jet(12.66, 1.5, .75, (-.6, .6), .3, 1.2); jet(13.75, 1.35, .6, (-.2, .9), .45, 1.1)
    # 7 B-1
    jet(14.98, 2.1, .9, (-.6, .5), .42, 1.9, .03); clonk(15.5, .3); metal(15.52, .22, 180); metal(15.95, .2, 210)
    for i in range(6): clonk(16.0 + i * .13, .26 - .02 * i)
    whistle(16.3, 18.04, .42); whistle(16.75, 18.04, .22, 2600, 760, .5)
    # 8 hits
    for t_, g_, p_ in ((18.06, 1.0, -.5), (18.34, .9, .5), (18.72, 1.0, 0), (19.15, .85, .6)): blast(t_, g_, 1.7, .05, p_)
    for t_, g_, p_ in ((19.8, .8, -.3), (20.05, .8, .4), (20.3, .9, 0)): blast(t_, g_, 1.5, .5, p_)
    for i in range(13): blast(20.58 + i * .105, .34 if i > 1 else .5, .7, .35, -.6 + 1.2 * ((i * 5) % 13) / 12, .6)
    # 9 MOAB
    props(22.36, 1.55, .5); metal(23.3, .3, 150); clonk(23.48, .4); paper(23.42, 23.8, .3); thud(23.62, .4); whistle(23.85, 25.86, .55, 1900, 360); jet(23.85, 1.1, .3, (-.5, .5), .5, .5)
    blast(25.88, 1.25, 3.0, .0, 0, 1.6); blast(25.95, .9, 2.6, .8, .2, 1.8); m_ = int(1.1 * SR); pan_put(norm(lp(nz(m_), 500) * env(m_, [(0, 0), (.3, 1), (1, 0)]), .7), 26.05, -.6, .6)
    # 10 missiles and interceptors
    clonk(27.2, .25); ignite(27.42, 1.5, .95, 0, 1, 1.5); ignite(27.68, 1.3, .55, -.5); ignite(27.9, 1.3, .55, .5); ignite(28.12, 1.3, .45, -.7); jet(28.4, 1.8, .75, (-.2, .3), .3, 1.5, .02); siren(30.1, 1.5, .15)
    for a_, p_ in ((30.2, -.7), (30.45, .6), (30.7, -.2), (30.95, .8)): ignite(a_, .9, .6, p_, 1, .5); zoom(a_ + .15, .7, .3, (p_, p_ * .3))
    for b_, p_ in ((31.42, -.4), (31.78, .4), (32.1, 0), (32.3, .6)): blast(b_, .85, 1.3, .25, p_, .8)
    # 11 quiet: swing and a little wind
    wind(32.9, 3.0, .07)
    for k in (33.3, 34.62, 35.9): creak(k, .42, .07)
    hit(34.1, .08, 300, 1.2); hit(34.35, .05, 420, 1.2)
    # 12 podium
    thud(36.3, .25); thud(38.41, .3); ping(38.42, .05, 520)
    # 13 Hormuz
    horn(40.05, .22, 1.1); splash(40.9, .16); splash(42.0, .12); zoom(41.5, 1.3, .35, (.9, .3)); ignite(42.5, 1.14, .75, .4, 1, 1.0)
for A in (O.L, O.R, O.L2, O.R2): A[int(43.63 * SR):] *= np.exp(-np.arange(len(A) - int(43.63 * SR)) / SR * 60)      # time stops: hard cut
with act(): thud(43.72, .55); boom(43.72, .5, 1.3, 38)
duck(.72); save()
