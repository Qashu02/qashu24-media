import sys, json, math
sys.path.insert(0, "/home/claude/work")
from engine import *
from scenes import *
from cast import ALL, LUCKNER, SCHMIDT, SCHMIDT_LADY, BRIT, POLICE, CONSTABLE, PRISONER, SAILOR

ENV = json.load(open("/home/claude/work/env.json"))
TOTAL = json.load(open("/home/claude/work/dur.json"))["frames"]

def mouth(who, f, rest="closed"):
    e = ENV[who]; v = e[f] if f < len(e) else 0
    if v < 0.12: return rest
    ph = (f // 3) % 3
    if v > 0.9: return ["wide", "talk", "o"][ph]
    return ["talk", "wide", "talk"][ph] if v > 0.45 else ["talk", "closed", "o"][ph]

def blink(f, off=0):
    return ((f + off) % 97) < 3

def st(expr="smug", m="closed", aF="down", aB="down", f=0, off=0, **kw):
    e = "closed" if blink(f, off) and expr not in ("shock", "closed") else expr
    d = dict(expr=e, mouth=m, armF=aF, armB=aB); d.update(kw); return d

def breathe(f, amp=6, per=48, off=0):
    return amp*math.sin((f+off)/per*2*math.pi)

def C(x, y, z, zoom=1.0, roll=0.0): return dict(x=x, y=y, z=z, zoom=zoom, roll=roll)

def mv(a, b, t, kind="io"): return lerp_cam(a, b, ease(t, kind))

# ---------------------------------------------------------------- shot functions: (f, t) -> (layers, cam)
DECK = None; HARB = None; SEA = None; CAB = None; HOLD = None; ATOLL = None; FIJI = None; FDECK = None
def sets():
    global DECK, HARB, SEA, SEAD, CAB, HOLD, ATOLL, FIJI, FDECK
    DECK = deck(); HARB = harbor(); SEA = opensea(); SEAD = opensea(DAY, sun=False); CAB = cabin(); HOLD = hold(); ATOLL = atoll(); FIJI = fiji(); FDECK = ferry_deck()
sets()

def s0(f, t):   # low-angle hero push-up on Luckner (hook)
    lay = DECK + [char_layer(LUCKNER, st("smug", "grin" if f > 8 else "smirk", "hip", "hip", f, bob=breathe(f)), 0, 0, 1150)]
    return lay, mv(C(60, -300, 300, 1.0, -3), C(30, -560, 520, 1.0, -1), t, "out")

def s1(f, t):   # wide: the raider among captured ships, slow lateral dolly
    lay = SEA + [L("s1_ship", sailing_ship(1.0, flag="nor"), (-1700, -2500, 4200, 2600), 3600, dy=HZ*3600/7000*0+ -600),
                 L("s1_vic1", sailing_ship(0.5, sails=False, flag="x", lumber=False, tilt=8), (-900, -1300, 2000, 1400), 5800, dx=-2600, dy=-1500),
                 L("s1_vic2", sailing_ship(0.45, sails=False, flag="x", lumber=False, tilt=-10), (-900, -1300, 2000, 1400), 6200, dx=2900, dy=-1700),
                 waves_fg("s1_w", 700)]
    return lay, mv(C(-500, -1300, 0, 1.0), C(400, -1250, 200, 1.0), t, "lin")

def s2(f, t):   # CU Luckner side-eye, whip right at end
    g = (1, 0) if f < 80 else (1, 0.2)
    lay = DECK + [char_layer(LUCKNER, st("sleepy", "smirk", "chin", "down", f, gaze=g, tilt=4), 0, 0, 1150)]
    c = mv(C(150, -930, 640, 1.0), C(170, -940, 700, 1.0), t, "lin")
    if t > 0.8: c["x"] += ease((t-0.8)/0.2, "in")*1200
    return lay, c

def s3(f, t):   # Schmidt-as-lady waves coyly on deck (whip landing)
    wave = "wave" if (f//8) % 2 else "raise"
    lay = DECK + [char_layer(SCHMIDT_LADY, st("happy", "closed", wave, "hip", f, tilt=-6 + 4*math.sin(f/5), bob=breathe(f, 8, 30)), 0, 0, 1150),
                  char_layer(SAILOR, st("shock", "o", "down", "down", f, gaze=(-1, 0)), 900, 0, 1400)]
    c = mv(C(-700, -650, 150, 1.0), C(80, -720, 250, 1.0), min(1, t*2.5), "out")
    return lay, c

def s4(f, t):   # flash-forward: police megaphone foreground, Luckner hands up in tiny boat
    lay = FIJI + [char_layer(LUCKNER, st("worry", "frown", "upF", "upB", f, bob=breathe(f, 10, 20)), 300, 150, 2600, 1.0)] + tinyboat(2580, 300, "#2a8ac0") + \
          [char_layer(POLICE, st("anger", "frown", "shout", "hip", f), -560, 0, 800)]
    return lay, mv(C(-150, -800, 0, 1.0), C(0, -820, 200, 1.0), t, "lin")

def s5(f, t):   # harbor establishing, crane down, Luckner walks along the quay
    x = -900 + t*700
    lay = HARB + [char_layer(LUCKNER, st("smug", "closed", "down", "down", f, walk=round(math.sin(f/4), 1)), x, 0, 1150, 0.95),
                  char_layer(SAILOR, st("smug", "closed", "hold", "down", f, walk=round(math.sin(f/4+1), 1)), x - 600, 0, 1300, 0.95)]
    return lay, mv(C(-200, -2200, -500, 1.0), C(-100, -800, 100, 1.0), t, "out")

def s6(f, t):   # Luckner points at the old ship, slow push
    lay = HARB + [char_layer(LUCKNER, st("smug", "grin", "point", "hip", f, gaze=(1, -0.6), bob=breathe(f)), -300, 0, 1150)]
    return lay, mv(C(0, -900, 200, 1.0), C(-100, -900, 420, 1.0), t, "io")

def s7(f, t):   # macro insert: lumber slides over cannon, muzzle into lens; sailor behind
    sl = 1 - ease(t*1.3, "io")
    lay = DECK + lumber_cannon(800, sl) + [char_layer(SAILOR, st("smug", "grin", "hold", "hold", f), -700, 0, 1300)]
    return lay, mv(C(0, -500, 0, 1.0), C(0, -480, 160, 1.0), t, "lin")

def s8(f, t):   # "We are Norwegian!" Luckner speaks, flag behind, low angle snap push
    lay = DECK + [norway_flag(2000, 300, -2300), char_layer(LUCKNER, st("happy", mouth("L", f, "grin"), "raise", "hip", f, gaze=(1, -0.3), bob=breathe(f, 8, 18)), 0, 0, 1150)]
    return lay, mv(C(50, -650, 200, 1.0, 2), C(80, -820, 560, 1.0, 0), min(1, t*3), "out")

def s9(f, t):   # British warship looms, camera at water level, slow push
    lay = SEA + [L("s9_war", warship(1.0), (-1800, -1700, 4000, 1800), 3400, dx=900, dy=-560),
                 L("s9_ship", sailing_ship(0.55, flag="nor"), (-1000, -1400, 2400, 1500), 5600, dx=-1500, dy=-1350),
                 waves_fg("s9_w", 650)]
    return lay, mv(C(200, -700, 0, 1.0), C(500, -800, 500, 1.0), t, "io")

def s10(f, t):  # cabin: officer walks in, camera pans from him to the sofa
    lay = CAB + [sofa(1150, False), char_layer(SCHMIDT_LADY, st("sleepy", "closed", "chin", "down", f), 300, -380, 1170), sofa(1150, True),
                 char_layer(BRIT, st("smug", "closed", "hip", "down", f, gaze=(1, 0.3), walk=round(math.sin(f/4), 1) if t < 0.4 else 0), -1100 + ease(t, "out")*400, 0, 1100)]
    lay[-3]["rot"] = 78
    for k in (-4, -2): lay[k]["dx"] = 1100
    lay[-3]["x"] += 1100
    return lay, mv(C(-800, -700, -500, 1.0), C(500, -680, -380, 1.0), t, "io")

def s11(f, t):  # Schmidt-lady lying on sofa, holding jaw, slow lateral dolly
    lay = CAB + [sofa(1150, False), char_layer(SCHMIDT_LADY, st("sleepy", "frown", "chin", "down", f, bob=breathe(f, 4)), 0, -380, 1170), sofa(1150, True)]
    lay[-2]["rot"] = 78
    return lay, mv(C(-250, -560, 450, 1.0), C(150, -560, 520, 1.0), t, "lin")

def s12(f, t):  # reveal: snap push in on Schmidt (stubble), wig askew
    lay = CAB + [sofa(1150, False), char_layer(SCHMIDT, st("smug", "smirk" if f < 575 else "grin", "chin", "down", f, tilt=10, gaze=(1, 0.2)), 0, -100, 1170), sofa(1150, True)]
    return lay, mv(C(0, -800, 200, 1.0), C(80, -1000, 720, 1.0), min(1, t*3.5), "out")

def s13(f, t):  # "Bon voyage!" officer waves from the rail, Luckner and lady wave behind
    lay = DECK + [char_layer(LUCKNER, st("happy", "grin", "wave", "down", f, gaze=(-1, 0), flip=True), 700, 0, 1500, 0.95),
                  char_layer(SCHMIDT_LADY, st("happy", "closed", "wave" if (f//7) % 2 else "raise", "down", f, flip=True), 1250, 0, 1550, 0.95),
                  char_layer(BRIT, st("smug", mouth("B", f, "smirk"), "wave" if (f//6) % 2 else "raise", "down", f), -500, 0, 950)]
    return lay, mv(C(-300, -700, 150, 1.0), C(-250, -780, 250, 1.0), t, "lin")

def s14(f, t):  # "But here's the crazy part" sunburst CU (reference king style), speed-ramp push
    lay = [sunburst(), char_layer(LUCKNER, st("smug", "smirk", "chin", "down", f, gaze=(0.6, 0.2)), 0, 0, 1150)]
    k = ease(t, "in") if t < 0.5 else 0.5 + (t-0.5)
    return lay, mv(C(60, -880, 450, 1.0), C(80, -950, 760, 1.0), min(1, k), "lin")

def s15(f, t):  # captures ships: wide with a sinking prize, slow pan
    lay = SEA + [L("s15_ship", sailing_ship(0.8, flag="nor", lumber=False), (-1500, -2100, 3400, 2200), 3600, dx=-900, dy=-650),
                 L("s15_prize", sailing_ship(0.7, sails=False, flag="x", lumber=False, tilt=16), (-1300, -1700, 3000, 1800), 3800, dx=1700, dy=-480),
                 waves_fg("s15_w", 700)]
    return lay, mv(C(-500, -1100, 0, 1.0), C(500, -1000, 120, 1.0), t, "lin")

def s15b(f, t): # hold: Luckner serves the prisoner captain like a guest; pan person to person
    lay = HOLD + [char_layer(LUCKNER, st("happy", "grin", "hold", "down", f, gaze=(1, 0.2)), -500, 0, 1250),
                  char_layer(PRISONER, st("happy", "grin", "chest", "down", f, flip=True, gaze=(-1, 0)), 650, 0, 1250), table(1050, False)]
    return lay, mv(C(-500, -850, 300, 1.0), C(500, -850, 380, 1.0), t, "io")

def s16(f, t):  # wages + chess insert, fast push
    lay = HOLD + [char_layer(PRISONER, st("happy", "grin", "chest", "down", f), -400, 0, 1300), char_layer(SAILOR, st("smug", "grin", "chin", "down", f, flip=True), 450, 0, 1300), table(1000, True)]
    return lay, mv(C(0, -650, 350, 1.0), C(0, -600, 620, 1.0), min(1, t*1.6), "out")

def s17(f, t):  # "Only one man dies." sombre slow push, dim
    lay = HOLD + [char_layer(LUCKNER, st("sad", "frown", "down", "down", f, gaze=(0.4, 0.6)), 0, 0, 1200)]
    return lay, mv(C(60, -880, 500, 1.0), C(70, -900, 620, 1.0), t, "lin")

def s18(f, t):  # "So how do you catch a guy like that?" smug, slow pull-out, whip out
    lay = DECK + [char_layer(LUCKNER, st("smug", "smirk", "chest", "hip", f, gaze=(-0.3, 0)), 0, 0, 1150)]
    c = mv(C(60, -900, 680, 1.0), C(40, -700, 300, 1.0), t, "out")
    if t > 0.85: c["x"] += ease((t-0.85)/0.15, "in")*1400
    return lay, c

def s19(f, t):  # wreck on the atoll, crane down
    return ATOLL, mv(C(-300, -2000, -300, 1.0), C(0, -1100, 150, 1.0), t, "out")

def s20(f, t):  # tiny boat on the huge ocean, slow zoom-out
    bx = -100 + t*200
    lay = SEA + [char_layer(LUCKNER, st("worry", "frown", "down", "down", f, bob=breathe(f, 14, 26)), bx, 150, 3020, 1.0)] + tinyboat(3000, bx)
    return lay, mv(C(bx, -1200, 1700, 1.0), C(0, -1300, 0, 1.0), t, "out")

def s21(f, t):  # police shouts through the megaphone on the ferry
    lay = FIJI + FDECK + [char_layer(CONSTABLE, st("anger", "closed", "fist", "down", f), 420, 0, 1350),
                          char_layer(POLICE, st("anger", mouth("P", f, "frown"), "shout", "hip", f, bob=breathe(f, 6, 10)), -100, 0, 1150)]
    return lay, mv(C(-50, -500, 150, 1.0, -3), C(50, -800, 520, 1.0, 0), t, "io")

def s22(f, t):  # Luckner surrenders, hands up, in the boat
    lay = FIJI + [char_layer(LUCKNER, st("worry", "frown", "upF", "upB", f, bob=breathe(f, 10, 22)), 0, 150, 1220)] + tinyboat(1200, 0, "#2a8ac0")
    return lay, mv(C(0, -800, 250, 1.0), C(0, -860, 420, 1.0), t, "lin")

def s23(f, t):  # "There was no gun." pan from the grinning police to an empty deck: broom + seagull
    lay = FIJI + FDECK + [char_layer(POLICE, st("smug", "grin", "hip", "hip", f), -800, 0, 1150), broom(1150, 900), seagull(1160, 1300, 0, (f//6) % 2)]
    return lay, mv(C(-800, -800, 300, 1.0), C(1000, -650, 350, 1.0), t, "io")

def s24(f, t):  # "The king of bluffs... got bluffed." Luckner shock CU, then two-shot push
    if f < 1150:
        lay = FIJI + [char_layer(LUCKNER, st("shock", "closed", "down", "down", f), 0, 150, 1220)] + tinyboat(1200, 0, "#2a8ac0")
        return lay, mv(C(30, -950, 500, 1.0), C(40, -960, 640, 1.0), t*2.6, "lin")
    lay = FIJI + [char_layer(LUCKNER, st("sad", "frown", "chest", "down", f, gaze=(-1, 0), flip=True), 700, 150, 2200)] + tinyboat(2180, 700, "#2a8ac0") + \
          [char_layer(POLICE, st("smug", "grin", "hip", "hip", f, gaze=(1, 0)), -350, 0, 1000)]
    tt = (f - 1150) / (TOTAL - 1150)
    return lay, mv(C(0, -850, 100, 1.0), C(100, -880, 300, 1.0), tt, "out")

SHOTS = [(0, 32, s0), (32, 62, s1), (62, 94, s2), (94, 128, s3), (128, 200, s4), (200, 262, s5), (262, 316, s6), (316, 366, s7),
         (366, 406, s8), (406, 456, s9), (456, 494, s10), (494, 537, s11), (537, 595, s12), (595, 634, s13), (634, 676, s14),
         (676, 718, s15), (718, 764, s15b), (764, 796, s16), (796, 825, s17), (825, 877, s18), (877, 912, s19), (912, 948, s20),
         (948, 1020, s21), (1020, 1064, s22), (1064, 1114, s23), (1114, TOTAL, s24)]
WHIP_OUT = {2, 18}   # shots that whip out (next shot gets whip-in blur)

def frame(f):
    for i, (a, b, fn) in enumerate(SHOTS):
        if a <= f < b:
            t = (f - a) / max(1, b - a - 1)
            lay, cam = fn(f, t)
            im = render(lay, cam, bg="#1a1020")
            blur = 0
            if i in WHIP_OUT and t > 0.8: blur = (t - 0.8) / 0.2
            if i - 1 in WHIP_OUT and f - a < 5: blur = 1 - (f - a) / 5
            if i == 17: im = Image.blend(im, Image.new("RGBA", im.size, "#1a1030"), 0.28)
            if blur > 0.05:
                a_ = np.asarray(im).astype(np.float32); acc = np.zeros_like(a_); n = 9; sp = int(70*blur)
                for k in range(n): acc += np.roll(a_, (k - n//2)*sp//2, axis=1)
                im = Image.fromarray((acc/n).astype(np.uint8))
            return im.convert("RGB")
