"""Emden story sets: realistic plates (sea, dunes, Penang, island, German town) + svg ships/props."""
import sys, math, os
sys.path.insert(0, '/home/claude/train')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter
import plates as PL
from plates import fbm, fbm1, C, lay, save, PAL, OUT
from scenes_a import *            # L, sshape, shape, stroke, circle, text, rect, poly, sunburst, smoke_layer, town (albert), brick_tex, INK
from scenes import palm, seagull, waves_fg
from sets import sailing_ship, grad
PAL['tropic'] = dict(top='#2f78c0', hor='#e6eef0', sun=(0.7, 0.2, '#fffbe8'), mtn='#4f7a64', mtn2='#3e6a52', snow='#eee', hill='#5f8a4a',
                     hill2='#3e6a32', ground='#e8d6a8', ground2='#c8b080', light=1.05, cloud='#ffffff')
PAL['desert'] = dict(top='#3a86d0', hor='#f4e6c8', sun=(0.75, 0.18, '#fff6d8'), mtn='#c89a62', mtn2='#b07e4a', snow='#eee', hill='#e0b070',
                     hill2='#c08850', ground='#e8c48a', ground2='#c89a5e', light=1.05, cloud='#fff8ee')

def sea(pal, key, z=1250, y0=-40):
    P = PAL[pal]
    def fn(p, pw, ph, x0, yy0, rs):
        yy, xx = np.mgrid[0:ph, 0:pw].astype(np.float32)
        t = (yy/ph)[..., None]
        deep = C('#1e4a78') if pal != 'dusk' else C('#3a3a6a'); near = C('#2a6a98') if pal != 'dusk' else C('#5a4a78')
        c = C(P['hor'])*np.exp(-t*30) + (deep*(1-t) + near*t)*(1-np.exp(-t*30))
        n = fbm((ph, pw), 6, 8, seed=hash(key) % 97)[..., None]
        rip = np.sin(yy/(6+40*t[..., 0])*1.0 + n[..., 0]*12)[..., None]
        c = c*(0.85+0.25*n) + np.clip(rip-0.7, 0, 1)*0.5*C('#e8f4ff')
        g = np.clip(fbm((ph, pw), 4, 40, seed=5)-0.72, 0, 1)[..., None]*2.5*C('#fff4d8')*(1-t)   # sun glints
        save(os.path.basename(p)[:-4], gaussian_filter(np.clip(c+g, 0, 1), (0.8, 0.8, 0)), None)
    return lay(key, (-3600*z/1250, y0, 7200*z/1250, 2600*z/1250), z, 0.8, fn)

def dunes(key, z=3200):
    P = PAL['desert']
    def fn(p, pw, ph, x0, y0, rs):
        yy, xx = np.mgrid[0:ph, 0:pw].astype(np.float32)
        img = np.zeros((ph, pw, 3), np.float32); A = np.zeros((ph, pw), np.float32)
        for k, (amp, base, col, sd) in enumerate(((900, -200, P['hill'], 31), (600, 150, P['ground'], 32))):
            r = fbm1(pw, 5, 2, seed=sd); top = (base - amp*r - y0)*rs
            inside = yy >= top[None, :]
            slope = np.gradient(top)[None, :]
            sh = np.clip(1.0 - slope*0.15, 0.65, 1.2)[..., None]
            tex = fbm((ph, pw), 5, 30, seed=sd)[..., None]
            c = C(col)*sh*(0.9+0.15*tex)
            img = np.where(inside[..., None], c, img); A = np.maximum(A, inside.astype(np.float32))
        img = img*0.85 + C(P['hor'])*0.15
        save(os.path.basename(p)[:-4], gaussian_filter(img, (1.2, 1.2, 0)), gaussian_filter(A, 1.0)[..., None])
    return lay(key, (-7000, -1400, 14000, 4400), z, 0.9, fn)

def penang(key='pen'):      # dawn harbour: sky, hills, white town on the water, near sea
    return [PL.sky('dawn', key+'_sky'), PL.mountains('dawn', key+'_mtn'), PL.town(key+'_town'), sea('dawn', key+'_sea')]
def island(key='isl'):
    return [PL.sky('tropic' if 'tropic' in PL.PAL else 'day', key+'_sky'), sea('day', key+'_sea_far', z=3200, y0=-60), PL.ground('tropic', key+'_sand')]
def opensea(key='osea', pal='dusk'):
    return [PL.sky(pal, key+'_sky'), sea(pal, key+'_sea', z=1250, y0=-40)]
def desert(key='des'):
    return [PL.sky('desert', key+'_sky'), dunes(key+'_dunes'), PL.ground('desert', key+'_gnd')]
def heimat(key='hm'):      # a German town, flags out
    return albert('day', key, ruin=0.0)

# ------------------------------------------------------------------ ships (svg, waterline y=0, bow LEFT)
def _cruiser(s, nfun, flag, fake=False, burn=False):
    o = ''; L_ = 1500*s
    o += stroke([(-L_*0.25, -400*s), (-L_*0.25, -1550*s)], 22*s, INK) + stroke([(L_*0.55, -400*s), (L_*0.55, -1450*s)], 22*s, INK)
    o += stroke([(-L_*0.25, -1550*s), (L_*0.55, -1450*s)], 3*s+0.5, INK)
    xs = [(-0.12 + 0.17*i)*L_ for i in range(nfun)]
    for i, fx in enumerate(xs):
        isfake = fake and i == nfun-1
        if isfake:   # the FAKE funnel: canvas on a wooden frame, patched, a bit crooked, stitches
            pts = [(fx-75*s, -380*s), (fx+75*s, -380*s), (fx+110*s, -880*s), (fx-40*s, -905*s)]
            o += sshape(pts, '#c8b88a', 5*s+1, INK, 0.5, 2)
            for k in range(6): o += stroke([(fx-60*s+k*4*s, -420*s-k*80*s), (fx+70*s+k*6*s, -420*s-k*80*s)], 3*s, '#7a6a48', opacity=0.8)
            o += sshape([(fx-20*s, -600*s), (fx+40*s, -600*s), (fx+40*s, -680*s), (fx-20*s, -680*s)], '#a89a70', 3*s, INK, 0.3, 1)
            o += stroke([(fx+80*s, -860*s), (fx+170*s, -700*s)], 4*s, INK, opacity=0.6) + stroke([(fx-30*s, -880*s), (fx-130*s, -720*s)], 4*s, INK, opacity=0.6)
        else:
            o += sshape([(fx-70*s, -380*s), (fx+70*s, -380*s), (fx+80*s, -900*s), (fx-60*s, -900*s)], '#9aa2a8', 5*s+1, INK, 0.4, 1)
            o += fill([(fx-62*s, -900*s), (fx+80*s, -900*s), (fx+79*s, -840*s), (fx-61*s, -840*s)], '#1a1a1a', 0.3)
            o += f'<circle cx="{fx+20*s:.0f}" cy="{-1050*s:.0f}" r="{110*s:.0f}" fill="#4a4a52" opacity="0.35"/>'
    o += sshape([(-L_*0.45, -300*s), (L_*0.6, -300*s), (L_*0.55, -520*s), (-L_*0.3, -520*s)], '#aab2b8', 5*s+1, INK, 0.4, 2)
    o += sshape([(-L_*0.42, -520*s), (-L_*0.22, -520*s), (-L_*0.24, -720*s), (-L_*0.4, -720*s)], '#c4ccd0', 4*s+1, INK, 0.3, 1)
    for wx in range(-6, 8): o += circle(wx*L_/12, -400*s, 12*s, '#2a3036', 2*s)
    o += sshape([(-L_*1.12, -320*s), (-L_*0.95, 20*s), (L_*0.95, 20*s), (L_*1.05, -280*s)], '#7c858c', 6*s+1, INK, 0.5, 2)
    o += fill([(-L_*1.06, -60*s), (L_*0.98, -60*s), (L_*0.96, 10*s), (-L_*0.96, 10*s)], '#8a2a22', 0.3)
    for gx in (-L_*0.75, L_*0.75):
        o += sshape([(gx-100*s, -320*s), (gx+100*s, -320*s), (gx+80*s, -420*s), (gx-80*s, -420*s)], '#9aa2a8', 4*s+1, INK, 0.3, 1)
        o += stroke([(gx, -380*s), (gx-300*s if gx < 0 else gx+300*s, -400*s)], 26*s, INK) + stroke([(gx, -380*s), (gx-290*s if gx < 0 else gx+290*s, -400*s)], 16*s, '#5c656c')
    fx, fy = L_*1.02, -640*s
    o += stroke([(fx, -300*s), (fx, fy)], 8*s, INK)
    if flag == 'ger':     # German naval ensign: white, black cross, black-white-red canton
        o += sshape([(fx, fy), (fx+260*s, fy+10*s), (fx+255*s, fy+170*s), (fx, fy+160*s)], '#fbf6ea', 3*s, INK, 0.3, 1)
        o += fill([(fx+95*s, fy+2*s), (fx+125*s, fy+3*s), (fx+125*s, fy+166*s), (fx+95*s, fy+164*s)], '#1a1a1a', 0.2)
        o += fill([(fx, fy+68*s), (fx+258*s, fy+76*s), (fx+257*s, fy+98*s), (fx, fy+92*s)], '#1a1a1a', 0.2)
        for k, c in enumerate(('#1a1a1a', '#fbf6ea', '#c8302a')): o += fill([(fx, fy+k*22*s), (fx+90*s, fy+k*22*s), (fx+90*s, fy+(k+1)*22*s), (fx, fy+(k+1)*22*s)], c, 0.1)
    elif flag == 'rus':   # St Andrew's ensign: white with blue saltire
        o += sshape([(fx, fy), (fx+260*s, fy+10*s), (fx+255*s, fy+170*s), (fx, fy+160*s)], '#fbf6ea', 3*s, INK, 0.3, 1)
        o += stroke([(fx+10*s, fy+10*s), (fx+250*s, fy+160*s)], 26*s, '#2a4aa8') + stroke([(fx+250*s, fy+15*s), (fx+10*s, fy+155*s)], 26*s, '#2a4aa8')
    if burn:
        for k in range(5): o += f'<circle cx="{(-600+k*300)*s:.0f}" cy="{(-700-k*120)*s:.0f}" r="{(260+k*60)*s:.0f}" fill="#2a2426" opacity="0.6"/>'
        for k in range(4): o += f'<ellipse cx="{(-500+k*330)*s:.0f}" cy="{-430*s:.0f}" rx="{120*s:.0f}" ry="{160*s:.0f}" fill="#f08a2a" opacity="0.85"/>'
    return o
def ship_layer(key, kind, x, z, y=0, s=1.0, tilt=0, dy=0, flag='ger', burn=False, flip=False):
    a = int(round(tilt))
    k = f'{key}_{kind}_{a}_{flag}_{int(burn)}'
    svg = _cruiser(1.0, 4 if kind == 'emden' else 3, flag, fake=(kind == 'emden'), burn=burn)
    if a: svg = f'<g transform="rotate({a})">{svg}</g>'
    d = L(k, svg, (-2200, -2200, 4400, 2500), z, dx=x, dy=y+dy, s=s)
    d['flip'] = flip
    return d

def schooner(key, x, z, y=0, s=1.0, leak=0):
    o = sailing_ship(1.0, sails=True, hull='#6a4a2a', flag='ger', lumber=False)
    for px, py in ((-500, -120), (100, -90), (600, -140)):   # patches
        o += sshape([(px-60, py-40), (px+60, py-40), (px+60, py+40), (px-60, py+40)], '#9a7a4a', 4, INK, 0.3, 1)
        o += stroke([(px-60, py-40), (px+60, py+40)], 3, INK, opacity=0.6)
    for k, (lx, ly) in enumerate(((-300, -60), (300, -40), (800, -80))):   # leaks spurting
        ph = (leak + k*3) % 8
        o += stroke([(lx, ly), (lx + 80 + ph*10, ly - 60 + ph*12), (lx + 140 + ph*14, ly + 40)], 14, '#cfe6ff', opacity=0.9) + circle(lx + 150 + ph*14, ly + 50, 14, '#cfe6ff', 0)
    return L(f'{key}_sch_{leak % 8}', o, (-1700, -3000, 3600, 3200), z, dx=x, dy=y, s=s)

def splash(key, x, z, y=0, s=1.0, phase=0):
    o = ''
    for k in range(9):
        a = -math.pi/2 + (k - 4)*0.28; r = (500 + 200*math.sin(k*1.7))*(0.4 + phase)
        o += stroke([(0, 0), (r*math.cos(a), r*math.sin(a)*1.6)], 70, '#e8f4ff', opacity=0.8)
    o += f'<ellipse cx="0" cy="-200" rx="{300+500*phase:.0f}" ry="{220+300*phase:.0f}" fill="#f4f8ff" opacity="0.7"/>'
    return L(f'{key}_spl_{int(phase*10)}', o, (-1200, -2200, 2400, 2400), z, dx=x, dy=y, s=s)

# ------------------------------------------------------------------ props
def railing(key, z=650, col='#f2ece0'):
    o = stroke([(-3000, -900), (3000, -900)], 60, INK) + stroke([(-3000, -900), (3000, -900)], 44, col)
    for x in range(-3000, 3001, 220): o += stroke([(x, -900), (x, 0)], 34, INK) + stroke([(x, -900), (x, 0)], 22, col)
    o += stroke([(-3000, -60), (3000, -60)], 50, INK) + stroke([(-3000, -60), (3000, -60)], 36, col)
    return dict(L(key, o, (-3100, -960, 6200, 1000), z), fg=True)
def potted_palm(key, x, z):
    o = sshape([(-150, -320), (150, -320), (110, 0), (-110, 0)], '#b0603a', 6, INK, 0.3, 1)
    for a in range(-80, 81, 32):
        r = math.radians(a - 90); o += shape([(0, -300), (420*math.cos(r) - 40, -300 + 520*math.sin(r)), (420*math.cos(r) + 40, -300 + 520*math.sin(r))], '#3a8a3a', 4, INK, 0.3, 1)
    return dict(L(key, o, (-560, -900, 1120, 920), z, dx=x), fg=True)
def tea_table(key, x, z):
    o = sshape([(-420, -520), (420, -520), (400, -480), (-400, -480)], '#fbf6ea', 5, INK, 0.3, 1) + stroke([(0, -480), (0, 0)], 30, '#6a4a2a') + stroke([(-200, 0), (200, 0)], 26, '#6a4a2a')
    o += shape([(-120, -640), (40, -640), (60, -520), (-140, -520)], '#e8e0f0', 4, INK, 0.3, 1) + stroke([(40, -600), (140, -660)], 12, INK)
    o += shape([(200, -580), (300, -580), (290, -520), (210, -520)], '#c8302a', 3, INK, 0.2, 1)
    return dict(L(key, o, (-460, -700, 920, 720), z, dx=x), fg=True)
def crates(key, x, z, n=3):
    o = ''
    for k in range(n):
        bx = k*330 - 200; by = -(k % 2)*300
        o += sshape([(bx-150, by-300), (bx+150, by-300), (bx+150, by), (bx-150, by)], '#a8783a', 5, INK, 0.3, 1) + stroke([(bx-150, by-300), (bx+150, by)], 8, '#6a4a20') + stroke([(bx+150, by-300), (bx-150, by)], 8, '#6a4a20')
    return dict(L(key, o, (-420, -640, 1240, 660), z, dx=x), fg=True)
def barrel(key, x, z):
    o = sshape([(-130, -360), (130, -360), (150, -180), (130, 0), (-130, 0), (-150, -180)], '#8a5a2a', 5, INK, 0.3, 1) + stroke([(-145, -260), (145, -260)], 10, '#3a3a40') + stroke([(-145, -90), (145, -90)], 10, '#3a3a40')
    return dict(L(key, o, (-180, -400, 360, 420), z, dx=x), fg=True)
def rope(key, x, z):
    o = ''.join(f'<ellipse cx="0" cy="{-40-k*26}" rx="{220-k*20}" ry="{60-k*4}" fill="none" stroke="#1a1410" stroke-width="22"/><ellipse cx="0" cy="{-40-k*26}" rx="{220-k*20}" ry="{60-k*4}" fill="none" stroke="#c8a060" stroke-width="12"/>' for k in range(5))
    return dict(L(key, o, (-260, -240, 520, 260), z, dx=x), fg=True)
def bunting(key, z=1600, y=-1900):
    o = ''
    for row, yy in enumerate((y, y+350)):
        pts = [(-4000 + i*200, yy + 120*math.sin(i*0.35 + row)) for i in range(41)]
        o += stroke(pts, 8, INK)
        for i, (px, py) in enumerate(pts[:-1]):
            c = ('#1a1a1a', '#fbf6ea', '#c8302a')[i % 3]
            o += shape([(px+20, py), (px+180, py+6), (px+100, py+170)], c, 3, INK, 0.2, 1)
    return dict(L(key, o, (-4100, y-200, 8200, 900), z), fg=False)
def confetti(key, f, z=700):
    rng = np.random.default_rng(3); o = ''
    for i in range(90):
        x = rng.uniform(-1500, 1500); y = (rng.uniform(-2600, 400) + f*14*rng.uniform(0.6, 1.4)) % 3000 - 2600
        c = ('#f6c43a', '#c8302a', '#fbf6ea', '#3a8ad0')[i % 4]
        o += f'<rect x="{x:.0f}" y="{y:.0f}" width="34" height="18" fill="{c}" transform="rotate({(i*37+f*9)%180} {x:.0f} {y:.0f})"/>'
    return dict(L(f'{key}_{f%60}', o, (-1600, -2700, 3200, 3200), z), fg=True)
def sun_layer(key='desun', z=8000):
    o = circle(0, 0, 900, '#fff2c0', 0) + f'<circle cx="0" cy="0" r="1400" fill="#fff6d8" opacity="0.35"/>'
    return L(key, o, (-1500, -1500, 3000, 3000), z, dx=1800, dy=-5200)
def mapbox():   # simple map: Indian Ocean / Arabia / Turkey, with places
    w, h = 3000, 3400; o = sshape([(-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2)], '#8ac0e0', 10)
    land = '#e8d6a8'
    o += shape([(-1500, -1700), (-200, -1700), (-100, -1300), (-500, -1250), (-900, -1300), (-1500, -1200)], land, 5, INK, 0.3, 1)      # Turkey
    o += shape([(-1500, -1150), (-700, -1150), (-300, -700), (-200, -300), (-500, 0), (-900, -100), (-1300, -500), (-1500, -500)], land, 5, INK, 0.3, 1)   # Arabia
    o += shape([(-1500, -480), (-1300, -400), (-1100, 0), (-1500, 300)], '#d8c690', 5, INK, 0.3, 1)   # Africa edge
    o += shape([(100, -900), (700, -900), (600, -300), (350, 200), (150, -300)], land, 5, INK, 0.3, 1)   # India
    o += shape([(800, 300), (1100, 450), (1400, 800), (1300, 900), (900, 550)], land, 5, INK, 0.3, 1)   # Sumatra
    o += circle(1150, 1450, 30, land, 4)   # Cocos
    for txt, x, y in (('CONSTANTINOPLE', -800, -1480), ('ARABIA', -800, -650), ('INDIA', 380, -650), ('SUMATRA', 1050, 300), ('COCOS', 1150, 1560)):
        o += text(x, y, txt, 80, INK, font='Luckiest Guy')
    return [L('emden_map', o, (-w/2-20, -h/2-20, w+40, h+40), 3000)]
ROUTE = [(1150, 1450), (1150, 760), (600, 900), (-200, 200), (-700, -250), (-900, -700), (-800, -1300)]
def news_hero(z=650):
    o = sshape([(-700, -1000), (700, -1000), (700, 0), (-700, 0)], '#f2ead2', 8) + text(0, -880, 'BERLINER ZEITUNG', 86, INK, font='Luckiest Guy') + stroke([(-640, -840), (640, -840)], 8, INK)
    o += text(0, -680, 'THE EMDEN', 170, '#8a1e1e', font='Luckiest Guy') + text(0, -510, 'MEN ARE HOME!', 150, '#8a1e1e', font='Luckiest Guy')
    for k in range(6): o += stroke([(-600, -400 + k*52), (600, -400 + k*52)], 6, '#6a6458', opacity=0.6)
    return dict(L('news_hero', o, (-760, -1060, 1520, 1120), z), fg=True)
