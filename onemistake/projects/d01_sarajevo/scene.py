"""One Mistake - One Wrong Turn (Sarajevo, 28 June 1914). Dive-into-the-map look."""
import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omkit import *
t_ = T; SA, VI = PL["Sarajevo"], PL["Vienna"]
V1 = (t_["heir"] - .45, t_["l3"] - .02); V2 = (t_["l3"] - .02, t_["l4"] - .02); V3 = (t_["l4"] - .02, t_["l6"] - .06); V5 = (t_["anger"] + .1, t_["l7"] - .05); V6 = (t_["museum"] - .35, 999); WI = (t_["l6"] - .04, t_["anger"] - .02)
QY = 130                                                                    # the quay (canvas y); the car drives left with the river on its left, the right turn leads away from us
def g_sa(c):
    town(c, 23, 1000, col=(224, 202, 160), keep=[(-1000, -900, 1000, 900), (-5200, 200, 5200, 1100)]); q = [(-5200, 330), (5200, 330), (5200, 760), (-5200, 760)]; c.drawPath(poly(q), P(Color=C(236, 220, 184), Style=ST, StrokeWidth=34)); c.drawPath(poly(q), P(Color=C(132, 172, 184))); g = np.random.default_rng(2)
    for _ in range(90): x, y = float(g.uniform(-3000, 3000)), float(g.uniform(370, 720)); c.drawLine(x, y, x + 70, y, P(Color=C(226, 238, 240, 150), Style=ST, StrokeWidth=5, StrokeCap=RC))
    road(c, [(-3400, QY), (-900, QY), (900, QY), (3400, QY)], 150, (150, 138, 122)); road(c, [(0, QY), (0, -200), (10, -900), (-40, -3200)], 130, (150, 138, 122)); c.drawRect(R4(-78, 320, 78, 780), P(Color=C(60, 40, 20, 90))); c.drawRect(R4(-70, 318, 70, 776), P(Color=C(206, 190, 160))); c.drawRect(R4(-70, 318, 70, 776), P(Color=C(*PAPER), Style=ST, StrokeWidth=8))
    for i in range(4): c.drawCircle(0, 380 + i * 110, 26, P(Color=C(176, 158, 130), Style=ST, StrokeWidth=7))
    serif(c, "LATIN BRIDGE", -270, 440, 26, (50, 80, 96)); serif(c, "MILJACKA RIVER", 520, 440, 26, (50, 80, 96)); serif(c, "SARAJEVO", 0, 900, 70)
def g_vi(c): town(c, 31, 1000, col=(222, 210, 180), keep=[(-760, -900, 760, 900)]); road(c, [(-3400, 480), (0, 460), (3400, 480)], 96); c.drawRect(R4(-620, -560, 634, 396), P(Color=C(60, 40, 20, 90))); c.drawRect(R4(-620, -570, 620, 380), P(Color=C(196, 186, 170))); [c.drawRect(RW(-620 + i * 155, -570 + k * 158, 155, 158), P(Color=C(214, 206, 192))) for i in range(8) for k in range(6) if (i + k) % 2]; c.drawRect(R4(-620, -570, 620, 380), P(Color=C(*PAPER), Style=ST, StrokeWidth=9)); serif(c, "VIENNA", 0, 660, 60)
def shop(col, sign=None, win=3): return front_face(col, sign, win)
def street(t, f, k=0):
    """old town houses behind the quay, with the gap for the side street"""
    return [Box(x, y, w, h, 130, shop(col, sg, wn), roof, tuple(v * .8 for v in col), f(.02 + i * .03)) for i, (x, y, w, h, col, roof, sg, wn) in enumerate(((-560, 70, 190, 190, (214, 178, 128), (170, 84, 62), None, 3), (-350, 70, 200, 230, (196, 150, 110), (150, 74, 56), None, 3), (-165, 70, 130, 180, (226, 206, 160), (170, 84, 62), None, 2), (180, 70, 160, 200, (222, 196, 140), (160, 78, 58), "DELI", 2), (360, 70, 170, 240, (190, 170, 140), (150, 74, 56), None, 3), (560, 70, 190, 190, (210, 160, 120), (170, 84, 62), None, 3)))] + [Box(x, y, 150, 180, 130, shop(col, None, 2), (160, 78, 58), tuple(v * .8 for v in col), f(.1)) for x, y, col in ((-190, 300, (206, 176, 136)), (190, 300, (212, 190, 150)))]
def cardrive(t, moving=True, s=150, facing=-1, col=(46, 60, 88), riders=True, tag=None, gov=True):
    def fn(c):
        if riders and gov and col[2] == 88:                                     # the governor rode in the Archduke's car
            c.save(); c.scale(facing, 1); q = -s * .04; cut(c, [(rect(q - s * .12, -s * .86, q + s * .12, -s * .4, s * .05), (120, 60, 56)), (circ(q, -s * .98, s * .12), (240, 200, 160)), (rect(q - s * .15, -s * 1.17, q + s * .15, -s * 1.07, s * .04), (60, 70, 96))], s * .07); c.restore()
        car(c, 0, 0, s, facing, 1.0, t, moving, col, riders, tag=tag)
    return fn
def fan(i, t): return civ(i, t, -52 + 22 * math.sin(t * 9 + i * 1.7), 1 if i % 2 else -1, .08)
AS = lambda i, t, arm=None, fc=1: (lambda c: person(c, 0, 0, 84, [(58, 54, 60), (74, 62, 52), (52, 60, 66)][i % 3], 1.0, fc, ("bowler", "cap")[i % 2], arm, t, i, hatc=(36, 32, 32)))
def parade(t):
    a, z = V1[0] - .3, V2[1]; f = lambda d: pop(t, a + d, 1e9); it = street(t, f); six = t > t_["six"] - .5
    x1 = lerp(-560, -250, ease((t - V1[0] + .1) / .7)) if t < V1[0] + .6 else lerp(-250, -40, clamp((t - V1[0] - .6) / (t_["l3"] - V1[0] - .6)))
    it.append(Cut(x1, -QY, 400, 260, cardrive(t, facing=1), f=f(.1), key=-QY)); it.append(Cut(x1 - 430, -QY, 400, 260, cardrive(t + .3, facing=1, col=(96, 58, 48)), f=f(.14), key=-QY))
    it += [Cut(x, -18, 150, 215, fan(i, t), f=f(.12 + i * .03)) for i, x in enumerate((-600, -470, -340, -210, 220, 350, 480, 610)) if not (six and i % 2)]
    if six: it += [Cut(x, -255 - 14 * (i % 2), 150, 215, AS(i, t, None, 1 if x < 0 else -1), f=pop(t, t_["six"] - .45 + i * .13, 1e9)) for i, x in enumerate((-370, -230, -100, 100, 230, 370))]
    return it
def bomb(t):
    it = street(t, lambda d: 1.0); ex = t_["exploded"]; e = t - ex; px = lerp(-40, 170, clamp((t - V2[0]) / 3.0)); gone = clamp((t - t_["fix"] + .35) / .8)
    x2 = -470 + 130 * clamp((t - V2[0]) / 1.5); shake = 9 * math.sin(t * 60) * max(0, 1 - e / .5) if e > 0 else 0
    it.append(Cut(px + 900 * ease(gone), -QY, 400, 260, cardrive(t, facing=1), f=1.0, key=-QY))
    if gone < 1: it.append(Cut(x2 + shake, -QY + (0 if e < 0 else abs(shake)), 400, 260, lambda c: (c.rotate(7 * clamp(e / .15) if e > 0 else 0), cardrive(t, e < 0, facing=1, col=(96, 58, 48))(c)), f=1 - ease(gone), key=-QY))
    if t < ex + .1: it.append(Cut(-150, -262, 150, 215, AS(1, t, lerp(-80, 10, clamp((t - V2[0] - .05) / .25)), 1), f=pop(t, V2[0] - .5, ex + .3)))
    u = clamp((t - V2[0] - .1) / max(.2, t_["bounced"] + .1 - V2[0] - .1)); v = clamp((t - t_["bounced"] - .1) / max(.3, ex - t_["bounced"] - .1))
    if e < 0 and u > 0:
        if u < 1: bx, by, bz = lerp(-120, px - 110, u), lerp(-262, -QY - 2, u), lerp(140, 105, u) + 170 * 4 * u * (1 - u) * .6
        else: bx, by, bz = lerp(px - 110, x2 + 40, v), -QY - 4, (105 * (1 - v) + 120 * abs(math.sin(math.pi * v * 2)) * (1 - v))
        def ball(c): cut(c, [(circ(0, -26, 25), (44, 44, 50)), (rect(-8, -62, 8, -48, 2), (120, 110, 96))], 8, False); c.drawCircle(4 + 5 * math.sin(t * 40), -70, 9 + 3 * math.sin(t * 50), P(Color=C(255, 190, 60)))
        it.append(Cut(bx, by, 90, 100, ball, f=1.0, z=bz, key=-QY - 6))
    if 0 < e < 1.5: it.append(Cut(x2 + 30, -QY - 8, 520, 520, lambda c: blast(c, 0, -80, 190, e), f=1.0, shadow=0, thick=0, key=-QY - 9))
    if t > t_["fix"] - .4:
        nb = t > t_["nobody"] - .3; hs = t > t_["straight"] - .35
        if hs: it.append(Cut(-110, -190, 420, 260, sign(["TO THE", "HOSPITAL"], (60, 110, 150), 260), f=pop(t, t_["straight"] - .3, t_["nobody"] - .3)))
        else: it.append(Cut(-110, -190, 420, 260, sign(["NEW PLAN!"], (40, 120, 60), 260), f=pop(t, t_["fix"] - .3, t_["straight"] - .15)))
        it += [Cut(x, -240, 170, 250, lambda c, i=i, fc=fc: person(c, 0, 0, 98, ((90, 120, 160), (110, 90, 70), (120, 60, 56))[i], 1.0, fc, ("plume", "bowler", "cap")[i], (-20 + 10 * math.sin(t * 8 + i)), t, i, bob=.05), f=pop(t, t_["fix"] - .1 + i * .1, 1e9)) for i, (x, fc) in enumerate(((110, -1), (230, -1), (350, 1)))]
        if nb:
            it.append(Cut(-70, -250, 190, 260, lambda c: (person(c, 0, 0, 104, (110, 90, 70), 1.0, 1, "cap", None, t, 0, hatc=(50, 50, 54))), f=pop(t, t_["nobody"] - .3)))
            it += [Cut(-130 + i * 60, -250, 80, 130, lambda c, i=i: (c.rotate(-14 + i * 14), txt(c, "?", 0, -60, 130, (214, 50, 40))), f=pop(t, t_["nobody"] + .1 + i * .12), z=236 + 14 * math.sin(t * 4 + i), shadow=0, thick=0) for i in range(3)]
    return it
def turn(t):
    it = street(t, lambda d: 1.0); u = clamp((t - V3[0]) / max(.6, t_["turns"] + .1 - V3[0])); v = ease((t - t_["turns"] - .05) / max(.6, t_["brakes"] - t_["turns"])); still = t > t_["brakes"] + .1
    jolt = 10 * math.exp(-(t - t_["brakes"]) * 7) * math.sin((t - t_["brakes"]) * 40) if t > t_["brakes"] else 0
    x, y = lerp(720, 20, 1 - (1 - u) ** 1.6), -QY; 
    if v > 0: x, y = lerp(20, -6, v), lerp(-QY, 60, v)
    fc = lerp(-1, -.62, v); it.append(Cut(x + jolt, y, 400, 260, cardrive(t, not still, 150, fc), f=1.0, key=y))
    if t < t_["turns"] + .3: it.append(Cut(-215, -30, 380, 220, sign(["OLD ROUTE"], (190, 66, 52), 250), f=pop(t, V3[0] + .15, t_["old"] + .9)))
    if t > t_["l5"] - .2:
        it.append(Cut(190, -40, 180, 260, lambda c: person(c, 0, 0, 98, (58, 54, 60), 1.0, -1, "none" if False else "hair", -4 if t > t_["pistol"] - .3 else None, t, 0, hatc=(44, 34, 30), extra=(lambda c, s: cut(c, [(poly([(s * .7, -s * 1.36), (s * 1.02, -s * 1.36), (s * 1.02, -s * 1.27), (s * .8, -s * 1.27), (s * .8, -s * 1.12), (s * .7, -s * 1.12)]), (50, 52, 58))], s * .05)) if t > t_["pistol"] - .3 else None), f=pop(t, t_["l5"] - .15)))
        it.append(Cut(60, -270, 460, 190, lambda c: (c.scale(1.15, 1.15), label("19 YEARS OLD", (60, 59, 110))(c)), f=pop(t, t_["feet"] + .4)))
    return it
OFF = [((90, 120, 160), "plume"), ((60, 64, 84), "cap"), ((120, 60, 56), "bowler"), ((84, 96, 70), "cap")]
def chain(t):
    a, z = V5[0] - .3, V5[1] + .08; f = lambda d: pop(t, a + d, z); it = street(t, lambda d: 1.0); n = 4; k = clamp((t - t_["everyone"] + .3) / max(.5, t_["else"] + .3 - t_["everyone"] + .3)) * n
    for i, (col, hat) in enumerate(OFF):
        on = k > i; it.append(Cut(-320 + i * 190, -200 - 20 * (i % 2), 180, 260, lambda c, i=i, col=col, hat=hat, on=on: person(c, 0, 0, 102, col, 1.0, 1, hat, (-2 + 5 * math.sin(t * 9)) if on else None, t, i, bob=.03), f=f(.1 + i * .08)))
    j = min(n - 1, int(k)); it.append(Cut(-225 + j * 180, -240, 260, 190, lambda c: card(c, 0, -6, 190, ["TELL THE", "DRIVER"], "TO DO", None, 0, -6, hc=(190, 40, 36)), f=f(.3), z=60 * abs(math.sin(math.pi * (k % 1)))))
    return it
def museum(t):
    a = V6[0] - .3; f = lambda d: pop(t, a + d); it = []
    def front(c, w, h):
        c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(226, 214, 188))); [c.drawRect(R4(-w / 2 + w * (i + .3) / 8, -h * .72, -w / 2 + w * (i + .7) / 8, 0), P(Color=C(246, 240, 224))) for i in range(8)]; c.drawRect(R4(-w / 2, -h, w / 2, -h * .74), P(Color=C(150, 60, 50))); txt(c, "MUSEUM, VIENNA", 0, -h * .87, h * .2, (255, 250, 236))
    it.append(Box(0, 330, 860, 280, 110, front, (240, 230, 208), (196, 182, 154), f(0))); it.append(Box(0, -10, 470, 56, 190, lambda c, w, h: (c.drawRect(R4(-w / 2, -h, w / 2, 0), P(Color=C(134, 48, 44))), txt(c, "1914", 0, -h * .5, 44, (250, 230, 180))), (176, 70, 60), (104, 36, 34), f(.08))); it.append(Cut(0, -40, 520, 330, cardrive(0, False, 190, 1, riders=False), f=f(.16), z=56, key=-20))
    it += [Cut(x, -130, 40, 110, lambda c: cut(c, [(rect(-5, -84, 5, 0), (214, 176, 90)), (circ(0, -90, 10), (230, 196, 110))], 6), f=f(.2 + i * .03)) for i, x in enumerate((-300, -100, 100, 300))]
    it += [Cut(x, y, 150, 215, civ(i, t, -44 if i == 1 else None, fc, .03), f=f(.28 + i * .07)) for i, (x, y, fc) in enumerate(((-380, -190, 1), (-190, -260, 1), (210, -260, -1), (400, -180, -1)))]; u = clamp((t - V6[0]) / 3); it.append(Cut(lerp(-760, 40, ease(u)), -330, 150, 190, civ(4, t, -56 + 16 * math.sin(t * 9) if u > .9 else None, 1, .1 if u < 1 else .04, 66), f=1.0))
    return it
def i_sa(t, side):
    if side != "back": return []
    if V1[0] - .4 < t < V2[0]: return parade(t)
    if V2[0] <= t < V3[0]: return bomb(t)
    if V3[0] <= t < V3[1] + .35: return turn(t)
    if V5[0] - .5 < t < V5[1] + .1: return chain(t)
    return []
STOPS = [dict(at=SA, ground=g_sa, items=i_sa, haze=(222, 208, 176)), dict(at=VI, ground=g_vi, items=lambda t, s: museum(t) if s == "back" and t > V6[0] - .4 else [], haze=(224, 214, 188))]
_b = lambda la0, lo0, la1, lo1: (lambda p, q: (p[0], q[1], q[0], p[1]))(ll(la0, lo0), ll(la1, lo1))
FLAGS = [("de", "de14", -1, 999), ("fr", "fr", -1, 999, _b(43, -4.5, 51, 8)), ("gb", "gb", -1, 999, _b(50, -6, 58.5, 2)), ("ru", "ru14", -1, 999, _b(46, 23, 61, 46)), ("ah", "ah", -1, 999), ("rs", "rs14", -1, 999)]
HK = t_["l2"] + .05
FACES = {"ah": ("AHface", t_["starting"] - .1, HK, [(-1, "angry", (.5, .4))]), "rs": ("RSface", t_["starting"], HK, [(-1, "shocked", (-.4, -.3))]), "ah2": ("AHface", t_["l7"] + .1, V6[0] - .1, [(-1, "sad", (.3, .4)), (t_["declared"] - .2, "angry", (.5, .5))]), "rs2": ("RSface", t_["l7"] + .1, V6[0] - .1, [(-1, "scared", (-.4, -.4))])}
for i, (k, a, l) in enumerate((("de", "DEface", (.4, .2)), ("fr", "FRface", (.6, 0)), ("gb", "GBface", (.6, .3)), ("ru", "RUface", (-.6, .2)))): FACES[k + "1"] = (a, t_["starting"] + .1 + i * .1, HK, [(-1, "shocked", l)]); FACES[k + "2"] = (a, t_["weeks"] - .1 + i * .1, V6[0] - .1, [(-1, "angry", l)])
def ROUTES(c, t, al): pass
def mapitems(t):
    it = []
    if t < HK:
        u = clamp((t + .1) / (t_["stopped"] + .35)); j = 12 * math.exp(-max(0, t - t_["stopped"]) * 7) * math.sin(t * 45) if t > t_["stopped"] else 0; it.append(Cut(SA[0] + lerp(380, 20, 1 - (1 - u) ** 2) + j, -SA[1] - 210, 620, 400, cardrive(t, t < t_["stopped"] + .1, 210), f=pop(t, -.4, t_["world"] + .1)))
        if t > t_["wrong"] - .3: it.append(Cut(SA[0] + 60, -SA[1] - 480, 620, 420, lambda c: (c.scale(1.7, 1.7), label("WRONG TURN!")(c)), f=pop(t, t_["wrong"] - .25, t_["starting"] + .9)))
    if WI[0] - .1 < t < V5[0]:                                                # the driver gets told
        e = clamp((t - t_["told"]) / .8); it.append(Cut(SA[0] + 60 + 460 * ease(e), -SA[1] - 330, 620, 400, cardrive(t, e > 0, 200, 1), f=pop(t, WI[0] + .1, WI[1] + .1)))
        it.append(Cut(SA[0] - 270, -SA[1] - 380, 300, 460, lambda c: person(c, 0, 0, 180, (90, 120, 160), 1.0, 1, "cap", -20 + 14 * math.sin(t * 10), t, 0, bob=.05), f=pop(t, WI[0] + .25, WI[1] + .1)))
        if t > t_["told"] - .3: it.append(Cut(SA[0] + 40, -SA[1] + 60, 620, 420, lambda c: (c.scale(1.7, 1.7), label("STRAIGHT ON!", (40, 120, 60))(c)), f=pop(t, t_["told"] - .25, WI[1] + .1)))
    if t_["declared"] - .4 < t < V6[0]:
        n = clamp((t - t_["declared"] + .4) / .9); a, b = PL["AHface"], PL["Belgrade"]
        it += [Cut(lerp(a[0], b[0] - 40, .55 + .4 * n) + (i % 3) * 56 - 40, -lerp(a[1], b[1], .55 + .4 * n) + 30 - (i // 3) * 50, 90, 130, lambda c, i=i: person(c, 0, 0, 50, (120, 140, 160), 1.0, 1, "cap", -8, t, i, legs=(88, 104, 122), hatc=(88, 104, 122), bob=.1), f=pop(t, t_["declared"] - .4 + i * .04, V6[0] - .15)) for i in range(6)]
    return it
def over(c, t, cam, j):
    if t_["shouts"] - .15 < t < t_["brakes"] + .3: v = ease((t - t_["turns"] - .05) / max(.6, t_["brakes"] - t_["turns"])); x, y, _ = cam.pt(v3(lerp(28, 2, v), lerp(-QY, 60, v), 206)); bubble(c, x, y, W * .44, ["THIS IS THE", "WRONG WAY!"], clamp(upop(t - t_["shouts"] + .15), 0, 1.1), -1, shout=True)
    for k in (t_["shots"], t_["shots"] + .32):
        e = t - k
        if 0 < e < .16: c.drawRect(RW(0, 0, W, H), P(Color=C(255, 244, 214, 150 * (1 - e / .16))))
def hud(c, t): pass
SHAKES = [(t_["exploded"], 9), (t_["shots"], 6), (t_["shots"] + .32, 6)]
Q = lambda st: (lambda dx, dy, d, yaw, pit, z: pose(st, dx, dy, d, yaw, pit, z)); QS, QV = Q(SA), Q(VI)
CAMZ = [(-.01, SA[0] + 60, SA[1] + 70, 1950, -5, 52, 60), (t_["wrong"], SA[0] + 40, SA[1] + 90, 1800, 4, 49, 60), (t_["world"] + .15, 80, SA[1] - 230, 2850, 0, 56, 0), (t_["date"], 80, SA[1] - 150, 2300, 3, 55, 0),
        (V1[0] + .5, *QS(0, 0, 2100, -5, 38, 80)), (t_["six"], *QS(0, 0, 1750, 5, 31, 90)), (t_["exploded"], *QS(-90, 20, 1620, -5, 30, 100)), (t_["fix"], *QS(70, 30, 1700, 4, 31, 100)), (t_["nobody"], *QS(110, 70, 1500, 5, 28, 110)), (V3[0], *QS(80, 60, 1600, 4, 30, 100)),
        (t_["turns"] + .3, *QS(20, 20, 1650, -5, 32, 90)), (t_["brakes"], *QS(-20, 0, 1450, -7, 29, 110)), (t_["l5"] - .1, *QS(20, 0, 1400, -5, 29, 110)), (t_["pistol"], *QS(90, 0, 1200, 7, 26, 120)), (V3[1], *QS(80, 0, 1120, 9, 25, 120)),
        (WI[0] + .55, SA[0] + 40, SA[1] + 20, 2100, 0, 56, 0), (WI[1] - .2, SA[0] + 30, SA[1] + 10, 1950, -3, 54, 0), (V5[0] + .5, *QS(0, 90, 1800, 5, 34, 90)), (V5[1], *QS(0, 100, 1600, -5, 30, 100)), (t_["declared"] - .1, 60, SA[1] - 170, 2150, 0, 54, 0), (t_["weeks"] + .15, 90, SA[1] - 330, 3100, 0, 58, 0), (V6[0], 60, SA[1] - 330, 2900, 2, 57, 0),
        (V6[0] + .6, *QV(0, 0, 1950, -5, 36, 110)), (99, *QV(0, 30, 1450, 8, 28, 120))]
WASHES = [WI]
HUD = [("A CAR STOPS...", .05, t_["wrong"] - .1, .13, 126, INK, GOLD), ("ONE WRONG TURN", t_["wrong"] - .1, t_["starting"] - .1, .13, 122, WH, RED), ("STARTS A WORLD WAR", t_["starting"] - .1, t_["l2"] - .02, .13, 108, WH, RED), ("28 JUNE 1914", t_["l2"] + .1, t_["heir"] - .1, .13, 122, INK, GOLD), ("ARCHDUKE FRANZ FERDINAND", t_["heir"] - .1, t_["six"] - .35, .13, 90, INK, GOLD), ("6 WAITING ASSASSINS", t_["six"] - .35, t_["l3"] - .05, .13, 106, WH, RED),
       ("A BOMB BOUNCES OFF", t_["l3"] + .05, t_["exploded"] - .05, .13, 108, INK, GOLD), ("HE SURVIVES!", t_["exploded"] + .08, t_["fix"] - .35, .13, 122, WH, (40, 120, 60)), ("THE PLAN CHANGES", t_["fix"] - .35, t_["nobody"] - .15, .13, 112, INK, GOLD), ("NOBODY TOLD THE DRIVERS", t_["nobody"] - .15, t_["l4"] - .03, .13, 92, WH, RED), ("THE CAR TURNS RIGHT", t_["l4"] + .05, t_["old"] - .1, .13, 106, INK, GOLD), ("ONTO THE OLD ROUTE", t_["old"] - .1, t_["shouts"] - .1, .13, 106, WH, RED), ("THE DRIVER BRAKES", t_["brakes"] - .1, t_["still"] - .4, .13, 110, INK, GOLD), ("THE CAR STANDS STILL", t_["still"] - .4, t_["l5"] - .05, .13, 104, INK, GOLD),
       ("A FEW FEET AWAY...", t_["l5"] + .02, t_["shots"] - .1, .13, 112, WH, RED), ("SHOTS: 2", t_["shots"] - .1, t_["hits"] - .22, .13, 132, WH, INK), ("HITS: 2", t_["hits"] - .22, t_["l6"] - .05, .13, 132, WH, RED), ("\"SOMEONE ELSE DID IT\"", t_["everyone"] - .1, V5[1] + .05, .13, 100, INK, GOLD), ("1 MONTH LATER", t_["l7"] + .05, t_["declared"] - .15, .13, 120, INK, GOLD), ("WAR ON SERBIA", t_["declared"] - .15, t_["weeks"] - .1, .13, 122, WH, RED), ("EUROPE PILES IN", t_["weeks"] - .1, V6[0] - .1, .13, 118, WH, RED), ("AND THE CAR?", V6[0], t_["sits"] - .1, .13, 124, INK, GOLD)]
STAMPS = [("WHAT IF?", WI[0], WI[1], .13, 160, WH, -6), ("STILL HERE", t_["sits"] - .1, 999, .12, 140, GOLD, 4)]
runzoom(globals())
