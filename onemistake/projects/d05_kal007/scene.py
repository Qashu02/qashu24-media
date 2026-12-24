"""One Mistake - One Wrong Setting (Korean Air Lines 007, 1983). Dive-into-the-map look. Sober: no jokes, no explosion, no cartoon faces on the tragedy."""
import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omkit import *
t_ = T; BE, SK, SE, AN, SKm, MID = [PL[k] for k in ("BE", "SK", "Seoul", "Anchorage", "SKm", "MID")]
V1 = (t_["invest"] - .15, t_["l3"] - .05); V2 = (t_["fighter"] - .75, t_["l5"] - .05); V5 = (t_["l6"] + .3, t_["l7"] + .12); V6 = (t_["gps"] - .55, 999); WI = (t_["l5"] - .04, t_["l6"] - .02)
def sea_g(c, col, name, seed, line=(226, 238, 240)):
    c.drawRect(R4(-5200, -5200, 5200, 5200), P(Color=C(*col))); grid(c); g = np.random.default_rng(seed)
    for _ in range(420): x, y, l = float(g.uniform(-4200, 4200)), float(g.uniform(-4200, 4200)), float(g.uniform(40, 120)); c.drawLine(x, y, x + l, y, P(Color=C(*line, 80), Style=ST, StrokeWidth=5, StrokeCap=RC))
    serif(c, name, 0, 640, 50, (232, 238, 240))
def floor_(c, w, y0, y1, a=(92, 108, 122), b=(100, 117, 132)): c.drawRect(R4(-w, y0 + 14, w + 14, y1 + 16), P(Color=C(20, 14, 10, 90))); c.drawRect(R4(-w, y0, w, y1), P(Color=C(*a))); [c.drawRect(R4(-w + i * 140, y0, -w + i * 140 + 70, y1), P(Color=C(*b))) for i in range(int(2 * w / 140))]; c.drawRect(R4(-w, y0, w, y1), P(Color=C(*PAPER), Style=ST, StrokeWidth=9))
def g_be(c): sea_g(c, (112, 140, 158), "NORTH PACIFIC", 3); floor_(c, 560, -520, 420)
def g_sk(c):
    sea_g(c, (58, 80, 112), "SEA OF JAPAN", 5, (150, 176, 200)); isl = [(1500, -3600), (2100, -3300), (2200, -1500), (2700, -300), (2100, 500), (2500, 1300), (1900, 1100), (1500, 200), (1650, -1200), (1350, -2500)]
    q = skia.Path(); n = len(isl); m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); q.moveTo(*m(isl[-1], isl[0])); [q.quadTo(*isl[i], *m(isl[i], isl[(i + 1) % n])) for i in range(n)]; q.close(); c.drawPath(q, P(Color=C(120, 140, 160), Style=ST, StrokeWidth=30)); c.drawPath(q, P(Color=C(104, 118, 108))); serif(c, "SAKHALIN", 1950, -900, 90, (214, 220, 210), rot=80)
def g_se(c): town(c, 21, 900, keep=[(-700, -800, 700, 900)]); sea(c, [(-5200, 130), (-2000, 150), (-600, 140), (600, 150), (2000, 130), (5200, 150), (5200, 330), (2000, 320), (600, 330), (-600, 320), (-2000, 330), (-5200, 310)]); road(c, [(-3400, 470), (0, 450), (3400, 480)], 96); road(c, [(-40, 3000), (-20, 900), (0, 450), (0, -300), (60, -2600)], 96); serif(c, "SEOUL", 235, 580, 36)
def knob(t, on):
    """autopilot switch: HEADING (wrong) or ROUTE"""
    def fn(c):
        cut(c, [(rect(-190, -370, 190, 0, 18), (84, 92, 106))], 12); txt(c, "AUTOPILOT", 0, -330, 46, (246, 242, 228)); wr = on > .5; hc = (214, 50, 40) if wr else (232, 170, 60)
        for x, lab, hot in ((-108, "HEADING", True), (108, "ROUTE", False)): c.drawRoundRect(R4(x - 76, -290, x + 76, -240), 8, 8, P(Color=C(*(hc if hot else (60, 66, 78))))); txt(c, lab, x, -265, 34, (255, 255, 255) if hot else (150, 156, 166))
        c.drawCircle(0, -118, 92, P(Color=C(40, 44, 52))); c.drawCircle(0, -118, 78, P(Color=C(226, 220, 200))); c.save(); c.translate(0, -118); c.rotate(-48); c.drawRoundRect(R4(-13, -84, 13, 40), 10, 10, P(Color=C(*hc))); c.restore()
    return fn
PIL = (52, 62, 92)
def crew(i, fc=1, arm=None, t=0): return lambda c: person(c, 0, 0, 104, PIL, 1.0, fc, "cap", arm, t, i, legs=(40, 48, 72), hatc=(240, 240, 236))
def panel(c, w, h):
    c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(70, 78, 92)))
    for i in range(9): x = -w * .44 + i * w * .11; c.drawCircle(x, -h * .62, h * .17, P(Color=C(226, 220, 200))); a = NOWT[0] * .5 + i; c.drawLine(x, -h * .62, x + math.cos(a) * h * .13, -h * .62 + math.sin(a) * h * .13, P(Color=C(214, 50, 40), Style=ST, StrokeWidth=4)); c.drawRect(R4(x - h * .12, -h * .3, x + h * .12, -h * .18), P(Color=C(*((255, 214, 90), (90, 200, 130))[i % 2])))
def cockpit(t):
    NOWT[0] = t; a, z = V1[0] - .3, V1[1] + .08; f = lambda d: pop(t, a + d, z); it = []
    def window(c, w, h):
        c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(96, 106, 122)))
        for i in range(4): x0, x1 = -w * .46 + i * w * .235, -w * .46 + i * w * .235 + w * .21; c.drawRoundRect(R4(x0, -h * .92, x1, -h * .12), 14, 14, P(Color=C(28, 38, 74))); [c.drawPath(star(x0 + (x1 - x0) * u, -h * v, 7), P(Color=C(255, 250, 210, 200))) for u, v in ((.2, .75), (.6, .55), (.8, .8), (.4, .32))]
    it.append(Box(0, 300, 940, 250, 60, window, (150, 158, 172), (74, 82, 96), f(0))); it.append(Box(0, 150, 860, 90, 110, panel, (110, 120, 136), (54, 60, 72), f(.08)))
    it.append(Cut(-330, -40, 210, 280, crew(0, 1), f=f(.18))); it.append(Cut(330, -40, 210, 280, crew(1, -1), f=f(.24)))
    on = ease((t - t_["wrong"] + .25) / .3); it.append(Cut(0, -110, 420, 420, knob(t, on), f=pop(t, t_["auto"] - .3, z)))
    if t > t_["wrong"]: it.append(Cut(250, -260, 260, 190, lambda c: label("WRONG!")((c.scale(1.35, 1.35), c)[1]), f=pop(t, t_["wrong"] + .1, z)))
    return it
JB = (236, 238, 240)
def jumbo(t, s=190): return jetliner(t, s)
def lantern(t, i):
    def fn(c): fl = .85 + .15 * math.sin(t * 5 + i * 1.7); c.drawCircle(0, -34, 60, P(Color=C(255, 200, 110, 70 * fl), MaskFilter=blurp(16))); cut(c, [(rect(-26, -8, 26, 0, 2), (130, 96, 64)), (rect(-21, -56, 21, -6, 4), (255, 232, 176))], 6); c.drawOval(R4(-7, -40, 7, -14), P(Color=C(255, 176, 70, 255 * fl)))
    return fn
def intercept(t):
    a = V2[0] - .3; f = lambda d: pop(t, a + d); it = []; en = t_["all"] - .05
    if t < en + .3:
        g = 1 - ease((t - en + .1) / .35); x = lerp(120, -60, clamp((t - V2[0]) / 5)); it.append(Fly(x, 40, 300 + 8 * math.sin(t * 1.6), 260, ghost(jumbo(t, 230), g), f=f(0) if g > .02 else 0, ang=196))
        v = ease((t - t_["fighter"] + .35) / 1.4); jx, jy = lerp(760, x + 390, v), lerp(-420, -190, v); it.append(Fly(jx, jy, 300 + 10 * math.sin(t * 3), 130, ghost(jet3(105, "jet", (176, 186, 196), "su"), g), f=clamp((t - t_["fighter"] + .45) / .2) if g > .02 else 0, ang=194 + 3 * math.sin(t * 4)))
        w = t - t_["warning"] + .1                                              # armour-piercing rounds: only smoke at the muzzle, nothing to see for the jumbo's crew
        if 0 < w < 1.3: it += [Fly(jx - 116 - 22 * u, jy + 24, 300, 60, lambda c, u=u: [c.drawCircle(math.cos(q) * 14, math.sin(q) * 12, 10 + 24 * u, P(Color=C(206, 212, 220, 210 * (1 - u)))) for q in (0, 1.6, 3.1, 4.7)], f=1.0) for u in [((w - k * .3) / .45) for k in range(4)] if 0 < u < 1]
        m = t - t_["missiles"] + .1
        if m > 0 and t < en:
            for i in range(2): u = clamp((m - i * .1) / max(.3, en - t_["missiles"])); u > 0 and it.append(Fly(lerp(jx - 60, x + 210, u), lerp(jy + 30 - i * 60, 20, u) + (i * 2 - 1) * 30 * math.sin(math.pi * u), 300, 60, lambda c: missile(c, 0, 0, 34, 0, 1.0, t=t), f=1.0, ang=lerp(200, 160, u)))
    if t > en: it += [Cut(-375 + (i % 7) * 120 + 30 * ((i // 7) % 2) + 8 * math.sin(t * .8 + i), 260 - (i // 7) * 150, 120, 120, lantern(t, i), f=pop(t, en + .4 + i * .03, V2[1] + .08), shadow=.3) for i in range(28)]
    return it
def machine(t):
    a, z = V5[0] - .3, V5[1] + .08; f = lambda d: pop(t, a + d, z); it = []; NOWT[0] = t; n = int(lerp(1, 100, ease((t - t_["machine"]) / max(.4, t_["hundred"] + .25 - t_["machine"])))) if t > t_["machine"] else 1; st = ease((t - t_["stop"] + .1) / .35)
    def big(c):
        cut(c, [(rect(-230, -430, 230, 0, 20), (120, 140, 156))], 13); c.drawRoundRect(R4(-190, -390, 190, -210), 12, 12, P(Color=C(18, 44, 30))); txt(c, f"OK x {n}", 0, -298, 108, (120, 255, 160)); [c.drawCircle(-150 + i * 60, -150, 18, P(Color=C(*((90, 210, 130) if math.sin(t * 8 + i) > -.3 else (54, 96, 74))))) for i in range(6)]
        for sg in (-1, 1): c.save(); c.translate(sg * 110, -66); c.rotate(t * 90 * sg); c.drawCircle(0, 0, 40, P(Color=C(226, 220, 200))); [c.drawCircle(26 * math.cos(q), 26 * math.sin(q), 9, P(Color=C(84, 92, 106))) for q in (0, 1.57, 3.14, 4.71)]; c.restore()
    it.append(Cut(90, 120, 520, 480, big, f=f(0)))
    def board_(c):
        cut(c, [(rect(-84, -210, 84, 0, 8), (190, 146, 96))], 9); c.drawRect(R4(-66, -190, 66, -14), P(Color=C(250, 246, 232)))
        for i in range(4): y = -166 + i * 40; ok = i < 2 + (0 if st > .5 else 0); c.drawRect(RW(-54, y - 14, 26, 26), P(Color=C(60, 54, 50), Style=ST, StrokeWidth=4)); c.drawLine(-16, y, 54, y, P(Color=C(150, 140, 126), Style=ST, StrokeWidth=6)); ok and c.drawPath(poly([(-50, y - 2), (-42, y + 8), (-26, y - 16)], False), P(Color=C(60, 150, 90), Style=ST, StrokeWidth=7))
    it.append(Cut(-250, -60, 230, 290, crew(0, lerp(1, -1, st) or .01, None if st > .5 else -20 + 14 * math.sin(t * 9), t), f=f(.14)))
    it.append(Cut(lerp(-120, -350, 0), -120 - 60 * st, 190, 240, lambda c: (c.rotate(-80 * st), board_(c)), f=f(.2)))
    if st > .1: it.append(Cut(130, -170, 420, 200, sign(["STOPPED CHECKING"], (190, 66, 52), 380), f=pop(t, t_["stop"] - .05, z)))
    return it
def smartphone(t, r=1.0, dot=1.0):
    def fn(c):
        c.scale(r, r); cut(c, [(rect(-150, -560, 150, 0, 34), (40, 44, 54))], 12); s_ = rect(-132, -536, 132, -24, 22); c.save(); c.clipPath(s_, doAntiAlias=True); c.drawPath(s_, P(Color=C(236, 230, 214)))
        for x in (-96, -10, 84): c.drawLine(x, -560, x, 0, P(Color=C(255, 255, 255), Style=ST, StrokeWidth=20))
        for y in (-470, -340, -210, -90): c.drawLine(-150, y, 150, y - 24, P(Color=C(255, 255, 255), Style=ST, StrokeWidth=20))
        c.drawRect(R4(-84, -450, -24, -366), P(Color=C(176, 206, 150))); c.drawPath(poly([(20, -180), (150, -230), (150, -60), (20, -110)]), P(Color=C(160, 200, 222)))
        if dot > 0: q = (t * .9) % 1; c.drawCircle(-10, -276, (34 + 70 * q) * dot, P(Color=C(50, 130, 240, 120 * (1 - q)))); c.drawCircle(-10, -276, 34 * dot, P(Color=C(255, 255, 255))); c.drawCircle(-10, -276, 25 * dot, P(Color=C(40, 120, 240)))
        c.restore()
    return fn
def sat(t):
    def fn(c): cut(c, [(rect(-150, -30, -44, 30, 3), (60, 90, 150)), (rect(44, -30, 150, 30, 3), (60, 90, 150)), (rect(-44, -38, 44, 38, 8), (230, 206, 130)), (circ(0, 0, 20), (246, 242, 228))], 9); [c.drawLine(sg * (60 + i * 24), -28, sg * (60 + i * 24), 28, P(Color=C(150, 180, 220), Style=ST, StrokeWidth=3)) for sg in (-1, 1) for i in range(4)]
    return fn
def city(t):
    a = V6[0] - .3; f = lambda d: pop(t, a + d); it = []
    it += [Box(x, y, w, h, 100, glass(col, nx, ny), (222, 206, 176), tuple(v * .8 for v in col), f(.02 + i * .04)) for i, (x, y, w, h, col, nx, ny) in enumerate(((-420, 330, 180, 300, (196, 120, 84), 4, 6), (-200, 360, 160, 230, (110, 140, 160), 4, 5), (240, 360, 170, 330, (130, 150, 120), 4, 7), (440, 310, 170, 240, (214, 160, 90), 4, 5)))]
    it.append(Cut(0, -70, 340, 620, smartphone(t, .92, clamp(upop(t - t_["gps"] - .1), 0, 1.2)), f=pop(t, t_["gps"] - .3)))
    it += [Fly(lerp(-330, 330, i / 2), 60 - 120 * (i % 2), 560 + 14 * math.sin(t * 1.5 + i), 170, sat(t), f=pop(t, t_["gps"] - .15 + i * .1), ang=-14 + 14 * i) for i in (0, 2)]
    if t > t_["today"]: u = (t - t_["today"]) / 3.2; it.append(Fly(lerp(-800, 700, u), -40, 400, 130, jetliner(t, 120), f=clamp((t - t_["today"]) / .2), ang=-4))
    if t > t_["ships"] - .5: it.append(Cut(-330, -220, 260, 170, lambda c: (c.scale(1.4, 1.4), boat(t)(c)), f=pop(t, t_["ships"] - .3)))
    if t > t_["you"] - .5: it.append(Cut(300, -375, 200, 260, civ(1, t, -50, -1, .04, 92), f=pop(t, t_["you"] - .25)))
    return it
B_ = lambda vis, fn: (lambda t, side: fn(t) if side == "back" and vis[0] - .4 < t < vis[1] + .1 else [])
STOPS = [dict(at=BE, ground=g_be, items=lambda t, s: B_(V1, cockpit)(t, s) + B_(V5, machine)(t, s), haze=(178, 196, 208)), dict(at=SK, ground=g_sk, items=B_(V2, intercept), haze=(70, 90, 126)), dict(at=SE, ground=g_se, items=B_((V6[0], 1e9), city), haze=(226, 212, 180))]
FLAGS = [("su", "su", -1, 999, (-1300, -2500, 420, -1300))]; FACES = {}
def sp(pts):
    q = skia.Path(); P_ = [ll(*z) for z in pts]; q.moveTo(*P_[0])
    for i in range(1, len(P_) - 1): q.quadTo(*P_[i], (P_[i][0] + P_[i + 1][0]) / 2, (P_[i][1] + P_[i + 1][1]) / 2)
    q.lineTo(*P_[-1]); return q
PLAN = sp([(61.2, -149.9), (60.6, -162), (58.6, -174), (54.6, 172), (49.6, 159), (43.5, 148), (38.6, 140.6), (37.0, 133.5), (37.55, 127)]); REAL = sp([(61.2, -149.9), (61.0, -162), (60.3, -173), (57.6, 173), (54.4, 159.5), (50.6, 150), (47.6, 143.6), (46.6, 141.4)])
heading = lambda p, u: (lambda a, b: math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))(pos_on(p, max(0, u - .01)), pos_on(p, min(1, u + .01)))
def prog(t):
    if t < t_["l2"]: return .62
    if t < V1[1]: return lerp(.02, .24, ease((t - t_["korean"] + .2) / max(1, t_["invest"] - t_["korean"])))
    return lerp(.24, .97, ease((t - t_["n11"] + .1) / max(1, V2[0] - .1 - t_["n11"])))
def ROUTES(c, t, al):
    if t_["l2"] < t < V2[1] + 3: u = prog(t); k = ease((t - t_["korean"] + .2) / 1.4) if t < V1[1] else 1; dotted(c, PLAN, k, (250, 250, 246), 8, 34, al * .9); dotted(c, REAL, u, (214, 40, 34), 11, 34, al)
    if WI[0] - .1 < t < WI[1] + .4: u = ease((t - WI[0]) / 1.5); dotted(c, PLAN, u, (70, 190, 110), 13, 34, al)
def mapitems(t):
    it = []
    if t < t_["l2"] + .1:
        it.append(Cut(MID[0] - 130, -MID[1] - 330, 460, 800, smartphone(t, 1.05, clamp(upop(t - t_["dot"] + .3), 0, 1.15)), f=pop(t, -.25, t_["l2"] + .05)))
        lo = t > t_["free"]; x = lerp(620, 190, ease((t - t_["free"] - .1) / 2.0)); lo and it.append(Fly(MID[0] + x, -MID[1] + 60 + 60 * math.sin(t * 1.3), 200, 200, jumbo(t, 130), f=pop(t, t_["free"] + .1, t_["l2"] + .05), ang=190 + 22 * math.sin(t * 1.7)))
    elif t < V2[0] + .2:
        p, u = REAL, prog(t); x, y = pos_on(p, u); it.append(Fly(x, -y, 110, 150, jumbo(t, 92), f=pop(t, t_["l2"] + .3), ang=heading(p, u)))
    elif t < V6[0] and t > V5[1]:
        it += [Fly(BE[0] + dx, -BE[1] + dy, 420, 190, sat(t), f=pop(t, t_["civil"] - .3 + i * .12), ang=-12 + 12 * i) for i, (dx, dy) in enumerate(((-420, -60), (0, 160), (420, -60)))]
    if t_["l7"] < t < t_["civil"]: it.append(Cut(BE[0], -BE[1] - 260, 420, 460, lambda c: calendar(c, 0, 0, 330, "SEPTEMBER", "16" if t > t_["white"] - .1 else "1", 1.0, 0, t - t_["white"] + .1), f=pop(t, t_["l7"] + .58, t_["civil"] - .25)))
    if WI[0] - .1 < t < WI[1] + .2: u = ease((t - WI[0]) / 1.5); x, y = pos_on(PLAN, u); it.append(Fly(x, -y, 110, 150, jumbo(t, 92), f=pop(t, WI[0] - .05, WI[1] + .1), ang=heading(PLAN, min(.99, max(.01, u)))))
    return it
def overmap(c, t, cam, al):
    if t_["civil"] < t < V6[0] + .2:
        for i, (dx, dy) in enumerate(((-420, -60), (0, 160), (420, -60))):
            x, y, _ = cam.pt(v3(BE[0] + dx, -BE[1] + dy, 420)); gx, gy, _ = cam.pt(v3(BE[0] + dx * .5, -BE[1] + dy * .5 - 200, 0)); k = .5 + .5 * math.sin(t * 7 + i); c.drawPath(poly([(x - 10, y), (x + 10, y), (gx + 90 * Z, gy), (gx - 90 * Z, gy)]), P(Color=C(255, 236, 140, 70 + 50 * k)))
def hud(c, t):
    if t_["n11"] - .1 < t < t_["soviet"] - .15:
        v, a0 = 0, t_["n11"]
        for k, n in (("n11", 11), ("n110", 110), ("n300", 300)):
            if t >= t_[k] - .08: v, a0 = n, t_[k]
        board(c, [("KM OFF COURSE", f"{v}", True, t - a0 + .08)], .13, 122, (240, 80, 60) if v > 100 else GOLD)
Q = lambda st: (lambda dx, dy, d, yaw, pit, z: pose(st, dx, dy, d, yaw, pit, z)); QB, QS, QC = Q(BE), Q(SK), Q(SE)
CAMZ = [(-.01, MID[0] + 60, MID[1] + 70, 2100, -6, 56, 0), (t_["free"], MID[0] - 20, MID[1] + 30, 1850, 5, 51, 0), (t_["l2"] + .1, MID[0] + 20, MID[1] + 20, 1750, 6, 50, 0), (t_["date"] + .1, AN[0] - 260, AN[1] + 160, 1700, 0, 57, 0), (t_["seoul"], -350, MID[1] + 120, 3100, 0, 60, 0),
        (V1[0] + .55, *QB(0, 0, 2000, -5, 38, 90)), (t_["wrong"], *QB(0, 60, 1500, 6, 30, 140)), (V1[1], *QB(0, 70, 1300, 8, 28, 150)), (t_["n11"] + .75, BE[0] + 40, BE[1] - 60, 1800, 0, 58, 0), (t_["n110"] + .4, 0, BE[1] + 60, 1900, 4, 57, 0), (t_["soviet"], -330, -1330, 1700, -4, 56, 0),
        (V2[0] + .45, *QS(40, 0, 2050, -6, 44, 160)), (t_["warning"], *QS(150, -40, 1500, 7, 38, 210)), (t_["all"], *QS(60, -20, 1450, -5, 37, 200)), (V2[1], *QS(0, 20, 1650, 0, 33, 60)), (WI[0] + .5, -330, -1270, 3000, 0, 61, 0), (WI[1] - .1, -520, -1170, 2700, -4, 58, 0),
        (V5[0] + .2, *QB(0, 20, 1950, 5, 36, 110)), (V5[1] - .32, *QB(0, 60, 1450, -7, 29, 160)), (t_["white"], BE[0], BE[1] + 60, 2100, 0, 56, 90), (t_["gps"] - .75, BE[0], BE[1] + 40, 1950, 4, 53, 100), (V6[0] + .45, *QC(0, -20, 2050, -5, 36, 160)), (t_["ships"], *QC(0, 40, 1650, 6, 29, 200)), (99, *QC(0, 60, 1550, 8, 28, 200))]
WASHES = [WI]
HUD = [("YOUR BLUE DOT", .05, t_["free"] - .1, .13, 126, INK, GOLD), ("BECAUSE ONE PLANE GOT LOST", t_["free"] - .1, t_["l2"] - .02, .13, 84, WH, RED), ("1 SEPTEMBER 1983", t_["l2"] + .1, t_["korean"] - .1, .13, 108, INK, GOLD), ("KOREAN AIR LINES 007", t_["korean"] - .1, t_["invest"] - .05, .13, 96, INK, GOLD), ("THE AUTOPILOT, MOST LIKELY", t_["invest"] - .05, t_["wrong"] - .1, .13, 84, INK, GOLD), ("ONE WRONG SETTING", t_["wrong"] - .1, t_["nobody"] - .1, .13, 104, WH, RED), ("NOBODY NOTICED", t_["nobody"] - .1, t_["n11"] - .1, .13, 118, WH, RED),
       ("OVER SOVIET TERRITORY", t_["soviet"] - .15, t_["l4"], .13, 98, WH, RED), ("A SOVIET FIGHTER", t_["l4"], t_["warning"] - .15, .13, 112, INK, GOLD), ("WARNING SHOTS", t_["warning"] - .15, t_["jumbo"] - .05, .13, 118, INK, GOLD), ("THE JUMBO FLIES ON", t_["jumbo"] - .05, t_["missiles"] - .45, .13, 104, INK, GOLD), ("2 MISSILES", t_["missiles"] - .45, t_["all"] - .1, .13, 126, WH, RED), ("269 LIVES", t_["n269"] - .1, t_["l5"] - .05, .13, 126, WH, INK),
       ("WHEN IT ALWAYS WORKS...", t_["l6"] + .1, t_["stop"] - .1, .13, 94, INK, GOLD), ("...WE STOP CHECKING", t_["stop"] - .1, V5[1] + .1, .13, 100, WH, RED), ("2 WEEKS LATER", t_["l7"] + .24, t_["civil"] - .2, .13, 118, INK, GOLD), ("SATELLITE NAVIGATION FOR ALL", t_["civil"] - .2, t_["gps"] - .15, .13, 80, INK, GOLD), ("GPS", t_["gps"] - .15, t_["you"] - .1, .13, 150, WH, (40, 120, 60))]
STAMPS = [("WHAT IF?", WI[0], WI[1], .13, 160, WH, -6), ("AND YOU.", t_["you"] - .1, 999, .12, 140, GOLD, 4)]
runzoom(globals())
