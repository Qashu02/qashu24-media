"""One Mistake - The Ignored Blip (Pearl Harbor radar, 1941). Dive-into-the-map look."""
import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omkit import *
t_ = T
OP, HQ, HB = -1600, 0, 1750                                              # canvas y of the radar hill, the information center, the harbor (one island ground)
V1 = (t_["l2"] + .75, t_["l3"] - .05); V2 = (t_["l3"] + .55, t_["l4"] - .1); V3 = (t_["planes"] - .45, t_["l5"] - .08); V4 = (t_["l5"] + .28, t_["l6"] - .1); V5 = (t_["l6"] + .45, t_["l7"] - .1); V6 = (t_["plaque"] - .1, 999)
WI = (t_["l5"] - .04, t_["l6"] - .02)
def ground(c):
    c.drawRect(R4(-5200, -5200, 5200, 5200), P(Color=C(160, 186, 194))); grid(c); isl = [(-900, -2550), (-200, -2700), (700, -2500), (1250, -1700), (1500, -700), (2300, 100), (2700, 900), (1900, 1500), (1100, 1900), (700, 2650), (-300, 2700), (-1200, 2300), (-1700, 1500), (-1650, 500), (-2000, -600), (-1500, -1700)]
    q = skia.Path(); n = len(isl); m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); q.moveTo(*m(isl[-1], isl[0])); [q.quadTo(*isl[i], *m(isl[i], isl[(i + 1) % n])) for i in range(n)]; q.close()
    for w_, col in ((230, (178, 202, 206)), (110, (198, 216, 212)), (34, (240, 220, 176))): c.drawPath(q, P(Color=C(*col), Style=ST, StrokeWidth=w_, StrokeJoin=RJ))
    c.drawPath(q, P(Color=C(186, 196, 146))); c.drawPath(q, P(Color=C(160, 44, 34), Style=ST, StrokeWidth=7, PathEffect=skia.DashPathEffect.Make([44, 22, 8, 22], 0))); g = np.random.default_rng(3); c.save(); c.clipPath(q, doAntiAlias=True)
    for _ in range(260): c.drawCircle(float(g.uniform(-2000, 2600)), float(g.uniform(-2700, 2700)), float(g.uniform(20, 110)), P(Color=C(146, 170, 116, 90)))
    contour(c, -250, OP - 250, 800, 8, 5); contour(c, 1100, -500, 900, 8, 6); contour(c, -1150, 300, 700, 7, 7)
    bay = skia.Path(); bay.moveTo(-160, 2900); bay.cubicTo(-160, 2450, -100, 2300, -260, 2150); bay.cubicTo(-900, 2050, -820, 1500, -420, 1480); bay.cubicTo(-100, 1360, 260, 1380, 520, 1500); bay.cubicTo(900, 1620, 760, 2050, 240, 2140); bay.cubicTo(80, 2280, 120, 2450, 120, 2900); bay.close()
    c.drawPath(bay, P(Color=C(236, 214, 170), Style=ST, StrokeWidth=28)); c.drawPath(bay, P(Color=C(136, 176, 194)))
    for _ in range(60): x, y = float(g.uniform(-600, 640)), float(g.uniform(1560, 2080)); c.drawLine(x, y, x + 50, y, P(Color=C(226, 238, 240, 170), Style=ST, StrokeWidth=5, StrokeCap=RC))
    c.restore(); road(c, [(-60, OP + 420), (60, OP + 700), (-40, -500), (0, -260), (0, 260), (60, 700), (0, 1300)], 92); road(c, [(-1500, OP + 330), (-600, OP + 300), (500, OP + 300), (1250, OP + 420)], 74); road(c, [(-1600, HQ + 330), (-500, HQ + 300), (600, HQ + 300), (2300, HQ + 420)], 88); road(c, [(-1300, 1290), (0, 1300), (1300, 1330)], 80)
    blocks(c, 4, 110, (-1300, 380, 1500, 1200), [(196, 120, 84), (214, 178, 128), (190, 170, 140)], [(-160, 0, 160, 1300), (-560, 240, 560, 420)])
    serif(c, "FORT SHAFTER", -330, HQ + 430, 36); serif(c, "PEARL HARBOR", 0, 2230, 62, (60, 86, 104)); serif(c, "PACIFIC OCEAN", 300, -3150, 130, (70, 92, 104)); serif(c, "OAHU", -1100, -900, 130)
at = lambda cy, y: -cy + y
SOL = [((150, 140, 96), (112, 104, 70)), ((132, 126, 88), (98, 92, 64))]
def gi(i, arm=None, fc=1, t=0, hat="cap", bob=.0, extra=None): a, b = SOL[i % 2]; return lambda c: person(c, 0, 0, 88, a, 1.0, fc, hat, arm, t, i, legs=b, hatc=(92, 88, 60), bob=bob, extra=extra)
def hut(col, sign=None, win=2): return front_face(col, sign, win)
def opana(t):
    a, z = V1[0] - .3, V1[1] + .1; f = lambda d: pop(t, a + d, z); hot = .5 + .5 * math.sin(t * 15) if t > t_["biggest"] - .1 else 0; big = t > t_["biggest"] - .1; it = []; Y = lambda y: at(OP, y); g = ease((t - t_["biggest"] + .1) / .5)
    it += [Cut(x, Y(y), 170, 210, palm, f=f(.05 + i * .05)) for i, (x, y) in enumerate(((-460, 330), (430, 380), (-250, 420), (520, 40)))]
    it.append(Cut(-190, Y(170), 240, 380, mast(t, hot), f=f(0))); it.append(Box(-430, Y(20), 180, 100, 80, hut((112, 124, 90), None, 2), (150, 160, 124), (84, 94, 66), f(.12))); it.append(Cut(lerp(-760, 760, clamp((t - V1[0]) / 6)), Y(-330), 220, 110, truck(t), f=f(.4)))
    it.append(Cut(210, Y(40), 340, 420, scope(t, [(.3, -.42, .06 + .13 * g, 1)] + ([(.16, -.5, .1 * g, 1), (.44, -.36, .1 * g, 1)] if big else []), "7:02" if t > t_["at702"] - .05 else "RADAR", 140), f=f(.18), key=Y(41)))
    for i, x in enumerate((20, 420)): it.append(Cut(x, Y(-110 - i * 50), 160, 210, gi(i, (-50 + 26 * math.sin(t * 13 + i)) if big else (-15 if i == 0 else None), 1 if i == 0 else -1, t if big else 0, bob=.08 if big else 0), f=f(.26 + i * .08)))
    return it
def cup(c, s):
    cut(c, [(rect(s * .72, -s * 1.44, s * .98, -s * 1.14, s * .05), (190, 66, 52))], s * .07); c.drawArc(R4(s * .92, -s * 1.4, s * 1.1, -s * 1.2), -90, 180, False, P(Color=C(190, 66, 52), Style=ST, StrokeWidth=s * .05))
    for i in range(3): q = (T_[0] * .8 + i / 3) % 1; c.drawCircle(s * (.78 + i * .06), -s * (1.5 + .35 * q), s * (.05 + .05 * q), P(Color=C(255, 255, 255, 170 * (1 - q))))
T_ = [0]
def center(t, wi=False):
    a, z = (V4[0] - .2, V4[1] + .1) if wi else (V2[0] - .3, V2[1] + .1); f = lambda d: pop(t, a + d, z); it = []; Y = lambda y: at(HQ, y)
    it += [Cut(x, Y(y), 170, 210, palm, f=f(.04 + i * .05)) for i, (x, y) in enumerate(((-560, 200), (560, 240), (520, -160)))]
    it.append(Box(-60, Y(210), 560, 190, 130, hut((206, 190, 150), "INFORMATION CENTER", 6), (150, 84, 66), (160, 146, 112), f(0)))
    for i, x in enumerate((-400, -180)): it.append(Box(x, Y(0), 170, 70, 70, desk, (190, 160, 116), (120, 96, 66), f(.1 + i * .05)))
    if not wi:
        if t > t_["staff"] - .3: it.append(Cut(-290, Y(-140), 330, 200, sign(["GONE TO", "BREAKFAST"], (190, 66, 52), 290), f=pop(t, t_["breakfast"] - .25, t_["call"] + .2)))
        it.append(Box(230, Y(-30), 230, 80, 90, desk, (190, 160, 116), (120, 96, 66), f(.2))); it.append(Cut(290, Y(-10), 190, 170, lambda c: (c.translate(0, -80), phone(c, 0, 0, 60, t - t_["call"], 1.0, ringing=t < t_["call"] + .35)), f=f(.26), shadow=.4, key=Y(-31)))
        for k_, (key, tag, dx) in enumerate((("tyler", "NEW", 250), ("untr", "UNTRAINED", 285))):
            t0 = t_["tyler"] + .3; it.append(Cut(dx, Y(-215 - k_ * 105), 260, 130, label(tag, ((60, 110, 160), (190, 66, 52))[k_]), f=pop(t, t0, t_["dont"] - .1)))
        if t > t_["bombers"] - 1.3:
            for i in range(3): u = clamp((t - t_["bombers"] + 1.3) / 2.6); it.append(Fly(560 - u * 900 + i * 130, Y(60 - i * 70), 300 + 12 * math.sin(t * 4 + i), 200, topplane(120, "bomber", (150, 160, 140), "us", t), f=clamp((t - t_["bombers"] + 1.3) / .2) * (1 - ease((t - t_["dont"] - .1) / .2)), ang=180))
        it.append(Cut(70, Y(-170), 200, 250, lambda c: person(c, 0, 0, 100, (150, 140, 96), 1.0, 1, "cap", 0 if t > t_["dont"] - .2 else None, t, 0, legs=(112, 104, 70), hatc=(92, 88, 60), extra=cup if t > t_["dont"] - .2 else None), f=pop(t, t_["call"] + .1, z)))
    else:
        it.append(Cut(230, Y(-60), 210, 170, siren(t), f=f(.1))); it += [Cut(x + 30 * math.sin(t * 6 + i * 2), Y(y), 170, 230, gi(i, -50 + 30 * math.sin(t * 15 + i), 1 if i % 2 else -1, t, ("cap", "none")[i % 2], .12), f=f(.12 + i * .06)) for i, (x, y) in enumerate(((-420, -150), (-230, -260), (20, -160), (380, -230), (-60, -420)))]
    return it
def harbor(t):
    a, z = V3[0] - .3, V3[1] + .08; f = lambda d: pop(t, a + d, z, dn=.18); it = []; Y = lambda y: at(HB, y)
    it += [Cut(x, Y(y), 170, 210, palm, f=f(.03 + i * .03)) for i, (x, y) in enumerate(((-480, 420), (-160, 440), (260, 430), (520, 400)))]
    it += [Cut(x, Y(y), 300, 190, warship(t, 100, "us", i), f=f(.06 + i * .05)) for i, (x, y) in enumerate(((-330, 110), (60, 140), (380, 60), (-140, -110), (250, -150)))]
    u = (t - V3[0] - .1) / 2.2
    for i in range(9): r, cidx = i // 3, i % 3; it.append(Fly(-420 + cidx * 330 + r * 90 + u * 300, Y(1050 - r * 330 - u * 1500 + cidx * 70), 330 + 24 * math.sin(t * 5 + i), 130, topplane(95, t=t), f=clamp((t - V3[0] + .35) / .2), ang=78))
    return it
def expect(t):
    a, z = V5[0] - .3, V5[1] + .1; f = lambda d: pop(t, a + d, z); it = []; Y = lambda y: at(OP, y); g = t > t_["good"] - .3; fz = pop(t, V5[0] - .1, z)
    it += [Cut(x, Y(y), 170, 210, palm, f=f(.03 + i * .04)) for i, (x, y) in enumerate(((-470, 330), (450, 380), (-250, 430)))]; it.append(Cut(-370, Y(190), 240, 380, mast(t, 0), f=f(0)))
    def big(c):
        scope(t, [] if g or t > t_["giant"] - .1 else [(.25 + .1 * math.sin(t * 2), -.35 + .12 * math.sin(t * 3), .06 + .02 * math.sin(t * 9), 1)], "GOOD NEWS?" if g else "WHAT IS IT?", 210)(c)
        e = clamp(upop(t - t_["giant"] + .1), 0, 1.12)
        if e > 0: c.save(); c.translate(0, -300); c.scale(e, e); c.drawCircle(0, 0, 118, P(Color=C(90, 255, 140, 120), MaskFilter=blurp(20))); c.drawCircle(0, 0, 100, P(Color=C(206, 255, 214))); draw_face(c, 0, 0, 120, "happy" if g else "smug", t, 0.0); c.restore()
    it.append(Cut(90, Y(60), 520, 600, big, f=f(.08))); it.append(Cut(-190, Y(-230), 170, 230, gi(0, -30 if g else None, 1, t if g else 0, bob=.06), f=f(.2))); it.append(Cut(370, Y(-250), 170, 230, gi(1, -30 if g else None, -1, t if g else 0, bob=.06), f=f(.26)))
    return it
def resort(t):
    a, z = V6[0] - .25, 1e9; f = lambda d: pop(t, a + d, z); it = []; Y = lambda y: at(OP, y)
    it += [Cut(x, Y(y), 170, 210, palm, f=f(.03 + i * .04)) for i, (x, y) in enumerate(((-520, 300), (500, 330), (-230, 420), (280, 440), (-450, -260)))]
    it.append(Box(-150, Y(210), 480, 260, 120, glass((240, 226, 204), 9, 4, (150, 214, 226)), (222, 120, 90), (214, 196, 170), f(0))); it.append(Cut(-150, Y(215), 420, 460, lambda c: (c.translate(0, -250), label("BEACH RESORT", (40, 130, 150))(c)), f=f(.14), shadow=0, key=Y(209)))
    it.append(Box(350, Y(120), 240, 130, 110, front_face((176, 170, 160), "LOADING DOCK", 3), (200, 196, 188), (136, 130, 122), f(.12))); it += [Cut(x, Y(y), 100, 80, box_(), f=pop(t, t_["dock"] - .5 + i * .1)) for i, (x, y) in enumerate(((250, 60), (330, 50), (440, 40)))]
    it.append(Cut(130, Y(-150), 330, 230, sign(["1941 RADAR", "PLAQUE"], (134, 104, 52), 300), f=pop(t, t_["plaque"] - .1)))
    def lounger(c): cut(c, [(rect(-4, -190, 4, 0), (230, 226, 214)), (poly([(-96, -160), (0, -226), (96, -160)]), (222, 74, 62))], 8); cut(c, [(poly([(-34, -170), (0, -224), (34, -170)]), (250, 246, 236))], 0.1)
    it.append(Cut(-330, Y(-110), 230, 240, lounger, f=f(.24))); it.append(Cut(-240, Y(-190), 170, 220, lambda c: person(c, 0, 0, 84, (240, 170, 70), 1.0, 1, "lady", -20, t, 0, legs=(240, 200, 160), bob=.03), f=f(.3)))
    return it
def items(t, side):
    T_[0] = t
    if side != "back": return []
    if t < V1[1] + .4: return opana(t)
    if t < V2[1] + .4: return center(t)
    if t < V3[1] + .1: return harbor(t)
    if t < V4[1] + .4: return center(t, True)
    if t < V5[1] + .4: return expect(t)
    return resort(t)
HI = PL["Hawaii"]
STOPS = [dict(at=HI, ground=ground, items=items, haze=(190, 206, 204), detail=[(0, OP), (0, HQ), (0, HB)])]
FLAGS = [("us", "us", -1, 999, (760, -1140, 1700, -560)), ("jp", "jp", -1, 999)]
HK = (-1, V1[0])
FACES = {"jp": ("JPface", .05, HK[1], [(-1, "smug", (.6, .3))]), "us": ("USface", .1, HK[1], [(-1, "neutral", (-.5, .3)), (t_["told"] - .3, "happy", (-.4, .2))]), "us2": ("USface", t_["l7"] - .2, V6[0] - .5, [(-1, "angry", (-.6, .2))]), "jp2": ("JPface", t_["l7"] - .1, V6[0] - .5, [(-1, "smug", (.6, .3))])}
def mapitems(t):
    it = []
    if t < HK[1]:
        u = clamp((t + .1) / 5.6)
        for i in range(7): r = (i + 1) // 2; sg = -1 if i % 2 else 1; it.append(Fly(HI[0] - 20 + sg * r * 116, -HI[1] + 700 - u * 520 + r * 80, 90, 100, topplane(74, t=t), f=clamp((t + .3 - r * .1) / .2), ang=90))
        it.append(Cut(HI[0] + 250, -HI[1] - 60, 300, 330, lambda c: (c.translate(0, -150), clockface(c, 0, 0, 120, 7, 2 + 53 * ease((t - t_["n53"] + .1) / 1.6), 1.0)), f=pop(t, t_["n53"] - .15, HK[1] - .3)))
    return it
def ROUTES(c, t, al): pass
def over(c, t, cam, j):
    if V2[0] < t < V2[1] and t > t_["dont"] - .1: x, y, _ = cam.pt(v3(90, at(HQ, -170), 262)); bubble(c, x, y, W * .5, ["DON'T WORRY", "ABOUT IT."], clamp(upop(t - t_["dont"] + .1), 0, 1.1), 1)
def hud(c, t):
    if t_["l4"] - .05 < t < t_["planes"] - .1:
        ks = [(t_["c53"], 53), (t_["c40"], 40), (t_["c20"], 20), (t_["planes"] + 99, 0)]; v = 53; e = 1
        for a, n in ks:
            if t >= a - .05: v, e = n, t - a + .05
        board(c, [("MINUTES LEFT", v, True, e)], .13, 132, (240, 80, 60) if v < 40 else GOLD)
P_ = lambda y, dx, dy, d, yaw, pit, z: pose(HI, dx, y + dy, d, yaw, pit, z)
CAMZ = [(-.01, HI[0] - 40, HI[1] - 330, 2150, -6, 58, 0), (t_["told"], HI[0] + 40, HI[1] - 170, 1650, 4, 53, 0), (t_["l2"] + .1, HI[0] + 30, HI[1] - 110, 1450, 6, 50, 0),
        (V1[0] + .12, *P_(OP, 0, -10, 2050, -7, 42, 60)), (t_["at702"] - .2, *P_(OP, 0, -30, 1800, 7, 35, 90)), (t_["blip"] + .3, *P_(OP, 120, -60, 1320, 10, 29, 150)), (V1[1], *P_(OP, 110, -60, 1280, 11, 29, 150)),
        (V2[0] + .1, *P_(HQ, 0, -10, 2000, -6, 40, 60)), (t_["breakfast"], *P_(HQ, -120, 10, 1500, -10, 32, 110)), (t_["tyler"], *P_(HQ, 110, 60, 1300, 7, 29, 130)), (t_["dont"] + .4, *P_(HQ, 130, 70, 1130, 10, 26, 150)), (V2[1], *P_(HQ, 130, 70, 1100, 11, 26, 150)),
        (t_["c40"], *pose(HI, 0, 300, 5600, 4, 52, 0)), (V3[0] + .1, *P_(HB, 0, 40, 2150, -6, 40, 60)), (V3[1], *P_(HB, 30, 40, 1900, 8, 36, 90)),
        (V4[0] + .1, *P_(HQ, 0, 60, 1900, 6, 38, 60)), (V4[1], *P_(HQ, 0, 60, 1650, -6, 34, 90)), (V5[0] + .1, *P_(OP, 40, -10, 1950, 5, 37, 110)), (t_["giant"], *P_(OP, 70, -40, 1650, -5, 31, 160)), (V5[1], *P_(OP, 80, -40, 1500, -8, 29, 190)),
        ((t_["l7"] + V6[0]) / 2 + .02, HI[0] + 560, HI[1] - 260, 3300, 0, 62, 0), (V6[0] + .14, *P_(OP, 0, 0, 2050, -5, 40, 70)), (t_["dock"], *P_(OP, 90, 0, 1650, 6, 32, 110)), (99, *P_(OP, 100, 0, 1560, 8, 31, 110))]
WASHES = [WI]
HUD = [("53 MINUTES EARLY", t_["n53"] - .1, t_["told"] - .15, .13, 118, INK, GOLD), ("PEARL HARBOR, 1941", .15, t_["n53"] - .1, .13, 108, WH, RED), ("\"DON'T WORRY\"", t_["told"] - .15, t_["l2"] - .02, .13, 126, WH, RED), ("7 DECEMBER 1941", t_["l2"] + .1, t_["at702"] - .15, .13, 112, INK, GOLD), ("7:02 AM: A BIG BLIP", t_["at702"] - .15, V1[1] + .1, .13, 122, WH, RED),
       ("CALLING HEADQUARTERS", t_["l3"] + .15, t_["breakfast"] - .2, .13, 96, INK, GOLD), ("AT BREAKFAST!", t_["breakfast"] - .2, t_["call"] - .05, .13, 124, WH, RED), ("LIEUTENANT KERMIT TYLER", t_["call"] - .05, t_["dont"] - .1, .13, 86, INK, GOLD), ("THE IGNORED BLIP", t_["dont"] - .1, t_["l4"] - .05, .13, 112, WH, RED),
       ("183 PLANES", t_["planes"] - .1, V3[1], .13, 140, WH, RED), ("WE SEE WHAT WE EXPECT", t_["l6"] + .1, t_["good"] - .1, .13, 92, INK, GOLD), ("\"GOOD NEWS!\"", t_["good"] - .1, V5[1] + .1, .13, 124, WH, (40, 120, 60)), ("AMERICA AT WAR", t_["l7"] + .1, t_["plaque"] - .4, .13, 116, WH, RED), ("THE PLAQUE TODAY", t_["plaque"] - .35, t_["dock"] - .1, .13, 108, INK, GOLD)]
STAMPS = [("WHAT IF?", WI[0], WI[1], .13, 160, WH, -6), ("ONE MISTAKE", t_["dock"] - .1, 999, .12, 130, GOLD, 4)]
runzoom(globals())
