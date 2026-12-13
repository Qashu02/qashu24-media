import sys, json, math, os
sys.path.insert(0, "/home/claude/taxi"); sys.path.insert(1, "/home/claude/work")
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from engine import *
from scenes_x import *
from cast_x import *

ENV = json.load(open("/home/claude/taxi/env.json"))
TOTAL = json.load(open("/home/claude/taxi/dur.json"))["frames"]
LF = json.load(open("/home/claude/taxi/lines_f.json"))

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
def shake(f, a=10): return (a*math.sin(f*2.1), a*math.cos(f*2.7))
def ramp(t): return ease(t, "in") if t < 0.5 else 0.125 + (t - 0.5)*1.75

PN = paris(True); PD = paris(False, "pad"); OFF = office(); WM = warmap(); RD = road(); SIL = silhouette_ridge()
FIELD = mons_field(False)
GERM2 = dict(GERMAN, name="german2", moustache="walrus", nose="bulb", hw=1.08, hh=1.05)

def cab_people(x, z, f, who=(POILU, POILU2, POILU3), drv=DRIVER, dexpr="smug", dm="closed", pexpr="worry", night=True, bob=0.0, flip=False, doff=0):
    """taxi at depth z centred at x with passengers behind window and driver at the wheel"""
    sg = -1 if flip else 1
    lay = []
    for k, c in enumerate(who):
        px = x + sg*(-760 + k*300)
        lay.append(ch(c, st(pexpr, "closed", "hold", "down", f, off=k*17, gaze=(sg*0.3, 0), flip=flip, bob=bob + (k % 2)*6), px, -330 - (k % 2)*30, z + 30 + k*4, 0.85))
    if drv: lay.append(ch(drv, st(dexpr, dm, "hold", "hold", f, off=doff, flip=flip, bob=bob), x + sg*340, -300, z + 20, 0.85))
    lay.append(taxi_layer("tx", z, x, bob, night, flip))
    return lay

# ---------------------------------------------------------------- shots
def hook_convoy(f, t):     # L0a: low tracking at night, cabs full of soldiers race past, speed ramp
    x = -2600 + ramp(t)*3600
    lay = PN + cab_people(x, 1500, f, bob=4*math.sin(f*0.9), pexpr="shock") + cab_people(x - 2600, 1900, f, drv=DRIVER2, bob=4*math.sin(f*0.8 + 1))
    return lay, C(x - 300, -600, 250, 1.0, 0), None

def hook_cu(f, t):         # L0b: squeezed poilu at the cab window, Paris lamps streaming behind
    lay = [l if "char" in l else dict(l, dx=l.get("dx", 0) - f*40*(1 if l["z"] < 3000 else 0.2)) for l in PN]
    lay += cab_people(0, 1150, f, pexpr="shock", bob=3*math.sin(f*1.1))
    return lay, mv(C(-560, -930, 520, 1.0), C(-500, -960, 640, 1.0), t, "out"), None

def meter_in(f, t):        # L1: the taximeter slides into the lens, driver smirks behind
    val = f"{0.75 + (f - 100)*0.05:.2f}".replace(".", ",")
    lay = PN + cab_people(0, 1250, f, dexpr="smug", dm="smirk")
    m = meter_big(val, 620, "mi"); m["dx"] = 860 + 500*(1 - ease(t*2.2, "out")); m["dy"] = 658; m["s"] = 0.1
    lay.append(m)
    return lay, mv(C(250, -950, 350, 1.0), C(300, -960, 450, 1.0), t, "lin"), None

def topmap(f, t):          # L2: straight top-down on Gallieni's war map, German arrows creep toward Paris
    return WM + [map_arrows(round(ease(t, "io"), 2))], mv(C(0, -900, -250, 1.0), C(-150, -500, 450, 1.0), t, "io"), None

def germans(f, t):         # L3a: slow lateral dolly along marching Germans at dusk
    lay = FIELD + [ch([GERMAN, GERM2][k % 2], st("smug", "closed", "hold", "down", f, off=k*11, walk=walk(f, k)), -2400 + k*650 + t*700, 0, 1400 + (k % 3)*250) for k in range(8)]
    return lay, mv(C(-800, -800, 150, 1.0), C(500, -800, 150, 1.0), t, "lin"), None

def german_cu(f, t):       # L3b: snap push on a smug German officer pointing to Paris
    lay = FIELD + [ch(GERM2, st("smug", "smirk", "point", "down", f, gaze=(1, -0.2)), 0, 0, 1150)]
    return lay, mv(C(150, -850, 250, 1.0), C(160, -930, 600, 1.0), min(1, t*3), "out"), None

def off_pan(f, t):         # L4a: slow pan from the window over Paris to Gallieni at his desk
    lay = OFF + [ch(GALLIENI, st("worry", "closed", "hold", "down", f, gaze=(1, 0.3)), 700, 0, 1150), desk(1050, 1300)]
    return lay, mv(C(-1900, -1500, 200, 1.0), C(800, -900, 300, 1.0), t, "io"), None

def gal_tonight(f, t):     # L4b: fast snap push on Gallieni's face: "Tonight."
    lay = OFF + [ch(GALLIENI, st("anger", "closed", "hold", "down", f, gaze=(1, 0)), 700, 0, 1150), desk(1050, 1300)]
    return lay, mv(C(800, -900, 300, 1.0), C(780, -1000, 720, 1.0), min(1, t*2.5), "out"), None

def gal_order(f, t):       # L5: OTS from a poilu (foreground) onto Gallieni shouting, slow push
    lay = OFF + [ch(GALLIENI, st("anger", mouth("G", f, "closed"), "point", "down", f, gaze=(-1, 0), flip=True, bob=breathe(f, 4, 10)), 300, 0, 1150),
                 ch(POILU, st("shock", "closed", "down", "down", f, gaze=(1, 0)), -250, 0, 700)]
    return lay, mv(C(150, -950, 350, 1.0), C(220, -980, 500, 1.0), t, "lin"), None

def lineup(f, t):          # L6a: crane down over a long row of cabs at Les Invalides, soldiers marching up
    lay = list(PN)
    for k in range(4): lay.append(taxi_layer(f"lu{k}", 1700 + k*500, -1200 + k*900, 0, True))
    for k in range(5): lay.append(ch([POILU, POILU2, POILU3][k % 3], st("smug", "closed", "hold", "down", f, walk=walk(f, k)), -2300 + k*500 + t*500, 0, 1350 + (k % 2)*120))
    return lay, mv(C(0, -2600, -500, 1.0), C(-300, -900, 0, 1.0), t, "out"), None

def squeeze(f, t):         # L6b: side view: five soldiers jammed in one cab, comic bounce
    sq = 6*math.sin(f*0.7)
    lay = PN + cab_people(0, 1250, f, who=(POILU2, POILU, POILU3, POILU2), pexpr="worry", bob=sq)
    return lay, mv(C(-250, -850, 0, 1.0), C(-350, -880, 250, 1.0), min(1, t*2.4), "out"), None

def pan_driver(f, t):      # L7a: slow pan from a squashed poilu to the old driver at the wheel
    lay = PN + cab_people(0, 1250, f, dexpr="smug", dm="closed")
    return lay, mv(C(-560, -950, 500, 1.0), C(380, -960, 520, 1.0), t, "io"), None

def driver2(f, t):         # L7b: whip to the next cab's old driver, side-eye
    x = -t*120
    lay = PN + cab_people(x, 1250, f, drv=DRIVER2, dexpr="sleepy", dm="smirk", who=(POILU3, POILU))
    return lay, mv(C(x + 900, -960, 520, 1.0), C(x + 380, -960, 520, 1.0), min(1, t*3), "out"), None

def race(f, t):            # L8: two cabs neck and neck on the boulevard, fast tracking
    x = t*3000; lead = 300*math.sin(t*6)
    lay = PN + cab_people(x + lead, 1300, f, drv=DRIVER, dexpr="anger", bob=5*math.sin(f*1.2)) + cab_people(x - lead + 300, 2000, f, drv=DRIVER2, dexpr="anger", bob=5*math.sin(f*1.1 + 2))
    return lay, C(x + 200, -800, 150, 1.0), None

def paid(f, t):            # L9: driver grins as the meter jumps (meter in the foreground)
    val = f"{3 + int((f - 695)/3)*0.25:.2f}".replace(".", ",")
    lay = PN + cab_people(0, 1250, f, dexpr="happy", dm="grin", who=())
    m = meter_big(val, 900, "pd"); m["dx"] = 700; m["dy"] = 560; m["s"] = 0.25
    lay.append(m)
    return lay, mv(C(250, -950, 420, 1.0), C(290, -980, 560, 1.0), min(1, t*2.2), "out"), None

def silh(f, t):            # L10a: silhouette convoy crossing the giant moon
    lay = list(SIL)
    for k in range(5):
        x = -5200 + k*2300 + t*1600
        lay.append(L(f"sx{k}", small_taxi(0, 0, 3.2, True), (-800, -900, 1600, 920), 3600, dx=x, dy=-560))
    return lay, mv(C(0, -1200, 0, 1.0), C(0, -1200, 0, 1.12), t, "lin"), None

def pov(f, t):             # L10b: POV over our bonnet, following the red tail light in front
    lay = RD + [taxi_layer("ahead", 1900, 0, 0, True, False, tail=True)]
    lay[-1]["dx"] = -300 + 40*math.sin(f*0.2)
    bon = '<polygon points="-1400,0 1400,0 900,-420 -900,-420" fill="#1c1c24" stroke="#000" stroke-width="10"/><ellipse cx="0" cy="-430" rx="120" ry="40" fill="#e0b040" stroke="#000" stroke-width="6"/>'
    lay.append(L("bonnet", bon, (-1500, -500, 3000, 520), 500, dy=-100))
    return lay, mv(C(0, -700, 0, 1.0), C(0, -720, 0, 1.18), t, "in"), None

def marne(f, t):           # L11a: dawn at the Marne: poilus pour out, pan to a stunned German
    lay = FIELD + [ch([POILU, POILU2, POILU3][k % 3], st("anger", "closed", "hold", "down", f, walk=walk(f, k, 1.8)), -2200 + k*450 + t*700, 0, 1350 + (k % 2)*200) for k in range(4)]
    lay += [ch(GERMAN, st("shock", "closed", "hold", "down", f, flip=True, gaze=(-1, 0)), 900, 0, 1200)]
    return lay, mv(C(-900, -850, 250, 1.0), C(800, -900, 380, 1.0), t, "io"), None

def miracle(f, t):         # L11b: 'MIRACLE' newspaper slides into the lens over a sunburst, Gallieni smug behind
    lay = [sunburst("bx", 2600, "#f6c84a", "#d8603a"), ch(GALLIENI, st("smug", "smirk", "hold", "down", f, gaze=(-1, 0), flip=True), 300, 0, 1250), poster(650)]
    lay[-1]["dx"] = 420 + 900*(1 - ease(t*1.6, "out")); lay[-1]["dy"] = 400; lay[-1]["s"] = 0.2
    return lay, mv(C(0, -900, 300, 1.0), C(-60, -900, 420, 1.0), t, "lin"), None

DRV_CAM0 = C(330, -980, 420, 1.0); DRV_CAM1 = C(390, -1010, 700, 1.0)
def remember(f, t):        # L12: morning after: the driver alone in his parked cab, remembering; slow creeping push
    lay = PD + cab_people(0, 1250, f, who=(), dexpr="sleepy" if t < 0.6 else "happy", dm="smirk")
    return lay, mv(DRV_CAM0, DRV_CAM1, t, "in"), None
def divein(f, t):
    lay = PD + cab_people(0, 1250, f, who=(), dexpr="worry", dm="smirk", doff=40)
    return lay, DRV_CAM1, ("divein", t)

def memory(f, t):          # L13: inside his memory: the meter spinning all night over the convoy road
    v = int(1 + 70011*ease(t, "in")) if t < 0.92 else 70012
    val = f"{v:,}".replace(",", " ")
    lay = RD + [meter_big(val, 900, "mm")]
    lay[-1]["dy"] = -350; lay[-1]["s"] = 1.0
    return lay, mv(C(150, -900, -700, 1.0), C(150, -850, -150, 1.0), ramp(t), "lin"), ("irisopen", min(1, t*2.4))

def diveout(f, t):         # back out of his eye to the present
    lay = PD + cab_people(0, 1250, f, who=(), dexpr="worry" if t < 0.5 else "happy", dm="smirk", doff=40)
    return lay, mv(DRV_CAM1, DRV_CAM0, t, "out"), ("diveout", t)

def bill_ots(f, t):        # L14: in Gallieni's office the driver hands over the bill (lip-sync), pan to Gallieni
    lay = OFF + [ch(GALLIENI, st("worry", "closed", "hold", "down", f, gaze=(-1, 0), flip=True), 700, 0, 1300),
                 ch(DRIVER, st("happy", mouth("D", f, "smirk"), "point", "down", f, gaze=(1, -0.2), bob=breathe(f, 4, 12)), -450, 0, 1200)]
    return lay, mv(C(-450, -950, 420, 1.0), C(200, -930, 250, 1.0), t, "io"), None

def gal_shock(f, t):       # L15a: Gallieni's pince-nez stare, closed mouth, slow push
    lay = OFF + [ch(GALLIENI, st("shock", "closed", "hold", "down", f, gaze=(-1, 0), flip=True), 700, 0, 1300)]
    return lay, mv(C(640, -1060, 520, 1.0), C(650, -1090, 760, 1.0), t, "lin"), None

def payout(f, t):          # L15b: slow zoom-out reveal: money bags paid out, happy drivers, end push on the driver
    lay = PD + [taxi_layer("bg1", 2200, -1600, 0, False), taxi_layer("bg2", 2400, 1700, 0, False, True),
                moneybags(1250), ch(DRIVER, st("happy", "grin", "raise", "chest", f), -350, 0, 1350), ch(DRIVER2, st("happy", "smirk", "hip", "down", f, flip=True), 450, 0, 1400),
                ch(GALLIENI, st("sad", "frown", "down", "down", f, gaze=(-1, 0.4), flip=True), 1500, 0, 1550)]
    return lay, mv(C(-300, -1000, 700, 1.0), C(150, -900, -100, 1.0), t, "io"), None

def a(i): return LF[i][0]
def b(i): return LF[i][1]
def mid(i, fr): return int(LF[i][0] + (LF[i][1] - LF[i][0])*fr)
DIN = a(12) + 30
SHOTS = [(0, 52, hook_convoy), (52, 100, hook_cu), (100, a(2), meter_in), (a(2), a(3), topmap), (a(3), mid(3, 0.55), germans), (mid(3, 0.55), a(4), german_cu),
         (a(4), mid(4, 0.6), off_pan), (mid(4, 0.6), a(5), gal_tonight), (a(5), a(6), gal_order), (a(6), mid(6, 0.5), lineup), (mid(6, 0.5), a(7), squeeze),
         (a(7), mid(7, 0.5), pan_driver), (mid(7, 0.5), a(8), driver2), (a(8), a(9), race), (a(9), a(10), paid), (a(10), mid(10, 0.48), silh), (mid(10, 0.48), a(11), pov),
         (a(11), mid(11, 0.5), marne), (mid(11, 0.5), a(12), miracle), (a(12), DIN, remember), (DIN, DIN + 14, divein), (DIN + 14, b(13) + 4, memory),
         (b(13) + 4, a(14) + 14, diveout), (a(14) + 14, a(15), bill_ots), (a(15), mid(15, 0.4), gal_shock), (mid(15, 0.4), TOTAL, payout)]

def eye_pos():
    p = "/home/claude/taxi/eye.json"
    return json.load(open(p)) if os.path.exists(p) else [720, 1280]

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

BG = dict(topmap="#6a3a1e", miracle="#d8603a", silh="#0a0c18")
def frame(f):
    for i, (a_, b_, fn) in enumerate(SHOTS):
        if a_ <= f < b_ or (i == len(SHOTS) - 1 and f >= a_):
            t = (f - a_) / max(1, b_ - a_ - 1)
            lay, cam, fx = fn(f, t)
            nm = fn.__name__
            img = render(lay, cam, bg=BG.get(nm, "#2a2a3a"))
            if fx:
                if fx[0] == "divein":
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
