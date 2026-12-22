"""5 s vintage paper-map clip: tilted 3D camera glide, dotted route Oslo -> Moscow, 3D red pin drop, white rings, DOF."""
import json, math, subprocess, numpy as np, cv2, skia
W, H, FPS, DUR = 1080, 1920, 30, 5.0
tj = json.load(open("/home/claude/papermap/assets/prep/tex.json"))
X0, Y0, X1, Y1 = tj["rect"]; PL = tj["places"]
tex = skia.Image.open("/home/claude/papermap/assets/prep/tex.png").withDefaultMipmaps()
P = lambda **k: skia.Paint(AntiAlias=True, **k)
C = lambda r, g, b, a=255: skia.Color(int(r), int(g), int(b), int(max(0, min(255, a))))
ease = lambda u: u * u * (3 - 2 * u)
def lerp(a, b, u): return a + (b - a) * u
mo, os_ = PL["Moscow"], PL["Oslo"]
# route: a gentle arc Oslo -> Moscow
def route(u):
    mx, my = (os_[0] + mo[0]) / 2, (os_[1] + mo[1]) / 2 - 420
    return ((1 - u) ** 2 * os_[0] + 2 * (1 - u) * u * mx + u * u * mo[0], (1 - u) ** 2 * os_[1] + 2 * (1 - u) * u * my + u * u * mo[1])
L = sum(math.dist(route(i / 200), route((i + 1) / 200)) for i in range(200))
def cam(t):
    u = ease(min(1, t / DUR))
    cx = lerp(mo[0] - 520, mo[0] - 30, u); cy = lerp(mo[1] - 300, mo[1], u)
    s = lerp(0.6, 0.92, u); rot = lerp(16, -3, u)
    return cx, cy, s, rot
TILT = [skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)]
TD = [skia.Point(W * 0.2, -H * 0.02), skia.Point(W * 0.8, -H * 0.02), skia.Point(W * 1.12, H * 1.0), skia.Point(-W * 0.12, H * 1.0)]
HM = skia.Matrix(); HM.setPolyToPoly(TILT, TD)
FOCUS_Y = 0.5
_inv = skia.Matrix(); HM.invert(_inv); FOCUS_Y = _inv.mapXY(W / 2, H * 0.56).y() / H
def matrix(t):
    cx, cy, s, rot = cam(t)
    m = skia.Matrix(); m.setTranslate(W / 2, H * FOCUS_Y); m.preScale(s, s); m.preRotate(rot); m.preTranslate(-cx, -cy)
    return skia.Matrix.Concat(HM, m)
yy = np.arange(H, dtype=np.float32)[:, None]
dof = np.clip((np.abs(yy - H * 0.56) - H * 0.18) / (H * 0.3), 0, 1) * 0.85
dof = np.repeat(dof, W, 1)[..., None]
vx = (np.arange(W) - W / 2) / (W / 2); vy = (np.arange(H) - H / 2) / (H / 2)
vig = (1 - 0.28 * np.clip(np.sqrt(vx[None, :] ** 2 * 0.8 + vy[:, None] ** 2 * 0.6) - 0.35, 0, 1) ** 1.5)[..., None].astype(np.float32)
T_PIN = 2.3
def pin(c, x, y, s, t):
    e = t - T_PIN
    if e < -0.45: return
    drop = 0 if e >= 0 else (e / 0.45) ** 2 * H * 0.5
    sq = 1 + (0.22 * math.exp(-e * 7) * math.cos(e * 22) if e > 0 else 0)
    # shadow on the map
    a = min(1, (e + 0.45) / 0.45)
    c.drawOval(skia.Rect.MakeXYWH(x - s * 0.45, y - s * 0.1, s * 0.9, s * 0.2), P(Color=C(40, 25, 10, 110 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s * 0.06)))
    c.save(); c.translate(x, y - drop); c.scale(1 / sq ** 0.5, sq)
    R = s * 0.5; cy0 = -s * 1.25
    body = skia.Path()
    body.moveTo(0, 0)
    body.cubicTo(-R * 0.35, -R * 0.6, -R, -R * 1.2, -R, cy0 + 0)
    body.arcTo(skia.Rect.MakeLTRB(-R, cy0 - R, R, cy0 + R), 180, 180, False)
    body.cubicTo(R, -R * 1.2, R * 0.35, -R * 0.6, 0, 0); body.close()
    c.drawPath(body, P(Color=C(150, 30, 30)))                                   # darker back layer = thickness
    c.save(); c.translate(-R * 0.08, -R * 0.06)
    sh = skia.GradientShader.MakeRadial(skia.Point(-R * 0.35, cy0 - R * 0.4), R * 1.6, [C(255, 120, 110), C(222, 58, 50), C(170, 34, 30)], [0, 0.55, 1])
    c.drawPath(body, P(Shader=sh)); c.restore()
    c.drawCircle(-R * 0.08, cy0 - R * 0.06, R * 0.42, P(Color=C(150, 30, 30)))
    c.drawCircle(-R * 0.08, cy0 - R * 0.06, R * 0.36, P(Color=C(235, 225, 205)))
    c.drawArc(skia.Rect.MakeXYWH(-R * 0.9, cy0 - R * 0.95, R * 1.2, R * 1.2), 200, 60, False, P(Color=C(255, 255, 255, 120), Style=skia.Paint.kStroke_Style, StrokeWidth=R * 0.1, StrokeCap=skia.Paint.kRound_Cap))
    c.restore()

ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "/home/claude/papermap/out/silent.mp4"], stdin=subprocess.PIPE)
surf = skia.Surface(W, H)
for i in range(int(DUR * FPS)):
    t = i / FPS; c = surf.getCanvas(); c.clear(C(150, 130, 95))
    M = matrix(t)
    c.save(); c.concat(M)
    c.drawImageRect(tex, skia.Rect.MakeLTRB(X0, Y0, X1, Y1), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), P())
    # dotted route (drawn on the map plane)
    prog = min(1, max(0, (t - 0.3) / 1.9)); n = int(L / 46)
    for k in range(n):
        u = k / n
        if u > prog: break
        x, y = route(u); pop = min(1, (prog - u) * 18)
        c.drawCircle(x + 3, y + 4, 13 * pop, P(Color=C(60, 40, 20, 70)))
        c.drawCircle(x, y, 13 * pop, P(Color=C(255, 255, 250, 235)))
    # rings at Moscow after the pin lands
    e = t - T_PIN
    if e > 0:
        mx, my = mo
        r1 = 150 * min(1, ease(min(1, e / 0.35))) + 8 * math.sin(e * 3)
        c.drawCircle(mx, my, r1, P(Color=C(255, 255, 255, 245), Style=skia.Paint.kStroke_Style, StrokeWidth=28))
        c.drawCircle(mx, my, 55, P(Color=C(255, 255, 255, 170), Style=skia.Paint.kStroke_Style, StrokeWidth=6))
        for k in range(2):
            q = ((e * 0.55 + k * 0.5) % 1.0)
            c.drawCircle(mx, my, 160 + q * 330, P(Color=C(255, 255, 255, 120 * (1 - q)), Style=skia.Paint.kStroke_Style, StrokeWidth=40 * (1 - q * 0.5)))
    c.restore()
    arr = surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)
    rgb = arr[..., :3].astype(np.float32)
    blur = cv2.GaussianBlur(rgb, (0, 0), 5)
    rgb = rgb * (1 - dof) + blur * dof
    rgb *= vig
    out = np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), np.full((H, W), 255, np.uint8)])
    img = skia.Image.fromarray(out, colorType=skia.ColorType.kRGBA_8888_ColorType)
    c.clear(C(0, 0, 0)); c.drawImage(img, 0, 0)
    px = M.mapXY(*mo); sc = math.hypot(*(lambda q: (q.x() - px.x(), q.y() - px.y()))(M.mapXY(mo[0] + 1, mo[1])))
    pin(c, px.x(), px.y(), min(330, 330 * sc / 1.0), t)
    ff.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType).tobytes())
ff.stdin.close(); ff.wait(); print("done")
