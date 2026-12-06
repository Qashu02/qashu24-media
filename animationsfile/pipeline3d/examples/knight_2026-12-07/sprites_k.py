"""Per-frame kit sprites for the Sheriff Knight short. Uses audio/lines.json (frames) + audio/env.json (lip-sync)."""
import sys, os, math, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/work/celkit"); sys.path.insert(0, HERE)
from PIL import Image
from kit.rig import char_layers, blit, Mt, Ms
import cast_k

PROJ = "/home/claude/work/proj"
OUT = os.path.join(PROJ, "public", "sprites")
G_STAND = dict(x0=-560, x1=560, y0=-1330, y1=40)
A = "/home/claude/work/audio/"
L = json.load(open(A + "lines_f.json"))      # [[f0, f1, who], ...]
ENV = json.load(open(A + "env.json"))        # {"S": [..per frame..], "W": [...]}
DUR = json.load(open(A + "dur.json"))["frames"]
def s(i): return L[i][0]
def e(i): return L[i][1]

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
def blink(f, off, expr):
    return "blink" if expr in ("neutral", "joy", "smug", "anger") and (f + off) % 83 < 4 else expr

LIP = ["closed", "open", "wide", "o", "open", "wide"]
def lip(who, f, rest="closed"):
    env = ENV[who]
    a = env[f] if f < len(env) else 0
    if a < 0.12: return rest
    if a < 0.35: return "open"
    return "wide" if (f // 3) % 3 != 2 else "o"
def speaking(who, f):
    return any(a <= f < b and w == who for a, b, w in L)

def sheriff(f):
    if f < s(1):   # hook: proud outside, closed mouth smug
        return dict(expr=blink(f, 3, "neutral"), mouth="smile", armF=("hip", 0), armB=("hip", 0), head_rot=-0.05)
    if f < s(7):   # tied on the floor (flashforward): angry, struggling
        return dict(expr="anger", mouth="tight" if (f // 12) % 2 else "frown", armF=("chest", 0), armB=("chest", 0), head_rot=0.06*math.sin(f*0.5))
    if f < s(10):  # aiming at the thief
        ex = "anger" if speaking("S", f) else blink(f, 3, "neutral")
        return dict(expr=ex, mouth=lip("S", f), armF=("point", 0.02*math.sin(f*0.1)), armB=("hip", 0), lean=0.04, flip=False)
    if f < s(11):  # shakes head no
        return dict(expr="neutral", mouth="tight", armF=("point", 0), armB=("hip", 0), head_rot=0.12*math.sin((f - s(10))*0.45), flip=False)
    if f < s(12):  # smells the stew, eyes close dreamily
        k = f - s(11)
        return dict(expr="blink" if k > 14 else "neutral", mouth="smile" if k > 14 else "closed", armF=("point", 0.2), armB=("hip", 0), head_rot=-0.08, head_dy=-8, flip=False)
    if f < s(14):  # Fine. But make it quick.
        return dict(expr=blink(f, 3, "neutral"), mouth=lip("S", f, "closed"), armF=("hold", 0.1), armB=("hip", 0), lean=-0.04, flip=False)
    if f < s(16):  # gun lowers to the knee
        a = springs(f, [(s(14), 0.1), (s(14) + 10, 0.9)])
        return dict(expr=blink(f, 3, "joy"), mouth="smile", armF=("hold", a), armB=("hip", 0), lean=-0.06, flip=False)
    if f < s(17):  # knocked over
        k = f - s(16)
        return dict(expr="shock", mouth="o", armF=("raise", 0.3), armB=("raise", 0.2), lean=springs(f, [(s(16), 0), (s(16) + 6, -0.35)]), head_dy=-10, flip=False)
    if f < s(20):  # at gunpoint, fumbling keys, sweating
        return dict(expr="fear", mouth="tight", armF=("out", 0.06*math.sin(f*0.9)), armB=("raise", 0.1), lean=0.03*math.sin(f*0.7), flip=False)
    if f < s(24):  # tied on the floor again (present)
        return dict(expr="anger" if f < s(22) else "sad", mouth="frown", armF=("chest", 0), armB=("chest", 0), head_rot=0.06*math.sin(f*0.5))
    # final: standing alone in the snow, embarrassed
    return dict(expr=blink(f, 3, "sad"), mouth="tight", armF=("down", 0), armB=("down", 0), head_rot=0.05)

def wife(f):
    if f < s(4):   # doorway with the sheriff's revolver, sly squint
        return dict(expr=blink(f, 5, "joy"), mouth="smile", armF=("point", 0.0), armB=("hip", 0), flip=True)
    if f < s(9):   # frozen by the stove
        return dict(expr=blink(f, 5, "fear"), mouth="closed", armF=("chest", 0), armB=("down", 0), flip=True)
    if f < s(10):  # pleading, tearful
        return dict(expr="sad", mouth=lip("W", f, "sad_open"), armF=("chest", 0.05*math.sin(f*0.4)), armB=("chest", 0), head_rot=0.05, flip=True)
    if f < s(17) + 20:  # dabbing eyes with apron / watching
        return dict(expr=blink(f, 5, "sad" if f < s(13) else "neutral"), mouth="closed", armF=("mouth", 0.04*math.sin(f*0.3)), armB=("down", 0), flip=True)
    if f < s(17) + 26:  # bends for the gun
        return dict(expr="smug", mouth="closed", armF=("down", 0.3), armB=("down", 0), lean=0.3, flip=True)
    # armed: hero aim, counting / smug
    ex = "anger" if speaking("W", f) and f < s(19) else blink(f, 5, "smug")
    return dict(expr=ex, mouth=lip("W", f, "smile" if f >= s(19) else "closed"), armF=("point", 0.02*math.sin(f*0.2)), armB=("hip", 0), flip=True)

def thief(f):
    if f < s(13):  # in cuffs, glum
        return dict(expr=blink(f, 7, "neutral"), mouth="frown", armF=("chest", 0), armB=("chest", 0))
    if f < s(16):  # shifty: eyes slide (smug), sly
        return dict(expr="neutral", mouth="smile", armF=("chest", 0), armB=("chest", 0), head_rot=-0.08*math.sin((f - s(13))*0.12))
    if f < s(17):  # lunges
        return dict(expr="anger", mouth="wide", armF=("chest", 0), armB=("raise", 0.3), lean=-0.32)
    if f < s(20):  # waiting, cuffs being unlocked
        return dict(expr=blink(f, 7, "joy"), mouth="smile", armF=("chest" if f < s(19) else "shrug", 0), armB=("chest" if f < s(19) else "shrug", 0))
    # grabs the clothes line
    return dict(expr=blink(f, 7, "smug"), mouth="smile", armF=("hold", 0.1), armB=("hip", 0))

def boy(i, f):
    walk = s(5) <= f < s(6)
    sw = math.sin(f*0.45 + i)
    if f >= s(23):  # the twist: the same milk boys, grinning (closed)
        return dict(expr=blink(f, 11*i, "joy"), mouth="smile", armF=("hold" if i == 0 else "chest", 0), armB=("down", 0), flip=i == 1)
    if walk:
        return dict(expr=blink(f, 11*i, "joy"), mouth="closed", armF=("hold" if i == 0 else "down", 0.12*sw if i else 0), armB=("down", -0.15*sw), bob=abs(sw)*14, flip=False)
    return dict(expr="shock", mouth="o" if i else "closed", armF=("hold" if i == 0 else "chest", 0), armB=("down", 0), flip=i == 1)

def q(v, st): return round(v/st)*st
def render_img(name, pose, scale, g):
    bob = pose.pop("bob", 0)
    W, H = int((g["x1"]-g["x0"])*scale), int((g["y1"]-g["y0"])*scale)
    fr = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    p = dict(pose); p.update(x=0, y=-bob, s=1.0)
    M = Ms(scale) @ Mt(-g["x0"], -g["y0"])
    for img, Mw in char_layers(name, p):
        blit(fr, img, M @ Mw)
    return fr
def sprite(name, f, pose, scale, g=G_STAND, folder=None, rot=0):
    folder = folder or name
    pose = dict(pose)
    pose["breathe"] = q(math.sin(f*0.18), 0.5)*1.6
    for k in ("lean", "head_rot"):
        if k in pose: pose[k] = q(pose[k], 0.02)
    if "head_dy" in pose: pose["head_dy"] = q(pose["head_dy"], 4)
    for k in ("armF", "armB"):
        if k in pose: pose[k] = (pose[k][0], q(pose[k][1], 0.04))
    if "bob" in pose: pose["bob"] = q(pose["bob"], 3)
    key = json.dumps([name, pose, scale, rot], sort_keys=True)
    h = hashlib.md5(key.encode()).hexdigest()[:12] + ".png"
    path = os.path.join(OUT, folder, h)
    if not os.path.exists(path):
        im = render_img(name, pose, scale, g)
        if rot: im = im.rotate(rot, expand=True)
        im.save(path, compress_level=3)
    return h

def tied(f):  # lying sheriff
    return sheriff(f)

def main():
    VIS = json.load(open(os.path.join(PROJ, "src", "vis.json")))
    FN = {"sheriff": (sheriff, 1.0), "wife": (wife, 0.95), "thief": (thief, 0.95), "boy1": (lambda f: boy(0, f), 0.8), "boy2": (lambda f: boy(1, f), 0.8)}
    man = {}
    for n, (fn, sc) in FN.items():
        os.makedirs(os.path.join(OUT, n), exist_ok=True)
        m = {}
        for a, b in VIS.get(n, []):
            for f in range(a, min(b, DUR)):
                m[str(f)] = sprite(n, f, fn(f), sc, folder=n)
        man[n] = {"frames": m, "kind": "stand", "g": G_STAND}
        print(n, len(set(m.values())), flush=True)
    # lying sheriff (rotated, head to the left)
    os.makedirs(os.path.join(OUT, "tied"), exist_ok=True)
    gl = dict(x0=-330, x1=330, y0=-1330, y1=40)
    m = {}
    for a, b in VIS.get("tied", []):
        for f in range(a, min(b, DUR)):
            p = tied(f); p.pop("flip", None)
            p["lean"] = 0.0
            m[str(f)] = sprite("sheriff", f, p, 0.8, g=gl, folder="tied", rot=90)
    man["tied"] = {"frames": m, "kind": "lie", "g": gl}
    print("tied", len(set(m.values())))
    json.dump(man, open(os.path.join(PROJ, "src", "sprites.json"), "w"))

if __name__ == "__main__":
    main()
