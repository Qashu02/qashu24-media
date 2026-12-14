"""The Beast of Gevaudan: big hand-inked wolf/hyena-like monster (side view, facing +x),
tawny-red fur, black stripe down the spine, pale chest, huge head and long tail.
Walk cycle via phase; poses: walk, crouch (stalking), lunge, howl (head up), dead (lying)."""
import sys, math
sys.path.insert(0,'/home/claude/work'); sys.path.insert(1,'/home/claude/work/celkit')
from kit.ink import *
from scenes import L
FUR, FUR_SH, FUR_HI, STRIPE, BELLY = "#a8562a", "#7a3a1c", "#c87a44", "#2a1a12", "#e8c8a0"
def leg(hip, ang1, ang2, l1, l2, col, w):
    kx = hip[0] + l1*math.sin(ang1); ky = hip[1] + l1*math.cos(ang1)
    fx = kx + l2*math.sin(ang2); fy = ky + l2*math.cos(ang2)
    o = stroke([hip, (kx, ky), (fx, fy)], w+10, INK, taper=(0.02, 0.15), wobble=0.3, press=0.1)
    o += stroke([hip, (kx, ky), (fx, fy)], w, col, taper=(0.02, 0.15), wobble=0.3, press=0.1)
    o += shape([(fx-56, fy-24), (fx+70, fy-22), (fx+86, fy+6), (fx-50, fy+8)], "#2a1a12", 3, INK, 0.3, 1)  # paw
    for k in range(3): o += stroke([(fx+40+k*0, fy-10+k*7), (fx+62, fy-6+k*7)], 4, "#f2eee0", taper=(0.1, 0.9))  # claws
    return o
def beast_svg(phase=0.0, pose="walk", jaw=0.0):
    s = math.sin(phase); c = math.cos(phase)
    o = ""
    by = -560 + (0 if pose != "crouch" else 90) + 10*abs(s)*(pose == "walk")
    if pose == "dead":   # lying on its side, legs stretched out, eyes shut
        for k,(lx,ly) in enumerate(((-420,-60),(-260,-40),(300,-60),(460,-50))):
            col = FUR_SH if k % 2 else FUR
            o += stroke([(lx, ly), (lx+120, ly+40), (lx+260, ly+30)], 104, INK, taper=(0.02,0.2)) + stroke([(lx, ly), (lx+120, ly+40), (lx+260, ly+30)], 88, col, taper=(0.02,0.2))
        tail = [(-640, -120), (-900, -60), (-1150, -40)]
        o += stroke(tail, 160, INK, taper=(0.3, 0.7)) + stroke(tail, 140, FUR, taper=(0.3, 0.7))
        body = [(-680, -120), (-400, -330), (100, -380), (520, -330), (700, -180), (640, -40), (-600, -30)]
        o += shape(body, FUR, 4.6, INK, 0.6, 2)
        o += fill([(-600, -30), (640, -40), (560, -110), (-520, -100)], BELLY, 0.4, opacity=0.9)
        o += stroke([(-620, -190), (-300, -330), (100, -372), (480, -330)], 60, STRIPE, taper=(0.3, 0.3), opacity=0.9)
        hd = [(560, -300), (820, -330), (1060, -230), (1120, -150), (1000, -90), (620, -80)]
        o += shape(hd, FUR, 4.4, INK, 0.5, 2)
        o += shape([(700, -320), (760, -460), (840, -320)], FUR_SH, 4, INK, 0.4, 1)
        o += stroke([(820, -230), (900, -222)], 10, INK)   # closed eye
        o += shape([(1090, -190), (1135, -175), (1125, -145), (1090, -150)], "#1a1010", 2.6, INK, 0.2, 1)
        return o
    sw = 0.42 if pose == "walk" else (0.15 if pose == "crouch" else 0.6)
    lunge = pose == "lunge"
    # far legs (darker)
    o += leg((-330, by+60), -sw*s+0.1, -sw*s*0.4+0.15, 240, 260, FUR_SH, 108)
    o += leg((330, by+40), sw*s-0.05, sw*s*0.6+0.05 + (0.6 if lunge else 0), 230, 250, FUR_SH, 104)
    # tail: long, bushy, swaying
    tx = -560; ty = by - 40
    tail = [(tx, ty), (tx-260, ty-60-40*c), (tx-520, ty+40-70*c), (tx-700, ty+160-40*c)]
    o += stroke(tail, 170, INK, taper=(0.3, 0.7), wobble=0.4) + stroke(tail, 150, FUR, taper=(0.3, 0.7), wobble=0.4)
    o += stroke(tail[1:], 40, STRIPE, taper=(0.2, 0.9), opacity=0.7)
    # body: long, heavy, hunched shoulders
    body = [(-620, by-100), (-300, by-230), (100, by-320), (420, by-400), (600, by-250), (600, by+90),
            (300, by+230), (-200, by+210), (-580, by+150), (-690, by+10)]
    o += shape(body, FUR, 4.6, INK, 0.6, 2)
    o += fill([(-560, by+120), (-200, by+170), (300, by+180), (560, by+70), (480, by+160), (-200, by+200)], FUR_SH, 0.4, opacity=0.8)
    o += fill([(300, by+60), (560, by-120), (560, by+70), (300, by+180)], BELLY, 0.4, opacity=0.9)    # pale chest
    o += stroke([(-580, by-110), (-300, by-225), (100, by-312), (400, by-390)], 60, STRIPE, taper=(0.3, 0.3), opacity=0.9)  # spine stripe
    for k in range(9):   # fur tufts
        x = -520 + k*120; o += stroke([(x, by-150+abs(x)*0.05), (x-30, by-90+abs(x)*0.05)], 3, FUR_SH, opacity=0.7)
    # near legs
    o += leg((-300, by+80), sw*s+0.1, sw*s*0.4+0.15, 250, 270, FUR, 118)
    o += leg((360, by+70), -sw*s-0.05 - (0.5 if lunge else 0), -sw*s*0.6+0.05 + (0.9 if lunge else 0), 240, 260, FUR, 114)
    # head
    hu = -0.55 if pose == "howl" else (0.18 if pose == "crouch" else (-0.1 if lunge else 0.0))
    hx, hy = 540, by - 300
    ca, sa = math.cos(hu), math.sin(hu)
    def R(x, y): x*=1.35; y*=1.35; return (hx + x*ca - y*sa, hy + x*sa + y*ca)
    o += shape([R(-60, -60), R(40, -130), R(140, -120), R(170, -40), R(160, 60), R(40, 110), R(-80, 70)], FUR, 4.4, INK, 0.5, 2)  # neck/ruff
    skull = [R(60, -140), R(220, -170), R(330, -120), R(480, -80), R(560, -40), R(560, 10), R(420, 20), R(240, 60), R(100, 40), R(40, -40)]
    o += shape(skull, FUR, 4.6, INK, 0.5, 2)
    o += fill([R(300, -40), R(560, -30), R(560, 10), R(300, 30)], FUR_HI, 0.3, opacity=0.8)
    j = jaw
    mouth = [R(250, 40), R(420, 20+0*j), R(560, 10), R(540, 60+120*j), R(400, 90+110*j), R(250, 80)]
    o += shape(mouth, "#5a1a18" if j > 0.1 else FUR, 4, INK, 0.4, 1)
    if j > 0.1:
        for k in range(5): o += shape([R(300+k*55, 22), R(326+k*55, 22), R(313+k*55, 62)], "#f4f0e2", 2.2, INK, 0.2, 1)   # top fangs
        for k in range(4): o += shape([R(320+k*55, 58+110*j), R(346+k*55, 56+110*j), R(333+k*55, 24+110*j)], "#f4f0e2", 2.2, INK, 0.2, 1)
    o += shape([R(530, -70), R(580, -55), R(585, -20), R(545, -20)], "#1a1010", 2.6, INK, 0.2, 1)  # nose
    for ex in (0,):   # ears
        o += shape([R(110, -150), R(150, -300), R(230, -160)], FUR_SH, 4, INK, 0.4, 1)
        o += shape([R(170, -160), R(220, -290), R(270, -150)], FUR, 4, INK, 0.4, 1)
    o += shape(ellipse_pts(*R(300, -90), 30, 22, 12), "#f2d24a", 3, INK, 0.3, 1)    # glowing yellow eye
    o += shape(ellipse_pts(*R(306, -90), 8, 18, 10), "#1a1010", 1.5, INK, 0.1, 1)
    o += stroke([R(250, -130), R(350, -112)], 10, INK)                                # angry brow
    return o
BOX = (-1350, -1550, 2750, 1650)
def beast_layer(key, x, z, phase=0.0, pose="walk", jaw=0.0, g=1.5, flip=False):
    """g = giant scale (1.0 = wolf the height of a man's chest; 1.5 = towering)"""
    ph = round(((phase % (2*math.pi)) / (2*math.pi))*8) % 8 if pose == "walk" else 0
    k = f"beast{'F' if flip else ''}_{pose}_{ph}_{int(jaw*10)}_{int(g*10)}"
    svg = beast_svg(ph/8*2*math.pi, pose, jaw)
    if flip: svg = f'<g transform="scale(-1,1)">{svg}</g>'
    svg = f'<g transform="scale({g})">{svg}</g>'
    b = (BOX[0]*g, BOX[1]*g, BOX[2]*g, BOX[3]*g)
    d = L(k, svg, b, z); d["dx"] = x
    return d
