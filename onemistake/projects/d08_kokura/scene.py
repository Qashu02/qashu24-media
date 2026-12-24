"""One Mistake - Saved By Clouds (Kokura, 9 August 1945). Dive-into-the-map look. Respectful: no explosion, no victims, no jokes, no cartoon faces."""
import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omkit import *
t_ = T; KK, NG, RM, S0, YA = [PL[k] for k in ("Kokura", "Nagasaki", "RM", "S0", "YA")]
V1 = (t_["factory"] - 1.0, t_["naga"] + .3); V5 = (t_["l6"] + .3, t_["l7"] - .05); V6 = (t_["luck"] - 1.0, 999); WI = (t_["l5"] - .04, t_["l6"] - .02)
def g_kk(c):
    town(c, 17, 1000, col=(214, 204, 176), cols=[(150, 158, 160), (176, 160, 140), (190, 150, 120), (132, 142, 146)], keep=[(-760, -900, 760, 900)]); sea(c, [(-5200, -5200), (-5200, -1500), (-2600, -1350), (-1200, -1500), (300, -1300), (1700, -1480), (3200, -1300), (5200, -1500), (5200, -5200)], (150, 178, 190)); road(c, [(-3400, 470), (0, 450), (3400, 480)], 88); road(c, [(-60, 3000), (-20, 900), (0, 450), (20, -200), (-40, -1300)], 88)
    q = [(560, -1400), (700, -600), (600, 200), (760, 1000), (640, 3200)]; p_ = skia.Path(); p_.moveTo(*q[0]); [p_.quadTo(*q[i], (q[i][0] + q[i + 1][0]) / 2, (q[i][1] + q[i + 1][1]) / 2) for i in range(1, 4)]; p_.lineTo(*q[-1]); c.drawPath(p_, P(Color=C(236, 220, 184), Style=ST, StrokeWidth=130)); c.drawPath(p_, P(Color=C(150, 178, 190), Style=ST, StrokeWidth=104)); serif(c, "KOKURA", -300, 640, 60)
def g_rm(c):
    c.drawRect(R4(-5200, -5200, 5200, 5200), P(Color=C(206, 190, 156))); grid(c); contour(c, 1500, -1500, 1300, 8, 3); contour(c, -1700, 1300, 1200, 8, 5); c.drawRect(R4(-640, -600, 656, 456), P(Color=C(40, 24, 10, 100))); c.drawRect(R4(-640, -620, 640, 440), P(Color=C(112, 66, 52)))
    c.drawRect(R4(-590, -570, 590, 390), P(Color=C(134, 48, 44))); c.drawRect(R4(-540, -520, 540, 340), P(Color=C(214, 176, 104), Style=ST, StrokeWidth=9)); c.drawRect(R4(-640, -620, 640, 440), P(Color=C(*PAPER), Style=ST, StrokeWidth=9))
def chimney(t, i): return lambda c: (cut(c, [(rect(-24, -300, 24, 0), (168, 104, 84)), (rect(-30, -314, 30, -290, 3), (130, 80, 66))], 9), [c.drawCircle(18 * math.sin(q * 4 + i) + q * 60, -320 - q * 150, 22 + q * 46, P(Color=C(120, 122, 126, 190 * (1 - q)))) for q in [((t * .22 + k / 5 + i * .13) % 1) for k in range(5)]])
def factory(c, w, h):
    c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(156, 146, 136))); [c.drawRect(R4(-w / 2 + w * (i + .2) / 6, -h * .74, -w / 2 + w * (i + .8) / 6, -h * .36), P(Color=C(236, 214, 150))) for i in range(6)]
def house(i): return front_face([(222, 206, 176), (206, 188, 160), (214, 196, 178), (196, 184, 160)][i % 4], None, 2)
B29 = (150, 158, 170)
def b29(t, s=150): return lambda c: plane(c, 0, 0, s, 0, 1.0, B29, "bomber", "us", 0.0, t)
class Cloud(Fly):
    """soft paper cloud lying flat in the air (seen from above, like a paper cut-out over the map)"""
def cl(s, k=(214, 218, 222)): return lambda c: (cloud(c, 0, 0, s, 1.0, tuple(v - 22 for v in k)), cloud(c, -s * .05, -s * .08, s * .86, 1.0, k))
def cloudcut(s, k=(208, 212, 217), wire=0): return lambda c: (cloud(c, 0, -s * .5, s, 1.0, tuple(v - 24 for v in k)), cloud(c, -s * .04, -s * .56, s * .88, 1.0, k))
SKYC = [(-430, 150, 250, 190), (-170, 60, 290, 230), (130, 130, 240, 210), (400, 40, 270, 220), (-320, -110, 210, 180), (290, -150, 230, 180), (0, -60, 260, 200)]
def clouds(t, amt, z0=1e9, dx=0):
    """the haze closes over the town; amt 0..1"""
    return [Cut(x + (1 - amt) * (900 if x > 0 else -900) + 16 * math.sin(t * .6 + i) + dx, y, 760, 420, cloudcut(s, (206 - 8 * (i % 3), 210 - 8 * (i % 3), 216 - 8 * (i % 3))), f=1.0, z=z + 8 * math.sin(t * .9 + i * 2), shadow=.35, thick=0, key=y) for i, (x, y, s, z) in enumerate(SKYC)] if amt > .02 else []
def runboard(t):
    rows = [("r1", "x1"), ("r2", "x2"), ("r3", "x3")]
    def fn(c):
        cut(c, [(rect(-170, -66, -156, 0), (110, 80, 56)), (rect(156, -66, 170, 0), (110, 80, 56)), (rect(-250, -250, 250, -52, 12), (246, 238, 214))], 10)
        for i, (r_, x_) in enumerate(rows):
            cx = -164 + i * 164; on = t > t_[r_] - .1; c.drawRoundRect(R4(cx - 70, -236, cx + 70, -68), 10, 10, P(Color=C(*((226, 214, 184) if on else (236, 228, 206))))); txt(c, "RUN", cx, -212, 36, (90, 84, 76) if on else (190, 182, 164)); txt(c, str(i + 1), cx, -140, 116, (60, 66, 80) if on else (200, 192, 172))
            e = clamp((t - t_[x_]) / .18)
            if e > 0: [c.drawLine(cx - sg * 52, -190, cx - sg * 52 + sg * 104 * e, -190 + 104 * e, P(Color=C(196, 50, 42), Style=ST, StrokeWidth=17, StrokeCap=RC)) for sg in (1, -1)]
    return fn
def puff(e): return lambda c: [c.drawCircle(math.cos(a) * 26, math.sin(a) * 20, 24 + 12 * e, P(Color=C(62, 64, 70, 230 * (1 - e)))) for a in (0, 1.3, 2.6, 3.9, 5.2)]
def kokura(t):
    a, z = V1[0] - .3, V1[1] + .1; f = lambda d: pop(t, a + d, z); it = []
    it.append(Box(-280, 250, 330, 130, 130, factory, (120, 112, 106), (128, 118, 110), f(0))); it += [Cut(x, y, 260, 520, chimney(t, i), f=f(.06 + i * .05)) for i, (x, y) in enumerate(((-400, 330), (-270, 350), (-140, 330)))]
    it += [Box(x, y, 110, 74, 84, house(i), (132, 84, 72), (180, 160, 132), f(.1 + i * .03)) for i, (x, y) in enumerate(((140, 270), (290, 300), (440, 260), (200, 130), (360, 110), (-420, 40), (-250, 60), (-90, 90), (90, -20), (-340, -120), (-170, -100), (270, -60)))]
    if t < t_["l3"] + .1 and t > t_["orders"] - .3: it.append(Cut(0, -230, 480, 330, lambda c: card(c, 0, -10, 400, ["ONLY IF YOU", "CAN SEE IT"], "THE ORDERS", None, 0, 0, hc=(60, 66, 84)), f=pop(t, t_["orders"] - .25, t_["l3"] + .05)))
    amt = ease((t - t_["l3"] + .25) / 1.3) * (1 - 0); it += clouds(t, amt) if t > t_["l3"] - .3 else []
    if t > t_["r1"] - .4: it.append(Cut(-10, -330, 540, 290, runboard(t), f=pop(t, t_["r1"] - .35, t_["l4"] - .05)))
    # the bomber passes over the town
    H_ = 420
    if t < t_["r1"] - .2: u = clamp((t - V1[0]) / (t_["r1"] - .2 - V1[0])); it.append(Fly(lerp(420, -160, u), lerp(-420, 60, u), H_ + 10 * math.sin(t * 1.4), 190, b29(t), f=f(.1), ang=-128 + 20 * u))
    elif t < t_["pump"] - .1:
        for r_, k in (("r1", 0), ("r2", 1), ("r3", 2)):
            u = (t - t_[r_] + .2) / 1.0
            if 0 <= u <= 1: sg = 1 if k % 2 == 0 else -1; it.append(Fly(lerp(-820 * sg, 820 * sg, u), 40 - 50 * k, H_, 190, b29(t), f=1.0, ang=0 if sg > 0 else 180, key=-200))
    else:
        u = clamp((t - t_["pump"] + .1) / 1.0); v = ease((t - t_["turns"] + .3) / 1.3); it.append(Fly(lerp(-700, 90, ease(u)) - 900 * v, 20 - 420 * v * v, H_ + 10 * math.sin(t * 1.4), 190, b29(t), f=1.0, ang=lerp(0, 165, v) if v > 0 else 0, key=-200))
        it.append(Cut(290, -270, 300, 330, gauge(lerp(.42, .06, clamp((t - t_["pump"]) / (t_["turns"] - t_["pump"]))), "FUEL", 118), f=pop(t, t_["pump"] - .25, z)))
        if t > t_["fire"] - .7:
            g = np.random.default_rng(6)
            for i in range(9): t0 = t_["fire"] - .6 + i * .2; e = (t - t0) / 1.8; px, py = lerp(-330, 60, i / 8) + float(g.uniform(-60, 60)), 40 + float(g.uniform(-120, 90)); 0 < e < 1 and it.append(Fly(px, py, H_ - 40, 80, puff(e), f=min(1, e * 8), key=-190))
    return it
def man(i, t, arm=None, fc=1): return lambda c: person(c, 0, 0, 92, [(54, 58, 70), (70, 62, 56), (48, 60, 58), (62, 54, 70)][i % 4], 1.0, fc, "hair" if i % 2 else "none", arm, t, i, hatc=(120, 116, 112) if i % 3 else (60, 50, 44), bob=.02)
def rooms(t):
    a, z = V5[0] - .3, V5[1] + .08; f = lambda d: pop(t, a + d, z); it = []; k = ease((t - t_["sky"] + 1.1) / 1.2)
    def wall(c, w, h):
        c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(150, 104, 74))); [c.drawRect(R4(-w / 2 + w * (i + .12) / 5, -h * .9, -w / 2 + w * (i + .88) / 5, -h * .12), P(Color=C(170, 122, 88))) for i in range(5)]; c.drawRect(R4(-150, -h * .94, 150, -h * .2), P(Color=C(226, 206, 164))); c.save(); c.clipRect(R4(-150, -h * .94, 150, -h * .2)); c.translate(0, -h * .5); c.scale(.16, .16); c.translate(-KK[0] - 300, -KK[1]); c.drawPath(REG["jp"], P(Color=C(150, 120, 84))); c.restore(); c.drawRect(R4(-150, -h * .94, 150, -h * .2), P(Color=C(214, 176, 104), Style=ST, StrokeWidth=9))
    it.append(Box(0, 390, 1060, 290, 60, wall, (190, 140, 104), (120, 80, 58), f(0))); it.append(Box(0, 60, 640, 60, 190, lambda c, w, h: c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(96, 60, 44))), (150, 98, 66), (84, 52, 40), f(.08)))
    it += [Cut(x, y, 170, 230, man(i, t, (-30 + 12 * math.sin(t * 6 + i)) if t > t_["powerful"] - .3 and i % 2 == 0 else None, fc), f=f(.12 + i * .05)) for i, (x, y, fc) in enumerate(((-210, 190, 1), (0, 200, 1), (210, 190, -1), (-420, 50, 1), (420, 50, -1)))]; it += [Cut(x, 60, 120, 100, lambda c: c.drawPath(poly([(-34, -4), (28, -10), (34, 2), (-28, 8)]), P(Color=C(250, 246, 232))), f=f(.2), z=62, shadow=0, thick=0, key=59) for x in (-160, 40, 190)]
    if k > 0: it += clouds(t, k)
    v = (t - t_["sky"] + .1) / 1.9
    if 0 < v < 1: it.append(Fly(lerp(-760, 760, v), 10, 430, 190, b29(t), f=1.0, ang=0, key=-200))
    return it
def civk(i, t, arm=None, fc=1): return lambda c: person(c, 0, 0, 84, CIV[i % 8], 1.0, fc, ("hair", "none", "hair", "lady", "hair")[i % 5], arm, t, i * 1.3, hatc=((50, 42, 40), (0, 0, 0), (36, 32, 34), (0, 0, 0), (70, 60, 56))[i % 5], bob=.025)
def today(t):
    a = V6[0] - .3; f = lambda d: pop(t, a + d); it = []; k = 1 - ease((t - t_["luck"] + .3) / 1.5)
    it += [Box(x, y, w, h, 100, glass(col, nx, ny, (236, 226, 180)), (214, 210, 200), tuple(v * .82 for v in col), f(.02 + i * .04)) for i, (x, y, w, h, col, nx, ny) in enumerate(((-430, 300, 170, 270, (170, 176, 180), 4, 6), (-230, 340, 160, 210, (190, 150, 120), 4, 5), (-10, 350, 180, 300, (150, 166, 170), 4, 7), (210, 330, 160, 220, (196, 180, 150), 4, 5), (420, 300, 160, 260, (160, 150, 160), 4, 6)))]
    it += [Cut(x, y, 100, 140, tree, f=f(.1 + i * .03)) for i, (x, y) in enumerate(((-520, 110), (-330, 140), (330, 130), (520, 90)))]
    it.append(Cut(0, 20, 440, 270, sign(["KOKURA TODAY"], (70, 104, 130), 380), f=pop(t, t_["luck"] - .7))); it += [Cut(x, y, 150, 215, civk(i, t, None, fc), f=f(.2 + i * .06)) for i, (x, y, fc) in enumerate(((-340, -70, 1), (-170, -170, 1), (60, -220, 1), (250, -150, -1), (400, -50, -1)))]
    it += clouds(t, k); return it
B_ = lambda vis, fn: (lambda t, side: fn(t) if side == "back" and vis[0] - .4 < t < vis[1] + .12 else [])
STOPS = [dict(at=KK, ground=g_kk, items=lambda t, s: B_(V1, kokura)(t, s) + B_((V6[0], 1e9), today)(t, s), haze=(204, 206, 200)), dict(at=RM, ground=g_rm, items=B_(V5, rooms), haze=(212, 200, 172))]
FLAGS = []; FACES = {}
IN_ = skia.Path(); IN_.moveTo(*S0); IN_.quadTo(YA[0] + 60, YA[1] + 40, YA[0] + 20, YA[1] - 40); IN_.quadTo(KK[0] + 150, (YA[1] + KK[1]) / 2, KK[0] + 8, KK[1] + 6); OUT = route_path([KK, NG], -.12)
heading = lambda p, u: (lambda a, b: math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))(pos_on(p, max(0, u - .01)), pos_on(p, min(1, u + .01)))
uin = lambda t: lerp(.1, .86, ease((t - t_["august"]) / max(1, V1[0] - t_["august"])))
def ROUTES(c, t, al):
    for x, y in (KK, NG): c.drawCircle(x, y, 13, P(Color=C(*PAPER))); c.drawCircle(x, y, 9, P(Color=C(60, 66, 84)))
    if t_["l2"] < t < V1[0] + .6: dotted(c, IN_, uin(t), (60, 70, 96), 9, 32, al)
    if t_["naga"] - .4 < t < t_["clear"] - .6: dotted(c, OUT, ease((t - t_["naga"] - .1) / 1.5), (60, 70, 96), 9, 24, al)
def tagsign(s_, sd, h_):
    """name board whose pole stands exactly on the city's dot; the board hangs to one side"""
    def fn(c): f = skia.Font(CONDF, 84); w = f.measureText(s_) + 50; x0 = 0 if sd > 0 else -w; cut(c, [(rect(-7, -h_ - 60, 7, 0), (110, 80, 56)), (rect(x0 - 10 * (sd > 0), -h_ - 116, x0 + w + 10 * (sd < 0), -h_, 12), (60, 66, 84))], 11); c.drawString(s_, x0 + 25, -h_ - 28, f, P(Color=C(255, 255, 255)))
    return fn
def mclouds(t, k):
    return [Fly(KK[0] + dx * (1 + (1 - k) * 2.6) + 10 * math.sin(t * .7 + i), -KK[1] + dy * (1 + (1 - k) * 2.6), 90 + 14 * i, 330, cl(s, (222 - 7 * i, 225 - 7 * i, 229 - 7 * i)), f=clamp(k * 5), ang=0) for i, (dx, dy, s) in enumerate(((-120, 90, 150), (110, 60, 160), (0, -50, 140)))] if k > .02 else []
def mapitems(t):
    it = []
    if t < V1[0] - .2:
        k = ease((t + .1) / 1.6) if t < t_["l2"] else 1 - ease((t - t_["l2"]) / .8); it += mclouds(t, k)
        if t_["fate"] - .6 < t < t_["l2"] + .3: it += [Cut(p[0], -p[1], 900, 420, tagsign(s_, sd, h_), f=pop(t, t_["cities"] - .35 + i * .22, t_["l2"] + .1), key=-1e6 - i) for i, (p, s_, sd, h_) in enumerate(((KK, "KOKURA", 1, 210), (NG, "NAGASAKI", -1, 120)))]
        if t > t_["l2"]: u = uin(t); x, y = pos_on(IN_, u); it.append(Fly(x, -y, 110, 170, b29(t, 105), f=pop(t, t_["august"] - .2), ang=heading(IN_, u)))
    elif t_["naga"] - .5 < t < t_["clear"] - .3:
        u = ease((t - t_["naga"] - .1) / 1.5) * .9; x, y = pos_on(OUT, u); it.append(Fly(x, -y, 110, 170, b29(t, 80), f=pop(t, t_["naga"] - .3, t_["clear"] - .5), ang=heading(OUT, max(.02, u)), key=-1e7)); it += mclouds(t, 1) if t < WI[0] - .05 else []
    if WI[0] - .05 < t < V5[0]:
        k = 1 - ease((t - t_["clear"] + .75) / .8); it += mclouds(t, k)
        if k < .6: it.append(Cut(KK[0] + 20, -KK[1] + 70, 520, 520, lambda c: (c.translate(0, -170), [c.drawPath(poly([(math.cos(a) * 100, math.sin(a) * 100), (math.cos(a + .14) * 150, math.sin(a + .14) * 150), (math.cos(a + .28) * 100, math.sin(a + .28) * 100)]), P(Color=C(250, 200, 80))) for a in np.arange(0, 6.2, .52) + t * .4], cut(c, [(circ(0, 0, 88), (255, 214, 96))], 11)), f=pop(t, t_["clear"] - .35, V5[0] - .2)))
    if t_["l7"] < t < V6[0] + .1:
        n = 9 + int(clamp((t - t_["l7"] - .15) / max(.4, t_["days"] + .3 - t_["l7"])) * 6.001); it.append(Cut(RM[0] - 330, -RM[1] - 460, 520, 560, lambda c: calendar(c, 0, 0, 400, "AUGUST", str(n), 1.0, 0, 9), f=pop(t, t_["l7"] + .12, V6[0] - .1)))
        if t > t_["surrender"] - .7: it.append(Cut(RM[0] + 130, -RM[1] - 470, 560, 640, lambda c: newspaper(c, 0, 0, 420, 1.0, ["JAPAN", "ANNOUNCES", "SURRENDER"], 0, "NEWS"), f=pop(t, t_["surrender"] - .65, V6[0] - .1)))
    return it
Q = lambda st: (lambda dx, dy, d, yaw, pit, z: pose(st, dx, dy, d, yaw, pit, z)); QK, QR = Q(KK), Q(RM)
CAMZ = [(-.01, KK[0] + 60, KK[1] + 160, 2300, -6, 57, 0), (t_["cities"], KK[0] + 10, KK[1] + 110, 1850, 5, 52, 0), (t_["l2"] + .1, KK[0] + 20, KK[1] + 130, 1900, 5, 53, 0), (t_["august"] + .4, KK[0] + 130, YA[1] + 60, 2100, 0, 56, 0), (t_["kokura"] - .5, KK[0] + 60, KK[1] + 210, 1800, -4, 54, 0),
        (V1[0] + .5, *QK(0, 0, 2150, -5, 42, 120)), (t_["see"], *QK(0, 20, 1750, 6, 35, 170)), (t_["r1"], *QK(0, 0, 1950, -4, 36, 180)), (t_["x3"], *QK(0, 0, 1850, 5, 34, 190)), (t_["falling"], *QK(40, 0, 1750, 7, 33, 210)), (t_["naga"] - .45, *QK(-40, 0, 1950, -6, 35, 220)),
        (t_["naga"] + .2, KK[0] - 60, KK[1] + 170, 1750, 0, 58, 0), (WI[0], KK[0] - 40, KK[1] + 150, 1680, -2, 57, 0), (WI[1] - .05, KK[0] + 40, KK[1] + 90, 1600, 4, 53, 0), ((WI[1] + V5[0]) / 2 + .1, (KK[0] + RM[0]) / 2, (KK[1] + RM[1]) / 2, 2000, 0, 56, 0),
        (V5[0] + .4, *QR(0, 20, 2050, -5, 38, 120)), (t_["powerful"], *QR(0, 40, 1650, 6, 32, 150)), (V5[1], *QR(0, 20, 1850, -4, 34, 200)), (t_["days"], RM[0] - 90, RM[1] + 250, 2150, 0, 54, 60), (V6[0] - .2, RM[0] - 100, RM[1] + 240, 1950, 4, 51, 60), (V6[0] + .5, *QK(0, 0, 2050, -6, 38, 130)), (t_["escaping"], *QK(0, 20, 1700, 5, 31, 170)), (99, *QK(0, 30, 1600, 9, 29, 170))]
def hud(c, t): pass
HUD = [("ONE GREY MORNING", .05, t_["fate"] - .15, .13, 116, INK, GOLD), ("THE FATE OF 2 CITIES", t_["fate"] - .15, t_["l2"] - .02, .13, 108, INK, GOLD), ("9 AUGUST 1945", t_["l2"] + .1, t_["kokura"] - .15, .13, 118, INK, GOLD), ("THE TARGET: KOKURA", t_["kokura"] - .15, t_["orders"] - .1, .13, 108, WH, (60, 66, 84)), ("THEY MUST SEE THE TARGET", t_["orders"] - .1, t_["l3"] - .05, .13, 90, INK, GOLD), ("HAZE AND SMOKE", t_["l3"] + .02, t_["r1"] - .15, .13, 118, WH, (60, 66, 84)), ("RUN 1", t_["r1"] - .15, t_["r2"] - .1, .13, 134, INK, GOLD), ("RUN 2", t_["r2"] - .1, t_["r3"] - .1, .13, 134, INK, GOLD), ("RUN 3", t_["r3"] - .1, t_["x3"] + .3, .13, 134, INK, GOLD), ("3 RUNS. NOTHING.", t_["x3"] + .3, t_["l4"] + .45, .13, 116, WH, RED),
       ("FUEL IS RUNNING OUT", t_["l4"] + .45, t_["fire"] - .4, .13, 104, WH, RED), ("FIRE CREEPS CLOSER", t_["fire"] - .4, t_["turns"] - .15, .13, 106, WH, RED), ("THE BOMBER TURNS AWAY", t_["turns"] - .15, t_["naga"] - .15, .13, 96, WH, (60, 66, 84)), ("TOWARD NAGASAKI", t_["naga"] - .15, WI[0] - .02, .13, 112, WH, INK),
       ("HISTORY IN BIG ROOMS?", t_["l6"] + .1, t_["morning"] - .3, .13, 102, INK, GOLD), ("NO. A GREY SKY.", t_["morning"] - .3, V5[1] + .05, .13, 120, WH, (60, 66, 84)), ("6 DAYS LATER", t_["l7"] + .08, V6[0] - .15, .13, 122, INK, GOLD), ("\"KOKURA'S LUCK\"", V6[0] + .05, t_["chance"] - .2, .13, 118, INK, GOLD)]
STAMPS = [("WHAT IF?", WI[0], WI[1], .13, 160, WH, -6), ("PURE CHANCE", t_["chance"] - .2, 999, .12, 136, GOLD, 4)]
runzoom(globals())
