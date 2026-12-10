import sys, json, math
sys.path.insert(0, "/home/claude/mons"); sys.path.insert(0, "/home/claude/work")
import numpy as np
from engine import *
from scenes_m import *
from cast_m import *

ENV = json.load(open("/home/claude/mons/env.json"))
TOTAL = json.load(open("/home/claude/mons/dur.json"))["frames"]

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

FIELD = mons_field(False); NFIELD = mons_field(True); OFF = office(); CH = church(); ST = street()

def s0(f, t):   # hook: glowing angel over the battlefield, soldiers look up; low angle push-up
    lay = NFIELD + [ch(ANGEL, st("happy", "closed", "raise", "raise", f, bob=breathe(f, 20, 40)), 0, -1600, 2600, 1.2, ghost=True),
                    ch(TOMMY, st("shock", "closed", "down", "down", f, gaze=(0.3, -1)), -650, 0, 1300),
                    ch(TOMMY2, st("shock", "o", "bent", "down", f, gaze=(-0.3, -1), flip=True), 600, 0, 1350), sandbags(800)]
    return lay, mv(C(0, -500, 200, 1.0, -2), C(0, -1400, 300, 1.0, 0), t, "out")

def s1(f, t):   # CU Tommy in awe, slow push
    lay = NFIELD + [ch(ANGEL, st("happy", "closed", "raise", "raise", f), 900, -1900, 3200, 1.2, ghost=True, alpha=0.8),
                    ch(TOMMY, st("shock", "closed", "down", "down", f, gaze=(0.6, -1)), 0, 0, 1200)]
    return lay, mv(C(80, -950, 560, 1.0), C(90, -960, 680, 1.0), t, "lin")

def s2(f, t):   # "...came from a newspaper": pull back from the page drawing to the whole front page, prop into lens
    lay = OFF + [desk(1050), newspaper(700)]
    return lay, mv(C(-300, -450, 520, 1.0), C(0, -560, 0, 1.0), t, "out")

def s3(f, t):   # Mons at dusk: crane down
    lay = FIELD + [ch(TOMMY, st("worry", "closed", "hold", "down", f), -500, 0, 1500, 0.9), ch(TOMMY2, st("worry", "closed", "hold", "down", f), 300, 0, 1600, 0.9)]
    return lay, mv(C(0, -2600, -600, 1.0), C(-100, -900, 0, 1.0), t, "out")

def s4(f, t):   # German line advances: low slow dolly along many helmets
    lay = FIELD + [ch(GERMAN, st("anger", "closed", "hold", "down", f, walk=round(math.sin(f/4 + k), 1), flip=True), 1400 - k*520 - t*300, 0, 1300 + (k % 2)*250) for k in range(6)]
    return lay, mv(C(400, -700, 100, 1.0, 2), C(-300, -760, 160, 1.0, 2), t, "lin")

def s5(f, t):   # British run, fast tracking
    x0 = 600 - t*1400
    lay = FIELD + [ch(TOMMY, st("worry", "o", "hold", "down", f, walk=round(math.sin(f/2.2), 1), flip=True), x0, 0, 1250),
                   ch(TOMMY2, st("worry", "closed", "down", "down", f, walk=round(math.sin(f/2.2 + 1), 1), flip=True), x0 + 650, 0, 1450)]
    return lay, mv(C(x0 + 300, -700, 200, 1.0), C(x0 + 250, -700, 200, 1.0), t, "lin")

def s6(f, t):   # London office: Machen typing, slow push
    lay = OFF + [ch(MACHEN, st("smug", "smirk", "bent", "bent", f, gaze=(1, 0.5), bob=breathe(f, 4, 10)), -350, 120, 1150), desk(1000)]
    return lay, mv(C(150, -800, 200, 1.0), C(50, -860, 380, 1.0), t, "io")

def s7(f, t):   # page slides into the lens: "THE BOWMEN"; Machen behind
    lay = OFF + [ch(MACHEN, st("happy", "grin", "point", "hip", f), 500, 0, 1300), desk(1150), newspaper(650)]
    lay[-1]["dx"] = -1600*(1 - ease(t*1.6, "out"))
    return lay, mv(C(0, -600, 0, 1.0), C(0, -600, 80, 1.0), t, "lin")

def s8(f, t):   # ghost archers on the ridge draw their bows, low angle push
    lay = NFIELD + [ch(ARCHER, st("anger", "closed", "hold", "point", f), -800 + k*540, -300, 1600 + k*100, 1.0, ghost=True) for k in range(4)]
    return lay, mv(C(-200, -900, 0, 1.0, -3), C(0, -1100, 300, 1.0, -1), t, "out")

def s9(f, t):   # arrows fly from archers across to the Germans: pan person to person
    lay = NFIELD + [ch(ARCHER, st("anger", "closed", "point", "point", f), -1800 + k*500, -500, 2100, 1.0, ghost=True) for k in range(3)] + \
          [ch(GERMAN, st("shock", "closed", "down", "down", f, gaze=(-1, -0.6), flip=True), 1500 + k*500, 0, 1300 + k*100) for k in range(3)] + [arrows(1700, 7, t)]
    return lay, mv(C(-1500, -900, 100, 1.0), C(1600, -800, 200, 1.0), t, "io")

def s10(f, t):  # "It's fiction. Totally made up." Machen smug wink + pen
    e = "closed" if 470 < f < 490 else "smug"
    lay = OFF + [ch(MACHEN, st(e, "smirk", "raise", "hip", f, gaze=(0.2, 0)), -150, 120, 1150), desk(1000)]
    return lay, mv(C(-90, -800, 560, 1.0), C(-80, -830, 660, 1.0), t, "lin")

def s11(f, t):  # "But here's the crazy part." sunburst CU, speed ramp
    lay = [sunburst("burstm", 2600, "#f6c84a", "#d8603a"), ch(MACHEN, st("worry", "closed", "chin", "down", f, gaze=(0.4, 0.2)), 0, 0, 1150)]
    k = ease(t, "in") if t < 0.5 else 0.5 + (t - 0.5)
    return lay, mv(C(60, -880, 450, 1.0), C(80, -930, 740, 1.0), min(1, k), "lin")

def s12(f, t):  # church: preacher at the pulpit holding the paper, congregation; crane down
    lay = CH + [ch(PREACHER, st("smug", "closed", "hold", "down", f), 0, -500, 1250), pulpit(1150),
                ch(LADY, st("happy", "closed", "chest", "down", f, flip=True), -1100, 0, 900, 1.0), ch(GENT, st("smug", "closed", "hip", "down", f, flip=True), 1100, 0, 900, 1.0), pews(780)]
    return lay, mv(C(0, -2400, -400, 1.0), C(0, -1100, -100, 1.0), t, "out")

def s13(f, t):  # congregation nods: pan lady -> gent
    lay = CH + [ch(LADY, st("happy", "closed", "chest", "down", f, tilt=6*math.sin(f/5)), -700, 0, 1150), ch(GENT, st("happy", "grin", "hip", "down", f, tilt=5*math.sin(f/5 + 1)), 700, 0, 1150), pews(900)]
    return lay, mv(C(-700, -950, 450, 1.0), C(700, -950, 500, 1.0), t, "io")

def s14(f, t):  # preacher speaks (lip-sync), low angle snap push then slow
    lay = CH + [ch(PREACHER, st("happy", mouth("P", f, "grin"), "upF", "down", f, gaze=(1, -0.4), bob=breathe(f, 6, 14)), 0, -500, 1250), pulpit(1150)]
    k = min(1, t*3)
    return lay, mv(C(60, -700, 200, 1.0, 3), C(100, -1300, 600, 1.0, 0), k, "out")

def s15(f, t):  # street: newsstand "ANGELS AT MONS!", paperboy shouts, crowd reads; pan
    lay = ST + [newsstand(1150, 900), lamp(950, -1600),
                ch(PAPERBOY, st("happy", "grin", "hold", "down", f, bob=breathe(f, 10, 12)), 150, 0, 1150),
                ch(GENT, st("shock", "closed", "hold", "down", f, gaze=(1, 0.3)), -700, 0, 1250)]
    return lay, mv(C(-600, -800, 150, 1.0), C(500, -800, 250, 1.0), t, "io")

def s16(f, t):  # gentleman reads "arrow wounds", shock; paper foreground push
    lay = ST + [ch(GENT, st("shock", "o", "chest", "down", f, gaze=(0.6, 0.6)), 0, 0, 1150), newspaper(820, "ARROW WOUNDS", "on GERMAN dead?")]
    lay[-1]["dx"] = 380; lay[-1]["dy"] = -960; lay[-1]["s"] = 0.5
    return lay, mv(C(0, -1050, 0, 1.0), C(20, -1050, 140, 1.0), t, "out")

def s17(f, t):  # Machen walks out toward the crowd: slow tracking, tension
    x = -900 + t*700
    lay = ST + [lamp(950, -1600), ch(MACHEN, st("worry", "closed", "down", "down", f, walk=round(math.sin(f/4), 1) if t < 0.85 else 0), x, 0, 1150),
                ch(PREACHER, st("smug", "closed", "hold", "down", f, flip=True), 1200, 0, 1350), ch(LADY, st("happy", "closed", "chest", "down", f, flip=True), 1700, 0, 1450)]
    return lay, mv(C(x - 100, -800, 200, 1.0), C(x + 200, -800, 250, 1.0), t, "lin")

def s18(f, t):  # "Guys... I made it up." Machen speaks, sheepish, snap push
    lay = ST + [ch(MACHEN, st("worry", mouth("M", f, "frown"), "chest", "hip", f, gaze=(1, 0.1)), 0, 0, 1150)]
    return lay, mv(C(60, -850, 400, 1.0), C(80, -930, 700, 1.0), min(1, t*3), "out")

def s19(f, t):  # crowd turns angry: low angle from Machen's side, push
    lay = ST + [ch(PREACHER, st("anger", "frown", "point", "down", f, flip=True), 0, 0, 1200), ch(GENT, st("anger", "closed", "fist", "down", f, flip=True), 650, 0, 1400),
                ch(LADY, st("anger", "frown", "fist", "down", f, flip=True), -650, 0, 1400), ch(PAPERBOY, st("anger", "closed", "fist", "down", f, flip=True), 1200, 0, 1550)]
    return lay, mv(C(0, -500, 0, 1.0, -3), C(80, -700, 300, 1.0, -3), t, "io")

def s20(f, t):  # two-shot: Machen small in front, fists shaking behind; dutch
    sh = 12*math.sin(f*1.3)
    lay = ST + [ch(PREACHER, st("anger", "frown", "fist", "down", f, flip=True, bob=sh), 400, 0, 1700), ch(GENT, st("anger", "closed", "fist", "down", f, flip=True, bob=-sh), 1000, 0, 1800),
                ch(LADY, st("anger", "frown", "fist", "down", f, flip=True, bob=sh), -200, 0, 1850), ch(MACHEN, st("worry", "frown", "chest", "down", f, gaze=(1, 0)), -650, 0, 1000)]
    return lay, mv(C(-200, -800, 0, 1.0, 4), C(-150, -820, 120, 1.0, 5), t, "lin")

def s21(f, t):  # alone in the empty street, faint angel in the sky; slow pull-out
    lay = ST + [lamp(950, -1300), ch(ANGEL, st("happy", "closed", "raise", "raise", f), 900, -2000, 3000, 1.1, ghost=True, alpha=0.45),
                ch(MACHEN, st("sad", "frown", "down", "down", f, gaze=(-0.3, 0.6)), 0, 0, 1150)]
    return lay, mv(C(50, -950, 650, 1.0), C(100, -1200, 0, 1.0), t, "out")

def s22(f, t):  # end: close on Machen, eyes close in a sigh
    e = "closed" if f > 1080 else "sad"
    lay = ST + [ch(MACHEN, st(e, "frown", "chest", "down", f, gaze=(0, 0.5)), 0, 0, 1150)]
    return lay, mv(C(60, -900, 500, 1.0), C(70, -940, 690, 1.0), t, "lin")

SHOTS = [(0, 50, s0), (50, 99, s1), (99, 152, s2), (152, 205, s3), (205, 240, s4), (240, 280, s5), (280, 325, s6), (325, 370, s7),
         (370, 410, s8), (410, 451, s9), (451, 505, s10), (505, 548, s11), (548, 580, s12), (580, 618, s13), (618, 693, s14),
         (693, 735, s15), (735, 770, s16), (770, 845, s17), (845, 895, s18), (895, 930, s19), (930, 975, s20), (975, 1045, s21), (1045, TOTAL, s22)]

def frame(f):
    for i, (a, b, fn) in enumerate(SHOTS):
        if a <= f < b:
            t = (f - a) / max(1, b - a - 1)
            lay, cam = fn(f, t)
            return render(lay, cam, bg="#120c18").convert("RGB")
