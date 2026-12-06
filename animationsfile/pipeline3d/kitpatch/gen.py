"""Generic character builder: describe a character with a spec dict, get a full rig
(heads per expression+mouth, body with neck under collar, tapered sleeve arms with hands)
registered into cast.RIGS so kit.rig.char_layers can pose it.

Skeleton (char space, y down, feet on y=0): legs to -470, torso to -712, neck -760..-690,
neck pivot (0,-735), head drawn around head_at (0,-900), shoulders (+-sw, -668).
Height differences: use pose["s"]. Width differences: spec["sw"], spec["belly"].
"""
import math
from kit.ink import *
from kit import cast as C
from kit.cast import eye, brow, mouth, hand, sleeve, T, EXPR, HAIR, TOOTH, GOLD

DEF = dict(skin=("#e8826a", "#b5564a", "#f6a990"), coat=("#2c3e94", "#1d2a68"), trousers="#3a2a40",
           shirt="#f8f1e4", tie="#a52a22", hair="#1c0f0c", hair_style="short", facial="none", hat="none",
           hat_col=("#1c0f0c", "#3a3040"), nose="long", head_w=104, jaw=1.0, chin=0, ears=1.0, specs=False,
           gold_tooth=False, gap_teeth=False, jowls=False, brow_col=None, robe=False, sw=112, belly=0,
           cuff=None, shoes="#1c0f0c", pattern=None, cheeks=None, eye_size=1.0, wrinkles=1, sleeve2=None, prop_hand=None)

def _skull(w, jaw, chin, drop):
    j = w*jaw
    return [(0, -175), (w*0.65, -160), (w*1.0, -105), (w*1.07, -25), (j*0.98, 50), (j*0.75, 112+drop*0.6), (j*0.37, 150+drop+chin),
            (0, 158+drop+chin), (-j*0.37, 150+drop+chin), (-j*0.75, 112+drop*0.6), (-j*0.98, 50), (-w*1.07, -25), (-w*1.0, -105), (-w*0.65, -160)]

def head_fn(name, sp):
    SK, SS, SH = sp["skin"]
    def head(expr="neutral", m=None):
        seed(name + "_head")
        eyes, bi, bo, md = EXPR[expr]; m = m or md
        if m == "grin" and sp.get("no_grin"): m = "smile"
        drop = 38 if m == "drop" else (14 if m in ("wide", "o", "toothless") else 0)
        w = sp["head_w"]; jaw = sp["jaw"]; chin = sp["chin"]
        o = ""
        hs = sp["hair_style"]; hc = sp["hair"]
        if hs in ("bob", "long"):   # back hair behind skull
            back = [(-w*1.15, -40), (-w*1.13, -120), (-w*0.7, -170), (0, -182), (w*0.7, -170), (w*1.13, -120), (w*1.17, -30),
                    (w*1.12, 90 if hs == "long" else 60), (w*0.86, 110 if hs == "long" else 80), (w*0.6, 20), (-w*0.6, 20), (-w*0.86, 110 if hs == "long" else 80), (-w*1.12, 90 if hs == "long" else 60)]
            o += shape(back, hc, 3.4, INK, 0.7, 2)
        # ears
        for sx in (-1, 1):
            e = ellipse_pts(sx*w*1.07, 5, 20*sp["ears"], 30*sp["ears"], 10)
            o += shape(e, SK, 3, INK, 0.5, 1)
            o += stroke([(sx*w*1.09, -8), (sx*w*1.14, 8), (sx*w*1.07, 20)], 2, FINE)
        sk = _skull(w, jaw, chin, drop)
        o += fill(sk, SK, 0.8)
        j = w*jaw
        o += fill([(w*0.58, 20), (w, 0), (j*0.96, 60), (j*0.67, 115+drop*0.6), (w*0.48, 90)], SS, 0.6, opacity=0.85)
        o += fill(T(ellipse_pts(0, 0, 22, 12, 8), -w*0.6, 40), SH, 0.4)
        if sp["jowls"]:
            o += stroke([(-j*0.8, 70), (-j*0.62, 128+drop*0.6), (-j*0.3, 150+drop+chin)], 2.2, FINE, opacity=0.8)
            o += stroke([(j*0.8, 70), (j*0.62, 128+drop*0.6), (j*0.3, 150+drop+chin)], 2.2, FINE, opacity=0.8)
            o += stroke([(-40, 165+drop+chin), (0, 172+drop+chin), (40, 165+drop+chin)], 2.4, INK, opacity=0.9)  # second chin
        if sp["cheeks"]:
            for sx in (-1, 1):
                o += fill(T(ellipse_pts(0, 0, 18, 10, 8), sx*w*0.55, 58), sp["cheeks"], 0.3, opacity=0.65)
        o += outline(sk, 4.2, INK, 3)
        # hair (front)
        if hs == "cowlick":
            hair = [(-w*1.04, -50), (-w*1.07, -112), (-w*0.75, -168), (-w*0.1, -188), (w*0.4, -186), (w*0.85, -160), (w*1.07, -105), (w*1.04, -55),
                    (w*0.92, -80), (w*0.6, -118), (w*0.15, -130), (-w*0.3, -126), (-w*0.75, -98), (-w*0.92, -60)]
            o += shape(hair, hc, 3, INK, 0.6, 2)
            lick = [(-w*0.1, -184), (-w*0.25, -250), (w*0.15, -290), (w*0.45, -262), (w*0.2, -240), (w*0.12, -205), (w*0.25, -186)]
            o += shape(lick, hc, 3, INK, 0.4, 2)
            for i in range(7):
                o += stroke([(-w*0.8+i*w*0.25, -120-abs(i-3)*4), (-w*0.6+i*w*0.2, -170)], 1.6, "#6b4a3a", opacity=0.7)
        elif hs == "short":
            hair = [(-w*1.04, -55), (-w*1.07, -110), (-w*0.77, -168), (0, -186), (w*0.77, -168), (w*1.07, -110), (w*1.04, -55),
                    (w*0.9, -90), (w*0.4, -128), (0, -134), (-w*0.4, -128), (-w*0.9, -90)]
            o += shape(hair, hc, 3, INK, 0.6, 2)
            o += ticks(-w*0.8, -170, w*0.8, -135, 14, 6, 1.4, "#6b5a6a", opacity=0.7)
        elif hs == "fringe_bald":   # bald dome with side fringes
            o += fill(T(ellipse_pts(0, 0, 30, 14, 8), -w*0.3, -140), SH, 0.4, opacity=0.8)
            o += glint(-w*0.35, -150, 7)
            for sx in (-1, 1):
                fr = [(sx*w*1.06, -20), (sx*w*1.1, -90), (sx*w*0.92, -130), (sx*w*1.0, -96), (sx*w*0.86, -110), (sx*w*0.95, -60), (sx*w*0.92, -20)]
                o += shape(fr, hc, 2.6, INK, 0.5, 1)
        elif hs == "bob":
            fr = [(-w*1.0, -40), (-w*0.96, -118), (-w*0.48, -160), (w*0.2, -164), (w*0.77, -140), (w*1.0, -90), (w*1.02, -30), (w*0.92, -60),
                  (w*0.85, -40), (w*0.77, -86), (w*0.38, -100), (0, -88), (-w*0.2, -100), (-w*0.48, -86), (-w*0.77, -80), (-w*0.86, -40)]
            o += shape(fr, hc, 3, INK, 0.5, 2)
        elif hs == "wild":
            for sx in (-1, 1):
                tuft = [(sx*w*0.7, -120), (sx*w*1.1, -160), (sx*w*0.96, -128), (sx*w*1.3, -132), (sx*w*1.0, -105), (sx*w*1.22, -90), (sx*w*0.92, -86), (sx*w*0.96, -60)]
                o += shape(tuft, hc, 2.4, INK, 0.6, 1)
            o += ticks(-w*0.8, -150, w*0.8, -100, 16, 4, 1.2, FINE, opacity=0.6)
        elif hs == "tonsure":
            hair = [(-w*1.05, -40), (-w*1.08, -110), (-w*0.6, -150), (w*0.6, -150), (w*1.08, -110), (w*1.05, -40), (w*0.9, -70), (w*0.5, -110), (-w*0.5, -110), (-w*0.9, -70)]
            o += shape(hair, hc, 3, INK, 0.6, 2)
            o += fill(T(ellipse_pts(0, 0, w*0.55, 30, 10), 0, -160), SK, 0.4)
        # wrinkles
        for k in range(sp["wrinkles"]):
            o += stroke([(-w*0.35, -66+k*12), (w*0.3, -70+k*12)], 1.5, FINE, opacity=0.65)
        es = sp["eye_size"]
        bc = sp["brow_col"] or INK
        for sx in (-1, 1):
            o += eye(sx*w*0.37, -12, 22*es, 18*es, eyes, (0.35, 0) if expr == "neutral" else (0, 0))
            o += stroke([(sx*w*0.37-20*sx, 14), (sx*w*0.37+18*sx, 16)], 1.5, FINE, opacity=0.7)
            if sp["jowls"] or sp["wrinkles"] > 1:
                o += stroke([(sx*w*0.37-16*sx, 23), (sx*w*0.37+14*sx, 24)], 1.3, FINE, opacity=0.6)
            o += brow(sx*w*0.39, -48, 46, bi, bo, 8, bc)
            if sp["specs"]:
                o += outline(ellipse_pts(sx*w*0.37, -12, 31*es, 28*es, 16), 2.6, INK, 2)
                o += glint(sx*w*0.37+14, -28, 5)
        if sp["specs"]:
            o += stroke([(-6, -16), (0, -20), (6, -16)], 2.4, INK)
        # nose
        nk = sp["nose"]
        if nk == "long":
            nose = [(-4, -6), (6, -4), (28, 52), (30, 64), (16, 70), (0, 66), (-10, 58), (-6, 30)]
            o += fill(nose, SK, 0.4); o += fill([(8, 0), (28, 52), (30, 64), (18, 66)], SS, 0.3, opacity=0.9)
            o += stroke([(4, -4), (20, 30), (30, 58), (24, 70), (10, 70)], 3.6, INK, taper=(0.3, 0.2)); o += stroke([(-10, 60), (-2, 66)], 2.4, INK)
        elif nk == "bulb":
            o += fill([(-6, -4), (6, -4), (10, 30), (-10, 30)], SK, 0.3)
            o += shape(ellipse_pts(2, 48, 28, 24, 12), "#d46a5a", 3.4, INK, 0.4, 2)
            o += fill(T(ellipse_pts(0, 0, 8, 5, 8), -8, 40), SH, 0.2); o += ticks(-14, 38, 18, 64, 6, 3, 1.1, FINE)
        elif nk == "hook":
            nose = [(-4, -8), (8, -8), (34, 30), (30, 58), (8, 62), (-6, 52), (0, 40)]
            o += fill(nose, SK, 0.4); o += fill([(12, 0), (34, 30), (30, 58), (22, 58)], SS, 0.3, opacity=0.9)
            o += stroke([(4, -6), (26, 16), (36, 34), (30, 58), (12, 64)], 3.6, INK, taper=(0.3, 0.2)); o += stroke([(-6, 50), (2, 58)], 2.4, INK)
        else:  # button
            o += shape(ellipse_pts(2, 40, 16, 14, 10), SK, 3.2, INK, 0.4, 2)
            o += stroke([(-8, 46), (-2, 50)], 2, INK)
        o += stroke([(-w*0.3, 60), (-w*0.44, 98+drop*0.4)], 2.2, FINE, opacity=0.8)
        o += stroke([(w*0.38, 62), (w*0.52, 98+drop*0.4)], 2.2, FINE, opacity=0.8)
        my = 96 + drop*0.25
        mw = 74 if m != "grin" else 96
        o += mouth(4, my, mw, m, gap_teeth=sp["gap_teeth"])
        if sp["gold_tooth"] and m in ("grin", "open", "wide"):
            o += shape([(-14, my+2), (-2, my+2), (-3, my+18), (-13, my+18)], GOLD, 1.6, INK, 0.2, 1) + glint(-8, my+8, 4)
        fh = sp["facial"]
        if fh in ("moustache", "beard", "full"):
            mus = [(-4, 78), (-30, 76), (-56, 84), (-66, 96), (-58, 92), (-36, 86), (0, 84), (36, 86), (58, 92), (66, 96), (56, 84), (30, 76), (4, 78)]
            o += shape(mus, hc, 2.4, INK, 0.4, 1)
        if fh in ("beard", "full"):
            bd = [(-j*0.86, 60), (-j*0.7, 120+drop*0.6), (-j*0.45, 190+drop+chin), (-j*0.2, 214+drop+chin), (0, 232+drop+chin), (j*0.2, 214+drop+chin),
                  (j*0.45, 190+drop+chin), (j*0.7, 120+drop*0.6), (j*0.86, 60), (j*0.6, 96), (30, my+30+drop*0.3), (-30, my+30+drop*0.3), (-j*0.6, 96)]
            o += shape(bd, hc, 3, INK, 0.8, 2)
            for i in range(8):  # barbed hair marks
                x = -j*0.6 + i*j*0.17
                o += stroke([(x, 140+drop), (x+4, 170+drop+chin)], 1.6, "#6b5a5a", opacity=0.7)
        if fh == "stubble":
            o += ticks(w*0.38, 108, w*0.88, 140+drop*0.6, 12, 5, 1.2, FINE); o += ticks(-w*0.88, 108, -w*0.38, 140+drop*0.6, 12, 5, 1.2, FINE)
        if fh == "chops":
            for sx in (-1, 1):
                ch = [(sx*w*1.02, -20), (sx*w*1.0, 60), (sx*j*0.8, 118), (sx*j*0.55, 110), (sx*w*0.75, 40), (sx*w*0.88, -20)]
                o += shape(ch, hc, 2.6, INK, 0.5, 1)
        o += ticks(-w*0.85, 20, -w*0.45, 60, 6, 4, 1.1, FINE, opacity=0.5)
        if sp.get("bun"):
            o += circle(0, -200, 58, hc, 3.2); o += stroke([(-30, -205), (25, -190)], 2, INK, opacity=0.5)
        # hats
        ht = sp["hat"]; h1, h2 = sp["hat_col"]
        if ht == "tricorn":
            o += shape([(-w*1.5, -120), (-w*0.9, -230), (0, -200), (w*0.9, -230), (w*1.5, -120), (w*0.6, -150), (0, -138), (-w*0.6, -150)], h1, 3.6, INK, 0.6, 2)
            o += stroke([(-w*1.3, -130), (-w*0.6, -160), (0, -150), (w*0.6, -160), (w*1.3, -130)], 3, h2)
        elif ht == "top":
            o += shape([(-w*0.8, -150), (-w*0.75, -340), (w*0.75, -340), (w*0.8, -150)], h1, 3.6, INK, 0.5, 2)
            o += shape([(-w*1.25, -150), (w*1.25, -150), (w*1.1, -128), (-w*1.1, -128)], h1, 3.4, INK, 0.4, 1)
            o += fill([(-w*0.79, -190), (w*0.79, -190), (w*0.79, -166), (-w*0.79, -166)], h2, 0.3)
        elif ht == "mitre":
            o += shape([(-w*0.95, -130), (-w*0.85, -260), (0, -390), (w*0.85, -260), (w*0.95, -130)], h1, 3.6, INK, 0.5, 2)
            o += fill([(-14, -140), (14, -140), (14, -370), (0, -386), (-14, -370)], h2, 0.3)
            o += fill([(-w*0.95, -150), (w*0.95, -150), (w*0.95, -128), (-w*0.95, -128)], h2, 0.3)
            o += stroke([(-w*0.5, -250), (0, -300), (w*0.5, -250)], 2.4, GOLD); o += glint(0, -320, 8)
        elif ht == "biretta":   # square black cap
            o += shape([(-w*1.0, -125), (-w*0.95, -215), (w*0.95, -215), (w*1.0, -125)], h1, 3.4, INK, 0.5, 2)
            for x in (-w*0.5, 0, w*0.5):
                o += stroke([(x, -215), (x+8, -250), (x+16, -215)], 4, h1)
            o += circle(8, -262, 12, h2, 2.4)
        elif ht == "cowboy":
            o += shape([(-w*0.82, -118), (-w*0.86, -200), (-w*0.55, -262), (-w*0.15, -238), (0, -226), (w*0.15, -238), (w*0.55, -262), (w*0.86, -200), (w*0.82, -118)], h1, 3.6, INK, 0.6, 2)
            o += fill([(-w*0.84, -150), (w*0.84, -150), (w*0.83, -124), (-w*0.83, -124)], h2, 0.3)
            o += shape([(-w*1.95, -96), (-w*1.6, -128), (-w*0.9, -126), (0, -122), (w*0.9, -126), (w*1.6, -128), (w*1.95, -96), (w*1.55, -106), (w*0.9, -100), (0, -96), (-w*0.9, -100), (-w*1.55, -106)], h1, 3.4, INK, 0.5, 2)
            o += stroke([(-w*0.5, -236), (0, -212), (w*0.5, -236)], 2.4, h2, opacity=0.8)
        elif ht == "bowler":
            o += shape([(-w*0.85, -118), (-w*0.8, -200), (0, -250), (w*0.8, -200), (w*0.85, -118)], h1, 3.6, INK, 0.6, 2)
            o += fill([(-w*0.86, -150), (w*0.86, -150), (w*0.85, -126), (-w*0.85, -126)], h2, 0.3)
            o += shape([(-w*1.25, -112), (w*1.25, -112), (w*1.1, -96), (-w*1.1, -96)], h1, 3.2, INK, 0.4, 1)
            o += glint(-w*0.35, -210, 8)
        elif ht == "lady":
            o += shape([(-w*1.9, -110), (-w*1.2, -150), (-w*0.7, -210), (0, -230), (w*0.7, -210), (w*1.2, -150), (w*1.9, -110), (w*1.3, -120), (0, -126), (-w*1.3, -120)], h1, 3.4, INK, 0.5, 2)
            o += fill([(-w*0.75, -150), (w*0.75, -150), (w*0.72, -130), (-w*0.72, -130)], h2, 0.3)
            for k, (fx, fy) in enumerate([(w*0.55, -170), (w*0.85, -158), (w*0.3, -180)]):
                o += circle(fx, fy, 16 - k*3, ["#e2463b", "#f2c14e", "#ff8ab0"][k], 2.2)
            o += stroke([(-w*0.6, -205), (-w*1.2, -280), (-w*0.9, -310)], 9, "#f8f1e4", taper=(0.1, 0.4))
        elif ht == "cap":
            o += shape([(-w*1.08, -110), (-w*0.9, -190), (0, -212), (w*0.9, -190), (w*1.08, -110), (w*1.4, -96), (w*1.0, -92), (-w*1.0, -100)], h1, 3.4, INK, 0.6, 2)
            o += dash_rows(-w*0.8, -190, w*0.8, -120, 3, 8, 10, 1.4, h2, opacity=0.6)
        return f'<g transform="translate(0,-12) scale({sp.get("head_scale",1.2)})">' + o + '</g>'
    return head

def body_fn(name, sp):
    SK, SS, SH = sp["skin"]
    def body():
        seed(name + "_body")
        o = ""
        c1, c2 = sp["coat"]; sw = sp["sw"]; bl = sp["belly"]
        if not sp["robe"]:
            for sx in (-1, 1):
                leg = [(sx*12, -470), (sx*(70+bl*0.3), -470), (sx*66, -40), (sx*20, -40)]
                o += shape(leg, sp["trousers"], 3.4, INK, 0.6, 2)
                shoe = [(sx*10, -46), (sx*76, -50), (sx*104 if sx > 0 else sx*88, -18), (sx*98 if sx > 0 else sx*84, 0), (sx*10, 0)]
                o += shape(shoe, sp["shoes"], 3, INK, 0.5, 1); o += glint(sx*58, -30, 5)
            o += stroke([(-40, -300), (-44, -120)], 1.8, FINE, opacity=0.6); o += stroke([(42, -320), (46, -140)], 1.8, FINE, opacity=0.6)
        neck = [(-38, -760), (38, -760), (42, -690), (-42, -690)]
        o += fill(neck, SK, 0.4); o += fill([(-38, -760), (38, -760), (38, -735), (-38, -728)], SS, 0.3)
        o += stroke([(-40, -760), (-42, -695)], 3, INK); o += stroke([(40, -760), (42, -695)], 3, INK)
        hem = -10 if sp["robe"] else -380
        bw = sw - 2 + bl
        coat = [(-48, -712), (-(sw-2), -680), (-(sw+16), -620), (-bw-8, -500), (-bw-14, -380), (-(sw+30 if sp["robe"] else sw+20), hem), (0, hem+6),
                ((sw+30 if sp["robe"] else sw+20), hem), (bw+14, -380), (bw+8, -500), (sw+16, -620), (sw-2, -680), (48, -712)]
        if not sp["robe"]:  # tailcoat tails
            coat = [(-48, -712), (-(sw-2), -680), (-(sw+16), -620), (-bw-8, -500), (-bw-4, -420), (-60, -440), (-90, -250), (-30, -260), (0, -430),
                    (30, -260), (90, -250), (60, -440), (bw+4, -420), (bw+8, -500), (sw+16, -620), (sw-2, -680), (48, -712)]
        o += fill(coat, c1, 0.9)
        o += fill([(30, -700), (sw-2, -680), (sw+16, -620), (bw+8, -500), (bw+14, -380), ((sw+30 if sp["robe"] else 60), hem if sp["robe"] else -440), (60, hem if sp["robe"] else -440), (60, -500)], c2, 0.6, opacity=0.9)
        pat = sp["pattern"]
        if pat == "dashes":
            o += dash_rows(-bw+10, -650, bw-10, hem+40 if sp["robe"] else -460, 12, 7, 10, 1.4, c2, ang=1.3, opacity=0.6)
        elif pat == "medallion":
            for r in range(9):
                for c in range(6):
                    x = -bw+30 + c*(2*bw-60)/5 + (r % 2)*20; y = -640 + r*((hem+60 if sp["robe"] else -470)+640)/9
                    o += fill(ellipse_pts(x, y, 6, 6, 8), c2, 0.4, opacity=0.8)
        o += outline(coat, 4, INK, 3)
        # shirt + cravat over neck base
        o += fill([(-44, -712), (44, -712), (16, -560), (-16, -560)], sp["shirt"], 0.4)
        if sp["tie"]:
            o += shape([(-26, -706), (26, -706), (34, -660), (8, -640), (14, -590), (-14, -590), (-8, -640), (-34, -660)], sp["tie"], 2.6, INK, 0.4, 1)
        o += shape([(-48, -718), (-4, -694), (-26, -672)], sp["shirt"], 2.6, INK, 0.3, 1)
        o += shape([(48, -718), (4, -694), (26, -672)], sp["shirt"], 2.6, INK, 0.3, 1)
        o += stroke([(-46, -712), (-62, -600), (-24, -500)], 3, INK); o += stroke([(46, -712), (62, -600), (24, -500)], 3, INK)
        for y in (-540, -490, -440):
            o += circle(-20, y, 6, GOLD if sp["robe"] else c2, 2)
        if sp["robe"]:
            o += stroke([(0, -500), (0, hem)], 2.6, INK)
            for x in (-bw*0.6, bw*0.5):
                o += stroke([(x, -420), (x*1.1, hem+40)], 2, FINE, opacity=0.7)
            if sp.get("stole"):
                for sx in (-1, 1):
                    o += shape([(sx*20, -706), (sx*56, -706), (sx*62, hem+120), (sx*26, hem+120)], sp["stole"], 2.6, INK, 0.4, 1)
                    o += stroke([(sx*30, -400), (sx*52, -400)], 2.4, GOLD); o += stroke([(sx*30, -380), (sx*52, -380)], 2.4, GOLD)
        else:
            o += stroke([(0, -500), (0, -440)], 2.6, INK)
        if sp.get("apron"):
            ap = [(-sw*0.62, -560), (sw*0.62, -560), (sw*0.6, hem-20), (-sw*0.6, hem-20)]
            o += shape(ap, sp["apron"], 3, INK, 0.4, 1)
            o += shape([(-sw*0.42, -690), (sw*0.42, -690), (sw*0.5, -560), (-sw*0.5, -560)], sp["apron"], 2.6, INK, 0.3, 1)
            o += stroke([(-sw*0.95, -560), (sw*0.95, -560)], 4, sp["apron"])
        if sp.get("badge"):
            import math as _m
            cx, cy = -sw*0.5, -600
            pts = [(cx + (34 if k % 2 == 0 else 15)*_m.sin(k*_m.pi/5), cy - (34 if k % 2 == 0 else 15)*_m.cos(k*_m.pi/5)) for k in range(10)]
            o += shape(pts, GOLD, 2.4, INK, 0.2, 1); o += glint(cx-6, cy-8, 5)
        return o
    return body

POSES = {  # elbow, wrist offsets relative to shoulder (dx with side sign), hand angle (front side), hand pose
    "down":  ((18, 168), (12, 318), math.pi/2 + 0.05, "open"),
    "hip":   ((78, 128), (18, 228), math.pi, "fist"),
    "point": ((78, 68), (138, -32), -0.9, "point"),
    "raise": ((88, -92), (118, -232), -1.45, "open"),
    "chest": ((8, 148), (-102, 68), math.pi, "open"),
    "hold":  ((60, 150), (110, 70), -0.6, "grip"),
    "fist":  ((88, -40), (110, -180), -1.5, "fist"),
    "shrug": ((96, 60), (160, -10), -0.4, "open"),
    "mouth": ((40, 160), (-50, 20), -2.2, "open"),
    "out":   ((140, 40), (270, 20), 0.0, "open"),
    "drink": ((50, 110), (-20, -150), -1.9, "grip"),
    "book":  ((88, -92), (118, -232), -1.45, "open"),
}

def arm_fn(name, sp):
    SK, SS, SH = sp["skin"]
    def arm(pose="down", side="front"):
        seed(f"{name}_arm_{pose}_{side}")
        sx = 1 if side == "front" else -1
        sw = sp["sw"]
        S = (sx*sw, -668)
        (ex, ey), (wx, wy), ang, hp = POSES[pose]
        E = (S[0] + sx*ex, S[1] + ey); W = (S[0] + sx*wx, S[1] + wy)
        a = ang if sx > 0 else math.pi - ang
        c1, c2 = sp["coat"]
        col = c1 if side == "front" else (sp["sleeve2"] or c2)
        o = sleeve(S, E, W, 52, 44, 34, col, sp["cuff"] or sp["shirt"])
        o += hand(W[0] + math.cos(a)*6, W[1] + math.sin(a)*6, a, hp, 1.05, skin=(SK if side == "front" else SS), shade=False, ring=sp.get("ring", False) and side == "front")
        ph = sp.get("props", {}).get((pose, side))
        if ph: o += ph(W[0] + math.cos(a)*40, W[1] + math.sin(a)*40, a)
        return o
    return arm

def make(name, **spec):
    sp = dict(DEF); sp.update(spec)
    C.RIGS[name] = dict(body=body_fn(name, sp), head=head_fn(name, sp), arm=arm_fn(name, sp), neck=(0, -735), head_at=(0, -900),
                        shoulders={"front": (sp["sw"], -668), "back": (-sp["sw"], -668)},
                        bbox=(-560, -1330, 1120, 1370),
                        spec=sp)
    return C.RIGS[name]
