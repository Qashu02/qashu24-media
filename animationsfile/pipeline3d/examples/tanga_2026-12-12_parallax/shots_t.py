import sys, json, math
sys.path.insert(0, "/home/claude/tanga"); sys.path.insert(0, "/home/claude/work")
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from engine import *
from scenes_t import *
from cast_t import *

ENV = json.load(open("/home/claude/tanga/env.json"))
TOTAL = json.load(open("/home/claude/tanga/dur.json"))["frames"]
LF = json.load(open("/home/claude/tanga/lines_f.json"))

def mouth(who, f, rest="closed"):
    e = ENV[who]; v = e[f] if f < len(e) else 0
    if v < 0.12: return rest
    ph = (f // 3) % 3
    if v > 0.9: return ["wide", "talk", "o"][ph]
    return ["talk", "wide", "talk"][ph] if v > 0.45 else ["talk", "closed", "o"][ph]
def blink(f, off=0): return ((f + off) % 97) < 3
def st(expr="smug", m="closed", aF="down", aB="down", f=0, off=0, **kw):
    e = "closed" if blink(f, off) and expr not in ("shock", "closed") else expr
    d = dict(expr=e, mouth=m, armF=aF, armB=aB); d.update(kw); return d
def breathe(f, amp=6, per=48, off=0): return amp*math.sin((f + off)/per*2*math.pi)
def C(x, y, z, zoom=1.0, roll=0.0): return dict(x=x, y=y, z=z, zoom=zoom, roll=roll)
def mv(a, b, t, kind="io"): return lerp_cam(a, b, ease(t, kind))
def ch(c, s_, x, y, z, s=1.0, **kw):
    d = char_layer(c, s_, x, y, z, s); d.update(kw); return d
def walk(f, k=0, sp=2.4): return round(math.sin(f/sp + k), 1)

def lumps(w, h, expr):
    return "".join(shape(ellipse_pts(x*w, y*h, r, r*0.8, 10), "#f07a7a", 3, INK, 0.3, 1) + glint(x*w - r*0.3, y*h - r*0.3, 4) for x, y, r in ((40, -96, 26), (78, 14, 22), (-30, 70, 24), (10, -150, 20), (-70, -40, 18)))
AITKEN_S = dict(AITKEN, name="aitken_s", extra_head=lumps)
SIGNAL_S = dict(SIGNAL, name="signal_s", extra_head=lumps)
LETTOW_S = dict(LETTOW, name="lettow_s", extra_head=lambda w, h, e: shape(ellipse_pts(70*w, 10*h, 26, 22, 10), "#f07a7a", 3, INK, 0.3, 1))

# ---------------- bees (screen-space overlay)
def _bee_img(sz=64):
    im = Image.new("RGBA", (sz*2, sz*2), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = sz
    d.ellipse((c - sz*0.55, c - sz*0.95, c + sz*0.1, c - sz*0.25), fill=(235, 245, 255, 200), outline=(30, 20, 10, 255), width=3)
    d.ellipse((c - sz*0.05, c - sz*0.9, c + sz*0.6, c - sz*0.3), fill=(235, 245, 255, 200), outline=(30, 20, 10, 255), width=3)
    d.ellipse((c - sz*0.7, c - sz*0.38, c + sz*0.7, c + sz*0.38), fill=(246, 196, 40, 255), outline=(26, 14, 6, 255), width=5)
    for x in (-0.3, 0.05, 0.38): d.rectangle((c + sz*x - sz*0.08, c - sz*0.34, c + sz*x + sz*0.08, c + sz*0.34), fill=(26, 14, 6, 255))
    d.ellipse((c + sz*0.45, c - sz*0.12, c + sz*0.6, c + sz*0.05), fill=(255, 255, 255, 255))
    return im
BEE = _bee_img()
def swarm(img, f, n, cx, cy, rx, ry, size=1.0, seed_=1, drift=(0, 0), t=0):
    rr = np.random.default_rng(seed_); ph = rr.uniform(0, 6.28, (n, 4)); sp = rr.uniform(0.6, 1.6, n)
    for i in range(n):
        x = cx + rx*math.sin(f*0.21*sp[i] + ph[i, 0])*math.cos(f*0.07 + ph[i, 1]) + drift[0]*t
        y = cy + ry*math.sin(f*0.17*sp[i] + ph[i, 2]) + drift[1]*t
        s = size*(0.55 + 0.45*((i*37) % 10)/10)
        b = BEE.resize((max(4, int(128*s)), max(4, int(128*s))), Image.BILINEAR)
        if (f + i) % 2: b = b.transpose(Image.FLIP_LEFT_RIGHT)
        img.alpha_composite(b, (int(x - b.width/2), int(y - b.height/2))) if 0 <= x - b.width/2 and x + b.width/2 < W and 0 <= y - b.height/2 and y + b.height/2 < H else None
    return img
def shake(f, a=10): return (a*math.sin(f*2.1), a*math.cos(f*2.7))

# ---------------- sets
DECK = ship_deck(); COAST = coast_wide(); BEACH = beach(); BUSH = bush(); BUSHS = bush("bus", smokey=True); ST = street()

# ---------------- shots
def deck_sulk(f, t):   # L1: slow lateral dolly from the shore to sulking, stung Aitken at the rail
    lay = DECK + [ch(AITKEN_S, st("sad", "frown", "chest", "down", f, gaze=(-1, 0.2), flip=True), 300, 0, 1250)]
    return lay, mv(C(-450, -900, 100, 1.0), C(220, -960, 520, 1.0), t, "io"), None

EYE = (0, 0)
def dive_cu_cam(t): return mv(C(220, -960, 520, 1.0), C(330, -1000, 700, 1.0), t, "in")
def deck_eye(f, t):    # L2 start: snap push into his eye
    lay = DECK + [ch(AITKEN_S, st("sad", "frown", "chest", "down", f, gaze=(-1, 0), flip=True), 300, 0, 1250)]
    return lay, dive_cu_cam(1.0), ("divein", t)

def coast(f, t):       # past opens out of the pupil: crane down over the fleet off Tanga
    return COAST, mv(C(0, -4200, -2500, 1.0), C(-300, -1800, -600, 1.0), t, "out"), ("irisopen", min(1, t*2.2))

def land(f, t):        # L3: Aitken wades ashore, low angle tracking, soldiers behind
    x = -500 + t*500
    lay = BEACH + [ch(TOMMY, st("smug", "closed", "hold", "down", f, walk=walk(f, 1)), x - 900, 0, 1700), ch(SEPOY, st("smug", "closed", "hold", "down", f, walk=walk(f, 2)), x + 900, 0, 1800),
                   ch(AITKEN, st("smug", "smirk", "point", "down", f, walk=walk(f)), x, 0, 1200)]
    return lay, mv(C(x + 100, -500, 150, 1.0, 2), C(x + 100, -650, 250, 1.0, 0), t, "lin"), None

def tea(f, t):         # L4: Aitken boasts (lip-sync), teacup, snap push then hold
    lay = BEACH + [ch(TOMMY2, st("smug", "closed", "hold", "down", f, flip=True), 900, 0, 1900), ch(AITKEN, st("smug", mouth("A", f, "smirk"), "hold", "hip", f, gaze=(1, -0.2), bob=breathe(f, 5, 12)), 0, 0, 1150)]
    return lay, mv(C(60, -800, 200, 1.0), C(90, -930, 600, 1.0), min(1, t*3), "out"), None

def march(f, t):       # L5a: tiny column marching into the big trees, slow crane down
    lay = BUSH + [ch([TOMMY, SEPOY, TOMMY2][k % 3], st("smug", "closed", "hold", "down", f, walk=walk(f, k)), -1600 + k*420 + t*500, 0, 2300 + (k % 2)*200, 1.0) for k in range(7)]
    return lay, mv(C(0, -2600, -400, 1.0), C(0, -1500, -150, 1.0), t, "out"), None

def lettow_wait(f, t):  # L5b: pan from the column to Lettow-Vorbeck waiting with askaris
    lay = BUSH + [ch(SEPOY, st("smug", "closed", "hold", "down", f, walk=walk(f)), -1000 + t*200, 0, 1500),
                  ch(ASKARI, st("smug", "closed", "hold", "down", f, flip=True), 400, 0, 1550), ch(ASKARI, st("anger", "closed", "bent", "down", f, flip=True, off=20), 1700, 0, 1650),
                  ch(LETTOW, st("smug", "smirk", "chin", "down", f, flip=True, gaze=(-1, 0)), 1000, 0, 1150), fg_leaves(700, "fgl", -1)]
    lay[-1]["dx"] = 2100; lay[-1]["dy"] = -100
    return lay, mv(C(-900, -800, 150, 1.0), C(900, -900, 380, 1.0), t, "io"), None

def tiltup(f, t):      # L6a: from the sepoy's face tilt up to the trees with hives
    lay = BUSH + [ch(SEPOY, st("worry", "closed", "hold", "down", f, gaze=(0.4, -1)), -300, 0, 1150)]
    return lay, mv(C(-220, -930, 600, 1.0), C(-500, -2400, 100, 1.0), t, "io"), None

def hive_cu(f, t):     # L6b: big log hive, a few bees peek out
    lay = BUSH[:2] + [big_hive(900)]
    return lay, mv(C(150, -500, -250, 1.0), C(250, -520, -100, 1.0), t, "lin"), ("bees", 4, 0.72, 0.5, 80, 60, 0.8)

def fire(f, t):        # L7a: askari fires, flash + smoke, snap
    fl = f % 6 < 3
    lay = BUSHS + [ch(ASKARI, st("anger", "closed", "point", "point", f, flip=True), 400, 0, 1150), fg_leaves(700, "fgl", 1)]
    lay[-1]["dx"] = -1600; lay[-1]["dy"] = -200
    if fl: lay.append(L("flash", flash(0, 0, 1.4), (-50, -300, 600, 600), 1100, dx=-1100 + 400 - 520, dy=-640))
    return lay, mv(C(0, -800, 250, 1.0, -3), C(-80, -820, 360, 1.0, -3), t, "out"), None

def hive_wake(f, t):   # L7b: slow creeping push on the hive, bees pour out
    lay = BUSHS[:2] + [big_hive(900, "bh2")]
    return lay, mv(C(250, -500, -100, 1.0), C(400, -500, 150, 1.0), t, "lin"), ("bees", int(8 + t*50), 0.72 + t*0.05, 0.5, 150 + t*500, 100 + t*500, 0.9)

def shout(f, t):       # L8: signaller yells (lip-sync), arms flailing, dutch + shake
    sx, sy = shake(f, 14)
    lay = BUSHS + [ch(SIGNAL, st("shock", mouth("S", f, "o"), "up2" if f % 8 < 4 else "upF", "upB", f, bob=sy), 0, 0, 1150)]
    return lay, mv(C(sx, -870, 450, 1.0, 6), C(sx + 30, -900, 560, 1.0, 8), t, "out"), ("bees", 26, 0.5, 0.35, 520, 420, 1.1)

def rout(f, t):        # L9: speed-ramp tracking, soldiers flee at camera, rifles dropped, swarm chases
    x0 = 400 - t*1400
    lay = BUSHS + [ch(TOMMY, st("shock", "o", "up2", "upB", f, walk=walk(f, 0, 1.6), flip=True), x0, 0, 1300),
                   ch(SEPOY, st("shock", "closed", "upF", "down", f, walk=walk(f, 1, 1.6), flip=True), x0 + 700, 0, 1550),
                   ch(TOMMY2, st("shock", "o", "up2", "down", f, walk=walk(f, 2, 1.6), flip=True), x0 + 1300, 0, 1800)]
    k = ease(t, "in") if t < 0.5 else 0.125 + (t - 0.5)*1.75
    return lay, mv(C(x0 + 500, -700, 150, 1.0), C(x0 + 300, -720, 200, 1.0), min(1, k), "lin"), ("bees", 60, 0.75, 0.4, 500, 500, 0.8)

def stung(f, t):       # L10: the signaller's lumpy face, slow push, comic
    lay = BUSH + [ch(SIGNAL_S, st("sad", "frown", "chest", "down", f, gaze=(0.3, 0.4)), 0, 0, 1150)]
    return lay, mv(C(60, -900, 450, 1.0), C(80, -960, 640, 1.0), t, "lin"), ("bees", 6, 0.5, 0.3, 420, 200, 1.0)

def deck_out(f, t):    # memory ends: pull back out of Aitken's eye to the deck, he winces
    lay = DECK + [ch(AITKEN_S, st("closed" if t > 0.6 else "worry", "frown", "chest", "down", f, gaze=(-1, 0), flip=True), 300, 0, 1250)]
    return lay, mv(C(330, -1000, 700, 1.0), C(250, -960, 420, 1.0), t, "out"), ("diveout", t)

def news(f, t):        # L11: London newsstand, paper slides into the lens with the gent behind
    lay = ST + [newsstand(1300, 900), lamp(950, -1400), ch(GENT, st("shock", "closed", "chest", "down", f, gaze=(1, 0.5)), -380, 0, 1150), newspaper(700)]
    lay[-1]["dx"] = 1700*(1 - ease(t*1.5, "out")) + 520; lay[-1]["dy"] = -330; lay[-1]["s"] = 0.42
    return lay, mv(C(400, -800, 100, 1.0), C(200, -820, 220, 1.0), t, "io"), None

def burst(f, t):       # L12: "But here's the twist": sunburst CU Lettow, speed ramp
    lay = [sunburst("burstt", 2600, "#f6c84a", "#d8603a"), ch(LETTOW, st("smug", "smirk", "chin", "down", f, gaze=(-1, 0), flip=True), 0, 0, 1150)]
    k = ease(t, "in") if t < 0.5 else 0.125 + (t - 0.5)*1.75
    return lay, mv(C(-60, -880, 420, 1.0), C(-80, -950, 700, 1.0), min(1, k), "lin"), None

def german_stung(f, t):  # L13: pan from a swatting askari to Lettow swatting too
    sx, sy = shake(f, 6)
    lay = BUSHS + [ch(ASKARI, st("shock", "o", "up2" if f % 8 < 4 else "upF", "upB", f), -480, 0, 1250),
                   ch(LETTOW_S, st("shock", "closed", "upF" if f % 8 < 4 else "up2", "upB", f, flip=True), 480, 0, 1200)]
    return lay, mv(C(-420 + sx, -880, 300, 1.0), C(420 + sx, -900, 360, 1.0), t, "io"), ("bees", 30, 0.5, 0.35, 600, 500, 1.0)

def flee(f, t):        # L14: on the beach the soldiers sprint for the boats, fast tracking
    x0 = -t*1600
    lay = BEACH + [ch(TOMMY, st("shock", "o", "up2", "down", f, walk=walk(f, 0, 1.5), flip=True), x0, 0, 1350),
                   ch(AITKEN_S, st("shock", "o", "chest", "down", f, walk=walk(f, 1, 1.5), flip=True), x0 + 800, 0, 1500),
                   ch(SEPOY, st("shock", "closed", "upF", "down", f, walk=walk(f, 2, 1.5), flip=True), x0 + 1500, 0, 1750)]
    return lay, mv(C(x0 + 600, -700, 150, 1.0), C(x0 + 400, -700, 150, 1.0), t, "lin"), ("bees", 20, 0.85, 0.4, 250, 300, 0.7)

def loot(f, t):        # L15: slow crane-up reveal: Lettow on top of the captured guns and ammo, end push
    lay = BUSH + [loot_pile(1500), ch(LETTOW, st("smug", "smirk", "hip", "chin", f, gaze=(1, 0.2)), 0, -1040*1500/1500, 1500, 1.0),
                  ch(ASKARI, st("happy", "grin", "hold", "down", f), -1500, 0, 1300), ch(ASKARI, st("happy", "closed", "hold", "down", f, flip=True, off=30), 1500, 0, 1350)]
    return lay, mv(C(0, -500, -900, 1.0), C(40, -1560, 820, 1.0), t, "io"), None

# ---------------- timeline from the voice lines
def a(i): return LF[i][0]
def b(i): return LF[i][1]
def mid(i, fr): return int(LF[i][0] + (LF[i][1] - LF[i][0])*fr)
def hook0(f, t):       # L0a: soldiers flee straight at the camera, low angle, swarm behind
    z = 2200 - t*900
    lay = BUSHS + [ch(TOMMY, st("shock", "o", "up2", "upB", f, walk=walk(f, 0, 1.6)), -500, 0, z), ch(SEPOY, st("shock", "closed", "upF", "down", f, walk=walk(f, 1, 1.6), flip=True), 520, 0, z + 250),
                   ch(TOMMY2, st("shock", "o", "up2", "down", f, walk=walk(f, 2, 1.6)), 0, 0, z + 600)]
    return lay, mv(C(0, -450, 0, 1.0, -4), C(0, -520, 100, 1.0, -2), t, "lin"), ("bees", 50, 0.5, 0.3, 650, 400, 0.9)
def hook1(f, t):       # L0b: a bee right in the lens, shocked face behind
    lay = BUSHS + [ch(TOMMY, st("shock", "closed", "down", "down", f, gaze=(-0.2, -0.3)), 0, 0, 1150)]
    return lay, mv(C(60, -900, 450, 1.0), C(70, -940, 600, 1.0), t, "out"), ("bigbee", t)

D2 = a(2) + 14   # dive ends 14 frames into line 2
O11 = a(11) + 6
SHOTS = [(0, mid(0, 0.5), hook0), (mid(0, 0.5), b(1) - 30, hook1), (b(1) - 30, D2 - 14, deck_sulk), (D2 - 14, D2, deck_eye), (D2, a(3), coast),
         (a(3), a(4), land), (a(4), b(4) + 6, tea), (b(4) + 6, mid(5, 0.5), march), (mid(5, 0.5), a(6), lettow_wait),
         (a(6), mid(6, 0.55), tiltup), (mid(6, 0.55), a(7), hive_cu), (a(7), mid(7, 0.42), fire), (mid(7, 0.42), a(8), hive_wake),
         (a(8), a(9), shout), (a(9), a(10), rout), (a(10), b(10), stung), (b(10), O11 + 16, deck_out), (O11 + 16, a(12), news),
         (a(12), a(13), burst), (a(13), a(14), german_stung), (a(14), a(15), flee), (a(15), TOTAL, loot)]
# fix the hook: L1 is "wait till you hear who they blamed" -> keep the bee CU through the first half of L1, then the deck
SHOTS[1] = (mid(0, 0.5), mid(1, 0.45), hook1); SHOTS[2] = (mid(1, 0.45), D2 - 14, deck_sulk)

def eye_pos():
    return json.load(open("/home/claude/tanga/eye.json")) if __import__("os").path.exists("/home/claude/tanga/eye.json") else [720, 1280]

def zoom_to(img, ex, ey, z):
    w, h = W/z, H/z
    x0 = min(max(0, ex - w*(ex/W)), W - w); y0 = min(max(0, ey - h*(ey/H)), H - h)
    return img.transform((W, H), Image.EXTENT, (x0, y0, x0 + w, y0 + h), Image.BILINEAR)

def iris(img, r, col=(20, 10, 6), c=None):
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); cx, cy = c if c else (W/2, H/2)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255); m = m.filter(ImageFilter.GaussianBlur(6))
    out = Image.new("RGB", (W, H), col); out.paste(img.convert("RGB"), (0, 0), m)
    if r > 10:
        dd = ImageDraw.Draw(out); dd.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(74, 48, 32), width=int(max(6, r*0.12)))
    return out

def frame(f):
    for i, (a_, b_, fn) in enumerate(SHOTS):
        if a_ <= f < b_ or (i == len(SHOTS) - 1 and f >= a_):
            t = (f - a_) / max(1, b_ - a_ - 1)
            lay, cam, fx = fn(f, t)
            nm = fn.__name__
            bg = "#c08a54" if nm.startswith("deck") else "#ecd294" if nm in ("land", "tea", "flee") else "#7a7480" if nm == "news" else "#120c18" if nm in ("coast", "burst") else "#8a7a3a"
            img = render(lay, cam, bg=bg)
            if nm == "fire" and f % 6 < 3:
                d_ = ImageDraw.Draw(img); fx_, fy_ = W*0.43, H*0.555
                d_.polygon([(fx_ + 100*math.cos(k*math.pi/5)*(1 if k % 2 else 0.4), fy_ + 100*math.sin(k*math.pi/5)*(1 if k % 2 else 0.4)) for k in range(10)], fill=(255, 236, 140), outline=(232, 130, 30))
            if fx:
                if fx[0] == "bees":
                    _, n, cx, cy, rx, ry, sz = fx; swarm(img, f, int(n), cx*W, cy*H, rx, ry, sz, seed_=i)
                elif fx[0] == "bigbee":
                    tt = fx[1]; s = 4.5 + tt*1.5; bb = BEE.resize((int(128*s), int(128*s)), Image.BILINEAR)
                    img.alpha_composite(bb, (int(W*0.55 - bb.width/2 + 20*math.sin(f*0.9)), int(H*0.62 - bb.height/2 + 14*math.cos(f*1.1))))
                    swarm(img, f, 10, W*0.5, H*0.3, 600, 300, 0.8, seed_=3)
                elif fx[0] == "divein":
                    ex, ey = eye_pos(); z = 1 + 30*ease(fx[1], "in")
                    img = zoom_to(img, ex, ey, z).convert("RGBA")
                    if fx[1] > 0.6: img = iris(img, W*1.6*(1 - (fx[1] - 0.6)/0.4), c=(ex, ey)).convert("RGBA")
                elif fx[0] == "diveout":
                    tt = fx[1]; ex, ey = eye_pos()
                    if tt < 0.45:
                        u = tt/0.45; z = 1 + 30*(1 - ease(u, "out"))
                        img = zoom_to(img, ex, ey, z).convert("RGBA")
                        if u < 0.35: img = iris(img, W*1.6*(u/0.35), c=(ex, ey)).convert("RGBA")
                elif fx[0] == "irisopen" and fx[1] < 1:
                    img = iris(zoom_to(img, W/2, H/2, 1 + 0.4*(1 - fx[1])), W*1.25*ease(fx[1], "out")).convert("RGBA")
            return img.convert("RGB")
