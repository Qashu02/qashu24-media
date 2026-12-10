import sys
sys.path.insert(0, "/home/claude/work")
from toon import *

GOLD = "#e8b83a"; NAVY = ("#26324f", "#18203a"); BRITNAVY = ("#1d2440", "#121730")

def cap_fn(top, band, peak=INK, badge=GOLD, tall=1.0):
    def f(w, h, expr):
        o = ""
        crown = P([(-104, -112), (-112, -170), (-60, -205), (40, -208), (112, -186), (118, -140), (96, -112)], w, h*tall, 0, 0)
        o += shape(crown, top, 4.2, INK, 0.5, 2)
        o += fill(P([(-104, -112), (-112, -170), (-70, -200), (-40, -150), (-50, -112)], w, h*tall), "#000", 0.3, opacity=0.18)
        o += shape(P([(-104, -96), (100, -96), (102, -124), (-104, -124)], w, h), band, 3.6, INK, 0.4, 1)
        o += shape(P([(40, -100), (150, -88), (160, -76), (110, -74), (36, -86)], w, h), peak, 3.4, INK, 0.3, 1)
        if badge: o += circle(30*w, -150*h*tall, 15, badge, 2.6) + glint(26*w, -154*h*tall, 4)
        return o
    return f

def sideburn_hair(col):
    def f(w, h, expr):
        o = shape(P([(-96, -110), (-60, -128), (-30, -118), (-44, -60), (-70, 10), (-96, 0), (-104, -60)], w, h), col, 3, INK, 0.5, 1)
        o += shape(P([(-20, -114), (30, -116), (20, -100), (-14, -96)], w, h), col, 2.4, INK, 0.3, 1)
        return o
    return f

# ---- Count Felix von Luckner: big, square-jawed, smug sleepy eyes, captain's cap, navy peacoat
def luckner_collar(sw):
    o = shape([(-62, -712), (0, -660), (62, -712), (40, -728), (0, -700), (-40, -728)], "#f2ead6", 3, INK, 0.3, 1)
    for y in (-650, -580, -510):
        for x in (-30, 30): o += circle(x*sw, y, 9, GOLD, 2.2)
    return o
LUCKNER = dict(name="luckner", skin=("#f0a27e", "#c26f55"), hw=1.12, hh=1.12, chin=True, nose="bulb", blush="#e8765e",
               hair_col="#5a3a22", brow="#4a2c18", coat=NAVY, trousers="#1d2236", sw=1.28, belly=18, cuff=GOLD,
               collar_fn=luckner_collar, chin_dimple=True,
               hair_front=lambda w, h, e: sideburn_hair("#5a3a22")(w, h, e) + cap_fn("#f4f0e6", "#1a1f33")(w, h, e))

# ---- Schmidt as the captain's "wife": blonde braided wig, cloth tied round jaw (toothache), dress, stubble
def wig_back(w, h):
    o = shape(P([(-120, -60), (-116, -150), (-60, -196), (40, -198), (100, -160), (116, -80), (110, 60), (60, 90), (-40, 120), (-110, 110), (-126, 40)], w, h), "#f2cf5a", 3.6, INK, 0.6, 2)
    o += stroke(P([(-110, 100), (-130, 190), (-118, 260)], w, h), 26, "#e0b840") + stroke(P([(-110, 100), (-130, 190), (-118, 260)], w, h), 3, INK, opacity=0.6)
    return o
def wig_front(w, h, expr):
    o = shape(P([(-104, -110), (-70, -180), (0, -196), (70, -176), (98, -120), (60, -138), (20, -120), (-20, -140), (-60, -110), (-90, -60)], w, h), "#f6d866", 3.4, INK, 0.5, 2)
    for x in (-60, -20, 30): o += stroke(P([(x, -180), (x+14, -130)], w, h), 2, "#b8902a", opacity=0.7)
    # toothache cloth: white band under jaw tied in a knot on top
    o += stroke(P([(-70, 40), (-40, 150), (40, 160), (86, 100)], w, h), 26, INK, taper=(0.05, 0.05)) + stroke(P([(-70, 40), (-40, 150), (40, 160), (86, 100)], w, h), 19, "#fbf6ea", taper=(0.05, 0.05))
    o += shape(P([(-30, -196), (-10, -240), (10, -210), (40, -244), (40, -196)], w, h), "#fbf6ea", 3, INK, 0.4, 1)
    return o
SCHMIDT = dict(name="schmidt", skin=("#f2b08e", "#c97b60"), hw=1.0, hh=1.08, nose="long", blush="#f07a7a", stubble="#5a4a40",
               hair_col="#c9a030", brow="#3a2a18", hair_back=wig_back, hair_front=wig_front,
               coat=("#d8607a", "#a84058"), dress=("#d8607a", "#a84058"), hem="#fbf6ea", lid="#9fb4e8",
               collar_fn=lambda sw: shape([(-58, -712), (58, -712), (40, -680), (0, -664), (-40, -680)], "#fbf6ea", 3, INK, 0.3, 1))

# ---- British boarding officer: long head, pencil moustache, white-topped cap, white gloves
def brit_collar(sw):
    o = shape([(-60, -712), (0, -640), (60, -712)], "#f2ead6", 3, INK, 0.3, 1) + stroke([(0, -690), (0, -640)], 10, INK)
    for y in (-620, -540):
        for x in (-26, 26): o += circle(x*sw, y, 8, GOLD, 2)
    o += stroke([(-70, -470), (-60, -478), (70, -478)], 4, GOLD)
    return o
BRIT = dict(v=2, name="brit", skin=("#f4b393", "#c9846a"), hw=0.92, hh=1.25, nose="long", moustache="pencil", hair_col="#3a2414",
            brow="#3a2414", coat=("#2a2a2e", "#18181c"), trousers="#18181c", sw=1.0, glove="#fbf6ea", cuff=GOLD, collar_fn=brit_collar,
            hair_front=lambda w, h, e: sideburn_hair("#3a2414")(w, h, e) + cap_fn("#141a30", "#e8b83a", tall=1.1)(w, h, e))

# ---- Fiji police inspector: pith helmet, khaki, walrus moustache, megaphone
def helmet(w, h, expr):
    o = shape(P([(-130, -96), (-104, -150), (-60, -200), (0, -214), (60, -204), (110, -160), (140, -100), (160, -86), (-150, -84)], w, h), "#f0e2bc", 4, INK, 0.5, 2)
    o += shape(P([(-110, -110), (120, -110), (124, -96), (-112, -96)], w, h), "#b89a62", 3, INK, 0.3, 1)
    o += fill(P([(-104, -150), (-60, -200), (-40, -180), (-70, -110), (-110, -110)], w, h), "#000", 0.3, opacity=0.12)
    return o
def megaphone(x, y, a):
    ca, sa = math.cos(a), math.sin(a)
    def R(px, py): return (x + px*ca - py*sa, y + px*sa + py*ca)
    return shape([R(0, -14), R(150, -60), R(160, 0), R(150, 60), R(0, 14)], "#c9a050", 3.6, INK, 0.4, 1) + shape(ellipse_pts(*R(155, 0), 12, 60, 10, a), "#8a6a30", 3, INK, 0.3, 1)
def khaki_collar(sw):
    o = shape([(-60, -712), (0, -670), (60, -712)], "#c9b07a", 3, INK, 0.3, 1)
    o += stroke([(-70, -480), (70, -480)], 18, "#5a3a20") + circle(0, -480, 12, GOLD, 2)
    o += stroke([(-60, -700), (60, -500)], 10, "#5a3a20", opacity=0.9)
    return o
POLICE = dict(name="police", skin=("#f2a885", "#c47a5c"), hw=1.05, hh=1.15, nose="hook", moustache="walrus", hair_col="#6a4a2a",
              brow="#4a3018", coat=("#c9b07a", "#a08a58"), trousers="#c9b07a", sw=1.1, belly=30, collar_fn=khaki_collar,
              hair_front=helmet, props={"shout": megaphone}, shoes="#3a2412")

# ---- Fijian constable: red tunic, white sulu (skirt), barefoot (kept simple as dark shoes off: use sandals colour)
def sulu_extra(sw, belly):
    return shape([(-74, -470), (0,-470), (76, -470), (80,-400),(84,-300),(90, -200), (0,-200), (-86, -200),(-82,-300),(-78,-400)], "#fbf6ea", 4, INK, 0.2, 2) + ticks(-70, -440, 80, -220, 6, 30, 1.6, FINE, opacity=0.5)
def wild_hair(w, h, expr):
    return shape(P([(-110, -60), (-120, -150), (-70, -210), (0, -224), (70, -210), (110, -150), (96, -100), (40, -128), (-20, -120), (-80, -100)], w, h), "#1c120c", 3.4, INK, 0.7, 2)
CONSTABLE = dict(name="constable", skin=("#8a5a3a", "#5e3a24"), hw=1.05, hh=1.1, nose="bulb", hair_col="#1c120c", brow="#1c120c",
                 coat=("#c0302a", "#8a2018"), trousers="#5e3a24", sw=1.15, torso_extra=sulu_extra, shoes="#5e3a24",
                 hair_front=wild_hair, collar_fn=lambda sw: stroke([(-70, -480), (70, -480)], 14, "#fbf6ea"))

# ---- Prisoner captain (captured ship): grey beard, bowler-ish cap, brown coat
def beard_cap(w, h, expr):
    o = shape(P([(-60, 40), (-30, 150), (20, 190), (70, 150), (90, 96), (60, 110), (20, 120), (-10, 100)], w, h), "#d8d4cc", 3.2, INK, 0.6, 2)
    return o + cap_fn("#3a3a48", "#2a2a34", badge=None)(w, h, expr)
PRISONER = dict(name="prisoner", skin=("#f0b090", "#c48466"), hw=1.0, hh=1.1, nose="bulb", hair_col="#d8d4cc", brow="#d8d4cc",
                coat=("#7a5a3a", "#5a402a"), trousers="#3a3030", sw=1.12, belly=26, hair_front=beard_cap, blush="#e8806a")

# ---- German sailor extra: striped shirt, flat cap with ribbons
def sailor_cap(w, h, expr):
    o = shape(P([(-108, -140), (-112, -190), (-40, -222), (40, -222), (104, -190), (104, -140), (0, -128)], w, h), "#1a2036", 3.6, INK, 0.4, 1)
    o += shape(P([(-110, -150), (104, -150), (104, -132), (-110, -132)], w, h), "#fbf6ea", 2.6, INK, 0.3, 1)
    o += stroke(P([(-104, -140), (-150, -60)], w, h), 8, INK) + stroke(P([(-104, -140), (-136, -50)], w, h), 8, INK)
    return o
def stripes(sw, belly):
    o = ""
    for y in range(-690, -460, 40): o += stroke([(-70, y), (74, y)], 9, "#26324f", opacity=0.9)
    return o
SAILOR = dict(name="sailor", skin=("#f0a888", "#c47a5e"), hw=0.98, hh=1.12, nose="long", hair_col="#6a4a2a", brow="#4a3018",
              coat=("#fbf6ea", "#d8d0c0"), trousers="#26324f", sw=1.05, torso_extra=stripes, hair_front=sailor_cap, stubble="#5a4030")

SCHMIDT_LADY = dict(SCHMIDT, name="schmidtlady", stubble=None, lipstick="#d8303a", blush="#f08a8a", lid="#9fb4e8")
ALL = dict(schmidtlady=SCHMIDT_LADY, luckner=LUCKNER, schmidt=SCHMIDT, brit=BRIT, police=POLICE, constable=CONSTABLE, prisoner=PRISONER, sailor=SAILOR)
