import sys, os, math
sys.path.insert(0, "/home/claude/work/celkit")
from kit.ink import *
from kit import gen
from kit.cast import GOLD
SKIN = ("#ee8a6e", "#b85a4c", "#f8b39a")
SKIN2 = ("#f6b49a", "#c9806a", "#ffd0b8")
SKIN3 = ("#d98f6a", "#a0603f", "#f0ad88")
def pistol(x, y, a):
    ca, sa = math.cos(a), math.sin(a)
    def R(px, py): return (x + px*ca - py*sa, y + px*sa + py*ca)
    o = shape([R(-10, -16), R(120, -16), R(120, 4), R(-10, 6)], "#8f969e", 3, INK, 0.3, 1)
    o += shape([R(-30, -22), R(14, -22), R(18, 16), R(-30, 16)], "#6b7078", 3, INK, 0.3, 1)
    o += shape([R(-28, 10), R(-4, 10), R(-22, 80), R(-52, 74)], "#7a4e2c", 3, INK, 0.4, 1)
    o += glint(*R(60, -8), 5)
    return o
def keys(x, y, a):
    o = circle(x, y, 22, "#d9a441", 3)
    for k in range(3):
        b = a + (k-1)*0.5; ex, ey = x + 80*math.cos(b), y + 80*math.sin(b)
        o += stroke([(x, y), (ex, ey)], 6, "#d9a441"); o += circle(ex, ey, 10, "#d9a441", 2.4)
    return o
def can(x, y, a):
    o = shape([(x-40, y-10), (x+40, y-10), (x+46, y+120), (x-46, y+120)], "#b8c2cc", 3, INK, 0.3, 1)
    o += shape([(x-28, y-34), (x+28, y-34), (x+30, y-8), (x-30, y-8)], "#9aa4ae", 2.6, INK, 0.3, 1)
    return o
def rope(x, y, a):
    o = ""
    for k in range(4):
        o += circle(x + 10*k - 15, y + 30, 40 - 3*k, "#e6d6a8", 5)
    return o
P = {("raise", "front"): pistol, ("hold", "front"): pistol, ("point", "front"): pistol}
# Sheriff Andrew Knight: big belly, tan duster, brown cowboy hat, gold star, thick black mustache
gen.make("sheriff", skin=SKIN, coat=("#c9a26a", "#9a7646"), trousers="#4a3a2c", shirt="#f2e6d0", tie="#7a2a22", hair="#1c0f0c", hair_style="short",
         facial="moustache", nose="bulb", head_w=114, jaw=1.15, wrinkles=1, sw=124, belly=56, hat="cowboy", hat_col=("#7a4e2c", "#3e2816"),
         cheeks="#e0605a", badge=True, props={**P, ("out", "front"): keys})
# the thief: red shirt, stubble
gen.make("thief", skin=SKIN3, coat=("#c23a2e", "#8f2a20"), trousers="#3a3a4a", shirt="#f2e6d0", tie=None, hair="#4a2a14", hair_style="cowlick",
         facial="stubble", nose="hook", head_w=100, jaw=0.95, sw=106, wrinkles=0, props={("out", "front"): rope, ("hold", "front"): rope})
# the wife: blue dress, white apron, auburn bun
gen.make("wife", skin=SKIN2, coat=("#3f74c2", "#2c5590"), trousers="#3f74c2", shirt="#fbf3ea", tie=None, hair="#a8481e", hair_style="bob", bun=True,
         nose="button", head_w=94, jaw=0.78, chin=0, wrinkles=0, sw=92, robe=True, apron="#fbf6ee", cheeks="#ff8a9a", eye_size=1.12,
         props=P)
# two little brothers: wool caps, green and orange coats
gen.make("boy1", skin=SKIN2, coat=("#4f9a46", "#356e30"), trousers="#3a3050", shirt="#f2e6d0", tie=None, hair="#d9a441", hair_style="short",
         nose="button", head_w=104, jaw=0.85, chin=0, wrinkles=0, sw=96, hat="cap", hat_col=("#d0342c", "#f2e6d0"), cheeks="#ff8a7a", eye_size=1.2,
         props={("hold", "front"): can})
gen.make("boy2", skin=SKIN2, coat=("#e88a2c", "#b0641a"), trousers="#3a3050", shirt="#f2e6d0", tie=None, hair="#6a3a1c", hair_style="cowlick",
         nose="button", head_w=104, jaw=0.85, chin=0, wrinkles=0, sw=96, hat="cap", hat_col=("#2c5cc0", "#f2e6d0"), cheeks="#ff8a7a", eye_size=1.2)
def cuffs(x, y, a):
    o = circle(x - 18, y, 20, "#9aa4ae", 5) + circle(x + 22, y + 6, 20, "#9aa4ae", 5)
    for k in range(5):
        o += circle(x + 6 + k*6, y + 40 + k*30, 9, "#7a848e", 3)
    return o
from kit import cast as _C
_C.RIGS["thief"]["spec"]["props"][("chest", "front")] = cuffs
