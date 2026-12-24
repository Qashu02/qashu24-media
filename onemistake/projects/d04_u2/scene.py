"""One Mistake - Blinded By Aurora (Maultsby's lost U-2, 27 October 1962). Dive-into-the-map look."""
import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omkit import *
t_ = T; EI, KO, PO, CH, MI = [PL[k] for k in ("Eielson", "Kotzebue", "Pole", "CH", "Mid")]
V1 = (t_["compass"] - .55, t_["drifts"] - .1); V3 = (t_["fuel"] - .3, t_["l5"] - .06); V5 = (t_["l6"] + .25, t_["l7"] - .08); V6 = (t_["back"] - .1, 999); WI = (t_["l5"] - .04, t_["l6"] - .02)
def g_pole(c):
    snowfield(c); g = np.random.default_rng(9)
    for _ in range(46): x, y, r = float(g.uniform(-2600, 2600)), float(g.uniform(-2400, 2400)), float(g.uniform(60, 240)); c.drawPath(poly([(x + r * math.cos(a) * float(g.uniform(.7, 1.1)), y + r * .7 * math.sin(a)) for a in np.linspace(0, 6.28, 9)[:-1]]), P(Color=C(150, 184, 200, 120))) if abs(x) > 700 or abs(y) > 700 else None
    c.drawCircle(0, 0, 300, P(Color=C(170, 60, 50, 90), Style=ST, StrokeWidth=8, PathEffect=skia.DashPathEffect.Make([30, 20], 0))); serif(c, "NEAR THE NORTH POLE", 0, 380, 36); serif(c, "ARCTIC ICE", 1300, -900, 100)
def g_strip(c):
    snowfield(c); c.drawRect(R4(-3200, 160, 3200, 380), P(Color=C(176, 200, 214))); c.drawRect(R4(-3200, 160, 3200, 380), P(Color=C(250, 250, 246), Style=ST, StrokeWidth=9)); c.drawLine(-3100, 270, 3100, 270, P(Color=C(250, 250, 246), Style=ST, StrokeWidth=11, PathEffect=skia.DashPathEffect.Make([90, 60], 0)))
    road(c, [(-300, -1400), (-260, -700), (-300, -200), (-300, 160)], 80); serif(c, "KOTZEBUE, ALASKA", 60, 450, 34); sea(c, [(-5200, 1200), (-2000, 1050), (-600, 1250), (900, 1080), (2600, 1300), (5200, 1150), (5200, 5200), (-5200, 5200)]); contour(c, 900, -1300, 1100, 8, 3); blocks(c, 8, 26, (-900, -700, -380, 60), [(190, 90, 70), (110, 130, 150), (214, 160, 90)], [])
at = lambda y: y
def g_split(c):
    snowfield(c); c.drawRect(R4(-5200, -5200, 0, 5200), P(Color=C(204, 60, 50, 60))); c.drawRect(R4(0, -5200, 5200, 5200), P(Color=C(60, 90, 160, 60))); c.drawLine(0, -5200, 0, 5200, P(Color=C(*PAPER), Style=ST, StrokeWidth=26)); c.drawLine(0, -5200, 0, 5200, P(Color=C(*RED), Style=ST, StrokeWidth=13, PathEffect=skia.DashPathEffect.Make([60, 34], 0)))
    serif(c, "MOSCOW", -230, 300, 30); serif(c, "WASHINGTON", 240, 300, 26)
def pole_scene(t):
    a, z = V1[0] - .3, V1[1] + .08; f = lambda d: pop(t, a + d, z); it = []; au = ease((t - t_["lights"] + .5) / .8)
    it.append(Cut(0, 560, 1200, 330, mountains(1100, 200, [(196, 212, 224), (176, 196, 212), (210, 222, 230)], 11, n=7), f=f(0)))
    def stars(c):
        k = 1 - .85 * au; c.drawRoundRect(R4(-430, -470, 430, -60), 40, 40, P(Color=C(26, 34, 66, 235))); c.save(); c.clipRect(R4(-430, -470, 430, -60)); g = np.random.default_rng(2)
        for i in range(40): x, y = float(g.uniform(-410, 410)), float(g.uniform(-450, -90)); c.drawPath(star(x, y, 5 + 7 * float(g.random()) * (.7 + .3 * math.sin(t * 5 + i))), P(Color=C(255, 250, 210, 255 * k)))
        q = [(-260, -330), (-170, -370), (-80, -350), (0, -300), (60, -240), (170, -240), (170, -330), (50, -330)]; [c.drawPath(star(x, y, 15), P(Color=C(255, 236, 140, 255 * k))) for x, y in q[:8]]; c.drawPath(poly(q[:4] + q[4:7] + [q[3]], False), P(Color=C(255, 236, 140, 120 * k), Style=ST, StrokeWidth=3))
        if au > 0: c.translate(0, -60); aurora(t, 900, 470, 1.5 * au)(c)
        c.restore(); c.drawRoundRect(R4(-430, -470, 430, -60), 40, 40, P(Color=C(*PAPER), Style=ST, StrokeWidth=12))
    it.append(Cut(0, 430, 980, 520, stars, f=f(.08), key=431))
    it.append(Cut(-300, 40, 300, 330, compass_(t if t > t_["compass"] - .2 else 0), f=f(.2)))
    if t > t_["useless"] - .2: it.append(Cut(-290, -60, 300, 220, sign(["USELESS"], (190, 66, 52), 230), f=pop(t, t_["useless"] - .15, z)))
    dr = 40 * math.sin(t * 1.1) + (60 * au); it.append(Fly(150 + dr, 60, 210 + 14 * math.sin(t * 2), 170, jet3(150, "u2", (60, 66, 78), "us"), f=f(.24), ang=-90 + 10 * math.sin(t * 1.4) + 16 * au * math.sin(t * 6)))
    it.append(Cut(380, -210, 230, 130, bear(t), f=f(.4)))
    return it
def pilot(t, fc=1, arm=None, s=84):
    def fn(c): person(c, 0, 0, s, (214, 120, 50), 1.0, fc, "none", arm, t, 0, legs=(196, 104, 42)); c.drawCircle(0, -s * 1.7, s * .39, P(Color=C(250, 250, 248))); c.drawCircle(fc * s * .1, -s * 1.7, s * .27, P(Color=C(90, 130, 160))); c.drawCircle(fc * s * .14, -s * 1.7, s * .2, P(Color=C(240, 200, 160))); c.drawCircle(fc * s * .2, -s * 1.7, s * .04, P(Color=C(30, 30, 30)))
    return fn
def glide(t):
    a, z = V3[0] - .3, V3[1] + .08; f = lambda d: pop(t, a + d, z); it = []; of = t > t_["off"] - .1
    it.append(Cut(0, 620, 1200, 330, mountains(1100, 240, [(150, 172, 194), (172, 192, 210), (132, 156, 182)], 5, n=6), f=f(0)))
    v = lerp(.24, .02, clamp((t - V3[0]) / max(.5, t_["engine"] - V3[0]))); it.append(Cut(-300, 60, 280, 330, gauge(v, "FUEL", 120), f=f(.1)))
    it.append(Cut(300, 60, 300, 330, lambda c: (cut(c, [(rect(-110, -230, 110, 0, 16), (90, 98, 110))], 11), txt(c, "ENGINE", 0, -196, 44, (250, 246, 232)), cut(c, [(rect(-30, -160, 30, -40, 14), (50, 54, 62)), (rect(-24, -98 if of else -154, 24, -46 if of else -102, 10), (230, 70, 56) if of else (80, 200, 110))], 7), txt(c, "OFF" if of else "ON", 72, -100, 40, (255, 120, 100) if of else (130, 240, 150))), f=pop(t, t_["engine"] - .3, z)))
    x = lerp(-70, 90, clamp((t - V3[0]) / 5)); it.append(Fly(x, 110 - (90 * clamp((t - t_["off"]) / 1.4)), lerp(330, 250, clamp((t - t_["off"]) / 1.4)) + 10 * math.sin(t * 2), 200, jet3(170, "u2", (60, 66, 78), "us"), f=f(.05), ang=-100 + 5 * math.sin(t * 1.3)))
    return it
def crisis(t):
    a, z = V5[0] - .3, V5[1] + .08; f = lambda d: pop(t, a + d, z); it = []; pl = t > t_["plan"] - .4
    for i, (x, col, cap, fc) in enumerate(((-300, (150, 134, 90), (130, 40, 36), 1), (300, (92, 104, 84), (70, 80, 62), -1))):
        it.append(Cut(x, -40, 210, 280, lambda c, i=i, col=col, cap=cap, fc=fc: person(c, 0, 0, 108, col, 1.0, fc, "cap", -20 + 10 * math.sin(t * 10 + i) if t > t_["every"] - .2 else None, t if t > t_["every"] - .2 else 0, i, hatc=cap, bob=.05), f=f(.1 + i * .08))); it.append(Cut(x, 180, 200, 260, pole(("su", "us")[i], t), f=f(.14 + i * .08)))
    it.append(Cut(0, 60, 360, 300, lambda c: card(c, 0, -10, 300, ["ACCIDENT"] if not pl else ["A PLAN!"], "LOST PLANE", "NO WAY!" if t > t_["accidents"] - .1 and not pl else None, t - t_["accidents"] + .1, 3, hc=(60, 59, 110) if not pl else (190, 40, 36)), f=pop(t, a + .3, z)))
    return it
def landing(t):
    a, z = V6[0] - .3, 1e9; f = lambda d: pop(t, a + d, z); it = []; u = ease((t - t_["lift"] + .3) / .9)
    it.append(Cut(0, 640, 1200, 330, mountains(1100, 240, [(150, 172, 194), (172, 192, 210), (132, 156, 182)], 5, n=6), f=f(0))); it.append(Box(-430, 160, 210, 120, 90, front_face((190, 66, 52), "KOTZEBUE", 3), (240, 246, 250), (150, 46, 38), f(.12))); it.append(Cut(430, 200, 180, 200, radome, f=f(.16)))
    def u2side(c): cut(c, [(poly([(-250, -96), (-300, -190), (-250, -190), (-200, -110)]), (50, 56, 68)), (poly([(-280, -104), (150, -118), (250, -84), (300, -66), (250, -48), (-280, -70)]), (60, 66, 78)), (poly([(150, -118), (170, -150), (222, -148), (246, -92)]), (150, 190, 206)), (rect(-60, -96, 60, -80, 5), (84, 92, 106)), (circ(140, -16, 16), (40, 40, 44)), (circ(-190, -16, 12), (40, 40, 44)), (rect(136, -50, 144, -16), (90, 96, 104))], 10); txt(c, "U.S.", -40, -92, 30, (240, 240, 236)); c.drawPath(star(-120, -92, 14), P(Color=C(240, 240, 236)))
    it.append(Cut(-150, -150, 660, 230, u2side, f=f(.08))); px, pz, py = lerp(48, 142, u), lerp(16, 96, u), -152
    if t > t_["numb"] - .5: it.append(Cut(px, py - 56 * u, 190, 230, lambda c: (c.rotate(lerp(0, 34, u)), c.clipRect(R4(-260, -400, 260, lerp(-84, 40, clamp(u * 2)))), pilot(t, 1, None, 78)(c)), f=1.0, z=pz * clamp((t - t_["numb"] + .5) / .2), key=-151 - 60 * u, shadow=.5))
    it.append(Cut(lerp(420, 250, ease((t - t_["giant"] + .4) / .6)), -200, 300, 360, bigguy(t, -18, -1), f=pop(t, t_["giant"] - .5, z))); it += [Cut(x, y, 150, 200, parka(col, -40 + 16 * math.sin(t * 9 + i), 1, t, i), f=f(.3 + i * .06)) for i, (x, y, col) in enumerate(((-430, -260, (74, 106, 140)), (-300, -330, (190, 66, 52))))]
    return it
def items0(t, side): return pole_scene(t) if side == "back" else []
def items1(t, side):
    if side != "back": return []
    return glide(t) if t < V3[1] + .1 else landing(t) if t > V6[0] - .4 else []
def items2(t, side): return crisis(t) if side == "back" and V5[0] - .4 < t < V5[1] + .1 else []
STOPS = [dict(at=PO, ground=g_pole, items=items0, haze=(216, 224, 228)), dict(at=KO, ground=g_strip, items=items1, haze=(214, 222, 224)), dict(at=MI, ground=g_split, items=items2, haze=(216, 218, 224))]
FLAGS = [("us", "us", -1, 999, (130, -2520, 1500, -1750)), ("su", "su", -1, 999, (-1300, -2800, 60, -1500))]
FACES = {"su": ("SUface", t_["straight"] - .2, WI[1] + .1, [(-1, "shocked", (.5, -.3)), (t_["chase"] - .2, "angry", (.5, -.3)), (WI[0], "scared", (.5, -.2))]), "us": ("USface", t_["america"] - .2, WI[1] + .1, [(-1, "scared", (-.5, -.3))])}
UP = route_path([EI, PO], .1); DN = skia.Path(); DN.moveTo(*PO); DN.quadTo((PO[0] + CH[0]) / 2 - 60, (PO[1] + CH[1]) / 2 - 120, CH[0] + 40, CH[1] - 40); OK_ = skia.Path(); OK_.moveTo(*PO); OK_.quadTo(EI[0] + 140, (PO[1] + EI[1]) / 2, *EI); HM = route_path([(CH[0] + 40, CH[1] - 40), KO], .22)
def heading(p, u): x0, y0 = pos_on(p, max(0, u - .01)); x1, y1 = pos_on(p, min(1, u + .01)); return math.degrees(math.atan2(y1 - y0, x1 - x0))
def trackpos(t):
    if t < V1[1]: return UP, ease((t - t_["charles"] + .3) / max(.5, t_["pole"] + .2 - t_["charles"])) if t > t_["l2"] else 0
    if t < t_["fuel"] - .3: return DN, ease((t - t_["drifts"]) / max(.8, t_["union"] + .1 - t_["drifts"]))
    return HM, clamp((t - t_["chase"] + 1) / 3)
def ROUTES(c, t, al):
    if t > t_["l2"] and t < V3[0] + .3:
        p, u = trackpos(t); dotted(c, UP, u if p is UP else 1, (40, 90, 160), 9, 34, al)
        if p is DN: dotted(c, OK_, ease((t - t_["drifts"]) / .8), (250, 250, 246), 7, 34, al * .8); dotted(c, DN, u, (214, 40, 34), 11, 34, al)
def mapitems(t):
    it = []; hook = t < t_["l2"] + .1
    if hook: u = clamp((t + .2) / 6); it.append(Fly(*(lambda q: (q[0], -q[1]))((lerp(EI[0], MI[0] - 60, u), lerp(EI[1], MI[1] + 40, u) + 40 * math.sin(t * 1.3))), 150, 170, jet3(130, "u2", (60, 66, 78), "us"), f=1.0, ang=-130 + 24 * math.sin(t * 1.6))); it.append(Cut(PO[0] - 20, -PO[1] - 330, 1200, 620, aurora(t, 1150, 520, 1.5 * clamp((t - t_["sky"] + 1.2) / .6)), f=pop(t, t_["sky"] - 1.1, t_["l2"] + .1), shadow=0, thick=0))
    elif t < V3[0] + .2:
        p, u = trackpos(t); x, y = pos_on(p, u); it.append(Fly(x, -y, 120, 120, jet3(92, "u2", (60, 66, 78), "us"), f=1.0, ang=heading(p, u)))
        if t_["air"] - .3 < t < V1[0] + .1: it.append(Cut(x + 60, -y - 300, 460, 330, lambda c: (c.scale(1.9, 1.9), label("AIR SAMPLE", (60, 110, 160))(c)), f=pop(t, t_["air"] - .2, V1[0] - .05)))
        if t > t_["chase"] - .6:
            for i in range(3): v = clamp((t - t_["chase"] + .6) / 2.4); it.append(Fly(lerp(x - 760, x - 285, v) - i * 26, lerp(-y + 190, -y + 100, v) + (i - 1) * 74, 90, 100, jet3(56, "jet", (190, 176, 160), "su"), f=clamp((t - t_["chase"] + .6) / .2), ang=-14 + 5 * math.sin(t * 6 + i)))
        if t > t_["america"] - .2:
            for i in range(2): v = clamp((t - t_["america"] + .2) / 2.4); it.append(Fly(lerp(EI[0] - 40, KO[0] + 70, v) + i * 36, lerp(-EI[1], -KO[1] + 40, v) + (i * 2 - 1) * 60, 90, 100, jet3(60, "jet", (206, 210, 214), "us"), f=clamp((t - t_["america"] + .2) / .2), ang=188 + 5 * math.sin(t * 6 + i)))
    return it
def overmap(c, t, cam, al):
    if WI[0] - .05 < t < WI[1] + .3:
        for i, (a, b) in enumerate((((-1100, -1900), (900, -1900)), ((900, -2000), (-1050, -2000)), ((-1000, -1700), (800, -1650)), ((800, -1750), (-950, -1850)), ((-1200, -2050), (950, -2100)))): u = clamp((t - WI[0] - i * .1) / 1.9); u > .01 and arc_missile(c, cam, a, b, u * .96, 360 + i * 30, 46)
def hud(c, t):
    if t_["drifts"] - .1 < t < t_["straight"] - .05: v = int(1000 * ease((t - t_["drifts"] + .1) / max(.4, t_["n1000"] + .2 - t_["drifts"]))); board(c, [("MILES OFF COURSE", f"{v:,}" + ("+" if v >= 1000 else ""), True, 1)], .13, 112, (240, 80, 60))
KP = lambda dx, dy, d, yaw, pit, z: pose(KO, dx, dy, d, yaw, pit, z)
CAMZ = [(-.01, 90, MI[1] + 150, 2050, -6, 56, 0), (t_["sky"], 0, MI[1] + 40, 1800, 5, 50, 0), (t_["l2"] + .2, 60, MI[1] + 200, 2100, 3, 56, 0), (t_["pole"], 60, PO[1] + 330, 1700, -5, 54, 0), (V1[0] + .15, *pose(PO, 0, -10, 2050, 6, 38, 90)), (t_["stars"], *pose(PO, 0, -40, 1750, -6, 31, 150)), (V1[1], *pose(PO, 0, -60, 1600, -9, 28, 180)),
        (t_["drifts"] + .75, -200, MI[1] + 170, 2050, 4, 58, 0), (t_["union"], -330, CH[1] - 150, 1750, -4, 54, 0), (t_["fuel"] - .55, -260, CH[1] - 90, 1650, 5, 53, 0), (V3[0] + .3, *KP(0, 0, 2050, -5, 38, 100)), (t_["off"], *KP(30, -30, 1700, 6, 31, 150)), (V3[1], *KP(20, -40, 1550, 9, 29, 170)),
        (WI[0] + .5, -100, -2050, 2600, 0, 60, 0), (WI[1] - .1, -100, -2050, 2400, -4, 57, 0), (V5[0] + .2, *pose(MI, 0, 0, 1900, 5, 36, 90)), (V5[1], *pose(MI, 0, 0, 1450, -7, 29, 130)), ((V5[1] + V6[0]) / 2 + .1, (MI[0] + KO[0]) / 2, (MI[1] + KO[1]) / 2, 1500, 0, 54, 0), (V6[0] + .25, *KP(-40, 60, 1900, -6, 36, 90)), (t_["giant"], *KP(60, 110, 1350, 6, 28, 110)), (99, *KP(80, 120, 1180, 9, 26, 120))]
WASHES = [WI]
HUD = [("THE COLD WAR'S WORST DAY", .05, t_["pilot"] - .1, .13, 88, WH, RED), ("ONE LOST PILOT", t_["pilot"] - .1, t_["sky"] - .2, .13, 120, INK, GOLD), ("THE SKY WAS TOO BEAUTIFUL", t_["sky"] - .2, t_["l2"] + .05, .13, 88, INK, GOLD), ("27 OCTOBER 1962", t_["l2"] + .1, t_["charles"] - .1, .13, 112, INK, GOLD), ("CHARLES MAULTSBY, U-2 PILOT", t_["charles"] - .1, t_["pole"] - .15, .13, 86, INK, GOLD), ("NEAR THE NORTH POLE", t_["pole"] - .15, t_["air"] - .1, .13, 106, INK, GOLD), ("JUST SAMPLING AIR", t_["air"] - .1, t_["compass"] - .3, .13, 112, INK, GOLD), ("COMPASS: USELESS", t_["compass"] - .3, t_["stars"] - .7, .13, 110, WH, RED), ("SO HE FOLLOWS THE STARS", t_["stars"] - .7, t_["lights"] - .3, .13, 92, INK, GOLD),
       ("THE NORTHERN LIGHTS!", t_["lights"] - .3, t_["drifts"] - .1, .13, 104, WH, (40, 120, 60)), ("INTO THE SOVIET UNION", t_["straight"] - .05, t_["chase"] - .2, .13, 98, WH, RED), ("SOVIET JETS CHASE HIM", t_["chase"] - .2, t_["america"] - .1, .13, 98, WH, RED), ("2 JETS WITH NUCLEAR MISSILES", t_["america"] - .1, V3[0] - .1, .13, 82, INK, GOLD), ("FUEL ALMOST GONE", V3[0], t_["engine"] - .3, .13, 110, WH, RED), ("ENGINE OFF", t_["engine"] - .3, t_["glides"] - .1, .13, 130, INK, GOLD), ("HE GLIDES", t_["glides"] - .1, t_["l5"] - .05, .13, 130, WH, (40, 120, 60)),
       ("NOBODY BELIEVES IN ACCIDENTS", t_["l6"] + .1, t_["every"] - .1, .13, 80, INK, GOLD), ("EVERY MISTAKE = A PLAN", t_["every"] - .1, V5[1] + .1, .13, 96, WH, RED), ("BACK IN ALASKA", t_["l7"] + .1, t_["numb"] - .1, .13, 116, INK, GOLD), ("TOO NUMB TO CLIMB OUT", t_["numb"] - .1, t_["cockpit"] - .1, .13, 96, INK, GOLD)]
STAMPS = [("WHAT IF?", WI[0], WI[1], .13, 160, WH, -6), ("ONE MISTAKE", t_["cockpit"] - .1, 999, .12, 130, GOLD, 4)]
runzoom(globals())
