import sys, math
sys.path.insert(0, "/home/claude/work")
sys.path.insert(1, "/home/claude/qashu24-media/animationsfile/pipeline3d/examples/mons_2026-12-11_parallax")
from scenes import *
from scenes_m import street, lamp, LON

MORNING = [(0, "#3a7ac8"), (0.45, "#7ab8e0"), (0.8, "#f2d8a8"), (1, "#f8e8c0")]
EVENING = [(0, "#2a2c6a"), (0.35, "#a8466a"), (0.62, "#f07a4a"), (0.82, "#f8b860"), (1, "#fbe0a0")]
JUNGLE = [(0, "#5aa0c8"), (0.5, "#a8d0b0"), (1, "#f4e8b0")]

def steamer(s=1.0, key="st"):
    o = sshape([(-900*s, -200*s), (900*s, -200*s), (760*s, 120*s), (-820*s, 120*s)], "#4a4e58", 6*s + 2)
    o += sshape([(-880*s, -200*s), (880*s, -200*s), (870*s, -150*s), (-870*s, -150*s)], "#c0302a", 3*s + 1)
    o += sshape([(-500*s, -200*s), (420*s, -200*s), (420*s, -420*s), (-500*s, -420*s)], "#f2ead2", 5*s + 1)
    for k in range(7): o += circle((-440 + k*130)*s, -320*s, 22*s, "#2a2a3a", 2)
    o += sshape([(-80*s, -420*s), (120*s, -420*s), (100*s, -800*s), (-60*s, -800*s)], "#2a2a2a", 5*s + 1) + sshape([(-70*s, -720*s), (110*s, -720*s), (106*s, -680*s), (-66*s, -680*s)], "#e8b83a", 2)
    o += stroke([(-700*s, -200*s), (-700*s, -1000*s)], 14*s + 2, INK) + stroke([(640*s, -200*s), (640*s, -900*s)], 14*s + 2, INK)
    o += f'<circle cx="{40*s}" cy="{-900*s}" r="{90*s}" fill="#d8d4cc" opacity="0.6"/><circle cx="{120*s}" cy="{-1040*s}" r="{130*s}" fill="#d8d4cc" opacity="0.45"/>'
    return o

def town(seedk, n=14, x0=-4200, step=600, col="#f6f0e0"):
    seed(seedk); o = ""
    for i in range(n):
        x = x0 + i*step + R(-80, 80); h = R(300, 700); w = R(380, 520)
        o += sshape([(x, 100), (x, -h), (x + w, -h), (x + w, 100)], col if i % 3 else "#f2d8b0", 5)
        o += sshape([(x - 30, -h), (x + w + 30, -h), (x + w + 30, -h - 50), (x - 30, -h - 50)], "#c86a3a", 4)
        for wx in range(int(x + 70), int(x + w - 90), 150): o += sshape([(wx, -h + 120), (wx + 70, -h + 120), (wx + 70, -h + 240), (wx, -h + 240)], "#3a6a8a", 2)
    o += sshape([(1200, 100), (1200, -1300), (1320, -1500), (1440, -1300), (1440, 100)], "#f6f0e0", 6)   # tower
    o += sshape([(1270, -1200), (1390, -1200), (1390, -1080), (1270, -1080)], "#3a6a8a", 3)
    return o

def coast_wide():
    out = [sky("cw_sky", MORNING, 9000, sun=(1800, -3000, 380, "#ffe0a0")), sea("cw_sea", 0, "#2a9ac0", "#1a5a90", HZ, 7000, glint="#e8ffff")]
    z = 6500; o = ""
    o += shape([(-9000, 200), (-6000, -900), (-3000, -1300), (0, -900), (3500, -1500), (9000, -400), (9000, 300), (-9000, 300)], "#3a8a3a", 8, INK, 0.5, 2)
    o += shape([(-9000, 120), (9000, 60), (9000, 320), (-9000, 320)], "#f2e2a8", 6, INK, 0.3, 1)
    o += town("cwt", 16, -4800, 620)
    seed("cwp")
    for x in range(-8600, 8600, 520): o += palm(x + R(-150, 150), R(500, 900), R(-150, 150), 0.6)
    out.append(L("cw_land", o, (-9200, -2400, 18400, 2800), z, dy=HZ*z/7000))
    out.append(L("cw_ship1", steamer(1.6), (-1600, -1800, 3200, 2000), 4200, dx=-1800, dy=HZ*4200/7000 + 500))
    out.append(L("cw_ship2", steamer(1.2), (-1200, -1400, 2400, 1600), 5200, dx=2200, dy=HZ*5200/7000 + 300))
    out.append(L("cw_ship3", steamer(2.2), (-2100, -2400, 4200, 2700), 3000, dx=1500, dy=HZ*3000/7000 + 700))
    return out

def ship_deck(pal=EVENING, key="sd"):
    out = [sky(key + "_sky", pal, 9000, sun=(-1600, -2400, 420, "#ffc080"), horizon=-300), sea(key + "_sea", 0, "#3a4a88", "#1e2a58", HZ, 7000)]
    z = 6500; o = shape([(-9000, 200), (-5000, -700), (-1000, -500), (3000, -900), (9000, -300), (9000, 300), (-9000, 300)], "#2a5a3a", 8, INK, 0.5, 2)
    o += town("sdt", 12, -3000, 560, "#e8d8c0"); seed("sdp")
    for x in range(-8600, 8600, 600): o += palm(x + R(-150, 150), R(500, 800), R(-150, 150), 0.6)
    o += fill([(-9000, -900), (9000, -900), (9000, 300), (-9000, 300)], "#f8b880", 0.3, opacity=0.25)
    out.append(L(key + "_land", o, (-9200, -2200, 18400, 2600), z, dy=HZ*z/7000))
    z = 2400; o = sshape([(-200, 300), (-200, -3400), (700, -3400), (700, 300)], "#2a2a2a", 8) + sshape([(-200, -3000), (700, -3000), (700, -2800), (-200, -2800)], "#e8b83a", 5)
    o += sshape([(-1400, 300), (-1400, -1200), (-1000, -1500), (-600, -1200), (-600, 300)], "#d8d0c0", 6)   # ventilator cowl
    out.append(L(key + "_funnel", o, (-1600, -3600, 2500, 4000), z, dx=2400))
    z = 1700; o = ""
    o += sshape([(-4000, -560), (4000, -560), (4000, -520), (-4000, -520)], "#fbf6ea", 6)
    o += sshape([(-4000, -300), (4000, -300), (4000, -270), (-4000, -270)], "#fbf6ea", 5)
    for x in range(-3800, 4000, 360): o += sshape([(x - 16, -560), (x + 16, -560), (x + 16, 600), (x - 16, 600)], "#fbf6ea", 4)
    o += sshape([(-4000, 0), (4000, 0), (4000, 600), (-4000, 600)], "#4a4e58", 6) + sshape([(-4000, 0), (4000, 0), (4000, 60), (-4000, 60)], "#c0302a", 3)
    for x in (-2600, 1600): o += shape(ellipse_pts(x, -60, 170, 60, 14), "#c9a46a", 5, INK, 0.4, 1) + shape(ellipse_pts(x, -110, 140, 48, 14), "#d8b47a", 4, INK, 0.4, 1)
    o += shape(ellipse_pts(-1200, -700, 200, 200, 20), "#fbf6ea", 10, INK, 0.3, 1) + shape(ellipse_pts(-1200, -700, 130, 130, 20), "#c0302a", 8, INK, 0.3, 1)   # lifebuoy
    out.append(L(key + "_rail", o, (-4100, -900, 8200, 1600), z))
    o = sshape([(-6000, -10), (6000, -10), (6000, 3500), (-6000, 3500)], "#c08a54", 6) + planks(-3500, -10, 3500, 1400, 10, False, "#7a4a28", 3, 0.6)
    out.append(L(key + "_floor", o, (-6000, -40, 12000, 3500), 1250))
    out.append(L(key + "_under", rect(-4000, 300, 8000, 5000, "#c08a54"), (-4000, 300, 8000, 5000), 1150))
    return out

def beach():
    out = [sky("bc_sky", MORNING, 9000, sun=(1600, -2800, 380, "#ffe0a0")), sea("bc_sea", 0, "#2a9ac0", "#1a6a9a", HZ, 7000, glint="#e8ffff")]
    out.append(L("bc_ship", steamer(2.0), (-1900, -2200, 3800, 2500), 4500, dx=-1500, dy=HZ*4500/7000 + 600))
    out.append(L("bc_ship2", steamer(1.4), (-1400, -1600, 2800, 1800), 5600, dx=2600, dy=HZ*5600/7000 + 400))
    z = 2600; o = ""
    o += shape([(-6000, -200), (6000, -260), (6000, 1600), (-6000, 1600)], "#f2dca0", 6, INK, 0.3, 2)
    for i in range(16): o += stroke([(-5800 + i*760, -190), (-5400 + i*760, -200)], 16, "#ffffff", opacity=0.8)
    o += launch(3.0) .replace("<polygon", "<polygon transform='translate(-2600,-80)'", 1) if False else ""
    out.append(L("bc_sand", o, (-6100, -400, 12200, 2100), z, dy=-200))
    out.append(L("bc_boat", launch(3.0), (-1100, -1100, 2200, 1150), 2200, dx=-2000, dy=-120))
    out.append(L("bc_boat2", launch(2.6, "#7a8aa0"), (-1000, -1000, 2000, 1050), 2500, dx=1800, dy=-160))
    o = ""
    for x, hh, ln in ((-2600, 2200, 260), (2500, 2500, -300)): o += palm(x, hh, ln, 1.3)
    out.append(L("bc_palms", o, (-3800, -3200, 7600, 3300), 1700))
    o = sshape([(-6000, -10), (6000, -10), (6000, 3500), (-6000, 3500)], "#ecd294", 6); seed("bcg")
    for i in range(50): x = R(-3400, 3400); y = R(30, 1300); o += shape(ellipse_pts(x, y, R(10, 26), R(6, 12), 8), "#c8a870", 2, INK, 0.2, 1)
    for i in range(8): x = R(-3000, 3000); y = R(100, 1200); o += stroke([(x - 120, y), (x, y - 20), (x + 120, y)], 6, "#a88450", opacity=0.6)
    out.append(L("bc_ground", o, (-6000, -40, 12000, 3500), 1250))
    out.append(L("bc_under", rect(-4000, 300, 8000, 5000, "#ecd294"), (-4000, 300, 8000, 5000), 1150))
    return out

def hive(x, y, s=1.0, key=""):
    o = stroke([(x, y - 520*s), (x - 40*s, y - 160*s)], 6*s + 2, INK) + stroke([(x + 20, y - 520*s), (x + 60*s, y - 160*s)], 6*s + 2, INK)
    o += shape([(x - 300*s, y - 200*s), (x + 300*s, y - 220*s), (x + 320*s, y), (x + 300*s, y + 200*s), (x - 300*s, y + 210*s), (x - 320*s, y)], "#8a5a2a", 6*s + 2, INK, 0.5, 2)
    for k in range(4): o += stroke([(x - 300*s, y - 150*s + k*100*s), (x + 300*s, y - 160*s + k*100*s)], 4*s, "#5a3a1a", opacity=0.7)
    o += shape(ellipse_pts(x + 300*s, y, 70*s, 190*s, 14), "#a87a3a", 5*s, INK, 0.3, 1) + shape(ellipse_pts(x + 304*s, y + 10*s, 26*s, 40*s, 10), "#1a0e06", 3, INK, 0.2, 1)
    o += stroke([(x - 360*s, y - 240*s), (x + 380*s, y - 260*s)], 10*s, "#c8a050", opacity=0.9)
    return o

def tree(x, h, s=1.0, hives=(), col="#3a7a2a", trunk="#6a4a2a"):
    o = stroke([(x, 0), (x + 30*s, -h*0.6), (x - 20*s, -h)], 110*s, INK) + stroke([(x, 0), (x + 30*s, -h*0.6), (x - 20*s, -h)], 86*s, trunk)
    for bx, by in ((-600, -0.72), (560, -0.66)):
        o += stroke([(x, h*by), (x + bx*s, h*by - 220*s)], 34*s, INK) + stroke([(x, h*by), (x + bx*s, h*by - 220*s)], 22*s, trunk)
    for cx, cy, r in ((-500, -1.0, 620), (300, -1.08, 700), (-100, -1.25, 640), (700, -0.92, 480), (-850, -0.86, 420)):
        o += shape(ellipse_pts(x + cx*s, h*cy, r*s, r*0.7*s, 18), col, 6*s + 1, INK, 0.5, 2)
        o += fill(ellipse_pts(x + cx*s - 90*s, h*cy - 120*s, r*0.55*s, r*0.3*s, 14), "#6ab04a", 0.3, opacity=0.6)
    for hx, hy in hives: o += hive(x + hx*s, h*hy, 0.5*s)
    return o

def bush(key="bu", pal=JUNGLE, smokey=False):
    out = [sky(key + "_sky", pal, 9000, sun=(1400, -2600, 360, "#fff0b0"), clouds=True, horizon=-300)]
    z = 6000; o = ""; seed(key + "f")
    for i in range(26): o += shape(ellipse_pts(-8000 + i*640, -500 - R(0, 600), R(500, 800), R(400, 600), 16), "#5a9a6a", 6, INK, 0.3, 1)
    o += fill([(-9000, -1600), (9000, -1600), (9000, 300), (-9000, 300)], "#d8f0d0", 0.3, opacity=0.35)
    o += sshape([(-9000, -200), (9000, -200), (9000, 300), (-9000, 300)], "#7aa85a", 5)
    out.append(L(key + "_far", o, (-9200, -2400, 18400, 2800), z, dy=-800))
    z = 3200; o = ""
    for x, h, hv in ((-3600, 2600, ((-500, -0.75),)), (-1200, 2900, ((520, -0.7), (-480, -0.78))), (1400, 2700, ((-520, -0.72),)), (3800, 3000, ((480, -0.7),))):
        o += tree(x, h, 1.0, hv, "#3a8a3a")
    for x in range(-5200, 5400, 700): o += shape([(x - 260, 60), (x, -R(200, 380)), (x + 260, 60)], "#2a6a2a", 5, INK, 0.4, 1)
    o = sshape([(-6000, -20), (6000, -20), (6000, 1500), (-6000, 1500)], "#8a9a4a", 4) + o
    if smokey:
        for sx in (-2400, 600, 2800): o += "".join(f'<circle cx="{sx + k*120}" cy="{-300 - k*150}" r="{220 + k*90}" fill="#e8e4d8" opacity="{0.5 - k*0.07:.2f}"/>' for k in range(5))
    out.append(L(key + "_trees", o, (-6100, -4400, 12200, 6000), z, dy=-150))
    z = 1250; o = shape([(-6000, -10), (6000, -10), (6000, 3500), (-6000, 3500)], "#8a7a3a", 6, INK, 0.3, 2); seed(key + "g")
    for i in range(80): x = R(-3400, 3400); y = R(20, 1300); o += stroke([(x, y), (x + R(-30, 30), y - R(40, 110))], 6, "#4a6a1a", opacity=0.85)
    for i in range(6): x = R(-3000, 3000); y = R(200, 1200); o += shape(ellipse_pts(x, y, R(80, 160), R(24, 44), 10), "#6a5a2a", 3, INK, 0.3, 1)
    out.append(L(key + "_ground", o, (-6000, -40, 12000, 3500), z))
    out.append(L(key + "_under", rect(-4000, 300, 8000, 5000, "#8a7a3a"), (-4000, 300, 8000, 5000), 1150))
    return out

def fg_leaves(z=700, key="fgl", side=1):
    o = ""
    for k in range(6):
        a = -0.6 + k*0.25
        o += shape([(0, 0), (math.cos(a)*900*side, math.sin(a)*900), (math.cos(a + 0.12)*1300*side, math.sin(a + 0.12)*1300), (math.cos(a + 0.2)*500*side, math.sin(a + 0.2)*500)], "#2a6a2a", 6, INK, 0.5, 1)
    return L(key + str(side), o, (-1500, -1500, 3000, 3000), z)

def big_hive(z=900, key="bh"):
    o = stroke([(-300, -1400), (-260, -420)], 14, INK) + stroke([(300, -1400), (260, -420)], 14, INK)
    o += stroke([(-1600, -1450), (1600, -1380)], 140, INK) + stroke([(-1600, -1450), (1600, -1380)], 110, "#6a4a2a")
    o += hive(0, 0, 2.0)
    return L(key, o, (-1700, -1600, 3400, 2100), z)

def newsstand(z=1150, x=900):
    o = sshape([(-420, -900), (420, -900), (420, -10), (-420, -10)], "#2a4a3a", 6)
    o += sshape([(-360, -840), (360, -840), (360, -360), (-360, -360)], "#f2ead2", 5)
    o += text(0, -700, "GERMAN", 120, "#8a1e1e", font="Luckiest Guy") + text(0, -560, "BEE TRAP!", 110, INK, font="Luckiest Guy") + text(0, -430, "TANGA", 60, INK, font="Luckiest Guy")
    return L("stand_t", o, (-480, -960, 960, 980), z, dx=x)

def newspaper(z=600, title="BEE TRAP!", sub="HUNS WIRED THE HIVES", key="np"):
    o = sshape([(-700, -1000), (700, -1000), (700, 0), (-700, 0)], "#f2ead2", 8)
    o += text(0, -880, "THE DAILY NEWS", 110, INK, font="Luckiest Guy") + stroke([(-640, -840), (640, -840)], 8, INK)
    o += text(0, -700, title, 160, "#8a1e1e", font="Luckiest Guy") + text(0, -610, sub, 56, INK, font="Luckiest Guy")
    o += sshape([(-600, -560), (100, -560), (100, -80), (-600, -80)], "#d8ccb0", 4) + hive(-250, -320, 0.6)
    o += stroke([(-560, -120), (-250, -230)], 4, INK)   # 'trip wire'
    for k in range(9): o += stroke([(160, -540 + k*52), (640, -540 + k*52)], 6, "#6a6458", opacity=0.6)
    return L(key, o, (-760, -1060, 1520, 1120), z)

def maxim(x, y, s=1.0):
    o = stroke([(x - 160*s, y), (x, y - 240*s), (x + 160*s, y)], 16*s, INK) + stroke([(x, y - 240*s), (x - 40*s, y)], 16*s, INK)
    o += sshape([(x - 220*s, y - 330*s), (x + 260*s, y - 330*s), (x + 260*s, y - 230*s), (x - 220*s, y - 230*s)], "#4a5a4a", 4*s + 1)
    o += sshape([(x + 260*s, y - 300*s), (x + 420*s, y - 300*s), (x + 420*s, y - 260*s), (x + 260*s, y - 260*s)], "#2a2a2a", 3*s + 1)
    for k in range(5): o += stroke([(x - 180*s + k*80*s, y - 330*s), (x - 180*s + k*80*s, y - 230*s)], 3*s, "#2a3a2a")
    return o
def crate(x, y, w, h, lbl="303"):
    o = sshape([(x, y), (x + w, y), (x + w, y - h), (x, y - h)], "#8a6a3a", 5) + stroke([(x, y - h), (x + w, y)], 6, "#5a4020", opacity=0.6)
    return o + text(x + w/2, y - h/2 + 26, lbl, int(h*0.42), "#2a1a0a", font="Luckiest Guy")

def loot_pile(z=1200, key="loot"):
    o = ""
    for row, (n, w, h) in enumerate(((7, 420, 260), (6, 420, 260), (5, 420, 260), (3, 420, 260))):
        x0 = -n*w/2
        for k in range(n): o += crate(x0 + k*w, -row*h, w - 8, h - 8, "AMMO" if (k + row) % 2 else "303")
    for k, (mx, my) in enumerate(((-1700, 0), (-1300, -60), (1500, 0), (1900, -40), (-2200, 20), (2300, 10))): o += maxim(mx, my, 1.3)
    for k in range(5): o += maxim(-700 + k*350, -4*260, 1.0)
    return L(key, o, (-2700, -1500, 5400, 1560), z)

def flash(x, y, s=1.0):
    return shape([(x, y), (x + 260*s, y - 90*s), (x + 180*s, y - 10*s), (x + 320*s, y + 40*s), (x + 170*s, y + 50*s), (x + 230*s, y + 150*s)], "#fff0a0", 4, "#e88a20", 0.3, 1)
