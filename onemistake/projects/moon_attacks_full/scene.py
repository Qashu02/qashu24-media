"""One Mistake - The Moon Attacks (Thule 1960). The camera dives into the paper map; everything folds up out of it."""
import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from om3d import *
t_ = T; D = lambda v: v / QZ
lerp_c = lambda a, b, u: tuple(lerp(x, y, u) for x, y in zip(a, b)); NOWT = [0]
# visits: arrive, leave
V1 = (t_["greenland"] - .55, t_["alert"] - .30); V2 = (t_["lv3"] + .02, t_["l5"] - .12); V3 = (t_["newyork"] + .06, t_["so"] - .16); V4 = (t_["moon5"] + .02, t_["l6"] - .12); V5 = (t_["scary"] + .0, t_["l7"] - .12); V6 = (t_["radar7"] + .32, 999)
WI = (t_["whatif"] - .08, t_["anger"] - .02)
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
def g1(c):
    c.drawRect(R4(-5200, -5200, 5200, 5200), P(Color=C(234, 236, 228))); g = np.random.default_rng(4); [c.drawCircle(float(g.uniform(-4000, 4000)), float(g.uniform(-4000, 3000)), float(g.uniform(40, 190)), P(Color=C(206, 218, 224, 80))) for _ in range(190)]; grid(c)
    contour(c, -200, -1500, 1500, 9, 1); contour(c, 1900, -1100, 1000, 7, 2); contour(c, -2300, -900, 900, 6, 3); sea(c, [(-5200, 1200), (-2600, 1150), (-1500, 900), (-900, 1300), (100, 1250), (900, 1500), (2300, 1300), (5200, 1700), (5200, 5200), (-5200, 5200)])
    c.drawRect(R4(900, 560, 3300, 690), P(Color=C(104, 110, 118))); c.drawRect(R4(900, 560, 3300, 690), P(Color=C(250, 248, 240), Style=ST, StrokeWidth=8)); c.drawLine(960, 625, 3240, 625, P(Color=C(250, 248, 240), Style=ST, StrokeWidth=9, PathEffect=skia.DashPathEffect.Make([80, 60], 0))); serif(c, "RUNWAY", 1500, 540, 50)
    road(c, [(-3600, -120), (-1700, -230), (-900, -200), (0, -200), (900, -200), (1800, -420), (4000, -300)], 74); road(c, [(-3600, 420), (-1500, 330), (-600, 300), (300, 300), (1100, 300), (1700, 420), (4200, 900)], 84); road(c, [(260, 1220), (200, 900), (140, 620), (40, 420), (-60, 200), (-60, 0), (-60, -150), (-20, -330)], 96); lane(c, [(-900, -200), (-900, 300), (-1300, 800)]); lane(c, [(900, -200), (900, 300)]); lane(c, [(-1700, -230), (-2100, -1000)])
    c.drawCircle(-330, 560, 110, P(Color=C(104, 110, 118))); c.drawCircle(-330, 560, 92, P(Color=C(250, 214, 90), Style=ST, StrokeWidth=8)); txt(c, "H", -330, 560, 130, (250, 250, 250)); serif(c, "THULE", 320, 500, 50); serif(c, "BAFFIN BAY", 300, 1900, 110, (70, 92, 104)); serif(c, "GREENLAND ICE", 1300, -900, 90); blocks(c, 8, 60, (-1900, -160, -700, 260), [(190, 90, 70), (110, 130, 150), (214, 160, 90)], [(-960, -300, -840, 400)])
def floor(c, y0, y1):
    c.drawRect(R4(-1000, y0, 1000, y1), P(Color=C(66, 92, 104)))
    for i in range(-10, 10):
        for j in range(int(y0 // 100), int(y1 // 100) + 1):
            if (i + j) % 2 == 0: c.drawRect(RW(i * 100, j * 100, 100, 100), P(Color=C(78, 106, 118)))
def g2(c):
    c.drawRect(R4(-5200, -5200, 5200, 5200), P(Color=C(226, 206, 164))); grid(c); contour(c, -2600, -1500, 1700, 10, 5); contour(c, -900, -2300, 1000, 7, 6)
    for k in range(-7, 8):
        if abs(k) > 1: lane(c, [(k * 430, -3400), (k * 430, 3200)], 40)
        if abs(k * 430) > 700: lane(c, [(-3400, k * 430), (3400, k * 430)], 40)
    blocks(c, 9, 900, (-3300, -3300, 3300, 3100), [(206, 150, 106), (190, 170, 140), (214, 178, 128), (200, 120, 90)], [(-740, -900, 740, 960)] + [(k * 430 - 26, -4000, k * 430 + 26, 4000) for k in range(-7, 8)] + [(-4000, k * 430 - 26, 4000, k * 430 + 26) for k in range(-7, 8)])
    road(c, [(0, 3200), (0, 1500), (0, 780), (0, 600)], 110); road(c, [(-3400, 860), (-900, 860), (900, 860), (3400, 860)], 90); c.drawRect(R4(-600, -640, 616, 742), P(Color=C(60, 40, 20, 90)))
    c.save(); c.clipRect(R4(-600, -660, 600, 730)); floor(c, -800, 800); road(c, [(0, 800), (0, 380), (0, -30), (0, -330)], 130, (150, 48, 42)); c.drawCircle(-300, 520, 130, P(Color=C(236, 226, 196))); c.drawCircle(-300, 520, 116, P(Color=C(38, 58, 104))); c.drawPath(star(-300, 505, 62), P(Color=C(240, 200, 90))); txt(c, "NORAD", -300, 592, 44, (250, 250, 250)); c.restore()
    c.drawRect(R4(-600, -660, 600, 730), P(Color=C(74, 52, 40), Style=ST, StrokeWidth=20)); c.drawRect(R4(-600, -660, 600, 730), P(Color=C(*PAPER), Style=ST, StrokeWidth=5)); serif(c, "COLORADO SPRINGS", 0, 1060, 84)
def g3(c):
    c.drawRect(R4(-5200, -5200, 5200, 5200), P(Color=C(176, 190, 146))); g = np.random.default_rng(6); [c.drawCircle(float(g.uniform(-4000, 4000)), float(g.uniform(-4000, 3000)), float(g.uniform(20, 120)), P(Color=C(136, 162, 116, 90))) for _ in range(330)]; grid(c); contour(c, 0, -1300, 1700, 11, 7); contour(c, -2200, -300, 900, 7, 8)
    sea(c, [(5200, -100), (2600, 60), (1300, 60), (520, 150), (300, 230), (300, 360), (120, 440), (20, 560), (110, 720), (-100, 1000), (-900, 1250), (-2200, 1200), (-5200, 1500), (-5200, 5200), (5200, 5200)], (120, 164, 186))
    for i in range(46): x, y = float(g.uniform(200, 2400)), float(g.uniform(420, 2300)); c.drawLine(x, y, x + 60, y, P(Color=C(226, 238, 240, 170), Style=ST, StrokeWidth=5, StrokeCap=RC))
    road(c, [(-3000, 900), (-1200, 960), (-420, 820), (-320, 560), (-220, 380), (-250, 200), (-120, 60), (-120, -130), (160, -210), (700, -230), (1500, -160), (3600, -420)], 88); road(c, [(-120, -130), (-500, -230), (-1200, -200), (-3400, -500)], 66); lane(c, [(-1200, -200), (-1300, 400), (-1200, 960)]); blocks(c, 12, 70, (-1500, -120, -640, 700), [(196, 62, 50), (232, 178, 70), (236, 232, 222)], []); serif(c, "NORWAY", -900, -560, 96); serif(c, "FJORD", 620, 900, 90, (60, 86, 104))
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
def bigscreen(t, t0=0):
    def fn(c):
        cut(c, [(rect(-330, -40, -290, 0), (70, 74, 82)), (rect(290, -40, 330, 0), (70, 74, 82)), (rect(-440, -470, 440, -34, 18), (52, 56, 64))], 12); r = R4(-420, -452, 420, -54); c.drawRect(r, P(Color=C(8, 38, 26))); c.save(); c.clipRect(r)
        for i in range(-4, 5): c.drawLine(i * 100, -460, i * 100, -50, P(Color=C(80, 220, 130, 60), Style=ST, StrokeWidth=2))
        for i in range(5): c.drawLine(-430, -70 - i * 90, 430, -70 - i * 90, P(Color=C(80, 220, 130, 60), Style=ST, StrokeWidth=2))
        def blob(key, x, y, k, col):
            b = {"us": (-1900, -1500, -520, -700), "su": (300, -2500, 2000, -950)}[key]; c.save(); c.translate(x, y); c.scale(k, k); c.translate(-(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2); c.clipRect(R4(b[0] - 300, b[1] - 300, b[2] + 300, b[3] + 300)); c.drawPath(REG[key], P(Color=C(*col, 90))); c.drawPath(REG[key], P(Color=C(*col), Style=ST, StrokeWidth=9)); c.restore()
        blob("us", -270, -170, .19, (110, 255, 160)); blob("su", 240, -300, .19, (255, 110, 90))
        for i in range(6):
            e = clamp((t - t0 - .55 - i * .1) / 1.5); x0, y0 = 130 + i * 40, -280 - (i % 3) * 34; x1, y1 = -340 + i * 34, -150 - (i % 2) * 36; q = skia.Path(); q.moveTo(x0, y0); q.quadTo((x0 + x1) / 2, -470 + i * 12, x1, y1)
            if e > 0: pm = skia.PathMeasure(q, False); s = skia.Path(); pm.getSegment(0, pm.getLength() * e, s, True); c.drawPath(s, P(Color=C(255, 80, 60), Style=ST, StrokeWidth=6)); h, _ = pm.getPosTan(pm.getLength() * e); c.drawCircle(h.x(), h.y(), 11, P(Color=C(255, 210, 90)))
        c.restore()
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
def moonrise(t):
    def fn(c): c.save(); c.clipRect(R4(-400, -760, 400, 0)); u = ease((t - t_["rising"] + .1) / 1.35); moon(c, 0, lerp(180, -405, u), 172, 1.0, "smug" if t < t_["moon"] - .05 else "happy", t); c.restore()
    return fn
def tree(c): cut(c, [(rect(-7, -30, 7, 0), (96, 66, 44)), (poly([(-44, -24), (0, -96), (44, -24)]), (46, 96, 74)), (poly([(-34, -66), (0, -128), (34, -66)]), (58, 112, 86))], 8)
def sheep(c): c.scale(1.45, 1.45); cut(c, [(rect(-24, -20, -16, 0), INK), (rect(12, -20, 20, 0), INK), (circ(-16, -34, 17), (250, 248, 240)), (circ(4, -38, 20), (250, 248, 240)), (circ(20, -32, 15), (250, 248, 240)), (oval(26, -52, 48, -28), (50, 46, 46))], 7); c.drawCircle(40, -42, 2.6, P(Color=C(255, 255, 255)))
def boat(t): return lambda c: (c.rotate(4 * math.sin(t * 3)), cut(c, [(poly([(-60, -26), (62, -26), (40, 0), (-44, 0)]), (190, 66, 52)), (rect(-4, -120, 3, -26), (110, 80, 56)), (poly([(6, -116), (6, -36), (58, -40)]), (250, 246, 232))], 8))

# ------------------------------------------------ New York
def g4(c):
    c.drawRect(R4(-5200, -5200, 5200, 5200), P(Color=C(228, 212, 176))); grid(c)
    for k in range(-9, 10):
        if abs(k) > 0: lane(c, [(k * 330, -3600), (k * 330, 3400)], 38)
        lane(c, [(-3400, k * 380 + 130), (3400, k * 380 + 130)], 38)
    blocks(c, 14, 1100, (-3200, -3400, 3300, 3200), [(200, 150, 110), (184, 176, 164), (214, 184, 140), (176, 120, 96), (150, 160, 168)], [(-600, -700, 640, 760)] + [(k * 330 - 24, -4000, k * 330 + 24, 4000) for k in range(-9, 10)] + [(-4000, k * 380 + 106, 4000, k * 380 + 154) for k in range(-9, 10)])
    sea(c, [(1250, -5200), (1050, -2200), (820, -900), (760, 0), (800, 900), (1000, 1900), (1300, 5200), (5200, 5200), (5200, -5200)]); sea(c, [(-1500, -5200), (-1350, -2000), (-1500, 200), (-1300, 1800), (-1700, 5200), (-5200, 5200), (-5200, -5200)]); serif(c, "EAST RIVER", 1500, 300, 80, (70, 92, 104), rot=86); serif(c, "HUDSON", -1750, 200, 80, (70, 92, 104), rot=-86)
    c.drawRect(R4(-600, -690, 640, 730), P(Color=C(214, 206, 186))); road(c, [(-3400, 300), (-900, 300), (0, 300), (740, 300)], 104); road(c, [(-420, 3400), (-420, 1200), (-420, 300), (-420, -400), (-420, -3400)], 92); c.drawRect(R4(-300, -140, 620, 180), P(Color=C(226, 218, 196))); c.drawCircle(150, 40, 84, P(Color=C(150, 190, 206))); c.drawCircle(150, 40, 84, P(Color=C(*PAPER), Style=ST, StrokeWidth=10))
    for i in range(7): c.drawRect(RW(-60 + i * 22, 246, 13, 108), P(Color=C(250, 248, 240)))
    serif(c, "NEW YORK", -30, 560, 92)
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
def boss(t):
    """the Soviet leader as a labelled paper figure (no likeness): hat, grey coat, waving"""
    def fn(c): person(c, 0, 0, 96, (112, 116, 124), 1.0, 1, "bowler", -52 + 26 * math.sin(t * 9), t, 0, bob=.05, hatc=(70, 66, 64)); c.drawPath(star(-12, -108, 11), P(Color=C(240, 200, 60)))
    return fn
def items_ny(t, side):
    NOWT[0] = t; a, z = V3[0] - .34, V3[1] + .1; f = lambda d: pop(t, a + d, z); it = []
    B = [(-470, 560, 150, 330, (150, 120, 104), 3, 8), (-280, 600, 160, 470, (176, 164, 150), 3, 11), (-90, 620, 130, 380, (120, 130, 146), 3, 9), (330, 610, 170, 440, (190, 150, 116), 3, 10), (510, 560, 140, 300, (150, 156, 162), 3, 7), (-560, 260, 140, 250, (196, 130, 96), 3, 6), (-560, -10, 150, 200, (170, 160, 146), 3, 5)]
    if side == "back":
        for i, (x, y, w, h, col, nx, ny) in enumerate(B): it.append(Box(x, y, w, h, 90, glass(col, nx, ny), tuple(min(255, v * 1.2) for v in col), tuple(v * .72 for v in col), f(i * .05)))
        it.append(Box(120, 330, 210, 420, 60, glass((70, 120, 134), 6, 14, (210, 236, 236)), (226, 230, 228), (214, 216, 210), f(.2))); it.append(Box(400, 300, 260, 100, 120, front_face((214, 210, 198), "UNITED NATIONS", 5), (238, 236, 228), (180, 176, 164), f(.26)))
        it += [Cut(x, 150, 220, 210, pole(fl, t), f=f(.3 + i * .05)) for i, (x, fl) in enumerate(((-150, "us"), (-40, "gb"), (360, "fr"), (470, "su")))]
    else:
        it.append(Cut(lerp(-620, 420, clamp((t - a - .2) / 3.2)), -322, 190, 110, taxi(t), f=f(.32))); it.append(Cut(lerp(760, -120, clamp((t - a - .5) / 3.6)), -262, 190, 110, lambda c: (c.scale(-1, 1), taxi(t + .4)(c)), f=f(.4)))
        it.append(Cut(150, -170, 210, 270, boss(t), f=f(.44))); it.append(Cut(310, -210, 330, 130, label("KHRUSHCHEV"), f=f(.6))); it += [Cut(x, -440, 130, 200, lambda c, i=i: person(c, 0, 0, 78, ((70, 90, 130), (150, 80, 70))[i % 2], 1.0, 1 if i else -1, ("bowler", "lady")[i % 2], None, t, i, bob=.05), f=f(.5 + i * .06)) for i, x in enumerate((-230, 60))]
    return it
# ------------------------------------------------ Thule, twice
def sign(lines, col, w=250):
    def fn(c): cut(c, [(rect(-w * .3 - 6, -80, -w * .3 + 6, 0), (110, 80, 56)), (rect(w * .3 - 6, -80, w * .3 + 6, 0), (110, 80, 56)), (rect(-w / 2, -76 - 52 * len(lines), w / 2, -66, 10), col)], 10); [(lambda f_: c.drawString(q, -f_.measureText(q) / 2, -76 - 52 * (len(lines) - 1 - i) - 8, f_, P(Color=C(255, 255, 255))))(fit(q, 50, w * .88)) for i, q in enumerate(lines)]
    return fn
def moonup(t, t0, dur, r=172, top=-405, flag=None, moods=(("smug", 0),)):
    def fn(c):
        c.save(); c.clipRect(R4(-420, -800, 420, 0)); u = ease((t - t0) / dur); ex_ = [m for m, a in moods if t >= a] or [moods[0][0]]; y = lerp(r * 1.05, top, u) + (6 * math.sin(t * 3) if u >= 1 else 0); moon(c, 0, y, r, 1.0, ex_[-1], t)
        if flag and t > flag: e = clamp(upop(t - flag), 0, 1.15); c.translate(r * .86, y + r * .3); c.rotate(12 * math.sin((t - flag) * 9)); c.scale(e, e); cut(c, [(rect(-4, -190, 4, 10), (110, 80, 56)), (poly([(4, -190), (124, -176), (116, -104), (4, -112)]), (252, 252, 250))], 9)
        c.restore()
    return fn
def items_thule(t, side):
    last = t > V5[1]; vis = V6 if last else V1; a, z = vis[0] - .36, vis[1] + .1; f = lambda d: pop(t, a + d, z); alarm = (not last) and t > t_["screams"] - .05; hot = .5 + .5 * math.sin(t * 16) if alarm else 0; it = []
    if side == "back":
        it.append(Cut(0, 660, 1000, 330, mountains(980, 300, [(150, 172, 194), (172, 192, 210), (132, 156, 182)], 7), f=f(0)))
        if last: it.append(Cut(150, 700, 640, 800, moonup(t, t_["ignore"] + .1, 1.5, 150, -430, t_["unarmed"] - .1, (("smug", 0), ("happy", t_["rises"] - .1))), f=f(.05), thick=0, shadow=0))
        for i, x in enumerate((-335, 0, 335)): it.append(Cut(x, 330, 300, 270, screen_radar(hot), f=f(.16 + i * .1)))
        it.append(Box(-300, 60, 230, 120, 90, front_face((70, 110, 150), "RADAR CONTROL", 4), (238, 244, 248), (50, 84, 120), f(.3))); it.append(Cut(330, 60, 180, 200, radome, f=f(.36))); it.append(Cut(120, 40, 230, 240, usflag(t), f=f(.42)))
    else:
        it.append(Box(-350, -130, 170, 92, 80, front_face((190, 66, 52), None, 3), (240, 246, 250), (150, 46, 38), f(.4))); it.append(Box(380, -120, 160, 86, 76, front_face((214, 150, 60), None, 2), (240, 246, 250), (170, 112, 40), f(.46)))
        if not last:
            it.append(Cut(lerp(-420, 420, clamp((t - a - .3) / 5.0)), -322, 220, 110, truck(t), f=f(.5)))
            for i, (x, y, fc, col) in enumerate(((110, -165, -1, (196, 120, 50)), (215, -215, -1, (74, 106, 140)), (-200, -450, 1, (190, 66, 52)), (-40, -420, 1, (96, 120, 84)))): run = 26 * math.sin(t * 5 + i * 2) if alarm else 0; it.append(Cut(x + run, y, 150, 200, parka(col, (-48 + 22 * math.sin(t * 14 + i)) if alarm else None, fc, t if alarm else 0, i), f=f(.55 + i * .07)))
        else:
            it.append(Cut(-60, -330, 300, 220, sign(["IGNORE", "THE MOON"], (40, 120, 60), 270), f=pop(t, t_["ignore"] - .25))); it += [Cut(x, y, 150, 200, parka(col, arm, fc, 0, i), f=f(.55 + i * .07)) for i, (x, y, fc, col, arm) in enumerate(((-255, -300, 1, (190, 66, 52), -20), (130, -260, -1, (74, 106, 140), None)))]
        it.append(Cut(270, -440, 230, 130, bear(t), f=f(.8)))
    return it
# ------------------------------------------------ the war room, twice
def slemon(t):
    def fn(c):
        person(c, 0, 0, 100, (60, 84, 130), 1.0, 1, "cap", 8, t, 0, hatc=(40, 56, 92)); c.save(); c.translate(82, -112); cut(c, [(rect(-15, -26, 15, 6, 4), (250, 248, 240))], 6); c.drawArc(R4(8, -22, 26, 0), -90, 180, False, P(Color=C(250, 248, 240), Style=ST, StrokeWidth=5))
        for i in range(2): q = (t * .8 + i * .5) % 1; c.drawCircle(-4 + 8 * i + 4 * math.sin(t * 4 + i), -36 - 34 * q, 6 + 5 * q, P(Color=C(255, 255, 255, 150 * (1 - q))))
        c.restore()
    return fn
def machine(t):
    """the computer with its scary number; the question knocks it over"""
    def fn(c):
        e = t - t_["beat"]; fall = 0 if e < 0 else 78 * (1 - math.exp(-5 * e) * math.cos(9 * e)); sh = 3 * math.sin(t * 50) if e < 0 else 0; c.translate(60 if fall else 0, 0); c.rotate(min(86, fall)); c.translate(-60 if fall else 0, 0); c.translate(sh, 0)
        cut(c, [(rect(-190, -330, 190, 0, 14), (176, 186, 192)), (rect(-160, -304, 160, -140, 8), (30, 24, 24))], 12); f = skia.Font(CONDF, 128); s_ = "99.9%" if e < 0 else "OOPS"; c.drawString(s_, -f.measureText(s_) / 2, -176, f, P(Color=C(255, 90, 70)))
        for i in range(7): on = math.sin(t * 12 + i * 1.9) > 0; c.drawCircle(-138 + i * 46, -92, 14, P(Color=C(*((255, 90, 70) if on else (250, 214, 90)))))
        c.drawRect(R4(-120, -54, 120, -40), P(Color=C(60, 66, 74)))
    return fn
def qmark(t):
    def fn(c):
        e = t - t_["q6"]; f = skia.Font(CONDF, 330); w = f.measureText("?"); hop = abs(math.sin(e * 7)) * 34 if 0 < e and t < t_["beat"] else 0; c.translate(0, -hop - 10); b = skia.TextBlob("?", f); 
        for cc, sw in ((PAPER, 34), ((40, 120, 60), 12)): c.drawString("?", -w / 2, 0, f, P(Color=C(*cc), Style=ST, StrokeWidth=sw, StrokeJoin=RJ))
        c.drawString("?", -w / 2, 0, f, P(Color=C(60, 170, 90)))
    return fn
def items_room(t, side):
    NOWT[0] = t; last = t > V3[0]; vis = V5 if last else V2; a, z = vis[0] - .34, vis[1] + .1; f = lambda d: pop(t, a + d, z); it = []; calm = (not last) and t > t_["air"] - .15
    for i, (x, y, w, h, col) in enumerate(((-760, 420, 150, 150, (196, 120, 84)), (-790, 150, 170, 110, (214, 178, 128)), (780, 380, 170, 170, (186, 150, 110)), (770, 120, 150, 120, (200, 110, 84)), (-300, 900, 200, 160, (214, 178, 128)), (60, 930, 170, 210, (196, 120, 84)), (380, 900, 190, 150, (186, 150, 110)))):
        if side == "back": it.append(Box(x, y, w, h, 110, front_face(col, None, 3), tuple(min(255, v * 1.14) for v in col), tuple(v * .75 for v in col), f(.02 + i * .04)))
    if side == "back":
        it.append(Cut(0, 520, 900, 480, bigscreen(t, V2[0] - .1 if not last else 0), f=f(0))); it += [Box(x, 300, 150, 270, 100, cabinet, (206, 214, 218), (120, 130, 138), f(.12 + i * .06)) for i, x in enumerate((-420, 420))]
        for i, x in enumerate((-215, 215)): it.append(Cut(x, 190, 150, 220, officer((86, 104, 132), None if calm or last else -44 + 26 * math.sin(t * 13 + i), 1 if x < 0 else -1, 0 if calm else t, i, "phones"), f=f(.26 + i * .06))); it.append(Box(x, 70, 240, 84, 70, desk, (140, 158, 168), (70, 88, 98), f(.2 + i * .06)))
    elif not last:
        for i, (x, y, col, fc) in enumerate(((-340, -140, (70, 92, 70), 1), (330, -170, (120, 60, 54), -1), (-330, -440, (92, 76, 60), 1), (350, -470, (74, 92, 74), -1))): run = 0 if calm else 40 * math.sin(t * 4.2 + i * 1.7); it.append(Cut(x + run, y, 170, 230, officer(col, None if calm else -46 + 28 * math.sin(t * 15 + i * 2), fc, 0 if calm else t, i * 1.3), f=f(.3 + i * .07)))
        it.append(Box(190, -300, 190, 90, 90, desk, (140, 158, 168), (70, 88, 98), f(.3))); it.append(Cut(190, -262, 210, 190, lambda c: (c.translate(0, -90), phone(c, 0, 0, 66, t - a, 1.0, ringing=not calm)), f=f(.42), shadow=.4, key=-301)); it.append(Cut(-440, -300, 210, 170, siren(t if not calm else 0), f=f(.44)))
        it.append(Cut(-30, -330, 230, 270, slemon(t), f=pop(t, t_["air"] - .1, z)))
    else:
        it.append(Cut(40, -150, 480, 420, machine(t), f=pop(t, V5[0] + .02, z))); it.append(Cut(lerp(-280, -130, ease((t - t_["beat"] + .24) / .24)), -330, 260, 380, qmark(t), f=pop(t, t_["but"] + .1, z)))
        it += [Cut(x, y, 170, 230, officer(col, -40 if t > t_["beat"] else None, fc, t if t > t_["beat"] else 0, i), f=f(.3 + i * .07)) for i, (x, y, col, fc) in enumerate(((-380, -120, (70, 92, 70), 1), (400, -420, (120, 60, 54), -1)))]
    return it
def items_no(t, side):
    a, z = V4[0] - .36, V4[1] + .1; f = lambda d: pop(t, a + d, z, dn=.2); it = []
    if side == "back":
        it.append(Cut(40, 690, 640, 800, moonup(t, V4[0] + .02, 1.25, 176, -410, None, (("smug", 0), ("happy", t_["norway"] - .1))), f=f(.05), thick=0, shadow=0)); it.append(Cut(0, 560, 1000, 330, mountains(980, 290, [(66, 92, 116), (82, 110, 134), (58, 82, 106)], 5), f=f(0))); it.append(Cut(-40, 400, 1000, 220, mountains(1000, 190, [(62, 112, 98), (78, 130, 112)], 9, (120, 164, 140), 6), f=f(.05)))
        for i, (x, col) in enumerate(((-370, (196, 62, 50)), (150, (232, 178, 70)), (350, (236, 232, 222)))): it.append(Box(x, 60 + 30 * (i % 2), 150, 96, 80, front_face(col, None, 2), (86, 72, 70), tuple(v * .75 for v in col), f(.12 + i * .05)))
        it += [Cut(x, y, 100, 140, tree, f=f(.16 + i * .04)) for i, (x, y) in enumerate(((-230, 250), (20, 280), (250, 260), (460, 200)))]
    else:
        it.append(Box(-390, -150, 160, 100, 80, front_face((196, 62, 50), None, 2), (86, 72, 70), (150, 44, 38), f(.2))); it += [Cut(x, y, 100, 140, tree, f=f(.24 + i * .04)) for i, (x, y) in enumerate(((60, -120), (-450, -470), (190, -150)))]
        it += [Cut(x, y, 160, 110, sheep, f=f(.28 + i * .05)) for i, (x, y) in enumerate(((-420, -330), (-60, -470), (-190, -560)))]; it.append(Cut(300 + 20 * math.sin(t), -470, 150, 140, boat(t), f=f(.3)))
        it.append(Cut(-120, -250, 170, 230, lambda c: person(c, 0, 0, 92, (190, 90, 60), 1.0, 1, "hair", -46, t, 0, hatc=(220, 180, 90), bob=.03), f=f(.32))); it.append(Cut(30, -330, 170, 230, lambda c: person(c, 0, 0, 86, (70, 100, 150), 1.0, 1, "lady", -44, t, 1.4, bob=.05), f=f(.36)))
    return it
# ------------------------------------------------ the big map
TH, CO, NY, NO, MO = PL["Thule"], PL["Colorado"], PL["NewYork"], PL["Norway"], PL["Moscow"]
STOPS = [dict(at=TH, ground=g1, items=items_thule, haze=(222, 226, 222)), dict(at=CO, ground=g2, items=items_room, haze=(226, 208, 170)), dict(at=NO, ground=g3, items=items_no, haze=(196, 204, 176)), dict(at=NY, ground=g4, items=items_ny, haze=(226, 212, 182))]
FLAGS = [("us", "us", -1, 999, (-2303, -1500, -400, -560)), ("su", "su", -1, 999, (300, -2700, 2300, -900)), ("gl", "dk", -1, 999), ("no", "no", -1, 999, (662, -1966, 1171, -1379))]
HK = (-1, t_["l2"] + .25)
FACES = {"us": ("USface", WI[0], WI[1] + .1, [(-1, "scared", (.5, -.5))]), "su": ("SUface", .02, WI[1] + .1, [(-1, "smug", (-.5, -.2)), (t_["attacker"], "shocked", (-.6, -.3)), (WI[0], "scared", (-.6, -.2))])}
MOONAT = (330, -1640)
def mapitems(t):
    if t < HK[1] + .3: return [Cut(MOONAT[0], -MOONAT[1], 1200, 1100, lambda c: moon(c, 0, -400, 370, 1.0, "smug" if t < t_["moon1"] + .5 else "happy", t), f=pop(t, t_["moon1"] - .16, HK[1] + .2, d=.5), thick=16)]
    return []
def arc_missile(c, cam, a, b, u, hgt, s, back=False):
    P3 = lambda q: v3(lerp(a[0], b[0], q), -lerp(a[1], b[1], q), 4 * hgt * q * (1 - q)); n = 26; pts = [cam.pt(P3(u * i / n))[:2] for i in range(n + 1)]; sh = [cam.pt(v3(lerp(a[0], b[0], u * i / n), -lerp(a[1], b[1], u * i / n), 0))[:2] for i in range(n + 1)]
    c.drawPath(poly(sh, False), P(Color=C(40, 20, 8, 70), Style=ST, StrokeWidth=9 * Z, StrokeCap=RC, MaskFilter=blurp(3 * Z))); c.drawPath(poly(pts, False), P(Color=C(*PAPER, 230), Style=ST, StrokeWidth=9 * Z, StrokeCap=RC)); c.drawPath(poly(pts, False), P(Color=C(214, 40, 34), Style=ST, StrokeWidth=5 * Z, PathEffect=skia.DashPathEffect.Make([20 * Z, 13 * Z], 0)))
    x, y = pts[-1]; x0, y0 = pts[-3]; missile(c, x, y, s * Z, math.degrees(math.atan2(y - y0, x - x0)), 1.0, t=u * 9)
def overmap(c, t, cam, al):
    if .3 < t < t_["moon1"] - .05:
        for i, (dx, dy, tx, ty) in enumerate(((0, 0, -1350, -1050), (160, 150, -1050, -900), (-120, -170, -1600, -1150), (260, 40, -800, -960), (40, 270, -1250, -800))): u = clamp((t - .35 - i * .22) / 4.4) ** .9 * .86; u > .01 and arc_missile(c, cam, (MO[0] + dx, MO[1] + dy), (tx, ty), u, 520, 46)
    if WI[0] - .1 < t < WI[1] + .5:
        for i, (a, b) in enumerate((((-1250, -1100), (1300, -1300)), ((1250, -1250), (-1300, -950)), ((-1000, -950), (1000, -1150)), ((1500, -1400), (-950, -1050)), ((-1500, -1000), (1650, -1200)), ((1100, -1100), (-1550, -1100)))): u = clamp((t - WI[0] - i * .1) / 2.1); u > .01 and arc_missile(c, cam, a, b, u * .96, 460 + i * 30, 50)
def ROUTES(c, t, al):
    for p, a, b in RT_:
        if a < t < b + .3: u = ease((t - a) / (b - a)); dotted(c, p, u, (214, 40, 34), 15, 52, al); x, y = pos_on(p, u); rings(c, x, y, .5 + t % 1, .9, (214, 40, 34))
RT_ = [(route_path([TH, CO], .12), V1[1] + .1, V2[0]), (route_path([CO, NY], -.2), V2[1] + .1, V3[0]), (route_path([NY, NO], .16), V3[1] + .1, V4[0])]
def over(c, t, cam, j):
    if j == 0 and (V1[0] + .7 < t < V1[1] - .1):
        al = t > t_["screams"] - .1
        for i, x in enumerate((-335, 0, 335)):
            sx, sy, _ = cam.pt(v3(x, 330, 250))
            for k in range(3): q = ((t * (1.5 if al else .8) + k / 3 + i * .13) % 1); r = (40 + 190 * q) * Z; pth = skia.Path(); pth.addArc(R4(sx - r, sy - r * .8, sx + r, sy + r * .8), 215, 110); c.drawPath(pth, P(Color=C(*((235, 60, 44) if al else (60, 130, 190)), 230 * (1 - q)), Style=ST, StrokeWidth=9 * Z, StrokeCap=RC))
    if j == 1 and t_["question"] - .1 < t < V2[1]:
        x, y, _ = cam.pt(v3(40, -330, 262)); bubble(c, x, y, W * .5, ["WHERE IS", "KHRUSHCHEV?"], clamp(upop(t - t_["question"] + .1), 0, 1.1), -1)
    if j == 1 and 0 < t - t_["beat"] < 2.2 and V5[0] < t < V5[1]: x, y, _ = cam.pt(v3(60, -150, 60)); blast(c, x, y, 120 * Z, t - t_["beat"], .8)
    if j == 3 and t_["nobody"] - .1 < t < V3[1]: x, y, _ = cam.pt(v3(170, -170, 262)); bubble(c, x, y, W * .4, ["HELLO!"], clamp(upop(t - t_["nobody"] + .1), 0, 1.1), 1)
def hud(c, t):
    lv = 5 if t > t_["lv5"] - .05 else 4 if t > t_["lv4"] - .05 else 3
    if V2[0] - .1 < t < t_["computer"] - .05: e = t - t_[f"lv{lv}"] + .05; board(c, [("ALERT LEVEL", lv, True, e)], .13, 130, (240, 80, 60) if lv == 5 else (255, 160, 40) if lv == 4 else GOLD)
    if t_["computer"] - .05 <= t < t_["l4"] + .1: v = min(99.9, 99.9 * ease((t - t_["pct"] + .25) / 1.0)); board(c, [("SOVIET ATTACK", f"{v:.1f}%", True, 1)], .13, 116, (240, 80, 60))
pose = lambda st, dx, dy, d, yaw, pit, z: (st[0] + D(dx), st[1] + D(dy), D(d), yaw, pit, z)
def hop(a, b, t0, t1, h=2700, dx=0, dy=0): return ((t0 + t1) / 2 + .02, (a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, h, 0, 70, 0)
hk = lambda t, dx, d, yaw, pit: (t, dx, -1430, d, yaw, pit, 0)
CAMZ = [hk(-.01, 760, 3150, -7, 60), hk(t_["attack"], 640, 2900, 4, 56), hk(t_["moon1"] - .12, 420, 2700, 7, 53), (t_["l2"] + .02, 330, -1520, 2350, 9, 50, 0),
        (V1[0] + .1, *pose(TH, 0, -10, 2050, -8, 43, 40)), (t_["sky"], *pose(TH, 0, -30, 1800, 7, 36, 60)), (t_["screams"], *pose(TH, -20, -30, 1760, 10, 35, 60)), (V1[1], *pose(TH, 0, -60, 1620, -7, 34, 90)), hop(TH, CO, V1[1], V2[0], 2700, 0, 60),
        (V2[0] + .1, *pose(CO, 0, 0, 2080, -4, 43, 60)), (t_["pct"], *pose(CO, 0, -40, 1800, 7, 35, 110)), (t_["colorado"] + .1, *pose(CO, 0, -20, 1860, 11, 37, 90)), (t_["war"], *pose(CO, 0, 40, 1760, -7, 36, 125)), (t_["calm"], *pose(CO, -10, 200, 1180, -10, 27, 120)), (t_["khr"], *pose(CO, 10, 190, 1080, 8, 25, 140)), (V2[1], *pose(CO, 10, 190, 1060, 10, 25, 140)), hop(CO, NY, V2[1], V3[0], 2100),
        (V3[0] + .12, *pose(NY, 0, 0, 2150, 5, 40, 90)), (t_["nobody"], *pose(NY, 40, 20, 1650, -7, 31, 130)), (V3[1], *pose(NY, 80, 60, 1420, -11, 28, 140)), hop(NY, NO, V3[1], V4[0], 2700, 100, -160),
        (V4[0] + .14, *pose(NO, 0, 0, 2120, -3, 42, 40)), (V4[1], *pose(NO, 0, -95, 1820, 8, 31, 160)), (WI[0] + .5, 110, -1330, 3650, 4, 60, 0), (WI[1] - .1, 60, -1330, 3450, -4, 57, 0),
        (V5[0] + .12, *pose(CO, 60, 60, 1750, -6, 36, 110)), (t_["q6"], *pose(CO, 20, 100, 1560, 7, 31, 130)), (V5[1], *pose(CO, 30, 100, 1500, 10, 31, 130)), hop(CO, TH, V5[1], V6[0], 2300, 0, 60),
        (V6[0] + .12, *pose(TH, 0, 0, 2000, -5, 40, 60)), (t_["and7"], *pose(TH, 20, -40, 1820, 6, 33, 130)), (DUR - .2, *pose(TH, 70, -120, 1620, 9, 29, 210)), (99, *pose(TH, 70, -120, 1600, 9, 29, 210))]
WASHES = [WI]
HUD = [("SOVIET ATTACK?!", .15, t_["attacker"] - .2, .13, 122, WH, RED), ("OCTOBER 1960", t_["l2"] + .05, V1[0] - .1, .13, 116, INK, GOLD), ("THULE, GREENLAND", V1[0] - .1, t_["screams"] - .1, .13, 104, INK, GOLD), ("MISSILES!", t_["screams"] - .1, V1[1] + .15, .13, 140, WH, RED),
       ("IS THIS WAR?", t_["war"] - .35, t_["air"] - .1, .13, 128, WH, RED), ("NORAD, COLORADO", t_["l4"] + .1, t_["war"] - .35, .13, 104, INK, GOLD), ("AIR MARSHAL ROY SLEMON", t_["air"] - .1, V2[1] + .1, .13, 88, INK, GOLD),
       ("NEW YORK, AT THE U.N.", V3[0] - .3, t_["nobody"] - .1, .13, 100, INK, GOLD), ("NOBODY BOMBS THEIR BOSS", t_["nobody"] - .1, V3[1] + .15, .13, 88, WH, RED), ("SO WHAT WAS IT?", V3[1] + .15, t_["moon5"] - .05, .13, 116, INK, GOLD),
       ("A SCARY NUMBER", t_["anger"] + .1, t_["but"] - .05, .13, 116, WH, RED), ("ONE SIMPLE QUESTION", t_["but"] - .05, t_["beat"] - .02, .13, 104, WH, (40, 120, 60)), ("THE RADAR LEARNS", V5[1] + .2, t_["and7"] - .1, .13, 108, INK, GOLD), ("STILL RISING...", t_["and7"] - .1, t_["unarmed"] - .06, .13, 112, INK, GOLD)]
STAMPS = [("IT'S THE MOON!", t_["moon1"] - .1, t_["l2"] - .02, .12, 140, GOLD, -5), ("THE MOON!", t_["moon5"] - .05, V4[1] + .1, .105, 150, GOLD, -5), ("WHAT IF?", WI[0], WI[1], .13, 160, WH, -6), ("QUESTION WINS!", t_["beat"] - .02, V5[1] + .1, .12, 130, GOLD, 4), ("UNARMED", t_["unarmed"] - .06, 999, .11, 150, GOLD, -4)]
runzoom(globals())
