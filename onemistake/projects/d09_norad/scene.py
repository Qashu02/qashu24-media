"""One Mistake - Missiles From Nowhere (NORAD, 9 November 1979). Dive-into-the-map look."""
import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omkit import *
t_ = T; PL.update(USw=ll(40, -80), SUw=ll(55, 38)); CO, WA, MO = PL["Colorado"], PL["Washington"], PL["Moscow"]
V1 = (t_["computers"] - .35, t_["l3"] - .06); V2 = (t_["rings"] - .15, t_["l5"] - .06); V4 = (t_["l6"] + .3, t_["l7"] - .06); V6 = (t_["seven"] + .45, 999); WI = (t_["l5"] - .04, t_["l6"] - .02)
def g_co(c):
    town(c, 9, 900, keep=[(-740, -900, 740, 960)]); road(c, [(0, 3200), (0, 1500), (0, 780), (0, 600)], 110); road(c, [(-3400, 860), (-900, 860), (900, 860), (3400, 860)], 90); c.drawRect(R4(-600, -640, 616, 742), P(Color=C(60, 40, 20, 90))); c.save(); c.clipRect(R4(-600, -660, 600, 730)); floor(c, -800, 800); road(c, [(0, 800), (0, 380), (0, -30), (0, -330)], 130, (150, 48, 42))
    c.drawCircle(-300, 520, 130, P(Color=C(236, 226, 196))); c.drawCircle(-300, 520, 116, P(Color=C(38, 58, 104))); c.drawPath(star(-300, 505, 62), P(Color=C(240, 200, 90))); txt(c, "NORAD", -300, 592, 44, (250, 250, 250)); c.restore(); c.drawRect(R4(-600, -660, 600, 730), P(Color=C(74, 52, 40), Style=ST, StrokeWidth=20)); c.drawRect(R4(-600, -660, 600, 730), P(Color=C(*PAPER), Style=ST, StrokeWidth=5))
def floor(c, y0, y1):
    c.drawRect(R4(-600, y0, 600, y1), P(Color=C(74, 80, 104)))
    for i in range(-6, 6):
        for j in range(int(y0 // 100), int(y1 // 100) + 1):
            if (i + j) % 2 == 0: c.drawRect(RW(i * 100, j * 100, 100, 100), P(Color=C(86, 93, 120)))
def g_wa(c):
    town(c, 12, 900, keep=[(-740, -900, 740, 960)]); road(c, [(-3400, 860), (-900, 860), (900, 860), (3400, 860)], 90); c.drawRect(R4(-580, -560, 596, 662), P(Color=C(60, 40, 20, 90))); c.drawRect(R4(-580, -570, 580, 650), P(Color=C(150, 112, 84)))
    for i in range(14): c.drawRect(R4(-580 + i * 86, -570, -580 + i * 86 + 40, 650), P(Color=C(162, 124, 94)))
    c.drawOval(R4(-330, 60, 330, 470), P(Color=C(60, 84, 130))); c.drawOval(R4(-296, 84, 296, 446), P(Color=C(236, 214, 160), Style=ST, StrokeWidth=10)); c.drawRect(R4(-580, -570, 580, 650), P(Color=C(74, 52, 40), Style=ST, StrokeWidth=20)); c.drawRect(R4(-580, -570, 580, 650), P(Color=C(*PAPER), Style=ST, StrokeWidth=5)); serif(c, "WASHINGTON", 0, 770, 50)
def wscreen(t, t0, n, msg=None, col=RED):
    def fn(c):
        cut(c, [(rect(-330, -40, -290, 0), (70, 74, 82)), (rect(290, -40, 330, 0), (70, 74, 82)), (rect(-440, -470, 440, -34, 18), (52, 56, 64))], 12); r = R4(-420, -452, 420, -54); c.drawRect(r, P(Color=C(8, 28, 44))); c.save(); c.clipRect(r); g = np.random.default_rng(3)
        for i in range(-4, 5): c.drawLine(i * 100, -460, i * 100, -50, P(Color=C(90, 170, 230, 60), Style=ST, StrokeWidth=2))
        for i in range(5): c.drawLine(-430, -70 - i * 90, 430, -70 - i * 90, P(Color=C(90, 170, 230, 60), Style=ST, StrokeWidth=2))
        for key, x, y, cc in (("us", -270, -170, (110, 220, 255)), ("su", 240, -300, (255, 110, 90))): b = {"us": (-1900, -1500, -520, -700), "su": (300, -2500, 2000, -950)}[key]; c.save(); c.translate(x, y); c.scale(.19, .19); c.translate(-(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2); c.clipRect(R4(b[0] - 300, b[1] - 300, b[2] + 300, b[3] + 300)); c.drawPath(REG[key], P(Color=C(*cc, 90))); c.drawPath(REG[key], P(Color=C(*cc), Style=ST, StrokeWidth=9)); c.restore()
        for i in range(n):
            e = clamp((t - t0 - i * .05) / 1.6); x0, y0 = float(g.uniform(110, 360)), float(g.uniform(-370, -250)); x1, y1 = float(g.uniform(-190, -90)), float(g.uniform(-300, -160)); q = skia.Path(); q.moveTo(x0, y0); q.quadTo((x0 + x1) / 2, float(g.uniform(-470, -400)), x1, y1)
            if e > 0: pm = skia.PathMeasure(q, False); s = skia.Path(); pm.getSegment(0, pm.getLength() * e, s, True); c.drawPath(s, P(Color=C(255, 80, 60, 210), Style=ST, StrokeWidth=4)); h, _ = pm.getPosTan(pm.getLength() * e); c.drawCircle(h.x(), h.y(), 8, P(Color=C(255, 210, 90)))
        c.restore()
        if msg: f = fit(msg, 120, 720); w = f.measureText(msg); c.save(); c.translate(0, -250); c.rotate(-6); c.drawRect(R4(-w / 2 - 26, -70, w / 2 + 26, 62), P(Color=C(20, 24, 34, 235))); c.drawRect(R4(-w / 2 - 26, -70, w / 2 + 26, 62), P(Color=C(*col), Style=ST, StrokeWidth=9)); c.drawString(msg, -w / 2, 42, f, P(Color=C(*col))); c.restore()
    return fn
def room(t, vis, mode):
    NOWT[0] = t; a, z = vis[0] - .3, vis[1] + .08; f = lambda d: pop(t, a + d, z); it = []; al = mode == "alarm"
    msg = None if al else ("TEST" if mode == "check" and t > t_["check"] - .1 else ("FALSE ALARM" if mode == "chip" else None)); it.append(Cut(0, 520, 900, 480, wscreen(t, a + .5 if al else -9, 26, msg, (130, 230, 150) if msg == "TEST" else (255, 214, 90)), f=f(0)))
    it += [Box(x, 300, 150, 270, 100, cabinet, (206, 214, 218), (120, 130, 138), f(.1 + i * .05)) for i, x in enumerate((-420, 420))]
    for i, x in enumerate((-215, 215)): it.append(Cut(x, 190, 150, 220, officer((96, 104, 142), -44 + 26 * math.sin(t * 13 + i) if al else None, 1 if x < 0 else -1, t if al else 0, i, "phones"), f=f(.2 + i * .05))); it.append(Box(x, 70, 240, 84, 70, desk, (140, 158, 168), (70, 88, 98), f(.16 + i * .05)))
    if al:
        for i, (x, y, col, fc) in enumerate(((-340, -140, (70, 92, 70), 1), (330, -170, (120, 60, 54), -1), (-260, -440, (92, 76, 60), 1), (250, -470, (74, 92, 74), -1))): it.append(Cut(x + 40 * math.sin(t * 4.2 + i * 1.7), y, 170, 230, officer(col, -46 + 28 * math.sin(t * 15 + i * 2), fc, t, i * 1.3), f=f(.26 + i * .06)))
        it.append(Cut(-440, -300, 210, 170, siren(t), f=f(.4))); u = clamp((t - t_["jets"] + .4) / 2.2)
        if t > t_["jets"] - .4 and t < t_["command"] + .3: it += [Fly(-700 + u * 1700 + i * 120 - 240, -120 - i * 150 + 260 * u, 330, 190, jet3(110, "jet", (190, 196, 204), "us"), f=1 - ease((t - t_["command"] - .05) / .2), ang=-16) for i in range(3)]
        if t > t_["command"] - .5: v = clamp((t - t_["command"] + .5) / 2.6); it.append(Fly(-760 + v * 1300, -60 + 90 * v, 380, 330, jet3(230, "airliner", (240, 242, 246), None), f=1, ang=-5))
    if mode == "check":
        it.append(Cut(-40, -260, 190, 250, officer((60, 84, 130), -50 if t > t_["asks"] - .2 else None, 1, t if t > t_["asks"] else 0, 0), f=f(.26)))
        def win(c): cut(c, [(rect(-120, -300, 120, 0, 8), (120, 84, 56)), (rect(-100, -280, 100, -70, 4), (150, 200, 230))], 10); c.drawCircle(50, -230, 24, P(Color=C(255, 226, 120))); cloud(c, -30, -150, 50); c.drawLine(0, -280, 0, -70, P(Color=C(120, 84, 56), Style=ST, StrokeWidth=8)); txt(c, "THE SKY: EMPTY", 0, -36, 40, (250, 240, 210), maxw=210)
        it.append(Cut(370, -230, 300, 330, win, f=pop(t, t_["sky"] - 1.1, z)))
    if mode == "chip":
        def chip(c): c.translate(0, -120); [cut(c, [(rect(sg * 150 - 26, -82 + i * 40, sg * 150 + 26, -66 + i * 40), (200, 200, 206))], 4) for sg in (-1, 1) for i in range(5)]; cut(c, [(rect(-140, -110, 140, 110, 12), (46, 48, 56))], 11); draw_face(c, 0, -10, 150, "sad", t, 0.0); c.drawPath(poly([(-60, -110), (-30, -70), (-52, -40), (-10, 0)], False), P(Color=C(255, 214, 90), Style=ST, StrokeWidth=8)); [c.drawCircle(70 + 8 * i, -120 - 60 * ((t * .8 + i / 3) % 1), 12 + 14 * ((t * .8 + i / 3) % 1), P(Color=C(120, 120, 124, 150 * (1 - (t * .8 + i / 3) % 1)))) for i in range(3)]
        it.append(Cut(-60, -150, 420, 330, chip, f=pop(t, t_["chip"] - .85))); it.append(Cut(330, -60, 210, 170, siren(t if t < t_["chip"] - .4 else 0), f=f(.2)))
        if t < t_["chip"] - .85: it += [Cut(x, y, 170, 230, officer(col, -46 + 28 * math.sin(t * 13 + i * 2), fc, t, i), f=pop(t, a + .25 + i * .08, t_["chip"] - .75)) for i, (x, y, col, fc) in enumerate(((-30, -150, (120, 60, 54), 1), (150, -230, (92, 76, 60), -1)))]
        def tag(c): cut(c, [(poly([(-110, -150), (60, -150), (110, -90), (60, -30), (-110, -30)]), (250, 214, 90))], 9); c.drawCircle(72, -90, 11, P(Color=C(120, 84, 40))); txt(c, "46¢", -30, -90, 92, INK)
        it.append(Cut(270, -260, 300, 200, tag, f=pop(t, t_["price"] - .1))); it.append(Cut(-250, -250, 170, 230, officer((70, 92, 70), -60 if t > t_["chip"] - .7 else -40 + 24 * math.sin(t * 12), 1, t, 0), f=f(.3)))
    return it
def bz(t, arm=None, extra=None): return lambda c: person(c, 0, 0, 104, (86, 110, 150), 1.0, 1, "hair", arm, t, 0, hatc=(150, 130, 100), legs=(60, 66, 84), extra=extra)
def handset(c, s): cut(c, [(rect(s * .16, -s * 1.94, s * .3, -s * 1.44, s * .06), (190, 34, 30))], s * .07)
def home(t):
    a, z = V2[0] - .3, V2[1] + .08; f = lambda d: pop(t, a + d, z); it = []; rg = lambda k: t_[k] - .1 < t < t_[k] + .65
    it.append(Box(0, 470, 900, 300, 40, lambda c, w, h: (c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(120, 150, 136))), [c.drawRect(R4(-w / 2 + i * 90, -h, -w / 2 + i * 90 + 40, 0), P(Color=C(130, 162, 146))) for i in range(10)], c.drawRect(R4(210, -h * .85, 380, -h * .3), P(Color=C(196, 120, 96))), [c.drawRect(R4(210 + i * 34, -h * .85, 227 + i * 34, -h * .3), P(Color=C(180, 104, 82))) for i in range(5)], c.drawRect(R4(210, -h * .85, 380, -h * .3), P(Color=C(250, 244, 230), Style=ST, StrokeWidth=9))), (150, 180, 164), (90, 116, 104), f(0)))
    def bed(c):
        cut(c, [(rect(-210, -190, -170, 0, 8), (120, 78, 50)), (rect(-190, -84, 210, -20, 14), (240, 236, 226)), (rect(180, -120, 214, 0, 8), (120, 78, 50)), (circ(-120, -112, 34), (240, 200, 160)), (poly([(-160, -112), (-150, -156), (-100, -156), (-84, -118), (-120, -132)]), (170, 100, 60)), (rect(-84, -110, 200, -30, 22), (190, 80, 90))], 11); c.drawLine(-132, -108, -118, -106, P(Color=C(40, 30, 30), Style=ST, StrokeWidth=4))
        for i in range(3): q = (t * .5 + i / 3) % 1; txt(c, "Z", -70 + 60 * q + 10 * math.sin(q * 9), -160 - 110 * q, 26 + 34 * q, (60, 70, 110), 255 * (1 - q))
    it.append(Cut(-290, 210, 460, 230, bed, f=f(.1))); it.append(Box(300, 90, 220, 90, 90, lambda c, w, h: (c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(150, 100, 66))), c.drawRect(R4(-30, -h * .7, 30, -h * .4), P(Color=C(110, 72, 48)))), (180, 130, 88), (110, 72, 48), f(.14)))
    it.append(Cut(300, 100, 230, 200, lambda c: (c.translate(0, -90), phone(c, 0, 0, 66, (t - t_["rings"]) if t < t_["again"] - .2 else (t - t_["again"]) if t < t_["third"] - .3 else t - t_["third"], 1.0, ringing=rg("rings") or rg("again") or rg("third"))), f=f(.18), shadow=.4, key=89))
    on = (t_["n250"] - .4 < t < t_["again"] - .25) or (t_["b2200"] - .7 < t < t_["minutes"] - .2) or (t > t_["third"] + .3); it.append(Cut(90, -120, 210, 270, bz(t, -96 if on else (8 if t > t_["waits"] - .2 else None), handset if on else None), f=pop(t, t_["name"] - .3, z)))
    if t_["n250"] - .15 < t < t_["minutes"] - .1: k = t > t_["b2200"] - .1; it.append(Cut(-150, -170, 330, 300, lambda c: card(c, 0, -10, 270, ["2,200" if k else "250", "MISSILES!"], "PHONE CALL", None, 0, -4, hc=(190, 40, 36)), f=pop(t, (t_["b2200"] if k else t_["n250"]) - .12, t_["minutes"] - .1 if k else t_["b2200"] - .1)))
    if t > t_["fed"] - .4: it.append(Cut(-150, -170, 330, 300, lambda c: card(c, 0, -10, 270, ["TEST ATTACK", "IN THE REAL SYSTEM"], "CALL NO. 3", None, 0, -4, hc=(40, 120, 60)), f=pop(t, t_["fed"] - .35, z)))
    return it
def items_co(t, side):
    if side != "back": return []
    return room(t, V1, "alarm") if t < V1[1] + .1 else room(t, V4, "check") if t < V4[1] + .1 else room(t, V6, "chip") if t > V6[0] - .4 else []
def items_wa(t, side): return home(t) if side == "back" and V2[0] - .4 < t < V2[1] + .1 else []
STOPS = [dict(at=CO, ground=g_co, items=items_co, haze=(226, 208, 170)), dict(at=WA, ground=g_wa, items=items_wa, haze=(226, 208, 170))]
FLAGS = [("us", "us", -1, 999, (-2303, -1500, -400, -560)), ("su", "su", -1, 999, (300, -2700, 2300, -900))]
FACES = {"us": ("USface", .05, t_["l2"] + .1, [(-1, "shocked", (.5, -.4)), (t_["test"] - .3, "neutral", (.5, -.4))]), "us2": ("USw", WI[0], WI[1] + .1, [(-1, "scared", (.5, -.4))]), "su": ("SUw", WI[0], WI[1] + .1, [(-1, "scared", (-.5, -.3))])}
IGB = [ll(a, b) for a, b in ((53.96, 10.9), (53.4, 10.9), (53.1, 11.4), (52.85, 10.8), (52.4, 10.95), (51.9, 10.65), (51.5, 10.3), (51.3, 9.95), (50.95, 10.05), (50.55, 10.0), (50.4, 10.6), (50.3, 11.1), (50.45, 11.5), (50.35, 11.95))]
def PRINT(c): c.drawPath(poly(IGB, False), P(Color=C(186, 84, 60), Style=ST, StrokeWidth=2.4, PathEffect=skia.DashPathEffect.Make([6, 3], 0)))
def ROUTES(c, t, al): pass
def overmap(c, t, cam, al):
    if t < t_["l2"] + .3:
        g = np.random.default_rng(5); gone = t - t_["test"] + .1
        for i in range(16):
            a = (MO[0] + float(g.uniform(-260, 700)), MO[1] + float(g.uniform(-330, 260))); b = (float(g.uniform(-1750, -700)), float(g.uniform(-1250, -800))); u = clamp((t + .3 - i * .07) / 4.6) ** .85 * .8
            if gone < 0: arc_missile(c, cam, a, b, max(.02, u), 420 + float(g.uniform(0, 260)), 40)
            elif gone < .5: P3 = v3(lerp(a[0], b[0], u), -lerp(a[1], b[1], u), 4 * 520 * u * (1 - u)); x, y, _ = cam.pt(P3); k = gone / .5; c.drawPath(star(x, y, (20 + 60 * k) * Z, 8, .5), P(Color=C(255, 240, 200, 255 * (1 - k))))
    if WI[0] - .05 < t < WI[1] + .3:
        for i, (a, b) in enumerate((((-1250, -1100), (1300, -1300)), ((1250, -1250), (-1300, -950)), ((-1000, -950), (1000, -1150)), ((1500, -1400), (-950, -1050)), ((-1500, -1000), (1650, -1200)))): u = clamp((t - WI[0] - i * .1) / 2.0); u > .01 and arc_missile(c, cam, a, b, u * .96, 460 + i * 30, 50)
def hud(c, t):
    if t_["minutes"] - 1.1 < t < t_["waits"] - .3: board(c, [("MINUTES TO DECIDE", "3-7", True, t - t_["minutes"] + 1.1)], .13, 112, (240, 80, 60))
    if .1 < t < t_["test"] - .1: board(c, [("MISSILES INCOMING", f"{int(2200 * ease((t - .1) / max(.5, t_['n2200'] + .3)) / 10) * 10:,}", True, 1)], .13, 108, (240, 80, 60))
QC = lambda dx, dy, d, yaw, pit, z: pose(CO, dx, dy, d, yaw, pit, z); QW = lambda dx, dy, d, yaw, pit, z: pose(WA, dx, dy, d, yaw, pit, z)
CAMZ = [(-.01, 760, -1330, 2600, 7, 56, 0), (t_["n2200"] - .1, 330, -1330, 2700, 2, 56, 0), (t_["test"] - .3, -760, -1190, 2500, -5, 54, 0), (t_["l2"] + .15, -900, -1130, 2200, -3, 53, 0), (V1[0] + .4, *QC(0, 0, 2050, -5, 40, 80)), (t_["jets"], *QC(0, -40, 1780, 7, 34, 120)), (V1[1], *QC(0, -60, 1750, -8, 33, 140)), hop(CO, WA, V1[1], V2[0] + .3, 1500),
        (V2[0] + .5, *QW(0, -20, 1950, -5, 37, 90)), (t_["n250"], *QW(-20, 60, 1500, 6, 30, 120)), (t_["b2200"], *QW(-40, 80, 1330, -7, 27, 130)), (t_["waits"], *QW(60, 70, 1300, 7, 27, 130)), (t_["wife"], *QW(20, 10, 1500, -8, 30, 110)), (t_["fed"], *QW(0, 60, 1450, 7, 29, 120)), (V2[1], *QW(-20, 70, 1330, 9, 28, 130)),
        (WI[0] + .5, 130, -1200, 5000, 2, 62, 0), (WI[1] - .1, 130, -1200, 4750, -2, 61, 0), (V4[0] + .25, *QC(20, 30, 1900, -5, 37, 100)), (t_["asks"], *QC(60, 70, 1550, 7, 31, 120)), (V4[1], *QC(30, 0, 1500, 10, 30, 150)), ((V4[1] + V6[0]) / 2 + .1, *QC(0, 200, 5200, 0, 52, 0)), (V6[0] + .25, *QC(0, 60, 1850, -6, 36, 90)), (t_["price"], *QC(40, 110, 1300, 6, 28, 110)), (99, *QC(50, 120, 1160, 9, 27, 110))]
WASHES = [WI]
HUD = [("IT WAS ONLY A TEST", t_["test"] - .1, t_["l2"] - .02, .13, 108, WH, (40, 120, 60)), ("NOVEMBER 1979", t_["l2"] + .05, t_["attack"] - .4, .13, 116, INK, GOLD), ("NUCLEAR ATTACK?!", t_["attack"] - .4, t_["jets"] - .1, .13, 116, WH, RED), ("FIGHTER JETS TAKE OFF", t_["jets"] - .1, t_["command"] - .5, .13, 100, INK, GOLD), ("THE PRESIDENT'S COMMAND PLANE", t_["command"] - .5, t_["l3"], .13, 80, INK, GOLD),
       ("ZBIGNIEW BRZEZINSKI", t_["name"] - .3, t_["n250"] - .1, .13, 100, INK, GOLD), ("250 MISSILES!", t_["n250"] - .1, t_["again"] - .2, .13, 124, WH, RED), ("IT RINGS AGAIN", t_["again"] - .2, t_["b2200"] - .1, .13, 116, INK, GOLD), ("2,200 MISSILES!", t_["b2200"] - .1, t_["minutes"] - 1.1, .13, 124, WH, RED), ("HE WAITS FOR PROOF", t_["waits"] - .3, t_["wake"] - .3, .13, 104, INK, GOLD), ("HE LETS HIS WIFE SLEEP", t_["wake"] - .3, t_["third"] - .3, .13, 94, INK, GOLD), ("A THIRD CALL", t_["third"] - .3, t_["fed"] - .5, .13, 120, WH, (40, 120, 60)), ("IT WAS A TEST ATTACK", t_["fed"] - .5, V2[1] + .05, .13, 98, WH, (40, 120, 60)),
       ("SCREENS FEEL REAL", t_["l6"] + .1, t_["asks"] - .5, .13, 108, INK, GOLD), ("\"CAN WE CHECK AGAIN?\"", t_["asks"] - .5, V4[1] + .1, .13, 96, WH, (40, 120, 60)), ("7 MONTHS LATER", t_["l7"] + .1, t_["false"] - .1, .13, 114, INK, GOLD), ("MORE FALSE ALARMS", t_["false"] - .1, t_["chip"] - .5, .13, 104, WH, RED), ("THE CULPRIT: A CHIP", t_["chip"] - .5, t_["price"] - .1, .13, 104, INK, GOLD)]
STAMPS = [("WHAT IF?", WI[0], WI[1], .13, 160, WH, -6), ("46 CENTS", t_["price"] - .1, 999, .12, 150, GOLD, 4)]
runzoom(globals())
