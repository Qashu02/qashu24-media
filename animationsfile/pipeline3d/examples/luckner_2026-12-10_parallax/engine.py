"""2.5D parallax compositor: painted SVG layers at depths + toon characters, camera with x/y/z/zoom/roll."""
import sys, os, math, json, hashlib, subprocess
sys.path.insert(0, "/home/claude/work")
import numpy as np
from PIL import Image, ImageFilter
from toon import raster, head_png, body_png, HEAD_BOX, BODY_BOX, HEAD_AT, SCALE as CS
from kit.ink import svg_doc

W, H = 1440, 2560
F = 1000.0
LCACHE = "/home/claude/work/cache_layers"; os.makedirs(LCACHE, exist_ok=True)
_img = {}

def load(path):
    if path not in _img:
        im = Image.open(path).convert("RGBA"); im.load(); _img[path] = im
    return _img[path]

def svg_layer(key, svg, box, z, res=1.35):
    """box = world (x0,y0,w,h) at depth z. returns layer dict"""
    rs = F / z * res
    key = f"{key}_z{int(z)}"
    path = f"{LCACHE}/{key}.png"
    if not os.path.exists(path):
        doc = svg_doc(svg, box[0], box[1], box[2], box[3], rs)
        tp = f"{path}.{os.getpid()}"
        open(tp + ".svg", "w").write(doc)
        subprocess.run(["rsvg-convert", "-o", tp + ".png", tp + ".svg"], check=True); os.remove(tp + ".svg"); os.replace(tp + ".png", path)
    return dict(path=path, x0=box[0], y0=box[1], rs=rs, z=z)

# ---- characters -> composed image (body + head), anchor at feet
_cc = {}
def char_img(c, st):
    """st: expr, mouth, armF, armB, walk, tilt(deg), bob(px), gaze, flip"""
    key = (c["name"], st.get("expr", "smug"), st.get("mouth", "closed"), st.get("armF", "down"), st.get("armB", "down"),
           st.get("walk", 0.0), round(st.get("tilt", 0)), tuple(st.get("gaze", (1, 0))))
    if key in _cc: return _cc[key]
    b = load(body_png(c, key[3], key[4], key[5]))
    h = load(head_png(c, key[1], key[2], key[7]))
    if key[6]: h = h.rotate(-key[6], resample=Image.BICUBIC, expand=False, center=((-HEAD_BOX[0])*CS, (-HEAD_BOX[1]+200)*CS))
    hx = (HEAD_AT[0] + HEAD_BOX[0] - BODY_BOX[0]) * CS; hy = (HEAD_AT[1] + HEAD_BOX[1] - BODY_BOX[1]) * CS
    mg = int(max(0, -hy)) + 4
    im = Image.new("RGBA", (b.width, b.height + mg), (0, 0, 0, 0))
    im.alpha_composite(b, (0, mg))
    hl = h.crop((max(0, -int(hx)), 0, h.width, h.height))
    im.alpha_composite(hl, (max(0, int(hx)), int(hy) + mg))
    im.info["mg"] = mg
    if len(_cc) > 400: _cc.clear()
    _cc[key] = im
    return im

def char_layer(c, st, x, y, z, s=1.0):
    """character standing with feet at world (x,y) at depth z; s = size factor (1.0 = ~1080 units tall)"""
    return dict(char=c, st=st, x=x, y=y, z=z, s=s)

_gh = {}
def ghostify(im, col=(200, 235, 255)):
    k = id(im)
    if k in _gh: return _gh[k]
    a = im.getchannel("A")
    g = Image.new("RGBA", im.size, col + (0,))
    lum = im.convert("L").point(lambda v: 150 + v*0.42)
    tint = Image.merge("RGBA", (lum.point(lambda v: min(255, v*col[0]/235)), lum.point(lambda v: min(255, v*col[1]/235)), lum.point(lambda v: min(255, v*col[2]/235)), a.point(lambda v: int(v*0.82))))
    pad = 60
    big = Image.new("RGBA", (im.width + 2*pad, im.height + 2*pad), (0, 0, 0, 0))
    glow = Image.new("RGBA", big.size, col + (0,))
    ga = Image.new("L", big.size, 0); ga.paste(a, (pad, pad)); ga = ga.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(min(255, v*1.4)))
    glow.putalpha(ga)
    big.alpha_composite(glow); big.alpha_composite(tint, (pad, pad))
    big.info["mg"] = im.info.get("mg", 0) + pad; big.info["padx"] = pad
    if len(_gh) > 40: _gh.clear()
    _gh[k] = big
    return big

# ---- camera / render
def put(canvas, im, cx, cy, sc, rot=0.0, flip=False, alpha=1.0):
    """paste im scaled by sc with its top-left at (cx,cy) screen"""
    w, h = int(im.width*sc + 0.5), int(im.height*sc + 0.5)
    if w < 2 or h < 2: return
    # clip to canvas to save work
    if cx > W or cy > H or cx + w < 0 or cy + h < 0: return
    if w > 9000 or h > 12000:
        # crop source before scaling for huge zoom
        sx0 = max(0, int(-cx/sc)); sy0 = max(0, int(-cy/sc))
        sx1 = min(im.width, int((W-cx)/sc)+2); sy1 = min(im.height, int((H-cy)/sc)+2)
        if sx1 <= sx0 or sy1 <= sy0: return
        im = im.crop((sx0, sy0, sx1, sy1)); cx += sx0*sc; cy += sy0*sc
        w, h = int(im.width*sc + 0.5), int(im.height*sc + 0.5)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    r = im.resize((max(1, w), max(1, h)), Image.BILINEAR)
    if alpha < 1:
        a = r.getchannel("A").point(lambda v: int(v*alpha)); r.putalpha(a)
    canvas.alpha_composite(r, (int(round(cx)), int(round(cy)))) if cx >= 0 and cy >= 0 and cx + w <= W and cy + h <= H else _paste_clip(canvas, r, int(round(cx)), int(round(cy)))

def _paste_clip(canvas, r, x, y):
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + r.width), min(H, y + r.height)
    if x1 <= x0 or y1 <= y0: return
    canvas.alpha_composite(r.crop((x0-x, y0-y, x1-x, y1-y)), (x0, y0))

def render(layers, cam, bg="#000000"):
    """cam: dict x,y,z,zoom,roll. layers drawn far->near."""
    canvas = Image.new("RGBA", (W, H), bg)
    cx, cy, cz, zm = cam["x"], cam["y"], cam.get("z", 0.0), cam.get("zoom", 1.0)
    for L in sorted(layers, key=lambda L: -L["z"]):
        d = L["z"] - cz
        if d <= 30: continue
        k = F / d * zm
        if "char" in L:
            im = char_img(L["char"], L["st"])
            if L.get("ghost"): im = ghostify(im)
            s = L.get("s", 1.0)
            sc = k * s / CS
            fx = (L["x"] - cx) * k + W/2; fy = (L["y"] - cy) * k + H/2
            flip = L["st"].get("flip", False)
            bob = L["st"].get("bob", 0) * k * s
            ax = (-BODY_BOX[0]) * CS + im.info.get('padx', 0)
            ox = fx - (im.width - ax if flip else ax) * sc
            oy = fy - ((-BODY_BOX[1]) * CS + im.info.get('mg', 0)) * sc + bob
            if L.get("rot"):
                im2 = im.rotate(L["rot"], resample=Image.BICUBIC, expand=True)
                put(canvas, im2, fx - im2.width*sc/2, fy - im2.height*sc/2, sc, flip=flip, alpha=L.get("alpha", 1))
            else:
                put(canvas, im, ox, oy, sc, flip=flip, alpha=L.get("alpha", 1))
        else:
            im = load(L["path"])
            sc = k / L["rs"] * L.get("s", 1.0)
            ox = (L["x0"] + L.get("dx", 0) - cx) * k + W/2; oy = (L["y0"] + L.get("dy", 0) - cy) * k + H/2
            put(canvas, im, ox, oy, sc, flip=L.get("flip", False), alpha=L.get("alpha", 1))
    if cam.get("roll"):
        canvas = canvas.rotate(cam["roll"], resample=Image.BICUBIC, expand=False, fillcolor=bg)
        # roll leaves corners: zoom slightly
        z2 = 1 + abs(math.sin(math.radians(cam["roll"]))) * 0.9
        cw, ch = W/z2, H/z2
        canvas = canvas.crop((int((W-cw)/2), int((H-ch)/2), int((W+cw)/2), int((H+ch)/2))).resize((W, H), Image.BILINEAR)
    return canvas

def ease(t, kind="io"):
    t = min(1, max(0, t))
    if kind == "lin": return t
    if kind == "in": return t*t*t
    if kind == "out": return 1 - (1-t)**3
    return t*t*(3-2*t)

def lerp_cam(a, b, t):
    return {k: a.get(k, 0 if k != "zoom" else 1) + (b.get(k, 0 if k != "zoom" else 1) - a.get(k, 0 if k != "zoom" else 1))*t for k in set(a) | set(b)}
