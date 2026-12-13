import sys, math
sys.path.insert(0, "/home/claude/work")
sys.path.insert(1, "/home/claude/qashu24-media/animationsfile/pipeline3d/examples/mons_2026-12-11_parallax")
from toon import *
from cast import GOLD
from cast_m import GERMAN, rifle as _rifle

def kepi(top="#c0242a", band="#2a3a7a", gold=0):
    def f(w, h, expr):
        crown = P([(-100, -100), (-94, -222), (84, -232), (104, -112)], w, h)
        o = shape(crown, top, 4.2, INK, 0.4, 2)
        o += fill(P([(-100, -100), (-94, -222), (-40, -226), (-50, -100)], w, h), "#000", 0.3, opacity=0.18)
        o += shape(P([(-102, -96), (104, -96), (100, -150), (-98, -150)], w, h), band, 3.6, INK, 0.4, 1)
        for k in range(gold): o += stroke(P([(-96, -168 - k*22), (98, -172 - k*22)], w, h), 5, GOLD)
        o += shape(P([(30, -100), (150, -84), (160, -70), (100, -68), (24, -84)], w, h), INK, 3.0, INK, 0.3, 1)
        return o
    return f

def pince(w, h, expr):   # pince-nez glasses
    o = ""
    for ex, ey, r in ((-4, -40, 30), (56, -38, 26)):
        o += f'<circle cx="{ex*w:.1f}" cy="{ey*h:.1f}" r="{r*w*1.05:.1f}" fill="#e8f4ff" fill-opacity="0.18" stroke="{INK}" stroke-width="5"/>'
    o += stroke(P([(26, -44), (32, -50)], w, h), 4, INK) + stroke(P([(-34, -40), (-70, -20), (-80, 40)], w, h), 2, INK, opacity=0.7)
    return o

def gen_hair(w, h, expr):
    return kepi("#c0242a", "#1a1a2a", 3)(w, h, expr)

def gen_collar(sw):
    o = shape([(-60, -712), (0, -666), (60, -712)], "#1a1a2a", 3, INK, 0.3, 1)
    for y in (-650, -590, -530): o += circle(0, y, 8, GOLD, 2)
    o += stroke([(-70, -480), (70, -480)], 16, "#3a2a1a") + circle(0, -480, 11, GOLD, 2)
    o += stroke([(30, -640), (60, -600)], 10, "#c0242a") + circle(50, -620, 9, "#fbf6ea", 1.6)  # legion d'honneur ribbon
    return o
def cane(x, y, a):
    return stroke([(x, y), (x + 20, y + 300)], 12, INK) + stroke([(x, y), (x + 20, y + 296)], 7, "#5a3a1a")
def telegram(x, y, a):
    return shape([(x - 10, y - 120), (x + 110, y - 130), (x + 120, y + 10), (x, y + 20)], "#f2ead2", 3, INK, 0.3, 1) + "".join(stroke([(x + 10, y - 90 + k*22), (x + 96, y - 96 + k*22)], 3, "#6a6458") for k in range(5))
# ---- General Joseph Gallieni: lean, old, droopy white moustache, pince-nez, gold-banded kepi, dark tunic
GALLIENI = dict(name="gallieni", skin=("#f0b494", "#c8866a"), hw=0.94, hh=1.24, chin=True, nose="long", moustache="walrus", hair_col="#e8e4dc",
                brow="#d8d4cc", bushy=True, coat=("#262a3a", "#181a26"), trousers="#c0242a", sw=1.0, collar_fn=gen_collar,
                hair_front=gen_hair, extra_head=pince, props={"point": telegram, "hold": telegram, "raise": telegram}, shoes="#1a1010", lid="#b8a8b8")

# ---- Old Paris taxi driver: round, rosy, big white walrus moustache, chauffeur cap, brown leather coat, scarf, belly
def chauffeur(w, h, expr):
    o = shape(P([(-110, -100), (-120, -170), (-70, -214), (40, -216), (118, -190), (122, -130), (100, -100)], w, h), "#2a2a30", 4, INK, 0.4, 2)
    o += shape(P([(-112, -94), (104, -94), (104, -124), (-112, -124)], w, h), "#1a1a1e", 3, INK, 0.3, 1)
    o += shape(P([(40, -98), (166, -86), (170, -70), (110, -70), (34, -82)], w, h), "#121214", 3.2, INK, 0.3, 1)
    o += shape(P([(-20, -150), (60, -150), (60, -128), (-20, -128)], w, h), GOLD, 2, INK, 0.2, 1) + glint(0, -146*h, 3)
    o += shape(P([(-96, -100), (-70, -110), (-60, -60), (-90, -20), (-104, -60)], w, h), "#e8e4dc", 2.6, INK, 0.4, 1)
    return o
def scarf(sw):
    o = shape([(-70, -716), (70, -716), (60, -670), (-60, -670)], "#c0242a", 3, INK, 0.3, 1)
    o += shape([(20, -680), (60, -680), (70, -540), (30, -540)], "#c0242a", 3, INK, 0.3, 1)
    for y in (-620, -540, -460): o += circle(0, y, 10, "#3a2414", 2)
    return o
def bill(x, y, a):
    o = shape([(x - 10, y - 150), (x + 110, y - 160), (x + 124, y + 10), (x, y + 20)], "#fbf6ea", 3, INK, 0.3, 1)
    o += text(x + 58, y - 100, "FARE", 30, INK, font="Luckiest Guy") + text(x + 58, y - 40, "70,012", 30, "#8a1e1e", font="Luckiest Guy")
    return o
def wheel_hands(x, y, a):
    return ""
DRIVER = dict(name="driver", skin=("#f4ae8e", "#c97c62"), hw=1.14, hh=1.04, round=True, nose="bulb", blush="#e8705a", moustache="walrus",
              hair_col="#ece8e0", brow="#e8e4dc", bushy=True, coat=("#6a3a1e", "#4a2812"), trousers="#3a3a44", sw=1.16, belly=60, collar_fn=scarf,
              hair_front=chauffeur, props={"point": bill, "raise": bill}, shoes="#1a1010", wrinkles=1)
DRIVER2 = dict(DRIVER, name="driver2", moustache="curl", hair_col="#a8a49c", brow="#8a867e", hw=1.04, hh=1.14, round=False, nose="hook", belly=30,
               coat=("#3a3a4a", "#26262e"), blush=None, stubble="#8a8680")

# ---- French poilu 1914: blue greatcoat buttoned back, RED trousers, red kepi with blue band, rifle
def capote(sw, belly):
    o = stroke([(-60, -700), (60, -500)], 12, "#3a2a1a") + stroke([(-76, -480), (80, -480)], 16, "#3a2a1a")
    for y in (-650, -580, -510): o += circle(-24, y, 8, "#c9c9c9", 2) + circle(30, y, 8, "#c9c9c9", 2)
    return o
def rifle(x, y, a): return _rifle(x, y, a)
POILU = dict(name="poilu", skin=("#f2ac88", "#c47c5e"), hw=1.0, hh=1.12, nose="long", moustache="walrus", hair_col="#5a3a1a", brow="#4a3018",
             coat=("#3a4a8a", "#2a3666"), trousers="#b8282a", sw=1.06, torso_extra=capote, hair_front=kepi(), props={"hold": rifle, "bent": rifle}, shoes="#2a1a10")
POILU2 = dict(POILU, name="poilu2", moustache=None, stubble="#6a4a30", nose="hook", skin=("#eea888", "#c07a5e"), hh=1.2, hair_col="#2a1a10")
POILU3 = dict(POILU, name="poilu3", moustache="curl", nose="bulb", hw=1.08, hh=1.02, blush="#e8705a", hair_col="#8a5a2a")
