import sys, os, math
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
from kit.ink import *
from kit import gen
from kit.cast import GOLD

SKIN = ("#ee8a6e", "#b85a4c", "#f8b39a")
SKIN2 = ("#c97a52", "#94523a", "#e09a72")
SKIN3 = ("#a8653f", "#7a4428", "#c98a5e")

def pistol(x, y, a):
    ca, sa = math.cos(a), math.sin(a)
    def R(px, py): return (x + px*ca - py*sa, y + px*sa + py*ca)
    o = shape([R(-10, -16), R(120, -16), R(120, 4), R(-10, 6)], "#8f969e", 3, INK, 0.3, 1)
    o += shape([R(-30, -22), R(14, -22), R(18, 16), R(-30, 16)], "#6b7078", 3, INK, 0.3, 1)
    o += shape([R(-28, 10), R(-4, 10), R(-22, 80), R(-52, 74)], "#7a4e2c", 3, INK, 0.4, 1)
    o += glint(*R(60, -8), 5)
    return o

def bills(x, y, a):
    o = ""
    for k in range(4):
        b = a + (k - 1.5)*0.25
        ca, sa = math.cos(b), math.sin(b)
        pts = [(x + px*ca - py*sa, y + px*sa + py*ca) for px, py in [(-10, -18), (110, -18), (110, 18), (-10, 18)]]
        o += shape(pts, "#8fc08a", 2.4, INK, 0.3, 1)
        cx, cy = x + 50*ca, y + 50*sa
        o += circle(cx, cy, 9, "#4f7a4a", 1.6)
    return o

def mug(x, y, a):
    o = shape([(x-34, y-60), (x+34, y-60), (x+30, y+40), (x-30, y+40)], "#f2c14e", 3, INK, 0.3, 1)
    o += shape([(x-38, y-78), (x+38, y-78), (x+36, y-56), (x-36, y-56)], "#ffffff", 2.6, INK, 0.3, 1)
    return o

# Judge Roy Bean: white beard, belly, cowboy hat, waistcoat
gen.make("bean", skin=SKIN, coat=("#5a3a22", "#3e2816"), trousers="#3a2a20", shirt="#f8f1e4", tie="#1c1824", hair="#ece6da", hair_style="wild",
         facial="full", beard_col="#ece6da", nose="bulb", head_w=118, jaw=1.2, wrinkles=2, sw=122, belly=52, hat="cowboy", hat_col=("#c9a070", "#7a4e2c"),
         cheeks="#e0605a", props={("raise", "front"): pistol, ("hold", "front"): pistol, ("point", "front"): pistol, ("out", "front"): bills, ("drink", "front"): mug})
# railroad worker (only ever shown peacefully lying, eyes closed, hat over chest)
gen.make("worker", skin=SKIN2, coat=("#3f6fa8", "#2a4a78"), trousers="#2f4f7f", shirt="#f2e6d0", tie=None, hair="#2a1810", hair_style="short",
         nose="button", head_w=100, jaw=0.95, sw=108, facial="stubble", hat="cap", hat_col=("#3f6fa8", "#e9e2d2"), pattern="dashes")
# jury of cowboys
JURY = [("#c9553f", "#8f3a2a", ("#8a5a34", "#5a3a22"), "moustache", "long", SKIN), ("#3f7fb8", "#2a5a88", ("#2d2d33", "#4a4a50"), "stubble", "hook", SKIN2),
        ("#d9a441", "#a8782a", ("#e9e2d2", "#a89a82"), "none", "button", SKIN), ("#5c8e45", "#3f6a2e", ("#5a3a22", "#3a2416"), "beard", "bulb", SKIN3)]
for i, (c1, c2, hat, fac, nose, sk) in enumerate(JURY):
    gen.make(f"jury{i}", skin=sk, coat=(c1, c2), trousers="#3a2a40", shirt="#f8f1e4", tie=None if i % 2 else "#2d2d33",
             hair=["#2a1810", "#6a3a1c", "#d9a441", "#1c0f0c"][i], hair_style="short", nose=nose, facial=fac,
             head_w=100 + (i % 3)*8, jaw=0.9 + (i % 2)*0.25, sw=106 + (i % 3)*10, belly=[0, 20, 0, 34][i], wrinkles=i % 3,
             hat="cowboy", hat_col=hat, props={("drink", "front"): mug})
# Lillie Langtry: elegant dress, flowered hat
gen.make("lillie", skin=("#f6b49a", "#c9806a", "#ffd0b8"), coat=("#d8a0c0", "#a8708f"), trousers="#d8a0c0", shirt="#fbf3ea", tie=None,
         hair="#d9a441", hair_style="bob", nose="button", head_w=94, jaw=0.75, chin=0, wrinkles=0, sw=92, robe=True,
         hat="lady", hat_col=("#f4e4d0", "#a8708f"), cheeks="#ff8a9a", eye_size=1.12)
