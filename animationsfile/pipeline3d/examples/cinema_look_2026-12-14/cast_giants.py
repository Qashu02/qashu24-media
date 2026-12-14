import sys, math
sys.path.insert(0, "/home/claude/taxi"); sys.path.insert(1, "/home/claude/work")
from cast_x import *          # toon helpers, rifle, INK, GOLD ...
PBLUE, PBLUE_SH, RED, BUFF = "#2c3c78", "#1e2a58", "#b42a2a", "#d8c894"
def tricorne_wig(w, h, expr):          # king: powdered wig curls under a gold-laced black tricorne
    o = ""
    for sx in (-1, 1):
        for k in range(2): o += shape(ellipse_pts(sx*92*w, (-70 + k*34)*h, 18*w, 16*h, 12), "#e6e4dc", 2.6, INK, 0.3, 1)
    tri = P([(-150, -112), (150, -116), (96, -196), (0, -178), (-96, -196)], w, h)
    o += shape(tri, "#1c1c22", 4.2, INK, 0.4, 2)
    o += stroke(P([(-150, -112), (-96, -196)], w, h), 7, GOLD) + stroke(P([(150, -116), (96, -196)], w, h), 7, GOLD) + stroke(P([(-140, -118), (140, -120)], w, h), 7, GOLD)
    o += circle(20*w, -128*h, 11, "#1c1c22", 2) + circle(20*w, -128*h, 6, GOLD, 1)
    return o
def mitre(w, h, expr):                 # giant: tall brass-fronted grenadier mitre cap
    cap = P([(-96, -96), (96, -96), (62, -240), (0, -330), (-62, -240)], w, h)
    o = shape(cap, RED, 4.2, INK, 0.4, 2)
    o += shape(P([(-90, -100), (90, -100), (56, -236), (0, -314), (-56, -236)], w, h), "#d8b048", 3.4, INK, 0.3, 1)   # brass plate
    o += shape(P([(-34, -180), (34, -180), (0, -250)], w, h), "#b8902a", 2, INK, 0.2, 1) + circle(0, -150*h, 22, "#f0d070", 2)
    o += circle(0, -330*h, 18, "#f2efe6", 2.6)  # pompom
    o += shape(P([(-100, -88), (100, -88), (100, -110), (-100, -110)], w, h), PBLUE, 3, INK, 0.3, 1)
    return o
def coat_trim(sw, belly):
    o = shape([(-62*sw, -712), (-20, -712), (-26, -470), (-70*sw, -470)], RED, 2.6, INK, 0.2, 1)   # red lapel facing
    for y in (-660, -610, -560, -510): o += circle(-40*sw, y, 7, GOLD, 1.6)
    o += stroke([(-74*sw, -470), (78*sw, -470)], 14, "#f0ead8")   # white belt
    return o
def king_star(sw, belly):
    o = coat_trim(sw, belly) + stroke([(-60, -700), (70, -520)], 16, "#f2a020") # orange sash (Black Eagle)
    o += circle(40, -600, 16, "#f4f0e0", 2) + circle(40, -600, 8, "#1a1a1a", 1)
    return o
KING = dict(name="fw_king", skin=("#f2b49a", "#c8866a"), hw=1.16, hh=1.0, round=True, nose="bulb", moustache=None, hair_col="#ecebe4",
            brow="#9a8a7a", blush="#e86a5a", coat=(PBLUE, PBLUE_SH), trousers=BUFF, sw=1.18, belly=26, cuff=RED,
            hair_front=tricorne_wig, torso_extra=king_star, shoes="#141014")
GIANT = dict(name="pg_giant", skin=("#eeaa88", "#c07a5e"), hw=0.96, hh=1.18, chin=True, nose="long", moustache="curl", hair_col="#4a2e18",
             brow="#3a2414", coat=(PBLUE, PBLUE_SH), trousers=BUFF, sw=1.0, cuff=RED, hair_front=mitre, torso_extra=coat_trim,
             props={"hold": rifle}, shoes="#141014")
