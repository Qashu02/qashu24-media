import sys, math
sys.path.insert(0, "/home/claude/work")
sys.path.insert(1, "/home/claude/qashu24-media/animationsfile/pipeline3d/examples/mons_2026-12-11_parallax")
from scenes import *
from scenes_m import mons_field, smoke

NIGHTP = [(0, "#0c1030"), (0.55, "#1e2a5a"), (0.85, "#3a4a7a"), (1, "#5a5a80")]
DUSKP = [(0, "#2a2c6a"), (0.35, "#a8466a"), (0.62, "#f07a4a"), (0.82, "#f8b860"), (1, "#fbe0a0")]
DAWNP = [(0, "#3a5aa0"), (0.45, "#a8a0c8"), (0.75, "#f4b890"), (1, "#fbe0b0")]
GOLD = "#e8b83a"

# ---------------------------------------------------------------- Renault AG1 'taxi de la Marne' (side view, facing +x, ground y=0)
def taxi(night=False, tail=True, body="#8a1e24", key=""):
    o = ""
    blk = "#22222a"; brass = "#e0b040"
    # mudguards + running board
    o += sshape([(-980, -300), (980, -300), (980, -270), (-980, -270)], blk, 5)
    for wx in (-640, 640):
        o += shape([(wx - 330, -300), (wx - 300, -470), (wx, -540), (wx + 300, -470), (wx + 330, -300)], blk, 6, INK, 0.3, 1)
    # passenger cabin (landaulet), window left OPEN so passengers behind show through
    cab = [(-1020, -300), (160, -300), (160, -760), (-1020, -760)]
    o += sshape(cab, body, 7)
    o += stroke([(-1020, -560), (160, -560)], 6, "#5a1014", taper=(0, 0))
    o += sshape([(-500, -330), (-480, -330), (-480, -740), (-500, -740)], "#5a1014", 3)  # door seam
    o += circle(-440, -560, 14, brass, 2)
    # roof frame with open window hole (draw pillars + roof only)
    o += sshape([(-1040, -1300), (180, -1300), (180, -1250), (-1040, -1250)], blk, 6)        # roof
    o += sshape([(-1040, -1300), (-940, -1300), (-940, -760), (-1040, -760)], blk, 5)        # rear pillar
    o += sshape([(100, -1300), (180, -1300), (180, -760), (100, -760)], blk, 5)              # front pillar
    o += sshape([(-1080, -1260), (-1020, -1320), (-900, -1300), (-1040, -760), (-1080, -760)], "#1a1a1e", 4)  # folded leather hood
    # driver's open seat area: low door + dash + steering wheel
    o += sshape([(160, -300), (560, -300), (560, -640), (160, -640)], body, 6)
    o += sshape([(520, -300), (600, -300), (600, -900), (520, -900)], blk, 5)              # dashboard/windscreen post
    o += stroke([(560, -900), (620, -1240)], 10, "#9ab0c8", opacity=0.7)                   # windscreen glass edge
    o += stroke([(470, -760), (560, -860)], 14, INK)                                         # steering column
    o += shape(ellipse_pts(440, -770, 30, 70, 10, rot=0.4), "none", 10, INK, 0, 0) if False else stroke([(410, -700), (470, -840)], 16, "#3a2414")
    # coal-scuttle bonnet
    o += sshape([(600, -300), (1080, -300), (1120, -420), (980, -760), (600, -800)], "#2c2c34", 7)
    for k in range(6): o += stroke([(700 + k*60, -380), (680 + k*60, -700)], 4, "#4a4a56", taper=(0, 0))
    # headlamps + taximeter + flag
    o += shape(ellipse_pts(1040, -820, 70, 70, 14), brass, 5, INK, 0.3, 1) + shape(ellipse_pts(1060, -820, 46, 46, 12), "#3a3a40" if night else "#fff6d0", 3, INK, 0.2, 1)
    o += sshape([(200, -600), (320, -600), (320, -480), (200, -480)], "#3a2414", 4) + sshape([(216, -580), (304, -580), (304, -520), (216, -520)], "#f2ead2", 2)
    o += stroke([(320, -590), (330, -700)], 8, INK) + sshape([(330, -700), (430, -680), (330, -640)], "#c0242a", 3)
    o += text(-430, -620, "TAXI", 70, GOLD, font="Luckiest Guy")
    if tail:
        o += f'<circle cx="-1040" cy="-660" r="{130 if night else 0}" fill="#ff3020" opacity="0.35"/>' + shape(ellipse_pts(-1040, -660, 38, 38, 10), "#ff3a2a", 4, INK, 0.2, 1)
    # wheels (wooden artillery spokes)
    for wx in (-640, 640):
        o += f'<circle cx="{wx}" cy="-270" r="270" fill="#1a1a1e" stroke="{INK}" stroke-width="8"/><circle cx="{wx}" cy="-270" r="200" fill="#c8a060" stroke="{INK}" stroke-width="5"/>'
        for k in range(10):
            a = k*math.pi/5
            o += stroke([(wx, -270), (wx + 196*math.cos(a), -270 + 196*math.sin(a))], 14, "#8a6030", taper=(0, 0))
        o += f'<circle cx="{wx}" cy="-270" r="44" fill="{brass}" stroke="{INK}" stroke-width="5"/>'
    return o

def taxi_layer(key, z, x=0, y=0, night=False, flip=False, s=1.0, tail=True, body="#8a1e24"):
    d = L(key + ("n" if night else "d") + body[1:], taxi(night, tail, body), (-1120, -1340, 2280, 1360), z, dx=x, dy=y, flip=flip)
    d["s"] = s
    return d

def small_taxi(x, y, s, night=True, body="#5a1418"):
    o = sshape([(x - 200*s, y - 60*s), (x + 200*s, y - 60*s), (x + 220*s, y - 150*s), (x + 20*s, y - 170*s), (x - 10*s, y - 260*s), (x - 200*s, y - 260*s)], body if not night else "#14141c", 3)
    o += f'<circle cx="{x-120*s}" cy="{y-50*s}" r="{55*s}" fill="#0c0c10"/><circle cx="{x+130*s}" cy="{y-50*s}" r="{55*s}" fill="#0c0c10"/>'
    if night: o += f'<circle cx="{x-205*s}" cy="{y-130*s}" r="{40*s}" fill="#ff3020" opacity="0.5"/><circle cx="{x-205*s}" cy="{y-130*s}" r="{14*s}" fill="#ff5a3a"/>'
    return o

def poplar(x, h, col="#1a2a3a"):
    return shape([(x - 60, 0), (x - 160, -h*0.5), (x, -h), (x + 160, -h*0.5), (x + 60, 0)], col, 4, INK, 0.3, 1)

# ---------------------------------------------------------------- PARIS at night (Les Invalides, Eiffel tower, gas lamps, cobbles)
def eiffel(x, base, h, col):
    w = h*0.38
    o = shape([(x - w, base), (x - w*0.2, base - h*0.55), (x - 30, base - h), (x + 30, base - h), (x + w*0.2, base - h*0.55), (x + w, base), (x + w*0.6, base), (x, base - h*0.3), (x - w*0.6, base)], col, 5, INK, 0.2, 1)
    o += stroke([(x - w*0.55, base - h*0.25), (x + w*0.55, base - h*0.25)], 18, col) + stroke([(x - w*0.3, base - h*0.55), (x + w*0.3, base - h*0.55)], 14, col)
    return o
def dome(x, base, s, col, gold):
    o = sshape([(x - 700*s, base), (x - 700*s, base - 500*s), (x + 700*s, base - 500*s), (x + 700*s, base)], col, 5)
    o += sshape([(x - 380*s, base - 500*s), (x - 380*s, base - 900*s), (x + 380*s, base - 900*s), (x + 380*s, base - 500*s)], col, 5)
    o += shape(ellipse_pts(x, base - 900*s, 380*s, 520*s, 24), gold, 6, INK, 0.3, 1)
    o += sshape([(x - 400*s, base - 900*s), (x + 400*s, base - 900*s), (x + 400*s, base - 860*s), (x - 400*s, base - 860*s)], col, 4)
    o += sshape([(x - 30*s, base - 1420*s), (x + 30*s, base - 1420*s), (x + 20*s, base - 1700*s), (x - 20*s, base - 1700*s)], gold, 3)
    for k in range(-5, 6): o += stroke([(x + k*60*s, base - 960*s), (x + k*68*s, base - 1380*s + abs(k)*30*s)], 4, "#a8801a", opacity=0.6)
    return o
def gaslamp(x, s=1.0, lit=True):
    o = stroke([(x, 0), (x, -2300*s)], 40*s, INK) + stroke([(x, 0), (x, -2300*s)], 26*s, "#1e2a2a")
    if lit: o += f'<circle cx="{x}" cy="{-2420*s}" r="{420*s}" fill="#ffd070" opacity="0.22"/>'
    o += sshape([(x - 110*s, -2300*s), (x + 110*s, -2300*s), (x + 80*s, -2560*s), (x - 80*s, -2560*s)], "#ffe08a" if lit else "#8a8a70", 5)
    return o

def paris(night=True, key="par"):
    pal = NIGHTP if night else DAWNP
    out = [sky(key + "_sky", pal, 9000, sun=None, clouds=not night, horizon=-300)]
    if night: out.append(L(key + "_moon", '<circle cx="0" cy="0" r="420" fill="#f6eed0"/><circle cx="0" cy="0" r="900" fill="#f6eed0" opacity="0.12"/>', (-950, -950, 1900, 1900), 8800, dx=-2200, dy=-5600))
    z = 6000; o = ""; seed(key + "sky")
    o += eiffel(3200, 300, 5200, "#2a2a4a" if night else "#6a5a7a")
    o += dome(-1500, 300, 1.8, "#3a3a5a" if night else "#d8ccb8", "#c89a2a" if night else "#f0c040")
    x = -9000
    while x < 9000:
        bh = R(900, 1500); bw = R(700, 1100)
        o += sshape([(x, 300), (x, -bh), (x + bw, -bh), (x + bw, 300)], "#2a2e4e" if night else "#c8b8a8", 4)
        o += sshape([(x - 20, -bh), (x + bw + 20, -bh), (x + bw*0.8, -bh - 300), (x + bw*0.2, -bh - 300)], "#1c2038" if night else "#5a6a8a", 4)   # mansard
        for wx in range(int(x + 100), int(x + bw - 120), 220):
            o += sshape([(wx, -bh + 160), (wx + 100, -bh + 160), (wx + 100, -bh + 340), (wx, -bh + 340)], "#f2c060" if (night and R() < 0.45) else ("#1a1e34" if night else "#5a6a8a"), 2)
        x += bw + 30
    out.append(L(key + "_far", o, (-9200, -5600, 18400, 6000), z, dy=-1100))
    z = 2600; o = ""
    for x in range(-5200, 5400, 1300): o += gaslamp(x, 1.0, night)
    o += sshape([(-6000, -30), (6000, -30), (6000, 1300), (-6000, 1300)], "#3a3a52" if night else "#9a9088", 5)
    out.append(L(key + "_lamps", o, (-6100, -3100, 12200, 4500), z, dy=-200))
    z = 1250; o = sshape([(-6000, -10), (6000, -10), (6000, 3500), (-6000, 3500)], "#4a4a62" if night else "#a8a098", 6)
    o += masonry(-6000, 0, 6000, 1400, 110, 200, "#2a2a3a" if night else "#7a726a", 2.2, 0.6)
    if night:
        for k in range(8): o += f'<ellipse cx="{-3600 + k*1000}" cy="300" rx="380" ry="90" fill="#ffd070" opacity="0.12"/>'
    out.append(L(key + "_ground", o, (-6000, -40, 12000, 3540), z))
    return out

# ---------------------------------------------------------------- Gallieni's office (window on Paris, map table)
def office():
    out = paris(True, "ofw")[:3]
    z = 1900; o = ""
    o += rect(-5000, -4000, 10000, 4400, "#6a3a2a")
    o += sshape([(-4600, -3600), (4600, -3600), (4600, 300), (-4600, 300)], "#7a4632", 6)
    o += masonry(-4600, -3600, 4600, 300, 400, 900, "#5a2e20", 2.0, 0.25)
    # window hole on the left: draw frame, punch transparency with evenodd path
    wx0, wx1, wy0, wy1 = -3000, -800, -2900, -700
    o = f'<path fill-rule="evenodd" fill="#7a4632" stroke="{INK}" stroke-width="6" d="M-5000,-4000 H5000 V400 H-5000 Z M{wx0},{wy0} H{wx1} V{wy1} H{wx0} Z"/>'
    o += sshape([(wx0 - 80, wy1), (wx1 + 80, wy1), (wx1 + 80, wy1 + 90), (wx0 - 80, wy1 + 90)], "#c89a6a", 5)
    o += stroke([((wx0 + wx1)/2, wy0), ((wx0 + wx1)/2, wy1)], 30, "#3a2414", taper=(0, 0)) + stroke([(wx0, (wy0 + wy1)/2), (wx1, (wy0 + wy1)/2)], 30, "#3a2414", taper=(0, 0))
    o += sshape([(wx0 - 300, wy0 - 200), (wx0 - 60, wy0 - 200), (wx0 - 100, wy1 + 400), (wx0 - 360, wy1 + 400)], "#8a1e24", 5)    # curtain
    o += sshape([(wx1 + 60, wy0 - 200), (wx1 + 300, wy0 - 200), (wx1 + 360, wy1 + 400), (wx1 + 100, wy1 + 400)], "#8a1e24", 5)
    # tricolour flag + big wall map with arrows
    o += sshape([(600, -3000), (2600, -3000), (2600, -1300), (600, -1300)], "#f2e6c4", 6)
    o += shape([(800, -2800), (1500, -2600), (2400, -2700), (2300, -1700), (1400, -1500), (900, -1800)], "#c8d8a8", 3, INK, 0.3, 1)
    o += circle(1500, -2000, 50, "#c0242a", 4) + text(1500, -1900, "PARIS", 70, INK, font="Luckiest Guy")
    for k in range(3): o += stroke([(1000 + k*400, -2750), (1300 + k*200, -2200)], 26, "#2a2a2a") + shape([(1300 + k*200 - 50, -2230), (1300 + k*200 + 60, -2240), (1300 + k*200, -2120)], "#2a2a2a", 3, INK, 0.2, 1)
    o += stroke([(3300, -3300), (3300, -1000)], 20, INK)
    for k, c in enumerate(("#2a3a8a", "#fbf6ea", "#c0242a")): o += sshape([(3300 + k*300, -3300), (3600 + k*300, -3300), (3600 + k*300, -2500), (3300 + k*300, -2500)], c, 4)
    out.append(L("off_wall", o, (-5000, -4000, 10000, 4400), z))
    z = 1250; o = sshape([(-6000, -10), (6000, -10), (6000, 3500), (-6000, 3500)], "#9a5a3a", 6) + planks(-6000, -10, 6000, 1400, 14, True, "#6a3a20", 3, 0.6)
    out.append(L("off_floor", o, (-6000, -40, 12000, 3540), z))
    return out

def desk(z=1000, x=0):
    o = sshape([(-900, -560), (900, -560), (900, -480), (-900, -480)], "#6a3a1e", 6)
    o += sshape([(-860, -480), (-760, -480), (-760, 0), (-860, 0)], "#5a3018", 5) + sshape([(760, -480), (860, -480), (860, 0), (760, 0)], "#5a3018", 5)
    o += sshape([(-700, -620), (500, -640), (560, -566), (-740, -566)], "#f2e6c4", 4)  # map on desk
    o += sshape([(560, -700), (700, -700), (700, -566), (560, -566)], "#2a2a2a", 4) + shape(ellipse_pts(630, -720, 60, 20, 10), "#2a2a2a", 3, INK, 0.2, 1)  # telephone
    o += stroke([(630, -700), (600, -900)], 10, INK) + shape(ellipse_pts(600, -910, 50, 24, 10), "#2a2a2a", 3, INK, 0.2, 1)
    return L("desk", o, (-950, -980, 1900, 1000), z, dx=x)

# ---------------------------------------------------------------- top-down war map (camera looks straight down at a table)
def warmap(key="wm"):
    o = rect(-4000, -6000, 8000, 9000, "#6a3a1e")
    o += sshape([(-1500, -2800), (1500, -2800), (1500, 1400), (-1500, 1400)], "#f2e6c4", 10)
    o += shape([(-1300, -2600), (1300, -2700), (1350, 1200), (-1250, 1250)], "#d8e4b8", 3, INK, 0.3, 1)
    o += stroke([(-1300, -400), (-600, -300), (0, -500), (700, -350), (1350, -450)], 30, "#4a7ac8")   # the Marne
    o += text(900, -560, "MARNE", 90, "#2a4a8a", font="Luckiest Guy")
    o += stroke([(-1200, 600), (-400, 700), (300, 560), (1300, 700)], 24, "#4a7ac8") + text(-700, 820, "SEINE", 70, "#2a4a8a", font="Luckiest Guy")
    o += circle(-200, 650, 110, "#c0242a", 6) + text(-200, 400, "PARIS", 120, INK, font="Luckiest Guy")
    for k in range(5): o += circle(-1000 + k*500, -2300 + (k % 2)*150, 34, "#2a2a2a", 3)
    o += text(0, -2450, "GERMAN ARMY", 110, "#3a3a3a", font="Luckiest Guy")
    o += stroke([(-200, 500), (-200, -380)], 16, "#c0242a", opacity=0.8) + text(150, 40, "50 km", 110, "#c0242a", font="Luckiest Guy")
    o += circle(-1300, -2700, 30, GOLD, 3) + circle(1350, 1200, 30, GOLD, 3)
    return [L(key, o, (-4000, -6000, 8000, 9000), 2000)]

def map_arrows(t, key="ma"):
    o = ""
    for k in range(3):
        x0 = -900 + k*800; y0 = -2200; y1 = y0 + (1500 + k*120)*t
        o += stroke([(x0, y0), ((x0 - 200)*0.6, y1)], 70, "#3a3a3a", opacity=0.9)
        o += shape([((x0 - 200)*0.6 - 110, y1 - 30), ((x0 - 200)*0.6 + 110, y1 - 30), ((x0 - 200)*0.6, y1 + 150)], "#3a3a3a", 4, INK, 0.2, 1)
    return L(f"{key}{int(t*40)}", o, (-1500, -2400, 3000, 2600), 1990)

# ---------------------------------------------------------------- night country road with poplars + convoy of tail lights
def road(key="rd", pal=NIGHTP, night=True):
    out = [sky(key + "_sky", pal, 9000, sun=None if night else (1200, -2400, 380, "#ffe0a0"), clouds=not night, horizon=-300)]
    if night: out.append(L(key + "_moon", '<circle cx="0" cy="0" r="520" fill="#f6eed0"/><circle cx="0" cy="0" r="1100" fill="#f6eed0" opacity="0.12"/>', (-1150, -1150, 2300, 2300), 8800, dx=1600, dy=-4200))
    z = 6000; o = shape([(-9000, 300), (-5000, -500), (-1000, -200), (3000, -700), (9000, -100), (9000, 400), (-9000, 400)], "#1a2440" if night else "#5a7a4a", 6, INK, 0.3, 1)
    for x in range(-8600, 8600, 900): o += poplar(x, 1200, "#141c34" if night else "#3a6a3a")
    out.append(L(key + "_far", o, (-9200, -1600, 18400, 2100), z, dy=-900))
    z = 3200; o = sshape([(-7000, -40), (7000, -40), (7000, 1400), (-7000, 1400)], "#2a3048" if night else "#7a8a4a", 4)
    o += sshape([(-7000, -40), (7000, -40), (7000, 160), (-7000, 160)], "#4a4a5a" if night else "#c8b088", 3)   # road
    for k in range(9): o += small_taxi(-5600 + k*1300, 40, 1.0, night)
    for x in range(-6800, 7000, 800): o += poplar(x, 2600, "#18223c" if night else "#2a5a2a")
    out.append(L(key + "_mid", o, (-7100, -2700, 14200, 4200), z, dy=-300))
    z = 1250; o = sshape([(-6000, -10), (6000, -10), (6000, 3500), (-6000, 3500)], "#3a3a4c" if night else "#b8a078", 6)
    seed(key + "ruts")
    for k in range(10): o += stroke([(R(-5000, 4000), R(60, 1200)), (R(-5000, 5000), R(60, 1200))], 6, "#2a2a38" if night else "#8a7450", opacity=0.6)
    out.append(L(key + "_ground", o, (-6000, -40, 12000, 3540), z))
    return out

def silhouette_ridge(key="sil"):
    """big moon + convoy silhouettes on a ridge (silhouette shot)"""
    out = [sky(key + "_sky", NIGHTP, 9000, sun=None, clouds=False, horizon=-300)]
    out.append(L(key + "_moon", '<circle cx="0" cy="0" r="1500" fill="#f6eed0"/><circle cx="0" cy="0" r="2300" fill="#f6eed0" opacity="0.15"/>', (-2400, -2400, 4800, 4800), 8000, dy=-900))
    z = 4000; o = shape([(-7000, 0), (-3000, -300), (0, -380), (3000, -300), (7000, 0), (7000, 2200), (-7000, 2200)], "#0a0c18", 4, INK, 0.2, 1)
    for x in (-5200, -3900, 4200, 5600): o += poplar(x, 2400, "#0a0c18")
    out.append(L(key + "_ridge", o, (-7100, -2700, 14200, 5000), z, dy=-200))
    return out

def meter_big(val, z=600, key="mb"):
    """huge brass taximeter insert, val = francs displayed"""
    o = sshape([(-600, -1100), (600, -1100), (600, 0), (-600, 0)], "#3a2414", 10)
    o += sshape([(-520, -1020), (520, -1020), (520, -80), (-520, -80)], "#c8a050", 6)
    o += text(0, -880, "TAXIMÈTRE", 90, "#3a2414", font="Luckiest Guy")
    o += sshape([(-420, -800), (420, -800), (420, -440), (-420, -440)], "#f2ead2", 6)
    o += text(0, -510, val, 260, "#1a0d08", font="Luckiest Guy")
    o += text(0, -250, "FRANCS", 110, "#8a1e1e", font="Luckiest Guy")
    o += stroke([(600, -1000), (600, -1500)], 30, INK) + sshape([(600, -1500), (950, -1420), (600, -1320)], "#c0242a", 6)
    return L(f"{key}_{val}", o, (-700, -1560, 1700, 1600), z)

def moneybags(z=1150, key="cash", n=7):
    o = ""
    seed("cash")
    for k in range(n):
        x = -1400 + k*460 + R(-40, 40); s = R(0.85, 1.15)
        o += shape([(x - 200*s, 0), (x - 230*s, -260*s), (x - 120*s, -420*s), (x - 60*s, -470*s), (x + 60*s, -470*s), (x + 120*s, -420*s), (x + 230*s, -260*s), (x + 200*s, 0)], "#c8b07a", 5, INK, 0.4, 1)
        o += stroke([(x - 70*s, -450*s), (x + 70*s, -450*s)], 14, "#6a4a2a") + text(x, -170*s, "F", int(170*s), "#2a6a2a", font="Luckiest Guy")
    for k in range(14): o += shape(ellipse_pts(-1500 + k*230, 30, 70, 22, 10), GOLD, 3, INK, 0.2, 1)
    return L(key, o, (-1800, -600, 3600, 700), z)

def poster(z=700, key="pst"):
    o = sshape([(-650, -1100), (650, -1100), (650, 0), (-650, 0)], "#f2ead2", 8)
    o += text(0, -940, "LE MATIN", 110, INK, font="Luckiest Guy") + stroke([(-600, -890), (600, -890)], 8, INK)
    o += text(0, -730, "MIRACLE", 190, "#8a1e1e", font="Luckiest Guy") + text(0, -590, "DE LA MARNE!", 100, INK, font="Luckiest Guy")
    o += sshape([(-560, -520), (560, -520), (560, -80), (-560, -80)], "#d8ccb0", 4)
    for k in range(3): o += small_taxi(-340 + k*340, -160, 0.75, False, "#8a1e24")
    return L(key, o, (-720, -1160, 1440, 1220), z)
