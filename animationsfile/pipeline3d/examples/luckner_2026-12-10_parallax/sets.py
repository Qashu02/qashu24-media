"""Hand-painted graphic sets (flat colour planes, soft gradients, crisp ink edges, haze) as parallax layers."""
import sys, math
sys.path.insert(0, "/home/claude/work")
from kit.ink import *
from engine import svg_layer


def sshape(pts, col, w=4.0, ink=INK, amt=0, breaks=0, skip=None):
    """sharp-cornered hand-inked polygon (architecture, flags, crates)"""
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{col}" stroke="{ink}" stroke-width="{w:.1f}" stroke-linejoin="round"/>'

def grad(id_, stops, vertical=True):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    xy = 'x1="0" y1="0" x2="0" y2="1"' if vertical else 'x1="0" y1="0" x2="1" y2="0"'
    return f'<defs><linearGradient id="{id_}" {xy}>{s}</linearGradient></defs>'
def rgrad(id_, stops, cx=0.5, cy=0.5, r=0.5):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<defs><radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">{s}</radialGradient></defs>'
def rect(x, y, w, h, fillc, op=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fillc}" opacity="{op}"/>'
def poly(pts, col, op=1):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{col}" opacity="{op}"/>'

# ------------------------------------------------------------------ skies / sea
SUNSET = [(0, "#3a3f7a"), (0.35, "#c45a7a"), (0.62, "#f08a5a"), (0.8, "#f8c070"), (1, "#fbe0a0")]
DAY = [(0, "#4a8ad0"), (0.5, "#8cc4ea"), (0.85, "#cfe8f2"), (1, "#f4f0dc")]
DAWN = [(0, "#5a6aa0"), (0.5, "#a8a0c0"), (0.8, "#e8b8a0"), (1, "#f4dcb8")]

def sky(key, pal, z=9000, sun=None, clouds=True, horizon=0):
    w = 1440*z/1000*1.8; h = 2560*z/1000*1.6
    x0, y0 = -w/2, -h*0.75 + horizon
    o = grad(key+"g", pal) + f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="url(#{key}g)"/>'
    seed(key)
    if sun:
        sx, sy, sr, sc = sun
        o += rgrad(key+"s", [(0, "#fff6d0"), (0.4, sc), (1, sc+"00")])
        o += f'<circle cx="{sx}" cy="{sy}" r="{sr*3}" fill="url(#{key}s)" opacity="0.7"/>'
        o += f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#fff4cc"/>'
    if clouds:
        for i in range(7):
            cx = x0 + w*(0.08 + 0.14*i) + R(-200, 200)*z/3000; cy = y0 + h*R(0.18, 0.5)
            cw = R(500, 1100)*z/3000; ch = cw*0.18
            col = "#fbd8c0" if pal is SUNSET else "#ffffff"
            o += poly([(cx-cw, cy), (cx-cw*0.6, cy-ch), (cx-cw*0.1, cy-ch*1.4), (cx+cw*0.5, cy-ch*0.9), (cx+cw, cy)], col, 0.55)
    return svg_layer(key, o, (x0, y0, w, h), z)

def sea(key, z0, col_far, col_near, horizon_y=0, z=6000, glint="#ffe6b0"):
    w = 1440*z/1000*1.8; h = 2560*z/1000*0.9
    x0, y0 = -w/2, horizon_y
    o = grad(key+"g", [(0, col_far), (1, col_near)]) + f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="url(#{key}g)"/>'
    seed(key)
    for i in range(60):
        yy = y0 + h*(i/60)**1.8
        xx = x0 + R(0, w)
        ln = R(80, 400)*(0.3 + (i/60)*2)*z/3000
        o += stroke([(xx, yy), (xx+ln, yy)], max(2, 4*(i/60)*z/3000), glint if R() < 0.35 else "#ffffff", opacity=0.35)
    o += stroke([(x0, y0), (x0+w, y0)], 3*z/3000, "#ffffff", opacity=0.4)
    return svg_layer(key, o, (x0, y0, w, h), z)

# ------------------------------------------------------------------ ships
def sailing_ship(scale=1.0, sails=True, hull="#1e3a34", stripe="#e8d8b0", flag="nor", lumber=True, tilt=0, wreck=False):
    """side view facing right, waterline y=0, length ~2400*scale"""
    s = scale; o = ""
    seed("ship" + flag + str(wreck))
    L = 1200*s
    hullp = [(-L, -260*s), (-L*0.96, -40*s), (-L*0.8, 30*s), (L*0.8, 30*s), (L*1.0, -80*s), (L*1.18, -300*s), (L*0.7, -250*s), (-L*0.5, -240*s)]
    # masts + sails behind rigging
    for i, mx in enumerate([-L*0.55, 0, L*0.5]):
        top = -2100*s if i == 1 else -1900*s
        o += stroke([(mx, -240*s), (mx, top)], 30*s, INK, taper=(0, 0)) + stroke([(mx, -240*s), (mx, top)], 20*s, "#8a5a32", taper=(0, 0))
        if sails and not wreck:
            for j, (y1, y2, ww) in enumerate([(-500, -880, 420), (-920, -1260, 360), (-1300, -1600, 300), (-1640, -1850, 230)]):
                if i != 1 and j == 3: continue
                y1 *= s; y2 *= s; ww *= s
                sail = [(mx-ww, y2), (mx+ww, y2), (mx+ww*1.08, (y1+y2)/2), (mx+ww*0.98, y1), (mx, y1+30*s), (mx-ww*0.98, y1), (mx-ww*1.04, (y1+y2)/2)]
                o += shape(sail, "#f4ead2", 5*s+1, INK, 0.6, 2)
                o += fill([(mx-ww, y2), (mx-ww*0.3, y2), (mx-ww*0.5, y1+10*s), (mx-ww*0.98, y1), (mx-ww*1.04, (y1+y2)/2)], "#d8c8a4", 0.4, opacity=0.8)
                o += stroke([(mx-ww*1.1, y2), (mx+ww*1.1, y2)], 12*s, INK, taper=(0, 0))
        elif wreck:
            o += stroke([(mx-200*s, top*0.6), (mx+180*s, top*0.6+60*s)], 10*s, INK)
    # rigging lines
    for mx in [-L*0.55, 0, L*0.5]:
        o += stroke([(mx, -1700*s), (-L*0.95, -250*s)], 3*s+0.5, INK, opacity=0.7) if mx < 0 else stroke([(mx, -1700*s), (L*1.15, -290*s)], 3*s+0.5, INK, opacity=0.7)
    o += stroke([(L*1.18, -300*s), (L*1.75, -620*s)], 20*s, "#8a5a32")  # bowsprit
    o += shape(hullp, hull, 6*s+1, INK, 0.5, 2)
    o += fill([(-L*0.96, -120*s), (L*1.05, -120*s), (L*1.0, -80*s), (-L*0.94, -80*s)], stripe, 0.4)
    for px in range(-8, 9): o += circle(px*L/10, -170*s, 14*s, "#0e1e1a", 2*s)
    o += stroke([(-L, -260*s), (-L*0.5, -240*s), (L*0.7, -250*s), (L*1.18, -300*s)], 8*s, "#c9a060", taper=(0, 0))
    if lumber:
        for k in range(3):
            lx = -L*0.3 + k*L*0.35
            o += shape([(lx-180*s, -250*s), (lx+180*s, -250*s), (lx+180*s, -380*s), (lx-180*s, -380*s)], "#d8a060", 3*s+1, INK, 0.3, 1)
            for yy in (-290, -335): o += stroke([(lx-180*s, yy*s), (lx+180*s, yy*s)], 2*s+0.5, "#8a5a32")
    # flag at stern
    fx, fy = -L*0.98, -560*s
    o += stroke([(fx, -260*s), (fx, fy)], 8*s, INK)
    if flag == "nor":
        o += shape([(fx, fy), (fx+200*s, fy+10*s), (fx+190*s, fy+130*s), (fx, fy+120*s)], "#c8302a", 3*s, INK, 0.3, 1)
        o += fill([(fx+50*s, fy), (fx+80*s, fy), (fx+80*s, fy+124*s), (fx+50*s, fy+122*s)], "#fbf6ea", 0.2) + fill([(fx, fy+48*s), (fx+196*s, fy+56*s), (fx+194*s, fy+76*s), (fx, fy+70*s)], "#fbf6ea", 0.2)
        o += fill([(fx+58*s, fy), (fx+72*s, fy), (fx+72*s, fy+124*s), (fx+58*s, fy+122*s)], "#243a8a", 0.2) + fill([(fx, fy+55*s), (fx+196*s, fy+62*s), (fx+194*s, fy+70*s), (fx, fy+64*s)], "#243a8a", 0.2)
    if tilt: o = f'<g transform="rotate({tilt})">{o}</g>'
    return o

def warship(scale=1.0):
    """British cruiser, side view facing LEFT, waterline 0, length ~3000*scale"""
    s = scale; o = ""; seed("warship")
    L = 1500*s
    o += stroke([(-L*0.2, -400*s), (-L*0.2, -1500*s)], 22*s, INK) + stroke([(L*0.5, -400*s), (L*0.5, -1400*s)], 22*s, INK)
    o += stroke([(-L*0.2, -1500*s), (L*0.5, -1400*s)], 3*s+0.5, INK) + stroke([(-L*0.2, -1500*s), (-L*1.05, -320*s)], 3*s+0.5, INK, opacity=0.6)
    for fx in (-L*0.05, L*0.15, L*0.35):
        o += sshape([(fx-70*s, -380*s), (fx+70*s, -380*s), (fx+80*s, -900*s), (fx-60*s, -900*s)], "#9aa2a8", 5*s+1, INK, 0.4, 1)
        o += fill([(fx-62*s, -900*s), (fx+80*s, -900*s), (fx+79*s, -840*s), (fx-61*s, -840*s)], "#1a1a1a", 0.3)
        o += fill([(fx+20*s, -900*s), (fx+80*s, -900*s), (fx+76*s, -390*s), (fx+30*s, -390*s)], "#6a7278", 0.3, opacity=0.6)
    o += sshape([(-L*0.45, -300*s), (L*0.6, -300*s), (L*0.55, -520*s), (-L*0.3, -520*s)], "#aab2b8", 5*s+1, INK, 0.4, 2)
    o += sshape([(-L*0.42, -520*s), (-L*0.22, -520*s), (-L*0.24, -700*s), (-L*0.4, -700*s)], "#c4ccd0", 4*s+1, INK, 0.3, 1)
    for wx in range(-6, 8): o += circle(wx*L/12, -400*s, 12*s, "#2a3036", 2*s)
    hullp = [(-L*1.12, -320*s), (-L*0.95, 20*s), (L*0.95, 20*s), (L*1.05, -280*s)]
    o += sshape(hullp, "#7c858c", 6*s+1, INK, 0.5, 2)
    o += fill([(-L*1.06, -60*s), (L*0.98, -60*s), (L*0.96, 10*s), (-L*0.96, 10*s)], "#8a2a22", 0.3)
    o += fill([(-L*0.8, -280*s), (L*1.0, -280*s), (L*0.97, -200*s), (-L*0.8, -200*s)], "#5c656c", 0.3, opacity=0.7)
    for gx in (-L*0.75, L*0.75):
        o += sshape([(gx-100*s, -320*s), (gx+100*s, -320*s), (gx+80*s, -420*s), (gx-80*s, -420*s)], "#9aa2a8", 4*s+1, INK, 0.3, 1)
        o += stroke([(gx, -380*s), (gx-300*s if gx < 0 else gx+300*s, -400*s)], 26*s, INK) + stroke([(gx, -380*s), (gx-290*s if gx < 0 else gx+290*s, -400*s)], 16*s, "#5c656c")
    # white ensign
    fx, fy = L*1.0, -600*s
    o += stroke([(fx, -300*s), (fx, fy)], 8*s, INK)
    o += sshape([(fx, fy), (fx+220*s, fy+10*s), (fx+215*s, fy+140*s), (fx, fy+130*s)], "#fbf6ea", 3*s, INK, 0.3, 1)
    o += fill([(fx+100*s, fy+2*s), (fx+120*s, fy+3*s), (fx+120*s, fy+136*s), (fx+100*s, fy+134*s)], "#c8302a", 0.2)
    o += fill([(fx, fy+58*s), (fx+218*s, fy+66*s), (fx+217*s, fy+82*s), (fx, fy+76*s)], "#c8302a", 0.2)
    o += fill([(fx, fy), (fx+100*s, fy+4*s), (fx+100*s, fy+66*s), (fx, fy+62*s)], "#243a8a", 0.2)
    return o

def launch(scale=1.0, col="#a86a3a"):
    s = scale; seed("launch")
    o = sshape([(-300*s, -120*s), (-280*s, 10*s), (260*s, 10*s), (340*s, -140*s)], col, 5*s+1, INK, 0.4, 1)
    o += fill([(-290*s, -60*s), (320*s, -70*s), (300*s, -30*s), (-286*s, -30*s)], "#fbf6ea", 0.3)
    o += stroke([(-250*s, -120*s), (-250*s, -330*s)], 12*s, INK)
    return o
