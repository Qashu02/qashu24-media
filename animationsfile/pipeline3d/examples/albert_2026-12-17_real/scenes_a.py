"""Albert, Somme: realistic procedural plates + the golden statue (leaning / falling)."""
import sys, math, os
sys.path.insert(0,'/home/claude/today')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter
import plates as PL
from plates import fbm, C, lay, save, PAL, OUT
from scenes_s import *          # L, sshape, text, stroke, shape, circle, sunburst, INK ...
TX, TY, TZ = 0, -5300, 3200      # statue pivot (feet) on top of the basilica dome
TOWER_W = 820
PAL['grey'] = dict(top='#5a6a84', hor='#d8d2c4', sun=(0.7, 0.2, '#fff0d8'), mtn='#7a7a88', mtn2='#5e5e70', snow='#eee', hill='#8a8070',
                   hill2='#6a6252', ground='#9a8a72', ground2='#6a5e4a', light=0.95, cloud='#eeeae2')
PAL['night'] = dict(top='#0e1430', hor='#3a4a78', sun=(0.5, 0.25, '#e8ecff'), mtn='#2a2e48', mtn2='#1e2238', snow='#ccd', hill='#3a3a48',
                    hill2='#2a2a36', ground='#3a3838', ground2='#2a2828', light=0.5, cloud='#5a6488')

def brick_tex(ph, pw, rs, seed, base='#9a4a32', mortar='#c8b8a0'):
    yy, xx = np.mgrid[0:ph, 0:pw].astype(np.float32)
    u = xx/(46*rs); v = yy/(22*rs)
    g = np.minimum(np.abs(u - np.round(u + 0.5*(np.floor(v) % 2))), np.abs(v - np.round(v)))
    t = fbm((ph, pw), 6, 12, seed=seed)[..., None]; t2 = fbm((ph, pw), 3, 80, seed=seed+1)[..., None]
    c = C(base)*(0.75 + 0.45*t)*(0.9 + 0.2*t2)
    return np.where((g < 0.07)[..., None], C(mortar)*(0.7+0.3*t), c)

def town(pal='grey', key='alb_town', ruin=1.0):
    P = PAL[pal]
    def fn(p, pw, ph, x0, y0, rs):
        X = lambda x: (x - x0)*rs; Y = lambda y: (y - y0)*rs
        rng = np.random.default_rng(71)
        A = Image.new('L', (pw, ph), 0); d = ImageDraw.Draw(A)
        Cm = Image.new('L', (pw, ph), 0); dc = ImageDraw.Draw(Cm)    # 0 brick, 1 plaster/roof, 2 window/dark, 3 dome/stone
        # house row (broken roofs, gaps)
        x = -7000
        while x < 7000:
            bw = rng.uniform(500, 900); bh = rng.uniform(900, 1900)
            if abs(x + bw/2) < TOWER_W*0.8 + 300: x += bw; continue
            top = [(X(x), Y(-bh))]
            n = 6
            for i in range(1, n):
                xx = x + bw*i/n; dmg = rng.uniform(0, 500)*ruin if rng.random() < 0.6 else 0
                top.append((X(xx), Y(-bh + dmg)))
            top.append((X(x + bw), Y(-bh + rng.uniform(0, 300)*ruin)))
            poly = top + [(X(x + bw), Y(0)), (X(x), Y(0))]
            d.polygon(poly, fill=255); dc.polygon(poly, fill=0 if rng.random() < 0.65 else 60)
            for wy in np.arange(-bh + 260, -200, 330):
                for wx in np.arange(x + 90, x + bw - 140, 220):
                    if rng.random() < 0.85: dc.rectangle([X(wx), Y(wy), X(wx + 90), Y(wy + 150)], fill=120)
            x += bw + rng.uniform(40, 260)*ruin
        # the basilica tower: square brick shaft, belfry, dome
        tw = TOWER_W; base_top = -4300
        d.rectangle([X(-tw/2), Y(base_top), X(tw/2), Y(0)], fill=255); dc.rectangle([X(-tw/2), Y(base_top), X(tw/2), Y(0)], fill=0)
        for yb in (-1200, -2300, -3300):
            dc.rectangle([X(-tw/2 - 30), Y(yb - 70), X(tw/2 + 30), Y(yb)], fill=180); d.rectangle([X(-tw/2 - 30), Y(yb - 70), X(tw/2 + 30), Y(yb)], fill=255)
        for wx in (-220, 80):                   # belfry arches
            dc.rectangle([X(wx), Y(-3900), X(wx + 140), Y(-3450)], fill=120); dc.ellipse([X(wx), Y(-3970), X(wx + 140), Y(-3830)], fill=120)
        dc.rectangle([X(-130), Y(-2900), X(130), Y(-2500)], fill=120); dc.ellipse([X(-130), Y(-3030), X(130), Y(-2770)], fill=120)   # clock face hole
        d.rectangle([X(-tw/2 + 60), Y(-4700), X(tw/2 - 60), Y(base_top)], fill=255); dc.rectangle([X(-tw/2 + 60), Y(-4700), X(tw/2 - 60), Y(base_top)], fill=180)
        d.ellipse([X(-tw/2 + 60), Y(-5250), X(tw/2 - 60), Y(-4150)], fill=255); dc.pieslice([X(-tw/2 + 60), Y(-5250), X(tw/2 - 60), Y(-4150)], 180, 360, fill=220)
        d.rectangle([X(-60), Y(TY + 20), X(60), Y(-5150)], fill=255); dc.rectangle([X(-60), Y(TY + 20), X(60), Y(-5150)], fill=220)
        # ground band (rubble street) below y=0
        d.rectangle([0, Y(-120), pw, ph], fill=255); dc.rectangle([0, Y(-120), pw, ph], fill=250)
        a = np.asarray(A.filter(ImageFilter.GaussianBlur(1.0))).astype(np.float32)/255
        cm = np.asarray(Cm).astype(np.int32)
        brick = brick_tex(ph, pw, rs, 3)
        t = fbm((ph, pw), 6, 14, seed=9)[..., None]
        plaster = C('#d8ccb4')*(0.7 + 0.4*t); dark = C('#2a2220')*(0.8 + 0.4*t); stone = C('#c8c0b0')*(0.75 + 0.35*t)
        dome = C('#5a6a6a')*(0.7 + 0.5*t); rubble = (C(P['ground'])*(1 - t*0.5) + C(P['ground2'])*t*0.5)*(0.8 + 0.3*fbm((ph, pw), 3, 90, seed=4)[..., None])
        img = brick.copy()
        img = np.where((cm == 60)[..., None], plaster, img); img = np.where((cm == 120)[..., None], dark, img)
        img = np.where((cm == 180)[..., None], stone, img); img = np.where((cm == 220)[..., None], dome, img); img = np.where((cm == 250)[..., None], rubble, img)
        # side light: tower right side darker, soot near damaged tops
        yy, xx = np.mgrid[0:ph, 0:pw].astype(np.float32)
        img = img*np.where(((xx > X(tw*0.15)) & (xx < X(tw/2)) & (yy < Y(0)))[..., None], 0.78, 1.0)
        soot = fbm((ph, pw), 5, 6, seed=12)[..., None]
        img = img*(1 - 0.35*np.clip(soot - 0.55, 0, 1)*2*ruin)
        img = img*P['light']*0.9 + C(P['hor'])*0.1
        img = gaussian_filter(img, (1.0, 1.0, 0))
        save(os.path.basename(p)[:-4], img, a[..., None])
    return lay(key, (-7000, -6400, 14000, 9400), TZ, 0.9, fn)

def ruins_near(pal='grey', key='alb_near', side=-1, x=-2600):
    P = PAL[pal]
    def fn(p, pw, ph, x0, y0, rs):
        X = lambda xx: (xx - x0)*rs; Y = lambda y: (y - y0)*rs
        A = Image.new('L', (pw, ph), 0); d = ImageDraw.Draw(A); rng = np.random.default_rng(81 + side)
        pts = [(X(-1100), Y(0)), (X(-1100), Y(-2600)), (X(-700), Y(-2900)), (X(-300), Y(-2300)), (X(0), Y(-2500)), (X(250), Y(-1500)), (X(600), Y(-1200)), (X(1100), Y(-700)), (X(1100), Y(0))]
        d.polygon(pts, fill=255)
        W2 = Image.new('L', (pw, ph), 0); dw = ImageDraw.Draw(W2)
        for wx, wy in ((-850, -2000), (-450, -2000), (-850, -1100), (-450, -1100), (150, -900)):
            dw.rectangle([X(wx), Y(wy), X(wx + 220), Y(wy + 380)], fill=255)
        for k in range(10):   # rubble heap
            cx = X(rng.uniform(-1100, 1100)); r = rng.uniform(80, 260)*rs; d.ellipse([cx - r*1.6, Y(0) - r, cx + r*1.6, Y(0) + r], fill=255)
        a = np.asarray(A.filter(ImageFilter.GaussianBlur(1.0))).astype(np.float32)/255
        w = np.asarray(W2).astype(np.float32)[..., None]/255
        img = brick_tex(ph, pw, rs, 21 + side, base='#8a4030')
        t = fbm((ph, pw), 5, 10, seed=22)[..., None]
        img = img*(1 - w) + C('#1e1816')*w
        yy = np.mgrid[0:ph, 0:pw][0].astype(np.float32)[..., None]
        img = np.where(yy > Y(-260), (C(P['ground2'])*(0.7 + 0.5*t)), img)
        img = img*(0.85 + 0.15*t)*P['light']*0.85
        save(os.path.basename(p)[:-4], gaussian_filter(img, (0.8, 0.8, 0)), a[..., None])
    d = lay(key, (-1200, -3000, 2400, 3100), 2300, 0.9, fn); d['dx'] = x; d['flip'] = side > 0
    return d

def albert(pal='grey', key='alb', ruin=1.0, near=True):
    out = [PL.sky(pal if pal != 'grey' else 'day', key + '_sky'), town(pal, key + '_town', ruin), PL.ground(pal, key + '_gnd', stone=True)]
    if near: out += [ruins_near(pal, key + '_nl', -1, -2700), ruins_near(pal, key + '_nr', 1, 2700)]
    return out

# ------------------------------------------------------------------ the golden statue
def _statue_img(sil=False, R=1.0):
    S = 1700; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, cy = S/2, S/2
    def Q(pts): return [(cx + x*R, cy + y*R) for x, y in pts]
    gold, hi, sh, ink = ((226, 170, 46), (250, 222, 120), (160, 108, 26), (46, 28, 8))
    if sil: gold = hi = sh = ink = (12, 14, 30)
    robe = Q([(-90, 0), (-130, -120), (-150, -300), (-140, -440), (-70, -500), (70, -500), (140, -440), (150, -300), (130, -120), (90, 0)])
    arms = [Q([(-120, -440), (-185, -560), (-170, -700), (-120, -720), (-130, -580), (-80, -470)]), Q([(120, -440), (185, -560), (170, -700), (120, -720), (130, -580), (80, -470)])]
    baby = Q([(-230, -740), (-170, -800), (80, -805), (210, -780), (235, -735), (80, -720), (-170, -715)])
    veil = Q([(-110, -470), (-118, -590), (-75, -665), (0, -685), (75, -665), (118, -590), (110, -470)])
    pedestal = Q([(-140, 0), (140, 0), (120, 60), (-120, 60)])
    for poly in [pedestal, robe] + arms + [veil, baby]:
        d.polygon(poly, fill=ink + (255,))
    im2 = im.filter(ImageFilter.MaxFilter(15)); im = Image.alpha_composite(im2, Image.new('RGBA', (S, S), (0, 0, 0, 0)))
    d = ImageDraw.Draw(im)
    for poly in [pedestal, robe] + arms + [veil, baby]: d.polygon(poly, fill=gold + (255,))
    if not sil:
        d.polygon(Q([(40, -500), (110, -470), (150, -330), (170, -140), (120, 0), (60, 0), (80, -200)]), fill=sh + (255,))     # shadow side
        d.polygon(Q([(-120, -60), (-150, -240), (-120, -420), (-90, -300), (-100, -120)]), fill=hi + (255,))                  # highlight
        pass
        d.ellipse(Q([(-56, -645), (56, -520)]), fill=(240, 196, 80, 255), outline=ink + (255,), width=int(6*R))            # face
        d.ellipse(Q([(-80, -830), (-10, -765)]), fill=(240, 196, 80, 255), outline=ink + (255,), width=int(5*R))           # baby head
        for a_ in range(0, 360, 30):                                                                                   # halo rays
            ra = math.radians(a_); d.line(Q([(20 + 60*math.cos(ra), -805 + 60*math.sin(ra)), (20 + 120*math.cos(ra), -805 + 120*math.sin(ra))]), fill=hi + (200,), width=int(6*R))
        d.ellipse(Q([(-150, -110), (150, -60)]), outline=sh + (255,), width=int(8*R))
    return im
_ST = {}
def statue(ang=95, key='st', sil=False, drop=0.0, dx=0.0, z=TZ - 10, glow=False):
    """ang = degrees tipped to the left (0 upright, ~95 leaning horizontal). Pivot at the feet."""
    a = int(round(ang/2.0))*2
    p = f'{OUT}/statue_{"s" if sil else "g"}_{a}.png'
    if not os.path.exists(p):
        k = 's' if sil else 'g'
        if k not in _ST: _ST[k] = _statue_img(sil)
        im = _ST[k].rotate(a, resample=Image.BICUBIC)
        im.save(p + '.t.png'); os.replace(p + '.t.png', p)
    rs = 1700/1700.0  # 1 px per world unit
    return dict(path=p, x0=TX - 850, y0=TY - 850, rs=rs, z=z, dx=dx, dy=drop)

def chain_layer(key='chain', z=TZ - 20):
    p = f'{OUT}/{key}.png'
    if not os.path.exists(p):
        im = Image.new('RGBA', (900, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for (x0, y0, x1, y1) in ((520, 60, 860, 500), (300, 60, 700, 640)):
            n = 16
            for i in range(n):
                t = i/(n - 1); x = x0 + (x1 - x0)*t; y = y0 + (y1 - y0)*t + 70*math.sin(t*math.pi)
                d.ellipse([x - 16, y - 11, x + 16, y + 11], outline=(20, 16, 12, 255), width=10); d.ellipse([x - 16, y - 11, x + 16, y + 11], outline=(150, 156, 164, 255), width=5)
        im.save(p)
    return dict(path=p, x0=TX - 860, y0=TY - 40, rs=1.0, z=z)

def smoke_layer(key, z, x, y, s=1.0, col=(70, 64, 60), op=0.7):
    p = f'{OUT}/{key}.png'
    if not os.path.exists(p):
        n = fbm((800, 800), 5, 4, seed=hash(key) % 997); yy, xx = np.mgrid[0:800, 0:800]
        m = np.clip(1 - np.hypot((xx - 400)/400, (yy - 400)/400), 0, 1)**0.8
        a = np.clip((n*0.9 + m*0.9 - 0.75)*2.4, 0, 1)*op
        rgb = np.ones((800, 800, 3), np.float32)*np.array(col, np.float32)/255*(0.8 + 0.4*n[..., None])
        save(key, rgb, gaussian_filter(a, 6)[..., None])
    return dict(path=p, x0=x - 400*s, y0=y - 400*s, rs=1.0/s, z=z)

def field_gun(z=1150, x=0, key='gun'):
    o = ''
    o += stroke([(-200, -260), (900, -420)], 90, INK) + stroke([(-200, -260), (900, -420)], 66, '#4a5038') + stroke([(-150, -285), (880, -435)], 12, '#7a8060', opacity=0.7)
    o += sshape([(-420, -520), (-80, -560), (-60, -120), (-420, -100)], '#55603e', 8)
    o += stroke([(-300, -200), (-1100, 0)], 60, INK) + stroke([(-300, -200), (-1100, 0)], 40, '#5a4a30')
    for wx in (-300,):
        o += circle(wx, -170, 175, INK, 0) + circle(wx, -170, 160, '#6a5030', 0) + circle(wx, -170, 40, '#3a3020', 0)
        for k in range(10):
            a = k*math.pi/5; o += stroke([(wx, -170), (wx + 150*math.cos(a), -170 + 150*math.sin(a))], 14, '#3a2a18')
    return L(key, o, (-1200, -700, 2200, 760), z, dx=x)

def armistice(z=650):
    o = sshape([(-700, -1000), (700, -1000), (700, 0), (-700, 0)], '#f2ead2', 8) + text(0, -880, 'DAILY MAIL', 100, INK, font='Luckiest Guy') + stroke([(-640, -840), (640, -840)], 8, INK)
    o += text(0, -680, 'THE WAR', 200, '#8a1e1e', font='Luckiest Guy') + text(0, -500, 'IS OVER!', 200, '#8a1e1e', font='Luckiest Guy') + text(0, -390, 'ARMISTICE  11 NOV 1918', 60, INK, font='Luckiest Guy')
    for k in range(6): o += stroke([(-600, -320 + k*48), (600, -320 + k*48)], 6, '#6a6458', opacity=0.6)
    return L('news_arm', o, (-760, -1060, 1520, 1120), z)

def stamp(z=900):
    o = text(0, -900, 'KNOCK HER', 560, '#fbf1d0', font='Luckiest Guy') + text(0, -330, 'DOWN?', 620, '#fbf1d0', font='Luckiest Guy')
    o += text(0, 500, 'YOU LOSE', 640, '#f6c43a', font='Luckiest Guy')
    return dict(L('stamp_lose2', o, (-2100, -1500, 4200, 2200), z), fg=True)

def moon_set(key='moon'):
    o = rect(-9000, -16000, 18000, 19000, '#141a3a') + circle(0, -6200, 2600, '#f4ecd0', 0) + circle(-700, -6600, 420, '#e4dcc0', 0) + circle(800, -5600, 300, '#e4dcc0', 0)
    return [L(key + '_sky', o, (-9000, -16000, 18000, 19000), 9000)]

def tower_sil(key='tsil'):
    o = rect(-TOWER_W/2, -4300, TOWER_W, 4800, '#0c0e20') + rect(-TOWER_W/2 + 60, -4700, TOWER_W - 120, 420, '#0c0e20') + f'<ellipse cx="0" cy="-4700" rx="{TOWER_W/2 - 60}" ry="550" fill="#0c0e20"/>' + rect(-60, -5300, 120, 300, '#0c0e20')
    for x in range(-7000, 7000, 700):
        h = 900 + (x*37 % 900)
        o += rect(x, -h, 620, h + 500, '#0c0e20')
    return [L(key, o, (-7000, -5400, 14000, 6000), TZ)]
