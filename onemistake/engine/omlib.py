"""One Mistake engine: vintage paper map, 3D tilted camera, flag countries with cartoon eyes, paper cut-outs, HUD.
A project scene does:  from omlib import *   ... defines FLAGS, KEYS, FACES, plane(c,t), props(t) ...   run(globals())
scene.py [--t0 s] [--t1 s] [--out f] [--size WxH] [--nohud] [--stills t,t,.. --out dir] """
import argparse, json, math, os, subprocess, sys
import numpy as np, cv2, skia
sys.path.insert(0, "/home/claude/scripts")
from flag_char import draw_face
ap = argparse.ArgumentParser(); ap.add_argument("--t0", type=float, default=0); ap.add_argument("--t1", type=float, default=None); ap.add_argument("--out", default="out/film.mp4")
ap.add_argument("--size", default="1080x1920"); ap.add_argument("--nohud", action="store_true"); ap.add_argument("--stills", default=None); ap.add_argument("--subs", action="store_true")
A = ap.parse_args(); W, H = [int(v) for v in A.size.split("x")]; Z = W / 1080; FPS = 30
PRJ = os.path.dirname(os.path.abspath(sys.argv[0]))
T = json.load(open(f"{PRJ}/audio/T.json")); TM = json.load(open(f"{PRJ}/audio/timing.json"))["segments"]; DUR = TM[-1]["end"] + json.load(open(f"{PRJ}/conf.json")).get("tail", 2.2)
tj = json.load(open(f"{PRJ}/assets/prep/tex.json")); X0, Y0, X1, Y1 = tj["rect"]; PL = tj["places"]; K = tj["K"]; LON0 = tj["lon0"]
tex = skia.Image.open(f"{PRJ}/assets/prep/tex.png").withDefaultMipmaps()
CONDF = skia.Typeface.MakeFromFile("/home/claude/football/fonts/cond.ttf"); SERIF = skia.Typeface.MakeFromFile("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
P = lambda **k: skia.Paint(AntiAlias=True, **k); ST = skia.Paint.kStroke_Style; RJ = skia.Paint.kRound_Join; RC = skia.Paint.kRound_Cap
C = lambda r, g, b, a=255: skia.Color(int(max(0, min(255, r))), int(max(0, min(255, g))), int(max(0, min(255, b))), int(max(0, min(255, a))))
ease = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u))); lerp = lambda a, b, u: a + (b - a) * u; clamp = lambda v, a=0.0, b=1.0: max(a, min(b, v))
RED, GOLD, INK, WH, PAPER = (205, 30, 28), (255, 214, 0), (18, 18, 20), (255, 255, 255), (250, 244, 230)
R4 = skia.Rect.MakeLTRB; RW = skia.Rect.MakeXYWH; FOCUS = 0.47
def blurp(s): return skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(0.1, s))
def upop(e): return 0.0 if e <= 0 else (e / 0.25 if e < 0.25 else 1 + 0.15 * math.exp(-(e - 0.25) * 7) * math.cos((e - 0.25) * 20))
def ll(lat, lon): return math.radians((lon - LON0 + 180) % 360 - 180) * K, -math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)) * K
def poly(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    if close: p.close()
    return p
def _rp(rs):
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for r in rs: p.addPath(poly(r))
    return p
REG = {k: _rp(v) for k, v in tj["groups"].items()}; BOX = tj["bbox"]
def star(cx, cy, r, n=5, k0=0.4):
    return poly([(cx + (r if k % 2 == 0 else r * k0) * math.cos(-math.pi / 2 + k * math.pi / n), cy + (r if k % 2 == 0 else r * k0) * math.sin(-math.pi / 2 + k * math.pi / n)) for k in range(2 * n)])
# ---------------------------------------------------------------- flags, painted in a box (x0,y0,x1,y1); outer bands run on past the box
def bands(c, b, cols, wt=None, vert=False, big=6000):
    wt = wt or [1] * len(cols); tot = sum(wt); a, z = (b[0], b[2]) if vert else (b[1], b[3]); q = a
    for i, (cc, w) in enumerate(zip(cols, wt)):
        h = (z - a) * w / tot; s = q - (big if i == 0 else 0); e = q + h + (big if i == len(cols) - 1 else 0.6); q += h
        c.drawRect(R4(s, -9000 + b[1], e, 9000 + b[3]) if vert else R4(-9000 + b[0], s, 9000 + b[2], e), P(Color=C(*cc)))
def f_us(c, b):
    x0, y0, x1, y1 = b; sh = (y1 - y0) / 13; bands(c, b, [(178, 34, 52) if i % 2 == 0 else (255, 255, 255) for i in range(13)])
    cw, ch = (x1 - x0) * 0.4, sh * 7; c.drawRect(R4(x0 - 6000, y0 - 6000, x0 + cw, y0 + ch), P(Color=C(60, 59, 110)))
    for r in range(9):
        for k in range(6 if r % 2 == 0 else 5): c.drawPath(star(x0 + cw * ((k + (0.5 if r % 2 == 0 else 1)) / 6), y0 + ch * (r + 0.5) / 9, min(ch * 0.05, cw * 0.05)), P(Color=C(255, 255, 255)))
def f_gb(c, b):
    x0, y0, x1, y1 = b; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; w, h = x1 - x0, y1 - y0; c.drawRect(R4(x0 - 3000, y0 - 3000, x1 + 3000, y1 + 3000), P(Color=C(30, 45, 110)))
    u = min(w, h)
    for cc, sw in (((255, 255, 255), 0.2), ((200, 30, 46), 0.08)):
        for s in (1, -1): c.drawLine(cx - 2 * w, cy - 2 * h * s, cx + 2 * w, cy + 2 * h * s, P(Color=C(*cc), Style=ST, StrokeWidth=u * sw))
    for cc, sw in (((255, 255, 255), 0.33), ((200, 30, 46), 0.2)):
        c.drawLine(cx - 3000, cy, cx + 3000, cy, P(Color=C(*cc), Style=ST, StrokeWidth=u * sw)); c.drawLine(cx, cy - 3000, cx, cy + 3000, P(Color=C(*cc), Style=ST, StrokeWidth=u * sw))
def f_su(c, b):
    x0, y0, x1, y1 = b; c.drawRect(R4(x0 - 9000, y0 - 9000, x1 + 9000, y1 + 9000), P(Color=C(204, 30, 24)))
    r = min(x1 - x0, y1 - y0) * 0.16; x, y = x0 + (x1 - x0) * 0.24, y0 + (y1 - y0) * 0.45; g = P(Color=C(255, 214, 0))
    c.drawPath(star(x, y - r * 1.5, r * 0.45), P(Color=C(255, 214, 0), Style=ST, StrokeWidth=r * 0.12))
    a = skia.Path(); a.addArc(RW(x - r, y - r, 2 * r, 2 * r), -70, 205); c.drawPath(a, P(Color=C(255, 214, 0), Style=ST, StrokeWidth=r * 0.24, StrokeCap=RC))
    c.drawLine(x - r * 0.5, y - r * 0.35, x + r * 0.85, y + r, P(Color=C(255, 214, 0), Style=ST, StrokeWidth=r * 0.22)); c.save(); c.translate(x - r * 0.45, y - r * 0.35); c.rotate(-45); c.drawRect(RW(-r * 0.4, -r * 0.2, r * 0.8, r * 0.36), g); c.restore()
def f_jp(c, b): bands(c, b, [(250, 250, 250)]); c.drawCircle((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, min(b[2] - b[0], b[3] - b[1]) * 0.28, P(Color=C(188, 0, 45)))
def f_star(bg, st, k=0.25): return lambda c, b: (bands(c, b, [bg]), c.drawPath(star((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, min(b[2] - b[0], b[3] - b[1]) * k), P(Color=C(*st))))
def f_cross(bg, cr, inner=None):
    def f(c, b):
        bands(c, b, [bg]); u = min(b[2] - b[0], b[3] - b[1]); x = b[0] + (b[2] - b[0]) * 0.36; y = (b[1] + b[3]) / 2
        for cc, w in ((cr, 0.2), (inner, 0.1)):
            if cc: c.drawLine(x, y - 9000, x, y + 9000, P(Color=C(*cc), Style=ST, StrokeWidth=u * w)); c.drawLine(x - 9000, y, x + 9000, y, P(Color=C(*cc), Style=ST, StrokeWidth=u * w))
    return f
def f_cu(c, b):
    bands(c, b, [(0, 42, 143), (255, 255, 255)] * 2 + [(0, 42, 143)]); h = b[3] - b[1]; ym = (b[1] + b[3]) / 2
    c.drawPath(poly([(b[0], b[1] - 60), (b[0] + h * 1.1, ym), (b[0], b[3] + 60)]), P(Color=C(203, 21, 21))); c.drawPath(star(b[0] + h * 0.35, ym, h * 0.16), P(Color=C(255, 255, 255)))
FL = {"us": f_us, "gb": f_gb, "su": f_su, "jp": f_jp, "cu": f_cu, "vn": f_star((218, 37, 29), (255, 255, 0)), "dk": f_cross((200, 16, 46), (255, 255, 255)), "no": f_cross((186, 12, 47), (255, 255, 255), (0, 32, 91)),
      "ah": lambda c, b: bands(c, b, [(58, 52, 48), (255, 205, 0)]), "rs14": lambda c, b: bands(c, b, [(198, 40, 52), (30, 60, 130), (250, 250, 250)]), "de14": lambda c, b: bands(c, b, [(58, 52, 48), (250, 250, 250), (200, 30, 40)]),
      "ru14": lambda c, b: bands(c, b, [(250, 250, 250), (0, 57, 166), (213, 43, 30)]), "fr": lambda c, b: bands(c, b, [(0, 45, 130), (250, 250, 250), (220, 40, 50)], vert=True), "de": lambda c, b: bands(c, b, [(50, 46, 44), (210, 0, 0), (255, 206, 0)]),
      "rvn": lambda c, b: (bands(c, b, [(255, 214, 30)]), [c.drawRect(R4(b[0] - 9000, (b[1] + b[3]) / 2 + (b[3] - b[1]) * k * .11 - (b[3] - b[1]) * .035, b[2] + 9000, (b[1] + b[3]) / 2 + (b[3] - b[1]) * k * .11 + (b[3] - b[1]) * .035), P(Color=C(214, 40, 40))) for k in (-1, 0, 1)]),
      "it": lambda c, b: bands(c, b, [(0, 146, 70), (250, 250, 250), (206, 43, 55)], vert=True)}
def fill_flag(c, key, flag, a=1.0, bx=None):
    if a <= 0: return
    c.save(); c.clipPath(REG[key], doAntiAlias=True); c.saveLayer(None, P(BlendMode=skia.BlendMode.kMultiply, Color=C(0, 0, 0, 255 * min(1, a) * 0.82))); FL[flag](c, bx or BOX[key]); c.restore(); c.restore()
    c.drawPath(REG[key], P(Color=C(250, 240, 220, 200 * min(1, a)), Style=ST, StrokeWidth=5))
_FI = {}
def flag_rect(c, flag, r, pole=True, s=1.0):
    if pole: c.drawLine(r.left(), r.top() - s * 0.05, r.left(), r.bottom() + r.height() * 1.4, P(Color=C(70, 52, 36), Style=ST, StrokeWidth=max(1, r.height() * 0.1)))
    if flag not in _FI:                                      # painted once to an image: huge flag bands break in strong perspective
        q = skia.Surface(420, 264); FL[flag](q.getCanvas(), (0, 0, 420, 264)); _FI[flag] = q.makeImageSnapshot().withDefaultMipmaps()
    c.drawImageRect(_FI[flag], r, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), P()); c.drawRect(r, P(Color=C(*PAPER), Style=ST, StrokeWidth=max(1, r.height() * 0.06)))
# ---------------------------------------------------------------- camera
CAMK = []; SNAP = 0.5
def cam(t):
    for a, b in zip(CAMK, CAMK[1:]):
        if t < b[0]:
            sn = min(SNAP, (b[0] - a[0]) * 0.6); u = ease((t - (b[0] - sn)) / sn) if t > b[0] - sn else 0.0; hold = max(0, min(t - a[0], b[0] - sn - a[0]))
            v = [lerp(a[i], b[i], u) for i in range(1, 6)]
            push = lambda k, h: math.log(k[3]) + math.log(1 + 0.03 * h)
            v[2] = math.exp(lerp(push(a, hold), math.log(b[3]), u)); v[3] = lerp(a[4] + 1.2 * hold * (1 if a[4] >= 0 else -1), b[4], u)
            return v
    return list(CAMK[-1][1:6])
SHAKE = []
def matrix(t):
    cx, cy, s, rot, tilt = cam(t)
    td = [skia.Point(W * tilt * 0.8, -H * 0.02), skia.Point(W * (1 - tilt * 0.8), -H * 0.02), skia.Point(W * (1 + tilt * 0.45), H), skia.Point(-W * tilt * 0.45, H)]
    hm = skia.Matrix(); hm.setPolyToPoly([skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)], td); inv = skia.Matrix(); hm.invert(inv); fy = inv.mapXY(W / 2, H * FOCUS).y()
    ox = oy = 0
    for ts, amp in SHAKE:
        e = t - ts
        if 0 <= e < 0.6: ox += math.sin(e * 70) * amp * (1 - e / 0.6) * W; oy += math.cos(e * 57) * amp * (1 - e / 0.6) * W
    m = skia.Matrix(); m.setTranslate(W / 2 + ox, fy + oy); m.preScale(s * Z, s * Z); m.preRotate(rot); m.preTranslate(-cx, -cy); return skia.Matrix.Concat(hm, m)
# ---------------------------------------------------------------- things on the plane
def route_path(pts, bend=0.18):
    p = skia.Path(); p.moveTo(*pts[0])
    for (ax, ay), (bx, by) in zip(pts, pts[1:]): d = math.hypot(bx - ax, by - ay); p.quadTo((ax + bx) / 2, (ay + by) / 2 - d * bend, bx, by)
    return p
def dotted(c, path, prog, rgb=(255, 255, 250), r=7, gap=26, a=1.0, u0=0.0):
    pm = skia.PathMeasure(path, False); L = pm.getLength(); n = max(1, int(L / gap))
    for k in range(n + 1):
        u = k / n
        if u > prog: break
        if u < u0: continue
        q, _ = pm.getPosTan(L * u); pop = min(1, (prog - u) * 14 + 0.1); c.drawCircle(q.x() + r * 0.2, q.y() + r * 0.3, r * pop, P(Color=C(60, 40, 20, 90 * a))); c.drawCircle(q.x(), q.y(), r * pop, P(Color=C(*rgb, 240 * a)))
def arrow(c, path, prog, rgb=RED, w=14):
    pm = skia.PathMeasure(path, False); L = pm.getLength() * clamp(prog)
    if L < 4: return
    s = skia.Path(); pm.getSegment(0, L, s, True); c.drawPath(s, P(Color=C(*PAPER), Style=ST, StrokeWidth=w * 1.7, StrokeJoin=RJ)); q, tn = pm.getPosTan(L); an = math.degrees(math.atan2(tn.y(), tn.x()))
    h = poly([(w * 2.2, 0), (-w * 0.6, -w * 1.6), (-w * 0.6, w * 1.6)]); c.save(); c.translate(q.x(), q.y()); c.rotate(an); c.drawPath(h, P(Color=C(*PAPER), Style=ST, StrokeWidth=w * 0.7, StrokeJoin=RJ)); c.restore()
    c.drawPath(s, P(Color=C(*rgb), Style=ST, StrokeWidth=w, StrokeJoin=RJ)); c.save(); c.translate(q.x(), q.y()); c.rotate(an); c.drawPath(h, P(Color=C(*rgb))); c.restore()
def pos_on(path, u):
    pm = skia.PathMeasure(path, False); q, tn = pm.getPosTan(pm.getLength() * clamp(u)); return q.x(), q.y()
def rings(c, x, y, e, k=1.0, rgb=WH):
    if e <= 0: return
    c.drawCircle(x, y, 60 * k * ease(e / 0.35) + 3 * k * math.sin(e * 3), P(Color=C(*rgb, 240), Style=ST, StrokeWidth=11 * k))
    for j in range(2): q = (e * 0.55 + j * 0.5) % 1.0; c.drawCircle(x, y, 64 * k + q * 130 * k, P(Color=C(*rgb, 110 * (1 - q)), Style=ST, StrokeWidth=16 * k * (1 - q * 0.5)))
# ---------------------------------------------------------------- paper cut-outs that stand up (screen space, s = size in px)
def shadow(c, s, w=0.9, y=0.0): c.drawOval(RW(-s * w / 2, s * (y - 0.09), s * w, s * 0.2), P(Color=C(40, 25, 10, 90), MaskFilter=blurp(s * 0.05)))
SF = [1]
def face_dir(c, f): SF[0] = 1 if f >= 0 else -1; c.scale(f, 1)
def cut(c, parts, edge, cast=True):
    """paper cut-out: long cast shadow lying on the map (light from the left), fold-out tab, thick white paper edge, colours.
    Local origin = the fold line at the feet, so the shadow stays joined to the figure while it pops up."""
    if cast:
        sh = skia.Path()
        for pth, _ in parts: sh.addPath(pth)
        m = skia.Matrix.MakeAll(1, -0.95 * SF[0], 0, 0, 0.42, 0, 0, 0, 1); c.save(); c.concat(m); b = P(Color=C(38, 22, 8, 120), MaskFilter=blurp(edge * 0.55))
        lay = P(Color=C(0, 0, 0, 115)); c.saveLayer(None, lay); c.drawPath(sh, P(Color=C(38, 22, 8), Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=edge, StrokeJoin=RJ, MaskFilter=blurp(edge * 0.4)))
        for pth, _ in parts: c.drawPath(pth, P(Color=C(38, 22, 8), MaskFilter=blurp(edge * 0.4)))
        c.restore(); c.restore()
    for pth, _ in parts: c.drawPath(pth, P(Color=C(176, 160, 134), Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=edge, StrokeJoin=RJ)) if False else None
    c.save(); c.translate(edge * 0.28 * SF[0], edge * 0.1)                      # paper thickness on the shaded side
    for pth, _ in parts: c.drawPath(pth, P(Color=C(164, 146, 118), Style=ST, StrokeWidth=edge, StrokeJoin=RJ))
    c.restore()
    for pth, _ in parts: c.drawPath(pth, P(Color=C(*PAPER), Style=ST, StrokeWidth=edge, StrokeJoin=RJ))
    for pth, col in parts: c.drawPath(pth, P(Color=C(*col)))
def tab(c, w, k):
    """the slit in the map and the little folded paper foot under a pop-up"""
    c.drawPath(poly([(-w, 0), (w, 0), (w * 1.12, k), (-w * 1.12, k)]), P(Color=C(38, 22, 8, 90), MaskFilter=blurp(k * 0.3))); c.drawPath(poly([(-w, -k * 0.1), (w, -k * 0.1), (w * 1.08, k * 0.75), (-w * 1.08, k * 0.75)]), P(Color=C(236, 226, 204))); c.drawLine(-w, 0, w, 0, P(Color=C(120, 100, 74), Style=ST, StrokeWidth=max(1, k * 0.14)))
def rect(x0, y0, x1, y1, r=0.0): p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(R4(x0, y0, x1, y1), r, r)); return p
def circ(x, y, r): p = skia.Path(); p.addCircle(x, y, r); return p
def oval(x0, y0, x1, y1): p = skia.Path(); p.addOval(R4(x0, y0, x1, y1)); return p
def pin(c, x, y, s, e, rgb=(222, 58, 50)):
    if e < -0.45: return
    drop = 0 if e >= 0 else (e / 0.45) ** 2 * H * 0.5; sq = 1 + (0.22 * math.exp(-e * 7) * math.cos(e * 22) if e > 0 else 0); a = min(1, (e + 0.45) / 0.45); d = [v * 0.68 for v in rgb]
    c.drawOval(RW(x - s * 0.45, y - s * 0.1, s * 0.9, s * 0.2), P(Color=C(40, 25, 10, 110 * a), MaskFilter=blurp(s * 0.06))); c.save(); c.translate(x, y - drop); c.scale(1 / sq ** 0.5, sq); R = s * 0.5; cy0 = -s * 1.25
    b = skia.Path(); b.moveTo(0, 0); b.cubicTo(-R * 0.35, -R * 0.6, -R, -R * 1.2, -R, cy0); b.arcTo(R4(-R, cy0 - R, R, cy0 + R), 180, 180, False); b.cubicTo(R, -R * 1.2, R * 0.35, -R * 0.6, 0, 0); b.close()
    c.drawPath(b, P(Color=C(*d))); c.save(); c.translate(-R * 0.08, -R * 0.06); c.drawPath(b, P(Shader=skia.GradientShader.MakeRadial(skia.Point(-R * 0.35, cy0 - R * 0.4), R * 1.6, [C(rgb[0] + 35, rgb[1] + 60, rgb[2] + 60), C(*rgb), C(*d)], [0, 0.55, 1]))); c.restore()
    c.drawCircle(-R * 0.08, cy0 - R * 0.06, R * 0.42, P(Color=C(*d))); c.drawCircle(-R * 0.08, cy0 - R * 0.06, R * 0.36, P(Color=C(235, 225, 205))); c.restore()
def soldier(c, x, y, s, uni, facing=1, pop=1.0, step=0.0, helm="flat"):
    """uni = (coat, trousers+helmet, belt)"""
    if pop <= 0.01: return
    body, hl, band = uni; c.save(); c.translate(x, y); tab(c, s * 0.42, s * 0.16); c.scale(1, pop); c.translate(0, -abs(math.sin(step)) * s * 0.08); c.rotate(6 * math.sin(step)); face_dir(c, facing)
    hat = oval(-s * 0.46, -s * 1.98, s * 0.46, -s * 1.76) if helm == "flat" else rect(-s * 0.32, -s * 2.02, s * 0.32, -s * 1.78, s * 0.06)
    dome = skia.Path(); dome.addArc(RW(-s * 0.3, -s * 2.12, s * 0.6, s * 0.56), 180, 180); parts = [(rect(-s * 0.26, -s * 0.6, -s * 0.04, 0), hl), (rect(s * 0.04, -s * 0.6, s * 0.26, 0), hl), (rect(-s * 0.28, -s * 1.45, s * 0.28, -s * 0.55, s * 0.1), body), (circ(0, -s * 1.72, s * 0.3), (240, 200, 160)), (rect(s * 0.1, -s * 1.35, s * 0.95, -s * 1.24), (70, 52, 36)), (hat, hl)] + ([(dome, hl)] if helm == "flat" else [])
    cut(c, parts, s * 0.16); c.drawRect(R4(-s * 0.28, -s * 1.02, s * 0.28, -s * 0.92), P(Color=C(*band))); c.drawCircle(s * 0.12, -s * 1.68, s * 0.045, P(Color=C(30, 30, 30))); c.restore(); SF[0] = 1
def person(c, x, y, s, col, pop=1.0, facing=1, hat="bowler", arm=None, t=0.0, ph=0.0, legs=(50, 46, 44), hatc=(40, 36, 32), bob=0.0, extra=None):
    """cut-out person; arm = angle in deg of the front arm (0 = straight ahead, -80 = up), None = arms down"""
    if pop <= 0.01: return
    c.save(); c.translate(x, y); tab(c, s * 0.4, s * 0.16); c.scale(1, pop); c.translate(0, -abs(math.sin(t * 7 + ph)) * s * bob); face_dir(c, facing)
    parts = [(rect(-s * 0.24, -s * 0.6, -s * 0.03, 0), legs), (rect(s * 0.03, -s * 0.6, s * 0.24, 0), legs), (rect(-s * 0.31, -s * 1.42, s * 0.31, -s * 0.5, s * 0.12), col), (circ(0, -s * 1.7, s * 0.29), (240, 200, 160))]
    dk = tuple(v * 0.82 for v in col); ap_ = rect(0, -s * 0.075, s * 0.62, s * 0.075, s * 0.07); hd = circ(s * 0.62, 0, s * 0.09); m = skia.Matrix(); ang = 78 if arm is None else arm; m.setTranslate(s * 0.16, -s * 1.27); m.preRotate(ang); ap_.transform(m); hd.transform(m); parts += [(ap_, dk), (hd, (240, 200, 160))]
    if hat == "bowler": parts += [(rect(-s * 0.38, -s * 1.95, s * 0.38, -s * 1.87, s * 0.03), hatc), (rect(-s * 0.24, -s * 2.17, s * 0.24, -s * 1.9, s * 0.12), hatc)]
    elif hat == "cap": parts += [(rect(-s * 0.32, -s * 2.06, s * 0.32, -s * 1.86, s * 0.08), hatc), (rect(s * 0.05, -s * 1.9, s * 0.48, -s * 1.83, s * 0.03), (25, 25, 28))]
    elif hat == "plume": parts += [(rect(-s * 0.3, -s * 2.08, s * 0.3, -s * 1.86, s * 0.05), hatc), (oval(-s * 0.36, -s * 2.42, s * 0.42, -s * 2.0), (70, 140, 90))]
    elif hat == "lady": parts += [(oval(-s * 0.55, -s * 2.02, s * 0.55, -s * 1.8), (245, 240, 235)), (oval(-s * 0.3, -s * 2.25, s * 0.3, -s * 1.85), (245, 240, 235))]
    elif hat == "phones": parts += [(rect(-s * 0.3, -s * 2.02, s * 0.3, -s * 1.88, s * 0.1), hatc), (circ(-s * 0.02, -s * 1.7, s * 0.12), (60, 60, 66))]
    elif hat == "hair": parts += [(rect(-s * 0.3, -s * 2.02, s * 0.3, -s * 1.8, s * 0.12), hatc)]
    cut(c, parts, s * 0.15); c.drawCircle(s * 0.14, -s * 1.7, s * 0.045, P(Color=C(30, 30, 30)))
    if extra: extra(c, s)
    c.restore(); SF[0] = 1
def car(c, x, y, s, facing=1, pop=1.0, t=0.0, moving=True, col=(46, 60, 88), riders=True, rot=0.0, tag=None):
    """open 1910s touring car, s = half length"""
    if pop <= 0.01: return
    c.save(); c.translate(x, y); c.drawOval(RW(-s * 1.1, -s * 0.1, s * 2.2, s * 0.24), P(Color=C(40, 25, 10, 100), MaskFilter=blurp(s * 0.06))); c.scale(1, pop); c.rotate(rot); face_dir(c, facing); b = abs(math.sin(t * 16)) * s * 0.03 if moving else 0; c.translate(0, -b)
    if riders:
        for px, hat, cc in ((-s * 0.62, (70, 140, 90), (90, 120, 160)), (-s * 0.3, (245, 240, 235), (235, 230, 225)), (s * 0.22, (50, 50, 54), (110, 90, 70))):
            cut(c, [(rect(px - s * 0.13, -s * 0.86, px + s * 0.13, -s * 0.45, s * 0.05), cc), (circ(px, -s * 0.98, s * 0.125), (240, 200, 160)), (rect(px - s * 0.17, -s * 1.17, px + s * 0.17, -s * 1.06, s * 0.05), hat)], s * 0.07)
    body = poly([(-s, -s * 0.62), (-s * 0.08, -s * 0.62), (-s * 0.02, -s * 0.5), (s * 0.4, -s * 0.5), (s * 0.45, -s * 0.6), (s * 0.95, -s * 0.55), (s * 0.98, -s * 0.2), (-s, -s * 0.2)]); fold = rect(-s * 1.12, -s * 0.78, -s * 0.82, -s * 0.58, s * 0.05)
    wheels = [circ(k * s, -s * 0.2, s * 0.24) for k in (-0.62, 0.66)]; cut(c, [(fold, (40, 38, 36)), (body, col)] + [(w, (34, 32, 32)) for w in wheels], s * 0.08)
    c.drawLine(s * 0.44, -s * 0.56, s * 0.36, -s * 0.95, P(Color=C(40, 38, 36), Style=ST, StrokeWidth=s * 0.05)); c.drawCircle(s * 0.98, -s * 0.46, s * 0.07, P(Color=C(255, 225, 120))); c.drawLine(-s * 0.35, -s * 0.58, -s * 0.35, -s * 0.24, P(Color=C(20, 28, 44), Style=ST, StrokeWidth=s * 0.02))
    for k in (-0.62, 0.66):
        c.drawCircle(k * s, -s * 0.2, s * 0.13, P(Color=C(225, 215, 195)))
        for j in range(4): a = t * (11 if moving else 0) + j * math.pi / 4; c.drawLine(k * s - math.cos(a) * s * 0.12, -s * 0.2 - math.sin(a) * s * 0.12, k * s + math.cos(a) * s * 0.12, -s * 0.2 + math.sin(a) * s * 0.12, P(Color=C(60, 54, 50), Style=ST, StrokeWidth=s * 0.02))
    if tag: 
        c.save(); c.scale(facing, 1); f = skia.Font(CONDF, s * 0.17); tw = f.measureText(tag); c.drawRect(RW(facing * -s * 0.62 - tw / 2 - s * 0.04 if False else -tw / 2 - s * 0.05 - facing * s * 0.12, -s * 0.46, tw + s * 0.1, s * 0.2), P(Color=C(245, 240, 225))); c.drawString(tag, -tw / 2 - facing * s * 0.12, -s * 0.3, f, P(Color=C(20, 20, 20))); c.restore()
    c.restore(); SF[0] = 1
def ship(c, x, y, s, pop, t, flag="us", col=(70, 76, 84)):
    if pop <= 0.01: return
    c.save(); c.translate(x, y); shadow(c, s, 2.0); c.scale(1, pop); c.translate(0, math.sin(t * 3 + x) * s * 0.03); hull = poly([(-s, -s * 0.28), (s * 1.1, -s * 0.34), (s * 0.8, 0), (-s * 0.85, 0)])
    cut(c, [(rect(-s * 0.02, -s * 1.15, s * 0.03, -s * 0.5), (60, 60, 64)), (rect(-s * 0.45, -s * 0.56, s * 0.35, -s * 0.26), (150, 154, 158)), (rect(-s * 0.18, -s * 0.8, s * 0.12, -s * 0.5), (170, 172, 174)), (rect(s * 0.4, -s * 0.44, s * 0.6, -s * 0.3), (120, 124, 130)), (hull, col)], s * 0.09)
    c.drawLine(s * 0.55, -s * 0.4, s * 0.95, -s * 0.46, P(Color=C(90, 94, 100), Style=ST, StrokeWidth=s * 0.05)); flag_rect(c, flag, RW(s * 0.04, -s * 1.15, s * 0.36, s * 0.22), False); c.restore()
def plane(c, x, y, s, ang=0.0, pop=1.0, col=(120, 128, 140), kind="jet", flag=None, lift=0.9, t=0.0):
    """top-view paper aircraft, ang = heading in deg (0 = right), with a cast shadow (lift = height)"""
    if pop <= 0.01: return
    def shape():
        if kind == "airliner":  return [(poly([(s * .05, 0), (-s * .5, -s * .85), (-s * .68, -s * .85), (-s * .28, 0), (-s * .68, s * .85), (-s * .5, s * .85)]), tuple(v * 0.9 for v in col)), (poly([(-s * .78, 0), (-s * 1.05, -s * .34), (-s * 1.15, -s * .34), (-s * 1.0, 0), (-s * 1.15, s * .34), (-s * 1.05, s * .34)]), tuple(v * 0.9 for v in col)), (oval(-s * 1.05, -s * .13, s * 1.05, s * .13), col)] + [(rect(-s * .2 - k * .16 * s, sg * s * (.34 + .22 * k) - s * .05, s * .06 - k * .16 * s, sg * s * (.34 + .22 * k) + s * .05, s * .04), (150, 150, 155)) for k in (0, 1) for sg in (-1, 1)]
        if kind == "bomber": return [(rect(-s * .02, -s * 1.2, s * .26, s * 1.2, s * .1), tuple(v * 0.92 for v in col)), (rect(-s * .95, -s * .42, -s * .75, s * .42, s * .06), tuple(v * 0.92 for v in col)), (oval(-s, -s * .13, s * .85, s * .13), col)] + [(rect(s * .16, k * s - s * .06, s * .42, k * s + s * .06, s * .05), (90, 92, 98)) for k in (-.75, -.38, .38, .75)]
        if kind == "u2": return [(poly([(s * .22, 0), (s * .02, -s * 1.5), (-s * .1, -s * 1.5), (-s * .14, 0), (-s * .1, s * 1.5), (s * .02, s * 1.5)]), tuple(v * 0.9 for v in col)), (rect(-s * .9, -s * .36, -s * .74, s * .36, s * .03), tuple(v * 0.9 for v in col)), (oval(-s, -s * .1, s * .85, s * .1), col)]
        if kind == "prop": return [(rect(s * .1, -s * .95, s * .42, s * .95, s * .12), tuple(v * 0.92 for v in col)), (rect(-s * .85, -s * .34, -s * .66, s * .34, s * .08), tuple(v * 0.92 for v in col)), (oval(-s * .9, -s * .13, s * .72, s * .13), col)]
        return [(poly([(s * .15, 0), (-s * .55, -s * .72), (-s * .75, -s * .72), (-s * .55, 0), (-s * .75, s * .72), (-s * .55, s * .72)]), tuple(v * 0.9 for v in col)), (poly([(-s * .7, 0), (-s * .98, -s * .3), (-s * 1.06, -s * .3), (-s * .95, 0), (-s * 1.06, s * .3), (-s * .98, s * .3)]), tuple(v * 0.9 for v in col)), (oval(-s * .95, -s * .11, s, s * .11), col)]
    c.save(); c.translate(x + s * 0.3 * lift, y + s * 0.95 * lift); c.scale(pop, pop); c.rotate(ang)
    for p_, _ in shape(): c.drawPath(p_, P(Color=C(40, 25, 10, 45), MaskFilter=blurp(s * 0.05)))
    c.restore(); c.save(); c.translate(x, y); c.scale(pop, pop); c.rotate(ang); cut(c, shape(), s * 0.1, False); c.drawOval(RW(s * 0.45, -s * 0.06, s * 0.24, s * 0.12), P(Color=C(60, 90, 120)))
    if kind == "prop": a = t * 40; c.drawLine(s * .74, -s * .3 * math.cos(a), s * .74, s * .3 * math.cos(a), P(Color=C(60, 54, 50), Style=ST, StrokeWidth=s * .04))
    if flag:
        for sg in (-1, 1): roundel(c, (s * .1 if kind in ("bomber", "prop") else -s * .36) , sg * s * .56, s * .11, flag)
    c.restore()
def roundel(c, x, y, r, flag):
    if flag == "us": c.drawCircle(x, y, r, P(Color=C(40, 50, 110))); c.drawPath(star(x, y, r * 0.9), P(Color=C(255, 255, 255)))
    elif flag == "su": c.drawPath(star(x, y, r * 1.25), P(Color=C(*PAPER))); c.drawPath(star(x, y, r), P(Color=C(204, 30, 24)))
    elif flag == "jp": c.drawCircle(x, y, r * 1.1, P(Color=C(*PAPER))); c.drawCircle(x, y, r * 0.9, P(Color=C(188, 0, 45)))
    elif flag == "kr": c.drawCircle(x, y, r, P(Color=C(60, 130, 190)))
def blast(c, x, y, s, e, fire=1.0):
    if e <= 0 or e > 4: return
    k = min(1.15, upop(e)); a = 1 if e < 1.5 else max(0, 1 - (e - 1.5) / 2.5)
    for j in range(7): q = (e * 0.35 + j / 7) % 1; c.drawCircle(x + math.sin(j * 2.1) * s * 0.4 + q * s * 0.2, y - q * s * 1.6, s * (0.25 + q * 0.4), P(Color=C(80, 70, 60, 150 * (1 - q) * a)))
    b = poly([(x + s * (0.9 if i % 2 == 0 else 0.45) * k * math.cos(i * math.pi / 8 + e * 0.6), y + s * (0.9 if i % 2 == 0 else 0.45) * k * math.sin(i * math.pi / 8 + e * 0.6) * 0.8) for i in range(16)]); fa = max(0, 1 - e / 1.4) * fire
    c.drawPath(b, P(Color=C(*PAPER, 255 * fa), Style=ST, StrokeWidth=s * 0.08, StrokeJoin=RJ)); c.drawPath(b, P(Color=C(255, 150, 40, 255 * fa))); c.save(); c.translate(x, y); c.scale(0.55, 0.55); c.translate(-x, -y); c.drawPath(b, P(Color=C(255, 225, 90, 255 * fa))); c.restore()
def fit(txt, size, maxw, tf=None):
    f = skia.Font(tf or CONDF, size); w = f.measureText(txt); return skia.Font(tf or CONDF, size * min(1, maxw / max(1, w)))
def card(c, x, y, w, lines, head, stamp=None, e_st=0.0, tilt=0.0, pop=1.0, hc=(60, 40, 28), h=None):
    """paper note; (x,y) = bottom centre"""
    if pop <= 0.01: return
    h = h or w * 0.62; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(pop, pop); r = RW(-w / 2, -h, w, h); c.drawRect(r.makeOffset(w * 0.02, w * 0.03), P(Color=C(60, 40, 20, 120))); c.drawRect(r, P(Color=C(244, 232, 200))); c.drawRect(r, P(Color=C(30, 24, 18), Style=ST, StrokeWidth=w * 0.012))
    hh = min(h * 0.26, w * 0.17); c.drawRect(RW(-w / 2, -h, w, hh), P(Color=C(*hc))); f = fit(head, hh * 0.78, w * 0.92); c.drawString(head, -f.measureText(head) / 2, -h + hh * 0.77, f, P(Color=C(244, 232, 200))); n = len(lines); rh = (h - hh) / (n + 0.35)
    for k, s in enumerate(lines): f2 = fit(s, min(rh * 0.82, w * 0.17), w * 0.9); c.drawString(s, -f2.measureText(s) / 2, -h + hh + rh * (k + 0.92), f2, P(Color=C(50, 35, 25)))
    if stamp and e_st > 0:
        s = 1 + 1.2 * max(0, 1 - e_st / 0.18) ** 2; c.save(); c.translate(0, -(h - hh) * 0.42); c.rotate(-10); c.scale(s, s); f3 = fit(stamp, w * 0.2, w * 0.86); tw = f3.measureText(stamp); sz = f3.getSize(); rr = RW(-tw / 2 - sz * 0.2, -sz * 0.92, tw + sz * 0.4, sz * 1.18)
        c.drawRect(rr, P(Color=C(244, 232, 200, 225))); c.drawRect(rr, P(Color=C(200, 30, 28), Style=ST, StrokeWidth=sz * 0.1)); c.drawString(stamp, -tw / 2, 0, f3, P(Color=C(200, 30, 28))); c.restore()
    c.restore()
def bubble(c, x, y, w, lines, pop=1.0, tail=-1, rgb=(255, 255, 255), fg=INK, shout=False):
    """speech bubble; (x,y) = tip of the tail"""
    if pop <= 0.01: return
    f = min((fit(s, w * 0.2, w * 0.84) for s in lines), key=lambda f: f.getSize()); sz = f.getSize(); h = sz * (1.12 * len(lines) + 0.55); c.save(); c.translate(x, y); c.scale(pop, pop); by = -h - sz * 0.7; bx = -w / 2 - tail * w * 0.22
    if shout: n = 22; b = poly([(bx + w / 2 + (w * 0.58 if i % 2 == 0 else w * 0.5) * math.cos(2 * math.pi * i / (2 * n)), by + h / 2 + (h * 0.86 if i % 2 == 0 else h * 0.68) * math.sin(2 * math.pi * i / (2 * n))) for i in range(2 * n)])
    else: b = rect(bx, by, bx + w, by + h, sz * 0.4)
    tl = poly([(0, 0), (-tail * w * 0.05, by + h * 0.8), (-tail * w * 0.2, by + h * 0.8)])
    for p_ in (b, tl): c.drawPath(p_, P(Color=C(*INK), Style=ST, StrokeWidth=sz * 0.13, StrokeJoin=RJ))
    for p_ in (b, tl): c.drawPath(p_, P(Color=C(*rgb)))
    for k, s in enumerate(lines): c.drawString(s, bx + w / 2 - f.measureText(s) / 2, by + sz * (1.12 * k + 1.12), f, P(Color=C(*fg)))
    c.restore()
def newspaper(c, x, y, w, e, lines, rot=-4, name="EXTRA!"):
    pv = clamp(upop(e), 0, 1.15)
    if pv <= 0.01: return
    h = w * 1.2; c.save(); c.translate(x, y); c.rotate(rot); c.scale(pv, pv); r = RW(-w / 2, -h, w, h); c.drawRect(r.makeOffset(w * 0.02, w * 0.03), P(Color=C(60, 40, 20, 120))); c.drawRect(r, P(Color=C(240, 234, 218))); c.drawRect(r, P(Color=C(40, 36, 30), Style=ST, StrokeWidth=w * 0.01))
    f = fit(name, w * 0.13, w * 0.86, SERIF); c.drawString(name, -f.measureText(name) / 2, -h * 0.86, f, P(Color=C(30, 26, 22))); c.drawLine(-w * 0.44, -h * 0.82, w * 0.44, -h * 0.82, P(Color=C(30, 26, 22), Style=ST, StrokeWidth=w * 0.008))
    for k, s in enumerate(lines): f2 = fit(s, w * 0.17, w * 0.88); c.drawString(s, -f2.measureText(s) / 2, -h * (0.66 - k * 0.15), f2, P(Color=C(30, 26, 22) if k < len(lines) - 1 else C(150, 30, 26)))
    for k in range(5): c.drawLine(-w * 0.42, -h * (0.22 - k * 0.04), w * (0.42 - (k % 3) * 0.1), -h * (0.22 - k * 0.04), P(Color=C(120, 112, 100), Style=ST, StrokeWidth=w * 0.012))
    c.restore()
def clockface(c, x, y, r, hh, mm, pop=1.0, rgb=RED):
    if pop <= 0.01: return
    c.save(); c.translate(x, y); c.scale(pop, pop); c.drawCircle(r * 0.05, r * 0.08, r * 1.1, P(Color=C(40, 25, 10, 110))); c.drawCircle(0, 0, r * 1.1, P(Color=C(*PAPER))); c.drawCircle(0, 0, r, P(Color=C(60, 44, 34))); c.drawCircle(0, 0, r * 0.9, P(Color=C(246, 238, 214)))
    for k in range(12): a = k * math.pi / 6; c.drawLine(math.sin(a) * r * 0.72, -math.cos(a) * r * 0.72, math.sin(a) * r * 0.84, -math.cos(a) * r * 0.84, P(Color=C(40, 30, 24), Style=ST, StrokeWidth=r * (0.07 if k % 3 == 0 else 0.035)))
    for a, l, w, cc in (((hh % 12 + mm / 60) * math.pi / 6, 0.45, 0.1, (40, 30, 24)), (mm * math.pi / 30, 0.7, 0.07, rgb)): c.drawLine(0, 0, math.sin(a) * r * l, -math.cos(a) * r * l, P(Color=C(*cc), Style=ST, StrokeWidth=r * w, StrokeCap=RC))
    c.drawCircle(0, 0, r * 0.08, P(Color=C(40, 30, 24))); c.restore()
def calendar(c, x, y, w, month, day, pop=1.0, rot=-3, e_flip=9.0):
    if pop <= 0.01: return
    h = w * 1.1; c.save(); c.translate(x, y); c.rotate(rot); c.scale(pop, pop * (1 if e_flip > 0.2 else abs(math.cos(e_flip / 0.2 * math.pi)) * 0.9 + 0.1)); r = RW(-w / 2, -h, w, h); c.drawRect(r.makeOffset(w * 0.03, w * 0.04), P(Color=C(60, 40, 20, 120))); c.drawRect(r, P(Color=C(248, 242, 224))); c.drawRect(RW(-w / 2, -h, w, h * 0.3), P(Color=C(*RED)))
    c.drawRect(r, P(Color=C(30, 24, 18), Style=ST, StrokeWidth=w * 0.014)); f = fit(month, h * 0.22, w * 0.86); c.drawString(month, -f.measureText(month) / 2, -h * 0.78, f, P(Color=C(255, 255, 255))); f = skia.Font(CONDF, h * 0.66); c.drawString(day, -f.measureText(day) / 2, -h * 0.1, f, P(Color=C(30, 24, 20)))
    for k in (-0.3, 0.3): c.drawCircle(k * w, -h, w * 0.045, P(Color=C(60, 54, 50)))
    c.restore()
def radar(c, x, y, r, t, blips=(), pop=1.0, rgb=(90, 255, 140), label=None):
    """green scope; blips = [(u,v,size,alpha)] in units of r"""
    if pop <= 0.01: return
    c.save(); c.translate(x, y); c.scale(pop, pop); c.drawCircle(r * 0.04, r * 0.07, r * 1.14, P(Color=C(40, 25, 10, 110))); c.drawCircle(0, 0, r * 1.14, P(Color=C(*PAPER))); c.drawCircle(0, 0, r * 1.06, P(Color=C(70, 72, 76))); c.drawCircle(0, 0, r, P(Color=C(8, 34, 20)))
    for k in (0.33, 0.66, 0.97): c.drawCircle(0, 0, r * k, P(Color=C(*rgb, 90), Style=ST, StrokeWidth=r * 0.012))
    c.drawLine(-r, 0, r, 0, P(Color=C(*rgb, 70), Style=ST, StrokeWidth=r * 0.01)); c.drawLine(0, -r, 0, r, P(Color=C(*rgb, 70), Style=ST, StrokeWidth=r * 0.01)); c.save(); cp = circ(0, 0, r); c.clipPath(cp, doAntiAlias=True); a0 = t * 150
    for k in range(26): q = skia.Path(); q.moveTo(0, 0); q.arcTo(RW(-r, -r, 2 * r, 2 * r), a0 - k * 2.2, 2.4, False); q.close(); c.drawPath(q, P(Color=C(*rgb, 120 * (1 - k / 26) ** 1.6)))
    for u, v, sz, al in blips: c.drawCircle(u * r, v * r, r * sz * 1.9, P(Color=C(*rgb, 90 * al), MaskFilter=blurp(r * sz * 0.8))); c.drawCircle(u * r, v * r, r * sz, P(Color=C(220, 255, 220, 255 * al)))
    c.restore()
    if label: f = fit(label, r * 0.2, r * 1.8); tw = f.measureText(label); c.drawRect(RW(-tw / 2 - r * 0.08, r * 1.0, tw + r * 0.16, r * 0.26), P(Color=C(30, 24, 20))); c.drawString(label, -tw / 2, r * 1.2, f, P(Color=C(*rgb)))
    c.restore()
def phone(c, x, y, s, e, pop=1.0, col=(190, 34, 30), ringing=True):
    if pop <= 0.01: return
    k = math.sin(e * 50) * 5 if ringing and (e % 1.0) < 0.55 else 0; c.save(); c.translate(x, y); shadow(c, s, 1.9); c.scale(pop, pop); c.save(); c.rotate(k * 0.4)
    cut(c, [(poly([(-s * .6, 0), (-s * .4, -s * .62), (s * .4, -s * .62), (s * .6, 0)]), col)], s * .1); c.drawCircle(0, -s * .28, s * .2, P(Color=C(245, 238, 220)))
    for j in range(8): c.drawCircle(math.cos(j * .785) * s * .135, -s * .28 + math.sin(j * .785) * s * .135, s * .028, P(Color=C(60, 40, 36)))
    c.restore(); c.save(); c.translate(0, -s * .72 - abs(k) * s * .012); c.rotate(k); cut(c, [(rect(-s * .62, -s * .1, s * .62, s * .06, s * .07), col), (rect(-s * .7, -s * .12, -s * .4, s * .16, s * .07), col), (rect(s * .4, -s * .12, s * .7, s * .16, s * .07), col)], s * .1); c.restore()
    if ringing and (e % 1.0) < 0.55:
        for sg in (-1, 1):
            for j in (1, 2): q = skia.Path(); q.addArc(RW(sg * s * .75 - s * .2 * j, -s * .95 - s * .2 * j, s * .4 * j, s * .4 * j), -40 if sg > 0 else 140, 80); c.drawPath(q, P(Color=C(60, 40, 30), Style=ST, StrokeWidth=s * .05, StrokeCap=RC))
    c.restore()
def missile(c, x, y, s, ang, pop=1.0, col=(214, 210, 200), tip=(205, 30, 28), t=0.0):
    if pop <= 0.01: return
    c.save(); c.translate(x, y); c.scale(pop, pop); c.rotate(ang); cut(c, [(poly([(-s * 1.0, 0), (-s * 1.5, -s * .16 - s * .06 * math.sin(t * 40)), (-s * 1.9 - s * .2 * math.sin(t * 31), 0), (-s * 1.5, s * .16)]), (255, 170, 50)), (poly([(-s, -s * .16), (-s * 1.2, -s * .42), (-s * .7, -s * .16)]), tip), (poly([(-s, s * .16), (-s * 1.2, s * .42), (-s * .7, s * .16)]), tip), (rect(-s, -s * .16, s * .6, s * .16, s * .03), col), (poly([(s * .6, -s * .16), (s * 1.05, 0), (s * .6, s * .16)]), tip)], s * .1, False); c.restore()
def moon(c, x, y, r, pop=1.0, expr="happy", t=0.0):
    if pop <= 0.01: return
    c.save(); c.translate(x, y); c.scale(pop, pop); c.drawCircle(0, 0, r * 1.5, P(Color=C(255, 246, 200, 80), MaskFilter=blurp(r * 0.3))); c.drawCircle(r * .04, r * .07, r * 1.06, P(Color=C(40, 25, 10, 100))); c.drawCircle(0, 0, r * 1.06, P(Color=C(*PAPER))); c.drawCircle(0, 0, r, P(Color=C(236, 228, 196)))
    for u, v, k in ((-.55, -.45, .16), (.6, -.35, .12), (-.65, .35, .1), (.5, .55, .18), (-.1, .75, .09), (.1, -.72, .1)): c.drawCircle(u * r, v * r, k * r, P(Color=C(208, 198, 164)))
    draw_face(c, 0, 0, r * 1.05, expr, t, 0.0); c.restore()
def cloud(c, x, y, s, a=1.0, col=(246, 244, 240)):
    if a <= 0: return
    g = skia.Path()
    for u, v, k in ((-.7, 0, .38), (-.25, -.22, .5), (.3, -.15, .46), (.75, .03, .34), (0, .1, .45)): g.addCircle(x + u * s, y + v * s, k * s)
    c.drawPath(g, P(Color=C(60, 45, 30, 60 * a), MaskFilter=blurp(s * .08))); c.drawPath(g, P(Color=C(*col, 245 * a)))
def block3d(c, pj, x0, y0, x1, y1, h, roof=(206, 172, 124), wall=(176, 138, 92), win=True):
    """a paper building folded up from the map: world rectangle, h = height in world units; long shadow on the map to the right"""
    q = [pj(x, y) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    if q[3][1] <= q[0][1] or q[2][1] <= q[1][1] or max(p[2] for p in q) > 9 or max(abs(p[1]) for p in q) > 3 * H or max(abs(p[0]) for p in q) > 5 * W: return      # behind the camera
    if max(p[0] for p in q) < -W * .1 or min(p[0] for p in q) > W * 1.1 or min(p[1] for p in q) > H * 1.25 or max(p[1] for p in q) < -H * .05: return
    b = [(p[0], p[1]) for p in q]; t_p = [(p[0], p[1] - h * p[2] * Z) for p in q]; sx = [(p[0] + h * p[2] * Z * .8, p[1] - h * p[2] * Z * .25) for p in q]
    c.drawPath(poly([b[3], b[2], sx[2], sx[1], sx[0], b[0]]), P(Color=C(38, 22, 8, 85), MaskFilter=blurp(3 * Z))); e = P(Color=C(*PAPER), Style=ST, StrokeWidth=max(1, 3.2 * Z), StrokeJoin=RJ)
    def side(k0, k1): p_ = poly([b[k0], b[k1], t_p[k1], t_p[k0]]); c.drawPath(p_, P(Color=C(*[v * .8 for v in wall]))); c.drawPath(p_, e)
    side(0, 3); side(1, 2); fr = poly([b[3], b[2], t_p[2], t_p[3]]); c.drawPath(fr, P(Color=C(*wall))); hw = math.hypot(b[3][0] - t_p[3][0], b[3][1] - t_p[3][1])
    if win and hw > 14 * Z:
        n = max(2, int((x1 - x0) / 20))
        for i in range(n): u = (i + .5) / n; bx, by = lerp(b[3][0], b[2][0], u), lerp(b[3][1], b[2][1], u); c.drawRect(RW(bx - hw * .1, by - hw * .72, hw * .2, hw * .36), P(Color=C(96, 70, 50)))
    c.drawPath(fr, e); rf = poly(t_p); c.drawPath(rf, P(Color=C(*roof))); m0, m1 = [((t_p[a][0] + t_p[b_][0]) / 2, (t_p[a][1] + t_p[b_][1]) / 2) for a, b_ in ((0, 3), (1, 2))]; c.drawLine(*m0, *m1, P(Color=C(130, 92, 56, 130), Style=ST, StrokeWidth=max(1, 2 * Z))); c.drawPath(rf, e)
UNI = {"ah": ((120, 140, 160), (88, 104, 122), (60, 44, 34)), "rs": ((150, 138, 96), (110, 100, 66), (70, 50, 36)), "us": ((112, 104, 72), (84, 78, 52), (60, 80, 160)), "su": ((134, 118, 78), (98, 84, 54), (180, 30, 30)), "de": ((110, 120, 104), (70, 78, 70), (40, 36, 34))}
def mood(keys, t):
    cur = keys[0]
    for k in keys:
        if k[0] <= t: cur = k
    return cur[1], cur[2], t - cur[0]
def face(c, x, y, t0, keys, t, pj, t1=1e9, lo=0.13, hi=0.27):
    if t < t0 or t > t1: return
    sx, sy, sc = pj(x, y); w0 = min(W * hi, max(W * lo, 230 * sc * Z))
    if sx < w0 * 0.55 or sx > W - w0 * 0.55 or sy < H * 0.2 or sy > H * 0.93: return
    pv = clamp(upop(t - t0), 0, 1.15) * (1 - ease((t - t1 + 0.2) / 0.2)); expr, look, since = mood(keys, t); pv *= 1 + 0.12 * math.exp(-since * 9) * math.cos(since * 22) if 0 < since < 0.6 else 1; w = w0 * pv
    if w < 2: return
    blink = 0.0; c.drawOval(RW(sx - w * 0.45, sy + w * 0.3, w * 0.9, w * 0.12), P(Color=C(40, 25, 10, 70), MaskFilter=blurp(w * 0.03))); draw_face(c, sx, sy, w, expr, t, blink, look=look)
# ---------------------------------------------------------------- HUD
def title(c, text, fy, size, fg=INK, bar=GOLD, e=1.0, a=1.0):
    f = fit(text, size * Z, W * 0.84); sz = f.getSize(); tw = f.measureText(text); sc = 1 + 0.25 * math.exp(-e * 12) * math.cos(e * 25) if e < 0.5 else 1; c.save(); c.translate(W / 2, H * fy); c.scale(sc, sc)
    r = RW(-tw / 2 - sz * 0.25, -sz * 0.62, tw + sz * 0.5, sz * 1.12); c.drawRoundRect(r.makeOffset(sz * 0.05, sz * 0.07), sz * 0.12, sz * 0.12, P(Color=C(0, 0, 0, 90 * a))); c.drawRoundRect(r, sz * 0.12, sz * 0.12, P(Color=C(*bar, 255 * a))); c.drawString(text, -tw / 2, sz * 0.36, f, P(Color=C(*fg, 255 * a))); c.restore()
def stampt(c, text, fy, size, rgb, e, rot=-6):
    f = fit(text, size * Z, W * 0.8); sz = f.getSize(); tw = f.measureText(text); s = 1 + 1.2 * max(0, 1 - e / 0.18) ** 2; c.save(); c.translate(W / 2, H * fy); c.rotate(rot); c.scale(s, s); r = RW(-tw / 2 - sz * 0.25, -sz * 0.7, tw + sz * 0.5, sz * 1.2)
    c.drawRect(r, P(Color=C(30, 20, 14, 215))); c.drawRect(r, P(Color=C(*rgb), Style=ST, StrokeWidth=sz * 0.08)); c.drawString(text, -tw / 2, sz * 0.32, f, P(Color=C(*rgb))); c.restore()
def board(c, rows, fy=0.13, size=110, bar=GOLD):
    """scoreboard panel: rows = [(label, value, on, seconds since change)]"""
    sz = size * Z; f = skia.Font(CONDF, sz * 0.72); fv = skia.Font(CONDF, sz); lw = max(f.measureText(l) for l, *_ in rows); vw = max(fv.measureText(str(v)) for _, v, *_ in rows); k = min(1, W * 0.78 / (lw + vw + sz * 0.6)); w = lw + vw + sz * 0.6; h = sz * 1.12 * len(rows) + sz * 0.3
    c.save(); c.translate(W / 2, H * fy); c.scale(k, k); r = RW(-w / 2 - sz * 0.3, -sz * 0.75, w + sz * 0.6, h); c.drawRoundRect(r, sz * 0.2, sz * 0.2, P(Color=C(40, 28, 18, 238))); c.drawRoundRect(r, sz * 0.2, sz * 0.2, P(Color=C(*bar), Style=ST, StrokeWidth=sz * 0.06))
    for i, (l, v, on, e) in enumerate(rows): y = sz * (0.32 + 1.12 * i); s = 1 + 0.7 * max(0, 1 - e / 0.18) if on and e >= 0 else 1; c.drawString(l, -w / 2, y, f, P(Color=C(255, 255, 255, 255 if on else 90))); c.save(); c.translate(w / 2 - fv.measureText(str(v)) / 2, y - sz * 0.35); c.scale(s, s); c.drawString(str(v), -fv.measureText(str(v)) / 2, sz * 0.35, fv, P(Color=C(*(bar if on else (120, 110, 100))))); c.restore()
    c.restore()
# ---------------------------------------------------------------- frame loop
yy = np.arange(H, dtype=np.float32)[:, None]; DOF = np.repeat(np.clip((np.abs(yy - H * 0.5) - H * 0.24) / (H * 0.3), 0, 1) * 0.6, W, 1)[..., None]
vx = (np.arange(W) - W / 2) / (W / 2); vy = (np.arange(H) - H / 2) / (H / 2); VIG = (1 - 0.2 * np.clip(np.sqrt(vx[None, :] ** 2 * 0.8 + vy[:, None] ** 2 * 0.6) - 0.35, 0, 1) ** 1.5)[..., None].astype(np.float32)
def subword(c, t):
    for s in TM:
        if s["start"] <= t <= s["end"] + 0.2: tk = s["caption"].split(); w = [len(k) + 2 for k in tk]; u = (t - s["start"]) / (s["end"] - s["start"]) * sum(w); q = 0
        else: continue
        for k, v in zip(tk, w):
            q += v
            if u <= q: break
        f = skia.Font(CONDF, H * 0.075); k = k.upper().strip(".,:;!?"); x = W / 2 - f.measureText(k) / 2; y = H * 0.775; c.drawString(k, x, y, f, P(Color=C(0, 0, 0), Style=ST, StrokeWidth=H * 0.012, StrokeJoin=RJ)); c.drawString(k, x, y, f, P(Color=C(255, 255, 255))); return
def run(S):
    global CAMK
    CAMK[:] = S["KEYS"]; SHAKE[:] = S.get("SHAKES", []); a = [k[0] for k in CAMK]
    for p_, q_ in zip(a, a[1:]):
        if q_ <= p_: print("CAMERA KEY ORDER", p_, q_)
    json.dump(a, open(f"{PRJ}/audio/camkeys.json", "w")); surf = skia.Surface(W, H); wash = S.get("WASH")
    def frame(t):
        c = surf.getCanvas(); c.clear(C(150, 130, 95)); M = matrix(t); c.save(); c.concat(M); c.drawImageRect(tex, R4(X0, Y0, X1, Y1), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), P())
        for key, fl, a0, a1, *bx in S["FLAGS"]:
            if a0 <= t < a1: fill_flag(c, key, fl, (t - a0) / 0.4 if a0 > 0 else 1.0, bx[0] if bx else None)
        S["plane_items"](c, t); c.restore(); rgb = surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., :3].astype(np.float32)
        sm = cv2.resize(cv2.GaussianBlur(cv2.resize(rgb, (W // 2, H // 2), interpolation=cv2.INTER_AREA), (0, 0), 2.0 * Z), (W, H), interpolation=cv2.INTER_LINEAR); rgb = (rgb * (1 - DOF) + sm * DOF) * VIG
        c.clear(C(0, 0, 0)); c.drawImage(skia.Image.fromarray(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), np.full((H, W), 255, np.uint8)]), colorType=skia.ColorType.kRGBA_8888_ColorType), 0, 0)
        def pj(x, y): p = M.mapXY(x, y); q = M.mapXY(x + 1, y); return p.x(), p.y(), math.hypot(q.x() - p.x(), q.y() - p.y()) / Z
        for key, (anc, t0, t1, keys) in (S["FACES"].items() if S.get("faces_on", lambda t: True)(t) else ()): x, y = PL[anc]; face(c, x, y, t0, keys, t, pj, t1)
        for y, fn in sorted(S["props"](t, pj), key=lambda it: it[0]): fn(c)
        if wash:
            on = clamp((t - wash[0]) / 0.2) * clamp((wash[1] - t) / 0.15)
            if on > 0: c.drawRect(RW(0, 0, W, H), P(Color=C(150, 20, 10, 60 * on)))
            if 0 <= t - wash[0] < 0.22: c.drawRect(RW(0, 0, W, H), P(Color=C(255, 250, 235, 190 * (1 - (t - wash[0]) / 0.22))))
        if "over" in S: S["over"](c, t, pj)
        if not A.nohud:
            for text, a, b, fy, size, fg, bar in S["HUD"]:
                if a <= t < b: title(c, text, fy, size, fg, bar, t - a, min(1, (t - a) * 8, (b - t) * 8))
            if "hud" in S: S["hud"](c, t)
            for text, a, b, fy, size, rgb_, rot in S["STAMPS"]:
                if a <= t < b: stampt(c, text, fy, size, rgb_, t - a, rot)
            if A.subs: subword(c, t)
        if t > DUR - 0.3: c.drawRect(RW(0, 0, W, H), P(Color=C(0, 0, 0, 255 * clamp((t - DUR + 0.3) / 0.3))))
        return surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)
    if A.stills:
        os.makedirs(A.out, exist_ok=True)
        for v in A.stills.split(","): t = float(v); cv2.imwrite(f"{A.out}/s{t:06.2f}.png", cv2.cvtColor(frame(t), cv2.COLOR_RGBA2BGR))
        return
    t1 = A.t1 if A.t1 is not None else DUR
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", A.out], stdin=subprocess.PIPE)
    for i in range(int(round(A.t0 * FPS)), int(math.ceil(t1 * FPS - 1e-6))): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("wrote", A.out)
