import sys, math
E='/home/claude/qashu24-media/animationsfile/pipeline3d/examples/'
sys.path[:0]=['/home/claude/work','/home/claude/work/celkit',E+'mons_2026-12-11_parallax',E+'taxis_2026-12-13_parallax',E+'tanga_2026-12-12_parallax']
from toon import *
from cast import cap_fn, GOLD
from cast_m import TOMMY, TOMMY2, GERMAN, pickel, rifle, KHAKI, webbing
from cast_x import POILU, POILU2, telegram
from cast_t import AITKEN

# Australian digger: slouch hat with the left brim pinned up + rising-sun badge
def slouch(w, h, expr):
    o = shape(P([(-210, -110), (-120, -128), (120, -128), (220, -112), (230, -96), (-200, -92)], w, h), "#8a6a3e", 4, INK, 0.4, 1)
    o += shape(P([(-110, -120), (-104, -200), (-40, -232), (60, -230), (108, -198), (112, -120)], w, h), "#9a7a4a", 4.2, INK, 0.5, 2)
    o += stroke(P([(-4, -228), (0, -160)], w, h), 5, "#6a5030", opacity=0.8)
    o += shape(P([(-108, -132), (110, -132), (112, -150), (-106, -152)], w, h), "#4a3a22", 3, INK, 0.3, 1)
    o += shape(P([(-210, -110), (-200, -230), (-160, -250), (-120, -130)], w, h), "#8a6a3e", 4, INK, 0.4, 1)   # pinned-up side brim
    o += circle(-170*w, -190*h, 16, GOLD, 2.4)
    return o
AUSSIE = dict(TOMMY2, name="aussie", hair_front=slouch, moustache=None, stubble="#7a5a38", nose="bulb", skin=("#f0a47e", "#c27658"),
              hw=1.06, hh=1.08, blush="#e8806a", hair_col="#b07a3a", brow="#8a5a28")
# old Tommy gunner, 1918 (the one who remembers)
OLD = dict(TOMMY, name="oldtommy", moustache="walrus", hair_col="#9a9690", brow="#9a9690", stubble="#8a8680", hh=1.14)

# French engineer with a coil of chain
def chain(x, y, a):
    o = ""
    for k in range(9):
        cx, cy = x - 40 + k*18, y - 120 + 30*math.sin(k*0.7) + k*22
        o += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="16" ry="11" fill="none" stroke="#1a1410" stroke-width="10"/>'
        o += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="16" ry="11" fill="none" stroke="#9aa0a8" stroke-width="5"/>'
    return o
def kepi(w, h, expr):
    o = shape(P([(-96, -110), (-90, -230), (-30, -244), (70, -240), (96, -224), (104, -110)], w, h), "#6a7aa8", 4, INK, 0.4, 2)
    o += shape(P([(-100, -106), (106, -106), (108, -132), (-100, -132)], w, h), "#2a3058", 3, INK, 0.3, 1)
    o += shape(P([(40, -110), (160, -96), (162, -84), (40, -92)], w, h), INK, 3, INK, 0.3, 1)
    return o
ENGINEER = dict(POILU, name="engineer", hair_front=kepi, props={"hold": chain, "chest": chain, "point": chain, "raise": chain})
# British artillery officer (gunner): pompous red-band cap
OFFICER = dict(AITKEN, name="gunofficer", props={"point": None} if False else AITKEN.get("props", {}))
GERM = GERMAN
GERM2 = dict(GERMAN, name="german2", moustache="walrus", nose="bulb", hw=1.08, hh=1.04)
