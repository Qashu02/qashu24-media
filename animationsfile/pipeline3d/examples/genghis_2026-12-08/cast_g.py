import sys, os, math
sys.path.insert(0, "/home/claude/w/celkit")
from kit.ink import *
from kit import gen
from kit import cast as _C
from kit.cast import GOLD
SKIN = ("#e0a070", "#a86a44", "#f4c094")
SKIN2 = ("#d8925e", "#9c5e38", "#eeb486")

def mongol_hat(w, fur, crown, tassel="#d0342c"):
    o = ""
    # tall pointed felt crown
    o += shape([(-w*0.78, -140), (-w*0.6, -260), (-w*0.15, -340), (0, -352), (w*0.15, -340), (w*0.6, -260), (w*0.78, -140)], crown, 3.6, INK, 0.6, 2)
    o += stroke([(-w*0.3, -300), (0, -250), (w*0.3, -300)], 3, GOLD, opacity=0.9)
    o += circle(0, -360, 16, GOLD, 2.6) + glint(-4, -364, 4)
    # thick fur brim, turned up
    o += shape([(-w*1.18, -104), (-w*1.22, -150), (-w*1.0, -186), (0, -196), (w*1.0, -186), (w*1.22, -150), (w*1.18, -104), (w*0.6, -118), (0, -122), (-w*0.6, -118)], fur, 3.6, INK, 0.7, 2)
    o += ticks(-w*1.0, -180, w*1.0, -116, 22, 7, 1.6, "#3a2414", opacity=0.6)
    # red tassel ribbons at the back
    o += stroke([(w*0.9, -170), (w*1.35, -60), (w*1.25, 10)], 9, tassel, taper=(0.2, 0.6))
    return o

def add_hat(name, fur, crown, tassel="#d0342c"):
    rig = _C.RIGS[name]; h0 = rig["head"]; w = rig["spec"]["head_w"]
    def head(expr="neutral", m=None):
        s = h0(expr, m)
        assert s.endswith("</g>")
        return s[:-4] + mongol_hat(w, fur, crown, tassel) + "</g>"
    rig["head"] = head

def bow(x, y, a):
    ca, sa = math.cos(a), math.sin(a)
    def R(px, py): return (x + px*ca - py*sa, y + px*sa + py*ca)
    pts = [R(-230 + t*460, 10 + 70*math.sin(t*math.pi)) for t in [i/12 for i in range(13)]]
    o = stroke(pts, 16, "#7a4e2c") + stroke(pts, 7, "#c98a4a")
    o += stroke([pts[0], R(0, -6), pts[-1]], 2.4, "#f2e6d0")
    return o

def arrow(x, y, a):
    ca, sa = math.cos(a), math.sin(a)
    def R(px, py): return (x + px*ca - py*sa, y + px*sa + py*ca)
    o = stroke([R(-160, 0), R(200, 0)], 7, "#c98a4a")
    o += shape([R(200, -16), R(240, 0), R(200, 16)], "#9aa4ae", 2.4, INK, 0.3, 1)
    o += shape([R(-160, 0), R(-200, -24), R(-130, -2)], "#f2f2f2", 2, INK, 0.2, 1)
    o += shape([R(-160, 0), R(-200, 24), R(-130, 2)], "#f2f2f2", 2, INK, 0.2, 1)
    return o

# Temujin (young Genghis): royal blue deel with gold trim, red-and-fur hat, moustache + small beard
gen.make("genghis", skin=SKIN, coat=("#2c5cc0", "#1d3f8a"), trousers="#3a2a20", shirt="#f2c14e", tie=None, hair="#1c0f0c", hair_style="short",
         facial="beard", nose="long", head_w=108, jaw=1.05, wrinkles=0, sw=118, robe=True, cuff="#f2c14e", cheeks="#e07a5a",
         props={("raise", "front"): arrow, ("point", "front"): arrow})
add_hat("genghis", "#8a5a34", "#d0342c", "#f2c14e")
# Jebe (Jirqo'adai), the archer: green-brown deel, brown hat, stubble, cowlick
gen.make("jebe", skin=SKIN2, coat=("#4f8a46", "#35652f"), trousers="#3a3050", shirt="#e6d6a8", tie=None, hair="#2a1a10", hair_style="cowlick",
         facial="stubble", nose="hook", head_w=100, jaw=0.95, sw=106, wrinkles=0, robe=True, cuff="#c98a4a", cheeks="#e07a5a",
         props={("point", "front"): bow, ("hold", "front"): bow, ("raise", "front"): bow, ("out", "front"): arrow})
add_hat("jebe", "#5a3a22", "#6b4a8a", "#e2b23a")
# Mongol warriors / prisoners (extras)
gen.make("warrior", skin=SKIN2, coat=("#c23a2e", "#8f2a20"), trousers="#3a2a20", shirt="#e6d6a8", tie=None, hair="#1c0f0c", hair_style="short",
         facial="moustache", nose="bulb", head_w=104, jaw=1.0, sw=112, wrinkles=0, robe=True, cuff="#e6d6a8")
add_hat("warrior", "#6b4426", "#c23a2e")
gen.make("prisoner", skin=SKIN, coat=("#8a7a5a", "#6a5a40"), trousers="#3a3030", shirt="#e6d6a8", tie=None, hair="#2a1a10", hair_style="cowlick",
         facial="stubble", nose="long", head_w=100, jaw=0.95, sw=106, wrinkles=0, robe=True, cuff="#e6d6a8")
add_hat("prisoner", "#5a3a22", "#7a6a4a", "#5a3a22")
