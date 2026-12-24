"""omkit: drawing helpers shared by the dive-into-the-map scenes (from The Moon Attacks). from omkit import *  (gives om3d + omlib too)"""
from om3d import *
D = lambda v: v / QZ
lerp_c = lambda a, b, u: tuple(lerp(x, y, u) for x, y in zip(a, b)); NOWT = [0]
pose = lambda st, dx, dy, d, yaw, pit, z: (st[0] + D(dx), st[1] + D(dy), D(d), yaw, pit, z)
def hop(a, b, t0, t1, h=2700, dx=0, dy=0): return ((t0 + t1) / 2 + .02, (a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, h, 0, 70, 0)
def txt(c, s, x, y, size, rgb, a=255, tf=None, rot=0, maxw=2000): f = fit(s, size, maxw, tf or CONDF); c.save(); c.translate(x, y); c.rotate(rot); c.drawString(s, -f.measureText(s) / 2, size * .36, f, P(Color=C(*rgb, a))); c.restore()
def road(c, pts, w=92, col=(92, 96, 104)):
    p = skia.Path(); p.moveTo(*pts[0])
    for i in range(1, len(pts) - 1): mx, my = (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2; p.quadTo(*pts[i], mx, my)
    p.lineTo(*pts[-1])
    for cc, ww in (((60, 50, 40, 70), w + 16), ((246, 244, 236, 255), w + 6), ((*col, 255), w - 6)): c.drawPath(p, P(Color=C(*cc), Style=ST, StrokeWidth=ww, StrokeJoin=RJ))
    c.drawPath(p, P(Color=C(250, 214, 90), Style=ST, StrokeWidth=6, PathEffect=skia.DashPathEffect.Make([34, 26], 0)))
def speck(c, seed, n, y0, y1, rgb, r=(2, 7), a=90):
    g = np.random.default_rng(seed)
    for _ in range(n): c.drawCircle(float(g.uniform(-1000, 1000)), float(g.uniform(y0, y1)), float(g.uniform(*r)), P(Color=C(*rgb, a)))
def contour(c, x, y, rr, n, seed, rgb=(150, 110, 70), a=110):
    g = np.random.default_rng(seed); ph = g.uniform(0, 6, 4)
    for k in range(n):
        q = skia.Path(); R_ = rr * (1 - k / n)
        for i in range(61): an = i / 60 * 2 * math.pi; rad = R_ * (1 + .14 * math.sin(3 * an + ph[0]) + .08 * math.sin(5 * an + ph[1])); (q.moveTo if i == 0 else q.lineTo)(x + rad * math.cos(an), y + rad * .8 * math.sin(an))
        q.close(); c.drawPath(q, P(Color=C(*rgb, a), Style=ST, StrokeWidth=5))
def lane(c, pts, w=34):
    q = skia.Path(); q.moveTo(*pts[0]); [q.lineTo(*z) for z in pts[1:]]
    for cc, ww in (((150, 112, 70), w + 8), ((250, 244, 226), w)): c.drawPath(q, P(Color=C(*cc), Style=ST, StrokeWidth=ww, StrokeJoin=RJ))
def serif(c, s_, x, y, size, rgb=(96, 58, 36), a=220, rot=0): f = skia.Font(SERIF, size); sp_ = size * .3; tw = sum(f.measureText(ch) + sp_ for ch in s_) - sp_; c.save(); c.translate(x, y); c.rotate(rot); xx = -tw / 2; [(c.drawString(ch, xx + sum(f.measureText(z) + sp_ for z in s_[:i]), 0, f, P(Color=C(*rgb, a)))) for i, ch in enumerate(s_)]; c.restore()
def sea(c, pts, rgb=(162, 190, 200)):
    q = skia.Path(); q.moveTo(*pts[0])
    for i in range(1, len(pts) - 1): q.quadTo(*pts[i], (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
    q.lineTo(*pts[-1]); q.close(); c.drawPath(q, P(Color=C(236, 214, 170), Style=ST, StrokeWidth=26)); c.drawPath(q, P(Color=C(*rgb))); c.drawPath(q, P(Color=C(160, 44, 34), Style=ST, StrokeWidth=7, PathEffect=skia.DashPathEffect.Make([44, 22, 8, 22], 0)))
def grid(c, step=1000):
    for k in range(-5, 6): c.drawLine(k * step + 380, -5200, k * step + 380, 5200, P(Color=C(110, 80, 50, 60), Style=ST, StrokeWidth=4)); c.drawLine(-5200, k * step + 420, 5200, k * step + 420, P(Color=C(110, 80, 50, 60), Style=ST, StrokeWidth=4))
def blocks(c, seed, n, box_, cols, avoid):
    g = np.random.default_rng(seed)
    for _ in range(n):
        x, y = g.uniform(box_[0], box_[2]), g.uniform(box_[1], box_[3]); w, h = g.uniform(46, 110), g.uniform(40, 86)
        if any(a_[0] - w < x < a_[2] and a_[1] - h < y < a_[3] for a_ in avoid): continue
        c.drawRect(RW(x + 8, y + 9, w, h), P(Color=C(60, 40, 20, 60))); c.drawRect(RW(x, y, w, h), P(Color=C(*cols[int(g.integers(len(cols)))]))); c.drawRect(RW(x, y, w, h), P(Color=C(120, 80, 50), Style=ST, StrokeWidth=3))
def mountains(w, h, cols, seed, cap=(250, 252, 255), n=5):
    g = np.random.default_rng(seed); pk = [(-w / 2 + w * (i + .5) / n + g.uniform(-.2, .2) * w / n, h * g.uniform(.66, 1)) for i in range(n)]
    def fn(c):
        ps = [(poly([(x - w / n * .95, 0), (x, -k), (x + w / n * .95, 0)]), cols[i % len(cols)]) for i, (x, k) in enumerate(pk)]; cut(c, ps, 12)
        for x, k in pk: c.drawPath(poly([(x - w / n * .95 * .3, -k * .7), (x, -k), (x + w / n * .95 * .3, -k * .7), (x + w / n * .1, -k * .76), (x, -k * .66), (x - w / n * .12, -k * .77)]), P(Color=C(*cap)))
        c.drawRect(R4(-w / 2 - w / n * .5, -14, w / 2 + w / n * .5, 0), P(Color=C(*cols[0])))
    return fn
def screen_radar(hot):
    def fn(c):
        cut(c, [(poly([(-92, 0), (-70, 0), (-60, -70), (-84, -70)]), (96, 102, 112)), (poly([(70, 0), (92, 0), (84, -70), (60, -70)]), (96, 102, 112)), (poly([(-128, -60), (128, -60), (140, -262), (-140, -262)]), lerp_c((176, 186, 198), (232, 96, 80), hot))], 10)
        for i in range(1, 9): x = -134 + i * 29.8; c.drawLine(x * .93, -62, x * 1.0, -260, P(Color=C(84, 94, 108), Style=ST, StrokeWidth=3))
        for i in range(1, 6): c.drawLine(-131, -60 - i * 34, 131, -60 - i * 34, P(Color=C(84, 94, 108), Style=ST, StrokeWidth=3))
    return fn
def radome(c): cut(c, [(rect(-64, -40, 64, 0), (150, 160, 170)), (circ(0, -104, 82), (244, 246, 248))], 10); [c.drawLine(math.cos(a) * 80, -104 + math.sin(a) * 80, -math.cos(a) * 80, -104 - math.sin(a) * 80, P(Color=C(190, 200, 210), Style=ST, StrokeWidth=2.5)) for a in (0, .8, 1.57, 2.36)]; c.drawCircle(0, -104, 46, P(Color=C(190, 200, 210), Style=ST, StrokeWidth=2.5))
def front_face(col, sign=None, win=3, door=True, snowy=True):
    def fn(c, w, h):
        c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(*col))); 
        for i in range(win): u = -w / 2 + w * (i + .5) / win; c.drawRect(R4(u - w * .07, -h * .66, u + w * .07, -h * .34), P(Color=C(255, 226, 130))); c.drawRect(R4(u - w * .07, -h * .66, u + w * .07, -h * .34), P(Color=C(*PAPER), Style=ST, StrokeWidth=3))
        if sign: f = fit(sign, h * .24, w * .8); tw = f.measureText(sign); c.drawRect(R4(-tw / 2 - 8, -h * .98, tw / 2 + 8, -h * .7), P(Color=C(30, 44, 70))); c.drawString(sign, -tw / 2, -h * .76, f, P(Color=C(255, 255, 255)))
    return fn
def truck(t):
    def fn(c):
        b = abs(math.sin(t * 18)) * 2; c.translate(0, -b); wh = [circ(x, -17, 19) for x in (-62, -20, 58)]; cut(c, [(rect(-100, -96, 18, -26, 6), (112, 122, 90)), (poly([(24, -24), (24, -84), (64, -84), (84, -54), (100, -50), (100, -24)]), (90, 104, 74))] + [(w, (36, 36, 38)) for w in wh], 9)
        c.drawPath(poly([(38, -76), (60, -76), (74, -54), (38, -54)]), P(Color=C(170, 206, 224))); c.drawPath(star(-42, -62, 20), P(Color=C(250, 250, 250))); [c.drawCircle(x, -17, 8, P(Color=C(200, 200, 196))) for x in (-62, -20, 58)]
    return fn
def parka(col, arm=None, face_=1, t=0, ph=0):
    def fn(c):
        person(c, 0, 0, 78, col, 1.0, face_, "none", arm, t, ph, legs=(70, 74, 84), bob=.04); c.save(); c.translate(0, -abs(math.sin(t * 7 + ph)) * 78 * .04); c.scale(78 / 66, 78 / 66); c.scale(face_, 1); h = skia.Path(); h.addArc(R4(-25, -139, 25, -87), 95, 265); c.drawPath(h, P(Color=C(*[v * .8 for v in col]), Style=ST, StrokeWidth=11)); c.drawPath(h, P(Color=C(236, 224, 200), Style=ST, StrokeWidth=4)); c.restore()
    return fn
def bear(t):
    def fn(c):
        w = (246, 244, 236); hd = math.sin(t * 5) * 4; cut(c, [(oval(-84, -96, 52, -26), w), (rect(-74, -50, -46, 0, 8), w), (rect(-34, -46, -10, 0, 8), (228, 224, 212)), (rect(10, -50, 38, 0, 8), w), (oval(28, -118 + hd, 88, -66 + hd), w), (circ(42, -116 + hd, 10), w), (rect(70, -94 + hd, 104, -74 + hd, 9), w)], 9)
        c.drawCircle(64, -100 + hd, 4.5, P(Color=C(*INK))); c.drawCircle(101, -87 + hd, 6, P(Color=C(*INK)))
    return fn
def usflag(t):
    def fn(c): cut(c, [(rect(-4, -230, 4, 0), (110, 112, 118))], 7); c.save(); c.skew(0, math.sin(t * 6) * .06); flag_rect(c, "us", R4(4, -228, 112, -160), False); c.restore()
    return fn
def cabinet(c, w, h):
    c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(176, 186, 192))); c.drawRect(R4(-w * .42, -h * .95, w * .42, -h * .5), P(Color=C(60, 68, 78)))
    for sx in (-1, 1): c.save(); c.translate(sx * w * .2, -h * .73); c.rotate(NOWT[0] * 200 * sx); c.drawCircle(0, 0, w * .17, P(Color=C(226, 220, 200))); [c.drawCircle(math.cos(a) * w * .09, math.sin(a) * w * .09, w * .035, P(Color=C(60, 68, 78))) for a in (0, 2.1, 4.2)]; c.restore()
    for i in range(4):
        for j in range(3): on = math.sin(NOWT[0] * 9 + i * 2.1 + j * 3.3) > 0; c.drawRect(RW(-w * .38 + i * w * .2, -h * .42 + j * h * .12, w * .13, h * .06), P(Color=C(*((255, 90, 70) if on and (i + j) % 2 else (255, 214, 90) if on else (110, 118, 126)))))
def desk(c, w, h):
    c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(96, 116, 128)))
    for i in range(6): on = math.sin(NOWT[0] * 11 + i * 1.7) > 0; c.drawCircle(-w * .4 + i * w * .16, -h * .5, h * .13, P(Color=C(*((255, 90, 70) if on else (250, 214, 90)))))
def siren(t):
    def fn(c):
        k = .5 + .5 * math.sin(t * 13); c.drawCircle(0, -70, 100, P(Color=C(255, 60, 40, 90 * k), MaskFilter=blurp(20))); cut(c, [(rect(-34, -26, 34, 0, 4), (70, 74, 82)), (rect(-26, -92, 26, -22, 24), lerp_c((170, 30, 26), (255, 96, 70), k))], 9); c.drawOval(R4(-14 + 10 * math.sin(t * 13), -80, 2 + 10 * math.sin(t * 13), -40), P(Color=C(255, 230, 200, 220)))
    return fn
def officer(col, arm, fc, t, ph, hat="cap"): return lambda c: person(c, 0, 0, 90, col, 1.0, fc, hat, arm, t, ph, bob=.09)
def tree(c): cut(c, [(rect(-7, -30, 7, 0), (96, 66, 44)), (poly([(-44, -24), (0, -96), (44, -24)]), (46, 96, 74)), (poly([(-34, -66), (0, -128), (34, -66)]), (58, 112, 86))], 8)
def sheep(c): c.scale(1.45, 1.45); cut(c, [(rect(-24, -20, -16, 0), INK), (rect(12, -20, 20, 0), INK), (circ(-16, -34, 17), (250, 248, 240)), (circ(4, -38, 20), (250, 248, 240)), (circ(20, -32, 15), (250, 248, 240)), (oval(26, -52, 48, -28), (50, 46, 46))], 7); c.drawCircle(40, -42, 2.6, P(Color=C(255, 255, 255)))
def boat(t): return lambda c: (c.rotate(4 * math.sin(t * 3)), cut(c, [(poly([(-60, -26), (62, -26), (40, 0), (-44, 0)]), (190, 66, 52)), (rect(-4, -120, 3, -26), (110, 80, 56)), (poly([(6, -116), (6, -36), (58, -40)]), (250, 246, 232))], 8))

def glass(col, nx, ny, lit=(255, 230, 150)):
    def fn(c, w, h):
        c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(*col))); g = np.random.default_rng(int(w + h))
        for i in range(nx):
            for j in range(ny): c.drawRect(RW(-w * .44 + i * w * .88 / nx + w * .02, -h * .95 + j * h * .88 / ny, w * .88 / nx - w * .04, h * .88 / ny - h * .02), P(Color=C(*(lit if g.random() < .3 else (150, 186, 200)))))
    return fn
def taxi(t):
    def fn(c):
        c.translate(0, -abs(math.sin(t * 17)) * 2); wh = [circ(x, -14, 15) for x in (-42, 42)]; cut(c, [(poly([(-80, -46), (-46, -50), (-28, -78), (30, -78), (50, -50), (82, -44), (82, -16), (-80, -16)]), (250, 196, 40)), (rect(-14, -92, 14, -78, 3), (250, 250, 240))] + [(w, (36, 36, 38)) for w in wh], 9)
        c.drawPath(poly([(-38, -50), (-24, -71), (-2, -71), (-2, -50)]), P(Color=C(170, 206, 224))); c.drawPath(poly([(4, -50), (4, -71), (26, -71), (42, -50)]), P(Color=C(170, 206, 224))); [c.drawRect(RW(-76 + i * 20, -40, 10, 7), P(Color=C(30, 30, 30))) for i in range(8)]; [c.drawCircle(x, -14, 6, P(Color=C(210, 210, 206))) for x in (-42, 42)]
    return fn
def label(s_, col=(204, 30, 24)):
    def fn(c): f = skia.Font(CONDF, 54); w = f.measureText(s_); cut(c, [(rect(-6, -40, 6, 0), (110, 80, 56)), (rect(-w / 2 - 18, -110, w / 2 + 18, -36, 10), col)], 9); c.drawString(s_, -w / 2, -55, f, P(Color=C(255, 255, 255)))
    return fn
def pole(flag, t): 
    def fn(c): cut(c, [(rect(-4, -190, 4, 0), (120, 122, 128))], 7); c.save(); c.skew(0, math.sin(t * 6) * .06); flag_rect(c, flag, R4(4, -188, 96, -130), False); c.restore()
    return fn
def sign(lines, col, w=250):
    def fn(c): cut(c, [(rect(-w * .3 - 6, -80, -w * .3 + 6, 0), (110, 80, 56)), (rect(w * .3 - 6, -80, w * .3 + 6, 0), (110, 80, 56)), (rect(-w / 2, -76 - 52 * len(lines), w / 2, -66, 10), col)], 10); [(lambda f_: c.drawString(q, -f_.measureText(q) / 2, -76 - 52 * (len(lines) - 1 - i) - 8, f_, P(Color=C(255, 255, 255))))(fit(q, 50, w * .88)) for i, q in enumerate(lines)]
    return fn
def arc_missile(c, cam, a, b, u, hgt, s, back=False):
    P3 = lambda q: v3(lerp(a[0], b[0], q), -lerp(a[1], b[1], q), 4 * hgt * q * (1 - q)); n = 26; pts = [cam.pt(P3(u * i / n))[:2] for i in range(n + 1)]; sh = [cam.pt(v3(lerp(a[0], b[0], u * i / n), -lerp(a[1], b[1], u * i / n), 0))[:2] for i in range(n + 1)]
    c.drawPath(poly(sh, False), P(Color=C(40, 20, 8, 70), Style=ST, StrokeWidth=9 * Z, StrokeCap=RC, MaskFilter=blurp(3 * Z))); c.drawPath(poly(pts, False), P(Color=C(*PAPER, 230), Style=ST, StrokeWidth=9 * Z, StrokeCap=RC)); c.drawPath(poly(pts, False), P(Color=C(214, 40, 34), Style=ST, StrokeWidth=5 * Z, PathEffect=skia.DashPathEffect.Make([20 * Z, 13 * Z], 0)))
    x, y = pts[-1]; x0, y0 = pts[-3]; missile(c, x, y, s * Z, math.degrees(math.atan2(y - y0, x - x0)), 1.0, t=u * 9)

class Fly:
    """something flat in the air above the map (plane seen from above) with its shadow on the ground. fn(c) draws around (0,0); ang = heading, canvas degrees"""
    def __init__(s, x, y, z, w, fn, f=1.0, ang=0.0, key=None): s.key, s.x, s.y, s.z, s.w, s.fn, s.f, s.ang = (y - 60 if key is None else key), x, y, z, w, fn, f, ang
    def _p(s, c, cam, fr, O, pt):
        c.save(); c.concat(cam.plane(O, fr.ex, -fr.yv())); c.scale(min(1, s.f), min(1, s.f)); c.rotate(s.ang)
        if pt: c.saveLayer(R4(-s.w, -s.w, s.w, s.w), pt)
        s.fn(c)
        if pt: c.restore()
        c.restore()
    def shade(s, c, cam, fr): s._p(c, cam, fr, base(fr, s.x + LX * s.z, s.y + LY * s.z) + fr.n * .4, P(ColorFilter=SIL, Alphaf=.38, ImageFilter=skia.ImageFilters.Blur(5, 5)))
    def draw(s, c, cam, fr): s._p(c, cam, fr, base(fr, s.x, s.y) + fr.n * s.z, None)
def topplane(s, kind="prop", col=(196, 200, 190), flag="jp", t=0.0): return lambda c: plane(c, 0, 0, s, 0, 1.0, col, kind, flag, 0.0, t)
def palm(c):
    cut(c, [(poly([(-7, 0), (7, 0), (14, -120), (4, -122)]), (134, 96, 62))] + [(poly([(8, -122), (8 + 66 * math.cos(a) - 12 * math.sin(a), -122 + 50 * math.sin(a) - 14), (8 + 74 * math.cos(a), -112 + 52 * math.sin(a))]), g) for a, g in ((-2.7, (52, 122, 78)), (-2.1, (66, 142, 90)), (-1.2, (52, 122, 78)), (-.5, (66, 142, 90)), (.25, (46, 110, 70)), (2.95, (46, 110, 70)))], 8)
def scope(t, blips, lab=None, r=120):
    """a radar screen on legs"""
    def fn(c): cut(c, [(rect(-r * .7, -r * .4, -r * .55, 0), (80, 84, 92)), (rect(r * .55, -r * .4, r * .7, 0), (80, 84, 92))], 9); radar(c, 0, -r * 1.42, r, t, blips, 1.0, label=lab)
    return fn
def mast(t, hot=0):
    """1940s mattress radar antenna turning on its base"""
    def fn(c):
        w = .35 + .65 * abs(math.cos(t * .9)); cut(c, [(rect(-46, -30, 46, 0, 5), (90, 96, 88)), (rect(-7, -120, 7, -28), (120, 126, 118))], 9); c.save(); c.scale(w, 1); cut(c, [(rect(-88, -330, 88, -110, 4), lerp_c((186, 192, 182), (232, 96, 80), hot))], 10)
        for i in range(5): c.drawLine(-80 + i * 40, -326, -80 + i * 40, -114, P(Color=C(84, 92, 88), Style=ST, StrokeWidth=4))
        for i in range(9): c.drawLine(-84, -320 + i * 25, 84, -320 + i * 25, P(Color=C(84, 92, 88), Style=ST, StrokeWidth=3))
        c.restore()
    return fn
def warship(t, s=110, flag="us", ph=0): return lambda c: (c.rotate(2 * math.sin(t * 2 + ph)), ship(c, 0, 0, s, 1.0, 0, flag))
def box_(col=(190, 146, 96)): return lambda c: (cut(c, [(rect(-34, -56, 34, 0, 3), col)], 7), c.drawLine(-34, -28, 34, -28, P(Color=C(130, 96, 60), Style=ST, StrokeWidth=4)))

def tvset(draw=None, w=230, col=(134, 92, 60)):
    """old TV on legs; draw(c, w, h) paints the screen around its centre"""
    h = w * .72
    def fn(c):
        cut(c, [(poly([(-w * .32, 0), (-w * .24, 0), (-w * .2, -w * .2), (-w * .3, -w * .2)]), (70, 54, 44)), (poly([(w * .24, 0), (w * .32, 0), (w * .3, -w * .2), (w * .2, -w * .2)]), (70, 54, 44)), (rect(-w / 2, -w * .16 - h, w / 2, -w * .16, 14), col)], 10); r = R4(-w * .43, -w * .16 - h * .9, w * .26, -w * .16 - h * .1); c.drawRoundRect(r, 14, 14, P(Color=C(206, 226, 230)))
        for i in range(3): c.drawCircle(w * .38, -w * .16 - h * (.75 - i * .22), w * .035, P(Color=C(240, 220, 170)))
        if draw: c.save(); c.clipRect(r); c.translate(r.centerX(), r.centerY()); draw(c, r.width(), r.height()); c.restore()
    return fn
def tvcam(fc=1):
    def fn(c): c.scale(fc, 1); cut(c, [(poly([(-5, -90), (5, -90), (40, 0), (30, 0)]), (60, 62, 68)), (poly([(-5, -90), (5, -90), (-30, 0), (-40, 0)]), (60, 62, 68)), (rect(-46, -150, 34, -88, 6), (76, 82, 92)), (poly([(34, -134), (66, -146), (66, -92), (34, -104)]), (50, 54, 62))], 8); c.drawCircle(-28, -138, 6, P(Color=C(255, 60, 50)))
    return fn
def mics(c): [cut(c, [(rect(x - 3, -54, x + 3, 0), (70, 72, 78)), (oval(x - 9, -82, x + 9, -50), col)], 6) for x, col in ((-26, (40, 42, 48)), (0, (190, 60, 50)), (26, (50, 90, 140)))]
def wallseg(w=150, h=150, graffiti=0):
    """concrete border wall panel"""
    def fn(c):
        cut(c, [(rect(-w / 2, -h, w / 2, 0), (206, 204, 196)), (rect(-w / 2 - 4, -h - 14, w / 2 + 4, -h + 8, 8), (184, 182, 174))], 7); [c.drawLine(-w / 2 + i * w / 2, -h, -w / 2 + i * w / 2, 0, P(Color=C(150, 148, 140), Style=ST, StrokeWidth=3)) for i in (0, 1, 2)]
        if graffiti: g = np.random.default_rng(graffiti); [c.drawCircle(float(g.uniform(-w * .38, w * .38)), float(g.uniform(-h * .85, -h * .2)), float(g.uniform(8, 24)), P(Color=C(*[(230, 80, 70), (60, 140, 190), (250, 200, 60), (90, 170, 100)][int(g.integers(4))]), Style=ST, StrokeWidth=7)) for _ in range(6)]
    return fn
def tower(c): cut(c, [(rect(-26, -230, 26, 0), (196, 194, 186)), (rect(-52, -310, 52, -226, 4), (214, 212, 204)), (rect(-60, -326, 60, -306, 3), (120, 118, 112))], 9); c.drawRect(R4(-44, -294, 44, -256), P(Color=C(70, 90, 110)))
def barrier(u, w=300):
    """red-white pole, u = 0 closed .. 1 up"""
    def fn(c):
        cut(c, [(rect(-w / 2 - 22, -84, -w / 2 + 14, 0, 4), (90, 94, 102))], 8); c.save(); c.translate(-w / 2, -66); c.rotate(-78 * u); cut(c, [(rect(0, -9, w, 9, 6), (250, 250, 246))], 8); [c.drawRect(R4(16 + i * 48, -9, 40 + i * 48, 9), P(Color=C(*RED))) for i in range(int((w - 20) / 48))]; c.restore()
    return fn
def hammerman(t, col, ph=0, fc=1): return lambda c: person(c, 0, 0, 86, col, 1.0, fc, "hair", -30 + 42 * math.sin(t * 9 + ph), t, ph, extra=lambda c, s: (c.save(), c.translate(s * .78, -s * 1.27 + s * .42 * math.sin(math.radians(-30 + 42 * math.sin(t * 9 + ph)))), cut(c, [(rect(-3, -s * .34, 3, s * .05), (150, 110, 70)), (rect(-s * .15, -s * .44, s * .15, -s * .28, 3), (80, 84, 92))], s * .06), c.restore()))
def woodpecker(t, ph=0):
    def fn(c): c.save(); c.translate(0, -8); c.rotate(14 * max(0, math.sin(t * 22 + ph))); cut(c, [(poly([(-46, -14), (-14, -34), (-10, -16)]), (40, 40, 44)), (oval(-26, -52, 22, -8), (46, 48, 54)), (circ(18, -58, 17), (240, 236, 226)), (poly([(4, -70), (18, -84), (34, -66)]), (214, 50, 40)), (poly([(32, -60), (64, -54), (32, -50)]), (120, 110, 90))], 7); c.drawCircle(22, -60, 3.6, P(Color=C(20, 20, 20))); [c.drawCircle(-10 + i * 9, -28, 3, P(Color=C(240, 240, 236))) for i in range(3)]; c.restore()
    return fn
CIV = [(190, 70, 60), (70, 106, 150), (96, 126, 86), (214, 150, 60), (120, 90, 140), (70, 120, 126), (150, 100, 70), (200, 120, 130)]
def civ(i, t, arm=None, fc=1, bob=.05, s=84): return lambda c: person(c, 0, 0, s, CIV[i % 8], 1.0, fc, ("hair", "bowler", "none", "lady", "hair", "cap")[i % 6], arm, t, i * 1.3, hatc=((96, 66, 44), (50, 46, 44), (0, 0, 0), (0, 0, 0), (220, 180, 90), (60, 70, 90))[i % 6], bob=bob)
def town(c, seed=5, n=700, name=None, step=430, col=(226, 206, 164), cols=None, keep=()):
    """paper town: base, streets, blocks"""
    c.drawRect(R4(-5200, -5200, 5200, 5200), P(Color=C(*col))); grid(c)
    for k in range(-9, 10): lane(c, [(k * step + step / 2, -3900), (k * step + step / 2, 3900)], 38); lane(c, [(-3900, k * step + step / 2), (3900, k * step + step / 2)], 38)
    e = 28; blocks(c, seed, n, (-3500, -3500, 3500, 3300), cols or [(206, 150, 106), (190, 170, 140), (214, 178, 128), (200, 120, 90)], list(keep) + [(k * step + step / 2 - e, -4000, k * step + step / 2 + e, 4000) for k in range(-9, 10)] + [(-4000, k * step + step / 2 - e, 4000, k * step + step / 2 + e) for k in range(-9, 10)])

def aurora(t, w=900, h=430, a=1.0):
    """curtains of northern lights standing behind a scene"""
    def fn(c):
        for j, (col, y0) in enumerate((((90, 255, 170), 0), ((110, 200, 255), -50), ((220, 130, 255), -100))):
            for i_ in range(181): i = i_ / 4; x = -w / 2 + i * w / 45; y = y0 - 40 + 36 * math.sin(i * .28 + t * 1.3 + j * 2) + 18 * math.sin(i * .61 - t * .9); l = h * (.5 + .3 * math.sin(i * .43 + t * 1.7 + j)); c.drawRect(R4(x, y - l, x + w / 180 + .6, y), P(Shader=skia.GradientShader.MakeLinear([skia.Point(0, y), skia.Point(0, y - l)], [C(*col, 150 * a), C(*col, 0)])))
    return fn
def jet3(s=95, kind="jet", col=(196, 200, 206), flag="us", t=0.0): return lambda c: plane(c, 0, 0, s, 0, 1.0, col, kind, flag, 0.0, t)
def gauge(v, lab="FUEL", r=110, col=RED):
    """round gauge on a stand, v 0..1"""
    def fn(c):
        cut(c, [(rect(-r * .3, -r * .3, r * .3, 0, 6), (80, 84, 92)), (circ(0, -r * 1.35, r), (250, 246, 232))], 11); c.save(); c.translate(0, -r * 1.35); c.drawArc(R4(-r * .75, -r * .75, r * .75, r * .75), 160, 220, False, P(Color=C(60, 66, 74), Style=ST, StrokeWidth=r * .1)); c.drawArc(R4(-r * .75, -r * .75, r * .75, r * .75), 160, 50, False, P(Color=C(*RED), Style=ST, StrokeWidth=r * .1)); txt(c, lab, 0, r * .48, r * .36, INK)
        an = math.radians(160 + 220 * v); c.drawLine(0, 0, math.cos(an) * r * .68, math.sin(an) * r * .68, P(Color=C(*col), Style=ST, StrokeWidth=r * .08, StrokeCap=RC)); c.drawCircle(0, 0, r * .1, P(Color=C(40, 40, 44))); c.restore()
    return fn
def compass_(t, r=120):
    def fn(c):
        cut(c, [(rect(-r * .3, -r * .3, r * .3, 0, 6), (120, 84, 56)), (circ(0, -r * 1.35, r), (232, 200, 120)), (circ(0, -r * 1.35, r * .84), (250, 246, 232))], 11); c.save(); c.translate(0, -r * 1.35); [txt(c, q, x * r * .64, y * r * .64, r * .3, INK) for q, x, y in (("N", 0, -1), ("S", 0, 1), ("E", 1, 0), ("W", -1, 0))]
        c.rotate(t * 520 + 60 * math.sin(t * 7)); c.drawPath(poly([(-r * .1, 0), (0, -r * .6), (r * .1, 0)]), P(Color=C(*RED))); c.drawPath(poly([(-r * .1, 0), (0, r * .6), (r * .1, 0)]), P(Color=C(60, 70, 84))); c.restore()
    return fn
def snowfield(c, col=(232, 236, 232)):
    c.drawRect(R4(-5200, -5200, 5200, 5200), P(Color=C(*col))); g = np.random.default_rng(4); [c.drawCircle(float(g.uniform(-4500, 4500)), float(g.uniform(-4500, 4500)), float(g.uniform(40, 190)), P(Color=C(204, 217, 224, 80))) for _ in range(260)]; grid(c)
def bigguy(t, arm=None, fc=1, s=128, col=(150, 110, 70)):
    """giant in a fur-trimmed parka with a beard"""
    def fn(c):
        person(c, 0, 0, s, col, 1.0, fc, "none", arm, t, 0, legs=(74, 66, 58), bob=.02); c.save(); c.scale(fc, 1); y = -s * 1.7; h = skia.Path(); h.addArc(R4(-s * .37, y - s * .38, s * .37, y + s * .4), 95, 265); c.drawPath(h, P(Color=C(120, 86, 54), Style=ST, StrokeWidth=s * .17)); c.drawPath(h, P(Color=C(240, 228, 204), Style=ST, StrokeWidth=s * .07)); c.drawPath(poly([(-s * .16, y + s * .06), (s * .3, y + s * .04), (s * .24, y + s * .4), (s * .04, y + s * .5), (-s * .12, y + s * .3)]), P(Color=C(96, 60, 36))); c.restore()
    return fn

def tank(t, col=(112, 122, 90), fc=1, mark=None):
    def fn(c): c.scale(fc, 1); cut(c, [(rect(-100, -36, 100, 0, 18), (70, 76, 60)), (poly([(-110, -62), (96, -62), (112, -34), (-104, -34)]), col), (poly([(-52, -100), (34, -100), (52, -62), (-62, -62)]), tuple(v * .9 for v in col)), (rect(40, -88, 150, -77, 4), tuple(v * .8 for v in col))], 9); [c.drawCircle(-78 + i * 39, -18, 14, P(Color=C(46, 50, 42))) for i in range(5)]; mark and c.drawPath(star(-10, -80, 13), P(Color=C(*mark)))
    return fn
def tent(col=(150, 146, 104), sign_=None): 
    def fn(c): cut(c, [(poly([(-150, 0), (0, -170), (150, 0)]), col), (poly([(-40, 0), (0, -110), (40, 0)]), (70, 66, 48))], 11); sign_ and txt(c, sign_, 0, -128, 26, (250, 246, 226))
    return fn
def parkedjet(col=(170, 176, 184), mark="su", fc=1):
    """fighter-bomber seen from the side on its wheels"""
    def fn(c): c.scale(fc, 1); cut(c, [(poly([(-150, -58), (-176, -132), (-140, -132), (-96, -66)]), tuple(v * .85 for v in col)), (poly([(-156, -62), (90, -72), (176, -44), (90, -30), (-150, -36)]), col), (poly([(30, -70), (56, -96), (92, -92), (108, -62)]), (150, 196, 214)), (poly([(-60, -44), (30, -44), (-30, -26), (-96, -26)]), tuple(v * .8 for v in col)), (circ(110, -12, 12), (40, 40, 44)), (circ(-70, -12, 12), (40, 40, 44)), (oval(-50, -28, 40, -12), (230, 226, 214))], 9); roundel(c, -118, -104, 13, mark)
    return fn
def dayboard(n, tot=5):
    def fn(c):
        cut(c, [(rect(-120, -60, -108, 0), (110, 80, 56)), (rect(108, -60, 120, 0), (110, 80, 56)), (rect(-190, -180, 190, -50, 10), (246, 238, 214))], 10); txt(c, "DAY", 0, -156, 34, (120, 50, 40))
        for i in range(tot): x = -140 + i * 70; c.drawRoundRect(R4(x - 28, -132, x + 28, -66), 8, 8, P(Color=C(*((70, 160, 96) if i < n else (214, 204, 178))))); txt(c, str(i + 1), x, -100, 46, (255, 255, 255) if i < n else (150, 140, 116))
    return fn

def ghost(fn, a): return lambda c: (c.saveLayerAlpha(None, int(255 * max(0, min(1, a)))), fn(c), c.restore())      # fades instead of shrinking
def jetliner(t=0.0, s=130, stripe=(70, 110, 170)):
    """civil jumbo from above: round nose, upper-deck hump, window rows, four engines, no roundels"""
    def fn(c):
        w = (238, 240, 242); g = (206, 210, 216)
        cut(c, [(poly([(s * .14, 0), (-s * .46, -s * .92), (-s * .66, -s * .92), (-s * .26, 0), (-s * .66, s * .92), (-s * .46, s * .92)]), g), (poly([(-s * .78, 0), (-s * 1.02, -s * .36), (-s * 1.14, -s * .36), (-s * 1.0, 0), (-s * 1.14, s * .36), (-s * 1.02, s * .36)]), g)] + [(rect(-s * .22 - k * .2 * s, sg * s * (.36 + .24 * k) - s * .055, s * .08 - k * .2 * s, sg * s * (.36 + .24 * k) + s * .055, s * .05), (150, 154, 162)) for k in (0, 1) for sg in (-1, 1)] + [(rect(-s * 1.05, -s * .125, s * 1.05, s * .125, s * .125), w)], s * .09, False)
        c.drawRoundRect(R4(s * .42, -s * .085, s * .93, s * .085), s * .085, s * .085, P(Color=C(222, 226, 232))); c.drawRoundRect(R4(s * .84, -s * .06, s * .93, s * .06), s * .02, s * .02, P(Color=C(60, 90, 120))); c.drawRect(R4(-s * .98, -s * .012, s * .4, s * .012), P(Color=C(*stripe)))
        for i in range(22):
            for sg in (-1, 1): c.drawCircle(-s * .86 + i * s * .075, sg * s * .078, s * .014, P(Color=C(90, 110, 134)))
    return fn
def torpedo(t, s=60):
    """seen from above in the water: grey body, white wake behind it (heading 0 = right)"""
    def fn(c):
        for i in range(7): u = i / 7; c.drawCircle(-s * (1.1 + 2.2 * u), math.sin(t * 9 + i * 2) * s * .1, s * (.14 + .12 * u), P(Color=C(236, 244, 248, 210 * (1 - u))))
        cut(c, [(rect(-s, -s * .16, s * .78, s * .16, s * .14), (92, 100, 112)), (poly([(-s * .95, -s * .16), (-s * 1.2, -s * .34), (-s * 1.2, s * .34), (-s * .95, s * .16)]), (70, 76, 88)), (rect(s * .5, -s * .16, s, s * .16, s * .16), (190, 60, 50))], s * .12, False)
    return fn
