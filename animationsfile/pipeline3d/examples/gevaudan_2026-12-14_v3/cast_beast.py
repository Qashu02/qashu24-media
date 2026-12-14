import sys, math
sys.path.insert(0,'/home/claude/look'); sys.path.insert(1,'/home/claude/taxi'); sys.path.insert(2,'/home/claude/work')
from cast_giants import *          # KING base, tricorne_wig, coat_trim, rifle, toon helpers
FBLUE, FBLUE_SH, DGREEN, DGREEN_SH = "#24306e", "#18204e", "#2e5a3a", "#1e3e28"
def cordon(sw, belly):   # Louis XV: blue cordon of the Saint-Esprit + gold buttons
    o = stroke([(-60, -700), (70, -500)], 18, "#3a6ad8") + circle(56, -520, 16, "#f2d060", 2)
    for y in (-660, -600, -540): o += circle(-10, y, 7, GOLD, 1.6)
    return o
LOUIS = dict(KING, name="louis15", hw=1.0, hh=1.16, round=False, belly=0, sw=1.04, nose="long", blush="#e88a7a",
             coat=(FBLUE, FBLUE_SH), cuff="#c8a040", trousers="#e8e0cc", torso_extra=cordon)
def drag_trim(sw, belly):
    o = shape([(-62*sw, -712), (-20, -712), (-26, -470), (-70*sw, -470)], "#c02a2a", 2.6, INK, 0.2, 1)
    for y in (-660, -600, -540): o += circle(-40*sw, y, 7, "#e0e0e0", 1.6)
    o += stroke([(-60, -700), (60, -520)], 14, "#f0ead8")
    return o
DRAGOON = dict(name="dragoon", skin=("#f0ae8c", "#c47c5e"), hw=1.0, hh=1.1, nose="long", moustache="walrus", hair_col="#4a3018", brow="#3a2414",
               coat=(DGREEN, DGREEN_SH), trousers="#d8c894", sw=1.04, cuff="#c02a2a", torso_extra=drag_trim, hair_front=tricorne_wig,
               props={"hold": rifle}, shoes="#141014")
DRAG2 = dict(DRAGOON, name="dragoon2", moustache="curl", nose="hook", hh=1.18, skin=("#eea888", "#c07a5e"))
DRAG3 = dict(DRAGOON, name="dragoon3", moustache=None, stubble="#5a3a20", nose="bulb", hw=1.08, hh=1.02)
def duh_trim(sw, belly): return drag_trim(sw, belly) + stroke([(-70, -480), (70, -480)], 16, "#c8a040") + circle(0, -480, 11, GOLD, 2)
DUHAMEL = dict(DRAGOON, name="duhamel", moustache="curl", hh=1.2, hw=0.94, chin=True, torso_extra=duh_trim, cuff="#c8a040")
def bonnet(w, h, expr):   # peasant woman's white cap (on a moustached dragoon...)
    o = shape(P([(-120, -40), (-110, -150), (0, -190), (110, -150), (122, -40), (60, -110), (-60, -110)], w, h), "#f4f0e4", 3.6, INK, 0.4, 1)
    o += stroke(P([(-110, -60), (-100, 60)], w, h), 8, "#f4f0e4") + stroke(P([(110, -60), (100, 60)], w, h), 8, "#f4f0e4")
    return o
LADY1 = dict(DRAGOON, name="lady_drag1", hair_front=bonnet, dress=("#b04a4a", "#8a3434"), hem="#f4f0e4", torso_extra=None, cuff=None)
LADY2 = dict(DRAG2, name="lady_drag2", hair_front=bonnet, dress=("#5a6aa8", "#43508a"), hem="#f4f0e4", torso_extra=None, cuff=None, lipstick="#c03040")
LADY3 = dict(DRAG3, name="lady_drag3", hair_front=bonnet, dress=("#c89a3a", "#a07a2a"), hem="#f4f0e4", torso_extra=None, cuff=None)
def hunter_trim(sw, belly): return stroke([(-60, -700), (60, -480)], 16, "#5a3a1a") + stroke([(-74, -470), (78, -470)], 18, "#3a2a18")
DENNEVAL = dict(name="denneval", skin=("#e8a888", "#b87a5e"), hw=1.04, hh=1.08, nose="bulb", moustache="walrus", hair_col="#d8d4cc", brow="#c8c4bc",
                coat=("#6a4a2a", "#4a321c"), trousers="#3a3028", sw=1.1, belly=18, torso_extra=hunter_trim, hair_front=tricorne_wig,
                props={"hold": rifle}, shoes="#2a1a10", wrinkles=True)
ANTOINE = dict(DRAGOON, name="antoine", coat=(FBLUE, FBLUE_SH), cuff="#c02a2a", moustache="curl", hh=1.14, torso_extra=coat_trim, nose="hook")
def felt_hat(w, h, expr):
    o = shape(P([(-170, -92), (170, -96), (150, -70), (-150, -66)], w, h), "#2a2218", 3.6, INK, 0.3, 1)
    o += shape(P([(-96, -92), (96, -96), (84, -196), (-84, -192)], w, h), "#3a3024", 3.8, INK, 0.4, 1)
    return o
def peasant_trim(sw, belly): return stroke([(-74, -470), (78, -470)], 16, "#2a2018") + stroke([(-30, -712), (-20, -600)], 3, INK, opacity=0.5)
CHASTEL = dict(name="chastel", skin=("#e8a684", "#b87658"), hw=0.98, hh=1.14, nose="long", moustache=None, stubble="#4a3020", hair_col="#3a2414",
               brow="#2a1a10", coat=("#7a5a34", "#5a4024"), trousers="#4a4036", sw=1.0, torso_extra=peasant_trim, hair_front=felt_hat,
               props={"hold": rifle, "point": rifle}, shoes="#2a1a10")
PEASANT = dict(name="peasant_w", skin=("#f0b090", "#c48466"), hw=0.96, hh=1.08, nose="button" , moustache=None, hair_col="#6a3a1a", brow="#4a2a14",
               coat=("#8a5a3a", "#6a4228"), dress=("#6a7a4a", "#4e5c36"), hem="#e8e0cc", hair_front=bonnet, shoes="#2a1a10", blush="#e8806a")
GENT = dict(DRAGOON, name="gent", coat=("#5a2a3a", "#3e1c28"), torso_extra=None, cuff="#e8e0cc", moustache=None, nose="bulb", round=True, hw=1.12, belly=20)
GENT2 = dict(GENT, name="gent2", coat=("#2a3a4a", "#1c2834"), nose="long", hh=1.2, round=False, moustache="curl")
def musket(x, y, a):
    """long 18th-c. flintlock: wooden stock + iron barrel, along the forearm direction"""
    ca, sa = math.cos(a), math.sin(a)
    def R(px, py): return (x + px*ca - py*sa, y + px*sa + py*ca)
    o = shape([R(-260, -10), R(-120, -26), R(60, -16), R(60, 18), R(-120, 22), R(-270, 50)], "#7a4a24", 3.6, INK, 0.3, 1)   # stock
    o += shape([R(40, -12), R(420, -10), R(420, 6), R(40, 10)], "#4a4a52", 3.2, INK, 0.2, 1)                                 # barrel
    o += shape([R(-40, -30), R(0, -30), R(0, -12), R(-40, -12)], "#8a8a92", 2.2, INK, 0.2, 1)                                # lock
    return o
for _c in (DRAGOON, DRAG2, DRAG3, DUHAMEL, DENNEVAL, ANTOINE, CHASTEL):
    _c["props"] = {"hold": musket, "point": musket}
