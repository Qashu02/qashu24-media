"""Beast of Gevaudan v2: properly built hand-inked wolf-beast (side view, facing +x).
Deep chest, humped maned shoulders, tucked waist, muscular haunches, jointed legs (elbow/wrist,
knee/hock), big paws with claws, long snout, pointed ears, bushy tail, dark spine stripe, pale chest."""
import sys, math
sys.path.insert(0,'/home/claude/work'); sys.path.insert(1,'/home/claude/work/celkit')
from kit.ink import *
from scenes import L
import numpy as np
FUR, FUR_D, FUR_L, STRIPE, CREAM = "#a4532a", "#6e3418", "#c97c46", "#24140c", "#ecd2aa"
def rot(p, c, a):
    ca, sa = math.cos(a), math.sin(a); x, y = p[0]-c[0], p[1]-c[1]; return (c[0]+x*ca-y*sa, c[1]+x*sa+y*ca)
def zig(pts, amp, n, seed=0):
    """fur edge: jagged points along a polyline"""
    rng = np.random.default_rng(seed); out = []
    for i in range(len(pts)-1):
        (x0, y0), (x1, y1) = pts[i], pts[i+1]
        L_ = math.hypot(x1-x0, y1-y0); nx, ny = -(y1-y0)/L_, (x1-x0)/L_
        for k in range(n):
            t = k/n; a = amp*(1 if k % 2 else -0.3)*rng.uniform(0.6, 1.2)
            out.append((x0+(x1-x0)*t+nx*a, y0+(y1-y0)*t+ny*a))
    out.append(pts[-1]); return out
def limb(pts, widths, col):
    """tapered leg from joint list; widths per joint"""
    o = ""
    for i in range(len(pts)-1):
        w0, w1 = widths[i], widths[i+1]
        (x0, y0), (x1, y1) = pts[i], pts[i+1]; L_ = math.hypot(x1-x0, y1-y0) or 1; nx, ny = -(y1-y0)/L_, (x1-x0)/L_
        quad = [(x0+nx*w0/2, y0+ny*w0/2), (x1+nx*w1/2, y1+ny*w1/2), (x1-nx*w1/2, y1-ny*w1/2), (x0-nx*w0/2, y0-ny*w0/2)]
        o += shape(quad, col, 4.2, INK, 0.3, 1)
        o += shape(ellipse_pts(x1, y1, w1*0.52, w1*0.52, 12), col, 0, INK, 0.2, 1) if i < len(pts)-2 else ""
    return o
def paw(x, y, col, flip=1):
    o = shape([(x-50, y-46), (x+40, y-52), (x+86, y-20), (x+90, y+4), (x-58, y+4)], col, 4, INK, 0.3, 1)
    for k in range(3): o += shape([(x+62+0*k, y-30+k*12), (x+104, y-22+k*12), (x+66, y-18+k*12)], "#f4efe0", 2, INK, 0.2, 1)
    return o
def front_leg(sh, a, col, lunge=0.0):
    el = rot((sh[0]-40, sh[1]+250), sh, a - 0.6*lunge); wr = rot((el[0]+30, el[1]+250), el, a*0.5 + 1.0*lunge)
    pw = (wr[0]+30, min(-20, wr[1]+90))
    return limb([sh, el, wr, pw], [150, 96, 70, 62], col) + paw(pw[0], pw[1]+20, col)
def hind_leg(hip, a, col):
    kn = rot((hip[0]+130, hip[1]+240), hip, a); hk = rot((kn[0]-160, kn[1]+210), kn, a*0.4)
    pw = (hk[0]+40, -20)
    o = shape(ellipse_pts(hip[0]+20, hip[1]+60, 150, 170, 16, rot=0.3), col, 4.4, INK, 0.4, 1)   # haunch muscle
    return o + limb([(hip[0]+40, hip[1]+120), kn, hk, pw], [130, 92, 62, 60], col) + paw(pw[0], pw[1]+20, col)
def head(nk, ang, jaw):
    R = lambda x, y: rot((nk[0]+x, nk[1]+y), nk, ang)
    o = ""
    # ears (far ear first)
    o += shape([R(60, -150), R(110, -330), R(190, -170)], FUR_D, 4, INK, 0.3, 1)
    o += shape([R(130, -160), R(210, -350), R(250, -150)], FUR, 4.2, INK, 0.3, 1) + fill([R(160, -175), R(205, -300), R(225, -170)], "#5a2a18", 0.3)
    # lower jaw (rotates open)
    jc = R(200, 40)
    jaw_pts = [rot(R(180, 30), jc, jaw*0.55), rot(R(470, 40), jc, jaw*0.55), rot(R(600, 30), jc, jaw*0.55), rot(R(560, 80), jc, jaw*0.55), rot(R(300, 110), jc, jaw*0.55), rot(R(170, 90), jc, jaw*0.55)]
    if jaw > 0.05:
        o += shape([R(220, 10), R(600, -20), jaw_pts[2], jaw_pts[1], R(200, 60)], "#5e1818", 4, INK, 0.3, 1)   # mouth inside
        for k in range(5): o += shape([R(300+k*60, -8), R(326+k*60, -8), R(313+k*60, 40)], "#f6f2e4", 2, INK, 0.2, 1)
        for k in range(4):
            b = rot(R(330+k*60, 40), jc, jaw*0.55); o += shape([b, (b[0]+26, b[1]), (b[0]+13, b[1]-46)], "#f6f2e4", 2, INK, 0.2, 1)
        o += shape([R(560, -40), R(590, -40), R(585, 40)], "#f6f2e4", 2, INK, 0.2, 1)   # top fang
    o += shape(jaw_pts, FUR_L, 4, INK, 0.3, 1)
    # skull + long muzzle
    skull = [R(-40, -60), R(40, -170), R(180, -200), R(320, -150), R(470, -90), R(630, -60), R(660, -20), R(620, 20), R(420, 30), R(220, 60), R(40, 80)]
    o += shape(skull, FUR, 4.6, INK, 0.5, 2)
    o += fill([R(330, -60), R(630, -50), R(650, -10), R(420, 20)], FUR_L, 0.3, opacity=0.9)
    o += fill(zig([R(-40, 60), R(60, 110), R(180, 90)], 22, 6, 3) + [R(120, 40)], CREAM, 0.3, opacity=0.9)    # cheek ruff
    o += shape(ellipse_pts(*R(640, -45), 30, 22, 12), "#140c08", 2.4, INK, 0.2, 1)   # nose
    o += shape(ellipse_pts(*R(270, -110), 34, 22, 12, rot=ang+0.15), "#f4cc3a", 3, INK, 0.3, 1)   # yellow eye
    o += shape(ellipse_pts(*R(278, -110), 10, 18, 10), "#140c08", 1.5, INK, 0.1, 1)
    o += stroke([R(220, -150), R(330, -128)], 12, INK) + stroke([R(250, -60), R(420, -50)], 3, FUR_D, opacity=0.7)
    return o
def beast_svg(phase=0.0, pose="walk", jaw=0.0):
    s = math.sin(phase); c = math.cos(phase)
    o = ""
    if pose == "dead":
        o += hind_leg((-430, -330), 1.25, FUR_D) + front_leg((330, -300), 1.3, FUR_D)
        body = zig([(-700, -200), (-300, -420), (150, -460), (470, -380)], 22, 10, 1) + [(640, -200), (560, -40), (-640, -40)]
        o += shape(body, FUR, 4.6, INK, 0.5, 2)
        o += fill([(-600, -60), (520, -70), (440, -170), (-520, -140)], CREAM, 0.3, opacity=0.9)
        o += stroke([(-640, -230), (-300, -400), (150, -440)], 60, STRIPE, opacity=0.85)
        o += stroke([(-700, -150), (-1000, -120), (-1250, -60)], 170, INK, taper=(0.3, 0.7)) + stroke([(-700, -150), (-1000, -120), (-1250, -60)], 150, FUR, taper=(0.3, 0.7))
        o += hind_leg((-400, -300), 1.35, FUR) + front_leg((360, -260), 1.4, FUR)
        hd = head((560, -260), 0.25, 0.0); o += hd.replace("#f4cc3a", "#6e3418")
        return o
    sw = {"walk": 0.38, "crouch": 0.12, "lunge": 0.2, "howl": 0.05}[pose]
    by = (60 if pose == "crouch" else 0) - 100
    # far legs
    o += hind_leg((-470, -470+by), -sw*s, FUR_D)
    o += front_leg((360, -470+by), sw*s, FUR_D, 0.0)
    # tail
    tail = [(-640, -540+by), (-900, -560-60*c+by), (-1120, -440-80*c+by), (-1240, -260-40*c+by)]
    o += stroke(tail, 190, INK, taper=(0.35, 0.6), wobble=0.5) + stroke(tail, 170, FUR, taper=(0.35, 0.6), wobble=0.5)
    o += stroke(tail[2:], 70, STRIPE, taper=(0.2, 0.9), opacity=0.8)
    # body silhouette with fur edges
    back = zig([(-660, -520+by), (-400, -620+by), (-150, -600+by), (120, -690+by), (360, -760+by)], 26, 9, 2)
    front = [(480, -720+by), (560, -520+by), (520, -330+by), (380, -270+by)]
    belly = zig([(380, -270+by), (60, -320+by), (-280, -380+by), (-520, -330+by)], 18, 8, 5)
    rear = [(-700, -420+by)]
    body = back + front + belly + rear
    o += shape(body, FUR, 4.8, INK, 0.5, 2)
    o += fill([(380, -280+by), (520, -330+by), (560, -520+by), (470, -600+by), (360, -440+by)], CREAM, 0.3, opacity=0.95)   # chest
    o += fill(belly[:6] + [(-100, -420+by), (300, -360+by)], FUR_D, 0.3, opacity=0.6)
    o += stroke([(-640, -545+by), (-400, -600+by), (-150, -580+by), (120, -660+by), (340, -730+by)], 66, STRIPE, taper=(0.4, 0.2), opacity=0.9)
    mane = zig([(140, -700+by), (300, -780+by), (460, -800+by), (520, -640+by)], 40, 10, 7)
    o += fill(mane + [(300, -620+by)], FUR_D, 0.3)
    for k in range(14):
        x = -560 + k*75; y = -520 + 40*math.sin(k) + by
        o += stroke([(x, y), (x-25, y+55)], 3, FUR_D, opacity=0.6)
    # near legs
    o += hind_leg((-430, -450+by), sw*s, FUR)
    o += front_leg((390, -440+by), -sw*s, FUR, 1.0 if pose == "lunge" else 0.0)
    ang = {"walk": 0.05, "crouch": 0.3, "lunge": 0.1, "howl": -0.7}[pose]
    o += head((440, -720+by), ang, jaw)
    return o
BOX = (-1450, -1700, 2900, 1800)
def beast_layer(key, x, z, phase=0.0, pose="walk", jaw=0.0, g=1.5, flip=False):
    ph = round(((phase % (2*math.pi)) / (2*math.pi))*8) % 8 if pose == "walk" else 0
    k = f"beast2{'F' if flip else ''}_{pose}_{ph}_{int(jaw*10)}_{int(g*10)}"
    svg = beast_svg(ph/8*2*math.pi, pose, jaw)
    if flip: svg = f'<g transform="scale(-1,1)">{svg}</g>'
    svg = f'<g transform="scale({g})">{svg}</g>'
    b = (BOX[0]*g, BOX[1]*g, BOX[2]*g, BOX[3]*g)
    d = L(k, svg, b, z); d["dx"] = x; d["g"] = g
    return d
