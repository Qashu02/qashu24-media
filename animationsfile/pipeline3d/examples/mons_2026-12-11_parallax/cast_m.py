import sys, math
sys.path.insert(0, "/home/claude/work")
from toon import *
from cast import cap_fn, sideburn_hair, GOLD

KHAKI = ("#8a7a4a", "#6a5c34")

# ---- Arthur Machen: round face, swept-back long hair, tweed coat, waistcoat, pen
def machen_hair(w, h, expr):
    o = shape(P([(-104, -40), (-112, -130), (-80, -196), (-10, -222), (60, -214), (98, -170), (70, -168), (20, -176), (-30, -160), (-70, -120), (-86, -40), (-96, 40)], w, h), "#8a8478", 3.4, INK, 0.6, 2)
    for x in (-60, -20, 20): o += stroke(P([(x, -200), (x - 40, -120)], w, h), 2, "#5a5448", opacity=0.6)
    return o
def pen(x, y, a):
    ca, sa = math.cos(a), math.sin(a)
    def R(px, py): return (x + px*ca - py*sa, y + px*sa + py*ca)
    return stroke([R(10, -30), R(70, -110)], 12, INK) + stroke([R(10, -30), R(66, -104)], 7, "#2a2a6a")
def waistcoat(sw, belly):
    o = shape([(-30, -700), (34, -700), (40, -470), (-34, -470)], "#6a3a2a", 3, INK, 0.3, 1)
    for y in (-650, -590, -530): o += circle(4, y, 7, "#c9a050", 1.8)
    o += stroke([(4, -600), (40, -560)], 3, GOLD, opacity=0.9)
    return o
MACHEN = dict(name="machen", skin=("#f2b494", "#c9846a"), hw=1.12, hh=1.0, round=True, nose="bulb", blush="#e8806a",
              hair_col="#8a8478", brow="#6a6458", coat=("#7a6a4a", "#5a4c30"), trousers="#4a4032", sw=1.15, belly=30,
              torso_extra=waistcoat, hair_front=machen_hair, props={"point": pen, "raise": pen},
              collar_fn=lambda sw: shape([(-50, -712), (0, -680), (50, -712), (30, -690), (0, -670), (-30, -690)], "#fbf6ea", 3, INK, 0.3, 1) + stroke([(0, -690), (0, -640)], 12, "#3a2a6a"))

# ---- Preacher (like the user's priest reference): wide-brim hat, black cassock, white tabs, red sash, stubble, freckles
def priest_hat(w, h, expr):
    o = shape(P([(-190, -120), (-140, -150), (-90, -152), (-86, -196), (-30, -212), (60, -208), (96, -192), (98, -150), (150, -146), (200, -118), (150, -104), (-140, -104)], w, h), "#2a2830", 4, INK, 0.5, 2)
    o += shape(P([(-86, -170), (96, -170), (96, -148), (-86, -148)], w, h), "#a8303a", 2.6, INK, 0.3, 1)
    return o
def cassock_extra(sw, belly):
    o = ""
    for y in range(-690, -470, 34): o += circle(0, y, 5, "#4a4a56", 1.4)
    o += shape([(-76, -500), (80, -500), (82, -462), (-78, -462)], "#b8303a", 3, INK, 0.3, 1)
    o += shape([(-74, -470), (78, -470), (110, -20), (-100, -20)], "#2a2830", 4, INK, 0.4, 2)   # long skirt of the cassock
    return o
def tabs(sw):
    return shape([(-18, -712), (-2, -712), (-4, -650), (-20, -654)], "#fbf6ea", 2.4, INK, 0.2, 1) + shape([(4, -712), (20, -712), (22, -654), (6, -650)], "#fbf6ea", 2.4, INK, 0.2, 1)
def paper(x, y, a):
    return shape([(x - 10, y - 160), (x + 150, y - 180), (x + 160, y + 20), (x, y + 30)], "#f2ead2", 3, INK, 0.3, 1) + "".join(stroke([(x + 20, y - 130 + k*30), (x + 130, y - 146 + k*30)], 3, "#6a6458", opacity=0.7) for k in range(5))
PREACHER = dict(name="preacher", skin=("#f0a080", "#c47058"), hw=1.0, hh=1.22, nose="long", freckles=True, stubble="#7a4a3a",
                hair_col="#3a2414", brow="#3a2414", coat=("#2a2830", "#1a1820"), trousers="#2a2830", sw=1.05,
                torso_extra=cassock_extra, collar_fn=tabs, hair_front=priest_hat, props={"hold": paper, "raise": paper})

# ---- British "Tommy", 1914: khaki tunic, soft peaked cap, moustache, puttees
def tommy_cap(w, h, expr):
    o = shape(P([(-104, -120), (-110, -176), (-40, -204), (60, -200), (110, -176), (104, -120)], w, h), "#8a7a4a", 4, INK, 0.4, 2)
    o += shape(P([(-104, -110), (100, -110), (102, -130), (-104, -130)], w, h), "#6a5c34", 3, INK, 0.3, 1)
    o += shape(P([(40, -116), (150, -100), (152, -88), (40, -96)], w, h), "#4a3a20", 3, INK, 0.3, 1) + circle(20*w, -150*h, 12, "#c9a050", 2)
    return o
def rifle(x, y, a):
    ca, sa = math.cos(a), math.sin(a)
    def R(px, py): return (x + px*ca - py*sa, y + px*sa + py*ca)
    return stroke([R(-160, 10), R(260, 0)], 22, INK) + stroke([R(-160, 10), R(120, 4)], 14, "#7a4a28") + stroke([R(120, 4), R(260, 0)], 9, "#3a3a40")
def webbing(sw, belly):
    return stroke([(-60, -700), (60, -500)], 12, "#a89a6a") + stroke([(-76, -480), (80, -480)], 16, "#a89a6a") + "".join(shape([(x-16, -500), (x+16, -500), (x+16, -460), (x-16, -460)], "#a89a6a", 2, INK, 0.2, 1) for x in (-40, 40))
TOMMY = dict(name="tommy", skin=("#f2ac88", "#c47c5e"), hw=1.0, hh=1.1, nose="long", moustache="walrus", hair_col="#6a4a2a", brow="#4a3018",
             coat=KHAKI, trousers="#7a6c40", sw=1.08, torso_extra=webbing, hair_front=tommy_cap, props={"hold": rifle, "bent": rifle}, shoes="#3a2412")
TOMMY2 = dict(TOMMY, name="tommy2", moustache=None, stubble="#6a4a30", nose="hook", skin=("#eea888", "#c07a5e"), hh=1.18)

# ---- German soldier, 1914: field grey, covered pickelhaube
def pickel(w, h, expr):
    o = shape(P([(-108, -110), (-110, -170), (-60, -214), (40, -216), (100, -180), (110, -110)], w, h), "#8a8e78", 4, INK, 0.4, 2)
    o += shape(P([(-14, -214), (14, -214), (4, -290), (-4, -290)], w, h), "#6a6e5a", 3, INK, 0.3, 1)
    o += shape(P([(20, -112), (150, -96), (150, -84), (20, -94)], w, h), "#2a2a24", 3, INK, 0.3, 1)
    return o
GERMAN = dict(name="german", skin=("#f0b090", "#c48466"), hw=1.0, hh=1.15, nose="hook", moustache="curl", hair_col="#3a2a1a", brow="#3a2a1a",
              coat=("#7a8070", "#5a6052"), trousers="#5a6052", sw=1.08, hair_front=pickel, props={"hold": rifle}, shoes="#2a1a10")

# ---- Ghost archer (Agincourt): hood, tunic, longbow
def hood(w, h, expr):
    return shape(P([(-120, 40), (-124, -120), (-70, -210), (20, -226), (90, -190), (110, -120), (80, -150), (20, -170), (-50, -140), (-90, -60), (-96, 60)], w, h), "#4a6a3a", 3.6, INK, 0.6, 2)
def longbow(x, y, a):
    pts = [(x + 30 + 40*math.sin(t*math.pi), y - 380 + t*760) for t in [i/12 for i in range(13)]]
    return stroke(pts, 18, INK) + stroke(pts, 10, "#9a6a3a") + stroke([pts[0], (x - 20, y), pts[-1]], 2.4, "#f2e6d0")
ARCHER = dict(name="archer", skin=("#f0b090", "#c48466"), hw=0.95, hh=1.15, nose="long", stubble="#6a4a30", hair_col="#4a3020", brow="#4a3020",
              coat=("#4a6a3a", "#344c28"), trousers="#5a4a3a", sw=1.0, hair_front=hood, props={"point": longbow, "hold": longbow}, shoes="#4a3020")

# ---- Angel: white robe, wings, halo
def wings():
    o = ""
    for sx in (-1, 1):
        o += shape([(sx*20, -680), (sx*260, -900), (sx*360, -820), (sx*330, -640), (sx*260, -520), (sx*120, -500)], "#fbf6ea", 5, INK, 0.6, 2)
        for k in range(4): o += stroke([(sx*(120 + k*50), -640 + k*20), (sx*(250 + k*25), -820 + k*60)], 2.4, "#c8c0b0", opacity=0.8)
    return o
def halo(w, h, expr):
    return f'<ellipse cx="0" cy="{-250*h:.0f}" rx="{100*w:.0f}" ry="26" fill="none" stroke="#f6d050" stroke-width="12"/>' + \
        shape(P([(-100, -120), (-90, -190), (0, -214), (90, -190), (100, -120), (60, -150), (0, -160), (-60, -150)], w, h), "#f2d070", 3, INK, 0.5, 2)
ANGEL = dict(name="angel", skin=("#f6c8a8", "#d8a088"), hw=1.0, hh=1.1, nose="button", hair_col="#e8c060", brow="#b8902a",
             coat=("#fbf6ea", "#d8d0c0"), dress=("#fbf6ea", "#d8d0c0"), hem="#f6d050", back_fn=wings, hair_front=halo, blush="#f0a0a0")

# ---- Townsfolk
def bonnet(w, h, expr):
    return shape(P([(-120, 40), (-130, -110), (-80, -200), (20, -214), (100, -170), (130, -80), (90, -120), (20, -150), (-60, -130), (-96, -40), (-100, 60)], w, h), "#6a3a5a", 3.6, INK, 0.6, 2) + \
        stroke(P([(-80, 60), (-20, 150), (40, 140)], w, h), 8, "#6a3a5a")
LADY = dict(name="oldlady", skin=("#f2b8a0", "#c88a72"), hw=1.05, hh=1.05, nose="bulb", hair_col="#d8d4cc", brow="#d8d4cc", blush="#f08a8a",
            coat=("#4a3a6a", "#342850"), dress=("#4a3a6a", "#342850"), hem="#d8d0c0", hair_front=bonnet, wrinkles=1)
def bowler(w, h, expr):
    return shape(P([(-140, -112), (-96, -118), (-96, -190), (-40, -222), (40, -222), (96, -190), (96, -118), (140, -112), (100, -100), (-100, -100)], w, h), "#1a1a1e", 4, INK, 0.4, 2)
GENT = dict(name="gent", skin=("#f2ac88", "#c47c5e"), hw=1.05, hh=1.12, nose="hook", moustache="curl", hair_col="#3a2a1a", brow="#3a2a1a",
            coat=("#3a3a46", "#26262e"), trousers="#2a2a32", sw=1.1, belly=36, hair_front=bowler)
def flatcap(w, h, expr):
    return shape(P([(-104, -110), (-108, -170), (-30, -196), (70, -186), (150, -130), (110, -112)], w, h), "#6a5a4a", 4, INK, 0.4, 2)
PAPERBOY = dict(name="paperboy", skin=("#f4b898", "#cc8a6e"), hw=0.95, hh=1.0, nose="button", freckles=True, hair_col="#a85a2a", brow="#a85a2a",
                coat=("#8a6a4a", "#6a4c30"), trousers="#4a3a2a", sw=0.95, hair_front=flatcap, blush="#f0907a", v=2)

CAST = dict(machen=MACHEN, preacher=PREACHER, tommy=TOMMY, tommy2=TOMMY2, german=GERMAN, archer=ARCHER, angel=ANGEL, oldlady=LADY, gent=GENT, paperboy=PAPERBOY)
