"""Style mock for One Mistake: simple flat map, normal contrast, paper cut-out soldiers, 3D overhead camera angle."""
import json, math, sys
import numpy as np, skia
sys.path.insert(0, "/home/claude/scripts"); sys.path.insert(0, "/root/.claude/skills/synced/89ce6567-b187-475e-b266-98447e849d88_0fd65b6b-ccea-4faa-b3bf-597ea06fc309/cinematic-film/scripts")
from flag_char import draw_face
from map_chars import flag_norway, flag_russia
K = 13000
W, H = 1080, 1920
P = lambda **k: skia.Paint(AntiAlias=True, **k)
C = lambda r, g, b, a=255: skia.Color(r, g, b, a)
land = json.load(open("/home/claude/lostletter/assets/prep/map_land.json"))["regions"]["None"]
nr = json.load(open("/home/claude/lostletter/assets/prep/map_nr.json"))
def path(rings):
    p = skia.Path()
    for r in rings:
        if len(r) < 3: continue
        p.moveTo(r[0][0] * K, r[0][1] * K)
        for q in r[1:]: p.lineTo(q[0] * K, q[1] * K)
        p.close()
    return p
LAND = path(land)
spec = importlib = None
import importlib.util
sp = importlib.util.spec_from_file_location("sc", "/home/claude/lostletter/scene.py")
NO = path(nr["regions"]["Norway"])
# Russia with the polar sliver removed (reuse the cleaner from the lostletter scene without loading the whole scene)
src = open("/home/claude/lostletter/scene.py").read()
ns = {"skia": skia, "np": np}
exec(src[src.index("def _clean("):src.index("def _countries(")], ns)
RU = ns["_clean"](path(nr["regions"]["Russia"]))

surf = skia.Surface(W, H); c = surf.getCanvas()
# sky above the tilted board: soft light gradient (no dark navy)
c.drawRect(skia.Rect.MakeWH(W, H), P(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, H * 0.3)], [C(196, 222, 240), C(226, 238, 246)])))

# camera: 3D overhead view, board tilted back and turned a little
cx, cy, zoom, rot = 420, 420, 0.5, -12
m = skia.Matrix()
src_pts = [skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)]
dst_pts = [skia.Point(W * 0.16, H * 0.2), skia.Point(W * 0.84, H * 0.2), skia.Point(W * 1.12, H * 1.02), skia.Point(-W * 0.12, H * 1.02)]
m.setPolyToPoly(src_pts, dst_pts)
cam = skia.Matrix(); cam.setTranslate(W / 2, H / 2); cam.preScale(zoom, zoom); cam.preRotate(rot); cam.preTranslate(-cx, -cy)
full = skia.Matrix.Concat(m, cam)
def proj(x, y):
    p = full.mapXY(x, y); q = full.mapXY(x + 1, y)
    return p.x(), p.y(), math.hypot(q.x() - p.x(), q.y() - p.y())

c.save(); c.concat(full)
c.drawRect(skia.Rect.MakeLTRB(-20000, -20000, 20000, 20000), P(Color=C(236, 226, 196)))       # plain land (map file: the path is the sea)
c.drawPath(LAND, P(Color=C(158, 206, 232)))                                                 # plain light sea
for p_, fl in ((NO, flag_norway), (RU, flag_russia)):
    c.save(); c.clipPath(p_, doAntiAlias=True)
    b = p_.getBounds()
    if fl is flag_russia:
        fl(c, skia.Rect.MakeLTRB(b.left(), -1100, b.right(), 1850))
        c.drawRect(skia.Rect.MakeLTRB(b.left(), b.top(), b.right(), -1100), P(Color=C(255, 255, 255)))
        c.drawRect(skia.Rect.MakeLTRB(b.left(), 1850, b.right(), b.bottom()), P(Color=C(213, 43, 30)))
    else:
        c.drawRect(b, P(Color=C(186, 12, 47))); fl(c, skia.Rect.MakeLTRB(-1500, -450, 900, 1150))
    c.restore()
    c.drawPath(p_, P(Color=C(255, 255, 255), Style=skia.Paint.kStroke_Style, StrokeWidth=10))
c.drawPath(LAND, P(Color=C(120, 110, 90), Style=skia.Paint.kStroke_Style, StrokeWidth=4))
c.restore()

# country faces (upright)
for (x, y), w, ex, look in (((-520, 420), 230, "scared", (0.5, -0.2)), ((1080, 760), 270, "angry", (-0.5, -0.2))):
    sx, sy, s = proj(x, y)
    draw_face(c, sx, sy, w, ex, 1.0, 0.0, look=look)

def paper_soldier(c, x, y, s, side, facing=1, lean=0.0):
    """Flat paper cut-out soldier: solid colour shapes, thick white paper edge, folded stand and a soft drop shadow."""
    U = {"ru": ((84, 104, 64), (62, 80, 46), (213, 43, 30)), "no": ((62, 78, 112), (44, 56, 84), (186, 12, 47))}[side]
    body, helm, band = U
    c.save(); c.translate(x, y)
    c.drawOval(skia.Rect.MakeXYWH(-s * 0.55, -s * 0.08, s * 1.3, s * 0.22), P(Color=C(0, 0, 0, 60), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s * 0.06)))
    c.rotate(lean); c.scale(facing, 1)
    sh = skia.Path()
    sh.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-s * 0.28, -s * 1.45, s * 0.28, -s * 0.55), s * 0.1, s * 0.1))    # torso
    sh.addRect(skia.Rect.MakeLTRB(-s * 0.26, -s * 0.6, -s * 0.04, 0)); sh.addRect(skia.Rect.MakeLTRB(s * 0.04, -s * 0.6, s * 0.26, 0))   # legs
    sh.addCircle(0, -s * 1.72, s * 0.3)                                                                                     # head
    sh.addRect(skia.Rect.MakeLTRB(s * 0.1, -s * 1.35, s * 0.95, -s * 1.22))                                                # rifle
    edge = P(Color=C(255, 255, 255), Style=skia.Paint.kStroke_Style, StrokeWidth=s * 0.16, StrokeJoin=skia.Paint.kRound_Join)
    c.drawPath(sh, P(Color=C(0, 0, 0, 50), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s * 0.05)))
    c.drawPath(sh, edge)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-s * 0.28, -s * 1.45, s * 0.28, -s * 0.55), s * 0.1, s * 0.1), P(Color=C(*body)))
    c.drawRect(skia.Rect.MakeLTRB(-s * 0.26, -s * 0.6, -s * 0.04, 0), P(Color=C(*helm))); c.drawRect(skia.Rect.MakeLTRB(s * 0.04, -s * 0.6, s * 0.26, 0), P(Color=C(*helm)))
    c.drawRect(skia.Rect.MakeLTRB(s * 0.1, -s * 1.35, s * 0.95, -s * 1.22), P(Color=C(70, 52, 36)))
    c.drawCircle(0, -s * 1.72, s * 0.3, P(Color=C(240, 200, 160)))
    hp = skia.Path(); hp.addArc(skia.Rect.MakeXYWH(-s * 0.34, -s * 2.08, s * 0.68, s * 0.62), 180, 180); hp.close()
    c.drawPath(hp, P(Color=C(*helm)))
    c.drawRect(skia.Rect.MakeLTRB(-s * 0.28, -s * 1.1, s * 0.28, -s * 1.0), P(Color=C(*band)))
    c.drawCircle(s * 0.1, -s * 1.72, s * 0.045, P(Color=C(30, 30, 30)))
    # paper fold-out stand
    c.drawRect(skia.Rect.MakeLTRB(-s * 0.35, -s * 0.03, s * 0.35, s * 0.05), P(Color=C(222, 214, 196)))
    c.restore()

rng = np.random.default_rng(3)
for i in range(9):   # Russian squad marching west toward the border
    x, y = 900 + rng.uniform(-260, 260), 300 + rng.uniform(-150, 150)
    sx, sy, s = proj(x, y); paper_soldier(c, sx, sy, 42 * s / 0.45, "ru", -1, rng.uniform(-6, 6))
for i in range(6):   # Norwegian line on the other side
    x, y = -50 + rng.uniform(-200, 120), 170 + rng.uniform(-130, 130)
    sx, sy, s = proj(x, y); paper_soldier(c, sx, sy, 42 * s / 0.45, "no", 1, rng.uniform(-6, 6))

# title card (same style as now)
font = skia.Font(skia.Typeface.MakeFromFile("/home/claude/football/fonts/cond.ttf"), 96)
t = "RUSSIA vs NORWAY"; tw = font.measureText(t)
r = skia.Rect.MakeXYWH(W / 2 - tw / 2 - 24, H * 0.13 - 62, tw + 48, 110)
c.drawRoundRect(r, 14, 14, P(Color=C(255, 214, 0))); c.drawString(t, W / 2 - tw / 2, H * 0.13 + 30, font, P(Color=C(18, 18, 20)))
surf.makeImageSnapshot().save("/home/claude/stylemock/one_mistake_new_style.png", skia.kPNG)
print("ok")
