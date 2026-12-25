"""One Mistake - Torpedoes Nobody Saw (Gulf of Tonkin, 4 August 1964). Dive-into-the-map look."""
import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omkit import *
t_ = T; GU, NV, SV, AR = [PL[k] for k in ("GU", "NV", "SV", "AR")]
V1 = (t_["destroyers"] - .55, t_["l3"] - .02); V2 = (t_["l3"] + .02, t_["l4"] - .06); V3 = (t_["l4"] - .02, t_["nextday"] - .1); V4 = (t_["nextday"] + .35, t_["l5"] - .05); V5 = (t_["l6"] + .3, t_["l7"] - .05); V6 = (t_["y1968"] - .1, t_["spy"] - .3); V7 = (t_["spy"] + .15, 999); WI = (t_["l5"] - .04, t_["l6"] - .02)
def g_sea(c):
    c.drawRect(R4(-5200, -5200, 5200, 5200), P(Color=C(60, 84, 108))); grid(c); g = np.random.default_rng(5)
    for _ in range(700):
        x, y, l = float(g.uniform(-4200, 4200)), float(g.uniform(-4200, 4200)), float(g.uniform(50, 130)); q = skia.Path(); q.moveTo(x, y); q.quadTo(x + l / 4, y - 22, x + l / 2, y); q.quadTo(x + l * .75, y + 22, x + l, y); c.drawPath(q, P(Color=C(170, 196, 212, 90), Style=ST, StrokeWidth=6, StrokeCap=RC))
    serif(c, "GULF OF TONKIN", 0, 620, 54, (222, 232, 238))
def fields(c, seed, name, col=(160, 180, 118)):
    c.drawRect(R4(-5200, -5200, 5200, 5200), P(Color=C(*col))); g = np.random.default_rng(seed)
    for _ in range(90): x, y, w, h = float(g.uniform(-3800, 3400)), float(g.uniform(-3800, 3400)), float(g.uniform(160, 520)), float(g.uniform(120, 340)); c.drawRect(RW(x, y, w, h), P(Color=C(*[(136, 170, 120), (176, 192, 120), (150, 186, 170), (190, 196, 130)][int(g.integers(4))], 190))); c.drawRect(RW(x, y, w, h), P(Color=C(96, 118, 76, 130), Style=ST, StrokeWidth=5))
    for _ in range(260): c.drawCircle(float(g.uniform(-4000, 4000)), float(g.uniform(-4000, 4000)), float(g.uniform(20, 80)), P(Color=C(96, 138, 92, 130)))
    grid(c); contour(c, 1300, -1500, 1300, 8, seed); serif(c, name, 0 if "NORTH" not in name else -260, 640 if "NORTH" not in name else 560, 46 if "NORTH" not in name else 34)
def g_nv(c): fields(c, 6, "NORTH VIETNAM"); road(c, [(-3400, 460), (-800, 420), (400, 470), (3400, 420)], 74, (150, 120, 88)); sea(c, [(420, -5200), (300, -2000), (120, -600), (110, 0), (170, 330), (520, 700), (900, 2000), (1200, 5200), (5200, 5200), (5200, -5200)])
def g_sv(c): fields(c, 8, "SOUTH VIETNAM", (172, 184, 120)); road(c, [(-3400, 460), (-800, 440), (400, 450), (3400, 480)], 80, (150, 120, 88)); road(c, [(0, 3000), (20, 900), (0, 450), (-30, -200), (60, -2600)], 80, (150, 120, 88))
def g_ar(c): c.drawRect(R4(-5200, -5200, 5200, 5200), P(Color=C(206, 190, 156))); grid(c); contour(c, 1500, -1500, 1300, 8, 3); contour(c, -1700, 1300, 1200, 8, 5); serif(c, "THE SECRET ARCHIVE", 0, 560, 34); road(c, [(-3400, 460), (0, 440), (3400, 470)], 88); c.drawRect(R4(-560, -510, 574, 386), P(Color=C(20, 14, 10, 90))); c.drawRect(R4(-560, -530, 560, 370), P(Color=C(92, 108, 122))); [c.drawRect(R4(-560 + i * 140, -530, -490 + i * 140, 370), P(Color=C(100, 117, 132))) for i in range(8)]; c.drawRect(R4(-560, -530, 560, 370), P(Color=C(*PAPER), Style=ST, StrokeWidth=9))
def storm(t, w=1000, h=360):
    """dark paper clouds with rain; lightning now and then"""
    def fn(c):
        lt = max(0, 1 - ((t * .55) % 1) / .09)
        g = np.random.default_rng(3)
        for i in range(46): x = float(g.uniform(-w / 2, w / 2)); u = (t * 1.9 + float(g.random())) % 1; y = lerp(-h * .8, -10, u); c.drawLine(x, y, x - 16, y + 44, P(Color=C(200, 220, 236, 170), Style=ST, StrokeWidth=4.5, StrokeCap=RC))
        if lt > 0: q = [(120, -h * .8), (70, -h * .5), (110, -h * .5), (50, -h * .12)]; c.drawPath(poly(q, False), P(Color=C(255, 246, 190, 255 * lt), Style=ST, StrokeWidth=13, StrokeJoin=RJ))
        for i, (x, y, s, k) in enumerate(((-370, -h * .84, 150, 92), (-120, -h * .92, 190, 76), (180, -h * .88, 180, 88), (400, -h * .82, 150, 80))): cloud(c, x + 14 * math.sin(t * .8 + i), y, s, 1.0, tuple(min(255, k + v + 70 * lt) for v in (0, 8, 22)))
    return fn
def dship(t, i, fire=0.0, fc=1):
    def fn(c):
        c.rotate(3.2 * math.sin(t * 2.4 + i * 1.7)); c.save(); c.scale(fc, 1); ship(c, 0, 0, 150, 1.0, 0, "us")
        if fire > 0:
            k = (t * 3.1 + i * .37) % 1
            if k < .3: e = 1 - k / .3; b = poly([(150 + (46 if j % 2 == 0 else 20) * e * math.cos(j * math.pi / 7), -74 + (46 if j % 2 == 0 else 20) * e * math.sin(j * math.pi / 7)) for j in range(14)]); c.drawPath(b, P(Color=C(*PAPER), Style=ST, StrokeWidth=8, StrokeJoin=RJ)); c.drawPath(b, P(Color=C(255, 206, 70)))
        c.restore()
    return fn
def wave(t, i, w=220): 
    def fn(c): c.translate(10 * math.sin(t * 2 + i), 0); q = skia.Path(); q.moveTo(-w / 2, 0); [q.quadTo(-w / 2 + (j + .5) * w / 4, -58 - 10 * math.sin(t * 3 + i + j), -w / 2 + (j + 1) * w / 4, -14) for j in range(4)]; q.lineTo(w / 2, 0); q.close(); cut(c, [(q, (92, 130, 156))], 8)
    return fn
def deck(x, y, w, dp, f, name="USS MADDOX"):
    b = Box(x, y, w, 44, dp, lambda c, w_, h: (c.drawRect(R4(-w_ / 2, -h, w_ / 2, 0), P(Color=C(120, 128, 138))), txt(c, name, 0, -h * .5, 28, (240, 240, 236))), (150, 158, 168), (96, 104, 114), f); b.key = y + dp; return b
def night(t):
    a, z = V1[0] - .3, V1[1] + .3; f = lambda d: pop(t, a + d, 1e9); it = []
    it.append(Cut(0, 380, 1100, 420, storm(t), f=f(0), shadow=.3))
    k = V2[0] - .15; ph2 = t > k
    for i, (x, y) in enumerate(((-250, 60), (250, 160))): it.append(Cut(x + 16 * math.sin(t * .7 + i), y, 400, 240, dship(t, i, 1.0 if t_["open"] - .1 < t < t_["nobody"] - .1 else 0, -1 if i == 0 else 1), f=f(.08 + i * .1)))
    it += [Cut(x, y, 230, 80, wave(t, i), f=f(.04 + i * .04), shadow=.2) for i, (x, y) in enumerate(((-480, 20), (0, 90), (480, 90), (-330, -60), (140, 0)))]
    if t > t_["screens"] - .35 and t < V2[0] + .1:
        n = clamp((t - t_["blips"] + .7) / .9) * 9; g = np.random.default_rng(4); bl = [(float(g.uniform(-.7, .7)), float(g.uniform(-.7, .7)), .055 + .03 * math.sin(t * 9 + i), 1) for i in range(int(n))]
        it.append(Cut(0, -230, 330, 420, scope(t, bl, "TORPEDOES?" if t > t_["torp"] - .1 else "SONAR", 150), f=pop(t, t_["screens"] - .35, V2[0] - .1)))
    if ph2:
        v = clamp((t - t_["torps"] + .1) / max(.3, t_["n20"] + .15 - t_["torps"])); n = int(round(20 * v))
        def rep(c): cut(c, [(rect(-6 - 90, -70, -84, 0), (110, 80, 56)), (rect(84, -70, 96, 0), (110, 80, 56)), (rect(-170, -300, 170, -56, 12), (246, 238, 214))], 10); txt(c, "ATTACKS REPORTED", 0, -262, 40, (120, 50, 40)); txt(c, f"{n}+" if n >= 20 else str(n), 0, -150, 150, (204, 40, 34))
        def see(c): cut(c, [(rect(-96, -70, -84, 0), (110, 80, 56)), (rect(84, -70, 96, 0), (110, 80, 56)), (rect(-170, -300, 170, -56, 12), (246, 238, 214))], 10); txt(c, "SEEN BY MADDOX", 0, -262, 40, (120, 50, 40)); txt(c, "0", 0, -150, 160, (40, 60, 90))
        if t > t_["torps"] - .35: it.append(Cut(-190, -190, 380, 330, rep, f=pop(t, t_["torps"] - .3, V2[1] + .05)))
        if t > t_["seen"] - .3: it.append(Cut(200, -210, 380, 330, see, f=pop(t, t_["seen"] - .25, V2[1] + .05)))
        if t_["nobody"] - .5 < t < t_["torps"]: it += [deck(0, -300, 720, 150, pop(t, t_["nobody"] - .55, t_["torps"] - .2))] + [Cut(x, y, 150, 215, sailor(i, t, look=True), f=pop(t, t_["nobody"] - .4 + i * .1, t_["torps"] - .3), z=44) for i, (x, y) in enumerate(((-230, -210), (0, -230), (230, -210)))]
    return it
def sailor(i, t, arm=None, look=False, fc=1, s=84):
    def ex(c, s): cut(c, [(rect(s * .12, -s * 1.78, s * .5, -s * 1.62, s * .05), (40, 42, 48))], s * .07)
    return lambda c: person(c, 0, 0, s, (238, 240, 242), 1.0, (1 if i % 2 else -1) if look else fc, "cap", -40 if look else arm, t, i, legs=(214, 218, 224), hatc=(250, 250, 250), extra=ex if look else None, bob=.03)
def bridge(t):
    a, z = V3[0] - .1, V3[1] + .08; f = lambda d: pop(t, a + d, z); it = []; d_ = t > t_["doubt"] - .6; cb = t > t_["cables"] - .3
    it.append(Cut(0, 380, 1100, 420, storm(t), f=f(0), shadow=.3)); it.append(Cut(250, 160, 400, 240, dship(t, 1), f=f(0))); it += [Cut(x, y, 230, 80, wave(t, i), f=f(0), shadow=.2) for i, (x, y) in enumerate(((-480, 20), (0, 90), (480, 90)))]
    it.append(deck(-110, -190, 560, 240, f(.02)))
    it.append(Cut(-240, -90, 230, 290, lambda c: person(c, 0, 0, 110, (238, 240, 242), 1.0, 1, "cap", -62 if d_ and not cb else None, t, 0, legs=(214, 218, 224), hatc=(250, 250, 250)), f=f(.08), z=44))
    if d_ and not cb: it += [Cut(-110 + i * 70, -120, 90, 130, lambda c, i=i: (c.rotate(-12 + i * 12), txt(c, "?", 0, -60, 130, (255, 214, 60)))[0], f=pop(t, t_["doubt"] - .55, t_["cables"] - .1), z=250 + 16 * math.sin(t * 4 + i), shadow=0, thick=0) for i in range(3)]
    if cb:
        ov = t > t_["overeager"] - .1; fr = t > t_["freak"] - .1
        def cable(c):
            cut(c, [(rect(-210, -350, 210, 0, 4), (248, 240, 216))], 11); c.drawRect(R4(-210, -350, 210, -292), P(Color=C(60, 59, 110))); txt(c, "CABLE TO WASHINGTON", 0, -321, 40, (250, 246, 232))
            for k, (on, s_) in enumerate(((fr, "\"FREAK WEATHER\""), (ov, "\"OVEREAGER SONARMEN\""))):
                y = -210 + k * 105
                if on: c.drawRect(R4(-190, y - 40, 190, y + 40), P(Color=C(255, 224, 90))); txt(c, s_, 0, y, 62, INK, maxw=360)
                else: [c.drawLine(-180, y - 14 + q * 28, 170 - q * 60, y - 14 + q * 28, P(Color=C(150, 140, 120), Style=ST, StrokeWidth=8)) for q in (0, 1)]
        it.append(Cut(120, -230, 460, 390, cable, f=pop(t, t_["cables"] - .25, z)))
    return it
def bombs(t):
    """bombs fall from the jets onto the empty oil tanks and burst"""
    it = []
    def bomb(c): cut(c, [(poly([(-7, -58), (-20, -82), (20, -82), (7, -58)]), (70, 76, 74)), (oval(-15, -66, 15, 0), (60, 66, 70))], 7)
    for i, (x, y, dt) in enumerate(((-250, 100, 0), (-110, 118, .30))):
        h = t_["bombing"] + .2 + dt; u = (t - h + .55) / .55
        if 0 < u < 1: it.append(Cut(x - 60 * (1 - u), y, 60, 100, bomb, z=330 * (1 - u * u), key=y - 8))
        elif 1 <= u and t < min(h + 1.6, V4[1] - .02): it.append(Cut(x, y - 6, 460, 460, lambda c, e=t - h: blast(c, 0, -70, 150, e), shadow=0, thick=0, key=y - 9))
    return it
def raid(t):
    a, z = V4[0] - .3, V4[1] + .08; f = lambda d: pop(t, a + d, z); it = []
    it.append(Cut(-360, 560, 700, 330, mountains(560, 230, [(96, 140, 96), (116, 158, 108), (84, 126, 92)], 5, cap=(150, 184, 130), n=6), f=f(0))); it += [Cut(x, y, 170, 210, palm, f=f(.05 + i * .04)) for i, (x, y) in enumerate(((-470, 240), (-420, 360), (-60, 380), (-520, 60), (-540, -100)))]
    def tank_(i):
        b = t > t_["bombing"] + .25 + (0, 0, 0, .3)[i] and i != 0; k = .34 if b else 1.0; m = lambda *q: tuple(v * k for v in q)
        return lambda c: (cut(c, [(rect(-62, -92 + 30 * b, 62, -6), m(214, 216, 210)), (oval(-62, -20, 62, 8), m(214, 216, 210)), (oval(-62, -108 + 30 * b, 62, -76 + 30 * b), m(236, 238, 232))], 9), c.drawRect(R4(-62, -56, 62, -44), P(Color=C(*m(196, 70, 56)))), b and [c.drawCircle(14 * math.sin(q * 5 + i), -80 - 130 * q, 16 + 34 * q, P(Color=C(60, 58, 56, 190 * (1 - q)))) for q in [((t * .6 + j / 4 + i * .2) % 1) for j in range(4)]])
    def pboat(i): return lambda c: (c.rotate(3 * math.sin(t * 3 + i)), cut(c, [(poly([(-92, -30), (104, -38), (72, 0), (-80, 0)]), (96, 112, 104)), (rect(-34, -66, 26, -30, 4), (140, 152, 146)), (rect(-6, -104, 0, -64), (70, 76, 74))], 8), c.drawPath(star(-60, -16, 10), P(Color=C(250, 214, 60))))
    it += [Cut(x, y, 170, 220, tank_(i), f=f(.08 + i * .05)) for i, (x, y) in enumerate(((-330, 230), (-180, 270), (-250, 110), (-90, 130)))]; it += [Cut(x, y, 230, 130, pboat(i), f=f(.16 + i * .06)) for i, (x, y) in enumerate(((270, 230), (400, 110), (260, -10)))]; it.append(Cut(-20, 60, 200, 260, pole("vn", t), f=f(.12)))
    u = (t - V4[0]) / 2.6; it += [Fly(-560 + i * 210 + u * 520, -330 + (i % 2) * 130 + u * 260, 330 + 10 * math.sin(t * 3 + i), 150, jet3(110, "jet", (206, 210, 214), "us", t), f=f(.15 + i * .08), ang=-28) for i in range(4)]
    it += bombs(t)
    return it
def expect(t):
    a, z = V5[0] - .3, V5[1] + .08; f = lambda d: pop(t, a + d, z); it = []; en = t > t_["like"] - .15
    it.append(Cut(0, 380, 1100, 420, storm(t), f=f(0), shadow=.3)); it += [Cut(x, y, 230, 80, wave(t, i), f=f(.04 + i * .03), shadow=.2) for i, (x, y) in enumerate(((-480, 40), (480, 90), (-400, -190)))]
    g = np.random.default_rng(8); pts = [(float(q[0]), float(q[1])) for q in g.uniform(-.62, .62, (5, 2))]
    def big(c):
        scope(t, [] if en else [(x, y, .06 + .02 * math.sin(t * 8 + i), 1) for i, (x, y) in enumerate(pts)], "ENEMY!" if en else "SOMETHING...", 220)(c)
        if en:
            e = clamp(upop(t - t_["like"] + .15), 0, 1.1)
            for i, (x, y) in enumerate(pts): c.save(); c.translate(x * 200, -220 * 1.42 + y * 200); c.scale(e, e); (c.rotate((i * 53) % 360), torpedo(t, 26)(c)); c.restore()
    it.append(deck(30, -240, 780, 170, f(.04))); it.append(Cut(40, 60, 540, 620, big, f=f(.06))); it.append(Cut(-260, -150, 170, 230, sailor(1, t, -50 + 26 * math.sin(t * 13) if en else None), f=f(.16), z=44)); it.append(Cut(330, -160, 170, 230, sailor(2, t, -50 + 26 * math.sin(t * 13 + 1) if en else None, fc=-1), f=f(.22), z=44))
    return it
def troops(t):
    a, z = V6[0] - .3, V6[1] + .08; f = lambda d: pop(t, a + d, z); it = []; v = ease((t - t_["y1968"]) / max(.5, t_["n500"] + .5 - t_["y1968"]))
    it += [Cut(x, y, 170, 210, palm, f=f(.03 + i * .03)) for i, (x, y) in enumerate(((-520, 330), (-380, 420), (420, 430), (540, 320)))]; it.append(Cut(250, 330, 330, 190, tent((132, 138, 96)), f=f(.05))); it.append(Cut(-220, 340, 330, 190, tent((150, 146, 104)), f=f(.08)))
    k = 0
    for r in range(6):
        for q in range(7):
            k += 1
            it.append(Cut(-420 + q * 140 + (r % 2) * 40, 210 - r * 100, 130, 180, lambda c, k=k: person(c, 0, 0, 66, (112, 122, 84), 1.0, 1, "cap", None, t, k, legs=(84, 92, 62), hatc=(84, 94, 62), bob=.06), f=f(.2) if k % 3 == 0 else pop(t, t_["n500"] - .15, z)))
    it.append(Cut(lerp(-760, 700, clamp((t - V6[0]) / 4.6)), -430, 220, 110, truck(t), f=f(.2)))
    return it
def fish(t):
    def fn(c):
        w = math.sin(t * 26) * 16; cut(c, [(poly([(-80, 0), (-128, -40), (-112, 0), (-128, 40)]), (60, 120, 160)), (poly([(10, -18), (-60, -100 - w), (-34, -16)]), (150, 206, 230)), (oval(-90, -30, 90, 30), (84, 156, 196)), (poly([(20, 6), (-40, 70 + w), (-16, 12)]), (150, 206, 230))], 9); c.drawCircle(58, -8, 11, P(Color=C(255, 255, 255))); c.drawCircle(61, -8, 6, P(Color=C(20, 24, 30))); q = skia.Path(); q.addArc(R4(50, -4, 82, 18), 20, 110); c.drawPath(q, P(Color=C(20, 40, 60), Style=ST, StrokeWidth=4, StrokeCap=RC))
    return fn
def archive(t):
    a = V7[0] - .3; f = lambda d: pop(t, a + d); it = []; o = t > t_["title"] - .9; e = clamp((t - t_["flying"] + .35) / 1.0)
    it += [Box(x, 260, 170, 270, 110, lambda c, w, h_: (c.drawRect(R4(-w / 2, -h_, w / 2, 0), P(Color=C(134, 146, 134))), [(c.drawRect(R4(-w * .42, -h_ * (.96 - i * .24), w * .42, -h_ * (.76 - i * .24)), P(Color=C(158, 170, 156))), c.drawRect(R4(-16, -h_ * (.88 - i * .24), 16, -h_ * (.84 - i * .24)), P(Color=C(80, 88, 80)))) for i in range(4)]), (170, 182, 168), (100, 112, 100), f(i * .05)) for i, x in enumerate((-430, -250, 250, 430))]
    fl = t > t_["flying"] - .15
    it.append(Cut(0, 10, 460, 420, lambda c: card(c, 0, -10, 400, ["...AND THE", "FLYING FISH"] if fl else ["4 AUGUST", "1964"], "SECRET HISTORY", None, 0, -3, h=330, hc=(120, 40, 34)), f=f(.12)))
    if e > 0:
        for i in range(3):
            u = clamp((t - t_["flying"] + .3 - i * .16) / 1.15)
            if u > 0:
                lx = (270, -270, 30)[i]; w = 1 - u; hv = 420 * 4 * u * (1 - u) * .8; pause = u >= 1
                it.append(Cut(lerp(0, lx, u), -190 - 60 * i * u, 280, 260, lambda c, u=u, i=i, pause=pause: (c.translate(0, -70), c.scale(-1 if (270, -270, 30)[i] < 0 else 1, 1), c.rotate(lerp(-50, 40, u) if not pause else 6 * math.sin(t * 8 + i)), c.scale(1.15, 1.15), fish(t)(c)), f=1.0, z=hv + (18 * abs(math.sin(t * 5 + i)) if pause else 0), shadow=.5))
    return it
B_ = lambda vis, fn: (lambda t, side: fn(t) if side == "back" and vis[0] - .4 < t < vis[1] + .1 else [])
def i_gu(t, side):
    if side != "back": return []
    if V1[0] - .4 < t < V3[0]: return night(t)
    if V3[0] <= t < V3[1] + .1: return bridge(t)
    if V5[0] - .4 < t < V5[1] + .1: return expect(t)
    return []
STOPS = [dict(at=GU, ground=g_sea, items=i_gu, haze=(74, 94, 118)), dict(at=NV, ground=g_nv, items=B_(V4, raid), haze=(200, 212, 180)), dict(at=SV, ground=g_sv, items=B_(V6, troops), haze=(204, 212, 176)), dict(at=AR, ground=g_ar, items=B_((V7[0], 1e9), archive), haze=(202, 208, 180))]
FLAGS = []; FACES = {}
DMZ = [ll(a, b) for a, b in ((16.75, 106.62), (17.0, 106.9), (17.02, 107.12))]
VB = [ll(23.5, 101.8), ll(17.0, 109.4), ll(8.3, 109.6)]; XM = ll(17.0, 106.9)[1]
def PRINT(c):
    c.save(); c.clipRect(R4(-9000, -9000, 9000, XM)); fill_flag(c, "vn", "vn", .9, (VB[0][0], VB[0][1], VB[1][0], VB[1][1])); c.restore(); c.save(); c.clipRect(R4(-9000, XM, 9000, 9000)); fill_flag(c, "vn", "rvn", .9, (ll(17, 106.4)[0], XM, VB[2][0], VB[2][1])); c.restore()
def ROUTES(c, t, al):
    q = poly(DMZ, False); c.drawPath(q, P(Color=C(*PAPER), Style=ST, StrokeWidth=24)); c.drawPath(q, P(Color=C(*RED), Style=ST, StrokeWidth=14))
    for s_, la, lo_ in (("NORTH", 22.35, 104.9), ("VIETNAM", 21.95, 104.9), ("SOUTH", 13.4, 108.25), ("VIETNAM", 13.0, 108.2)): x, y = ll(la, lo_); serif(c, s_, x, y, 33, (255, 248, 220), 255)
def mship(t, i): return lambda c: (c.rotate(3 * math.sin(t * 2.4 + i)), ship(c, 0, 0, 190, 1.0, 0, "us"))
FLEET = lambda t, f_: [Cut(GU[0] - 70 + i * 230, -GU[1] - 120 - i * 170, 470, 270, mship(t, i), f=f_(i)) for i in range(2)]
def mapitems(t):
    it = []; hook = t < t_["l2"] + .1
    if t < V1[0]: it += FLEET(t, lambda i: pop(t, -.2 + i * .1, V1[0] - .3))
    if hook:
        nv_ = t > t_["never"] - .15
        if t > t_["attack"] - .3 and not nv_: it += [Fly(GU[0] + 60 + 520 * math.cos(q) * k, -GU[1] - 150 + 420 * math.sin(q) * k, 4, 260, torpedo(t, 62), f=pop(t, t_["attack"] - .3 + i * .06), ang=180 - math.degrees(math.atan2(420 * math.sin(q), 520 * math.cos(q)))) for i, q in enumerate((.12, -.42, -.85, -1.3)) for k in [.85 - .3 * clamp((t - t_["attack"] + .3) / 1.0)]]
        it.append(Cut(GU[0] + 90, -GU[1] - 640, 900, 640, lambda c: (c.scale(2.3, 2.3), (sign(["NEVER", "HAPPENED?"], (60, 59, 110), 250) if nv_ else label("ATTACK!", (190, 40, 36)))(c)), f=pop(t, (t_["never"] - .15) if nv_ else t_["attack"] - .25, t_["l2"] + .05)))
    if WI[0] - .1 < t < WI[1] + .2: it.append(Cut(GU[0] + 60, -GU[1] - 560, 900, 640, lambda c: (c.scale(2.6, 2.6), label("WAIT. CHECK.", (40, 120, 60))(c)), f=pop(t, t_["waited"] - .75, WI[1] + .1))); it += FLEET(t, lambda i: 1.0)
    return it
def hud(c, t): pass
def over(c, t, cam, j): pass
Q = lambda st: (lambda dx, dy, d, yaw, pit, z: pose(st, dx, dy, d, yaw, pit, z)); QG, QN, QS, QA = Q(GU), Q(NV), Q(SV), Q(AR)
CAMZ = [(-.01, GU[0] - 60, GU[1] + 330, 2700, -6, 56, 0), (t_["war"], GU[0] - 10, GU[1] + 230, 2200, 4, 52, 0), (t_["never"], GU[0] + 60, GU[1] + 230, 1950, 6, 49, 0), (t_["l2"] + .1, GU[0] + 70, GU[1] + 210, 1850, 7, 49, 0), (t_["august"], GU[0] + 40, GU[1] + 120, 1750, 3, 51, 0),
        (V1[0] + .4, *QG(0, 0, 2050, -5, 38, 110)), (t_["screens"], *QG(0, 0, 1750, 6, 32, 140)), (V1[1], *QG(0, 40, 1500, 8, 29, 160)), (t_["nobody"], *QG(0, 20, 1650, -5, 31, 150)), (t_["n20"], *QG(-30, 50, 1500, -8, 29, 150)), (V2[1], *QG(20, 50, 1450, 5, 28, 150)),
        (t_["doubt"], *QG(-60, 40, 1500, 6, 28, 160)), (t_["freak"], *QG(20, 50, 1330, -6, 27, 160)), (V3[1], *QG(40, 50, 1270, -8, 26, 160)), ((V3[1] + V4[0]) / 2 + .1, (GU[0] + NV[0]) / 2, (GU[1] + NV[1]) / 2, 1100, 0, 56, 0), (V4[0] + .2, *QN(0, -30, 2050, -6, 40, 130)), (V4[1], *QN(20, -20, 1750, 7, 34, 170)),
        (WI[0] + .5, GU[0] - 20, GU[1] + 260, 2500, 0, 57, 0), (WI[1] - .1, GU[0] + 30, GU[1] + 210, 2150, -4, 53, 0), (V5[0] + .2, *QG(0, -10, 1950, 5, 36, 150)), (V5[1], *QG(20, 30, 1500, -7, 30, 190)), ((V5[1] + V6[0]) / 2 + .1, (GU[0] + SV[0]) / 2, (GU[1] + SV[1]) / 2, 2300, 0, 58, 0),
        (V6[0] + .3, *QS(0, 0, 1900, -6, 40, 90)), (V6[1], *QS(0, -40, 1900, 6, 36, 100)), ((V6[1] + V7[0]) / 2, (AR[0] + SV[0]) / 2, (AR[1] + SV[1]) / 2, 1300, 0, 58, 0), (V7[0] + .3, *QA(0, 10, 1950, -5, 36, 120)), (t_["flying"], *QA(0, 30, 1500, 6, 29, 170)), (99, *QA(0, 40, 1480, 9, 28, 170))]
WASHES = [WI]
HUD = [("DEEPER INTO WAR", .05, t_["attack"] - .1, .13, 116, WH, RED), ("OVER AN ATTACK...", t_["attack"] - .1, t_["never"] - .15, .13, 112, WH, RED), ("...THAT NEVER HAPPENED?", t_["never"] - .15, t_["l2"] - .02, .13, 92, INK, GOLD), ("4 AUGUST 1964", t_["l2"] + .1, t_["destroyers"] - .2, .13, 118, INK, GOLD), ("2 DESTROYERS, 1 STORM", t_["destroyers"] - .2, t_["screens"] - .1, .13, 96, INK, GOLD), ("BLIPS EVERYWHERE", t_["screens"] - .1, t_["torp"] - .1, .13, 112, WH, (40, 120, 60)), ("TORPEDOES!", t_["torp"] - .1, t_["l3"] - .02, .13, 134, WH, RED),
       ("THEY FIRE FOR HOURS", t_["l3"] + .05, t_["nobody"] - .1, .13, 104, WH, RED), ("AT NOBODY?", t_["nobody"] - .1, t_["torps"] - .15, .13, 130, INK, GOLD), ("ATTACKS REPORTED...", t_["torps"] - .15, t_["seen"] - .15, .13, 100, WH, RED), ("SEEN: 0", t_["seen"] - .15, t_["l4"] - .05, .13, 140, INK, GOLD), ("CAPTAIN JOHN HERRICK", t_["l4"] + .02, t_["doubt"] - .1, .13, 98, INK, GOLD), ("STARTS TO DOUBT", t_["doubt"] - .1, t_["cables"] - .1, .13, 112, INK, GOLD), ("HE CABLES WASHINGTON", t_["cables"] - .1, t_["freak"] - .1, .13, 96, INK, GOLD), ("\"FREAK WEATHER\"?", t_["freak"] - .1, t_["overeager"] - .1, .13, 108, INK, GOLD), ("\"OVEREAGER SONARMEN\"?", t_["overeager"] - .1, V3[1], .13, 92, INK, GOLD),
       ("THE NEXT DAY", t_["nextday"] - .05, t_["bombing"] - .15, .13, 118, WH, RED), ("AMERICA BOMBS NORTH VIETNAM", t_["bombing"] - .15, t_["l5"] - .05, .13, 82, WH, RED), ("EXPECT AN ENEMY...", t_["l6"] + .1, t_["every"] - .1, .13, 104, INK, GOLD), ("...AND YOU SEE ONE", t_["every"] - .1, V5[1] + .05, .13, 104, WH, RED), ("BY 1968", t_["l7"] + .08, t_["n500"] - .15, .13, 128, INK, GOLD), ("500,000+ TROOPS", t_["n500"] - .15, t_["spy"] - .3, .13, 118, WH, RED), ("THE SECRET HISTORY", t_["spy"] - .1, t_["flying"] - .15, .13, 108, INK, GOLD)]
STAMPS = [("WHAT IF?", WI[0], WI[1], .13, 160, WH, -6), ("FLYING FISH!", t_["flying"] - .1, 999, .12, 136, GOLD, 4)]
runzoom(globals())
