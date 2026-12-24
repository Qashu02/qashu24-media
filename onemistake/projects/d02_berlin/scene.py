"""One Mistake - One Careless Answer (Berlin, 9 November 1989). Dive-into-the-map look."""
import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omkit import *
t_ = T; PR, WL = 1750, 0; BE = PL["Berlin"]
V0 = (-1, t_["l2"] + .05); V2 = (t_["live"] - .1, t_["l4"] - .05); V3 = (t_["thousands"] + .35, t_["l5"] - .06); V4 = (t_["l5"] + .3, t_["l7"] - .08); V6 = (t_["hammers"] - .6, 999); WI = (t_["l5"] - .04, t_["l6"] - .02)
at = lambda cy, y: -cy + y
def ground(c):
    town(c, 6, 900, keep=[(-900, -520, 900, 760), (-800, PR - 620, 800, PR + 620)])
    c.drawRect(R4(-5200, -150, 5200, 10), P(Color=C(236, 222, 186))); c.drawLine(-5200, 6, 5200, 6, P(Color=C(150, 60, 46), Style=ST, StrokeWidth=9, PathEffect=skia.DashPathEffect.Make([44, 22, 8, 22], 0)))
    sea(c, [(-5200, -1200), (-3000, -1100), (-1500, -1500), (-300, -1250), (900, -1500), (2400, -1150), (5200, -1400), (5200, -1700), (2400, -1450), (900, -1800), (-300, -1540), (-1500, -1800), (-3000, -1400), (-5200, -1500)]); road(c, [(0, 1300), (0, 700), (0, 0), (0, -700), (-60, -1100), (0, -2600)], 130); road(c, [(-3600, 470), (-900, 460), (0, 460), (900, 460), (3600, 480)], 88)
    c.drawRect(R4(-640, PR - 560, 640, PR + 600), P(Color=C(60, 40, 20, 90))); c.drawRect(R4(-620, PR - 570, 620, PR + 580), P(Color=C(150, 116, 96)))
    for i in range(12): c.drawRect(R4(-620 + i * 104, PR - 570, -620 + i * 104 + 52, PR + 580), P(Color=C(160, 126, 104)))
    c.drawRect(R4(-620, PR - 570, 620, PR + 580), P(Color=C(74, 52, 40), Style=ST, StrokeWidth=18)); c.drawRect(R4(-620, PR - 570, 620, PR + 580), P(Color=C(*PAPER), Style=ST, StrokeWidth=5)); serif(c, "WEST BERLIN", -330, -330, 38); serif(c, "EAST BERLIN", -330, 400, 38); serif(c, "PRESS CENTER", 0, PR + 760, 60)
GU = ((92, 108, 92), (70, 82, 72))
def guard(i, t, arm=None, fc=1, bob=0): return lambda c: person(c, 0, 0, 92, GU[0], 1.0, fc, "cap", arm, t, i, legs=GU[1], hatc=(74, 88, 76), bob=bob)
def wall(t, vis, mode):
    a, z = vis[0] - .3, vis[1] + .08; f = lambda d: 1.0 if a < -.5 else pop(t, a + d, z); g = (lambda d: f(d) * (1 - ease((t - z + .26) / .26)) if a < -.5 else f(d)); it = []; Y = lambda y: at(WL, y)
    late = mode == "end"; xs = [-690, -540, -390, -240, 240, 390, 540, 690]
    for i, x in enumerate(xs):
        if late and i in (2, 5): continue
        it.append(Cut(x, Y(70), 160, 175, wallseg(146, 150, 0), f=g(.02 + i * .03)))
    it.append(Cut(-560, Y(170), 130, 335, tower, f=g(.1))); it += [Cut(x, Y(y), 100, 140, tree, f=g(.12 + i * .03)) for i, (x, y) in enumerate(((-330, 330), (300, 350), (520, 300), (640, 390)))]
    if not late:
        u = ease((t - t_["raises"] + .1) / .7) if mode == "gate" else 0; it.append(Cut(0, Y(40), 330, 330, barrier(u, 300), f=g(.1)))
        it.append(Box(330, Y(-90), 190, 110, 90, front_face((206, 200, 180), "GDR BORDER", 3), (150, 84, 66), (150, 146, 130), g(.14)))
    if mode == "hook": it += [Cut(x, Y(y), 160, 220, guard(i, t, fc=fc), f=g(.1)) for i, (x, y, fc) in enumerate(((-250, -70, 1), (130, -120, -1), (-480, -110, 1), (520, -230, -1)))]
    if mode == "gate":
        it.append(Cut(215, Y(-60), 170, 230, guard(1, t, -40 if t > t_["raises"] - .2 else (8 if t_["phones"] - .1 < t else None), -1), f=pop(t, t_["officer"] - .15, z))); it.append(Cut(315, Y(-125), 170, 150, lambda c: phone(c, 0, 0, 52, t - t_["phones"], 1.0, ringing=t < t_["noorder"]), f=pop(t, t_["phones"] - .1, z), shadow=.5))
        go = max(0, t - t_["raises"] - .1)
        for i in range(24):
            r, k = divmod(i, 6); x = -380 + k * 88 + (r % 2) * 44; y = -150 - r * 105; t0 = V3[0] + .1 + (i * .09 if i < 12 else (t_["crowd"] - V3[0] - .2) + (i - 12) * .06)
            if go > 0: q = clamp((go - r * .1) / 1.15); x, y = lerp(x, -60 + (k - 2.5) * 34, min(1, q * 1.6)), lerp(y, 330 - r * 60, q)
            it.append(Cut(x, Y(y), 150, 215, civ(i, t, -58 + 22 * math.sin(t * 9 + i) if (i % 3 == 0 and t > t_["open"] - .2) or go > 0 else None, 1, .09), f=pop(t, t0, z)))
    if late:
        for i, (x, y, fc) in enumerate(((-330, -40, -1), (300, -40, 1), (-440, -60, 1), (430, -70, 1))): it.append(Cut(x, Y(y), 170, 220, hammerman(t, CIV[i], i, fc), f=g(.2 + i * .07)))
        for i, (x, y) in enumerate(((-120, -150), (60, -230), (170, -120))): it.append(Cut(x, Y(y), 140, 100, lambda c, i=i: (c.scale(1.5, 1.5), woodpecker(t, i * 2)(c)), f=pop(t, t_["wood"] - .35 + i * .13)))
        it += [Cut(x, Y(y), 150, 215, civ(i + 3, t, -55 + 20 * math.sin(t * 8 + i), fc, .08), f=g(.3 + i * .06)) for i, (x, y, fc) in enumerate(((-40, 160, 1), (70, 190, -1), (-330, -300, 1), (330, -310, -1)))]
    return it
def press(t):
    w = t > WI[0]; vis = V4 if w else V2; a, z = vis[0] - .3, vis[1] + .08; f = lambda d: pop(t, a + d, z); it = []; Y = lambda y: at(PR, y); know = t > t_["l6"]
    it.append(Box(-60, Y(430), 760, 250, 60, lambda c, w_, h: (c.drawRect(R4(-w_ / 2, -h, w_ / 2, 0), P(Color=C(70, 104, 128))), [c.drawRect(R4(-w_ / 2 + i * 76, -h, -w_ / 2 + i * 76 + 38, 0), P(Color=C(80, 116, 140))) for i in range(10)], txt(c, "PRESS CONFERENCE", 0, -h * .8, 48, (250, 246, 232))), (110, 140, 160), (52, 80, 100), f(0)))
    it.append(Cut(-60, Y(330), 190, 250, lambda c: person(c, 0, 0, 104, (96, 92, 100), 1.0, 1, "hair", (-34 if know and t > t_["guessed"] else 6), t, 0, hatc=(150, 146, 140), bob=0), f=f(.1))); it.append(Box(-60, Y(215), 470, 88, 80, lambda c, w_, h: (c.drawRect(R4(-w_ / 2, -h, w_ / 2, 0), P(Color=C(150, 100, 66))), txt(c, "SCHABOWSKI", 0, -h * .5, 46, (250, 240, 210))), (190, 140, 96), (110, 72, 48), f(.08)))
    it.append(Cut(-150, Y(230), 120, 100, lambda c: (c.translate(0, -88), mics(c)), f=f(.18), shadow=0, key=Y(214)))
    if not know: 
        s_ = ["PRESS RELEASE:", "10 NOVEMBER"] if not w and t > t_["nobody"] - .5 else ["NEW TRAVEL", "RULE"]; it.append(Cut(330, Y(250), 260, 230, lambda c: card(c, 0, -10, 220, s_, "THE NOTE", None, 0, 5), f=pop(t, t_["reads"] - .1 if not w else a + .2, z)))
        if not w and t > t_["nobody"] - .2: it.append(Cut(330, Y(130), 300, 190, lambda c: (c.scale(.95, .95), label("NOT EXPLAINED")(c)), f=pop(t, t_["nobody"] - .1, t_["journ"] - .1)))
    else:
        it.append(Cut(330, Y(240), 300, 240, lambda c: card(c, 0, -10, 230, ["\"I DON'T", "KNOW\""], "THE HONEST ANSWER", "SCARY" if t > t_["dontknow"] + .9 else None, t - t_["dontknow"] - .9, -5), f=pop(t, t_["dontknow"] - .15, t_["guessed"] - .15)))
        it.append(Cut(335, Y(170), 330, 330, tvset(lambda c, w_, h: (c.drawRect(R4(-w_, -h, w_, h), P(Color=C(80, 116, 140))), txt(c, "IT'S OPEN!" if t > t_["promise"] - .5 else "LIVE", 0, 0, 62, (255, 240, 200), maxw=w_ * .9)), 300), f=pop(t, t_["guessed"] - .2, z)))
    it += [Cut(x, Y(y), 170, 170, tvcam(fc), f=f(.2 + i * .05)) for i, (x, y, fc) in enumerate(((-440, 60, 1), (420, -60, -1)))]
    for i, (x, y) in enumerate(((-280, -110), (-90, -150), (110, -110), (290, -190), (-190, -330), (30, -350), (230, -390))): arm = -62 if (i == 2 and t_["journ"] - .2 < t < t_["asfar"]) else None; it.append(Cut(x, Y(y), 150, 215, civ(i + 1, t if arm else 0, arm, 1 if x < 0 else -1, .05), f=f(.2 + i * .04)))
    return it
def items(t, side):
    if side != "back": return []
    if t < V0[1] + .1: return wall(t, V0, "hook")
    if t < V2[1] + .1: return press(t)
    if t < V3[1] + .08: return wall(t, V3, "gate")
    if t < V4[1] + .1: return press(t)
    return wall(t, V6, "end") if t > V6[0] - .4 else []
STOPS = [dict(at=BE, ground=ground, items=items, haze=(226, 208, 170), detail=[(0, 0), (0, PR)])]
FLAGS = [("su", "su", -1, 999)]
IGB = [ll(a, b) for a, b in ((53.96, 10.9), (53.4, 10.9), (53.1, 11.4), (52.85, 10.8), (52.4, 10.95), (51.9, 10.65), (51.5, 10.3), (51.3, 9.95), (50.95, 10.05), (50.55, 10.0), (50.4, 10.6), (50.3, 11.1), (50.45, 11.5), (50.35, 11.95))]
FACES = {}
M1 = (t_["l2"] + .3, t_["live"] - .35); M2 = (t_["l7"], t_["hammers"] - .3)
BY = ll(48.75, 11.6); R1, R2 = route_path([PL["DDR"], PL["CZ"], BY], -.2), route_path([PL["DDR"], PL["CZ"], PL["HU"], ll(47.75, 14.6), BY], -.13)
GDR = poly(IGB + [ll(50.15, 12.3), ll(50.2, 13.6), ll(50.7, 15.2), ll(52.0, 15.2), ll(53.0, 14.9), ll(54.95, 14.5), ll(54.95, 11.4), ll(54.3, 11.0)])
_GI = []
def gdr(c):
    c.save(); c.clipPath(GDR, doAntiAlias=True); a, b = ll(54.4, 10.0), ll(50.2, 15.1); fill_flag(c, "de", "de", 1.0, (a[0], a[1], b[0], b[1])); c.restore(); x, y = ll(52.35, 12.2); c.drawCircle(x, y + 26, 30, P(Color=C(214, 40, 40))); c.drawCircle(x, y + 26, 30, P(Color=C(240, 200, 70), Style=ST, StrokeWidth=8))
def ROUTES(c, t, al):
    if not _GI:                                                              # painted once to an image, fades with the inner border
        x0, y0, x1, y1 = [int(v) for v in GDR.getBounds().makeOutset(20, 20)]; sf = skia.Surface((x1 - x0) * 2, (y1 - y0) * 2); q = sf.getCanvas(); q.scale(2, 2); q.translate(-x0, -y0); q.drawImage(tex, X0, Y0); q.save(); gdr(q); q.restore(); m = skia.Surface((x1 - x0) * 2, (y1 - y0) * 2); mc = m.getCanvas(); mc.scale(2, 2); mc.translate(-x0, -y0); mc.clipPath(GDR, doAntiAlias=True); mc.resetMatrix(); mc.drawImage(sf.makeImageSnapshot(), 0, 0); _GI.extend([m.makeImageSnapshot().withDefaultMipmaps(), R4(x0, y0, x1, y1)])
    kg = 1 - (clamp((t - t_["country"] + .5) / .5) if t > t_["l7"] else 0)
    if kg > 0: c.drawImageRect(_GI[0], _GI[1], skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), P(Alphaf=kg))
    g = clamp((t - t_["country"] + .5) / .5) if t > t_["l7"] else 0
    if g > 0: fill_flag(c, "de", "de", g)
    k = 1 - g; q = poly(IGB, False); c.drawPath(q, P(Color=C(*PAPER, 255 * k), Style=ST, StrokeWidth=15, StrokeJoin=RJ)); c.drawPath(q, P(Color=C(*RED, 255 * k), Style=ST, StrokeWidth=9, StrokeJoin=RJ, PathEffect=skia.DashPathEffect.Make([24, 10], 0)))
    for s_, la, lo_ in (("WEST", 50.6, 8.4), ("EAST", 53.15, 12.6)): 
        if k > 0: x, y = ll(la, lo_); serif(c, s_, x, y, 26, (96, 58, 36), 230 * k)
    if M1[0] < t < M1[1] + .4: arrow(c, R1, ease((t - M1[0] - .5) / 1.4), RED, 12); arrow(c, R2, ease((t - M1[0] - .7) / 1.9), RED, 12)
def mapitems(t):
    it = []
    if M1[0] < t < M1[1] + .3:
        for i in range(12): u = clamp((t - M1[0] - .5 - i * .22) / 3.4); x, y = pos_on(R2 if i % 2 else R1, u); it.append(Cut(x + (i % 3) * 12 - 12, -y + (i % 4) * 9, 60, 80, lambda c, i=i: (c.scale(.44, .44), civ(i, t, None, 1, .12)(c)), f=pop(t, M1[0] + .1 + i * .07, M1[1])))
        it.append(Cut(PL["DDR"][0] - 40, -PL["DDR"][1] + 110, 330, 260, lambda c: card(c, 0, 0, 290, ["NEW TRAVEL RULE", "STARTS TOMORROW"], "GOVERNMENT", None, 0, -3), f=pop(t, t_["gov"] - .1, M1[1])))
    return it
def over(c, t, cam, j):
    if V2[0] < t < V2[1]:
        if t_["when"] - .15 < t < t_["asfar"] - .1: x, y, _ = cam.pt(v3(110, at(PR, -110), 215)); bubble(c, x, y, W * .32, ["WHEN?"], clamp(upop(t - t_["when"] + .15), 0, 1.1), 1)
        if t > t_["immed"] - .1: x, y, _ = cam.pt(v3(-50, at(PR, 330), 255)); bubble(c, x, y, W * .56, ["IMMEDIATELY,", "WITHOUT DELAY."], clamp(upop(t - t_["immed"] + .1), 0, 1.1), -1)
    if t_["open"] - .1 < t < t_["officer"] + .1: x, y, _ = cam.pt(v3(-200, at(WL, -150), 225)); bubble(c, x, y, W * .5, ["OPEN THE GATE!"], clamp(upop(t - t_["open"] + .1), 0, 1.1), -1, shout=True)
    if t_["tomorrow"] - .15 < t < WI[1]: x, y, _ = cam.pt(v3(-50, at(PR, 330), 255)); bubble(c, x, y, W * .44, ["TOMORROW."], clamp(upop(t - t_["tomorrow"] + .15), 0, 1.1), -1)
P_ = lambda cy, dx, dy, d, yaw, pit, z: pose(BE, dx, cy + dy, d, yaw, pit, z); GE = PL["DDR"]
CAMZ = [(-.01, *P_(WL, 0, 20, 1980, -9, 36, 80)), (t_["opened"], *P_(WL, 0, 10, 1600, 4, 30, 110)), (V0[1], *P_(WL, 0, 10, 1500, 8, 28, 120)), (M1[0] + .45, GE[0] + 60, GE[1] + 110, 1700, -4, 56, 0), (M1[1], GE[0] + 60, GE[1] + 100, 1550, 5, 52, 0),
        (V2[0] + .5, *P_(PR, 0, -130, 1900, -6, 37, 90)), (t_["journ"], *P_(PR, 0, -160, 1600, 6, 30, 130)), (t_["asfar"] + .3, *P_(PR, 0, -210, 1330, -6, 25, 170)), (V2[1], *P_(PR, 0, -210, 1220, -9, 24, 180)),
        (V3[0] + .2, *P_(WL, -30, 60, 1950, 6, 36, 80)), (t_["phones"], *P_(WL, 120, 60, 1400, -8, 28, 120)), (t_["raises"] - .2, *P_(WL, 0, 60, 1650, 5, 32, 110)), (V3[1], *P_(WL, 0, 0, 1900, 8, 36, 100)),
        (V4[0] + .12, *P_(PR, 0, -160, 1750, -5, 32, 130)), (t_["dontknow"], *P_(PR, 40, -190, 1450, 6, 27, 160)), (V4[1], *P_(PR, 90, -170, 1350, 9, 27, 160)), (t_["country"] - .3, GE[0] - 60, GE[1] + 20, 1750, 0, 60, 0), (t_["country"] + .5, GE[0] - 60, GE[1] + 10, 1650, 3, 58, 0),
        (V6[0] + .3, *P_(WL, 0, 20, 1900, -5, 36, 80)), (t_["wood"], *P_(WL, 10, 60, 1450, 6, 29, 110)), (99, *P_(WL, 10, 70, 1300, 9, 28, 110))]
WASHES = [WI]
HUD = [("EUROPE'S MOST GUARDED BORDER", .05, t_["opened"] - .05, .13, 84, WH, RED), ("OPENED BY ONE MAN", t_["opened"] - .05, t_["homework"] - .35, .13, 108, INK, GOLD), ("NO HOMEWORK!", t_["homework"] - .35, t_["l2"] + .1, .13, 122, WH, RED), ("NOVEMBER 1989", t_["l2"] + .15, t_["gov"] - .1, .13, 116, INK, GOLD), ("STARTING TOMORROW", t_["gov"] - .1, t_["live"] - .3, .13, 106, WH, (40, 120, 60)),
       ("LIVE ON TV", t_["live"] - .25, t_["nobody"] - .2, .13, 124, WH, RED), ("NOBODY EXPLAINED THE NOTE", t_["nobody"] - .2, t_["journ"] - .1, .13, 88, INK, GOLD), ("WHEN DOES IT START?", t_["journ"] - .1, t_["asfar"] - .1, .13, 100, INK, GOLD), ("ONE CARELESS ANSWER", t_["asfar"] - .1, t_["l4"], .13, 100, WH, RED),
       ("THOUSANDS RUSH TO THE WALL", t_["l4"] + .1, t_["officer"] - .1, .13, 86, INK, GOLD), ("OFFICER HARALD JÄGER", t_["officer"] - .1, t_["noorder"] - .1, .13, 94, INK, GOLD), ("NO ORDER TO OPEN", t_["noorder"] - .1, t_["raises"] - .2, .13, 108, WH, RED), ("HE RAISES THE BARRIER", t_["raises"] - .2, t_["l5"] - .05, .13, 98, WH, (40, 120, 60)),
       ("GUESSING FEELS SAFER", t_["l6"] + .1, t_["guessed"] - .1, .13, 98, INK, GOLD), ("HE GUESSED", t_["guessed"] - .1, V4[1] + .1, .13, 124, WH, RED), ("11 MONTHS LATER: ONE GERMANY", t_["l7"] + .1, V6[0] - .05, .13, 84, INK, GOLD), ("THE HAMMER PEOPLE", V6[0] + .05, t_["wood"] - .3, .13, 104, INK, GOLD)]
STAMPS = [("WHAT IF?", WI[0], WI[1], .13, 160, WH, -6), ("WALL WOODPECKERS", t_["wood"] - .3, 999, .12, 120, GOLD, 4)]
runzoom(globals())
