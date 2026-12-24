"""om_prep.py <project> : conf.json -> map data, merged country groups and the vintage paper texture.
conf.json: {"lon0", "K", "bounds":[lon0,lat0,lon1,lat1], "sea_pt":[lon,lat], "groups":{key:[country names]},
 "labels":[[text,lat,lon,size,"land|sea"]], "cities":{key:[lat,lon,label,dx,dy]}, "places":{key:[lat,lon]}}"""
import json, math, os, subprocess, sys, numpy as np, cv2, skia
from shapely.geometry import Polygon, MultiPolygon, box
from shapely.ops import unary_union
PRJ = os.path.abspath(sys.argv[1]); cf = json.load(open(f"{PRJ}/conf.json"))
SK = "/root/.claude/skills/synced/89ce6567-b187-475e-b266-98447e849d88_0fd65b6b-ccea-4faa-b3bf-597ea06fc309/cinematic-film/scripts"
AT = "/home/claude/dl/atlas/package"
os.makedirs(f"{PRJ}/assets/prep", exist_ok=True); os.makedirs(f"{PRJ}/audio", exist_ok=True); os.makedirs(f"{PRJ}/out", exist_ok=True)
K, L0 = cf["K"], cf["lon0"]; b = cf["bounds"]; res = cf.get("res", "10m")
ALLN = [g["properties"]["name"] for g in json.load(open(f"{AT}/countries-{res}.json"))["objects"]["countries"]["geometries"]]
keep = sorted(set(json.loads(json.dumps(cf.get("keep", [])))) | {n for g in cf["groups"].values() for n in g})
pr = {"type": "mercator", "lon0": L0}
fr = [max(b[0] - 12, L0 - 178), max(b[1] - 6, -80), min(b[2] + 12, L0 + 178), min(b[3] + 5, 84)]
if fr[0] < -180 or fr[2] > 180: fr = [-180, fr[1], 180, fr[3]]      # map across the date line
json.dump({"maps": [{"name": "c", "source": f"{AT}/countries-{res}.json", "object": "countries", "projection": pr, "frame": fr, "keep": sorted(set(ALLN)), "places": cf["places"]}]}, open(f"{PRJ}/map.json", "w"))
subprocess.run(["python3", f"{SK}/make_map.py", "--project", PRJ], check=True)
md = json.load(open(f"{PRJ}/assets/prep/map_c.json"))
def wrap180(d): return (d + 180) % 360 - 180
def ll_raw(lat, lon): return math.radians(lon - L0) * K, -math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)) * K
def ll(lat, lon): return math.radians(wrap180(lon - L0)) * K, -math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)) * K
X0, Y1 = ll_raw(b[1], b[0]); X1, Y0 = ll_raw(b[3], b[2]); X0, Y0, X1, Y1 = [int(v) for v in (X0, Y0, X1, Y1)]; W, H = X1 - X0, Y1 - Y0
pts = {n: ll(*v[:2]) for n, v in {**cf["places"], **cf["cities"]}.items()}
def polys(rings):
    out = []; WW = 2 * math.pi
    for r in rings:
        if len(r) < 4: continue
        off = 0.0; prev = r[0][0]; q = []
        for x, y in r:
            if x - prev > math.pi: off -= WW
            elif prev - x > math.pi: off += WW
            prev = x; q.append(((x + off) * K, y * K))
        p = Polygon(q).buffer(0)
        if not p.is_empty:                             # copy nearest to the map centre
            from shapely.affinity import translate
            cx_ = p.centroid.x; p = translate(p, -round(cx_ / (WW * K)) * WW * K)
        if not p.is_empty: out.append(p)
    return out
def merge(rings_list, grow=0.0):
    acc = None                                        # even-odd per country so lakes / holes stay holes
    for rings in rings_list:
        s = None
        for p in sorted(polys(rings), key=lambda p: -p.area): s = p if s is None else s.symmetric_difference(p)
        if s is None: continue
        s = s.buffer(1.2); acc = s if acc is None else acc.union(s)
    return acc.buffer(-1.0).simplify(0.4)
def rings_of(g):
    gs = g.geoms if hasattr(g, "geoms") else [g]; out = []
    for p in gs:
        if p.geom_type != "Polygon" or p.area < 6: continue
        out.append([list(q) for q in p.exterior.coords]); out += [[list(q) for q in i.coords] for i in p.interiors if i.length > 12]
    return out
def mainbox(g):                                       # box of the mainland only (France without its overseas parts)
    gs = [p for p in (g.geoms if hasattr(g, "geoms") else [g]) if p.intersects(box(X0, Y0, X1, Y1))] or [g]; m = max(p.area for p in gs)
    return unary_union([p for p in gs if p.area > 0.08 * m]).bounds
G = {k: merge([md["regions"][n] for n in v if n in md["regions"]]) for k, v in cf["groups"].items()}
grouped = {n for v in cf["groups"].values() for n in v}
others = {n: merge([r]) for n, r in md["regions"].items() if n not in grouped and polys(r)}
json.dump({"rect": [X0, Y0, X1, Y1], "K": K, "lon0": L0, "places": pts, "groups": {k: rings_of(g) for k, g in G.items()}, "bbox": {k: mainbox(g) for k, g in G.items()}},
          open(f"{PRJ}/assets/prep/tex.json", "w"))
def spath(rings):
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for r in rings:
        p.moveTo(r[0][0] - X0, r[0][1] - Y0); [p.lineTo(x - X0, y - Y0) for x, y in r[1:]]; p.close()
    return p
surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.Color(0, 0, 0))          # land = every country, so big lakes and the Caspian stay water
for n, rg in md["regions"].items():
    p = spath([list(q.exterior.coords) for q in polys(rg) for q in (q.geoms if hasattr(q, "geoms") else [q])]); c.drawPath(p, skia.Paint(Color=skia.ColorWHITE, AntiAlias=True)); c.drawPath(p, skia.Paint(Color=skia.ColorWHITE, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2))
sea = 1 - surf.makeImageSnapshot().toarray()[..., 0].astype(np.float32) / 255
rng = np.random.default_rng(5)
def noise(sig, amp):
    n = rng.standard_normal((H // 4 + 1, W // 4 + 1)).astype(np.float32); n = cv2.GaussianBlur(n, (0, 0), sig / 4); n /= n.std() + 1e-6
    return cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC) * amp
landc = np.array([112, 156, 182], np.float32); seac = np.array([178, 182, 168], np.float32)
img = landc * (1 - sea[..., None]) + seac * sea[..., None]
img += (noise(120, 1.0) * (1 - 0.7 * sea))[..., None] * np.array([12, 14, 16], np.float32); img += noise(18, 1.0)[..., None] * 6
img += cv2.GaussianBlur(rng.standard_normal((H, W)).astype(np.float32), (0, 0), 0.8)[..., None] * 7
img -= cv2.GaussianBlur((rng.random((H, W)) > 0.9985).astype(np.float32), (0, 0), 1.2)[..., None] * 160
img -= np.clip(cv2.GaussianBlur(sea, (0, 0), 5) - sea, 0, 1)[..., None] * 40
img += np.clip(cv2.GaussianBlur(1 - sea, (0, 0), 7) - (1 - sea), 0, 1)[..., None] * np.array([30, 30, 20], np.float32)
rgba = cv2.cvtColor(np.clip(img, 0, 255).astype(np.uint8), cv2.COLOR_BGR2RGBA); del img
surf = skia.Surface(W, H); c = surf.getCanvas(); c.drawImage(skia.Image.fromarray(rgba, colorType=skia.ColorType.kRGBA_8888_ColorType), 0, 0)
P = lambda **k: skia.Paint(AntiAlias=True, **k); ST = skia.Paint.kStroke_Style
gp = P(Color=skia.Color(110, 80, 50, 70), Style=ST, StrokeWidth=2)
for lat in range(-80, 85, 10): _, y = ll(lat, 0); c.drawLine(0, y - Y0, W, y - Y0, gp)
for lon in range(-360, 361, 10): x, _ = ll(0, lon); c.drawLine(x - X0, 0, x - X0, H, gp)
for g in list(G.values()) + list(others.values()):
    p = spath(rings_of(g)); c.drawPath(p, P(Color=skia.Color(230, 200, 150, 120), Style=ST, StrokeWidth=9))
    c.drawPath(p, P(Color=skia.Color(150, 40, 30, 210), Style=ST, StrokeWidth=3, PathEffect=skia.DashPathEffect.Make([16, 8, 3, 8], 0)))
serif = skia.Typeface.MakeFromFile("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"); used = []
def clash(r, n):
    for q, m in used:
        if r.intersects(q): print("LABEL CLASH:", n, "/", m)
    used.append((r, n))
for s, lat, lon, size, kind in cf["labels"]:
    x, y = ll(lat, lon); f = skia.Font(serif, size); sp = 0.35 * size; tw = sum(f.measureText(ch) + sp for ch in s) - sp; xx = x - X0 - tw / 2
    clash(skia.Rect.MakeXYWH(xx, y - Y0 - size, tw, size * 1.25), s)
    for ch in s: c.drawString(ch, xx, y - Y0, f, P(Color=skia.Color(*((70, 80, 90) if kind == "sea" else (90, 50, 30)), 200))); xx += f.measureText(ch) + sp
for n, v in cf["cities"].items():
    x, y = pts[n]; x -= X0; y -= Y0; dx, dy = (v[3], v[4]) if len(v) > 4 else (14, -10); fs = v[5] if len(v) > 5 else 30
    c.drawCircle(x, y, 9, P(Color=skia.Color(40, 30, 25))); c.drawCircle(x, y, 9, P(Color=skia.Color(240, 225, 190), Style=ST, StrokeWidth=2.5))
    f = skia.Font(serif, fs); tw = f.measureText(v[2]); xs = x + dx if dx >= 0 else x + dx - tw
    clash(skia.Rect.MakeXYWH(xs, y + dy - fs, tw, fs * 1.25), v[2]); c.drawString(v[2], xs, y + dy, f, P(Color=skia.Color(70, 45, 30, 230)))
surf.makeImageSnapshot().save(f"{PRJ}/assets/prep/tex.png", skia.kPNG)
print("tex", W, H, "rect", X0, Y0, X1, Y1)
