"""Vintage paper-map texture (brownish, like an old printed atlas) in world units, 1 px per unit."""
import json, math, numpy as np, cv2, skia
K = 9000
X0, Y0, X1, Y1 = -2300, -2700, 2900, 2300
W, H = X1 - X0, Y1 - Y0
md = json.load(open("/home/claude/papermap/assets/prep/map_c.json"))
land = json.load(open("/home/claude/papermap/assets/prep/map_land.json"))["regions"]["None"]
def path(rings):
    p = skia.Path()
    for r in rings:
        if len(r) < 3: continue
        p.moveTo(r[0][0] * K - X0, r[0][1] * K - Y0)
        for q in r[1:]: p.lineTo(q[0] * K - X0, q[1] * K - Y0)
        p.close()
    return p
def place(n):
    la, lo = md["places"][n] if isinstance(md["places"][n], list) else (None, None)
    return None
import sys, os
sys.path.insert(0, "/root/.claude/skills/synced/89ce6567-b187-475e-b266-98447e849d88_0fd65b6b-ccea-4faa-b3bf-597ea06fc309/cinematic-film/scripts")
from engine import GeoMap
gm = GeoMap(md, K)
PL = {n: (gm.place(n)[0] - X0, gm.place(n)[1] - Y0) for n in md["places"]}
json.dump({"rect": [X0, Y0, X1, Y1], "places": {n: [v[0] + X0, v[1] + Y0] for n, v in PL.items()}}, open("/home/claude/papermap/assets/prep/tex.json", "w"))

# --- sea mask (the land file's path is the sea in this projection, as seen before)
surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.Color(0, 0, 0))
c.drawPath(path(land), skia.Paint(Color=skia.Color(255, 255, 255), AntiAlias=True))
sea = surf.makeImageSnapshot().toarray()[..., 0].astype(np.float32) / 255
if sea.mean() > 0.6: sea = 1 - sea          # whichever way the rings run, the sea is the smaller part here
sea[: (-1500 - Y0) + 1, :] = np.maximum(sea[: (-1500 - Y0) + 1, :], 1.0)   # beyond the map frame up north: open sea
rng = np.random.default_rng(5)
def noise(sig, amp):
    n = rng.standard_normal((H // 4 + 1, W // 4 + 1)).astype(np.float32)
    n = cv2.GaussianBlur(n, (0, 0), sig / 4) ; n /= n.std() + 1e-6
    return cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC)[:H, :W] * amp
landc = np.array([112, 156, 182], np.float32)    # BGR: olive-brown old paper (182,156,112)
seac = np.array([178, 182, 168], np.float32)     # muted grey-blue sea, old-print look
img = landc * (1 - sea[..., None]) + seac * sea[..., None]
blot = noise(120, 1.0); img += (blot * (1 - 0.7 * sea))[..., None] * np.array([12, 14, 16], np.float32)       # big stains, mostly on land
img += noise(18, 1.0)[..., None] * 6
grain = rng.standard_normal((H, W)).astype(np.float32); img += cv2.GaussianBlur(grain, (0, 0), 0.8)[..., None] * 7
spk = (rng.random((H, W)) > 0.9985).astype(np.float32); img -= cv2.GaussianBlur(spk, (0, 0), 1.2)[..., None] * 160
# coast: a soft darker rim on the land side and a pale rim on the sea side
rim_land = np.clip(cv2.GaussianBlur(sea, (0, 0), 5) - sea, 0, 1); img -= rim_land[..., None] * 40
rim_sea = np.clip(cv2.GaussianBlur(1 - sea, (0, 0), 7) - (1 - sea), 0, 1); img += rim_sea[..., None] * np.array([30, 30, 20], np.float32)
img = np.clip(img, 0, 255).astype(np.uint8)
rgba = cv2.cvtColor(img, cv2.COLOR_BGR2RGBA)
base = skia.Image.fromarray(rgba, colorType=skia.ColorType.kRGBA_8888_ColorType)

surf = skia.Surface(W, H); c = surf.getCanvas(); c.drawImage(base, 0, 0)
P = lambda **k: skia.Paint(AntiAlias=True, **k)
# graticule (faint brown)
import math as m_
def lonlat(lon, lat):
    spec = md["projection"]; r = m_.radians
    n = (m_.sin(r(spec["p1"])) + m_.sin(r(spec["p2"]))) / 2; cc = m_.cos(r(spec["p1"])) ** 2 + 2 * n * m_.sin(r(spec["p1"]))
    rho0 = m_.sqrt(cc - 2 * n * m_.sin(r(spec["lat0"]))) / n
    rho = m_.sqrt(cc - 2 * n * m_.sin(r(lat))) / n; th = n * r(lon - spec["lon0"])
    return rho * m_.sin(th) * K - X0, -(rho0 - rho * m_.cos(th)) * K - Y0
gp = P(Color=skia.Color(110, 80, 50, 70), Style=skia.Paint.kStroke_Style, StrokeWidth=2)
for lat in range(50, 85, 5):
    p = skia.Path(); pts = [lonlat(lo, lat) for lo in range(-10, 75)]; p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p, gp)
for lon in range(0, 70, 10):
    p = skia.Path(); pts = [lonlat(lon, la) for la in range(48, 84)]; p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p, gp)
# country borders: dashed dark red over a soft light band (classic atlas)
for n, rings in md["regions"].items():
    pth = path(rings)
    c.drawPath(pth, P(Color=skia.Color(230, 200, 150, 120), Style=skia.Paint.kStroke_Style, StrokeWidth=9))
    c.drawPath(pth, P(Color=skia.Color(150, 40, 30, 210), Style=skia.Paint.kStroke_Style, StrokeWidth=3, PathEffect=skia.DashPathEffect.Make([16, 8, 3, 8], 0)))
# roads: red lines between nearby cities, slightly wavy
cities = [n for n in PL if n not in ()]
road = P(Color=skia.Color(196, 60, 40, 220), Style=skia.Paint.kStroke_Style, StrokeWidth=4, StrokeJoin=skia.Paint.kRound_Join)
done = set()
for a in cities:
    near = sorted(cities, key=lambda b: math.dist(PL[a], PL[b]))[1:4]
    for b in near:
        if (b, a) in done or math.dist(PL[a], PL[b]) > 1300: continue
        (xa, ya), (xb, yb) = PL[a], PL[b]
        if any(sea[int(ya + (yb - ya) * u), int(xa + (xb - xa) * u)] > 0.5 for u in np.linspace(0.05, 0.95, 40)): continue
        done.add((a, b))
        p = skia.Path(); p.moveTo(xa, ya); N = 24
        nx, ny = -(yb - ya), xb - xa; L = math.hypot(nx, ny); nx, ny = nx / L, ny / L
        for k in range(1, N + 1):
            u = k / N; w = math.sin(u * math.pi) * (rng.uniform(-1, 1) * 18 + 40 * math.sin(u * 6 + len(a)))
            p.lineTo(xa + (xb - xa) * u + nx * w, ya + (yb - ya) * u + ny * w)
        c.drawPath(p, road)
# labels
serif = skia.Typeface.MakeFromFile("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
def text(s, x, y, size, rgb, a=230, spacing=0.0):
    f = skia.Font(serif, size); tw = sum(f.measureText(ch) for ch in s) + spacing * size * (len(s) - 1)
    xx = x - tw / 2
    for ch in s:
        c.drawString(ch, xx, y, f, P(Color=skia.Color(*rgb, a))); xx += f.measureText(ch) + spacing * size
for name, (la, lo), size in (("RUSSIA", (62.5, 42.0), 120), ("FINLAND", (63.6, 26.5), 70), ("SWEDEN", (64.5, 16.0), 66), ("NORWAY", (68.0, 15.0), 60),
                             ("BELARUS", (53.8, 28.2), 52), ("ESTONIA", (58.7, 25.6), 34), ("LATVIA", (56.9, 25.8), 34), ("BARENTS SEA", (72.5, 40.0), 52)):
    x, y = lonlat(lo, la); text(name, x, y, size, (90, 50, 30) if "SEA" not in name else (70, 80, 90), 200, 0.35)
for n in PL:
    if n in ("Moscow",): continue
    x, y = PL[n]
    c.drawCircle(x, y, 9, P(Color=skia.Color(40, 30, 25))); c.drawCircle(x, y, 9, P(Color=skia.Color(240, 225, 190), Style=skia.Paint.kStroke_Style, StrokeWidth=2))
    nm = {"StPete": "St. Petersburg", "Arkh": "Arkhangelsk", "NizhNov": "Nizhny Novgorod", "Petroz": "Petrozavodsk", "Tromso": "Tromso"}.get(n, n)
    f = skia.Font(serif, 30); c.drawString(nm, x + 16, y - 10, f, P(Color=skia.Color(70, 45, 30, 220)))
mx, my = PL["Moscow"]
c.drawString("MOSCOW", mx + 40, my - 24, skia.Font(serif, 46), P(Color=skia.Color(60, 35, 25, 235)))
star = skia.Path()
for k in range(10):
    r_ = 22 if k % 2 == 0 else 9; a_ = -math.pi / 2 + k * math.pi / 5
    (star.moveTo if k == 0 else star.lineTo)(mx + r_ * math.cos(a_), my + r_ * math.sin(a_))
star.close(); c.drawPath(star, P(Color=skia.Color(30, 22, 18)))
surf.makeImageSnapshot().save("/home/claude/papermap/assets/prep/tex.png", skia.kPNG)
small = cv2.resize(cv2.imread("/home/claude/papermap/assets/prep/tex.png"), (1300, 950))
cv2.imwrite("/tmp/claude-0/-home-claude-qashu24-media/68c3da36-f560-55c6-94c5-d5c37cb5bf05/scratchpad/tex_small.jpg", small)
print("tex", W, H)
