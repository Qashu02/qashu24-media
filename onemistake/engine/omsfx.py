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
    if not os.path.exists(f"{PRJ}/audio/poptimes.json"): _ppop(t, g, pan)      # replaced by bubbles()
def _ppop(t, g=0.3, pan=0.0):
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
# ------------ funny cartoon sounds (owner 2026-12-24: the pop-up sound must be right and the effects must be fun)
SC = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26, 28, 31, 33, 36]
def swp(d, f): return 2 * np.pi * np.cumsum(f) / SR
PT = json.load(open(f"{PRJ}/audio/poptimes.json")) if os.path.exists(f"{PRJ}/audio/poptimes.json") else None
def plop(t, k=0, g=0.5, pan=0.0):
    """with poptimes.json (written by the scene) single plops are not placed by hand any more: bubbles() puts exactly one per group"""
    if PT is None: _plop(t, k, g, pan)
POK = []
def bubbles(g=.52, gap=1.5, skip=()):
    """ONE "pok" (cork, pok.wav: owner's choice 2026-12-25) when a group comes out, never two within gap seconds. Added after duck(), so it stays audible under the voice"""
    last = -9
    for v in PT or []:
        if v > -.12 and v - last >= gap and not any(a <= v <= b for a, b in skip): POK.append((max(.03, v + .02), g)); last = v
def _pok():
    x, _ = sf.read(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pok.wav"))
    for t, g in POK:
        i = int(t * SR); busy = GAIN[min(len(GAIN) - 1, i)] if GAIN is not None else 1.0; put(x * g * (.95 + .55 * (busy - .24) / .76), t)
GAIN = None
def _plop(t, k=0, g=0.5, pan=0.0):
    """round, wet 'POP!' of a thing jumping out of the paper; k = step on a happy scale, so a group of pop-ups plays a little run"""
    f0 = 300 * 2 ** (SC[k % len(SC)] / 12); d = 0.13; tt = Tt(d); u = tt / d; f = f0 * (1 + 2.4 * u ** 0.6); x = np.sin(swp(d, f)) * np.exp(-tt * 26) * np.clip(tt * 900, 0, 1); x += 0.35 * np.sin(2 * swp(d, f)) * np.exp(-tt * 40)
    c_ = bp(rng.standard_normal(len(tt)), 1200, 5200) * np.exp(-tt * 210) * 0.7; put((x + c_) * g, t, pan)
def boing(t, g=0.32, f0=125, d=0.75):
    if PT is not None and any(abs(v - t) < .45 for v in PT): return      # only the pok when something pops up
    """spring: big things that swing up"""
    tt = Tt(d); w = 11 + 16 * tt / d; f = f0 * (1 + 0.9 * np.exp(-tt * 3)) * (1 + 0.34 * np.exp(-tt * 3.2) * np.sin(2 * np.pi * np.cumsum(w) / SR)); ph = swp(d, f); put((np.sin(ph) + 0.55 * np.sin(2 * ph) + 0.4 * np.sin(3 * ph) + 0.22 * np.sin(5 * ph)) * np.exp(-tt * 4.6) * np.clip(tt * 300, 0, 1) * g * 0.7, t)
def slide(t, d, f0, f1, g=0.13):
    """slide whistle: diving into the map (down) and out of it (up)"""
    tt = Tt(d); u = tt / d; f = f0 * (f1 / f0) ** (u ** 1.15) * (1 + 0.012 * np.sin(2 * np.pi * 7 * tt)); x = np.sin(swp(d, f)) + 0.18 * np.sin(2 * swp(d, f)); n0 = bp(rng.standard_normal(len(tt)), 900, 3800) * 0.10; put((x + n0) * np.clip(tt * 40, 0, 1) * np.clip((d - tt) * 22, 0, 1) * g, t)
def splat(t, g=0.5):
    if PT is not None: return                                      # too close to the bubble sound
    tt = Tt(0.28); put((np.sin(swp(0.28, 150 * np.exp(-tt * 9) + 46)) * np.exp(-tt * 13) + lp(rng.standard_normal(len(tt)), 900) * np.exp(-tt * 38) * 0.6) * g, t)
def aooga(t, g=0.2):
    d = 0.95; tt = Tt(d); u = tt / d; f = np.interp(u, [0, .22, .5, .56, .8, 1], [150, 235, 420, 420, 250, 170]); ph = swp(d, f); x = np.tanh(2.2 * (np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.5 * np.sin(3 * ph) + 0.3 * np.sin(4 * ph))); put(lp(x, 2600) * np.clip(tt * 30, 0, 1) * np.clip((d - tt) * 10, 0, 1) * g, t)
def buzz(t, k=0, g=0.16, d=0.26): tt = Tt(d); f = 196 * 2 ** (k * 4 / 12); x = np.sign(np.sin(2 * np.pi * f * tt)) + np.sign(np.sin(2 * np.pi * f * 1.5 * tt)) * 0.6; put(lp(x, 2400) * np.clip(tt * 90, 0, 1) * np.clip((d - tt) * 40, 0, 1) * g, t)
def baa(t, f=430, g=0.14, d=0.62, pan=0.0):
    tt = Tt(d); w = 1 + 0.5 * np.sign(np.sin(2 * np.pi * 9.5 * tt)) * np.clip(tt * 6, 0, 1); ff = f * (1 - 0.16 * tt / d); x = 2 * ((np.cumsum(ff) / SR) % 1) - 1; put((bp(x, 700, 1500) * 1.4 + bp(x, 2100, 3100) * 0.7) * lp(w, 60) * np.clip(tt * 18, 0, 1) * np.clip((d - tt) * 9, 0, 1) * g, t, pan)
def beepbeep(t, g=0.13, f=370, pan=0.0):
    for k in (0, 0.2): tt = Tt(0.14); x = np.sign(np.sin(2 * np.pi * f * tt)) + np.sign(np.sin(2 * np.pi * f * 1.26 * tt)); put(lp(x, 2200) * np.clip(tt * 90, 0, 1) * np.clip((0.14 - tt) * 60, 0, 1) * g, t + k, pan)
def ring(t, d=0.6, g=0.1): tt = Tt(d); put((np.sin(2 * np.pi * 1180 * tt) + np.sin(2 * np.pi * 1480 * tt) + 0.4 * np.sin(2 * np.pi * 2960 * tt)) * (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 21 * tt))) * np.clip((d - tt) * 9, 0, 1) * g, t)
def scratch(t, g=0.3): tt = Tt(0.34); u = tt / 0.34; f = np.interp(u, [0, .35, .5, 1], [900, 3600, 700, 2600]); put((np.sin(swp(0.34, f)) * 0.5 + bp(rng.standard_normal(len(tt)), 700, 4200)) * np.abs(np.sin(np.pi * u * 2)) ** 0.5 * g, t)
def tada(t, g=0.12):
    for i, (dt, fs, d) in enumerate(((0, (392, 494, 587), 0.16), (0.17, (523, 659, 784, 1046), 0.95))):
        tt = Tt(d); x = sum(np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(4 * np.pi * f * tt) + 0.33 * np.sin(6 * np.pi * f * tt) for f in fs); put(lp(x, 4200) * np.clip(tt * 60, 0, 1) * np.exp(-tt * (2.6 if i else 5)) * np.clip((d - tt) * 14, 0, 1) * g * 0.5, t + dt)
def sadhorn(t, g=0.12):
    for i, f in enumerate((311, 294, 277, 262)): d = 0.2 if i < 3 else 0.7; tt = Tt(d); v = f * (1 + (0.02 * np.sin(2 * np.pi * 6 * tt) if i == 3 else 0)); ph = swp(d, v * np.ones(len(tt))); put(lp(np.tanh(1.8 * (np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.4 * np.sin(3 * ph))), 1500) * np.clip(tt * 40, 0, 1) * np.clip((d - tt) * 12, 0, 1) * g, t + i * 0.22)
def twinkle(t, g=0.08): [put(np.sin(2 * np.pi * f * Tt(0.7)) * np.exp(-Tt(0.7) * 7) * g, t + i * 0.055, -0.4 + i * 0.13) for i, f in enumerate((1046, 1318, 1568, 2093, 2637, 3136, 4186))]
def sip(t, g=0.12): tt = Tt(0.42); put(bp(rng.standard_normal(len(tt)), 1700, 5200) * (0.6 + 0.4 * np.sin(2 * np.pi * 27 * tt)) * np.sin(np.pi * tt / 0.42) * g, t)
def bark(t, g=0.2): tt = Tt(0.5); f = 95 + 30 * np.sin(np.pi * tt / 0.5); ph = swp(0.5, f); put(lp(np.tanh(3 * np.sin(ph) + rng.standard_normal(len(tt)) * 0.7), 900) * np.sin(np.pi * tt / 0.5) * g, t)       # small bear growl
def missl(a, b, g=0.07): tt = Tt(b - a); f = np.linspace(1500, 640, len(tt)); put((np.sin(swp(b - a, f)) * 0.5 + bp(rng.standard_normal(len(tt)), 400, 2200) * 0.4) * np.clip(tt * 4, 0, 1) * np.clip((b - a - tt) * 6, 0, 1) * g, a)
def crickets(a, b, g=0.05):
    k = a
    while k < b:
        for j in range(3): tt = Tt(0.028); put(np.sin(2 * np.pi * 4300 * tt) * np.sin(np.pi * tt / 0.028) * g, k + j * 0.042, 0.4)
        k += 0.42
def run_up(t, n, step=0.06, g=0.42, k0=0): [plop(t + i * step, k0 + i, g, -0.55 + 1.1 * ((i * 7) % n) / n) for i in range(n)]
def land(t):
    if PT is not None: slide(t - .22, .24, 1050, 420, .03); return
    slide(t - .22, .24, 1050, 420, .05); splat(t + .04, .30)          # arriving at a place
def flat(t): plop(t - .08, 0, .22)                                           # figures fold down
def pops(t, n, k0=0, step=.115): run_up(t, min(n, 7), step, .42, k0)          # clean single pops, never more than 7
def visit(a, n=7, k0=0): land(a); pops(a + .06, n, k0)
def duck(depth=0.30):
    """effects step back while the narrator speaks, and come up in the gaps"""
    import subprocess
    v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{PRJ}/audio/narration.m4a", "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout, np.float32); v = np.pad(v, (0, max(0, n - len(v))))[:n]
    h = SR // 100; m = n // h; e = np.sqrt((v[:m * h].reshape(m, h) ** 2).mean(1)); on = (e > 0.012).astype(float); on = np.array([on[max(0, i - 9):i + 6].max() for i in range(m)]); g = np.convolve(1 - (1 - depth) * on, np.ones(7) / 7, "same"); g[:3] = g[3]; g[-3:] = 1; global GAIN
    k = np.interp(np.arange(n), np.arange(m) * h + h / 2, g); GAIN = k; L[:] *= k; R[:] *= k
def save():
    _pok()
    mix = np.stack([L, R], 1); peak = np.abs(mix).max(); mix = mix * (0.98 / peak if peak > 0.98 else 1); sf.write(OUT, mix.astype(np.float32), SR); print("wrote", OUT, round(float(peak), 3))
