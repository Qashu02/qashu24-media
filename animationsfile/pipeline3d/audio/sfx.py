"""Sound design for the Judge Roy Bean short: no music, only real-world sounds, synthesized with the ANIMATIONSFILE kit's sound library.
Writes sfx.wav (stereo 44.1 kHz, 40 s)."""
import sys, numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/celkit')
from kit import sound as S
S.set_total(40.0)
SR = S.SR; N = S.N
rng = np.random.default_rng(21)
L = S.z(); R = S.z()

def put(x, t, g=1.0, pan=0.0):
    S.add(L, x, t, g*np.cos((pan+1)*np.pi/4)*1.41)
    S.add(R, x, t, g*np.sin((pan+1)*np.pi/4)*1.41)
F = lambda f: f/30.0
def noise(sec): return rng.standard_normal(int(sec*SR)).astype(np.float32)
def fade(x, a=0.3, b=0.3):
    n = len(x); e = np.ones(n, np.float32); ia, ib = int(a*SR), int(b*SR)
    if ia: e[:ia] = np.linspace(0, 1, ia)
    if ib: e[-ib:] = np.linspace(1, 0, ib)
    return x*e

def wind(sec, strength=1.0):
    n = noise(sec); t = np.arange(len(n))/SR
    lfo = 0.55 + 0.45*np.sin(2*np.pi*0.18*t + rng.uniform(0, 6))*np.sin(2*np.pi*0.07*t + 1)
    x = S.bp(n, 180, 1400)*lfo
    x += 0.4*S.bp(noise(sec), 900, 3200)*np.clip(lfo - 0.5, 0, 1)
    return fade(x*0.22*strength, 0.4, 0.4)
def room(sec):  # saloon room tone: low murmur + creaks
    x = S.lp(noise(sec), 450)*0.25
    t = np.arange(len(x))/SR
    x *= 0.7 + 0.3*np.sin(2*np.pi*0.4*t)
    return fade(x, 0.2, 0.2)
def murmur(sec, level=1.0):  # crowd of cowboys talking (band-limited noise with syllable rhythm)
    t = np.arange(int(sec*SR))/SR; x = np.zeros_like(t, dtype=np.float32)
    for k in range(4):
        syl = (np.sin(2*np.pi*(3.1 + k*0.7)*t + k)*0.5 + 0.5)**3
        x += S.bp(noise(sec), 250 + 90*k, 900 + 200*k)*syl
    return fade(x*0.12*level, 0.15, 0.25)
def caw():  # crow
    out = np.zeros(int(0.9*SR), np.float32)
    for k, st in enumerate([0.0, 0.42]):
        L0 = 0.3; t = np.arange(int(L0*SR))/SR
        f0 = 700 - 250*t/L0
        s = np.sign(np.sin(2*np.pi*np.cumsum(f0)/SR))*0.5 + np.sin(2*np.pi*np.cumsum(f0*2.02)/SR)*0.3
        s = S.bp(s.astype(np.float32) + 0.4*noise(L0), 500, 3000)*S.env(L0, 0.02, 0.2, 0.4, 0.08)
        i = int(st*SR); out[i:i+len(s)] += s*0.5
    return out
def boot():
    t = np.arange(int(0.14*SR))/SR
    return (S.lp(noise(0.14), 900)*np.exp(-t*40) + 0.6*np.sin(2*np.pi*95*t)*np.exp(-t*30)).astype(np.float32)
def spur():
    t = np.arange(int(0.25*SR))/SR
    return (sum(np.sin(2*np.pi*f*t) for f in (3200, 4150, 5230))*np.exp(-t*18)*0.12).astype(np.float32)
def wood_slam(big=1.0):  # pistol butt on the bar = gavel
    t = np.arange(int(0.6*SR))/SR
    body = np.sin(2*np.pi*(120 - 50*t)*t)*np.exp(-t*12)
    crack = S.hp(noise(0.6), 1500)*np.exp(-t*60)
    metal = sum(np.sin(2*np.pi*f*t) for f in (1830, 2470))*np.exp(-t*25)*0.25
    return ((body*0.9 + crack*0.8 + metal)*big).astype(np.float32)
def door_creak(L0=0.5):
    t = np.arange(int(L0*SR))/SR
    f0 = 380 + 120*np.sin(2*np.pi*1.6*t)
    s = np.sign(np.sin(2*np.pi*np.cumsum(f0)/SR))*np.exp(-((t - L0/2)/(L0/2.5))**2)
    return S.bp(s.astype(np.float32), 300, 2500)*0.18
def clack():
    t = np.arange(int(0.12*SR))/SR
    return (S.bp(noise(0.12), 600, 2500)*np.exp(-t*50)*0.6).astype(np.float32)
def ding():  # cash bell
    t = np.arange(int(1.4*SR))/SR
    return (sum(a*np.sin(2*np.pi*f*t) for f, a in ((2093, 1), (2637, 0.5), (4186, 0.3)))*np.exp(-t*3.5)*0.25).astype(np.float32)
def paper(L0=0.5):
    return S.bp(noise(L0), 2000, 8000)*S.env(L0, 0.02, 0.15, 0.3, 0.15)*0.35
def bigwind(sec): return wind(sec, 2.2)
def fall_whistle(L0=0.9):
    t = np.arange(int(L0*SR))/SR
    f0 = 1800 - 1200*t/L0
    return (np.sin(2*np.pi*np.cumsum(f0)/SR)*S.env(L0, 0.05, 1, 1, 0.2)*0.12).astype(np.float32)
def crickets(sec):
    t = np.arange(int(sec*SR))/SR
    chirp = (np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t) > 0.3)*((t*2.2) % 1 < 0.35)).astype(np.float32)
    return fade(chirp*0.07, 0.2, 0.3)
def growl(L0=1.0):
    t = np.arange(int(L0*SR))/SR
    f0 = 70 + 10*np.sin(2*np.pi*6*t)
    s = np.sign(np.sin(2*np.pi*np.cumsum(f0)/SR)).astype(np.float32)
    return S.lp(s + 0.6*noise(L0), 600)*S.env(L0, 0.08, 0.5, 0.7, 0.3)*0.35
def glug():
    out = np.zeros(int(0.9*SR), np.float32)
    for k in range(4):
        b = S.gulp() if hasattr(S, 'gulp') else np.zeros(1)
        i = int(k*0.2*SR); out[i:i+len(b)] += b[:len(out)-i]*0.8
    return out
def scratch(L0=1.0):  # pen on paper
    t = np.arange(int(L0*SR))/SR
    strokes = (np.sin(2*np.pi*5*t) > 0).astype(np.float32)
    return S.bp(noise(L0), 2500, 7000)*strokes*0.12
def chug(sec, rate0, rate1):
    out = np.zeros(int(sec*SR), np.float32); t = 0.0
    while t < sec:
        r = rate0 + (rate1 - rate0)*t/sec
        b = S.lp(noise(0.18), 1200)*S.env(0.18, 0.005, 0.08, 0, 0.05)
        i = int(t*SR); out[i:i+len(b)] += b[:len(out)-i]*0.5
        t += 1.0/max(r, 0.5)
    return out
def whistle(L0=1.4):
    t = np.arange(int(L0*SR))/SR
    s = sum(np.sin(2*np.pi*f*t) for f in (440, 554, 659))*S.env(L0, 0.08, 1, 1, 0.3)
    s += 0.3*S.bp(noise(L0), 400, 2000)*S.env(L0, 0.08, 1, 1, 0.3)
    return (s*0.12).astype(np.float32)
def brakes(L0=1.2):
    t = np.arange(int(L0*SR))/SR
    s = np.sin(2*np.pi*np.cumsum(2400 + 300*np.sin(2*np.pi*7*t))/SR)*S.env(L0, 0.1, 1, 0.8, 0.4)
    return (s*0.06 + S.bp(noise(L0), 2000, 6000)*0.05*S.env(L0, 0.1, 1, 0.8, 0.4)).astype(np.float32)
def hiss(L0=1.0): return S.hp(noise(L0), 2500)*S.env(L0, 0.02, 0.6, 0.3, 0.3)*0.2

# ---------------- timeline (frames from the shot list) ----------------
put(wind(10.0), 0, 1.0, -0.2)                      # canyon + town exterior
put(caw(), 0.35, 0.55, 0.5)                         # hook
put(S.whoosh(0.4), F(52), 0.5)                      # snap push
put(paper(0.6), F(58), 0.8, 0.2)                     # bills out
put(ding(), F(96), 0.55, 0.1)                       # "forty dollars!"
put(S.whoosh(0.5), F(110), 0.45, -0.3)              # cut to aerial
for k, fr in enumerate(range(168, 210, 9)):         # boots + spurs on the porch
    put(boot(), F(fr), 0.6, -0.2 + 0.1*k); put(spur(), F(fr) + 0.02, 0.5, 0.2)
put(room(23.0), F(300), 1.0)                        # saloon room tone (interior scenes)
put(murmur(1.4), F(312), 0.8, 0.0)
put(S.whoosh(0.45), F(296), 0.7)                    # whip through the doors
put(door_creak(), F(305), 0.9, -0.4); put(clack(), F(318), 0.6, 0.3); put(clack(), F(326), 0.4, -0.3)
put(wood_slam(), F(346), 1.0)                       # pistol gavel
put(S.thud() if hasattr(S, 'thud') else wood_slam(0.3), F(392), 0.5)  # book
put(bigwind(5.2), F(430), 0.9, 0.0)                 # bridge + canyon
put(S.whoosh(0.35, up=True), F(498), 0.7, 0.3)      # cap flies off
put(fall_whistle(0.9), F(506), 0.8)
put(caw(), F(545), 0.4, -0.5)
put(paper(0.5), F(578), 0.7)                        # bills found
put(murmur(2.8), F(612), 0.7)
put(wood_slam(1.15), F(640), 1.0)                   # Guilty!
put(murmur(1.5, 1.6), F(645), 0.9, 0.2)             # gasp / reaction
put(paper(0.6), F(697), 0.8); put(ding(), F(712), 0.5)
put(crickets(1.8), F(748), 0.8, 0.3)                # awkward silence
put(growl(1.1), F(818), 0.7, -0.2)                  # bear
put(glug(), F(856), 0.8, -0.1)
put(murmur(1.2), F(875), 0.5)
put(wind(3.2), F(900), 0.8)                         # exterior sign
put(S.heartbeat() if hasattr(S, 'heartbeat') else boot(), F(960), 0.6)
put(S.heartbeat() if hasattr(S, 'heartbeat') else boot(), F(985), 0.6)
put(scratch(1.2), F(1025), 0.9, 0.2)                # writing to Lillie
put(S.whoosh(0.4), F(1062), 0.7)
put(wind(3.6), F(1065), 0.9)
put(chug(1.9, 6, 2.5), F(1108), 1.0, 0.3)          # train rolls in
put(whistle(1.3), F(1112), 0.8, 0.4)
put(brakes(1.2), F(1140), 0.8, 0.2)
put(hiss(1.2), F(1160), 0.8, 0.3)
put(wind(1.6), F(1152), 1.0, -0.1)

mix = np.stack([L, R], 1)
mix /= np.max(np.abs(mix)) + 1e-9
sf.write('/home/claude/bean/sfx.wav', mix*0.9, SR)
print('ok')
