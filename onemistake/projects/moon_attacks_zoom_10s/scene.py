"""One Mistake - The Moon Attacks (Thule 1960), 10 s: the camera dives INTO the paper map, streets are printed there and everything folds up out of the ground."""
import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from om3d import *
t_ = T; OPEN, C1 = 0.72, t_["computer"] - 0.72; O2, C2 = t_["computer"] + 0.02, t_["but"] - 0.38; O3, C3 = t_["rising"] - 0.10, DUR - 0.62
TURN1, TURN2, CLOSE = C1 + 0.1, C2 + 0.1, C3 + 0.05            # everything lies flat before the map closes over it
FLAGS = [("us", "us", -1, 999, (-2303, -1500, -400, -560)), ("su", "su", -1, 999, (300, -2700, 2300, -900)), ("gl", "dk", -1, 999), ("no", "no", -1, 999, (662, -1966, 1171, -1379))]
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
# ------------------------------------------------ spread 1: Thule, Greenland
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
    c.drawCircle(-330, 560, 110, P(Color=C(104, 110, 118))); c.drawCircle(-330, 560, 92, P(Color=C(250, 214, 90), Style=ST, StrokeWidth=8)); txt(c, "H", -330, 560, 130, (250, 250, 250)); serif(c, "THULE", 420, 520, 74); serif(c, "BAFFIN BAY", 300, 1900, 110, (70, 92, 104)); serif(c, "GREENLAND ICE", 1300, -900, 90); blocks(c, 8, 60, (-1900, -160, -700, 260), [(190, 90, 70), (110, 130, 150), (214, 160, 90)], [(-960, -300, -840, 400)])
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
lerp_c = lambda a, b, u: tuple(lerp(x, y, u) for x, y in zip(a, b))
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
def items1(t, side):
    a, z = OPEN + .3, TURN1; f = lambda d: pop(t, a + d, z); hot = .5 + .5 * math.sin(t * 16) if t > t_["scream"] - .05 else 0; it = []
    if side == "back":
        it.append(Cut(0, 660, 1000, 330, mountains(980, 300, [(150, 172, 194), (172, 192, 210), (132, 156, 182)], 7), f=f(0)))
        for i, x in enumerate((-335, 0, 335)): it.append(Cut(x, 330, 300, 270, screen_radar(hot), f=f(.16 + i * .1), lean=-1 if False else 1))
        it.append(Box(-300, 60, 230, 120, 90, front_face((70, 110, 150), "RADAR CONTROL", 4), (238, 244, 248), (50, 84, 120), f(.3))); it.append(Cut(330, 60, 180, 200, radome, f=f(.36)))
        it.append(Cut(120, 40, 230, 240, usflag(t), f=f(.42)))
    else:
        it.append(Box(-350, -130, 170, 92, 80, front_face((190, 66, 52), None, 3), (240, 246, 250), (150, 46, 38), f(.4))); it.append(Box(380, -120, 160, 86, 76, front_face((214, 150, 60), None, 2), (240, 246, 250), (170, 112, 40), f(.46)))
        it.append(Cut(lerp(-420, 420, clamp((t - a - .3) / 3.4)), -322, 220, 110, truck(t), f=f(.5)))
        al = t > t_["scream"] - .05
        for i, (x, y, fc, col) in enumerate(((110, -165, -1, (196, 120, 50)), (215, -215, -1, (74, 106, 140)), (-200, -450, 1, (190, 66, 52)), (-40, -420, 1, (96, 120, 84)))): it.append(Cut(x, y, 150, 200, parka(col, (-48 + 22 * math.sin(t * 14 + i)) if al else None, fc, t if al else 0, i), f=f(.55 + i * .07)))
        it.append(Cut(270, -440, 230, 130, bear(t), f=f(.8)))
    return it
# ------------------------------------------------ spread 2: the war room
def floor(c, y0, y1):
    c.drawRect(R4(-1000, y0, 1000, y1), P(Color=C(66, 92, 104)))
    for i in range(-10, 10):
        for j in range(int(y0 // 100), int(y1 // 100) + 1):
            if (i + j) % 2 == 0: c.drawRect(RW(i * 100, j * 100, 100, 100), P(Color=C(78, 106, 118)))
def b2_(c): floor(c, -760, 0); road(c, [(0, 20), (0, -330)], 130, (150, 48, 42))
def f2_(c):
    floor(c, 0, 760); road(c, [(0, 790), (0, 380), (0, -30)], 130, (150, 48, 42)); c.drawCircle(-300, 520, 130, P(Color=C(236, 226, 196))); c.drawCircle(-300, 520, 116, P(Color=C(38, 58, 104))); c.drawPath(star(-300, 505, 62), P(Color=C(240, 200, 90))); txt(c, "NORAD", -300, 592, 44, (250, 250, 250))
def bigscreen(t):
    def fn(c):
        cut(c, [(rect(-330, -40, -290, 0), (70, 74, 82)), (rect(290, -40, 330, 0), (70, 74, 82)), (rect(-440, -470, 440, -34, 18), (52, 56, 64))], 12); r = R4(-420, -452, 420, -54); c.drawRect(r, P(Color=C(8, 38, 26))); c.save(); c.clipRect(r)
        for i in range(-4, 5): c.drawLine(i * 100, -460, i * 100, -50, P(Color=C(80, 220, 130, 60), Style=ST, StrokeWidth=2))
        for i in range(5): c.drawLine(-430, -70 - i * 90, 430, -70 - i * 90, P(Color=C(80, 220, 130, 60), Style=ST, StrokeWidth=2))
        def blob(key, x, y, k, col):
            b = {"us": (-1900, -1500, -520, -700), "su": (300, -2500, 2000, -950)}[key]; c.save(); c.translate(x, y); c.scale(k, k); c.translate(-(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2); c.clipRect(R4(b[0] - 300, b[1] - 300, b[2] + 300, b[3] + 300)); c.drawPath(REG[key], P(Color=C(*col, 90))); c.drawPath(REG[key], P(Color=C(*col), Style=ST, StrokeWidth=9)); c.restore()
        blob("us", -270, -170, .19, (110, 255, 160)); blob("su", 240, -300, .19, (255, 110, 90))
        for i in range(6):
            e = clamp((t - O2 - .55 - i * .1) / 1.5); x0, y0 = 130 + i * 40, -280 - (i % 3) * 34; x1, y1 = -340 + i * 34, -150 - (i % 2) * 36; q = skia.Path(); q.moveTo(x0, y0); q.quadTo((x0 + x1) / 2, -470 + i * 12, x1, y1)
            if e > 0: pm = skia.PathMeasure(q, False); s = skia.Path(); pm.getSegment(0, pm.getLength() * e, s, True); c.drawPath(s, P(Color=C(255, 80, 60), Style=ST, StrokeWidth=6)); h, _ = pm.getPosTan(pm.getLength() * e); c.drawCircle(h.x(), h.y(), 11, P(Color=C(255, 210, 90)))
        c.restore()
    return fn
def cabinet(c, w, h):
    c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(176, 186, 192))); c.drawRect(R4(-w * .42, -h * .95, w * .42, -h * .5), P(Color=C(60, 68, 78)))
    for sx in (-1, 1): c.save(); c.translate(sx * w * .2, -h * .73); c.rotate(NOWT[0] * 200 * sx); c.drawCircle(0, 0, w * .17, P(Color=C(226, 220, 200))); [c.drawCircle(math.cos(a) * w * .09, math.sin(a) * w * .09, w * .035, P(Color=C(60, 68, 78))) for a in (0, 2.1, 4.2)]; c.restore()
    for i in range(4):
        for j in range(3): on = math.sin(NOWT[0] * 9 + i * 2.1 + j * 3.3) > 0; c.drawRect(RW(-w * .38 + i * w * .2, -h * .42 + j * h * .12, w * .13, h * .06), P(Color=C(*((255, 90, 70) if on and (i + j) % 2 else (255, 214, 90) if on else (110, 118, 126)))))
NOWT = [0]
def desk(c, w, h):
    c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(96, 116, 128)))
    for i in range(6): on = math.sin(NOWT[0] * 11 + i * 1.7) > 0; c.drawCircle(-w * .4 + i * w * .16, -h * .5, h * .13, P(Color=C(*((255, 90, 70) if on else (250, 214, 90)))))
def siren(t):
    def fn(c):
        k = .5 + .5 * math.sin(t * 13); c.drawCircle(0, -70, 100, P(Color=C(255, 60, 40, 90 * k), MaskFilter=blurp(20))); cut(c, [(rect(-34, -26, 34, 0, 4), (70, 74, 82)), (rect(-26, -92, 26, -22, 24), lerp_c((170, 30, 26), (255, 96, 70), k))], 9); c.drawOval(R4(-14 + 10 * math.sin(t * 13), -80, 2 + 10 * math.sin(t * 13), -40), P(Color=C(255, 230, 200, 220)))
    return fn
def officer(col, arm, fc, t, ph, hat="cap"): return lambda c: person(c, 0, 0, 90, col, 1.0, fc, hat, arm, t, ph, bob=.09)
def items2(t, side):
    NOWT[0] = t; a, z = O2 + .28, TURN2; f = lambda d: pop(t, a + d, z); it = []
    for i, (x, y, w, h, col) in enumerate(((-760, 420, 150, 150, (196, 120, 84)), (-790, 150, 170, 110, (214, 178, 128)), (780, 380, 170, 170, (186, 150, 110)), (770, 120, 150, 120, (200, 110, 84)), (-300, 900, 200, 160, (214, 178, 128)), (60, 930, 170, 210, (196, 120, 84)), (380, 900, 190, 150, (186, 150, 110)))):
        if side == "back": it.append(Box(x, y, w, h, 110, front_face(col, None, 3), tuple(min(255, v * 1.14) for v in col), tuple(v * .75 for v in col), f(.02 + i * .04)))
    if side == "back":
        it.append(Cut(0, 520, 900, 480, bigscreen(t), f=f(0))); it += [Box(x, 300, 150, 270, 100, cabinet, (206, 214, 218), (120, 130, 138), f(.12 + i * .06)) for i, x in enumerate((-420, 420))]
        for i, x in enumerate((-215, 215)): it.append(Cut(x, 190, 150, 220, officer((86, 104, 132), -44 + 26 * math.sin(t * 13 + i), 1 if x < 0 else -1, t, i, "phones"), f=f(.26 + i * .06))); it.append(Box(x, 70, 240, 84, 70, desk, (140, 158, 168), (70, 88, 98), f(.2 + i * .06)))
    else:
        for i, (x, y, col, fc) in enumerate(((-330, -140, (70, 92, 70), 1), (320, -190, (120, 60, 54), -1), (-170, -420, (52, 66, 100), 1), (330, -480, (74, 92, 74), -1))): it.append(Cut(lerp(x, x + fc * 60, clamp((t - a) / 2.2)), y, 170, 230, officer(col, -46 + 28 * math.sin(t * 15 + i * 2), fc, t, i * 1.3), f=f(.3 + i * .07)))
        it.append(Box(120, -330, 220, 96, 100, desk, (140, 158, 168), (70, 88, 98), f(.3))); it.append(Cut(120, -290, 230, 200, lambda c: (c.translate(0, -96), phone(c, 0, 0, 74, t - a, 1.0)), f=f(.42), shadow=.4, key=-331)); it.append(Cut(-400, -330, 210, 170, siren(t), f=f(.44)))
    return it
# ------------------------------------------------ spread 3: Norway, the moon
def b3_(c): c.drawRect(R4(-1000, -760, 1000, 0), P(Color=C(100, 142, 122))); speck(c, 31, 170, -760, 0, (76, 118, 100), (10, 34), 90); road(c, [(-120, 30), (-120, -130), (160, -210), (520, -230), (1000, -240)], 80)
def f3_(c):
    c.drawRect(R4(-1000, 0, 1000, 760), P(Color=C(100, 142, 122))); speck(c, 32, 170, 0, 760, (76, 118, 100), (10, 34), 90)
    w = skia.Path(); w.moveTo(1040, 60); w.lineTo(520, 120); w.cubicTo(250, 170, 330, 330, 120, 420); w.cubicTo(-40, 500, 120, 640, 60, 790); w.lineTo(1040, 790); w.close(); c.drawPath(w, P(Color=C(236, 226, 196), Style=ST, StrokeWidth=16)); c.drawPath(w, P(Color=C(74, 118, 146)))
    for i in range(12): x, y = 190 + (i * 97) % 290, 330 + i * 34; c.drawLine(x, y, x + 46, y, P(Color=C(200, 222, 230, 150), Style=ST, StrokeWidth=4, StrokeCap=RC))
    road(c, [(-300, 790), (-320, 560), (-220, 380), (-250, 200), (-120, 60), (-120, -30)], 88)
def moonrise(t):
    def fn(c): c.save(); c.clipRect(R4(-400, -760, 400, 0)); u = ease((t - t_["rising"] + .1) / 1.35); moon(c, 0, lerp(180, -405, u), 172, 1.0, "smug" if t < t_["moon"] - .05 else "happy", t); c.restore()
    return fn
def tree(c): cut(c, [(rect(-7, -30, 7, 0), (96, 66, 44)), (poly([(-44, -24), (0, -96), (44, -24)]), (46, 96, 74)), (poly([(-34, -66), (0, -128), (34, -66)]), (58, 112, 86))], 8)
def sheep(c): c.scale(1.45, 1.45); cut(c, [(rect(-24, -20, -16, 0), INK), (rect(12, -20, 20, 0), INK), (circ(-16, -34, 17), (250, 248, 240)), (circ(4, -38, 20), (250, 248, 240)), (circ(20, -32, 15), (250, 248, 240)), (oval(26, -52, 48, -28), (50, 46, 46))], 7); c.drawCircle(40, -42, 2.6, P(Color=C(255, 255, 255)))
def boat(t): return lambda c: (c.rotate(4 * math.sin(t * 3)), cut(c, [(poly([(-60, -26), (62, -26), (40, 0), (-44, 0)]), (190, 66, 52)), (rect(-4, -120, 3, -26), (110, 80, 56)), (poly([(6, -116), (6, -36), (58, -40)]), (250, 246, 232))], 8))
def items3(t, side):
    a, z = O3 + .24, CLOSE; f = lambda d: pop(t, a + d, z, dn=.2); it = []
    if side == "back":
        it.append(Cut(40, 690, 420, 740, moonrise(t), f=f(.1), thick=0, shadow=0)); it.append(Cut(0, 560, 1000, 330, mountains(980, 290, [(66, 92, 116), (82, 110, 134), (58, 82, 106)], 5), f=f(0))); it.append(Cut(-40, 400, 1000, 220, mountains(1000, 190, [(62, 112, 98), (78, 130, 112)], 9, (120, 164, 140), 6), f=f(.06)))
        for i, (x, col) in enumerate(((-370, (196, 62, 50)), (150, (232, 178, 70)), (350, (236, 232, 222)))): it.append(Box(x, 60 + 30 * (i % 2), 150, 96, 80, front_face(col, None, 2), (86, 72, 70), tuple(v * .75 for v in col), f(.16 + i * .06)))
        it += [Cut(x, y, 100, 140, tree, f=f(.2 + i * .04)) for i, (x, y) in enumerate(((-230, 250), (20, 280), (250, 260), (460, 200)))]
    else:
        it.append(Box(-390, -150, 160, 100, 80, front_face((196, 62, 50), None, 2), (86, 72, 70), (150, 44, 38), f(.26))); it += [Cut(x, y, 100, 140, tree, f=f(.3 + i * .04)) for i, (x, y) in enumerate(((60, -120), (-450, -470), (190, -150)))]
        it += [Cut(x, y, 160, 110, sheep, f=f(.36 + i * .05)) for i, (x, y) in enumerate(((-420, -330), (-60, -470), (-190, -560)))]
        it.append(Cut(300 + 20 * math.sin(t), -470, 150, 140, boat(t), f=f(.4))); it.append(Cut(-120, -250, 170, 230, lambda c: person(c, 0, 0, 92, (190, 90, 60), 1.0, 1, "hair", -46, t, 0, hatc=(220, 180, 90), bob=.03), f=f(.42)))
        it.append(Cut(30, -330, 170, 230, lambda c: person(c, 0, 0, 86, (70, 100, 150), 1.0, 1, "lady", -44, t, 1.4, bob=.05), f=f(.46)))
    return it
STOPS = [dict(at=PL["Thule"], ground=g1, items=items1, haze=(222, 226, 222)), dict(at=PL["Colorado"], ground=g2, items=items2, haze=(226, 208, 170)), dict(at=PL["Norway"], ground=g3, items=items3, haze=(196, 204, 176))]
(TX, TY), (CX, CY), (NX, NY) = PL["Thule"], PL["Colorado"], PL["Norway"]
R1, R2 = route_path([PL["Thule"], PL["Colorado"]], .12), route_path([PL["Colorado"], PL["Norway"]], .16)
def ROUTES(c, t, al):
    for p, a, b in ((R1, C1 + .1, O2 + .1), (R2, C2 + .1, O3 + .1)):
        if a < t < b + .3: u = ease((t - a) / (b - a)); dotted(c, p, u, (214, 40, 34), 15, 52, al); x, y = pos_on(p, u); rings(c, x, y, .5 + t % 1, .9, (214, 40, 34))
    if t < OPEN: rings(c, TX, TY, t + .2, 1.2, (214, 40, 34))
def over(c, t, cam, j):
    if j == 0 and t_["scream"] - .1 < t < TURN1 - .3:
        for i, x in enumerate((-335, 0, 335)):
            sx, sy, _ = cam.pt(v3(x, 330, 250))
            for k in range(3): q = ((t * 1.5 + k / 3 + i * .13) % 1); r = (40 + 190 * q) * Z; pth = skia.Path(); pth.addArc(R4(sx - r, sy - r * .8, sx + r, sy + r * .8), 215, 110); c.drawPath(pth, P(Color=C(235, 60, 44, 230 * (1 - q)), Style=ST, StrokeWidth=9 * Z, StrokeCap=RC))
def hud(c, t):
    if t_["pct"] - .15 < t < C2 + .05: v = min(99.9, 99.9 * ease((t - t_["pct"] + .15) / 1.0)); board(c, [("SOVIET ATTACK", f"{v:.1f}%", True, 1)], .13, 116, (240, 80, 60))
D = lambda v: v / QZ
CAMZ = [(-.25, TX + 420, TY + 900, 3000, -6, 72, 0), (1.12, TX, TY - D(10), D(2050), -8, 43, 40), (2.9, TX, TY - D(30), D(1760), 7, 36, 60), (C1, TX, TY - D(10), D(1820), 10, 37, 50), ((C1 + O2) / 2 + .1, (TX + CX) / 2, (TY + CY) / 2 + 60, 2700, 2, 70, 0), (O2 + .42, CX, CY, D(2080), -4, 43, 60), (6.0, CX, CY - D(40), D(1800), -8, 35, 110), (C2, CX, CY - D(20), D(1860), -10, 37, 90), ((C2 + O3) / 2 + .06, (CX + NX) / 2 + 200, (CY + NY) / 2 - 60, 2800, -2, 70, 0), (O3 + .42, NX, NY, D(2120), -3, 42, 40), (9.0, NX, NY - D(90), D(1880), 6, 32, 150), (C3, NX, NY - D(100), D(1800), 9, 31, 165), (DUR + .25, NX, NY, 2600, 0, 68, 0)]
HUD = [("1960", .1, OPEN + .25, .14, 150, INK, GOLD), ("THULE, GREENLAND", OPEN + .35, t_["scream"] - .1, .13, 104, INK, GOLD), ("MISSILES FROM RUSSIA?!", t_["scream"] - .1, C1 + .15, .13, 96, WH, RED), ("NORAD, COLORADO", C1 + .2, t_["pct"] - .17, .13, 104, INK, GOLD), ("RISING OVER NORWAY...", C2 + .2, t_["moon"] - .08, .13, 98, INK, GOLD)]
STAMPS = [("IT'S THE MOON!", t_["moon"] - .08, DUR, .105, 140, GOLD, -5)]
SHAKES = []
runzoom(globals())
