import sys, math
sys.path.insert(0, "/home/claude/work")
from scenes import *

DUSK = [(0, "#2a2448"), (0.35, "#8a3a4a"), (0.62, "#e0603a"), (0.82, "#f4a050"), (1, "#f8d080")]
NIGHT = [(0, "#0a0e24"), (0.6, "#1a2448"), (1, "#34406a")]
LON = [(0, "#4a4a6a"), (0.6, "#a88a8a"), (1, "#e8c0a0")]

def smoke(x, y, s, col="#3a2a30", op=0.55):
    o = ""
    for k in range(6):
        o += f'<circle cx="{x + k*40*s:.0f}" cy="{y - k*260*s:.0f}" r="{(120 + k*70)*s:.0f}" fill="{col}" opacity="{op*(1 - k*0.12):.2f}"/>'
    return o

def mons_field(night=False):
    pal = NIGHT if night else DUSK
    out = [sky("mons_sky" + ("n" if night else "d"), pal, 9000, sun=None if night else (-1500, -2300, 460, "#ffb070"), clouds=not night, horizon=-300)]
    if night:
        out.append(L("moon", '<circle cx="1800" cy="-5200" r="420" fill="#f4eccc"/>' + '<circle cx="1950" cy="-5300" r="380" fill="#1a2448" opacity="0.0"/>', (1300, -5700, 1000, 1000), 8800))
    z = 5600; o = ""; seed("monsfar")
    # slag heaps (Mons coal country) + town with belfry
    for cx, hh in ((-5200, 1500), (-3600, 1100), (4200, 1700)):
        o += shape([(cx - hh*1.3, 300), (cx, -hh), (cx + hh*1.3, 300)], "#3a2a34" if not night else "#141a30", 7, INK, 0.3, 1)
    for x in range(-2400, 2600, 300):
        h = R(400, 900)
        o += sshape([(x, 300), (x, -h), (x + 140, -h - 200), (x + 280, -h), (x + 280, 300)], "#5a3a40" if not night else "#1c2240", 5)
    o += sshape([(300, 300), (300, -1900), (420, -2300), (540, -1900), (540, 300)], "#6a4048" if not night else "#222a4a", 6)   # belfry
    o += sshape([(380, -1700), (460, -1700), (460, -1500), (380, -1500)], "#f4c060" if not night else "#f4e08a", 3)
    if not night:
        o += smoke(-1500, -600, 2.2) + smoke(2200, -300, 1.8)
        o += fill([(-7000, -500), (7000, -500), (7000, 300), (-7000, 300)], "#e08060", 0.3, opacity=0.25)
    out.append(L("mons_town" + ("n" if night else "d"), o, (-7200, -3200, 14400, 3600), z, dy=-1700))
    z = 2800; o = ""
    o += shape([(-6000, -80), (-2000, -240), (2000, -160), (6000, -260), (6000, 1200), (-6000, 1200)], "#5a6a2a" if not night else "#1a2a20", 6, INK, 0.4, 2)
    o += sshape([(-6000, 120), (6000, 60), (6000, 300), (-6000, 340)], "#4a6a9a" if not night else "#2a3a6a", 4)   # canal
    for x in range(-5600, 6000, 700): o += stroke([(x, -60), (x + 30, -260)], 16, "#4a3020") + stroke([(x, -200), (x + 700, -220)], 6, "#4a3020", opacity=0.7)
    if not night:
        o += shape([(1500, -150), (1700, -500), (1900, -150)], "#c8a040", 5, INK, 0.4, 1) + smoke(1700, -500, 1.2, "#2a2028", 0.5)
    out.append(L("mons_mid" + ("n" if night else "d"), o, (-6100, -800, 12200, 2100), z, dy=-500))
    z = 1250; o = shape([(-3500, -10), (3500, -10), (3500, 1400), (-3500, 1400)], "#6a5a30" if not night else "#20281c", 6, INK, 0.3, 2)
    seed("monsg")
    for i in range(60):
        x = R(-3400, 3400); y = R(20, 1300); o += stroke([(x, y), (x + R(-30, 30), y - R(30, 80))], 4, "#3a4a1a" if not night else "#10180e", opacity=0.8)
    for i in range(10):
        x = R(-3000, 3000); y = R(200, 1200); o += shape(ellipse_pts(x, y, R(60, 140), R(20, 40), 10), "#4a3a20" if not night else "#141410", 3, INK, 0.3, 1)
    out.append(L("mons_ground" + ("n" if night else "d"), o, (-3600, -40, 7200, 1460), z))
    return out

def sandbags(z=750, key="sb"):
    o = ""
    for row in range(3):
        for k in range(9):
            x = -1600 + k*360 + (180 if row % 2 else 0); y = -row*150
            o += shape([(x - 170, y), (x - 180, y - 70), (x - 150, y - 140), (x + 150, y - 140), (x + 180, y - 70), (x + 170, y)], "#b8a070", 5, INK, 0.5, 1)
    return L(key, o, (-1900, -320, 3800, 360), z)

def office():
    out = []; z = 1800; o = ""
    o += grad("ow", [(0, "#3a4a3a"), (1, "#6a7a5a")]) + rect(-3600, -5200, 7200, 5400, "url(#ow)")
    o += sshape([(-3600, -1100), (3600, -1100), (3600, 200), (-3600, 200)], "#5a3a24", 5) + planks(-3600, -1100, 3600, 200, 14, True, "#3a2414", 3, 0.5)
    # window with London at dusk + St Paul's dome
    o += sshape([(-2300, -3200), (-700, -3200), (-700, -1400), (-2300, -1400)], "#e8b878", 12)
    o += grad("lw", [(0, "#4a4a7a"), (1, "#e8a880")]) + rect(-2250, -3150, 1500, 1700, "url(#lw)")
    o += sshape([(-2250, -1450), (-2250, -1800), (-2100, -1800), (-2100, -1950), (-1900, -1950), (-1900, -1700), (-1700, -1700), (-1700, -2000), (-1500, -2000), (-1500, -1450)], "#3a3048", 3)
    o += shape([(-1400, -1450), (-1400, -1950), (-1300, -2250), (-1200, -2330), (-1100, -2250), (-1000, -1950), (-1000, -1450)], "#4a4058", 3, INK, 0.3, 1) + stroke([(-1200, -2330), (-1200, -2480)], 10, "#4a4058")
    o += stroke([(-1500, -3200), (-1500, -1400)], 14, "#e8b878", taper=(0, 0)) + stroke([(-2300, -2300), (-700, -2300)], 14, "#e8b878", taper=(0, 0))
    # clock + shelves of papers + hanging green lamp
    o += shape(ellipse_pts(1200, -2700, 220, 220, 20), "#f2e6c8", 8, INK, 0.3, 1) + stroke([(1200, -2700), (1200, -2860)], 10, INK) + stroke([(1200, -2700), (1310, -2650)], 10, INK)
    for y in (-2000, -1600):
        o += sshape([(500, y), (2600, y), (2600, y + 40), (500, y + 40)], "#5a3a24", 4)
        for k in range(10): o += sshape([(560 + k*200, y), (720 + k*200, y), (720 + k*200, y - 140 - (k % 3)*30), (560 + k*200, y - 140 - (k % 3)*30)], "#e8dcc0", 3)
    out.append(L("off_wall", o, (-3700, -5300, 7400, 5600), z))
    out.append(L("off_floor", sshape([(-3200, 0), (3200, 0), (3200, 1500), (-3200, 1500)], "#4a2a1a", 6) + planks(-3200, 0, 3200, 1500, 8, False, "#2a1a10", 3, 0.5), (-3300, -40, 6600, 1560), 1300))
    return out

def desk(z=1050):
    o = sshape([(-1000, -470), (1000, -470), (1060, -400), (-1060, -400)], "#7a4a2a", 7)
    o += sshape([(-1040, -400), (1040, -400), (1000, -10), (-1000, -10)], "#5a3418", 6)
    for x in (-600, 600): o += sshape([(x - 260, -380), (x + 260, -380), (x + 260, -250), (x - 260, -250)], "#4a2a14", 4) + circle(x, -315, 18, "#c9a050", 3)
    # typewriter + lamp + paper stack
    o += sshape([(300, -470), (800, -470), (760, -590), (340, -590)], "#2a2a2e", 5) + sshape([(380, -590), (720, -590), (700, -730), (400, -730)], "#f2ead2", 4)
    for k in range(3): o += stroke([(420, -700 + k*36), (680, -700 + k*36)], 3, "#6a6458", opacity=0.7)
    o += stroke([(-800, -520), (-800, -880), (-640, -960)], 14, "#2a2a2e") + shape([(-720, -1000), (-500, -1000), (-440, -880), (-780, -880)], "#2a7a4a", 5, INK, 0.3, 1)
    o += rgrad("dl", [(0, "#fff0b0"), (1, "#fff0b000")]) + '<circle cx="-610" cy="-700" r="500" fill="url(#dl)" opacity="0.6"/>'
    return L("desk", o, (-1100, -1100, 2200, 1120), z)

def newspaper(z=600, title="THE BOWMEN", sub="by ARTHUR MACHEN"):
    o = sshape([(-700, -1000), (700, -1000), (700, 0), (-700, 0)], "#f2ead2", 8)
    o += text(0, -880, "THE EVENING NEWS", 110, INK, font="Luckiest Guy") + stroke([(-640, -840), (640, -840)], 8, INK)
    o += text(0, -700, title, 150, "#8a1e1e", font="Luckiest Guy") + text(0, -610, sub, 60, INK, font="Luckiest Guy")
    o += sshape([(-600, -560), (100, -560), (100, -80), (-600, -80)], "#d8ccb0", 4)
    # tiny drawing: glowing archers
    for k in range(4):
        x = -520 + k*160
        o += circle(x, -400, 34, "#e8f4ff", 3) + stroke([(x, -366), (x, -200)], 14, "#c8e0f0") + stroke([(x + 50, -460), (x + 70, -300), (x + 50, -160)], 6, INK)
    for k in range(9): o += stroke([(160, -540 + k*52), (640, -540 + k*52)], 6, "#6a6458", opacity=0.6)
    return L("news_" + title.replace(" ", "")[:10], o, (-760, -1060, 1520, 1120), z)

def church():
    out = []; z = 1900; o = ""
    o += grad("cs", [(0, "#4a4458"), (1, "#8a8090")]) + rect(-3800, -5600, 7600, 5800, "url(#cs)")
    o += masonry(-3800, -5600, 3800, 200, 120, 260, "#3a3448", 2.4, 0.4)
    for cx in (-2300, 0, 2300):   # stained glass windows (gothic arches)
        w = 520 if cx else 700; top = -4800 if cx else -5200
        o += sshape([(cx - w, -1500), (cx - w, top + 900), (cx - w*0.6, top + 300), (cx, top), (cx + w*0.6, top + 300), (cx + w, top + 900), (cx + w, -1500)], "#3a3448", 14)
        cols = ["#d8303a", "#2a6ad0", "#f2c040", "#3aa04a", "#a040c0", "#e87a2a"]
        rr = __import__("random").Random(cx)
        y0 = top + 900; y1 = -1550; dd = 150
        yy = y0
        while yy < y1:
            xx = cx - w + (dd if int((yy - y0)/dd) % 2 else 0)
            while xx < cx + w:
                o += sshape([(xx, yy), (xx + dd, yy + dd), (xx, yy + 2*dd), (xx - dd, yy + dd)], cols[rr.randrange(6)], 7, "#1a1424")
                xx += 2*dd
            yy += dd
        o += shape(ellipse_pts(cx, top + 520, w*0.5, w*0.5, 20), "#f2c040", 10, "#1a1424", 0.2, 1) + shape(ellipse_pts(cx, top + 520, w*0.25, w*0.25, 14), "#d8303a", 8, "#1a1424", 0.2, 1)
        o += sshape([(cx - w - 40, -1550), (cx + w + 40, -1550), (cx + w + 40, -1400), (cx - w - 40, -1400)], "#3a3448", 4)
        o += rgrad("cg" + str(cx), [(0, "#fff4c0"), (1, "#fff4c000")]) + f'<circle cx="{cx}" cy="-3000" r="{w*2.2}" fill="url(#cg{cx})" opacity="0.35"/>'
    for cx in (-3400, -1150, 1150, 3400): o += sshape([(cx - 140, 200), (cx - 140, -5600), (cx + 140, -5600), (cx + 140, 200)], "#5a5468", 6)
    out.append(L("ch_wall", o, (-3900, -5700, 7800, 6000), z))
    out.append(L("ch_floor", sshape([(-3200, 0), (3200, 0), (3200, 1500), (-3200, 1500)], "#6a5a5a", 6) + masonry(-3200, 0, 3200, 1500, 150, 300, "#4a3a3a", 2.4, 0.5), (-3300, -40, 6600, 1560), 1300))
    return out

def pulpit(z=1050):
    o = sshape([(-420, -700), (420, -700), (360, -10), (-360, -10)], "#7a4a2a", 7) + sshape([(-470, -760), (470, -760), (470, -690), (-470, -690)], "#5a3418", 6)
    o += sshape([(-200, -600), (200, -600), (200, -200), (-200, -200)], "#a8303a", 4) + stroke([(0, -560), (0, -240)], 12, "#f2c040") + stroke([(-110, -460), (110, -460)], 12, "#f2c040")
    return L("pulpit", o, (-520, -800, 1040, 820), z)

def pews(z=800, key="pews"):
    o = ""
    for k in range(5):
        x = -2200 + k*1100
        o += sshape([(x - 480, -420), (x + 480, -420), (x + 480, -340), (x - 480, -340)], "#6a3a1e", 5) + sshape([(x - 480, -340), (x + 480, -340), (x + 460, 0), (x - 460, 0)], "#5a3018", 5)
    return L(key, o, (-2800, -480, 5600, 500), z)

def street():
    out = [sky("lon_sky", LON, 9000, clouds=True, horizon=-300)]
    z = 3000; o = ""; seed("lonst")
    x = -5200
    while x < 5200:
        bw = R(900, 1400); bh = R(2600, 3600); col = ["#8a4a3a", "#6a5a6a", "#9a6a4a", "#5a4a5a"][int(R(0, 4))]
        o += sshape([(x, 300), (x, -bh), (x + bw, -bh), (x + bw, 300)], col, 7)
        o += sshape([(x - 30, -bh), (x + bw + 30, -bh), (x + bw + 30, -bh - 80), (x - 30, -bh - 80)], "#3a2a2a", 5)
        for wy in range(int(-bh + 300), -600, 520):
            for wx in range(int(x + 140), int(x + bw - 200), 330):
                o += sshape([(wx, wy), (wx + 170, wy), (wx + 170, wy + 300), (wx, wy + 300)], "#f2d488" if R() < 0.35 else "#2a2a3a", 3)
        o += sshape([(x + 60, -520), (x + bw - 60, -520), (x + bw - 60, 300), (x + 60, 300)], "#3a2a2a", 4)   # shopfront
        x += bw + 20
    out.append(L("lon_build", o, (-5400, -4000, 10800, 4400), z, dy=-300))
    z = 1250; o = sshape([(-3500, -10), (3500, -10), (3500, 1400), (-3500, 1400)], "#7a7480", 6) + masonry(-3500, 0, 3500, 1400, 120, 240, "#5a5462", 2.2, 0.5)
    out.append(L("lon_ground", o, (-3600, -40, 7200, 1460), z))
    return out

def newsstand(z=1150, x=900):
    o = sshape([(-420, -900), (420, -900), (420, -10), (-420, -10)], "#2a4a3a", 6)
    o += sshape([(-360, -840), (360, -840), (360, -360), (-360, -360)], "#f2ead2", 5)
    o += text(0, -700, "ANGELS", 130, "#8a1e1e", font="Luckiest Guy") + text(0, -560, "AT MONS!", 110, INK, font="Luckiest Guy") + text(0, -430, "OFFICIAL", 60, INK, font="Luckiest Guy")
    for k in range(4): o += sshape([(-380 + k*190, -320), (-210 + k*190, -320), (-210 + k*190, -200), (-380 + k*190, -200)], "#e8dcc0", 3)
    return L("stand", o, (-480, -960, 960, 980), z, dx=x)

def lamp(z=900, x=-1200):
    o = stroke([(0, 0), (0, -2400)], 40, INK) + stroke([(0, 0), (0, -2400)], 26, "#2a3a2a") + sshape([(-120, -2400), (120, -2400), (80, -2700), (-80, -2700)], "#f2d070", 6)
    return L("lamp", o, (-200, -2760, 400, 2780), z, dx=x)

def arrows(z=1500, n=7, t=0.0, key="arr"):
    o = ""
    for k in range(n):
        x = -2400 + k*300 + t*3600; y = -1600 - k*90 + (t*3600)**1.3*0.12
        o += stroke([(x - 300, y + 60), (x, y)], 22, "#e8f8ff", opacity=0.55) + stroke([(x - 300, y + 60), (x, y)], 8, "#ffffff")
    return L(f"{key}{int(t*100)}", o, (-3000, -2600, 7000, 2000), z)
