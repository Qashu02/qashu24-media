"""Real-world sound helpers (no music). Project sfx.py: from omsfx import *; ...; save().  usage: sfx.py <out.wav>"""
import json, os, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
PRJ, OUT = os.path.dirname(os.path.abspath(sys.argv[0])), sys.argv[1]
T = json.load(open(f"{PRJ}/audio/T.json"))
DUR = json.load(open(f"{PRJ}/audio/timing.json"))["segments"][-1]["end"] + json.load(open(f"{PRJ}/conf.json")).get("tail", 2.2)
SR = 48000; n = int(DUR * SR); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(17)
lp = lambda x, f: sosfilt(butter(4, f, "low", fs=SR, output="sos"), x)
hp = lambda x, f: sosfilt(butter(2, f, "high", fs=SR, output="sos"), x)
bp = lambda x, a, b: sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
Tt = lambda s: np.arange(int(s * SR)) / SR
def put(s, t, pan=0.0):
    i = int(t * SR); j = min(n, i + len(s))
    if i < 0 or i >= n: return
    L[i:j] += s[:j - i] * np.sqrt(.5 * (1 - pan)); R[i:j] += s[:j - i] * np.sqrt(.5 * (1 + pan))
def whoosh(t, d=0.55, g=0.09): tt = Tt(d); put(bp(rng.standard_normal(len(tt)), 300, 2500) * np.sin(np.pi * tt / d) ** 2 * g, t - d * 0.6)
def paper(a, b, g=0.07):
    tt = Tt(b - a); fl = (0.5 + 0.5 * np.sin(2 * np.pi * 9 * tt + 3 * np.sin(2 * np.pi * 1.3 * tt))) ** 2
    put(bp(rng.standard_normal(len(tt)), 1500, 6000) * fl * np.sin(np.pi * tt / (b - a)) * g, a)
def thud(t, g=0.4): tt = Tt(0.5); put((np.sin(2 * np.pi * 80 * tt) * np.exp(-tt * 14) + lp(rng.standard_normal(len(tt)), 900) * np.exp(-tt * 30) * 0.5) * g, t)
def pin_drop(t): tt = Tt(0.4); put(bp(rng.standard_normal(len(tt)), 400, 3000) * (tt / 0.4) ** 2 * 0.08, t - 0.42); thud(t, 0.42)
def boom(t, g=0.3, dur=2.0, f0=40):
    tt = Tt(dur); put((np.sin(2 * np.pi * (f0 + 50 * np.exp(-tt * 7)) * tt) * np.exp(-tt * 2.2) + lp(rng.standard_normal(len(tt)), 4000) * np.exp(-tt * 10) * 0.6) * g, t)
def click(t, g=0.18): tt = Tt(0.025); put(bp(rng.standard_normal(len(tt)), 900, 3200) * np.exp(-tt * 260) * g, t, -0.2)
def morse(a, b):
    k = a
    for sym in "-.-.--..-.--.-..-.-...-.--.-.--.." * 4:
        ln = 0.035 if sym == "." else 0.08
        click(k); click(k + ln, 0.1); k += ln + 0.04
        if k > b: break
def stamp(t, g=0.4): tt = Tt(0.3); put((np.sin(2 * np.pi * 95 * tt) * np.exp(-tt * 22) + lp(rng.standard_normal(len(tt)), 1500) * np.exp(-tt * 40) * 0.7) * g, t)
def snip(t): tt = Tt(0.07); [put(hp(rng.standard_normal(len(tt)), 2500) * np.exp(-tt * 90) * 0.22, t + d) for d in (0, 0.12)]
def boots(a, b, g=0.15, step=0.26):
    k = a
    while k < b: tt = Tt(0.1); put(lp(rng.standard_normal(len(tt)), 500) * np.exp(-tt * 45) * g, k, 0.2); k += step
def horn(t, g=0.07, d=1.2):
    tt = Tt(d); env = np.clip(tt * 8, 0, 1) * np.clip((d - tt) * 4, 0, 1)
    put((np.sign(np.sin(2 * np.pi * 110 * tt)) * 0.5 + np.sin(2 * np.pi * 165 * tt)) * env * g, t)
def crowd(a, b, g=0.05):
    tt = Tt(b - a); env = np.clip(tt * 3, 0, 1) * np.clip((b - a - tt) * 3, 0, 1)
    put(bp(rng.standard_normal(len(tt)), 250, 1600) * (0.7 + 0.3 * np.sin(2 * np.pi * 2.3 * tt)) * env * g, a)
def tick(t, g=0.15): tt = Tt(0.04); put(hp(rng.standard_normal(len(tt)), 3000) * np.exp(-tt * 120) * g, t)


def room(g=0.008): tt = Tt(DUR); put(bp(rng.standard_normal(len(tt)), 150, 900) * g, 0)
def cams(g=0.03):
    for k in json.load(open(f"{PRJ}/audio/camkeys.json")):
        if 0.5 < k < DUR - 0.5: tt = Tt(0.4); put(bp(rng.standard_normal(len(tt)), 500, 2600) * np.sin(np.pi * tt / 0.4) ** 2 * g, k - 0.35)
def pop(t, g=0.3, pan=0.0):
    """a paper figure folding up: short flutter, then a cardboard snap"""
    tt = Tt(0.14); put(bp(rng.standard_normal(len(tt)), 1800, 7000) * (tt / 0.14) ** 2 * g * 0.35, t, pan); tt = Tt(0.09); put((bp(rng.standard_normal(len(tt)), 700, 3800) * np.exp(-tt * 70) + np.sin(2 * np.pi * 240 * tt) * np.exp(-tt * 60) * 0.5) * g, t + 0.14, pan)
def unfold(t, d=0.6, g=0.12): paper(t, t + d, g); thud(t + d - 0.05, 0.3)
def engine_(a, b, g=0.06, f=31, fade=0.3):
    tt = Tt(b - a); ph = 2 * np.pi * np.cumsum(f * (1 + 0.05 * np.sin(2 * np.pi * 0.7 * tt))) / SR; x = np.maximum(0, np.sin(ph)) ** 6 + 0.6 * np.maximum(0, np.sin(ph * 0.5 + 1)) ** 8
    x = lp(x - x.mean(), 700) * 2 + lp(rng.standard_normal(len(tt)), 300) * 0.25; put(x * np.clip(tt / fade, 0, 1) * np.clip((b - a - tt) / fade, 0, 1) * g, a)
def screech(t, d=0.5, g=0.1): tt = Tt(d); put((np.sin(2 * np.pi * (1900 - 500 * tt / d) * tt + 3 * np.sin(2 * np.pi * 70 * tt)) * 0.6 + bp(rng.standard_normal(len(tt)), 1500, 3500)) * np.sin(np.pi * tt / d) ** 0.6 * g, t)
def fuse(a, b, g=0.05): tt = Tt(b - a); put(hp(rng.standard_normal(len(tt)), 4000) * (0.6 + 0.4 * rng.random(len(tt))) * g, a)
def clonk(t, g=0.35): tt = Tt(0.25); put((np.sin(2 * np.pi * 420 * tt) + 0.6 * np.sin(2 * np.pi * 910 * tt)) * np.exp(-tt * 28) * g, t)
def shot(t, g=0.5): tt = Tt(0.6); put(rng.standard_normal(len(tt)) * np.exp(-tt * 45) * g + lp(rng.standard_normal(len(tt)), 500) * np.exp(-tt * 9) * g * 0.9, t)
def debris(t, n_=14): [tick(t + rng.uniform(0.1, 1.4), rng.uniform(0.05, 0.16)) for _ in range(n_)]
def rustle(a, d, g=0.3, dens=170, lo=1400, hi=7500, pan=0.0, seed=None):
    """real stiff-paper sound: hundreds of tiny crackles that come in bunches + the body of a big sheet moving"""
    r = np.random.default_rng(seed if seed is not None else int(a * 1000)); m = int(d * SR); x = np.zeros(m); u = np.linspace(0, 1, m); env = np.sin(np.pi * u) ** 0.7
    bunch = np.interp(u, np.linspace(0, 1, 14), r.uniform(0.15, 1, 14))
    for _ in range(int(dens * d)):
        i = int(r.uniform(0, 1) * (m - 900)); L_ = int(r.uniform(60, 800)); f = r.uniform(1200, 6500); tt_ = np.arange(L_) / SR; x[i:i + L_] += (r.standard_normal(L_) * 0.6 + np.sin(2 * np.pi * f * tt_ + r.uniform(0, 6))) * np.exp(-tt_ * r.uniform(200, 900)) * r.uniform(0.2, 1) ** 2 * bunch[i]
    x = bp(x, lo, hi) * 1.6 + bp(r.standard_normal(m), 900, 4200) * bunch * 0.16 + lp(r.standard_normal(m), 260) * 0.5; put(x * env * g, a, pan)
def mapopen(a, d=0.5, g=0.55):
    """a big paper map folding open: two halves left and right, then both flap down flat"""
    rustle(a - 0.08, d + 0.12, g, pan=-0.45, seed=int(a * 100)); rustle(a - 0.05, d + 0.12, g, pan=0.45, seed=int(a * 100) + 1)
    for k, v in ((0.0, 1.0), (0.13, 0.35)): tt = Tt(0.22); put((lp(rng.standard_normal(len(tt)), 1300) * np.exp(-tt * 34) + bp(rng.standard_normal(len(tt)), 1500, 6000) * np.exp(-tt * 60) * 0.7 + np.sin(2 * np.pi * 95 * tt) * np.exp(-tt * 26) * 0.5) * g * v, a + d - 0.03 + k)
def mapclose(a, d=0.42, g=0.5): rustle(a, d, g, pan=-0.3, seed=int(a * 100) + 2); rustle(a, d, g * 0.8, pan=0.3, seed=int(a * 100) + 3); tt = Tt(0.25); put((lp(rng.standard_normal(len(tt)), 1100) * np.exp(-tt * 28) + np.sin(2 * np.pi * 80 * tt) * np.exp(-tt * 22) * 0.6) * g * 1.1, a + d - 0.03)
def save():
    mix = np.stack([L, R], 1); peak = np.abs(mix).max(); mix = mix * (0.98 / peak if peak > 0.98 else 1); sf.write(OUT, mix.astype(np.float32), SR); print("wrote", OUT, round(float(peak), 3))
