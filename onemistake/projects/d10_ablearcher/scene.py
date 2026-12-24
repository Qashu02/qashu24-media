"""One Mistake - The Pretend War (Able Archer 83). Dive-into-the-map look."""
import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omkit import *
t_ = T; WG, EG, RA, MO, PO_, AR = [PL[k] for k in ("WG", "EG", "Ramstein", "Moscow", "PO", "AR")]
V1 = (t_["nov"] + .15, t_["l3"] - .05); V2 = (t_["soviet"] - .3, t_["moscow"] - .1); V3 = (t_["l4"] + .35, t_["l5"] - .05); V5 = (t_["l6"] + .3, t_["l7"] - .05); V6 = (t_["review"] - .35, 999); WI = (t_["l5"] - .04, t_["l6"] - .02)
def field(c, seed, name, grass=(176, 190, 146)):
    c.drawRect(R4(-5200, -5200, 5200, 5200), P(Color=C(*grass))); g = np.random.default_rng(seed)
    for _ in range(70): x, y, w, h = float(g.uniform(-3800, 3400)), float(g.uniform(-3800, 3400)), float(g.uniform(200, 620)), float(g.uniform(160, 420)); c.drawRect(RW(x, y, w, h), P(Color=C(*[(196, 200, 142), (160, 178, 126), (214, 202, 146), (150, 170, 120)][int(g.integers(4))], 200))); c.drawRect(RW(x, y, w, h), P(Color=C(110, 124, 84, 120), Style=ST, StrokeWidth=5))
    for _ in range(240): c.drawCircle(float(g.uniform(-4000, 4000)), float(g.uniform(-4000, 3600)), float(g.uniform(20, 80)), P(Color=C(112, 146, 100, 130)))
    grid(c); contour(c, 1500, -1500, 1200, 8, seed); serif(c, name, 0, 640, 46)
def g_wg(c): field(c, 4, "WEST GERMANY"); road(c, [(-3400, 460), (-900, 440), (0, 440), (900, 440), (3400, 480)], 88); road(c, [(80, 3000), (60, 900), (60, 440), (40, 0), (-60, -500), (0, -2200)], 88)
def strip(c, y0, y1): c.drawRect(R4(-3400, y0, 3400, y1), P(Color=C(120, 126, 134))); c.drawRect(R4(-3400, y0, 3400, y1), P(Color=C(250, 250, 246), Style=ST, StrokeWidth=8)); c.drawLine(-3300, (y0 + y1) / 2, 3300, (y0 + y1) / 2, P(Color=C(250, 250, 246), Style=ST, StrokeWidth=10, PathEffect=skia.DashPathEffect.Make([90, 60], 0)))
def g_eg(c): field(c, 7, "EAST GERMANY", (186, 192, 150)); strip(c, 180, 400); road(c, [(-300, -2600), (-260, -800), (-300, 180)], 80)
def g_ra(c, name="RAMSTEIN AIR BASE"): field(c, 11, name); strip(c, -1250, -1000); road(c, [(-3400, 460), (0, 440), (3400, 470)], 88); c.drawRect(R4(-560, -520, 560, 380), P(Color=C(60, 40, 20, 90))); c.drawRect(R4(-560, -530, 560, 370), P(Color=C(92, 108, 122))); [c.drawRect(R4(-560 + i * 140, -530, -560 + i * 140 + 70, 370), P(Color=C(100, 117, 132))) for i in range(8)]; c.drawRect(R4(-560, -530, 560, 370), P(Color=C(*PAPER), Style=ST, StrokeWidth=9))
g_ar = lambda c: g_ra(c, "THE SECRET ARCHIVE")
US_, SU_ = ((112, 104, 72), (84, 78, 52)), ((150, 134, 90), (112, 98, 64))
def sol(i, t, side="us", arm=None, fc=1, bob=0, s=84): a, b = US_ if side == "us" else SU_; return lambda c: person(c, 0, 0, s, a, 1.0, fc, "cap", arm, t, i, legs=b, hatc=(84, 78, 52) if side == "us" else (130, 40, 36), bob=bob)
def exercise(t):
    a, z = V1[0] - .3, V1[1] + .08; f = lambda d: pop(t, a + d, z); it = []
    it += [Cut(x, y, 100, 140, tree, f=f(.03 + i * .03)) for i, (x, y) in enumerate(((-520, 420), (-420, 470), (450, 460), (540, 400), (-560, -200)))]
    it.append(Cut(-250, 230, 330, 190, tent((150, 146, 104), "HQ"), f=f(.05))); it.append(Cut(130, 260, 330, 190, tent((134, 132, 92)), f=f(.1))); it.append(Cut(400, 200, 220, 240, pole("us", t), f=f(.14)))
    it.append(Cut(-120, 40, 400, 230, sign(["EXERCISE", "ABLE ARCHER"], (40, 120, 60), 360), f=pop(t, t_["archer"] - .6, z)))
    it += [Cut(lerp(-700, 560, clamp((t - V1[0]) / 8)) - i * 300, -190, 280, 120, tank(t, mark=(250, 250, 246)), f=f(.2 + i * .1)) for i in range(2)]
    if t > t_["secret"] - .2: it.append(Cut(-300, -260, 260, 210, lambda c: card(c, 0, -10, 230, ["X7#Q", "9ZK!"], "SECRET", None, 0, -5), f=pop(t, t_["secret"] - .15, z)))
    if t > t_["radio"] - .2:
        def radio(c): cut(c, [(rect(-90, -110, 90, 0, 10), (96, 104, 84)), (rect(66, -230, 72, -108), (60, 62, 66))], 9); c.drawCircle(-40, -58, 32, P(Color=C(50, 54, 46))); [c.drawCircle(30 + 24 * i, -34, 8, P(Color=C(230, 210, 120))) for i in range(2)]; e = clamp((t - t_["radio"] - .25) / .2); c.drawLine(-110, -130, lerp(-110, 110, e), lerp(-130, 20, e), P(Color=C(*RED), Style=ST, StrokeWidth=16, StrokeCap=RC)) if e > 0 else None
        it.append(Cut(0, -290, 240, 260, radio, f=pop(t, t_["radio"] - .15, z)))
    if t > t_["climb"] - .3:
        def ladder(c):
            u = ease((t - t_["climb"]) / max(.5, t_["highest"] + .2 - t_["climb"])); k = 5 - int(u * 4.001); cut(c, [(rect(-70, -330, 70, 0, 8), (240, 232, 206))], 10)
            for i in range(5): on = 5 - i >= k; c.drawRoundRect(R4(-58, -62 - i * 62, 58, -10 - i * 62), 8, 8, P(Color=C(*((214, 204, 178), (70, 150, 96), (230, 200, 70), (240, 140, 50), (214, 50, 40), (214, 50, 40))[min(5, i + 1)] if on else (206, 196, 168)))); txt(c, str(5 - i), 0, -36 - i * 62, 44, (255, 255, 255) if on else (150, 140, 116))
        it.append(Cut(320, -240, 190, 360, ladder, f=pop(t, t_["climb"] - .25, z)))
    it += [Cut(x, y, 150, 200, sol(i, t, "us", None, fc, .06), f=f(.3 + i * .06)) for i, (x, y, fc) in enumerate(((-420, 20, 1), (230, 40, -1), (500, -60, -1)))]
    return it
def eastbase(t):
    a, z = V2[0] - .3, V2[1] + .08; f = lambda d: pop(t, a + d, z); it = []
    it += [Cut(x, y, 100, 140, tree, f=f(.03 + i * .03)) for i, (x, y) in enumerate(((-540, 330), (-430, 390), (460, 380), (560, 320)))]; it.append(Box(-150, 260, 300, 130, 110, front_face((170, 150, 120), None, 4), (110, 90, 80), (124, 108, 86), f(.05))); it.append(Cut(230, 280, 130, 335, tower, f=f(.08))); it.append(Cut(60, 200, 220, 240, pole("su", t), f=f(.12)))
    it += [Cut(x, y, 380, 170, parkedjet((168, 176, 184), "su"), f=f(.12 + i * .07)) for i, (x, y) in enumerate(((-330, -20), (90, -60), (380, -190), (-110, -210)))]; it.append(Cut(-470, -230, 210, 170, siren(t), f=f(.3)))
    it += [Cut(x + 60 * math.sin(t * 4 + i * 2), y, 150, 200, sol(i, t, "su", -50 + 26 * math.sin(t * 14 + i), 1 if i % 2 else -1, .1), f=f(.26 + i * .06)) for i, (x, y) in enumerate(((-200, -100), (230, -130), (40, -330), (-330, -380), (330, -350)))]
    return it
def perro(t, arm=None, extra=None): return lambda c: person(c, 0, 0, 104, (70, 92, 134), 1.0, 1, "cap", arm, t, 0, legs=(54, 70, 104), hatc=(48, 62, 96), extra=extra)
def binoc(c, s): cut(c, [(rect(s * .12, -s * 1.78, s * .5, -s * 1.62, s * .05), (40, 42, 48))], s * .07)
def office(t):
    a, z = V3[0] - .3, V3[1] + .08; f = lambda d: pop(t, a + d, z); it = []; w = t > t_["watches"] - .15
    it.append(Box(0, 300, 860, 250, 60, lambda c, w_, h: (c.drawRect(R4(-w_ / 2, -h, w_ / 2, 0), P(Color=C(150, 164, 172))), c.drawRect(R4(-330, -h * .88, 330, -h * .2), P(Color=C(226, 206, 164))), c.save(), c.clipRect(R4(-330, -h * .88, 330, -h * .2)), c.translate(-90, -h * .5), c.scale(.16, .16), c.translate(-PO_[0], -PO_[1]), c.drawPath(REG["su"], P(Color=C(204, 60, 50))), c.drawPath(REG["de"], P(Color=C(120, 140, 170))), c.restore(), c.drawRect(R4(-330, -h * .88, 330, -h * .2), P(Color=C(120, 84, 56), Style=ST, StrokeWidth=10))), (180, 192, 198), (120, 134, 142), f(0)))
    it.append(Box(230, 40, 260, 90, 100, lambda c, w_, h: (c.drawRect(R4(-w_ / 2, -h, w_ / 2, 0), P(Color=C(150, 100, 66))), txt(c, "PERROOTS", 0, -h * .5, 40, (250, 240, 210))), (190, 140, 96), (110, 72, 48), f(.1)))
    if t > t_["reports"] - .3 and not w: it += [Cut(170 + i * 60, 70, 130, 120, lambda c, i=i: card(c, 0, 0, 120, ["ALERT!"], "REPORT", None, 0, -6 + i * 8, hc=(190, 40, 36)), f=pop(t, t_["reports"] - .25 + i * .14, z), z=90, shadow=.3, key=39 - i) for i in range(3)]
    it.append(Cut(0, -90, 210, 270, perro(t, -40 if w else None, binoc if w else None), f=pop(t, t_["leonard"] - .35, z)))
    if t > t_["boss"] - .3 and t < t_["day1"]: it.append(Cut(-330, -110, 210, 270, lambda c: person(c, 0, 0, 108, (84, 104, 146), 1.0, 1, "cap", -34 + 8 * math.sin(t * 9), t, 0, legs=(60, 76, 112), hatc=(52, 66, 100)), f=pop(t, t_["boss"] - .25, t_["day1"] - .05)))
    if t_["should"] - .2 < t < t_["watches"]: it += [Cut(-330 + (k - 1) * 70, -110, 90, 130, lambda c, k=k: (c.rotate(-12 + 12 * k), txt(c, "?", 0, -60, 130, (214, 50, 40))), f=pop(t, t_["should"] - .15 + k * .1, t_["watches"] - .1), z=250 + 14 * math.sin(t * 4 + k), shadow=0, thick=0) for k in range(3)]
    if t > t_["day1"] - .3: n = sum(t > t_[f"day{i}"] - .05 for i in range(1, 6)); it.append(Cut(-245, -130, 420, 220, lambda c: (c.scale(.84, .84), dayboard(n)(c)), f=pop(t, t_["day1"] - .28, z)))
    return it
def fear(t):
    a, z = V5[0] - .3, V5[1] + .08; f = lambda d: pop(t, a + d, z); it = []; n = t > t_["contag"] - .5; n2 = t > t_["nervous"] - .1; m = t > t_["muscles"] - .4
    it += [Cut(x, y, 100, 140, tree, f=f(.03 + i * .03)) for i, (x, y) in enumerate(((-540, 400), (-60, 430), (60, 460), (540, 400)))]
    it.append(Cut(-300, 200, 220, 240, pole("su", t), f=f(.08))); it.append(Cut(300, 200, 220, 240, pole("us", t), f=f(.1)))
    it.append(Cut(-300 + (5 * math.sin(t * 50) if n else 0), -40, 230, 300, lambda c: (sol(0, t, "su", -60 if n else None, 1, 0, 112)(c), n and [c.drawPath(poly([(60 + i * 18, -230 - 20 * ((t * 2 + i / 2) % 1)), (68 + i * 18, -212 - 20 * ((t * 2 + i / 2) % 1)), (54 + i * 18, -212 - 20 * ((t * 2 + i / 2) % 1))]), P(Color=C(90, 170, 220))) for i in range(2)]), f=f(.14)))
    it.append(Cut(300 + (5 * math.sin(t * 47) if n2 and not m else 0), -40, 230, 300, sol(1, t if m else 0, "us", -70 + 20 * math.sin(t * 8) if m else None, -1, 0, 112), f=f(.18)))
    if n2 and not m: it += [Cut(250 + k * 100, -41, 60, 60, lambda c: c.drawPath(poly([(0, -26), (13, 0), (-13, 0)]), P(Color=C(90, 170, 220))), f=1.0, z=232 + 34 * ((t * 2 + k / 2) % 1), shadow=0, thick=0) for k in range(2)]
    if m: it += [Cut(sg * 330, -230, 280, 120, tank(t, ((112, 122, 90), (150, 134, 90))[i], -sg, ((250, 250, 246), (204, 30, 24))[i]), f=pop(t, t_["muscles"] - .4 + i * .15, z)) for i, sg in enumerate((1, -1))]; it += [Cut(sg * 170, -360, 280, 120, tank(t, ((112, 122, 90), (150, 134, 90))[i], -sg, ((250, 250, 246), (204, 30, 24))[i]), f=pop(t, t_["muscles"] - .1 + i * .15, z)) for i, sg in enumerate((1, -1))]
    if t > t_["proven"] - .3: it.append(Cut(0, -120, 330, 230, sign(["\"SEE?", "I WAS RIGHT!\""], (190, 66, 52), 290), f=pop(t, t_["proven"] - .25, z)))
    return it
def archive(t):
    a, z = V6[0] - .3, 1e9; f = lambda d: pop(t, a + d, z); it = []; h = t > t_["hair"] - .2
    it += [Box(x, 260, 170, 270, 110, lambda c, w, h_: (c.drawRect(R4(-w / 2, -h_, w / 2, 0), P(Color=C(134, 146, 134))), [(c.drawRect(R4(-w * .42, -h_ * (.96 - i * .24), w * .42, -h_ * (.76 - i * .24)), P(Color=C(158, 170, 156))), c.drawRect(R4(-16, -h_ * (.88 - i * .24), 16, -h_ * (.84 - i * .24)), P(Color=C(80, 88, 80)))) for i in range(4)]), (170, 182, 168), (100, 112, 100), f(i * .05)) for i, x in enumerate((-400, -210, 210, 400))]
    it.append(Cut(0, 20, 460, 420, lambda c: card(c, 0, -10, 400, ["RELATIONS", "ON A HAIR", "TRIGGER"] if h else ["SECRET", "REVIEW"], "1990", None, t - t_["review"], -3, h=330), f=f(.12)))
    if t > t_["nobody"] - .3: it += [Cut(x, y, 150, 215, civ(i, t, None, 1 if x < 0 else -1, .03), f=pop(t, t_["nobody"] - .3 + i * .08)) for i, (x, y) in enumerate(((-265, -170), (-140, -270), (140, -260), (265, -160), (0, -330)))]
    if t > t_["knew"] - .5: it += [Cut(x, y, 80, 130, lambda c: txt(c, "?", 0, -60, 110, (214, 50, 40)), f=pop(t, t_["knew"] - .45 + i * .09), z=196 + 12 * math.sin(t * 4 + i), shadow=0, thick=0) for i, (x, y) in enumerate(((-265, -171), (-140, -271), (140, -261), (265, -161)))]
    return it
B_ = lambda vis, fn: (lambda t, side: fn(t) if side == "back" and vis[0] - .4 < t < vis[1] + .1 else [])
i_wg = B_(V1, exercise)
i_ra = lambda t, side: B_(V3, office)(t, side)
FE = ll(50.6, 10.6)
def g_fe(c):
    field(c, 15, ""); c.drawRect(R4(-5200, -5200, 0, 5200), P(Color=C(204, 60, 50, 46))); c.drawRect(R4(0, -5200, 5200, 5200), P(Color=C(60, 90, 160, 46))); c.drawLine(0, -5200, 0, 5200, P(Color=C(*PAPER), Style=ST, StrokeWidth=26)); c.drawLine(0, -5200, 0, 5200, P(Color=C(*RED), Style=ST, StrokeWidth=13, PathEffect=skia.DashPathEffect.Make([60, 34], 0))); serif(c, "EAST", -230, 330, 40); serif(c, "WEST", 230, 330, 40)
STOPS = [dict(at=FE, ground=g_fe, items=B_(V5, fear), haze=(202, 208, 180)), dict(at=WG, ground=g_wg, items=i_wg, haze=(202, 208, 180)), dict(at=EG, ground=g_eg, items=B_(V2, eastbase), haze=(206, 210, 184)), dict(at=RA, ground=g_ra, items=i_ra, haze=(202, 208, 180)), dict(at=AR, ground=g_ar, items=B_((V6[0], 1e9), archive), haze=(202, 208, 180))]
FLAGS = [("su", "su", -1, 999)]
FACES = {"su": ("SUface", .05, t_["l2"] + .1, [(-1, "scared", (-.6, .3)), (t_["pretend"] - .1, "neutral", (-.6, .3))]), "su2": ("SUface", t_["l3"] + .1, V2[0] - .1, [(-1, "shocked", (-.6, .3))]), "su3": ("SUface", V2[1] + .3, t_["l4"] + .3, [(-1, "scared", (-.6, .3))]), "su4": ("SUface", WI[0], WI[1] + .1, [(-1, "angry", (-.6, .2))])}
IGB = [ll(a, b) for a, b in ((53.96, 10.9), (53.4, 10.9), (53.1, 11.4), (52.85, 10.8), (52.4, 10.95), (51.9, 10.65), (51.5, 10.3), (51.3, 9.95), (50.95, 10.05), (50.55, 10.0), (50.4, 10.6), (50.3, 11.1), (50.45, 11.5), (50.35, 11.95))]
def ROUTES(c, t, al):
    q = poly(IGB, False); c.drawPath(q, P(Color=C(*PAPER), Style=ST, StrokeWidth=15, StrokeJoin=RJ)); c.drawPath(q, P(Color=C(*RED), Style=ST, StrokeWidth=9, StrokeJoin=RJ, PathEffect=skia.DashPathEffect.Make([24, 10], 0)))
    for s_, la, lo_ in (("WEST", 50.3, 8.6), ("EAST", 52.55, 12.2)): x, y = ll(la, lo_); serif(c, s_, x, y, 24)
def mapitems(t):
    it = []
    if t < t_["l2"] + .1:
        pr = t > t_["pretend"] - .15
        it += [Cut(WG[0] - 110 + (i % 3) * 90, -WG[1] - 120 + (i // 3) * 90, 130, 60, lambda c, i=i: (c.scale(.5, .5), tank(t, mark=(250, 250, 246))(c)), f=pop(t, -.2 + i * .07, t_["l2"] + .05)) for i in range(6)]
        it.append(Cut(WG[0] + 130, -WG[1] - 330, 460, 330, lambda c: label("PRETEND!" if pr else "WAR?!", (40, 120, 60) if pr else (190, 40, 36))((c.scale(2.0, 2.0), c)[1]), f=pop(t, (t_["pretend"] - .15) if pr else t_["scariest"] - .2, t_["l2"] + .05)))
    if t_["moscow"] - .2 < t < t_["l4"] + .3: it.append(Cut(MO[0] - 330, -MO[1] - 330, 460, 330, lambda c: label("PRETEND???", (190, 40, 36))((c.scale(2.0, 2.0), c)[1]), f=pop(t, t_["moscow"] + .1, t_["l4"] - .15)))
    return it
def overmap(c, t, cam, al):
    if t_["l3"] < t < V2[0] + .2: x, y, _ = cam.pt(v3(WG[0], -WG[1], 40)); [c.drawCircle(x, y, (40 + 260 * q) * Z, P(Color=C(214, 40, 34, 220 * (1 - q)), Style=ST, StrokeWidth=9 * Z)) for q in [((t * 1.2 + k / 3) % 1) for k in range(3)]]
    if WI[0] - .05 < t < WI[1] + .3:
        for i, (a, b) in enumerate((((-420, -2300), (900, -2500)), ((900, -2400), (-450, -2350)), ((-300, -2150), (800, -2250)), ((760, -2200), (-380, -2100)), ((-520, -2450), (980, -2600)))): u = clamp((t - WI[0] - i * .1) / 1.7); u > .01 and arc_missile(c, cam, a, b, u * .96, 330 + i * 30, 44)
def over(c, t, cam, j): pass
def hud(c, t):
    if t_["climb"] - .15 < t < t_["l3"] + .05: u = ease((t - t_["climb"]) / max(.5, t_["highest"] + .2 - t_["climb"])); board(c, [("PRETEND ALERT", f"DEFCON {5 - int(u * 4.001)}", True, 1)], .13, 104, (240, 80, 60) if u > .99 else GOLD)
Q = lambda st: (lambda dx, dy, d, yaw, pit, z: pose(st, dx, dy, d, yaw, pit, z)); QG, QE, QR, QA = Q(WG), Q(EG), Q(RA), Q(AR)
CAMZ = [(-.01, WG[0] + 420, WG[1] + 40, 2000, -6, 56, 0), (t_["pretend"], WG[0] + 200, WG[1] + 30, 1300, 5, 50, 0), (t_["l2"] + .1, WG[0] + 80, WG[1] + 20, 1050, 6, 49, 0), (V1[0] + .4, *QG(-20, 0, 2050, -5, 38, 80)), (t_["secret"], *QG(-40, 60, 1650, 6, 32, 110)), (t_["climb"], *QG(20, 90, 1600, -7, 31, 120)), (V1[1], *QG(50, 60, 1550, -9, 31, 130)),
        (t_["l3"] + .5, 200, EG[1] - 60, 1900, 0, 58, 0), (V2[0] + .35, *QE(0, 0, 2050, 5, 38, 80)), (V2[1], *QE(0, 30, 1550, -8, 31, 110)), (t_["moscow"] + .35, MO[0] - 330, MO[1] + 60, 1500, 0, 58, 0), (t_["l4"] + .02, MO[0] - 330, MO[1] + 50, 1380, 4, 56, 0),
        (V3[0] + .35, *QR(0, 0, 1950, -5, 37, 90)), (t_["reports"], *QR(60, 40, 1500, 7, 30, 120)), (t_["should"], *QR(-90, 60, 1400, -7, 28, 130)), (t_["day1"], *QR(-60, 60, 1300, 6, 28, 120)), (V3[1], *QR(-20, 70, 1300, 9, 28, 120)), (WI[0] + .5, 200, EG[1] - 20, 2100, 4, 58, 0), (WI[1] - .1, 200, EG[1] - 30, 1950, -4, 55, 0),
        (V5[0] + .25, *Q(FE)(0, -20, 1950, -5, 37, 90)), (t_["muscles"], *Q(FE)(0, 40, 1600, 6, 31, 120)), (V5[1], *Q(FE)(0, 60, 1500, 8, 30, 120)), ((V5[1] + V6[0]) / 2, (FE[0] + AR[0]) / 2, (FE[1] + AR[1]) / 2, 1100, 0, 60, 0), (V6[0] + .3, *QA(0, 20, 1900, -5, 36, 100)), (t_["hair"], *QA(0, 20, 1350, 6, 28, 140)), (99, *QA(0, 70, 1350, 9, 28, 120))]
WASHES = [WI]
HUD = [("THE COLD WAR, 1983", .05, t_["scariest"] - .25, .13, 108, INK, GOLD), ("ITS SCARIEST MOMENT", t_["scariest"] - .25, t_["pretend"] - .15, .13, 104, WH, RED), ("WAS ONLY PRETEND", t_["pretend"] - .15, t_["l2"] - .02, .13, 112, WH, (40, 120, 60)), ("NATO PRACTISES NUCLEAR WAR", t_["l2"] + .05, t_["secret"] - .15, .13, 84, INK, GOLD), ("SECRET CODES", t_["secret"] - .15, t_["radio"] - .1, .13, 120, INK, GOLD), ("RADIO SILENCE", t_["radio"] - .1, t_["climb"] - .15, .13, 120, INK, GOLD),
       ("IT LOOKED TOO REAL", t_["l3"] + .05, V2[0] - .05, .13, 106, WH, RED), ("SOVIET PLANES ON HIGH ALERT", V2[0] - .05, t_["moscow"] - .1, .13, 84, WH, RED), ("MOSCOW ISN'T SURE", t_["moscow"] - .1, t_["l4"], .13, 108, INK, GOLD), ("LEONARD PERROOTS, US AIR FORCE", t_["l4"] + .2, t_["boss"] - .2, .13, 78, INK, GOLD), ("LOAD UP TOO?", t_["boss"] - .2, t_["watches"] - .15, .13, 120, WH, RED), ("HE WATCHES. CAREFULLY.", t_["watches"] - .15, t_["day1"] - .1, .13, 92, WH, (40, 120, 60)), ("5 LONG DAYS", t_["day1"] - .1, t_["ends"] - .1, .13, 124, INK, GOLD), ("IT ENDS", t_["ends"] - .1, t_["l5"] - .05, .13, 130, WH, (40, 120, 60)),
       ("FEAR IS CONTAGIOUS", t_["l6"] + .1, t_["muscles"] - .3, .13, 106, INK, GOLD), ("MUSCLES MAKE IT WORSE", t_["muscles"] - .3, V5[1] + .05, .13, 96, WH, RED), ("YEARS LATER", t_["l7"] + .05, t_["review"] - .1, .13, 124, INK, GOLD), ("A SECRET REVIEW", t_["review"] - .1, t_["hair"] - .2, .13, 112, INK, GOLD), ("ON A HAIR TRIGGER", t_["hair"] - .2, t_["nobody"] - .1, .13, 108, WH, RED)]
STAMPS = [("WHAT IF?", WI[0], WI[1], .13, 160, WH, -6), ("NOBODY KNEW", t_["nobody"] - .1, 999, .12, 140, GOLD, 4)]
runzoom(globals())
