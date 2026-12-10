"""Set builders -> lists of layers. Painted flat-graphic style."""
from sets import *

def L(key, svg, box, z, **kw):
    d = svg_layer(key, svg, box, z); d.update(kw); return d

HZ = -2400  # horizon world y at z 7000 for sea sets

def bigbox(z, wf=1.8, top=-0.75, hf=1.6):
    w = 1440*z/1000*wf; h = 2560*z/1000*hf
    return (-w/2, -h*abs(top), w, h)

# -------------------------------------------------------------- DECK (sunset at sea)
def deck(sun=True):
    out = [sky("deck_sky", SUNSET, 9000, sun=(1400, -2600, 420, "#ffd090") if sun else None, horizon=-300),
           sea("deck_sea", 0, "#3a3a78", "#1e2850", HZ*1.0, 7000)]
    # sails + masts behind
    z = 2600; seed("decksails"); o = ""
    for mx, top in ((-1500, -5200), (900, -5600)):
        o += stroke([(mx, 200), (mx, top)], 70, INK, taper=(0, 0)) + stroke([(mx, 200), (mx, top)], 52, "#8a5a32", taper=(0, 0))
        o += stroke([(mx+14, 200), (mx+14, top)], 10, "#b07a48", taper=(0, 0), opacity=0.7)
        for y1, y2, ww in ((-1700, -2700, 1100), (-2800, -3800, 950), (-3900, -4700, 800)):
            sail = [(mx-ww, y2), (mx+ww, y2), (mx+ww*1.06, (y1+y2)/2), (mx+ww*0.98, y1), (mx, y1+90), (mx-ww*0.98, y1), (mx-ww*1.04, (y1+y2)/2)]
            o += shape(sail, "#f4e2c4", 9, INK, 0.6, 2)
            o += fill([(mx-ww, y2), (mx-ww*0.25, y2), (mx-ww*0.45, y1+30), (mx-ww*0.98, y1), (mx-ww*1.04, (y1+y2)/2)], "#e0b890", 0.4, opacity=0.8)
            o += fill([(mx+ww*0.5, y2), (mx+ww, y2), (mx+ww*1.06, (y1+y2)/2), (mx+ww*0.98, y1), (mx+ww*0.6, y1+40)], "#fff0d8", 0.4, opacity=0.6)
            o += stroke([(mx-ww*1.1, y2), (mx+ww*1.1, y2)], 34, INK, taper=(0, 0)) + stroke([(mx-ww*1.1, y2), (mx+ww*1.1, y2)], 22, "#8a5a32", taper=(0, 0))
        for rx in (-2600, -2000, 2000, 2600):
            o += stroke([(mx, top+400), (mx+rx*0.6, 300)], 5, INK, opacity=0.75)
    out.append(L("deck_sails", o, (-4600, -6200, 9200, 6600), z))
    # bulwark (ship side) behind characters
    z = 1700; o = ""
    o += sshape([(-4000, -560), (4000, -560), (4000, 900), (-4000, 900)], "#7a4a2a", 7, INK, 0.4, 2)
    o += fill([(-4000, -560), (4000, -560), (4000, -470), (-4000, -470)], "#c98a4a", 0.3)
    o += stroke([(-4000, -560), (4000, -560)], 10, INK, taper=(0, 0))
    o += planks(-4000, -470, 4000, 900, 6, False, "#4a2a14", 3, 0.6)
    for x in range(-3800, 4000, 520):
        o += sshape([(x-22, -560), (x+22, -560), (x+22, 900), (x-22, 900)], "#5a3418", 4, INK, 0.3, 1)
    for x in (-2600, 1800):  # coiled rope + bucket
        o += shape(ellipse_pts(x, -330, 170, 60, 14), "#c9a46a", 5, INK, 0.4, 1) + shape(ellipse_pts(x, -380, 140, 48, 14), "#d8b47a", 4, INK, 0.4, 1)
    out.append(L("deck_bulwark", o, (-4100, -700, 8200, 1700), z))
    # deck planks floor
    z = 1250; o = ""
    o += sshape([(-3500, -10), (3500, -10), (3500, 1400), (-3500, 1400)], "#c08a54", 6, INK, 0.3, 2)
    for i in range(12):
        y = -10 + (i**1.6)*16
        o += stroke([(-3500, y), (3500, y)], 3, "#7a4a28", taper=(0, 0), opacity=0.7)
    seed("deckfl")
    for i in range(40):
        x = R(-3400, 3400); y = R(30, 1300); o += stroke([(x, y), (x+R(30, 90), y)], 2, "#8a5a32", opacity=0.5)
    out.append(L("deck_floor", o, (-3600, -40, 7200, 1460), z))
    return out

def lumber_cannon(z=900, slide=0.0):
    """lumber stack hiding a cannon; slide 0..1 moves lumber aside. barrel points at camera (big round muzzle)"""
    o = ""
    o += sshape(ellipse_pts(0, -420, 230, 230, 22), "#3a3a40", 9, INK, 0.4, 1)
    o += sshape(ellipse_pts(0, -420, 150, 150, 20), "#1a1a20", 6, INK, 0.3, 1)
    o += fill(ellipse_pts(-70, -500, 40, 30, 10), "#8a8a96", 0.3, opacity=0.6)
    o += sshape([(-330, -170), (330, -170), (300, 0), (-300, 0)], "#6a3a1e", 7, INK, 0.4, 1)
    cannon = L(f"cannon", o, (-400, -700, 800, 720), z)
    o = ""
    for k in range(6):
        y = -720 + k*120
        o += sshape([(-700, y), (700, y), (700, y+110), (-700, y+110)], "#d8a060" if k % 2 else "#cc9454", 5, INK, 0.3, 1)
        o += stroke([(-650, y+40), (650, y+44)], 2.4, "#8a5a32", opacity=0.6)
        o += sshape(ellipse_pts(-700, y+55, 22, 52, 10), "#e8bc80", 3.4, INK, 0.2, 1)
    lumber = L("lumber", o, (-760, -760, 1520, 780), z-60, dx=slide*1500)
    return [cannon, lumber]

def norway_flag(z=2000, x=600, y=-1500, wave=0.0):
    o = stroke([(0, 0), (0, 900)], 26, INK) + stroke([(0, 0), (0, 900)], 16, "#c8a060")
    o += sshape([(0, 0), (700, 40), (690, 460), (0, 430)], "#c8302a", 7, INK, 0.3, 1)
    o += fill([(170, 6), (270, 12), (270, 448), (170, 442)], "#fbf6ea", 0.2) + fill([(0, 170), (696, 205), (694, 275), (0, 245)], "#fbf6ea", 0.2)
    o += fill([(200, 8), (240, 10), (240, 446), (200, 444)], "#243a8a", 0.2) + fill([(0, 195), (696, 228), (694, 252), (0, 220)], "#243a8a", 0.2)
    return L(f"norflag", o, (-40, -40, 800, 980), z, dx=x, dy=y)

# -------------------------------------------------------------- HARBOR 1916 (Hamburg dawn)
def harbor():
    out = [sky("harb_sky", DAWN, 9000, sun=(-1600, -2300, 380, "#f4c8a0"), horizon=-300)]
    z = 5200; o = ""; seed("harbw")
    x = -7000
    while x < 7000:
        bw = R(700, 1300); bh = R(1400, 2600); col = ["#a8524a", "#8e4a48", "#b06450", "#7a5a6a"][int(R(0, 4))]
        o += sshape([(x, -bh), (x+bw/2, -bh-R(300, 600)), (x+bw, -bh), (x+bw, 400), (x, 400)], col, 8, INK, 0.4, 2)
        o += fill([(x, -bh), (x+bw/2, -bh-450), (x+bw*0.5, 400), (x, 400)], "#000", 0.3, opacity=0.12)
        for wy in range(int(-bh+250), 0, 360):
            for wx in range(int(x+120), int(x+bw-120), 230):
                o += sshape([(wx, wy), (wx+110, wy), (wx+110, wy+170), (wx, wy+170)], "#f2d488" if R() < 0.3 else "#3a2a3a", 3, INK, 0.2, 1)
        x += bw + R(40, 200)
    for cx in (-3200, 2600):  # cranes
        o += stroke([(cx, 400), (cx, -3600)], 60, INK) + stroke([(cx, -3500), (cx+1800, -3000)], 50, INK) + stroke([(cx+1500, -3080), (cx+1500, -1700)], 8, INK)
    o += fill([(-7200, -400), (7200, -400), (7200, 400), (-7200, 400)], "#b8a8c8", 0.3, opacity=0.35)   # haze
    out.append(L("harb_town", o, (-7400, -4400, 14800, 4900), z))
    out.append(L("harb_water", grad("hw", [(0, "#5a6a98"), (1, "#2a3460")]) + rect(-6000, 0, 12000, 3000, "url(#hw)") +
                 "".join(stroke([(x, y), (x+260, y)], 6, "#c8c0e0", opacity=0.4) for x, y in [(-4000+i*530 % 8000, 200+i*97 % 2500) for i in range(40)]),
                 (-6000, 0, 12000, 3000), 4200, dy=300))
    out.append(L("harb_ship", sailing_ship(1.0, sails=False, flag="ger", lumber=False), (-1700, -2300, 3800, 2400), 2600, dx=200, dy=380))
    z = 1200; o = ""
    o += sshape([(-3000, -10), (3000, -10), (3000, 1500), (-3000, 1500)], "#8a8494", 6, INK, 0.3, 2)
    o += masonry(-3000, 0, 3000, 1500, 90, 200, "#5a5462", 2.4, 0.55)
    o += stroke([(-3000, -10), (3000, -10)], 14, "#5a5462", taper=(0, 0))
    out.append(L("harb_quay", o, (-3100, -40, 6200, 1560), z))
    o = ""
    for bx in (-900, 1100):
        o += sshape([(bx-120, -300), (bx+120, -300), (bx+140, 0), (bx-140, 0)], "#2a2a32", 6, INK, 0.3, 1) + shape(ellipse_pts(bx, -300, 150, 50, 12), "#3a3a44", 5, INK, 0.3, 1)
    o += sshape([(300, -500), (900, -500), (900, 0), (300, 0)], "#b07a44", 6, INK, 0.3, 1) + planks(300, -500, 900, 0, 4, False, "#6a4220", 3, 0.6)
    out.append(L("harb_fg", o, (-1200, -560, 2300, 600), 800))
    return out

# -------------------------------------------------------------- OPEN SEA (warship / ships)
def opensea(pal=SUNSET, sun=True):
    out = [sky("sea_sky" + ("s" if pal is SUNSET else "d"), pal, 9000, sun=(1800, -2700, 420, "#ffd090") if sun else None, horizon=-300),
           sea("sea_sea" + ("s" if pal is SUNSET else "d"), 0, "#3a3a78" if pal is SUNSET else "#2a7ab0", "#1e2850" if pal is SUNSET else "#1a4a80", HZ, 7000)]
    return out

def waves_fg(key, z=700, col="#2a3468", crest="#6a7ab8"):
    seed(key); o = ""
    pts = [(-3000, 400)] + [(-3000 + i*150, -60 + 60*math.sin(i*0.9) + R(-20, 20)) for i in range(41)] + [(3000, 400)]
    o += shape(pts, col, 6, INK, 0.5, 2)
    for i in range(0, 40, 3): o += stroke([(-3000+i*150, -50+60*math.sin(i*0.9)), (-2900+i*150, -70+60*math.sin(i*0.9))], 8, crest, opacity=0.8)
    return L(key, o, (-3100, -200, 6200, 700), z)

# -------------------------------------------------------------- CABIN
def cabin():
    out = []; z = 1800; o = ""
    o += grad("cw", [(0, "#7a3a28"), (1, "#b0643a")]) + rect(-3500, -5200, 7000, 5400, "url(#cw)")
    o += planks(-3500, -5200, 3500, 200, 16, True, "#4a2014", 3, 0.5)
    o += sshape([(-3500, -900), (3500, -900), (3500, -820), (-3500, -820)], "#5a2a18", 5, INK, 0.3, 1)
    o += shape(ellipse_pts(-1300, -1900, 330, 330, 24), "#c9a050", 10, INK, 0.3, 1)   # porthole
    o += grad("ph", [(0, "#f4a070"), (0.5, "#f8c890"), (0.52, "#3a4a88"), (1, "#22305e")]) + f'<circle cx="-1300" cy="-1900" r="250" fill="url(#ph)" stroke="{INK}" stroke-width="6"/>'
    o += sshape([(500, -2500), (1400, -2500), (1400, -1700), (500, -1700)], "#e8c070", 10, INK, 0.3, 1)   # painting: a ship
    o += fill([(560, -2440), (1340, -2440), (1340, -1760), (560, -1760)], "#7aa0c8", 0.2) + fill([(560, -1960), (1340, -1960), (1340, -1760), (560, -1760)], "#2a4a7a", 0.2)
    o += sshape([(780, -1960), (1150, -1960), (1100, -1880), (820, -1880)], "#3a2a1a", 3, INK, 0.2, 1) + sshape([(950, -2300), (1080, -1980), (950, -1980)], "#fbf6ea", 3, INK, 0.2, 1)
    o += stroke([(2400, -3200), (2400, -2500)], 6, INK) + sshape([(2300, -2500), (2500, -2500), (2460, -2280), (2340, -2280)], "#d8a040", 5, INK, 0.3, 1)   # hanging lamp
    o += rgrad("lg", [(0, "#fff0b0"), (1, "#fff0b000")]) + '<circle cx="2400" cy="-2350" r="700" fill="url(#lg)" opacity="0.6"/>'
    out.append(L("cab_wall", o, (-3600, -5300, 7200, 5600), z))
    o = sshape([(-3200, 0), (3200, 0), (3200, 1500), (-3200, 1500)], "#6a3020", 6, INK, 0.3, 2)
    o += sshape([(-1600, 60), (1900, 60), (2300, 900), (-2000, 900)], "#a8302a", 6, INK, 0.4, 2)  # rug
    o += sshape([(-1400, 140), (1700, 140), (2000, 780), (-1750, 780)], "#d8a040", 4, INK, 0.3, 1) + sshape([(-1250, 220), (1500, 220), (1750, 700), (-1500, 700)], "#a8302a", 3, INK, 0.3, 1)
    out.append(L("cab_floor", o, (-3300, -40, 6600, 1560), 1300))
    return out

def sofa(z=1150, front=True):
    o = ""
    if not front:
        o += shape([(-900, -900), (900, -900), (980, -380), (-980, -380)], "#8a1e3a", 8, INK, 0.5, 2)
        for x in (-500, 0, 500): o += circle(x, -680, 18, "#e8b83a", 3)
        o += fill([(-900, -900), (-500, -900), (-560, -380), (-980, -380)], "#5a1028", 0.3, opacity=0.6)
        return L("sofa_back", o, (-1100, -1000, 2200, 700), z+40)
    o += shape([(-1050, -420), (1050, -420), (1050, -120), (-1050, -120)], "#a82848", 8, INK, 0.5, 2)
    o += shape([(-1200, -560), (-950, -560), (-950, -60), (-1200, -60)], "#8a1e3a", 7, INK, 0.4, 1) + shape([(950, -560), (1200, -560), (1200, -60), (950, -60)], "#8a1e3a", 7, INK, 0.4, 1)
    for x in (-1050, 1050): o += shape([(x-40, -60), (x+40, -60), (x+30, 0), (x-30, 0)], "#3a1a10", 4, INK, 0.3, 1)
    return L("sofa_front", o, (-1300, -640, 2600, 680), z-150)

# -------------------------------------------------------------- HOLD (prisoners as guests)
def hold():
    out = []; z = 1700; o = ""
    o += grad("hd", [(0, "#4a2a20"), (1, "#8a5030")]) + rect(-3600, -3200, 7200, 3400, "url(#hd)")
    for i in range(9):
        x = -3200 + i*800
        o += stroke([(x, -3200), (x+200, -1600), (x, 200)], 60, INK) + stroke([(x, -3200), (x+200, -1600), (x, 200)], 44, "#6a3a20")
    o += planks(-3600, -3200, 3600, 200, 10, False, "#3a1a10", 3, 0.5)
    for lx in (-1800, 1600):
        o += stroke([(lx, -3200), (lx, -2300)], 6, INK) + sshape([(lx-90, -2300), (lx+90, -2300), (lx+70, -2000), (lx-70, -2000)], "#e8b040", 5, INK, 0.3, 1)
        o += rgrad("hl" + str(lx), [(0, "#ffe8a0"), (1, "#ffe8a000")]) + f'<circle cx="{lx}" cy="-2150" r="800" fill="url(#hl{lx})" opacity="0.55"/>'
    o += stroke([(-2800, -2000), (-1200, -1700), (400, -2000)], 30, "#d8c8a0", opacity=0.9)   # hammock
    out.append(L("hold_wall", o, (-3700, -3300, 7400, 3600), z))
    out.append(L("hold_floor", sshape([(-3200, 0), (3200, 0), (3200, 1500), (-3200, 1500)], "#5a3420", 6, INK, 0.3, 2) + planks(-3200, 0, 3200, 1500, 8, False, "#3a1a10", 3, 0.5), (-3300, -40, 6600, 1560), 1300))
    return out

def table(z=1050, chess=True):
    o = sshape([(-900, -470), (900, -470), (960, -380), (-960, -380)], "#a86a3a", 7, INK, 0.4, 1)
    o += sshape([(-940, -380), (940, -380), (900, -330), (-900, -330)], "#6a3a1e", 5, INK, 0.3, 1)
    for x in (-800, 800): o += sshape([(x-40, -340), (x+40, -340), (x+30, 0), (x-30, 0)], "#5a3018", 5, INK, 0.3, 1)
    if chess:
        o += sshape([(-260, -520), (260, -520), (300, -470), (-300, -470)], "#f2e6c8", 4, INK, 0.3, 1)
        for i in range(8):
            o += fill([(-260+i*65, -520), (-228+i*65, -520), (-232+i*75, -470), (-268+i*75, -470)], "#3a2a1a", 0.2) if i % 2 else ""
        for px, col in ((-180, "#fbf6ea"), (-60, "#1a1010"), (90, "#fbf6ea"), (200, "#1a1010")):
            o += sshape([(px-22, -520), (px+22, -520), (px+12, -580), (px+20, -600), (px, -630), (px-20, -600), (px-12, -580)], col, 3.2, INK, 0.3, 1)
        for cx in (520, 600, 680): o += shape(ellipse_pts(cx, -480, 46, 16, 10), "#e8b83a", 3, INK, 0.2, 1)   # coin wages
        o += sshape([(-700, -520), (-560, -520), (-560, -470), (-700, -470)], "#fbf6ea", 3, INK, 0.2, 1)  # cup
    return L("table", o, (-1000, -680, 2000, 700), z)

# -------------------------------------------------------------- ATOLL + WRECK
def palm(x, h=1600, lean=200, s=1.0):
    o = stroke([(x, 0), (x+lean*0.4, -h*0.5), (x+lean, -h)], 70*s, INK) + stroke([(x, 0), (x+lean*0.4, -h*0.5), (x+lean, -h)], 52*s, "#8a6a3a")
    tx, ty = x+lean, -h
    for a in range(0, 360, 50):
        ra = math.radians(a)
        o += shape([(tx, ty), (tx+math.cos(ra)*500*s, ty+math.sin(ra)*200*s-120*s), (tx+math.cos(ra)*700*s, ty+math.sin(ra)*260*s+60*s), (tx+math.cos(ra)*300*s, ty+40*s)], "#3a8a3a", 5*s, INK, 0.5, 1)
    return o

def atoll():
    out = [sky("at_sky", DAY, 9000, sun=None), sea("at_sea", 0, "#2aa8c0", "#1a6a9a", HZ, 7000, glint="#e8ffff")]
    z = 3800; o = ""
    o += shape([(-4200, 120), (-2600, -220), (2400, -240), (4200, 120)], "#f2e2a8", 8, INK, 0.4, 2)
    o += fill([(-3800, 120), (3800, 120), (4200, 300), (-4200, 300)], "#7ad8d0", 0.4)
    for x, hh, ln in ((-2400, 1500, 260), (-1700, 1900, -200), (1900, 1700, 240), (2700, 1300, -160)): o += palm(x, hh, ln)
    out.append(L("at_island", o, (-4400, -2600, 8800, 3000), z, dy=HZ*z/7000*0.0 - 600))
    out.append(L("at_wreck", sailing_ship(0.9, sails=False, flag="nor", lumber=False, tilt=-14, wreck=True), (-1600, -2400, 3600, 2800), 3000, dy=-380))
    out.append(L("at_reef", shape([(-3000, 100)] + [(-3000+i*200, -40+50*math.sin(i)) for i in range(31)] + [(3000, 100)], "#e8d8b8", 5, INK, 0.5, 2) +
                 "".join(stroke([(-2800+i*400, -40), (-2600+i*400, -90)], 14, "#ffffff", opacity=0.85) for i in range(14)), (-3100, -200, 6200, 400), 2400, dy=100))
    out.append(L("at_fgpalm", palm(0, 2400, 400, 1.4), (-1100, -2900, 2600, 3000), 900, dx=-1100, dy=200))
    return out

def tinyboat(z=3800, x=0, water="#2a3468"):
    w = water.strip("#")
    boat = L("tb_boat2", launch(2.4), (-860, -1800, 1760, 1850), z, dx=x, dy=60)
    sea_ = L("tb_water"+w, rect(-3000, 0, 6000, 2600, water) + "".join(stroke([(-2600+i*360, 60+(i%4)*90), (-2400+i*360, 60+(i%4)*90)], 10, "#ffffff", opacity=0.35) for i in range(15)), (-3000, -20, 6000, 2640), z-5, dx=x, dy=60)
    return [boat, sea_]

# -------------------------------------------------------------- FIJI (ferry Amra, island)
def fiji():
    out = [sky("fj_sky", DAY, 9000), sea("fj_sea", 0, "#2a8ac0", "#1a5a90", HZ, 7000, glint="#e8ffff")]
    z = 6000; o = ""; seed("fjh")
    o += shape([(-9000, 200), (-6000, -1600), (-3500, -2400), (-1000, -1500), (1500, -2700), (4500, -1800), (9000, 200)], "#3a9a4a", 9, INK, 0.5, 2)
    o += fill([(-6000, -1600), (-3500, -2400), (-2400, -1000), (-5000, -400)], "#2a7a3a", 0.4, opacity=0.8)
    for hx in (-2600, -1800, 2400, 3200):
        o += sshape([(hx-200, 100), (hx+200, 100), (hx+200, -220), (hx-200, -220)], "#e8d0a0", 5, INK, 0.3, 1) + sshape([(hx-280, -200), (hx, -480), (hx+280, -200)], "#a8783a", 5, INK, 0.3, 1)
    for x in range(-8000, 8000, 900): o += palm(x + R(-200, 200), R(500, 800), R(-120, 120), 0.6)
    o += fill([(-9000, -300), (9000, -300), (9000, 200), (-9000, 200)], "#cfe8f2", 0.3, opacity=0.3)
    out.append(L("fj_island", o, (-9200, -3000, 18400, 3400), z, dy=HZ*6000/7000 + 0))
    return out

def ferry_deck():
    out = []
    z = 1700; o = ""
    o += sshape([(-4000, -520), (4000, -520), (4000, 600), (-4000, 600)], "#fbf6ea", 7, INK, 0.3, 2)
    o += stroke([(-4000, -520), (4000, -520)], 12, INK, taper=(0, 0))
    for x in range(-3800, 4000, 400): o += stroke([(x, -520), (x, 600)], 12, "#d8d0c0", taper=(0, 0))
    o += fill([(-4000, 300), (4000, 300), (4000, 600), (-4000, 600)], "#c0302a", 0.2)
    out.append(L("fj_rail", o, (-4100, -600, 8200, 1300), z))
    o = sshape([(-3500, -10), (3500, -10), (3500, 1400), (-3500, 1400)], "#c8b8a0", 6, INK, 0.3, 2) + planks(-3500, -10, 3500, 1400, 10, False, "#8a7a62", 3, 0.6)
    out.append(L("fj_floor", o, (-3600, -40, 7200, 1460), 1250))
    return out

def seagull(z=1200, x=0, y=0, flap=0):
    o = shape([(-60, -40), (40, -50), (90, -30), (60, 0), (-40, 0)], "#fbf6ea", 4, INK, 0.3, 1)
    o += shape([(60, -40), (100, -30), (66, -24)], "#e8a030", 3, INK, 0.2, 1) + circle(56, -38, 5, INK, 1)
    o += stroke([(-10, -40), (-40, -110 if flap else -60), (-90, -130 if flap else -50)], 10, INK) + stroke([(-10, 0), (-10, 40)], 5, "#e8a030") + stroke([(10, 0), (14, 40)], 5, "#e8a030")
    return L(f"gull{flap}", o, (-120, -150, 240, 200), z, dx=x, dy=y)

def broom(z=1150, x=0):
    o = stroke([(0, -900), (40, 0)], 22, INK) + stroke([(0, -900), (40, 0)], 14, "#c8a060")
    o += sshape([(-80, -80), (160, -80), (190, 0), (-110, 0)], "#d8b860", 5, INK, 0.5, 1)
    return L("broom", o, (-140, -940, 360, 960), z, dx=x)

def sunburst(key="burst", z=2600, c1="#f2c040", c2="#e89a30"):
    o = rect(-4000, -6000, 8000, 9000, c2)
    for i in range(22):
        a = i*2*math.pi/22 + 0.11
        o += poly([(0, -1200), (math.cos(a)*9000, -1200+math.sin(a)*9000), (math.cos(a+math.pi/22)*9000, -1200+math.sin(a+math.pi/22)*9000)], c1)
    return L(key, o, (-4000, -6000, 8000, 9000), z)
