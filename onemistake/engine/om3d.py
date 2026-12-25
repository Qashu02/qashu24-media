"""One Mistake 3D pop-up BOOK engine (owner rule 2026-12-24): a real book lies on the paper map; it opens, streets are printed on the
pages, buildings / characters fold up out of the paper with true cast shadows, fold down again, the page turns, the next scene pops up.
Real perspective: every paper part is a plane in 3D (homography), so it folds and turns correctly.
World: x right, y away from the viewer, z up. Spine = x axis (y=0). Front page y -D..0, back page y 0..D, page = 1000 x 760 units."""
from omlib import *
import omlib as _o
_o.shadow = lambda *a, **k: None; _o.tab = lambda *a, **k: None
def _cut(c, parts, edge, cast=True):
    for pth, _ in parts: c.drawPath(pth, P(Color=C(*PAPER), Style=ST, StrokeWidth=edge, StrokeJoin=RJ))
    for pth, col in parts: c.drawPath(pth, P(Color=C(*col)))
_o.cut = _cut; cut = _cut
BW, BD, TH = 1000.0, 760.0, 30.0; v3 = lambda *a: np.array(a, np.float64)
class Cam:
    def __init__(s, tx, ty, tz, dist, yaw, pitch, fy=0.46, foc=1.6):
        a, p = math.radians(yaw), math.radians(pitch); s.pos = v3(tx, ty, tz) + dist * v3(math.sin(a) * math.cos(p), -math.cos(a) * math.cos(p), math.sin(p)); f = v3(tx, ty, tz) - s.pos; f /= np.linalg.norm(f)
        r = np.cross(f, v3(0, 0, 1)); r /= np.linalg.norm(r); u = np.cross(r, f); F = foc * W; M = np.stack([F * r + W / 2 * f, -F * u + H * fy * f, f]); s.M = M; s.t = -M @ s.pos; s.f = f
    def pt(s, p): q = s.M @ p + s.t; return (q[0] / q[2], q[1] / q[2], q[2]) if q[2] > 1 else (-9e3, -9e3, q[2])
    def plane(s, O, U, V):                                   # local (x, y) -> O + U x + V y
        a, b, o = s.M @ U, s.M @ V, s.M @ O + s.t; return skia.Matrix.MakeAll(a[0], b[0], o[0], a[1], b[1], o[1], a[2], b[2], o[2])
    def scale(s, p): return 1.6 * W / max(1.0, (s.M @ p + s.t)[2])
def camera(keys, t):
    for a, b in zip(keys, keys[1:]):
        if t < b[0]: u = (t - a[0]) / (b[0] - a[0]); u = u * u * u * (u * (6 * u - 15) + 10); u = 0.12 * ((t - a[0]) / (b[0] - a[0])) + 0.88 * u; return [lerp(x, y, u) for x, y in zip(a[1:], b[1:])]
    return list(keys[-1][1:])
class Frame3:
    """a page: origin on the spine, d = direction away from the spine, n = page normal"""
    def __init__(s, phi, front): s.ex = v3(1, 0, 0); a = math.radians(phi); s.o = v3(0, 0, 0); s.d = v3(0, -math.cos(a), math.sin(a)); s.n = v3(0, math.sin(a), math.cos(a)) * (1 if front else -1); s.back = not front
    def yv(s): return -s.d if not s.back else s.d            # "away from the viewer" on this page
LX, LY = 0.62, 0.34                                          # light from the left front: a point of height h throws its shadow to (+LX h, +LY h)
SIL = skia.ColorFilters.Blend(C(34, 20, 8), skia.BlendMode.kSrcIn)
def up_vec(fr, f, lean=1): a = f * math.pi / 2; return fr.yv() * (math.cos(a) * lean) + fr.n * math.sin(a)
def base(fr, x, y): return fr.ex * x + (fr.d * (-y if not fr.back else y))
def draw_on(c, cam, O, U, V, fn): c.save(); c.concat(cam.plane(O, U, V)); fn(c); c.restore()
class Cut:
    """flat cut-out standing on the page. fn(c) draws it around (0,0) = middle of the fold line, y up is negative. w, h = size (for the shadow layer)"""
    def __init__(s, x, y, w, h, fn, lean=1, f=1.0, yaw=0.0, thick=5, z=0.0, shadow=1.0, key=None): s.key, s.x, s.y, s.w, s.h, s.fn, s.lean, s.f, s.yaw, s.thick, s.z, s.sh = (y if key is None else key), x, y, w, h, fn, lean, f, yaw, thick, z, shadow
    def axes(s, fr): a = math.radians(s.yaw); return base(fr, s.x, s.y) + fr.n * s.z, fr.ex * math.cos(a) + fr.yv() * math.sin(a), up_vec(fr, min(1.1, s.f), s.lean)
    def shade(s, c, cam, fr):
        if s.f < 0.03 or s.sh <= 0: return
        O, U, V = s.axes(fr); vz = float(V @ fr.n); g = V - fr.n * vz + (fr.ex * LX + fr.yv() * LY) * vz; O = O - fr.n * s.z + (fr.ex * LX + fr.yv() * LY) * s.z
        c.save(); c.concat(cam.plane(O + fr.n * 0.3, U, -g)); c.saveLayer(R4(-s.w * 0.8, -s.h * 1.25, s.w * 0.8, s.h * 0.15), P(ColorFilter=SIL, Alphaf=0.42 * s.sh * min(1, s.f * 1.4), ImageFilter=skia.ImageFilters.Blur(4, 4))); s.fn(c); c.restore(); c.restore()
    def draw(s, c, cam, fr):
        if s.f < 0.02: return
        O, U, V = s.axes(fr)
        if s.thick and s.f > 0.2:                            # paper thickness on the shaded side
            c.save(); c.concat(cam.plane(O + fr.ex * s.thick * 0.8 + fr.yv() * s.thick, U, -V)); c.saveLayer(R4(-s.w * 0.8, -s.h * 1.25, s.w * 0.8, s.h * 0.15), P(ColorFilter=skia.ColorFilters.Blend(C(150, 130, 102), skia.BlendMode.kSrcIn))); s.fn(c); c.restore(); c.restore()
        draw_on(c, cam, O, U, -V, s.fn)
        if s.f < 0.98: k = 1 - s.f; draw_on(c, cam, O, U, -V, lambda c: None)
class Box:
    """paper house: front face fn(c,w,h) around the middle of the fold line; roof / side colours; dp = depth"""
    def __init__(s, x, y, w, h, dp, fn, roof=(200, 90, 70), side=(150, 120, 90), f=1.0, roof_fn=None): s.key, s.x, s.y, s.w, s.h, s.dp, s.fn, s.roof, s.side, s.f, s.rf = y, x, y, w, h, dp, fn, roof, side, f, roof_fn
    def quad(s, c, cam, O, U, V, a, b, col, fn=None):
        c.save(); c.concat(cam.plane(O, U, V)); r = R4(0, 0, a, b); c.drawRect(r, P(Color=C(*col))); 
        if fn: c.save(); c.clipRect(r); fn(c, a, b); c.restore()
        c.drawRect(r, P(Color=C(*PAPER), Style=ST, StrokeWidth=4, StrokeJoin=RJ)); c.restore()
    def shade(s, c, cam, fr):
        if s.f < 0.03: return
        V = up_vec(fr, min(1.08, s.f)); h = s.h; O = base(fr, s.x, s.y); vz = float(V @ fr.n) * h; k = V * h - fr.n * vz + (fr.ex * LX + fr.yv() * LY) * vz; e = fr.ex * s.w / 2; b = fr.yv() * s.dp
        pts = [O - e, O + e, O + e + b, O - e + b]; q = pts + [p + k for p in pts]; M = cam.plane(fr.n * 0.3, fr.ex, fr.yv()); loc = [(float(p @ fr.ex), float(p @ fr.yv())) for p in q]
        hull = cv2.convexHull(np.array(loc, np.float32))[:, 0]; c.save(); c.concat(M); c.drawPath(poly([tuple(map(float, p)) for p in hull]), P(Color=C(34, 20, 8, 105 * min(1, s.f * 1.4)), MaskFilter=blurp(4))); c.restore()
    def draw(s, c, cam, fr):
        if s.f < 0.02: return
        V = up_vec(fr, min(1.08, s.f)); O = base(fr, s.x, s.y); e = fr.ex * s.w / 2; b = fr.yv(); T_ = O + V * s.h; left = float((cam.pos - (O - e)) @ fr.ex) < 0; right = float((cam.pos - (O + e)) @ fr.ex) > 0
        if left: s.quad(c, cam, T_ - e, b, -V, s.dp, s.h, s.side)
        if right: s.quad(c, cam, T_ + e, b, -V, s.dp, s.h, [v * .85 for v in s.side])
        s.quad(c, cam, T_ - e, fr.ex, b, s.w, s.dp, s.roof, s.rf); c.save(); c.concat(cam.plane(O, fr.ex, -V)); s.fn(c, s.w, s.h); c.drawRect(R4(-s.w / 2, -s.h, s.w / 2, 0), P(Color=C(*PAPER), Style=ST, StrokeWidth=5, StrokeJoin=RJ)); c.restore()
_PT, _PS, _PL, _PD = set(), {}, [False], []
def pop(t, t0, *a, **k):
    """owner 2026-12-25: things that come out within a moment of each other come out TOGETHER (one bubble sound). popscan() finds the groups"""
    r = round(t0, 3)
    if _PL[0]:
        if 0 <= t - t0 < .25: _PT.add(r)
        t1 = a[0] if a else k.get("t1", 1e9)
        if t1 < 1e8 and t0 < t1 - .4 and -.12 < t1 - t < .06: _PD.append(round(t1, 2))
        return _pop(t, t0, *a, **k)
    return _pop(t, _PS.get(r, t0), *a, **k)
def popscan(S, span=.75, gap=.3):
    """group all pop-up times; every group gets one common moment (its last one) -> audio/poptimes.json for the single bubble sound"""
    _PL[0] = True; _PT.clear(); _PD.clear(); t = -.3
    while t < DUR:
        for st in S["STOPS"]: [st["items"](t, sd) for sd in ("back", "front")]
        if "mapitems" in S: S["mapitems"](t)
        t += .05
    _PL[0] = False; g = []; _PT.update(round(v[1], 3) for v in S.get("FACES", {}).values() if v[1] > .3)
    for v in sorted(_PT):
        if g and v - g[-1][0] <= span and (v - g[-1][-1] <= gap or v - g[-1][0] <= .45): g[-1].append(v)
        else: g.append([v])
    _PS.clear(); [_PS.__setitem__(v, q[-1]) for q in g for v in q]; json.dump([q[-1] for q in g], open(f"{PRJ}/audio/poptimes.json", "w"))
    dn = []
    for v in sorted(set(_PD)):
        if not dn or v - dn[-1] > .9: dn.append(v)
    json.dump(dn, open(f"{PRJ}/audio/falltimes.json", "w"))
    for k, v in S.get("FACES", {}).items(): S["FACES"][k] = (v[0], _PS.get(round(v[1], 3), v[1]), *v[2:])
def _pop(t, t0, t1=1e9, d=0.42, dn=0.26):
    """0 flat -> 1 standing (springy) at t0, folds down again just before t1"""
    e = (t - t0) / d
    if e <= 0: return 0.0
    u = 1 - math.exp(-5.2 * e) * math.cos(6.4 * e); return u * (1 - ease((t - t1 + dn) / dn))
def page(c, cam, fr, art, dark=0.0):
    """printed page; art(c) draws in page coordinates x -500..500, y 0 (spine) .. +-760 with y up = away from the viewer -> canvas y = -y"""
    c.save(); c.concat(cam.plane(fr.o, fr.ex, -fr.yv())); r = R4(-BW / 2, 0, BW / 2, BD) if not fr.back else R4(-BW / 2, -BD, BW / 2, 0); c.save(); c.clipRect(r); art(c); 
    g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 70 if not fr.back else -70)], [C(60, 40, 20, 90), C(60, 40, 20, 0)]); c.drawRect(r, P(Shader=g))
    if dark > 0: c.drawRect(r, P(Color=C(30, 18, 8, 255 * dark)))
    c.restore(); c.drawRect(r, P(Color=C(214, 200, 172), Style=ST, StrokeWidth=5)); c.restore()
def slab(c, cam, y0, y1, z0, z1, cover=(120, 44, 34)):
    """edges of the paper block + the cover board under it"""
    def q(O, U, V, a, b, col, lines=0):
        c.save(); c.concat(cam.plane(O, U, V)); c.drawRect(R4(0, 0, a, b), P(Color=C(*col)))
        for i in range(lines): c.drawLine(0, b * (i + .5) / lines, a, b * (i + .5) / lines, P(Color=C(150, 134, 106, 150), Style=ST, StrokeWidth=1.2))
        c.restore()
    ex, ey, ez = v3(1, 0, 0), v3(0, 1, 0), v3(0, 0, 1); B = BW / 2 + 16
    c.save(); c.concat(cam.plane(v3(-B, y1 + (16 if y1 > 0 else 0), z0), ex, -ey)); c.drawRect(R4(0, 0, 2 * B, y1 - y0 + 16), P(Color=C(*cover))); c.restore(); q(v3(-B, y0 - (16 if y0 < 0 else 0), z0), ex, -ez, 2 * B, 7, [v * .7 for v in cover])
    if y0 < 0: q(v3(-BW / 2, y0, z1), ex, -ez, BW, z1 - z0, (238, 228, 204), 7)
    if cam.pos[0] > BW / 2: q(v3(BW / 2, y0, z1), ey, -ez, y1 - y0, z1 - z0, (214, 202, 174), 7)
    if cam.pos[0] < -BW / 2: q(v3(-BW / 2, y0, z1), ey, -ez, y1 - y0, z1 - z0, (226, 214, 188), 7)
def front_of(M, x0, y0, x1, y1, near=260.0):
    """rectangle on a plane, cut off where it runs behind the camera"""
    w = lambda p: M.get(6) * p[0] + M.get(7) * p[1] + M.get(8) - near; q = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; o = []
    for a, b in zip(q, q[1:] + q[:1]):
        wa, wb = w(a), w(b)
        if wa > 0: o.append(a)
        if (wa > 0) != (wb > 0): u = wa / (wa - wb); o.append((lerp(a[0], b[0], u), lerp(a[1], b[1], u)))
    return poly(o) if len(o) > 2 else skia.Path()
def run3(S):
    """S: CAM keys (t, tx, ty, tz, dist, yaw, pitch); SPREADS [(back_art, front_art, items(t, 'back'|'front'))]; TURNS [t of opening, turns.., closing]; ANCH map place; cover(c)"""
    surf = skia.Surface(W, H); ax, ay = S["ANCH"]; json.dump([k[0] for k in S["CAM"]], open(f"{PRJ}/audio/camkeys.json", "w")); TR = S["TURNS"]; TD = S.get("TD", 0.75); n = len(S["SPREADS"]); closing = len(TR) > n
    rg = np.random.default_rng(3); wd = np.full((512, 512, 3), (92, 62, 42), np.float32); wd += cv2.GaussianBlur(rg.standard_normal((512, 512)).astype(np.float32), (0, 0), 1.2)[..., None] * 9 + cv2.resize(cv2.GaussianBlur(rg.standard_normal((512, 6)).astype(np.float32), (0, 0), 1), (512, 512))[..., None] * 12
    wood = skia.Image.fromarray(np.dstack([np.clip(wd, 0, 255).astype(np.uint8), np.full((512, 512), 255, np.uint8)]), colorType=skia.ColorType.kRGBA_8888_ColorType)
    wsh = wood.makeShader(skia.TileMode.kMirror, skia.TileMode.kMirror, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Matrix.Scale(3, 3)) if True else None
    bs = skia.Surface(X1 - X0, Y1 - Y0); bc = bs.getCanvas(); bc.translate(-X0, -Y0); bc.drawImage(tex, X0, Y0)      # flags are printed into the map once (no paths behind the camera)
    for key, fl, a0, a1, *bx in S["FLAGS"]: fill_flag(bc, key, fl, 1.0, bx[0] if bx else None)
    tsh = bs.makeImageSnapshot().withDefaultMipmaps().makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Matrix.Translate(X0, Y0))
    def leafphase(i, t): return clamp((t - TR[i]) / TD)      # 0 not yet, 1 done
    def frame(t):
        c = surf.getCanvas(); c.clear(C(60, 40, 28)); k = camera(S["CAM"], t); sh = [(math.sin((t - a) * 70) * b * (1 - (t - a) / .5)) for a, b in S.get("SHAKES", []) if 0 <= t - a < .5]; k[2] += sum(sh); k[0] += sum(sh) * .6; cam = Cam(*k); lift = S["drop"](t); zb = lift
        M = cam.plane(v3(-ax, ay, -TH), v3(1, 0, 0), v3(0, -1, 0)); c.save(); c.concat(M); vis = lambda a_, b_, c_, d__: front_of(M, a_, b_, c_, d__)
        c.drawPath(vis(X0 - 6000, Y0 - 5000, X1 + 6000, Y1 + 6000), P(Shader=wsh)); c.drawPath(vis(X0 + 30, Y0 + 40, X1 + 40, Y1 + 50), P(Color=C(20, 10, 4, 120)))
        c.drawPath(vis(X0, Y0, X1, Y1), P(Shader=tsh)); c.drawPath(vis(X0, Y0, X1, Y1), P(Color=C(240, 226, 196), Style=ST, StrokeWidth=10)); c.clipPath(vis(X0, Y0, X1, Y1))
        S["map_items"](c, t); c.restore(); pj = lambda x, y: (lambda q, s_: (q[0], q[1], s_ / Z))(cam.pt(v3(x - ax, ay - y, -TH)), cam.scale(v3(x - ax, ay - y, -TH)))
        for key, (anc, t0, t1, keys) in S["FACES"].items(): face(c, *PL[anc], t0, keys, t, pj, t1, 0.16, 0.3)
        # which spread / leaf
        i = -1; ph = None
        for j in range(len(TR)):
            if t >= TR[j]: i = j
        if i >= 0 and leafphase(i, t) < 1: e = leafphase(i, t); ph = 180 * (e * e * (3 - 2 * e)) if i < n else 180 * (1 - e * e * (1.6 - .6 * e))
        opened = i >= 0; closed = closing and i == n and ph is None; ncur = min(i, n - 1)
        O_ = v3(0, 0, zb); c.save(); sback = 1.0 if (opened and not closed and not (i == 0 and ph is not None and ph < 170) and not (i == n)) else 0.0
        c.save(); c.concat(cam.plane(v3(0, 0, -TH + .5), v3(1, 0, 0), v3(0, -1, 0))); d_ = 26 + lift * .5; c.drawRect(R4(-BW / 2 - 10 + d_ * .6, (-BD if sback else 0) - d_ * .4, BW / 2 + 26 + d_ * .9, BD + 22), P(Color=C(26, 14, 6, 150), MaskFilter=blurp(16 + lift * .12))); c.restore()
        cam.t = cam.t + cam.M @ O_                              # the book may hang above the map (drop)
        if sback: slab(c, cam, 0, BD, -TH, 0)
        slab(c, cam, -BD, 0, -TH, 0)
        F0, B0 = Frame3(0, True), Frame3(180, False)
        def items(j, side):
            its = S["SPREADS"][j][2](t, side) if 0 <= j < n else []; return sorted([q for q in its if q.f > 0.02], key=lambda q: -q.key)
        def lay(fr, art, its, dark=0.0):
            page(c, cam, fr, art, dark)
            for q in its: q.shade(c, cam, fr)
            for q in its: q.draw(c, cam, fr)
        def facing(fr): return float(fr.n @ (cam.pos - (O_ + fr.d * BD / 2))) > 0
        cover = S["cover"]
        if not opened: lay(F0, cover, [])
        elif closed: lay(F0, cover, [])
        elif ph is None: lay(B0, S["SPREADS"][ncur][0], items(ncur, "back")); lay(F0, S["SPREADS"][ncur][1], items(ncur, "front"))
        else:
            sd = 0.30 * math.sin(math.radians(ph)); old, new = (i - 1, i) if i < n else (n, n - 1)
            Lf, Lb = Frame3(ph, True), Frame3(ph, False); fa = cover if old < 0 or i == n else S["SPREADS"][old][1]; ba = S["SPREADS"][new][0]
            if i > 0 and i < n: lay(B0, S["SPREADS"][old][0], items(old, "back"), sd if ph > 60 else 0)
            fnew = S["SPREADS"][new][1]
            def leaf():
                if facing(Lf): lay(Lf, fa, items(old, "front") if 0 <= old < n and i < n else [], .22 * math.sin(math.radians(ph)))
                else: lay(Lb, ba, items(new, "back"), .3 * math.sin(math.radians(ph)))
            if ph < 90: lay(F0, fnew, items(new, "front"), sd); leaf()
            else: leaf(); lay(F0, fnew, items(new, "front"), sd)
        c.restore()
        if "over" in S: S["over"](c, t, cam)
        rgb = surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., :3].astype(np.float32); c.clear(C(0, 0, 0))
        sm = cv2.resize(cv2.GaussianBlur(cv2.resize(rgb, (W // 2, H // 2), interpolation=cv2.INTER_AREA), (0, 0), 1.8 * Z), (W, H), interpolation=cv2.INTER_LINEAR); rgb = (rgb * (1 - DOF * .8) + sm * DOF * .8) * VIG
        c.drawImage(skia.Image.fromarray(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), np.full((H, W), 255, np.uint8)]), colorType=skia.ColorType.kRGBA_8888_ColorType), 0, 0)
        if not A.nohud:
            for text, a, b, fy, size, fg, bar in S["HUD"]:
                if a <= t < b: title(c, text, fy, size, fg, bar, t - a, min(1, (t - a) * 8, (b - t) * 8))
            if "hud" in S: S["hud"](c, t)
            for text, a, b, fy, size, rgb_, rot in S["STAMPS"]:
                if a <= t < b: stampt(c, text, fy, size, rgb_, t - a, rot)
            if A.subs: subword(c, t)
        if t > DUR - 0.12: c.drawRect(RW(0, 0, W, H), P(Color=C(0, 0, 0, 255 * clamp((t - DUR + 0.12) / 0.12))))
        return surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)
    if A.stills:
        os.makedirs(A.out, exist_ok=True)
        for v in A.stills.split(","): t = float(v); cv2.imwrite(f"{A.out}/s{t:06.2f}.png", cv2.cvtColor(frame(t), cv2.COLOR_RGBA2BGR))
        return
    t1 = A.t1 if A.t1 is not None else DUR; ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", A.out], stdin=subprocess.PIPE)
    for i in range(int(round(A.t0 * FPS)), int(math.ceil(t1 * FPS - 1e-6))): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("wrote", A.out)
# ================ the map itself opens (owner rule 2026-12-24, second round: no separate book)
WX, WY = 500.0, 760.0                                        # half size of the opening in the map
def door_phi(t, t0, t1, d=0.5, dc=0.42):
    """0 = closed (plain map) .. 180 = both halves folded back flat on the map"""
    if t < t0 or t > t1 + dc: return 0.0
    if t > t1: u = (t - t1) / dc; return 180 * (1 - u * u * (2.2 - 1.2 * u))
    u = (t - t0) / d
    return 180 * ease(u) if u < 1 else 180 - 13 * abs(math.sin((u - 1) * 7)) * math.exp(-(u - 1) * 4.5)
def runmap(S):
    """S: STOPS [dict(at=(map x, map y), open, close, art(c), items(t, side))]; CAM keys (t, stop index or None, x, y, z, dist, yaw, pitch) relative to that stop; ROUTES(c, t) on the map"""
    surf = skia.Surface(W, H); ST_ = S["STOPS"]; json.dump([k[0] for k in S["CAM"]], open(f"{PRJ}/audio/camkeys.json", "w"))
    keys = [(k[0], (ST_[k[1]]["at"][0] if k[1] is not None else 0) + k[2], (-ST_[k[1]]["at"][1] if k[1] is not None else 0) + k[3], *k[4:]) for k in S["CAM"]]
    rg = np.random.default_rng(3); wd = np.full((512, 512, 3), (92, 62, 42), np.float32); wd += cv2.GaussianBlur(rg.standard_normal((512, 512)).astype(np.float32), (0, 0), 1.2)[..., None] * 9 + cv2.resize(cv2.GaussianBlur(rg.standard_normal((512, 6)).astype(np.float32), (0, 0), 1), (512, 512))[..., None] * 12
    SO = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); wsh = skia.Image.fromarray(np.dstack([np.clip(wd, 0, 255).astype(np.uint8), np.full((512, 512), 255, np.uint8)]), colorType=skia.ColorType.kRGBA_8888_ColorType).makeShader(skia.TileMode.kMirror, skia.TileMode.kMirror, SO, skia.Matrix.Scale(3, 3))
    bs = skia.Surface(X1 - X0, Y1 - Y0); bc = bs.getCanvas(); bc.translate(-X0, -Y0); bc.drawImage(tex, X0, Y0)
    for key, fl, a0, a1, *bx in S["FLAGS"]: fill_flag(bc, key, fl, 1.0, bx[0] if bx else None)
    for x in np.arange(X0 + 520, X1, 700): bc.drawRect(R4(x - 3, Y0, x + 3, Y1), P(Color=C(90, 60, 30, 46))); bc.drawRect(R4(x + 3, Y0, x + 14, Y1), P(Color=C(255, 248, 226, 60)))        # folds of a real folded map
    for y in np.arange(Y0 + 480, Y1, 760): bc.drawRect(R4(X0, y - 3, X1, y + 3), P(Color=C(90, 60, 30, 46))); bc.drawRect(R4(X0, y + 3, X1, y + 14), P(Color=C(255, 248, 226, 60)))
    mimg = bs.makeImageSnapshot().withDefaultMipmaps(); msh = lambda dx, dy: mimg.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, SO, skia.Matrix.Translate(X0 - dx, Y0 - dy)); tsh = msh(0, 0)
    F0, B0 = Frame3(0, True), Frame3(180, False); ey = v3(0, -1, 0); ez = v3(0, 0, 1)
    def door(c, cam, sd, ph, stp):
        a = math.radians(ph); d = v3(-sd * math.cos(a), 0, math.sin(a)); n = v3(sd * math.sin(a), 0, math.cos(a)); O = v3(sd * WX, 0, 0.6 if ph < 90 else 2.0); ax, ay = stp["at"]; outer = float(n @ (cam.pos_l - O - d * WX / 2)) > 0; sh = .34 * abs(math.sin(a))
        c.save(); c.concat(cam.plane(O, d, ey) if outer else cam.plane(O, -d, ey))
        if outer:                                            # printed side: the map
            c.save(); 
            if sd > 0: c.scale(-1, 1)
            r = R4(0, -WY, WX, WY) if sd < 0 else R4(-WX, -WY, 0, WY); c.drawRect(r, P(Shader=msh(ax + sd * WX, ay))); c.drawRect(r, P(Color=C(20, 12, 4, 255 * sh))); c.restore()
        else:                                                # inside: the scene goes on
            c.save()
            if sd > 0: c.scale(1, 1)
            r = R4(-WX, -WY, 0, WY); c.save()
            if sd > 0: c.scale(-1, 1)
            c.translate(-sd * WX if sd > 0 else WX, 0); c.clipRect(R4(-2 * WX, -WY, -WX, WY) if sd < 0 else R4(WX, -WY, 2 * WX, WY)); stp["art"](c); c.restore(); c.drawRect(r, P(Color=C(20, 12, 4, 255 * sh)))
            g = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(-60, 0)], [C(60, 40, 20, 100), C(60, 40, 20, 0)]); c.drawRect(r, P(Shader=g)); c.restore()
        r = R4(0, -WY, WX, WY) if outer else R4(-WX, -WY, 0, WY); c.drawRect(r, P(Color=C(*PAPER), Style=ST, StrokeWidth=7)); c.restore()
    def door_shadow(c, cam, sd, ph):
        a = math.radians(ph); h = math.sin(a) * WX; tip = sd * WX - sd * math.cos(a) * WX; q = [(sd * WX, -WY), (tip + LX * h, -WY - LY * h), (tip + LX * h, WY - LY * h), (sd * WX, WY)]
        if ph > 120: q = [(sd * WX, -WY + 4), (tip + LX * h + 12, -WY - LY * h + 6), (tip + LX * h + 12, WY - LY * h + 14), (sd * WX, WY + 14)]
        c.save(); c.concat(cam.plane(v3(0, 0, .3), v3(1, 0, 0), ey)); c.drawPath(poly(q), P(Color=C(26, 14, 6, 120), MaskFilter=blurp(8))); c.restore()
    def frame(t):
        c = surf.getCanvas(); c.clear(C(60, 40, 28)); k = camera(keys, t); sh = sum(math.sin((t - a) * 70) * b * (1 - (t - a) / .4) for a, b in S.get("SHAKES", []) if 0 <= t - a < .4); k[0] += sh; k[2] += sh; cam = Cam(*k)
        M = cam.plane(v3(0, 0, 0), v3(1, 0, 0), ey); c.save(); c.concat(M); vis = lambda *q: front_of(M, *q); c.drawPath(vis(X0 - 5000, Y0 - 5000, X1 + 5000, Y1 + 5000), P(Shader=wsh)); c.drawPath(vis(X0 + 26, Y0 + 30, X1 + 34, Y1 + 40), P(Color=C(20, 10, 4, 130))); c.drawPath(vis(X0, Y0, X1, Y1), P(Shader=tsh)); c.drawPath(vis(X0, Y0, X1, Y1), P(Color=C(240, 226, 196), Style=ST, StrokeWidth=12)); c.clipPath(vis(X0, Y0, X1, Y1)); S["ROUTES"](c, t); c.restore()
        T0 = cam.t.copy()
        for stp in ST_:
            ph = door_phi(t, stp["open"], stp["close"]); off = v3(stp["at"][0], -stp["at"][1], 0); cam.t = T0 + cam.M @ off; cam.pos_l = cam.pos - off
            if ph <= 0.5: continue
            pos = cam.pos; cam.pos = cam.pos_l
            c.save(); c.concat(cam.plane(v3(0, 0, 0), v3(1, 0, 0), ey)); r = R4(-WX, -WY, WX, WY); c.save(); c.clipRect(r); stp["art"](c)
            for p0, p1 in (((-WX, 0), (-WX + 46, 0)), ((0, -WY), (0, -WY + 60))): c.drawRect(r, P(Shader=skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], [C(40, 24, 10, 130), C(40, 24, 10, 0)])))
            if ph < 90: c.drawRect(r, P(Color=C(24, 14, 6, 120 * math.cos(math.radians(ph)))))
            c.restore(); c.restore()
            if ph >= 90:
                for sd in (-1, 1): door_shadow(c, cam, sd, ph)
                for sd in (-1, 1): door(c, cam, sd, ph, stp)
            its = [(fr, q) for fr, side in ((B0, "back"), (F0, "front")) for q in stp["items"](t, side) if q.f > .02]; its.sort(key=lambda z: -z[1].key)
            for fr, q in its: q.shade(c, cam, fr)
            for fr, q in its: q.draw(c, cam, fr)
            if ph < 90:
                for sd in (-1, 1): door_shadow(c, cam, sd, ph)
                for sd in (-1, 1): door(c, cam, sd, ph, stp)
            cam.pos = pos
        cam.t = T0
        if "over" in S: S["over"](c, t, cam)
        rgb = surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., :3].astype(np.float32); c.clear(C(0, 0, 0))
        sm = cv2.resize(cv2.GaussianBlur(cv2.resize(rgb, (W // 2, H // 2), interpolation=cv2.INTER_AREA), (0, 0), 1.8 * Z), (W, H), interpolation=cv2.INTER_LINEAR); rgb = (rgb * (1 - DOF * .8) + sm * DOF * .8) * VIG
        c.drawImage(skia.Image.fromarray(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), np.full((H, W), 255, np.uint8)]), colorType=skia.ColorType.kRGBA_8888_ColorType), 0, 0)
        if not A.nohud:
            for text, a, b, fy, size, fg, bar in S["HUD"]:
                if a <= t < b: title(c, text, fy, size, fg, bar, t - a, min(1, (t - a) * 8, (b - t) * 8))
            if "hud" in S: S["hud"](c, t)
            for text, a, b, fy, size, rgb_, rot in S["STAMPS"]:
                if a <= t < b: stampt(c, text, fy, size, rgb_, t - a, rot)
            if A.subs: subword(c, t)
        if t > DUR - 0.12: c.drawRect(RW(0, 0, W, H), P(Color=C(0, 0, 0, 255 * clamp((t - DUR + 0.12) / 0.12))))
        return surf.makeImageSnapshot().toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)
    if A.stills:
        os.makedirs(A.out, exist_ok=True)
        for v in A.stills.split(","): t = float(v); cv2.imwrite(f"{A.out}/s{t:06.2f}.png", cv2.cvtColor(frame(t), cv2.COLOR_RGBA2BGR))
        return
    t1 = A.t1 if A.t1 is not None else DUR; ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", A.out], stdin=subprocess.PIPE)
    for i in range(int(round(A.t0 * FPS)), int(math.ceil(t1 * FPS - 1e-6))): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("wrote", A.out)
# ================ diving INTO the map (owner rule 2026-12-24, third round): nothing opens; the camera flies down into the paper map, the
# print gets finer (streets, blocks, coast), and people / houses fold up out of the ground; then up again and down at the next place
QZ = 16.0                                                    # 1 map unit = 16 street units
def zoomcam(keys, t):
    """keys (t, map x, map y, dist in map units, yaw, pitch, z in street units); distance runs logarithmically and the target follows it, so a dive goes straight to its goal"""
    for a, b in zip(keys, keys[1:]):
        if t < b[0]:
            u = (t - a[0]) / (b[0] - a[0]); e = u * u * u * (u * (6 * u - 15) + 10); e = .1 * u + .9 * e; d = math.exp(lerp(math.log(a[3]), math.log(b[3]), e)); w = e
            if max(a[3], b[3]) / min(a[3], b[3]) > 1.6: w = (d - a[3]) / (b[3] - a[3])
            sp = abs(math.log(b[3] / a[3])) * (30 * u * u * (1 - u) ** 2) / (b[0] - a[0]); return [lerp(a[1], b[1], w), lerp(a[2], b[2], w), d, lerp(a[4], b[4], e), lerp(a[5], b[5], e), lerp(a[6], b[6], e)], sp * (1 if b[3] < a[3] else -1)
    return list(keys[-1][1:]), 0.0
def longer(hud, mn=.95):
    """no title shorter than mn seconds: time is taken from a neighbour that touches it and has some to spare"""
    h = sorted([list(q) for q in hud], key=lambda q: q[1])
    for i, q in enumerate(h):
        need = mn - (q[2] - q[1])
        for j in (i - 1, i + 1):
            if need <= 0 or not 0 <= j < len(h): continue
            n_ = h[j]
            if j < i and abs(n_[2] - q[1]) < .13: x = min(need, max(0, n_[2] - n_[1] - 1.0)); n_[2] -= x; q[1] -= x; need -= x
            if j > i and abs(q[2] - n_[1]) < .13: x = min(need, max(0, n_[2] - n_[1] - 1.0)); n_[1] += x; q[2] += x; need -= x
        if need > .16: print("SHORT TITLE", q[0], round(q[2] - q[1], 2), file=sys.stderr)
    return [tuple(q) for q in h]
def runzoom(S):
    """S: STOPS [dict(at, land(first t), leave(last t), ground(c), items(t, side), haze=(r,g,b))], CAMZ keys, ROUTES(c, t, a)"""
    S["HUD"] = longer(S["HUD"]); popscan(S); surf = skia.Surface(W, H); ST_ = S["STOPS"]; json.dump([k[0] for k in S["CAMZ"]], open(f"{PRJ}/audio/camkeys.json", "w")); SO = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear); CU = skia.SamplingOptions(skia.CubicResampler.Mitchell())
    rg = np.random.default_rng(3); RT = skia.ColorType.kRGBA_8888_ColorType
    def tile(n, f): a = f(n); return skia.Image.fromarray(np.dstack([np.clip(a, 0, 255).astype(np.uint8), np.full((n, n), 255, np.uint8)]), colorType=RT).withDefaultMipmaps()
    def wood(n): w = np.full((n, n, 3), (92, 62, 42), np.float32); return w + cv2.GaussianBlur(rg.standard_normal((n, n)).astype(np.float32), (0, 0), 1.2)[..., None] * 9 + cv2.resize(cv2.GaussianBlur(rg.standard_normal((n, 6)).astype(np.float32), (0, 0), 1), (n, n))[..., None] * 12
    def grain(n):
        def wrap(sig): z = rg.standard_normal((n, n)).astype(np.float32); z = cv2.GaussianBlur(np.tile(z, (3, 3)), (0, 0), sig)[n:2 * n, n:2 * n]; return z / z.std()
        z = 240 + wrap(1.0) * 5 + wrap(26) * 5; z -= (cv2.GaussianBlur((rg.random((n, n)) > .9992).astype(np.float32), (0, 0), 1.2) * 260); return np.repeat(z[..., None], 3, 2) * np.array([1, .985, .95], np.float32)
    wsh = tile(512, wood).makeShader(skia.TileMode.kMirror, skia.TileMode.kMirror, SO, skia.Matrix.Scale(3, 3)); gsh = tile(1024, grain).makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, SO, skia.Matrix.Scale(1.4, 1.4))
    bs = skia.Surface(X1 - X0, Y1 - Y0); bc = bs.getCanvas(); bc.translate(-X0, -Y0); bc.drawImage(tex, X0, Y0)
    for key, fl, a0, a1, *bx in S["FLAGS"]: fill_flag(bc, key, fl, 1.0, bx[0] if bx else None)
    if "PRINT" in S: S["PRINT"](bc)                        # extra flags printed on the map (clipped paths break in strong perspective)
    mimg = bs.makeImageSnapshot().withDefaultMipmaps(); tsh = mimg.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, SO, skia.Matrix.Translate(X0, Y0)); F0, B0 = Frame3(0, True), Frame3(180, False); ey = v3(0, -1, 0); ex = v3(1, 0, 0); RR = S.get("R", 5200)
    LV = []                                                  # street-level print baked to two images per stop (far: coarse + feathered into the map, near: sharp)
    for stp in ST_:
        lv = []
        for R_, px, f0, ox_, oy_ in [(RR, .4, .60, 0, 0)] + [(1700.0, 1.25, .80, *q) for q in stp.get("detail", [(0, 0)])]:      # sharp print around every detail centre
            n = int(2 * R_ * px); sf_ = skia.Surface(n, n); rc = sf_.getCanvas(); rc.scale(px, px); rc.translate(R_ - ox_, R_ - oy_); stp["ground"](rc); rc.translate(ox_, oy_); rc.drawRect(R4(-R_, -R_, R_, R_), P(Shader=gsh, BlendMode=skia.BlendMode.kMultiply))
            rc.drawRect(R4(-R_, -R_, R_, R_), P(BlendMode=skia.BlendMode.kDstIn, Shader=skia.GradientShader.MakeRadial(skia.Point(0, 0), R_, [C(0, 0, 0, 255), C(0, 0, 0, 255), C(0, 0, 0, 0)], [0, f0, 1])))
            m = skia.Matrix.Scale(1 / px, 1 / px); m.postTranslate(ox_ - R_, oy_ - R_); lv.append((R_, ox_, oy_, sf_.makeImageSnapshot().withDefaultMipmaps().makeShader(skia.TileMode.kDecal, skia.TileMode.kDecal, SO, m)))
        LV.append(lv)
    def frame(t):
        c = surf.getCanvas(); c.clear(C(60, 40, 28)); (mx, my, d, yaw, pit, tz), sp = zoomcam(S["CAMZ"], t); sh = sum(math.sin((t - a) * 70) * b * (1 - (t - a) / .4) for a, b in S.get("SHAKES", []) if 0 <= t - a < .4)
        cam = Cam(mx, -my, tz / QZ, d, yaw, pit); M = cam.plane(v3(0, 0, 0), ex, ey); c.save(); c.concat(M); vis = lambda *q: front_of(M, *q, near=min(260.0, d * .12)); c.drawPath(vis(X0 - 9000, Y0 - 9000, X1 + 9000, Y1 + 9000), P(Shader=wsh)); c.drawPath(vis(X0 + 26, Y0 + 30, X1 + 34, Y1 + 40), P(Color=C(20, 10, 4, 130)))
        c.drawPath(vis(X0, Y0, X1, Y1), P(Shader=tsh)); c.drawPath(vis(X0, Y0, X1, Y1), P(Color=C(240, 226, 196), Style=ST, StrokeWidth=12)); high = ease((d - 330) / 500)
        if high > 0: c.clipPath(vis(X0, Y0, X1, Y1)); S["ROUTES"](c, t, high)
        c.restore()
        if high > 0:                                         # cut-outs that stand on the big map (map units), flying things, country faces
            pjm = lambda x, y: (lambda q, s_: (q[0], q[1], s_ / Z))(cam.pt(v3(x, -y, 0)), cam.scale(v3(x, -y, 0)))
            for key, (anc, t0, t1, ks) in S.get("FACES", {}).items(): face(c, *PL[anc], t0, ks, t, pjm, t1, .15, .3)
            its = sorted([q for q in (S["mapitems"](t) if "mapitems" in S else []) if q.f > .02], key=lambda q: -q.key)
            for q in its: q.shade(c, cam, F0)
            for q in its: q.draw(c, cam, F0)
            if "overmap" in S: S["overmap"](c, t, cam, high)
        dl = d * QZ; near_ = 1 - ease((math.log(dl) - math.log(7000)) / (math.log(30000) - math.log(7000)))
        j = min(range(len(ST_)), key=lambda i: math.hypot(ST_[i]["at"][0] - mx, ST_[i]["at"][1] - my)); stp = ST_[j]; ax, ay = stp["at"]; cl = Cam((mx - ax) * QZ, -(my - ay) * QZ + sh, tz, dl, yaw, pit)
        if near_ > 0:
            Ml = cl.plane(v3(0, 0, 0), ex, ey); c.save(); c.concat(Ml)
            for R_, ox_, oy_, shd in LV[j]: c.drawPath(front_of(Ml, ox_ - R_, oy_ - R_, ox_ + R_, oy_ + R_, near=220.0), P(Shader=shd, Alphaf=near_))
            c.restore()
            hz = near_ * (1 - ease((dl - 2600) / 6000)); hc = stp.get("haze", (226, 212, 180))
            if hz > 0:                                       # soft distance haze over the far paper
                n = 12; cs = []; ps = []
                for i in range(n + 1):
                    yy_ = i / n * .62; an = math.radians(pit) + math.atan((yy_ * H - H * .46) / (1.6 * W)); far = cl.pos[2] / math.tan(an) if an > .02 else 1e6; cs.append(C(*hc, 235 * hz * ease((far - 2300) / 5200))); ps.append(yy_)
                c.drawRect(RW(0, 0, W, H), P(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, H)], cs, ps)))
            if dl < 14000:
                its = [(fr, q) for fr, side in ((B0, "back"), (F0, "front")) for q in stp["items"](t, side) if q.f > .02]; its.sort(key=lambda z: -z[1].key)
                for fr, q in its: q.shade(c, cl, fr)
                for fr, q in its: q.draw(c, cl, fr)
        if "WASHES" in S:
            for w0, w1 in S["WASHES"]:
                on = clamp((t - w0) / .2) * clamp((w1 - t) / .15)
                if on > 0: c.drawRect(RW(0, 0, W, H), P(Color=C(150, 20, 10, 60 * on)))
        if "over" in S: S["over"](c, t, cl, j)
        rgb = surf.makeImageSnapshot().toarray(colorType=RT)[..., :3].astype(np.float32); c.clear(C(0, 0, 0)); hw, hh = W // 2, H // 2; small = cv2.resize(rgb, (hw, hh), interpolation=cv2.INTER_AREA)
        if abs(sp) > 2.2:                                    # zoom blur while diving
            k = min(.10, (abs(sp) - 2.2) * .014); acc = small.copy(); n = 7
            for i in range(1, n): z = 1 + k * i / n; m = np.array([[z, 0, hw * .5 * (1 - z)], [0, z, hh * .46 * (1 - z)]], np.float32); acc += cv2.warpAffine(small, m, (hw, hh), borderMode=cv2.BORDER_REPLICATE)
            rr = np.sqrt(((np.arange(W) - W / 2) / W)[None, :] ** 2 + ((np.arange(H) - H * .46) / H)[:, None] ** 2); wgt = np.clip((rr - .06) / .22, 0, 1)[..., None].astype(np.float32) * min(1, (abs(sp) - 2.2) / 1.5); rgb = rgb * (1 - wgt) + cv2.resize(acc / n, (W, H), interpolation=cv2.INTER_LINEAR) * wgt
        sm = cv2.resize(cv2.GaussianBlur(small, (0, 0), 1.8 * Z), (W, H), interpolation=cv2.INTER_LINEAR); rgb = (rgb * (1 - DOF * .8) + sm * DOF * .8) * VIG
        c.drawImage(skia.Image.fromarray(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), np.full((H, W), 255, np.uint8)]), colorType=RT), 0, 0)
        if not A.nohud:
            for text, a, b, fy, size, fg, bar in S["HUD"]:
                if a <= t < b: title(c, text, fy, size, fg, bar, t - a, min(1, (t - a) * 8, (b - t) * 8))
            if "hud" in S: S["hud"](c, t)
            for text, a, b, fy, size, rgb_, rot in S["STAMPS"]:
                if a <= t < b: stampt(c, text, fy, size, rgb_, t - a, rot)
            if A.subs: subword(c, t)
        if t > DUR - 0.12: c.drawRect(RW(0, 0, W, H), P(Color=C(0, 0, 0, 255 * clamp((t - DUR + 0.12) / 0.12))))
        return surf.makeImageSnapshot().toarray(colorType=RT)
    if A.stills:
        os.makedirs(A.out, exist_ok=True)
        for v in A.stills.split(","): t = float(v); cv2.imwrite(f"{A.out}/s{t:06.2f}.png", cv2.cvtColor(frame(t), cv2.COLOR_RGBA2BGR))
        return
    t1 = A.t1 if A.t1 is not None else DUR; ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", A.out], stdin=subprocess.PIPE)
    for i in range(int(round(A.t0 * FPS)), int(math.ceil(t1 * FPS - 1e-6))): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("wrote", A.out)
