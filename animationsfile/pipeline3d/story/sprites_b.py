"""Per-frame kit sprites for the Judge Roy Bean short. Writes PNGs under PROJ/public/sprites/<name>/ and PROJ/src/sprites.json."""
import sys, os, math, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "../.."))); sys.path.insert(0, HERE)
from PIL import Image, ImageDraw
from kit.rig import char_layers, blit, Mt, Ms
import cast_b

PROJ = "/home/claude/bean/proj"
OUT = os.path.join(PROJ, "public", "sprites")
G_STAND = dict(x0=-560, x1=560, y0=-1330, y1=40)

def spring(f, f0, a, b, k=0.3, w=0.8):
    if f < f0: return a
    d = f - f0; return b + (a - b)*math.exp(-k*d)*math.cos(w*d)
def springs(f, ks):
    v = ks[0][1]
    for t, val in ks[1:]:
        if f >= t: v = spring(f, t, v, val)
    return v
def pick(f, ks):
    v = ks[0][1]
    for t, val in ks:
        if f >= t: v = val
    return v
def E(f, ks, off=0):
    e = pick(f, ks)
    if isinstance(e, tuple): e, m = e
    else: m = None
    if e in ("neutral", "joy", "smug") and (f + off) % 79 < 4: return "blink", m
    return e, m

def bean(f):
    if f < 55:   # hook: pistol raised over the body
        e, m = E(f, [(0, ("smug", "closed"))], 3)
        return dict(expr=e, mouth=m, armF=("raise", springs(f, [(0, 0.3), (6, 0)])), armB=("hip", 0), lean=0.06, head_rot=-0.08, flip=True)
    if f < 113:  # the $40
        e, m = E(f, [(55, ("smug", "smile"))], 3)
        return dict(expr=e, mouth=m, armF=("out", springs(f, [(55, -0.4), (60, 0)]) + 0.03*math.sin(f*0.3)), armB=("hip", 0), flip=True)
    if f < 296:  # porch hero
        e, m = E(f, [(113, ("smug", "closed")), (232, ("smug", "smile"))], 3)
        return dict(expr=e, mouth=m, armF=(pick(f, [(0, "hip"), (232, "point")]), springs(f, [(0, 0), (232, 0.4), (238, 0)])), armB=("hip", 0),
                    head_rot=springs(f, [(0, 0), (232, -0.08)]), flip=f >= 232)
    if f < 533:  # behind the bar: slam the pistol
        sl = 338 <= f < 372
        e, m = E(f, [(296, ("neutral", "closed")), (338, ("anger", "closed")), (380, ("smug", "closed"))], 3)
        if sl:
            return dict(expr=e, mouth=m, armF=("raise" if f < 346 else "hold", 0.0 if f < 346 else springs(f, [(346, -0.5), (350, 0.15)])), armB=("hip", 0), lean=0.05 if f >= 346 else -0.03, flip=True)
        return dict(expr=e, mouth=m, armF=("hold", 0.15), armB=("hip", 0), flip=True)
    if f < 608:  # at the body
        e, m = E(f, [(533, ("neutral", "closed")), (575, ("smug", "smile"))], 3)
        return dict(expr=e, mouth=m, armF=(pick(f, [(0, "chest"), (575, "out")]), springs(f, [(0, 0), (575, 0.3), (580, 0.1)])), armB=("hip", 0), lean=0.22, head_rot=0.12, flip=True)
    if f < 741:  # Guilty! / $40
        if f < 650:
            e, m = E(f, [(608, ("anger", "closed")), (640, ("anger", "wide"))], 3)
            return dict(expr=e, mouth=m, armF=("raise" if f < 640 else "hold", springs(f, [(608, 0.2), (614, 0), (640, -0.5), (644, 0.15)])), armB=("hip", 0),
                        lean=0.06 if f >= 640 else -0.04, head_dy=springs(f, [(0, 0), (640, 14), (646, 0)]), flip=True)
        e, m = E(f, [(650, ("smug", "closed")), (697, ("joy", "smile"))], 3)
        return dict(expr=e, mouth=m, armF=(pick(f, [(0, "hold"), (697, "out")]), springs(f, [(650, 0.1), (697, 0.4), (702, 0)]) + 0.02*math.sin(f*0.4)), armB=("hip", 0), flip=False)
    if f < 900:
        e, m = E(f, [(741, ("smug", "closed")), (845, ("joy", "smile"))], 3)
        return dict(expr=e, mouth=m, armF=(pick(f, [(0, "shrug"), (845, "drink")]), 0.03*math.sin(f*0.25)), armB=(pick(f, [(0, "shrug"), (845, "hip")]), 0), flip=True)
    if f < 1018:  # smitten with the portrait
        e, m = E(f, [(900, ("joy", "smile"))], 3)
        return dict(expr=e, mouth=m, armF=("chest", 0.02*math.sin(f*0.2)), armB=("hip", 0), head_rot=-0.1 + 0.03*math.sin(f*0.1), flip=True)
    e, m = E(f, [(1018, ("smug", "smile"))], 3)
    return dict(expr=e, mouth=m, armF=("point", springs(f, [(1018, 0.4), (1024, 0)])), armB=("hip", 0), head_rot=-0.06, flip=False)

def jury(i, f):
    if 533 <= f < 608:
        e, m = E(f, [(533, ("sad", "closed"))], i*11)
        return dict(expr=e, mouth=m, armF=("chest", 0), armB=("down", 0), head_rot=0.1, flip=i % 2 == 0)
    if 640 <= f < 700:
        if i in (0, 2): return dict(expr="shock", mouth="o", armF=("raise", 0.2), armB=("down", 0), head_dy=-16, flip=i % 2 == 1)
        return dict(expr="joy", mouth="smile", armF=("chest", 0), armB=("hip", 0), flip=i % 2 == 1)
    if 741 <= f < 795:
        e, m = E(f, [(741, ("neutral", "closed"))], i*11)
        return dict(expr=e, mouth=m, armF=("shrug", 0), armB=("shrug", 0), flip=i % 2 == 1)
    if i == 0 and 872 <= f < 900:
        e, m = E(f, [(872, ("joy", "smile"))], 7)
        return dict(expr=e, mouth=m, armF=("drink", springs(f, [(872, 0.3), (878, 0)])), armB=("hip", 0), head_rot=-0.15, flip=False)
    e, m = E(f, [(0, ("neutral", "closed")), (300, (["smug", "neutral", "joy", "smug"][i], "closed"))], i*11)
    return dict(expr=e, mouth=m, armF=(["drink", "chest", "hip", "down"][i], 0.02*math.sin(f*0.2 + i)), armB=("hip" if i % 2 else "down", 0), flip=i % 2 == 1)

def worker_walk(f):
    s = math.sin(f*0.42)
    return dict(expr="neutral", armF=("down", 0.15*s), armB=("down", -0.15*s), flip=False, bob=abs(s)*12)

def lillie(f):
    e, m = E(f, [(0, ("sad", "closed"))], 5)
    return dict(expr=e, mouth=m, armF=("chest", 0.02*math.sin(f*0.2)), armB=("down", 0), head_rot=0.05*math.sin(f*0.07), flip=True)

def q(v, s): return round(v/s)*s

def render_img(name, pose, scale, g):
    bob = pose.pop("bob", 0)
    W, H = int((g["x1"]-g["x0"])*scale), int((g["y1"]-g["y0"])*scale)
    fr = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    p = dict(pose); p.update(x=0, y=-bob, s=1.0)
    M = Ms(scale) @ Mt(-g["x0"], -g["y0"])
    for img, Mw in char_layers(name, p):
        blit(fr, img, M @ Mw)
    return fr

def sprite(name, f, pose, scale, g=G_STAND, folder=None):
    folder = folder or name
    pose = dict(pose)
    pose["breathe"] = q(math.sin(f*0.18), 0.5)*1.6
    for k in ("lean", "head_rot"):
        if k in pose: pose[k] = q(pose[k], 0.02)
    for k in ("head_dy",):
        if k in pose: pose[k] = q(pose[k], 4)
    for k in ("armF", "armB"):
        if k in pose: pose[k] = (pose[k][0], q(pose[k][1], 0.04))
    if "bob" in pose: pose["bob"] = q(pose["bob"], 3)
    key = json.dumps([name, pose, scale], sort_keys=True)
    h = hashlib.md5(key.encode()).hexdigest()[:12] + ".png"
    path = os.path.join(OUT, folder, h)
    if not os.path.exists(path):
        render_img(name, pose, scale, g).save(path, compress_level=3)
    return h

VIS = {"bean": [(0, 1108)], "jury0": [(296, 1018)], "jury1": [(296, 1018)], "jury2": [(296, 533), (608, 1018)], "jury3": [(296, 533), (608, 1018)],
       "worker_walk": [(430, 500)], "lillie": [(1108, 1200)]}
FN = {"bean": (bean, 1.1), "jury0": (lambda f: jury(0, f), 0.8), "jury1": (lambda f: jury(1, f), 0.8), "jury2": (lambda f: jury(2, f), 0.8),
      "jury3": (lambda f: jury(3, f), 0.8), "worker_walk": (worker_walk, 0.4), "lillie": (lillie, 0.9)}
SRC = {"worker_walk": "worker"}

def main():
    man = {}
    for n, (fn, sc) in FN.items():
        os.makedirs(os.path.join(OUT, n), exist_ok=True)
        m = {}
        for a, b in VIS[n]:
            for f in range(a, b):
                m[str(f)] = sprite(SRC.get(n, n), f, fn(f), sc, folder=n)
        man[n] = {"frames": m, "kind": "stand", "g": G_STAND}
        print(n, len(set(m.values())), flush=True)
    # lying worker: static, cropped tight and turned on its side (head to the left)
    os.makedirs(os.path.join(OUT, "worker_lie"), exist_ok=True)
    gl = dict(x0=-280, x1=280, y0=-1250, y1=30)
    im = render_img("worker", dict(expr="blink", armF=("chest", 0), armB=("chest", 0), breathe=0), 0.8, gl).rotate(90, expand=True)
    im.save(os.path.join(OUT, "worker_lie", "lie.png"))
    man["worker_lie"] = {"frames": {str(f): "lie.png" for f in list(range(0, 113)) + list(range(533, 608))}, "kind": "lie", "g": gl}
    # Lillie's painted portrait (head and shoulders on a warm oval)
    os.makedirs(os.path.join(OUT, "portrait"), exist_ok=True)
    gp = dict(x0=-300, x1=300, y0=-1260, y1=-540)
    bust = render_img("lillie", dict(expr="joy", mouth="smile", armF=("down", 0), armB=("down", 0), breathe=0), 1.0, gp)
    bg = Image.new("RGBA", bust.size, (58, 42, 34, 255)); d = ImageDraw.Draw(bg)
    d.ellipse([20, 20, bust.width - 20, bust.height - 20], fill=(214, 170, 128, 255), outline=(120, 80, 50, 255), width=8)
    bg.alpha_composite(bust)
    bg.save(os.path.join(OUT, "portrait", "p.png"))
    json.dump(man, open(os.path.join(PROJ, "src", "sprites.json"), "w"))

if __name__ == "__main__":
    main()
