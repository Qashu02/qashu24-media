"""Buys Ballot 1845 train experiment: Dutch polder plates (June / snowy February), railway, 1840s locomotive, station, props."""
import sys, math, os
sys.path.insert(0, '/home/claude/train')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter
import plates as PL
from plates import fbm, fbm1, C, lay, save, PAL, OUT
from scenes_e import *     # sea, sun_layer, splash, crates, barrel, rope, bunting, confetti, railing ... + scenes_a (L, shapes, smoke_layer, albert)
from scenes import seagull
PAL['june'] = dict(top='#3a7ac8', hor='#eef0e8', sun=(0.72, 0.16, '#fff8e0'), mtn='#7a8aa0', mtn2='#5e6e84', snow='#eee', hill='#6a9a4a',
                   hill2='#4a7a32', ground='#7aa24a', ground2='#5a8236', light=1.05, cloud='#ffffff')
PAL['winter'] = dict(top='#6a7488', hor='#dcdee4', sun=(0.3, 0.2, '#eef0f4'), mtn='#9aa0ac', mtn2='#80868f', snow='#f4f6fa', hill='#d8dce4',
                     hill2='#b8bec8', ground='#e8ecf2', ground2='#c4cad4', light=0.95, cloud='#e4e6ec')

def polder(pal, key, z=3200):
    """flat Dutch fields to the horizon: tree rows, farms, windmills, a canal strip"""
    P = PAL[pal]; snow = pal == 'winter'
    def fn(p, pw, ph, x0, y0, rs):
        X = lambda x: (x - x0)*rs; Y = lambda y: (y - y0)*rs
        yy, xx = np.mgrid[0:ph, 0:pw].astype(np.float32)
        hz = Y(-80)
        t = np.clip((yy - hz)/(ph - hz), 0, 1)[..., None]
        tex = fbm((ph, pw), 6, 10, seed=7)[..., None]; stripes = (np.sin(xx/(60*rs + 1)*0.7 + tex[..., 0]*4) > 0)[..., None]
        field = (C(P['ground'])*(0.85 + 0.2*stripes) * (1 - tex*0.3) + C(P['ground2'])*tex*0.3)
        img = field*(0.8 + 0.3*t)
        A = (yy >= hz).astype(np.float32)[..., None]
        canal = (np.abs(yy - Y(250)) < 50*rs)[..., None]
        img = np.where(canal, (C('#8aa8c8') if not snow else C('#b8c4d4'))*(0.9 + 0.2*tex), img)
        Lm = Image.new('RGBA', (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(Lm); rng = np.random.default_rng(11)
        treec = (70, 100, 60, 255) if not snow else (120, 120, 128, 255)
        for i in range(60):    # tree rows on the horizon
            x = X(rng.uniform(-7000, 7000)); r = rng.uniform(60, 140)*rs
            d.ellipse([x - r, Y(-80) - 2.2*r, x + r, Y(-80)], fill=treec)
        for i in range(10):    # farms
            x = X(rng.uniform(-6500, 6500)); w = rng.uniform(200, 380)*rs; h = w*0.6
            d.rectangle([x, Y(-80) - h, x + w, Y(-80)], fill=(150, 70, 50, 255)); d.polygon([(x - 20*rs, Y(-80) - h), (x + w/2, Y(-80) - h*1.9), (x + w + 20*rs, Y(-80) - h)], fill=(90, 60, 50, 255) if not snow else (236, 238, 242, 255))
        for mx in (-4800, -1900, 2600, 5200):   # windmills
            x = X(mx); hb = 700*rs; wb = 160*rs
            d.polygon([(x - wb, Y(-80)), (x + wb, Y(-80)), (x + wb*0.6, Y(-80) - hb), (x - wb*0.6, Y(-80) - hb)], fill=(70, 60, 56, 255))
            d.polygon([(x - wb*0.7, Y(-80) - hb), (x + wb*0.7, Y(-80) - hb), (x, Y(-80) - hb - 160*rs)], fill=(60, 50, 46, 255))
            cx, cy = x, Y(-80) - hb - 40*rs; a0 = (mx % 7)*0.3
            for k in range(4):
                a = a0 + k*math.pi/2; ex, ey = cx + 520*rs*math.cos(a), cy + 520*rs*math.sin(a)
                d.line([(cx, cy), (ex, ey)], fill=(60, 50, 46, 255), width=int(22*rs))
                nx, ny = -math.sin(a)*70*rs, math.cos(a)*70*rs
                d.polygon([(cx + (ex - cx)*0.25, cy + (ey - cy)*0.25), (ex, ey), (ex + nx, ey + ny), (cx + (ex - cx)*0.25 + nx, cy + (ey - cy)*0.25 + ny)], fill=(232, 226, 210, 220))
        a = np.asarray(Lm.filter(ImageFilter.GaussianBlur(1.0))).astype(np.float32)/255
        img = img*(1 - a[..., 3:]) + a[..., :3]*a[..., 3:]; A = np.maximum(A, a[..., 3:])
        img = img*P['light']*0.88 + C(P['hor'])*0.12
        save(os.path.basename(p)[:-4], gaussian_filter(img, (1.0, 1.0, 0)), A)
    return lay(key, (-7000, -1400, 14000, 4400), z, 0.9, fn)

def holland(pal='june', key='hol'):
    return [PL.sky(pal, key + '_sky'), polder(pal, key + '_pol'), PL.ground(pal, key + '_gnd')]

# ------------------------------------------------------------------ railway + train (side view, train runs toward +x unless flipped)
def tracks(key, z=1500, y=0, snow=False):
    o = ''
    for x in range(-6000, 6001, 260):
        o += sshape([(x - 70, y - 10), (x + 70, y - 10), (x + 80, y + 60), (x - 80, y + 60)], '#6a4a2a', 4, INK, 0.2, 1)
    o += stroke([(-6000, y - 40), (6000, y - 40)], 34, INK) + stroke([(-6000, y - 40), (6000, y - 40)], 20, '#9aa0a8')
    o += sshape([(-6000, y + 40), (6000, y + 40), (6000, y + 200), (-6000, y + 200)], '#8a7a68' if not snow else '#e8ecf2', 4, INK, 0.2, 1)
    return L(key, o, (-6100, y - 120, 12200, 360), z)

def _wheel(cx, cy, r, ang, col='#b8302a'):
    o = f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" fill="{INK}"/><circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r*0.86:.0f}" fill="{col}"/>'
    for k in range(10):
        a = ang + k*math.pi/5; o += stroke([(cx, cy), (cx + r*0.84*math.cos(a), cy + r*0.84*math.sin(a))], max(6, r*0.08), INK)
    return o + circle(cx, cy, r*0.18, '#3a3a40', 3)
def loco_svg(ang=0.0, car=True):
    """1840s Sharp & Roberts style locomotive + tender + open flat car. Rail at y=0, bow (chimney) at +x."""
    o = ''
    if car:   # open wagon for the trumpeters (left of the tender)
        o += sshape([(-3900, -520), (-2350, -520), (-2350, -260), (-3900, -260)], '#8a5a2a', 6, INK, 0.3, 1)
        for x in range(-3850, -2350, 180): o += stroke([(x, -515), (x, -265)], 5, '#5a3a1a', opacity=0.7)
        o += stroke([(-3900, -560), (-2350, -560)], 26, INK) + stroke([(-3900, -560), (-2350, -560)], 14, '#c8a060')
        for x in (-3900, -3125, -2350): o += stroke([(x, -560), (x, -520)], 16, INK)
        o += _wheel(-3550, -150, 150, ang, '#4a3a2a') + _wheel(-2700, -150, 150, ang + 0.3, '#4a3a2a')
        o += stroke([(-2350, -300), (-2250, -300)], 20, INK)
    # tender
    o += sshape([(-2250, -820), (-1250, -820), (-1250, -260), (-2250, -260)], '#2a5a3a', 6, INK, 0.3, 1) + sshape([(-2200, -900), (-1300, -900), (-1300, -820), (-2200, -820)], '#1a1a1a', 4, INK, 0.3, 1)
    o += stroke([(-2240, -560), (-1260, -560)], 14, '#e8b83a') + _wheel(-1950, -150, 150, ang, '#b8302a') + _wheel(-1550, -150, 150, ang + 0.4, '#b8302a')
    # cab (open footplate with a roof)
    o += sshape([(-1220, -1180), (-720, -1180), (-720, -1120), (-1220, -1120)], '#1a1a1a', 4, INK, 0.3, 1) + stroke([(-1200, -1120), (-1200, -520)], 18, INK) + stroke([(-740, -1120), (-740, -520)], 18, INK)
    o += sshape([(-1230, -520), (-700, -520), (-700, -300), (-1230, -300)], '#2a5a3a', 5, INK, 0.3, 1)
    # boiler + firebox + chimney + dome
    o += sshape([(-700, -900), (900, -900), (980, -820), (980, -440), (900, -360), (-700, -360)], '#2a6a42', 6, INK, 0.4, 2)
    for x in (-400, 100, 600): o += stroke([(x, -900), (x, -360)], 16, '#e8b83a')
    o += sshape([(1000, -880), (1080, -880), (1080, -380), (1000, -380)], '#2a2a2e', 4, INK, 0.3, 1)
    o += sshape([(720, -900), (860, -900), (900, -1520), (680, -1520)], '#1e1e22', 5, INK, 0.3, 1) + sshape([(640, -1600), (940, -1600), (900, -1520), (680, -1520)], '#1e1e22', 4, INK, 0.3, 1)
    o += sshape([(-250, -900), (-50, -900), (-80, -1080), (-220, -1080)], '#c89a2a', 4, INK, 0.3, 1) + shape(ellipse_pts(-150, -1090, 80, 40, 12), '#e8b83a', 3, INK, 0.3, 1)
    o += sshape([(-700, -360), (1080, -360), (1080, -260), (-700, -260)], '#1a1a1a', 4, INK, 0.3, 1)
    o += sshape([(1080, -300), (1300, -60), (1080, -60)], '#b8302a', 4, INK, 0.3, 1)    # cow-catcher-ish buffer beam
    # wheels: small leading + BIG single driver + trailing
    o += _wheel(820, -150, 160, ang + 0.2) + _wheel(150, -320, 320, ang*0.5) + _wheel(-480, -150, 160, ang + 0.6)
    o += stroke([(150 + 220*math.cos(ang*0.5), -320 + 220*math.sin(ang*0.5)), (800, -420)], 26, '#9aa0a8')
    return o
def train(key, x, z, y=0, s=1.0, ang=0.0, car=True, flip=False):
    a = int((ang % (2*math.pi))/(2*math.pi)*12)
    d = L(f'{key}_{a}_{int(car)}', loco_svg(a*2*math.pi/12, car), (-4000, -1700, 5400, 1750), z, dx=x, dy=y, s=s)
    d['flip'] = flip
    return d
def steam(key, x, y, z, s=1.0, ph=0.0, col=(236, 236, 240)):
    return smoke_layer(f'{key}_{int(ph*6) % 6}', z, x, y, s*(1 + 0.15*((ph*6) % 1)), col=col, op=0.75)

def station(key, z=1900, snow=False):
    o = sshape([(-2600, -1500), (-600, -1500), (-600, 0), (-2600, 0)], '#c8a078', 6, INK, 0.3, 1)
    o += shape([(-2800, -1500), (-1600, -2200), (-400, -1500)], '#7a3a2a' if not snow else '#eef0f4', 6, INK, 0.3, 1)
    for wx in (-2300, -1800, -1200): o += sshape([(wx, -1100), (wx + 260, -1100), (wx + 260, -600), (wx, -600)], '#3a4a5a', 4, INK, 0.2, 1)
    o += sshape([(-2050, -1420), (-1150, -1420), (-1150, -1260), (-2050, -1260)], '#f2ead2', 4, INK, 0.2, 1) + text(-1600, -1300, 'MAARSSEN', 110, INK, font='Luckiest Guy')
    o += stroke([(400, 0), (400, -1500)], 30, INK) + circle(400, -1560, 90, '#f6d88a', 4)   # lamp
    o += sshape([(-3000, 0), (3000, 0), (3000, 260), (-3000, 260)], '#9a9088' if not snow else '#e8ecf2', 5, INK, 0.2, 1)   # platform
    o += sshape([(900, -360), (1700, -360), (1700, -300), (900, -300)], '#8a5a2a', 4, INK, 0.2, 1) + stroke([(950, -300), (950, 0)], 14, INK) + stroke([(1650, -300), (1650, 0)], 14, INK)   # bench
    o += sshape([(2100, -1000), (2900, -1000), (2900, -700), (2100, -700)], '#fbf6ea', 4, INK, 0.2, 1) + text(2500, -790, '1845', 120, '#8a1e1e', font='Luckiest Guy')
    return L(key, o, (-3100, -2300, 6200, 2600), z)

def flakes(f, key='snow', z=600, n=120, hail=True, cx=0, cy=-1000):
    rng = np.random.default_rng(9); o = ''
    for i in range(n):
        x = rng.uniform(-1600, 1600) + (f*6*rng.uniform(0.5, 1.5)) % 400 - 200
        y = (rng.uniform(-2800, 400) + f*(46 if hail else 18)*rng.uniform(0.7, 1.3)) % 3200 - 2800
        r = rng.uniform(10, 22)
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r+5:.0f}" fill="#5a6478" opacity="0.8"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#ffffff"/>'
    return dict(L(f'{key}_{f % 40}', o, (-1800, -2900, 3600, 3400), z, dx=cx, dy=cy+1000), fg=True)

def star_sky(key='stars'):
    rng = np.random.default_rng(4)
    o = rect(-9000, -16000, 18000, 19000, '#0e1430')
    for i in range(260):
        x, y = rng.uniform(-6000, 6000), rng.uniform(-9000, 600); r = rng.uniform(40, 110)
        c = ('#fbf6ea', '#ffd8a0', '#a8c8ff', '#ffb0a0')[i % 4]
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{c}"/>'
    return [L(key, o, (-9000, -16000, 18000, 19000), 5000)]

def car_svg():   # a modern little speeding car (side view, nose to +x)
    o = sshape([(-900, -260), (-860, -520), (-420, -560), (-180, -860), (420, -860), (700, -560), (900, -520), (940, -260)], '#d83a2a', 6, INK, 0.4, 2)
    o += sshape([(-120, -820), (140, -820), (140, -580), (-340, -580)], '#bfe0f0', 4, INK, 0.2, 1) + sshape([(200, -820), (400, -820), (620, -580), (200, -580)], '#bfe0f0', 4, INK, 0.2, 1)
    o += _wheel(-520, -230, 200, 0.3, '#3a3a40') + _wheel(560, -230, 200, 0.9, '#3a3a40')
    for k in range(5): o += stroke([(-1700 - k*80, -300 - k*90), (-1050, -300 - k*90)], 14, '#fbf6ea', opacity=0.8)
    return o
def car_layer(key, x, z, s=1.0): return L(key, car_svg(), (-1900, -900, 2900, 920), z, dx=x, s=s)
def road(key, z=1500):
    o = sshape([(-6000, -60), (6000, -60), (6000, 400), (-6000, 400)], '#4a4a52', 4, INK, 0.2, 1)
    for x in range(-6000, 6000, 700): o += sshape([(x, 140), (x + 380, 140), (x + 380, 180), (x, 180)], '#fbf6ea', 0, INK, 0, 1)
    return L(key, o, (-6100, -100, 12200, 520), z)
def stamp_text(key, l1, l2, z=1500):
    o = text(0, -600, l1, 300, '#8a1e1e', font='Luckiest Guy') + text(0, -150, l2, 330, '#f6c43a', font='Luckiest Guy')
    return dict(L(key, o, (-2100, -1300, 4200, 1600), z), fg=True)
