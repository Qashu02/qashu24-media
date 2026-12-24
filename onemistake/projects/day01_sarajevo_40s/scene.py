"""One Mistake - One Wrong Turn, 41 s cut (Sarajevo 1914). Paper atlas, a city plan unfolds at Sarajevo, everyone pops up from the map."""
import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omlib import *
t_ = T; t_["latin"] = t_["l4"]; t_["hits_"] = t_["hits"] - 0.33; t_["eleven"] = t_["dead"] = t_["whatif"]; t_["room"] = t_["anger"] + 0.6; t_["police"] = t_["else"] - 0.1; t_["didnt"] = t_["l7"] - 0.35; t_["plate"] = 999; t_["nums"] = t_["end"] - 0.75; t_["arm"] = 998; Sx, Sy = PL["Sarajevo"]; Vx, Vy = PL["Vienna"]; Bx, By = PL["Belgrade"]
cx = lambda u, v: (Sx + u, Sy + v)                       # city plan coordinates: Latin Bridge corner = (0,0), north up, east right
AH_BOX = (BOX["ah"][0], ll(50.6, 0)[1], BOX["ah"][2], ll(43.4, 0)[1])
W0 = t_["whatif"] - 0.05; W1 = t_["anger"] - 0.15
BIG = [("de", "de14"), ("fr", "fr"), ("ru", "ru14", (BOX["ru"][0], ll(64, 0)[1], BOX["ru"][2], ll(47, 0)[1])), ("gb", "gb")]
FLAGS = [("ah", "ah", -1, 999, AH_BOX), ("rs", "rs14", -1, 999)]
for i, b in enumerate(BIG): FLAGS += [(b[0], b[1], t_["starting"] - 0.1 + i * 0.12, t_["l2"], *b[2:]), (b[0], b[1], t_["weeks"] - 0.4 + i * 0.05, 999, *b[2:])]
# ---- the city plan
STREET = [(0, 30), (-14, -120), (-46, -420)]; QE, QW = 470, -470
def city_on(t): return t < t_["starting"] - 0.15 or t_["heir"] + 0.35 < t < t_["month"] - 0.15
def city_e(t): return 1.0 if t < t_["starting"] else clamp((t - t_["heir"] - 0.35) / 0.45)
rng = np.random.default_rng(4); BL = []
for row, (v0, v1) in enumerate(((-590, -470), (-440, -330), (-300, -190), (-160, -36))):
    u = -600
    while u < 600:
        w = rng.uniform(58, 104); a = 0 if row > 0 else 0
        if not any(u < sx + 56 and u + w > sx - 50 for sx in (np.interp(-(v0 + v1) / 2, [-30, 120, 420, 700], [0, -14, -46, -80]),)): BL.append((u, v0, u + w - 12, v1, rng.uniform(-1, 1), rng.uniform(20, 38)))
        u += w
for v0, v1 in ((232, 330), (360, 460), (490, 600)):
    u = -600
    while u < 600:
        w = rng.uniform(60, 110)
        if not any(abs(u + w / 2 - b) < w / 2 + 26 for b in (0, -300, 300)): BL.append((u, v0, u + w - 12, v1, rng.uniform(-1, 1), rng.uniform(20, 38)))
        u += w
def text_on(c, s, x, y, size, rgb=(90, 50, 30), rot=0, a=230):
    f = skia.Font(SERIF, size); c.save(); c.translate(x, y); c.rotate(rot); c.drawString(s, -f.measureText(s) / 2, 0, f, P(Color=C(*rgb, a))); c.restore()
def city(c, t):
    e = city_e(t); k = ease(e); c.save(); c.translate(Sx, Sy); c.scale(0.05 + 0.95 * k, k if e < 1 else 1); r = R4(-600, -620, 600, 620)
    c.drawRect(r.makeOffset(16, 20), P(Color=C(38, 22, 8, 130), MaskFilter=blurp(16))); c.drawRect(r, P(Color=C(226, 206, 164)))
    for x in (-200, 200): c.drawRect(R4(x - 5, -620, x + 5, 620), P(Color=C(120, 90, 50, 34))); c.drawRect(R4(x + 5, -620, x + 12, 620), P(Color=C(255, 250, 230, 60)))
    c.drawRect(R4(-600, -5, 600, 5), P(Color=C(120, 90, 50, 26))); c.save(); c.clipRect(r)
    riv = skia.Path(); riv.moveTo(-620, 116); riv.cubicTo(-300, 86, 100, 116, 620, 96); riv.lineTo(620, 186); riv.cubicTo(100, 206, -300, 176, -620, 206); riv.close(); c.drawPath(riv, P(Color=C(150, 178, 186))); c.drawPath(riv, P(Color=C(96, 122, 132), Style=ST, StrokeWidth=4))
    for i in range(16): q = (t * 26 + i * 83) % 1300 - 640; yv = 128 + (i % 4) * 15; c.drawLine(q, yv, q + 34, yv - 1, P(Color=C(236, 242, 240, 150), Style=ST, StrokeWidth=3, StrokeCap=RC))
    road = lambda pts, w: [c.drawPath(poly(pts, False), P(Color=C(*cc), Style=ST, StrokeWidth=ww, StrokeJoin=RJ)) for cc, ww in (((150, 116, 74), w + 6), ((250, 242, 220), w))]
    road([(0, 60), (0, 250), (10, 620)], 40); road([(-300, 60), (-300, 620)], 30); road([(300, 60), (300, 620)], 30); road([(-620, 344), (620, 344)], 22); road([(-620, -316), (620, -316)], 22); road(STREET + [(-90, -640)], 80); road([(-620, 60), (620, 60)], 72)
    if e < 1:
        for x0, y0, x1, y1, s, h in BL: c.drawRect(R4(x0, y0, x1, y1), P(Color=C(206, 172, 124)))
    text_on(c, "MILJACKA RIVER", 170, 160, 22, (70, 92, 104), -1); text_on(c, "LATIN BRIDGE", 6, 160, 15, rot=-90); text_on(c, "APPEL  QUAY", -190, 68, 21); text_on(c, "FRANZ JOSEPH ST.", -30, -330, 19, rot=-86)
    if t_["fix"] - 0.12 < t < t_["latin"] or W0 < t < W1: dotted(c, NEW, ease((t - (t_["straight"] - 0.6 if t < W0 else W0)) / 1.4), (40, 120, 60), 9, 30)
    if t_["old"] - 0.4 < t < W0: arrow(c, OLD, ease((t - t_["old"] + 0.4) / 0.9), RED, 15)
    if t < t_["starting"]: arrow(c, OLD, ease((t - 0.5) / 0.8), RED, 15)
    c.restore(); c.restore()
NEW = poly([(330, 60), (-440, 60)], False); OLD = skia.Path(); OLD.moveTo(150, 60); OLD.lineTo(40, 60); OLD.quadTo(0, 60, -4, 10); OLD.lineTo(-20, -165)
def plane_items(c, t):
    if city_on(t): city(c, t)
    if t_["declared"] - 0.3 < t < t_["weeks"] - 0.1: arrow(c, INV, ease((t - t_["declared"]) / 1.2), RED, 13)
INV = route_path([ll(45.85, 16.6), ll(44.5, 21.4)], 0.22)
# ---- car positions (city coordinates)
STOPU, STOPV = -14, -78
def car_state(t):
    """(u, v, facing, moving, rot)"""
    if t < t_["starting"]:                                       # hook: the wrong turn, then the stop
        u = (t - 0.05) / (t_["stopped"] + 0.05)
        return turn(u) if u < 1 else (STOPU, STOPV, -1, False, 0)
    if t < t_["fix"] - 0.12: q = ease((t - t_["rode"] + 0.2) / (t_["l3"] + 1.0 - t_["rode"])) * 0.35 + 0.65 * clamp((t - t_["rode"] + 0.2) / (t_["exploded"] + 0.5 - t_["rode"])); return lerp(-480, 70, q), 60, 1, True, 0
    if t < t_["l4"] - 0.1: return 338, 60, -1, False, 0
    if t < W0: u = (t - t_["l4"] + 0.1) / (t_["brakes"] - t_["l4"] + 0.25); return turn(u) if u < 1 else (STOPU, STOPV, -1, False, 5 * math.exp(-(t - t_["brakes"]) * 5) * math.sin((t - t_["brakes"]) * 26) if t < t_["brakes"] + 2 else 0)
    if t < W1: q = ease((t - W0) / (W1 - W0)); return lerp(250, -320, q), 60, -1, True, 0
    return None
def turn(u):
    u = clamp(u); u = 1 - (1 - u) ** 1.35
    if u < 0.62: return lerp(330, 34, u / 0.62), 60, -1, True, 0
    q = (u - 0.62) / 0.38; return 34 * (1 - ease(q * 1.6)) + STOPU * ease(q * 1.6), lerp(60, STOPV, q), -1, True, 6 * math.sin(q * math.pi)
SIX = [(-330, 24), (-250, 100), (-160, 22), (-70, 102), (40, 22), (130, 102)]; DARK = [(60, 56, 60), (74, 58, 48), (52, 62, 70)]
# ---- faces
FACES = {"ah": ("AHface", -1, t_["museum"] - 0.05, [(-1, "smug", (0.3, 0.3)), (t_["world"] - 0.3, "angry", (0.5, 0.4)), (t_["l2"], "happy", (0.1, 0.4)), (t_["month"], "sad", (0.3, 0.4)), (t_["declared"] - 0.2, "angry", (0.5, 0.5))]),
         "rs": ("RSface", -1, t_["museum"] - 0.05, [(-1, "shocked", (-0.4, -0.3)), (t_["l2"], "neutral", (-0.4, -0.2)), (t_["month"], "scared", (-0.4, -0.4))])}
for k, a, l in (("de", "DEface", (0.4, 0.2)), ("fr", "FRface", (0.6, 0)), ("gb", "GBface", (0.6, 0.3)), ("ru", "RUface", (-0.6, 0.2))): FACES[k + "1"] = (a, t_["starting"] + 0.1, t_["l2"], [(-1, "shocked", l)]); FACES[k] = (a, t_["weeks"] - 0.05, t_["museum"] - 0.05, [(-1, "angry", l)])
faces_on = lambda t: not city_on(t)
# ---- pop-ups
def props(t, pj):
    NOW[0] = t; it = []; sz = lambda sc, k, lo, hi: min(hi * Z, max(lo * Z, k * sc * Z))
    def add(x, y, fn, dy=0): sx, sy, sc = pj(x, y); it.append((sy + dy, lambda c: fn(c, sx, sy, sc)))
    if city_on(t) and city_e(t) >= 0.98:
        up = lambda t0: clamp(upop(t - t0), 0, 1.15)
        g = clamp((t - t_["heir"] - 0.75) / 0.9) if t > t_["l2"] else 1.0
        TINT = [((214, 178, 128), (184, 146, 98)), ((204, 150, 112), (176, 120, 86)), ((222, 200, 158), (192, 166, 122)), ((190, 170, 140), (160, 138, 108))]
        for i, (x0, y0, x1, y1, s, h) in enumerate(BL):
            hh = h * clamp(upop(g * 1.6 - (i % 9) * 0.07), 0, 1.12)
            if hh > 0.5: p = pj(*cx((x0 + x1) / 2, y1)); it.append((p[1] - 1, lambda c, a=(x0, y0, x1, y1), hh=hh, q=TINT[i * 7 % 4]: block3d(c, pj, *cx(a[0], a[1]), *cx(a[2], a[3]), hh, *q)))
        cs = car_state(t)
        if cs: 
            u, v, fc, mv, rot = cs; p0 = 1.0 if t < t_["starting"] else up(t_["heir"] + 0.75)
            add(*cx(u, v), lambda c, x, y, sc: car(c, x, y, sz(sc, 62, 70, 190), fc, p0, t, mv, rot=rot, tag="A III 118"), 6)
            if t_["rode"] - 0.3 < t < t_["fix"] - 0.12: 
                hop = max(0, t - t_["exploded"]); add(*cx(u - 175 - 20 * ease(hop * 2), v), lambda c, x, y, sc: car(c, x, y - sz(sc, 30, 30, 90) * max(0, math.sin(min(math.pi, hop * 7))), sz(sc, 56, 64, 170), 1, 1.0, t, hop <= 0, (96, 70, 50), True, -10 * ease(hop * 5) if hop > 0 else 0), 6)
        if t_["six"] - 0.5 < t < t_["fix"] - 0.12:
            for i, (u, v) in enumerate(SIX):
                thrower = i == 3; aim = -60 if thrower and t_["bomb"] - 0.6 < t < t_["bomb"] + 0.3 else (20 if thrower and t < t_["exploded"] and t > t_["bomb"] else None)
                add(*cx(u, v), lambda c, x, y, sc, i=i, aim=aim: person(c, x, y, sz(sc, 34, 44, 104), DARK[i % 3], up(t_["six"] - 0.4 + i * 0.13), 1 if i % 2 else -1, "bowler" if i % 2 else "cap", aim, t, i))
        if t_["bomb"] - 0.15 < t < t_["fix"] - 0.12:                            # the bomb: thrown, bounces off the folded roof, rolls under the next car
            a, b_, e_ = t_["bomb"] - 0.1, t_["bounced"] + 0.15, t_["exploded"]; q1 = clamp((t - a) / (b_ - a)); q2 = clamp((t - b_) / max(0.3, e_ - b_)); u, v, *_ = car_state(t)
            if t < e_:
                bu, bv, bh = (lerp(-70, u - 55, q1), lerp(100, v, q1), 60 + 70 * math.sin(q1 * math.pi)) if q1 < 1 else (lerp(u - 55, u - 175, q2), v + 6, (60 * (1 - q2) + 55 * abs(math.sin(q2 * math.pi * 1.5))))
                add(*cx(bu, bv), lambda c, x, y, sc: bomb(c, x, y, sz(sc, 9, 13, 30), bh * sc * Z, t), 40)
            else: add(*cx(u - 175, v), lambda c, x, y, sc: blast(c, x, y - sz(sc, 20, 20, 60), sz(sc, 95, 130, 290), t - e_), 60)
        if t_["fix"] - 0.12 < t < t_["latin"] or W0 < t < W1:
            add(*cx(-430, 14), lambda c, x, y, sc: hospital(c, x, y, sz(sc, 70, 80, 200), up(t_["straight"] - 0.3) if t < W0 else 1.0))
            if t < W0: add(*cx(480, 6), lambda c, x, y, sc: cityhall(c, x, y, sz(sc, 70, 80, 200), up(t_["fix"])))
        if t_["nobody"] - 0.5 < t < t_["latin"]: add(*cx(166, 122), lambda c, x, y, sc: card(c, x, y, W * 0.38, ["GO STRAIGHT.", "DON'T TURN."], "TO: THE DRIVERS", "NEVER DELIVERED", t - t_["nobody"] - 0.35, -4, up(t_["nobody"] - 0.4), (60, 90, 60)), 30)
        if t_["shouts"] - 0.1 < t < t_["brakes"] - 0.05: add(*cx(STOPU + 14, STOPV), lambda c, x, y, sc: bubble(c, x, y - sz(sc, 62, 70, 190) * 1.25, W * 0.56, ["THIS IS THE", "WRONG WAY!"], up(t_["shouts"]), 1, shout=True), 200)
        if t_["l5"] - 0.2 < t < W0: add(*cx(-92, -20), lambda c, x, y, sc: person(c, x, y, sz(sc, 40, 60, 140), (60, 56, 60), up(t_["l5"] - 0.1), 1, "hair", 0 if t > t_["pistol"] - 0.2 else None, t, 0, extra=pistol if t > t_["pistol"] - 0.2 else None), 8)
        if W0 < t < t_["told"] + 0.45: add(*cx(110, 118), lambda c, x, y, sc: (person(c, x, y, sz(sc, 40, 56, 120), (60, 70, 90), 1.0, -1, "cap", -20, t), bubble(c, x - 20 * Z, y - sz(sc, 40, 56, 120) * 2.2, W * 0.34, ["GO STRAIGHT!"], up(W0 + 0.15), -1)), 10)
        if W1 < t < t_["month"] - 0.15:                                             # the room: everyone thinks someone else said it
            for i, u in enumerate((-150, -50, 50, 150)):
                hats, cols = ("plume", "bowler", "plume", "cap"), ((90, 120, 160), (74, 62, 52), (140, 60, 56), (54, 66, 96)); point = 0 if t > t_["everyone"] - 0.3 + i * 0.25 else None; last = i == 3
                add(*cx(u, 60), lambda c, x, y, sc, i=i, point=point, last=last: person(c, x, y, sz(sc, 46, 60, 140), cols[i], up(W1 + 0.1 + i * 0.12), 1 if not last else -1, hats[i], -30 if last and t > t_["didnt"] - 0.3 else point, t, i))
            if t > t_["police"] - 0.2: add(*cx(150, 60), lambda c, x, y, sc: card(c, x - W * 0.12, y - sz(sc, 46, 60, 140) * 2.5, W * 0.4, ["GO STRAIGHT TO", "THE HOSPITAL"], "NEW ROUTE", "NEVER SENT", t - t_["didnt"] + 0.1, -4, up(t_["police"] - 0.1), (60, 59, 110)), 90)
    if t_["weeks"] - 0.1 < t < t_["museum"] - 0.02:                                # one soldier folds up in every country that joins
        for i, (k, la, lo_) in enumerate((("de", 51.0, 13.6), ("fr", 46.0, 5.6), ("ru", 51.0, 25.4), ("gb", 56.6, -4.2), ("ah", 46.8, 21.4), ("rs", 44.75, 21.6))):
            u_ = {"fr": ((60, 80, 140), (170, 50, 44), (40, 36, 34)), "ru": ((150, 144, 96), (112, 104, 66), (60, 44, 34)), "gb": ((140, 120, 80), (104, 88, 56), (70, 52, 36))}.get(k) or UNI[k]
            add(*ll(la, lo_), lambda c, x, y, sc, i=i, k=k, u_=u_: soldier(c, x, y, W * 0.05, u_, -1 if k in ("ru", "rs") else 1, clamp(upop(t - t_["weeks"] - 0.0 - i * 0.07), 0, 1.15), t * 8 + i, "cap" if k != "gb" else "flat"))
    if t_["month"] - 0.1 < t < t_["weeks"] - 0.1:
        for i in range(6):
            u = ease((t - t_["declared"] - i * 0.05) / 2.2); x, y = ll(45.25 - (i % 2) * 0.75 - 0.3 * u, 16.1 + (i // 2) * 0.85 + 1.4 * u)
            add(x, y, lambda c, x, y, sc, i=i: soldier(c, x, y, sz(sc, 40, 26, 104), UNI["ah"], 1, clamp(upop(t - t_["month"] - 0.5 - i * 0.05), 0, 1.15), (t * 9 + i) if 0 < u < 1 else 0, "cap"))
        for i in range(4): x, y = ll(44.35 - (i % 2) * 0.3, 20.0 + i * 0.62); add(x, y, lambda c, x, y, sc, i=i: soldier(c, x, y, sz(sc, 38, 24, 100), UNI["rs"], -1, clamp(upop(t - t_["declared"] - 0.3 - i * 0.06), 0, 1.15), 0, "cap"))
    if t > t_["museum"] - 0.02: add(Vx, Vy, lambda c, x, y, sc: museum(c, x, y, sz(sc, 84, 120, 350), clamp(upop(t - t_["museum"]), 0, 1.1), t), 10)
    return it
def pistol(c, s): cut(c, [(rect(s * 0.74, -s * 1.36, s * 1.08, -s * 1.27, s * 0.02), (40, 40, 44)), (rect(s * 0.74, -s * 1.32, s * 0.82, -s * 1.14, s * 0.02), (60, 44, 34))], s * 0.08, False); flash(c, s)
def flash(c, s):
    for k in (0.0, 0.35):
        e = NOW[0] - t_["shots"] + 0.05 - k
        if 0 <= e < 0.16: c.drawPath(star(s * 1.3, -s * 1.31, s * 0.42 * (1 - e * 3), 8, 0.45), P(Color=C(255, 200, 60))); c.drawPath(star(s * 1.3, -s * 1.31, s * 0.22 * (1 - e * 3), 8, 0.45), P(Color=C(255, 250, 220)))
NOW = [0]
def bomb(c, x, y, r, h, t):
    c.drawOval(RW(x - r + h * 0.25, y - r * 0.4 - h * 0.1, r * 2, r * 0.8), P(Color=C(38, 22, 8, 110), MaskFilter=blurp(r * 0.2))); y -= h; c.drawCircle(x, y, r * 1.2, P(Color=C(*PAPER))); c.drawCircle(x, y, r, P(Color=C(34, 32, 34))); c.drawCircle(x - r * .3, y - r * .3, r * .22, P(Color=C(150, 150, 150)))
    c.drawLine(x + r * .5, y - r * .8, x + r * 1.0, y - r * 1.4, P(Color=C(90, 66, 40), Style=ST, StrokeWidth=r * .2)); c.drawPath(star(x + r * 1.05, y - r * 1.5, r * (.6 + .2 * math.sin(t * 50)), 6), P(Color=C(255, 190, 40)))
def hospital(c, x, y, s, p):
    if p <= .01: return
    c.save(); c.translate(x, y); tab(c, s * .8, s * .12); c.scale(1, p); cut(c, [(rect(-s * .75, -s * .8, s * .75, 0), (236, 228, 210)), (poly([(-s * .85, -s * .8), (0, -s * 1.2), (s * .85, -s * .8)]), (170, 84, 66))], s * .09)
    for u in (-.5, .5):
        for v in (-.62, -.3): c.drawRect(RW(u * s - s * .1, v * s, s * .2, s * .18), P(Color=C(120, 150, 170)))
    c.drawRect(RW(-s * .08, -s * .74, s * .16, s * .44), P(Color=C(*RED))); c.drawRect(RW(-s * .22, -s * .6, s * .44, s * .16), P(Color=C(*RED))); c.restore()
    f = skia.Font(CONDF, s * .3); w = f.measureText("HOSPITAL"); c.drawRect(RW(x - w / 2 - s * .08, y + s * .06, w + s * .16, s * .34), P(Color=C(*PAPER))); c.drawString("HOSPITAL", x - w / 2, y + s * .33, f, P(Color=C(*INK)))
def cityhall(c, x, y, s, p):
    if p <= .01: return
    c.save(); c.translate(x, y); tab(c, s * .8, s * .12); c.scale(1, p); cut(c, [(rect(-s * .75, -s * .85, s * .75, 0), (214, 160, 96)), (rect(-s * .8, -s * .98, s * .8, -s * .84), (170, 96, 60))], s * .09)
    for u in (-.5, -.17, .17, .5): c.drawPath(rect(u * s - s * .1, -s * .68, u * s + s * .1, -s * .12, s * .1), P(Color=C(110, 66, 46)))
    c.restore(); f = skia.Font(CONDF, s * .3); w = f.measureText("CITY HALL"); c.drawRect(RW(x - w / 2 - s * .08, y + s * .06, w + s * .16, s * .34), P(Color=C(*PAPER))); c.drawString("CITY HALL", x - w / 2, y + s * .33, f, P(Color=C(*INK)))
def museum(c, x, y, s, p, t):
    """glass case with the car; the plate is shown large underneath"""
    if p <= .01: return
    c.save(); c.translate(x, y); tab(c, s * 1.3, s * .14); c.scale(1, p); cut(c, [(rect(-s * 1.32, -s * .3, s * 1.32, 0), (120, 84, 56))], s * .07); car(c, 0, -s * .3, s, -1, 1.0, 0, False, riders=False)
    g = R4(-s * 1.25, -s * 1.85, s * 1.25, -s * .3); c.drawRect(g, P(Color=C(200, 226, 236, 60))); c.drawRect(g, P(Color=C(*PAPER), Style=ST, StrokeWidth=s * .05)); c.drawLine(-s * 1.0, -s * 1.0, -s * .6, -s * 1.7, P(Color=C(255, 255, 255, 130), Style=ST, StrokeWidth=s * .07)); c.drawLine(-s * .8, -s * 1.0, -s * .5, -s * 1.52, P(Color=C(255, 255, 255, 100), Style=ST, StrokeWidth=s * .04)); f = skia.Font(CONDF, s * .2); w = f.measureText("VIENNA MUSEUM"); c.drawString("VIENNA MUSEUM", -w / 2, -s * .08, f, P(Color=C(244, 226, 180))); c.restore()
def hud(c, t):
    if t_["six"] - 0.4 < t < t_["l3"] - 0.3: n = min(6, 1 + int((t - t_["six"] + 0.4) / 0.13)); board(c, [("ASSASSINS WAITING", n, True, 1)], 0.14, 104)
    if t_["shots"] - 0.12 < t < W0: board(c, [("SHOTS FIRED", min(2, 1 + int(max(0, t - t_["shots"] + 0.05) / 0.35)), True, (t - t_["shots"] + 0.05) % 0.35 if t < t_["shots"] + 0.7 else 1), ("HITS", 2 if t > t_["hits_"] - 0.05 else 0, t > t_["hits_"] - 0.05, t - t_["hits_"] + 0.05)], 0.12, 120, (230, 60, 50))
    for k in (0.0, 0.35):
        e = t - t_["shots"] + 0.05 - k
        if 0 <= e < 0.12: c.drawRect(RW(0, 0, W, H), P(Color=C(255, 246, 220, 80 * (1 - e / 0.12))))
    if False: clockface(c, W / 2, H * 0.17, W * 0.13, 11, 30 * ease((t - t_["eleven"] + 0.2) / 0.5), clamp(upop(t - t_["eleven"] + 0.2), 0, 1.1))
    if t_["month"] - 0.1 < t < t_["weeks"] - 0.25: e = t - t_["month"] - 0.35; calendar(c, W * 0.76, H * 0.235, W * 0.25, "JUNE 1914" if e < 0.1 else "JULY 1914", "28", clamp(upop(t - t_["month"] + 0.1), 0, 1.1), -4, e if e > 0 else 9)
    if t > t_["plate"] - 0.3:
        p = clamp(upop(t - t_["plate"] + 0.3), 0, 1.1); fl = t - t_["nums"] + 0.1; s = "A III 118" if fl < 0.12 else "11 - 11 - 18"; q = abs(math.cos(clamp(fl / 0.24) * math.pi)) if fl > 0 else 1; w = W * 0.62; h = W * 0.19
        c.save(); c.translate(W / 2, H * 0.29); c.scale(p, p * max(0.05, q)); r = RW(-w / 2, -h / 2, w, h); c.drawRoundRect(r.makeOffset(8 * Z, 12 * Z), 18 * Z, 18 * Z, P(Color=C(0, 0, 0, 100))); c.drawRoundRect(r, 18 * Z, 18 * Z, P(Color=C(248, 246, 238))); c.drawRoundRect(r, 18 * Z, 18 * Z, P(Color=C(20, 20, 24), Style=ST, StrokeWidth=9 * Z)); f = fit(s, h * 0.85, w * 0.86); c.drawString(s, -f.measureText(s) / 2, h * 0.3, f, P(Color=C(20, 20, 24) if fl < 0.12 else C(*RED))); c.restore()
KEYS = [(0.0, *cx(60, -10), 2.1, -7, 0.26), (t_["wrong"] - 0.25, *cx(-10, -70), 2.9, 5, 0.28), (t_["starting"] + 0.3, *ll(48.5, 14), 0.5, -4, 0.2),
        (t_["l2"] + 0.35, *ll(45.5, 17.9), 1.2, 5, 0.26), (t_["heir"] - 0.1, *ll(45.2, 18.4), 1.7, -5, 0.28), (t_["rode"] - 0.1, *cx(-250, 10), 2.0, 6, 0.28), (t_["six"] - 0.05, *cx(-105, 34), 2.05, -6, 0.3),
        (t_["l3"] + 0.15, *cx(-50, 20), 2.6, 5, 0.28), (t_["exploded"] - 0.05, *cx(-70, 0), 2.75, 6, 0.3), (t_["fix"] + 0.15, *cx(300, -10), 2.0, -5, 0.28), (t_["straight"] - 0.1, *cx(-20, 0), 1.02, 3, 0.22), (t_["nobody"], *cx(330, 20), 2.2, -6, 0.28),
        (t_["l4"] + 0.15, *cx(130, 0), 2.1, 5, 0.28), (t_["old"] - 0.1, *cx(0, -40), 2.6, -6, 0.3), (t_["shouts"] + 0.1, *cx(-6, -130), 2.8, 5, 0.26), (t_["brakes"], *cx(-14, -88), 3.3, -5, 0.28),
        (t_["feet"] + 0.1, *cx(-52, -90), 3.0, 5, 0.28), (t_["pistol"], *cx(-62, -96), 3.7, -4, 0.26), (W0 + 0.15, *cx(60, 10), 1.75, 5, 0.26), (t_["told"] + 0.85, *cx(-225, 10), 1.75, -4, 0.26),
        (W1 + 0.3, *cx(-10, 0), 1.95, 5, 0.26), (t_["everyone"], *cx(-40, 0), 2.35, -5, 0.28), (t_["else"] + 0.1, *cx(90, -20), 2.6, 5, 0.27),
        (t_["l7"] + 0.35, *ll(45.3, 18.9), 1.4, 5, 0.28), (t_["declared"] + 0.1, *ll(44.9, 19.6), 1.85, -5, 0.3), (t_["weeks"] + 0.05, *ll(49.0, 13.2), 0.5, 4, 0.2), (t_["museum"] + 0.35, Vx, Vy - 30, 2.3, -4, 0.26), (t_["nums"] - 0.2, Vx, Vy - 40, 3.0, 3, 0.26), (99, Vx, Vy - 40, 3.1, 3, 0.26)]
SHAKES = [(t_["stopped"] + 0.05, 0.008), (t_["exploded"], 0.018), (t_["brakes"] + 0.15, 0.012), (t_["declared"], 0.01)]
WASH = (W0, W1)
HUD = [("1 WRONG TURN", 0.0, t_["starting"] - 0.1, 0.14, 120, INK, GOLD), ("= A WORLD WAR", t_["starting"] - 0.1, t_["l2"], 0.14, 120, WH, RED), ("28 JUNE 1914", t_["l2"] + 0.1, t_["heir"] - 0.1, 0.14, 116, INK, GOLD), ("ARCHDUKE FRANZ FERDINAND", t_["heir"] - 0.1, t_["six"] - 0.45, 0.14, 84, WH, RED),
       ("A BOMB!", t_["l3"] - 0.3, t_["bounced"] + 0.1, 0.14, 130, WH, RED), ("IT BOUNCES OFF!", t_["bounced"] + 0.1, t_["exploded"] - 0.02, 0.14, 110, INK, GOLD), ("BOOM!", t_["exploded"] - 0.02, t_["fix"] - 0.1, 0.14, 140, WH, RED), ("NEW PLAN: GO STRAIGHT", t_["fix"] - 0.1, t_["nobody"] - 0.25, 0.14, 96, WH, (40, 120, 60)), ("NOBODY TOLD THE DRIVERS", t_["nobody"] - 0.25, t_["l4"] - 0.05, 0.14, 90, WH, RED),
       ("THE OLD ROUTE", t_["turns"] - 0.1, t_["shouts"] - 0.1, 0.14, 116, WH, RED), ("THE CAR STOPS", t_["brakes"] - 0.05, t_["l5"], 0.14, 120, WH, RED), ("A FEW FEET AWAY", t_["l5"], t_["shots"] - 0.15, 0.14, 108, INK, GOLD),
       ("WHO TOLD THE DRIVERS?", W1 + 0.05, t_["everyone"] - 0.1, 0.14, 92, INK, GOLD), ("\"SOMEONE ELSE DID IT\"", t_["everyone"] - 0.1, t_["l7"] - 0.05, 0.14, 92, WH, RED),
       ("EUROPE PILES IN", t_["weeks"] - 0.3, t_["museum"] - 0.05, 0.14, 112, WH, RED), ("THE CAR TODAY", t_["museum"] - 0.05, t_["nums"], 0.14, 108, INK, GOLD)]
STAMPS = [("WHAT IF?", W0, W1, 0.15, 160, WH, -6), ("ONE MISTAKE", t_["nums"], 999, 0.14, 130, GOLD, 4)]
run(globals())
