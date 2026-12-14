"""Caricature characters in the user's reference style (long heads, heavy lids, big noses,
thick ink, flat colour + one shadow). 3/4 view facing RIGHT (+x). Feet at y=0, head top ~-1080.
Head and body are separate layers so the head can bob/tilt; mouths per frame for lip-sync."""
import sys, math, os, subprocess, hashlib
sys.path.insert(0, "/home/claude/work/celkit")
from kit.ink import *
from PIL import Image

OUT = "/home/claude/work/cache_toon"; os.makedirs(OUT, exist_ok=True)
WHITE = "#fbf6ea"; TEETH = "#fff8e6"; MOUTH = "#3a0d0a"; TONGUE = "#c8504a"

def P(pts, sx=1, sy=1, dx=0, dy=0):
    return [(x*sx+dx, y*sy+dy) for x, y in pts]

def lin_grad(id_, stops, x1=0, y1=0, x2=0, y2=1):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<defs><linearGradient id="{id_}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient></defs>'

# ---------------------------------------------------------------- HEAD
import random as _rnd
def stipple(seedk, pts_box, n, col, rmin=1.2, rmax=2.6, op=0.35):
    rr = _rnd.Random(seedk); x0, y0, x1, y1 = pts_box; o = ""
    for _ in range(n):
        o += f'<circle cx="{rr.uniform(x0,x1):.1f}" cy="{rr.uniform(y0,y1):.1f}" r="{rr.uniform(rmin,rmax):.1f}" fill="{col}" opacity="{op}"/>'
    return o

def head_svg(c, expr="smug", mouth="closed", gaze=(1, 0)):
    """expr: smug|sleepy|shock|anger|worry|happy|sad|closed. mouth: closed|smirk|grin|talk|wide|o|frown"""
    seed(c["name"] + "head" + expr + mouth)
    SK, SS = c["skin"]; w = c.get("hw", 1.0); h = c.get("hh", 1.0)
    cid = (c["name"] + expr + mouth + str(gaze)).replace(" ", "").replace("(", "").replace(")", "").replace(",", "_").replace(".", "")
    o = ""
    base = [(0, -196), (62, -186), (94, -128), (102, -60), (100, 0), (96, 54), (84, 112), (56, 152), (14, 166),
            (-34, 156), (-76, 112), (-102, 30), (-106, -60), (-92, -140), (-52, -186)]
    if c.get("chin"): base[7] = (70, 160); base[8] = (24, 172)
    if c.get("round"): base = [(x*1.12, y*0.92) for x, y in base]
    sk = P(base, w, h)
    if c.get("hair_back"): o += c["hair_back"](w, h)
    ear = P(ellipse_pts(-56, 4, 17, 30, 10), w, h)
    o += shape(ear, SK, 3.4, INK, 0.5, 1) + stroke(P([(-60, -12), (-52, 4), (-60, 20)], w, h), 2.2, FINE) + fill(P(ellipse_pts(-56, 6, 7, 14, 8), w, h), SS, 0.3, opacity=0.8)
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in sk)
    o += f'<defs><clipPath id="k{cid}"><polygon points="{pts}"/></clipPath></defs>'
    o += fill(sk, SK, 0.6)
    g = ""
    # back-side shadow plane + under-jaw shade
    g += poly_fill(P([(-120, -200), (-50, -200), (-70, -80), (-58, 40), (-20, 150), (-120, 180)], w, h), SS, 0.85)
    g += poly_fill(P([(-60, 120), (80, 110), (80, 200), (-60, 200)], w, h), SS, 0.35)
    # stubble / beard shadow
    if c.get("stubble"):
        g += poly_fill(P([(-40, 40), (-10, 70), (40, 74), (110, 66), (110, 200), (-80, 200), (-80, 60)], w, h), c["stubble"], 0.32)
        g += stipple(cid+"st", (-60*w, 60*h, 100*w, 170*h), 140, c["stubble"], 1.2, 2.4, 0.5)
    # paper-texture speckle on skin
    g += stipple(cid, (-110*w, -200*h, 110*w, 170*h), 170, SS, 1.0, 2.6, 0.22)
    if c.get("freckles"):
        g += stipple(cid+"f", (20*w, -6*h, 80*w, 34*h), 14, "#a0503a", 1.6, 3.2, 0.6)
    if c.get("blush"): g += poly_fill(ellipse_pts(58*w, 30*h, 30*w, 18*h, 10), c["blush"], 0.45)
    o += f'<g clip-path="url(#k{cid})">{g}</g>'
    o += outline(sk, 5.0, INK, 3)
    if c.get("wrinkles", 1):
        for yy, x0_, x1_ in ((-128, 0, 60), (-112, -10, 54), (-96, 6, 48)):
            o += stroke(P([(x0_, yy+2), ((x0_+x1_)/2, yy-3), (x1_, yy+1)], w, h), 2.0, FINE, opacity=0.55)
    # ---- eyes: almond, big lavender lids, lash line, bags
    lid = {"smug": 0.52, "sleepy": 0.62, "shock": 0.0, "anger": 0.42, "worry": 0.2, "happy": 0.48, "sad": 0.44, "closed": 1.0}[expr]
    for k, (ex, ey, rx0, ry0) in enumerate([(-4, -40, 30, 21), (56, -38, 25, 19)]):
        rx, ry = rx0*w, ry0*h*(1.3 if expr == "shock" else 1.0)
        cx, cy = ex*w, ey*h
        alm = [(cx-rx, cy+2), (cx-rx*0.6, cy-ry*0.95), (cx+rx*0.3, cy-ry*1.05), (cx+rx, cy-2), (cx+rx*0.5, cy+ry*0.9), (cx-rx*0.4, cy+ry*0.95)]
        if expr == "closed":
            o += stroke([(cx-rx, cy-2), (cx, cy+ry*0.6), (cx+rx, cy-4)], 5, INK, taper=(0.2, 0.2))
            o += stroke([(cx-rx*0.9, cy-ry*0.7), (cx, cy-ry*1.2), (cx+rx*0.9, cy-ry*0.8)], 2.2, FINE, opacity=0.7)
        else:
            o += fill(alm, "#f4efe0", 0.3)
            gx, gy = gaze; pr = 6.5 if expr != "shock" else 5.5
            px, py = cx + gx*rx*0.38, cy + gy*ry*0.3 + (ry*0.22 if lid > 0.35 else 0)
            o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr*1.5:.1f}" fill="#4a3020"/><circle cx="{px:.1f}" cy="{py:.1f}" r="{pr*0.9:.1f}" fill="{INK}"/><circle cx="{px-2:.1f}" cy="{py-3:.1f}" r="2" fill="#fff"/>'
            if lid > 0:
                ly = cy - ry + 2*ry*lid
                lidp = [(cx-rx*1.12, cy+2), (cx-rx*0.8, cy-ry*1.35), (cx+rx*0.3, cy-ry*1.45), (cx+rx*1.1, cy-4), (cx+rx*0.9, ly), (cx, ly+ry*0.1), (cx-rx*0.95, ly+2)]
                o += fill(lidp, c.get("lid", "#b8a0c0"), 0.3)
                o += fill([(cx-rx*1.0, ly+2), (cx, ly+ry*0.1), (cx+rx*0.9, ly), (cx+rx*0.9, ly-ry*0.3), (cx-rx*1.0, ly-ry*0.25)], "#8a6a98", 0.2, opacity=0.6)
                o += stroke([(cx-rx*1.1, ly+3), (cx-rx*0.2, ly+ry*0.12), (cx+rx*0.7, ly), (cx+rx*1.12, ly-6)], 6.0, INK, taper=(0.15, 0.05))
                o += stroke([(cx-rx*0.9, cy-ry*1.2), (cx+rx*0.2, cy-ry*1.42), (cx+rx*1.0, cy-ry*0.7)], 2.4, INK, opacity=0.85)
            else:
                o += stroke([(cx-rx, cy), (cx-rx*0.4, cy-ry*1.0), (cx+rx*0.4, cy-ry*1.05), (cx+rx, cy-2)], 4.4, INK)
            o += outline(alm, 2.6, INK, 1)
        o += stroke([(cx-rx*0.8, cy+ry*1.15), (cx, cy+ry*1.45), (cx+rx*0.8, cy+ry*1.2)], 2.6, FINE, opacity=0.8)
        o += stroke([(cx-rx*0.5, cy+ry*1.7), (cx+rx*0.4, cy+ry*1.8)], 1.8, FINE, opacity=0.55)
        bc = c.get("brow", INK); bw = 11*c.get("brow_w", 1.0)
        if expr == "anger": bp = [(cx-rx*1.1, cy-ry*2.4), (cx+rx*0.2, cy-ry*1.9), (cx+rx*1.0, cy-ry*1.5)]
        elif expr in ("shock", "worry", "sad"): bp = [(cx-rx*1.1, cy-ry*1.9), (cx, cy-ry*2.6), (cx+rx*1.0, cy-ry*2.3)]
        elif expr == "smug": bp = [(cx-rx*1.1, cy-ry*1.8), (cx, cy-ry*(2.5 if k else 2.0)), (cx+rx*1.1, cy-ry*2.0)]
        else: bp = [(cx-rx*1.1, cy-ry*1.8), (cx, cy-ry*2.2), (cx+rx*1.1, cy-ry*1.9)]
        if c.get("bushy"):
            o += shape([(bp[0][0], bp[0][1]+6), (bp[1][0], bp[1][1]-10), (bp[2][0]+8, bp[2][1]-4), (bp[2][0], bp[2][1]+8), (bp[1][0], bp[1][1]+8)], bc, 2.6, INK, 0.8, 2)
        else:
            o += stroke(bp, bw, bc, taper=(0.35, 0.55))
    # ---- nose: long, drawn from the brow
    nt = c.get("nose", "long")
    tip = {"long": (150, 34), "hook": (140, 28), "bulb": (132, 40), "button": (118, 36)}[nt]
    nose = [(78, -62), (96, -40), (tip[0]-18, tip[1]-34), (tip[0], tip[1]-6), (tip[0]-2, tip[1]+14), (tip[0]-24, tip[1]+22), (100, 58), (86, 52)]
    if nt == "hook": nose[2] = (tip[0]-6, tip[1]-44)
    if nt == "bulb": nose[3] = (tip[0]+8, tip[1]-4); nose[4] = (tip[0]+4, tip[1]+18)
    o += fill(P(nose, w, h), SK, 0.4)
    o += fill(P([(tip[0]-20, tip[1]+4), (tip[0]-2, tip[1]+12), (tip[0]-24, tip[1]+22), (100, 58), (92, 46)], w, h), SS, 0.3, opacity=0.6)
    o += stroke(P(nose[1:6], w, h), 4.6, INK, taper=(0.4, 0.15))
    o += stroke(P([(tip[0]-30, tip[1]+10), (tip[0]-38, tip[1]+2), (tip[0]-30, tip[1]-6)], w, h), 3.2, INK)
    # smile line
    o += stroke(P([(96, 60), (82, 84), (80, 104)], w, h), 2.6, FINE, opacity=0.7)
    # ---- mouth
    mx, my = 64*w, 104*h
    if mouth == "closed":
        o += stroke([(mx-34*w, my), (mx, my+5), (mx+26*w, my-3)], 4.4, INK)
    elif mouth == "smirk":
        o += stroke([(mx-36*w, my+6), (mx-4, my+6), (mx+28*w, my-12)], 4.4, INK) + stroke([(mx+26*w, my-16), (mx+30*w, my-6)], 2.6, INK)
    elif mouth == "frown":
        o += stroke([(mx-34*w, my+8), (mx, my-2), (mx+26*w, my+10)], 4.4, INK)
    elif mouth == "o":
        o += shape(ellipse_pts(mx, my+6, 10*w, 14*h, 10), MOUTH, 3.6, INK, 0.2, 1)
    else:
        op = {"grin": 0.0, "talk": 0.55, "wide": 1.0}[mouth]
        top = my - 12; bot = my + 14 + 30*op
        lips = [(mx-46*w, my-8), (mx-12, top), (mx+30*w, top-6), (mx+40*w, my-10), (mx+28*w, bot-6), (mx, bot), (mx-34*w, bot-8)]
        o += fill(lips, MOUTH, 0.3)
        if op > 0.3: o += fill(ellipse_pts(mx, bot-8, 18*w, 7, 8), TONGUE, 0.3)
        tb = top + (17 if op > 0 else 24)
        xs = [-38, -24, -10, 4, 18, 30]
        for i in range(len(xs)-1):
            x0_, x1_ = mx + xs[i]*w + 1.5, mx + xs[i+1]*w - 1.5
            ty0 = top + 2 + (abs(xs[i])*0.06); o += f'<rect x="{x0_:.1f}" y="{ty0:.1f}" width="{x1_-x0_:.1f}" height="{tb-ty0:.1f}" rx="2" fill="{TEETH}" stroke="{INK}" stroke-width="1.6"/>'
            if op == 0:
                o += f'<rect x="{x0_:.1f}" y="{tb+1:.1f}" width="{x1_-x0_:.1f}" height="{(bot-tb)-8:.1f}" rx="2" fill="{TEETH}" stroke="{INK}" stroke-width="1.6"/>'
        o += outline(lips, 3.8, INK, 1)
        o += stroke([(mx-30*w, bot+4), (mx+20*w, bot+2)], 2.2, FINE, opacity=0.6)
    if c.get("moustache"):
        mc = c.get("hair_col", INK); m = c["moustache"]
        if m == "pencil":
            o += stroke([(mx-40*w, my-14), (mx-8, my-24), (mx+30*w, my-26), (mx+48*w, my-34)], 7, mc, taper=(0.6, 0.6))
        elif m == "walrus":
            o += shape([(mx-50*w, my+2), (mx-24, my-28), (mx+16, my-34), (mx+50*w, my-20), (mx+56*w, my+4), (mx+22, my-10), (mx-6, my-8), (mx-34, my+10)], mc, 3.4, INK, 0.6, 2)
            o += ticks(mx-40*w, my-26, mx+50*w, my-4, 10, 10, 1.6, INK, opacity=0.5)
        elif m == "curl":
            o += shape([(mx-44*w, my-6), (mx-12, my-26), (mx+22, my-28), (mx+46*w, my-16), (mx+60*w, my-24), (mx+54*w, my-6), (mx+20, my-12), (mx-14, my-12)], mc, 3.2, INK, 0.6, 2)
    if c.get("lipstick") and mouth in ("closed", "smirk", "frown"):
        o += shape([(mx-30*w, my-2), (mx-8, my-10), (mx+4, my-6), (mx+16, my-10), (mx+26*w, my-2), (mx, my+12)], c["lipstick"], 2.4, INK, 0.3, 1)
        for side in (-1, 1): o += stroke([(56*w+side*0, -38*h-26), (56*w+8, -38*h-34)], 2.4, INK)
    if c.get("chin_dimple"):
        o += stroke(P([(40, 140), (46, 152)], w, h), 2.6, FINE)
    if c.get("hair_front"): o += c["hair_front"](w, h, expr)
    if c.get("extra_head"): o += c["extra_head"](w, h, expr)
    return o

def poly_fill(pts, col, op=1.0):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{col}" opacity="{op}"/>'

# ---------------------------------------------------------------- BODY
ARM = {  # (elbow dx, dy), (wrist dx, dy) from shoulder; +x = facing direction
    "down": ((14, 150), (26, 290)), "hip": ((70, 110), (18, 190)), "point": ((120, -10), (260, -40)),
    "raise": ((40, -140), (70, -290)), "wave": ((100, -60), (110, -230)), "hold": ((60, 120), (150, 130)),
    "shout": ((90, -40), (130, -150)), "chest": ((60, 120), (90, 20)), "up2": ((30, -150), (40, -300)),
    "bent": ((20, 140), (110, 170)), "upF": ((110, -110), (170, -280)), "upB": ((-80, -110), (-150, -270)), "chin": ((70, 100), (110, -60)), "fist": ((100, 70), (150, -60)),
}

def limb(pts, wcol, wd, sh=None):
    o = stroke(pts, wd+9, INK, taper=(0.02, 0.02), wobble=0.3, press=0.1)
    o += stroke(pts, wd, wcol, taper=(0.02, 0.02), wobble=0.3, press=0.1)
    return o

def hand(x, y, ang, SK, glove=None, size=1.0):
    """cartoon hand: rounded palm, four chunky round-tipped fingers and a thumb (no thin claw strokes)"""
    col = glove or SK
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (x + (px*ca - py*sa)*size, y + (px*sa + py*ca)*size)
    def cap(px, py, r, c):
        pts = [R(px + r*math.cos(k*math.pi/6), py + r*math.sin(k*math.pi/6)) for k in range(12)]
        return shape(pts, c, 2.6, INK, 0.2, 1)
    def finger(p0, p1, r):
        o = stroke([R(*p0), R(*p1)], 2*r*size + 6, INK, taper=(0, 0))
        o += stroke([R(*p0), R(*p1)], 2*r*size, col, taper=(0, 0))
        tip = [R(p1[0] + r*math.cos(k*math.pi/8 - math.pi/2), p1[1] + r*math.sin(k*math.pi/8 - math.pi/2)) for k in range(9)]
        o += poly_fill([R(*p0)] + tip, col) + stroke(tip, 3, INK, taper=(0, 0))
        return o
    o = ""
    for fy, ln in ((-13, 50), (-4, 54), (5, 52), (14, 46)):
        o += finger((24, fy), (ln, fy + 1), 5.2)
    palm = [R(-6, -19), R(14, -22), R(30, -18), R(36, -4), R(34, 12), R(26, 21), R(6, 22), R(-6, 17)]
    o += shape(palm, col, 3.2, INK, 0.4, 1)
    o += finger((14, -15), (30, -25), 5.6)
    o += stroke([R(26, -12), R(30, 14)], 2, INK, opacity=0.35)
    return o

def body_svg(c, armF="down", armB="down", walk=0.0, sit=False):
    seed(c["name"] + "body")
    SK = c["skin"][0]; coat, coat_sh = c["coat"]; tr = c.get("trousers", "#2a2430"); shoe = c.get("shoes", "#1a1010")
    belly = c.get("belly", 0); sw = c.get("sw", 1.0)
    o = ""
    shB = (-58*sw, -700); shF = (58*sw, -700)
    # back arm first
    def arm(sh, pose, col, back):
        (ex, ey), (wx, wy) = ARM[pose]
        el = (sh[0]+ex*(0.8 if back else 1), sh[1]+ey); wr = (sh[0]+wx*(0.8 if back else 1), sh[1]+wy)
        s = limb([sh, el, wr], col if not back else c["coat"][1], 50)
        s += stroke([((sh[0]+el[0])/2-8, (sh[1]+el[1])/2), ((sh[0]+el[0])/2+10, (sh[1]+el[1])/2+8)], 2.2, FINE, opacity=0.6) + stroke([(el[0]-10, el[1]-4), (el[0]+8, el[1]+10)], 2.2, FINE, opacity=0.6)
        if c.get("cuff"): s += stroke([(wr[0]-(wr[0]-el[0])*0.12, wr[1]-(wr[1]-el[1])*0.12), wr], 44, c["cuff"], taper=(0, 0), wobble=0.1)
        ang = math.atan2(wr[1]-el[1], wr[0]-el[0])
        if c.get("props", {}).get(pose): s += c["props"][pose](wr[0], wr[1], ang)
        s += hand(wr[0], wr[1], ang, SK, c.get("glove"), 2.5)
        return s
    if c.get("back_fn"): o += c["back_fn"]()
    o += arm(shB, armB, coat, True)
    # legs
    if c.get("dress"):
        pass
    else:
        lf = walk*60; lb = -walk*60
        for (hx, fx, col) in [(-30, -40+lb, tr), (32, 34+lf, tr)]:
            o += limb([(hx, -470), (hx+(fx-hx)*0.5+6, -235), (fx, -40)], col, 62)
            o += shape([(fx-34, -48), (fx+60, -44), (fx+74, -16), (fx+66, 0), (fx-36, 0), (fx-40, -26)], shoe, 3.4, INK, 0.4, 1)
    # torso
    tor = [(-62*sw, -712), (62*sw, -712), (76*sw+belly, -600), (82*sw+belly*1.2, -520), (74*sw+belly, -450), (-70*sw, -450), (-78*sw, -560)]
    if c.get("dress"):
        dr = c["dress"]
        skirt = [(-74, -500), (74, -500), (150, -30), (160, 0), (-150, 0), (-140, -30)]
        o += shape(skirt, dr[0], 4.2, INK, 0.5, 2)
        o += fill([(-74, -500), (-20, -500), (-60, 0), (-150, 0), (-140, -30)], dr[1], 0.4, opacity=0.8)
        for x in (-60, 0, 60): o += stroke([(x*0.4, -480), (x*1.6, -20)], 2, FINE, opacity=0.5)
        o += shape([(-150, -6), (160, -6), (162, 8), (-152, 8)], c.get("hem", "#fbf6ea"), 2.6, INK, 0.3, 1)
        tor = [(-58, -712), (58, -712), (66, -600), (60, -500), (-60, -500), (-66, -600)]
        o += shape(tor, dr[0], 4.2, INK, 0.5, 2)
    else:
        o += shape(tor, coat, 4.4, INK, 0.5, 2)
        o += fill([(-62*sw, -712), (-10, -712), (-20, -450), (-70*sw, -450), (-78*sw, -560)], coat_sh, 0.4, opacity=0.85)
    if not c.get("dress"):
        for fx in (-20, 30):
            o += stroke([(fx*sw, -600), (fx*sw+10, -540), (fx*sw-4, -470)], 2.2, FINE, opacity=0.5)
        o += stroke([(-40*sw, -470), (0, -480), (50*sw, -468)], 2.4, FINE, opacity=0.6)
        for (hx, kx) in ((-30, -24), (32, 40)):
            o += stroke([(kx-14, -250), (kx+6, -236)], 2.2, FINE, opacity=0.6) + stroke([(kx-10, -120), (kx+8, -110)], 2, FINE, opacity=0.5)
    if c.get("torso_extra"): o += c["torso_extra"](sw, belly)
    # neck + collar
    o += shape([(-26, -760), (30, -760), (30, -700), (-26, -700)], c["skin"][1], 3, INK, 0.3, 1)
    if c.get("collar_fn"): o += c["collar_fn"](sw)
    o += arm(shF, armF, coat, False)
    return o

# ---------------------------------------------------------------- RASTER
SCALE = 1.5
def raster(key, svg, x0, y0, w, h, scale=SCALE):
    path = f"{OUT}/{key}.png"
    if os.path.exists(path): return path
    doc = svg_doc(svg, x0, y0, w, h, scale)
    tmp = path + f".{os.getpid()}.svg"; open(tmp, "w").write(doc)
    subprocess.run(["rsvg-convert", "-o", path + f".{os.getpid()}.png", tmp], check=True); os.remove(tmp)
    os.replace(path + f".{os.getpid()}.png", path)
    return path

HEAD_BOX = (-300, -620, 620, 920)   # head-local coords (head centre at 0,0)
BODY_BOX = (-600, -1060, 1200, 1090)
HEAD_AT = (7, -838)                 # where head centre sits on the body

def head_png(c, expr, mouth, gaze=(1, 0)):
    k = hashlib.md5(f"{c['name']}|h|{expr}|{mouth}|{gaze}|{c.get('v',0)}".encode()).hexdigest()[:12]
    return raster(f"{c['name']}_h_{k}", '<g transform="scale(1.38)">'+head_svg(c, expr, mouth, gaze)+"</g>", *HEAD_BOX)

def body_png(c, armF, armB, walk=0.0):
    k = hashlib.md5(f"{c['name']}|b|{armF}|{armB}|{walk}|{c.get('v',0)}".encode()).hexdigest()[:12]
    return raster(f"{c['name']}_b_{k}", '<g transform="scale(1.1,0.86)">'+body_svg(c, armF, armB, walk)+"</g>", *BODY_BOX)
