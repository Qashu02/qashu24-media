import sys, math
sys.path.insert(0, "/home/claude/work")
from toon import *
from cast import cap_fn, sideburn_hair, GOLD, helmet

KHAKI = ("#b89a5a", "#8a7240")

def rifle(x, y, a):
    ca, sa = math.cos(a), math.sin(a)
    def R(px, py): return (x + px*ca - py*sa, y + px*sa + py*ca)
    return stroke([R(-160, 10), R(260, 0)], 22, INK) + stroke([R(-160, 10), R(120, 4)], 14, "#7a4a28") + stroke([R(120, 4), R(260, 0)], 9, "#3a3a40")
def swagger(x, y, a):
    ca, sa = math.cos(a), math.sin(a)
    def R(px, py): return (x + px*ca - py*sa, y + px*sa + py*ca)
    return stroke([R(-40, 0), R(200, 0)], 14, INK) + stroke([R(-40, 0), R(196, 0)], 8, "#6a3a1a") + circle(*R(200, 0), 10, GOLD, 2)
def teacup(x, y, a):
    return shape([(x + 10, y - 60), (x + 90, y - 60), (x + 80, y - 6), (x + 20, y - 6)], "#fbf6ea", 3, INK, 0.3, 1) + \
        stroke([(x + 88, y - 50), (x + 112, y - 40), (x + 86, y - 20)], 5, INK) + shape([(x - 10, y - 6), (x + 110, y - 6), (x + 100, y + 8), (x, y + 8)], "#fbf6ea", 3, INK, 0.3, 1)

def gorget(sw):
    o = shape([(-60, -712), (0, -660), (60, -712)], "#d8c08a", 3, INK, 0.3, 1)
    o += shape([(-58, -706), (-30, -706), (-28, -680), (-52, -684)], "#c0242a", 2, INK, 0.2, 1) + shape([(30, -706), (58, -706), (52, -684), (28, -680)], "#c0242a", 2, INK, 0.2, 1)
    o += stroke([(-70, -480), (70, -480)], 18, "#5a3a20") + circle(0, -480, 12, GOLD, 2) + stroke([(-60, -700), (60, -500)], 10, "#5a3a20", opacity=0.9)
    for y in (-640, -570): o += circle(0, y, 8, GOLD, 2)
    o += "".join(shape([(-56 + k*16, -640), (-44 + k*16, -640), (-44 + k*16, -610), (-56 + k*16, -610)], c, 1.6, INK, 0.1, 1) for k, c in enumerate(["#c0242a", "#2a5ac0", "#e8b83a"]))
    return o
def general_cap(w, h, expr):
    return sideburn_hair("#d8d4cc")(w, h, expr) + cap_fn("#b89a5a", "#c0242a", tall=1.08)(w, h, expr)
# ---- Maj-Gen Arthur Aitken: pompous, big walrus moustache, red-band cap, ribbons, belly
AITKEN = dict(name="aitken", skin=("#f4ae8e", "#c97c62"), hw=1.12, hh=1.1, chin=True, nose="bulb", blush="#e8806a", moustache="walrus",
              hair_col="#d8d4cc", brow="#d8d4cc", bushy=True, coat=KHAKI, trousers="#a08a58", sw=1.18, belly=46, collar_fn=gorget,
              hair_front=general_cap, props={"point": swagger, "hold": teacup}, shoes="#3a2412")

# ---- British soldier (Loyal North Lancs): pith helmet, khaki, rifle
def webbing(sw, belly):
    return stroke([(-60, -700), (60, -500)], 12, "#d8c89a") + stroke([(-76, -480), (80, -480)], 16, "#d8c89a")
TOMMY = dict(name="tommy", skin=("#f2ac88", "#c47c5e"), hw=1.0, hh=1.12, nose="long", moustache="pencil", hair_col="#6a4a2a", brow="#4a3018",
             coat=KHAKI, trousers="#9a8450", sw=1.06, torso_extra=webbing, hair_front=helmet, props={"hold": rifle, "bent": rifle}, shoes="#3a2412")
TOMMY2 = dict(TOMMY, name="tommy2", moustache=None, stubble="#6a4a30", nose="hook", skin=("#eea888", "#c07a5e"), hh=1.2)

# ---- Signaller (bee victim): pith helmet, semaphore flags
def sflag(x, y, a):
    pts = [(x + 20, y - 220), (x + 150, y - 200), (x + 140, y - 110), (x + 16, y - 130)]
    return stroke([(x, y), (x + 20, y - 220)], 8, "#6a4a2a") + shape(pts, "#e8d040", 3, INK, 0.2, 1) + shape([pts[0], pts[1], pts[3]], "#c0242a", 2, INK, 0.1, 1)
SIGNAL = dict(TOMMY, name="signal", moustache="walrus", nose="bulb", hw=1.05, hh=1.05, blush="#e8705a", props={"upF": sflag, "upB": sflag, "up2": sflag})

# ---- Indian sepoy (Force B): khaki pagri turban, beard
def pagri(w, h, expr):
    o = shape(P([(-60, 40), (-40, 150), (20, 196), (80, 150), (100, 80), (60, 110), (10, 120), (-20, 90)], w, h), "#2a1a12", 3.2, INK, 0.6, 2)
    o += shape(P([(-112, -90), (-120, -170), (-80, -226), (0, -246), (80, -228), (118, -170), (108, -90)], w, h), "#c8b07a", 4, INK, 0.5, 2)
    for k in range(3): o += stroke(P([(-110, -110 - k*40), (0, -150 - k*36), (110, -120 - k*30)], w, h), 3, "#9a8450", opacity=0.8)
    return o
SEPOY = dict(name="sepoy", skin=("#b87a52", "#8a5638"), hw=1.0, hh=1.15, nose="long", moustache="curl", hair_col="#2a1a12", brow="#2a1a12",
             coat=KHAKI, trousers="#9a8450", sw=1.06, torso_extra=webbing, hair_front=pagri, props={"hold": rifle, "bent": rifle}, shoes="#3a2412")

# ---- Paul von Lettow-Vorbeck: lean, clipped moustache, Schutztruppe slouch hat pinned up on one side, light khaki
def slouch(w, h, expr):
    o = shape(P([(-190, -110), (-120, -130), (-96, -200), (-20, -226), (70, -214), (104, -150), (110, -128), (140, -200), (170, -210), (160, -120), (190, -104), (-150, -96)], w, h), "#a89060", 4, INK, 0.5, 2)
    o += shape(P([(-100, -150), (108, -150), (108, -128), (-100, -128)], w, h), "#2a2a2a", 2.6, INK, 0.3, 1)
    o += circle(150*w, -170*h, 12, "#fbf6ea", 2)
    return o
def lv_collar(sw):
    o = shape([(-60, -712), (0, -666), (60, -712)], "#d8cca0", 3, INK, 0.3, 1)
    for y in (-650, -590, -530): o += circle(0, y, 8, "#c9c9c9", 2)
    o += stroke([(-70, -480), (70, -480)], 16, "#5a3a20") + stroke([(0, -490), (-40, -360)], 6, "#5a3a20")
    return o
LETTOW = dict(name="lettow", skin=("#eea888", "#c07a5e"), hw=0.92, hh=1.22, chin=True, nose="hook", moustache="pencil", hair_col="#4a3a2a", brow="#4a3a2a",
              coat=("#d8cca0", "#b0a478"), trousers="#b0a478", sw=1.0, collar_fn=lv_collar, hair_front=slouch, props={"point": swagger}, shoes="#3a2412")

# ---- Askari (Schutztruppe): covered tarboosh, khaki, rifle
def tarboosh(w, h, expr):
    o = shape(P([(-96, -110), (-90, -230), (80, -240), (96, -110)], w, h), "#c8b07a", 4, INK, 0.4, 2)
    o += shape(P([(-98, -110), (98, -110), (100, -130), (-100, -130)], w, h), "#9a8450", 2.6, INK, 0.3, 1)
    o += shape(P([(-20, -200), (30, -200), (26, -170), (-16, -170)], w, h), "#c9a050", 2, INK, 0.2, 1)
    return o
ASKARI = dict(name="askari", skin=("#6a422a", "#4a2c1a"), hw=1.0, hh=1.12, nose="bulb", hair_col="#1c120c", brow="#1c120c",
              coat=("#c8b07a", "#9a8450"), trousers="#9a8450", sw=1.06, torso_extra=webbing, hair_front=tarboosh, props={"hold": rifle, "bent": rifle}, shoes="#3a2412", lid="#5a3a3a")

# ---- London newspaper reader
def bowler(w, h, expr):
    return shape(P([(-140, -112), (-96, -118), (-96, -190), (-40, -222), (40, -222), (96, -190), (96, -118), (140, -112), (100, -100), (-100, -100)], w, h), "#1a1a1e", 4, INK, 0.4, 2)
GENT = dict(name="gent", skin=("#f2ac88", "#c47c5e"), hw=1.05, hh=1.12, nose="hook", moustache="curl", hair_col="#3a2a1a", brow="#3a2a1a",
            coat=("#3a3a46", "#26262e"), trousers="#2a2a32", sw=1.1, belly=36, hair_front=bowler)
