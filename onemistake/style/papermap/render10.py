"""10 s vintage paper-map clip with the One Mistake characters: flag-filled countries (Russia, Finland) with cartoon
eyes popping up, 3D red pin dropping on Moscow with rings, dotted route, paper cut-out soldiers popping up off the map
and marching to the border, 3D tilted camera that glides and turns."""
import json, math, subprocess, sys, numpy as np, cv2, skia
sys.path.insert(0, "/home/claude/scripts"); sys.path.insert(0, "/root/.claude/skills/synced/89ce6567-b187-475e-b266-98447e849d88_0fd65b6b-ccea-4faa-b3bf-597ea06fc309/cinematic-film/scripts")
from flag_char import draw_face
from map_chars import flag_russia
W, H, FPS, DUR = 1080, 1920, 30, 10.0
K = 9000
tj = json.load(open("/home/claude/papermap/assets/prep/tex.json"))
X0, Y0, X1, Y1 = tj["rect"]; PL = tj["places"]
md = json.load(open("/home/claude/papermap/assets/prep/map_c.json"))
tex = skia.Image.open("/home/claude/papermap/assets/prep/tex.png").withDefaultMipmaps()
P = lambda **k: skia.Paint(AntiAlias=True, **k)
C = lambda r, g, b, a=255: skia.Color(int(r), int(g), int(b), int(max(0, min(255, a))))
ease = lambda u: u * u * (3 - 2 * u)
lerp = lambda a, b, u: a + (b - a) * u
def upop(e):
    return 0.0 if e <= 0 else (e / 0.25 if e < 0.25 else 1 + 0.15 * math.exp(-(e - 0.25) * 7) * math.cos((e - 0.25) * 20))
def rpath(rings):
    p = skia.Path()
    for r in rings:
        if len(r) < 3: continue
        p.moveTo(r[0][0] * K, r[0][1] * K)
        for q in r[1:]: p.lineTo(q[0] * K, q[1] * K)
        p.close()
    return p
RU, FI = rpath(md["regions"]["Russia"]), rpath(md["regions"]["Finland"])
def flag_fi(c, r):
    c.drawRect(r, P(Color=C(255, 255, 255)))
    w, h = r.width(), r.height(); cx = r.left() + w * 0.36; cy = r.centerY()
    c.drawRect(skia.Rect.MakeLTRB(cx - w * 0.07, r.top(), cx + w * 0.07, r.bottom()), P(Color=C(0, 47, 108)))
    c.drawRect(skia.Rect.MakeLTRB(r.left(), cy - h * 0.1, r.right(), cy + h * 0.1), P(Color=C(0, 47, 108)))
mo, hel = PL["Moscow"], PL["Helsinki"]
def route(u):
    mx, my = (hel[0] + mo[0]) / 2 + 150, (hel[1] + mo[1]) / 2 - 300
    return ((1 - u) ** 2 * hel[0] + 2 * (1 - u) * u * mx + u * u * mo[0], (1 - u) ** 2 * hel[1] + 2 * (1 - u) * u * my + u * u * mo[1])
RL = sum(math.dist(route(i / 200), route((i + 1) / 200)) for i in range(200))
KEYS = [(0.0, 80, 620, 0.55, 14), (2.4, 200, 600, 0.58, 8), (3.2, 620, 1030, 0.70, 2), (5.2, 760, 1180, 0.80, -3),
        (6.0, 280, 520, 0.66, -10), (8.6, 250, 500, 0.74, -6), (10.0, 300, 560, 0.58, 4)]
def cam(t):
    for a, b in zip(KEYS, KEYS[1:]):
        if t <= b[0]:
            u = ease((t - a[0]) / (b[0] - a[0]))
            return tuple(lerp(a[i], b[i], u) for i in range(1, 5))
    return KEYS[-1][1:]
TD = [skia.Point(W * 0.2, -H * 0.02), skia.Point(W * 0.8, -H * 0.02), skia.Point(W * 1.12, H * 1.0), skia.Point(-W * 0.12, H * 1.0)]
HM = skia.Matrix(); HM.setPolyToPoly([skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)], TD)
_inv = skia.Matrix(); HM.invert(_inv); FY = _inv.mapXY(W / 2, H * 0.56).y()
def matrix(t):
    cx, cy, s, rot = cam(t)
    m = skia.Matrix(); m.setTranslate(W / 2, FY); m.preScale(s, s); m.preRotate(rot); m.preTranslate(-cx, -cy)
    return skia.Matrix.Concat(HM, m)
yy = np.arange(H, dtype=np.float32)[:, None]
dof = np.repeat(np.clip((np.abs(yy - H * 0.56) - H * 0.2) / (H * 0.3), 0, 1) * 0.8, W, 1)[..., None]
vx = (np.arange(W) - W / 2) / (W / 2); vy = (np.arange(H) - H / 2) / (H / 2)
vig = (1 - 0.25 * np.clip(np.sqrt(vx[None, :] ** 2 * 0.8 + vy[:, None] ** 2 * 0.6) - 0.35, 0, 1) ** 1.5)[..., None].astype(np.float32)

T_PIN = 4.5
def pin(c, x, y, s, t):
    e = t - T_PIN
    if e < -0.45: return
    drop = 0 if e >= 0 else (e / 0.45) ** 2 * H * 0.5
    sq = 1 + (0.22 * math.exp(-e * 7) * math.cos(e * 22) if e > 0 else 0)
    a = min(1, (e + 0.45) / 0.45)
    c.drawOval(skia.Rect.MakeXYWH(x - s * 0.45, y - s * 0.1, s * 0.9, s * 0.2), P(Color=C(40, 25, 10, 110 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s * 0.06)))
    c.save(); c.translate(x, y - drop); c.scale(1 / sq ** 0.5, sq)
    R = s * 0.5; cy0 = -s * 1.25
    body = skia.Path(); body.moveTo(0, 0)
    body.cubicTo(-R * 0.35, -R * 0.6, -R, -R * 1.2, -R, cy0)
    body.arcTo(skia.Rect.MakeLTRB(-R, cy0 - R, R, cy0 + R), 180, 180, False)
    body.cubicTo(R, -R * 1.2, R * 0.35, -R * 0.6, 0, 0); body.close()
    c.drawPath(body, P(Color=C(150, 30, 30)))
    c.save(); c.translate(-R * 0.08, -R * 0.06)
    c.drawPath(body, P(Shader=skia.GradientShader.MakeRadial(skia.Point(-R * 0.35, cy0 - R * 0.4), R * 1.6, [C(255, 120, 110), C(222, 58, 50), C(170, 34, 30)], [0, 0.55, 1])))
    c.restore()
    c.drawCircle(-R * 0.08, cy0 - R * 0.06, R * 0.42, P(Color=C(150, 30, 30)))
    c.drawCircle(-R * 0.08, cy0 - R * 0.06, R * 0.36, P(Color=C(235, 225, 205)))
    c.drawArc(skia.Rect.MakeXYWH(-R * 0.9, cy0 - R * 0.95, R * 1.2, R * 1.2), 200, 60, False, P(Color=C(255, 255, 255, 120), Style=skia.Paint.kStroke_Style, StrokeWidth=R * 0.1, StrokeCap=skia.Paint.kRound_Cap))
    c.restore()

def paper_soldier(c, x, y, s, side, facing=1, lean=0.0, pop=1.0, step=0.0):
    """Paper cut-out soldier that pops up off the map like the pin (scale-y bounce), thick white paper edge."""
    if pop <= 0.01: return
    U = {"ru": ((84, 104, 64), (62, 80, 46), (213, 43, 30)), "fi": ((70, 92, 120), (48, 64, 88), (0, 47, 108))}[side]
    body, helm, band = U
    c.save(); c.translate(x, y)
    c.drawOval(skia.Rect.MakeXYWH(-s * 0.55, -s * 0.09, s * 1.3, s * 0.22), P(Color=C(40, 25, 10, 80 * min(1, pop)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s * 0.06)))
    c.scale(1, pop); c.translate(0, -abs(math.sin(step)) * s * 0.08); c.rotate(lean + 6 * math.sin(step)); c.scale(facing, 1)
    torso = skia.Rect.MakeLTRB(-s * 0.28, -s * 1.45, s * 0.28, -s * 0.55)
    sh = skia.Path(); sh.addRRect(skia.RRect.MakeRectXY(torso, s * 0.1, s * 0.1))
    sh.addRect(skia.Rect.MakeLTRB(-s * 0.26, -s * 0.6, -s * 0.04, 0)); sh.addRect(skia.Rect.MakeLTRB(s * 0.04, -s * 0.6, s * 0.26, 0))
    sh.addCircle(0, -s * 1.72, s * 0.3); sh.addRect(skia.Rect.MakeLTRB(s * 0.1, -s * 1.35, s * 0.95, -s * 1.22))
    c.drawPath(sh, P(Color=C(0, 0, 0, 50), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s * 0.05)))
    c.drawPath(sh, P(Color=C(250, 244, 230), Style=skia.Paint.kStroke_Style, StrokeWidth=s * 0.16, StrokeJoin=skia.Paint.kRound_Join))
    c.drawRRect(skia.RRect.MakeRectXY(torso, s * 0.1, s * 0.1), P(Color=C(*body)))
    for lx in ((-s * 0.26, -s * 0.04), (s * 0.04, s * 0.26)):
        c.drawRect(skia.Rect.MakeLTRB(lx[0], -s * 0.6, lx[1], 0), P(Color=C(*helm)))
    c.drawRect(skia.Rect.MakeLTRB(s * 0.1, -s * 1.35, s * 0.95, -s * 1.22), P(Color=C(70, 52, 36)))
    c.drawCircle(0, -s * 1.72, s * 0.3, P(Color=C(240, 200, 160)))
    hp = skia.Path(); hp.addArc(skia.Rect.MakeXYWH(-s * 0.34, -s * 2.08, s * 0.68, s * 0.62), 180, 180); hp.close()
    c.drawPath(hp, P(Color=C(*helm)))
    c.drawRect(skia.Rect.MakeLTRB(-s * 0.28, -s * 1.1, s * 0.28, -s * 1.0), P(Color=C(*band)))
    c.drawCircle(s * 0.1, -s * 1.72, s * 0.045, P(Color=C(30, 30, 30)))
    c.drawRect(skia.Rect.MakeLTRB(-s * 0.35, -s * 0.03, s * 0.35, s * 0.05), P(Color=C(222, 214, 196)))
    c.restore()

rng = np.random.default_rng(4)
RU_SQ = [(rng.uniform(-170, 170), rng.uniform(-200, 200), rng.uniform(0, 6), i * 0.07) for i in range(10)]
FI_SQ = [(rng.uniform(-110, 110), rng.uniform(-170, 170), rng.uniform(0, 6), i * 0.08) for i in range(7)]
RU_A, RU_B, FI_AT = (720, 680), (400, 600), (-90, 420)
T_RU, T_FI, T_MARCH = 6.0, 6.5, 6.6
RU_FACE, FI_FACE = (1250, 30), (-250, -480)
def mood(t, side):
    if side == "fi":
        return ("neutral" if t < 2.0 else "smug" if t < 6.0 else "scared" if t < 8.8 else "shocked"), (0.5, 0.1)
    return ("neutral" if t < 2.0 else "smug" if t < 4.5 else "shocked" if t < 5.3 else "angry"), (-0.5, -0.1)

ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "/home/claude/papermap/out/silent10.mp4"], stdin=subprocess.PIPE)
surf = skia.Surface(W, H)
for i in range(int(DUR * FPS)):
    t = i / FPS; c = surf.getCanvas(); c.clear(C(150, 130, 95))
    M = matrix(t)
    c.save(); c.concat(M)
    c.drawImageRect(tex, skia.Rect.MakeLTRB(X0, Y0, X1, Y1), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), P())
    # flag-filled countries, multiplied into the paper so they look printed (fade in as the faces pop)
    for pth, t0, fl in ((FI, 0.4, "fi"), (RU, 0.8, "ru")):
        a = min(1, max(0, (t - t0) / 0.5))
        if a <= 0: continue
        c.save(); c.clipPath(pth, doAntiAlias=True); c.saveLayer(None, P(BlendMode=skia.BlendMode.kMultiply, Color=C(0, 0, 0, 255 * a * 0.8)))
        b = pth.getBounds()
        if fl == "ru":
            c.drawRect(b, P(Color=C(255, 255, 255))); flag_russia(c, skia.Rect.MakeLTRB(b.left(), -1300, b.right(), 1700))
            c.drawRect(skia.Rect.MakeLTRB(b.left(), 1700, b.right(), b.bottom()), P(Color=C(213, 43, 30)))
        else:
            flag_fi(c, skia.Rect.MakeLTRB(-650, -1100, 350, 650))
        c.restore(); c.restore()
        c.drawPath(pth, P(Color=C(250, 240, 220, 200 * a), Style=skia.Paint.kStroke_Style, StrokeWidth=7))
    # dotted route Helsinki -> Moscow
    prog = min(1, max(0, (t - 2.7) / 1.6)); n = int(RL / 46)
    for k in range(n):
        u = k / n
        if u > prog: break
        x, y = route(u); pop = min(1, (prog - u) * 18)
        c.drawCircle(x + 3, y + 4, 13 * pop, P(Color=C(60, 40, 20, 70))); c.drawCircle(x, y, 13 * pop, P(Color=C(255, 255, 250, 235)))
    e = t - T_PIN
    if e > 0:
        mx, my = mo
        r1 = 150 * ease(min(1, e / 0.35)) + 8 * math.sin(e * 3)
        c.drawCircle(mx, my, r1, P(Color=C(255, 255, 255, 245), Style=skia.Paint.kStroke_Style, StrokeWidth=28))
        c.drawCircle(mx, my, 55, P(Color=C(255, 255, 255, 170), Style=skia.Paint.kStroke_Style, StrokeWidth=6))
        for k in range(2):
            q = ((e * 0.55 + k * 0.5) % 1.0)
            c.drawCircle(mx, my, 160 + q * 330, P(Color=C(255, 255, 255, 120 * (1 - q)), Style=skia.Paint.kStroke_Style, StrokeWidth=40 * (1 - q * 0.5)))
    c.restore()
    arr = surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)
    rgb = arr[..., :3].astype(np.float32)
    rgb = (rgb * (1 - dof) + cv2.GaussianBlur(rgb, (0, 0), 5) * dof) * vig
    out = np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), np.full((H, W), 255, np.uint8)])
    c.clear(C(0, 0, 0)); c.drawImage(skia.Image.fromarray(out, colorType=skia.ColorType.kRGBA_8888_ColorType), 0, 0)
    def pj(x, y):
        p = M.mapXY(x, y); q = M.mapXY(x + 1, y); return p.x(), p.y(), math.hypot(q.x() - p.x(), q.y() - p.y())
    # everything that stands up, back to front
    stand = []
    for ox, oy, ph, dl in RU_SQ:
        u = ease(min(1, max(0, (t - T_MARCH - dl) / 2.0)))
        x, y = lerp(RU_A[0], RU_B[0], u) + ox, lerp(RU_A[1], RU_B[1], u) + oy
        stand.append(("s", x, y, "ru", -1, upop(t - T_RU - dl), (t * 9 + ph) if 0 < u < 1 else 0))
    for ox, oy, ph, dl in FI_SQ:
        stand.append(("s", FI_AT[0] + ox, FI_AT[1] + oy, "fi", 1, upop(t - T_FI - dl), 0))
    stand.append(("f", *FI_FACE, "fi", 0.6)); stand.append(("f", *RU_FACE, "ru", 1.0))
    stand.append(("p", *mo))
    def ykey(it): return pj(it[1], it[2])[1]
    for it in sorted(stand, key=ykey):
        sx, sy, sc = pj(it[1], it[2])
        if it[0] == "s":
            paper_soldier(c, sx, sy, 95 * sc, it[3], it[4], 0, max(0, min(1.15, it[5])), it[6])
        elif it[0] == "f":
            pv = max(0, min(1.15, upop(t - it[4])))
            if pv <= 0.01: continue
            w = min(W * 0.3, 560 * sc) * pv
            sx = min(max(sx, w * 0.6), W - w * 0.6)
            expr, look = mood(t, it[3])
            blink = 1.0 if (t * 0.37 + (0.5 if it[3] == "fi" else 0)) % 1 < 0.04 else 0.0
            c.drawOval(skia.Rect.MakeXYWH(sx - w * 0.45, sy + w * 0.3, w * 0.9, w * 0.12), P(Color=C(40, 25, 10, 70), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, w * 0.03)))
            draw_face(c, sx, sy, w, expr, t, blink, look=look)
        else:
            pin(c, sx, sy, min(300, 330 * sc), t)
    ff.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType).tobytes())
ff.stdin.close(); ff.wait(); print("done")
