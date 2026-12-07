"""Per-frame kit sprites for the Sheriff Knight short. Uses audio/lines.json (frames) + audio/env.json (lip-sync)."""
import sys, os, math, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/claude/w/celkit"); sys.path.insert(0, HERE)
from PIL import Image
from kit.rig import char_layers, blit, Mt, Ms
import cast_g

PROJ = "/home/claude/w/proj"
OUT = os.path.join(PROJ, "public", "sprites")
G_STAND = dict(x0=-560, x1=560, y0=-1330, y1=40)
A = "/home/claude/w/audio/"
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


HIT = lambda: s(5) + 15
REL = lambda: s(5) + 4
def scene(f):
    if f < s(1): return 'battle'
    if f < s(3): return 'camp'
    if f < s(6): return 'battle'
    if f < s(16): return 'camp'
    if f < s(17): return 'gallop'
    return 'end'

def genghis(f):
    sc = scene(f)
    if sc == 'battle':
        if f < HIT():
            return dict(expr="anger", mouth="tight" if (f//10) % 3 else "closed", armF=("hold", 0.1*math.sin(f*0.5)), armB=("hip", 0), lean=0.08, bob=abs(math.sin(f*0.55))*10)
        if f < HIT() + 14:
            return dict(expr="shock", mouth="o", armF=("raise", 0.3), armB=("raise", 0.2), lean=-0.2)
        return dict(expr="fear", mouth="closed", armF=("chest", 0), armB=("down", 0), head_rot=0.06*math.sin(f*0.4))
    if sc == 'end':
        if f < s(18): return dict(expr=blink(f, 3, "neutral"), mouth="closed", armF=("hip", 0), armB=("hip", 0), head_rot=-0.04)
        if f < s(20): return dict(expr="shock", mouth="closed", armF=("hip", 0), armB=("down", 0))
        return dict(expr=blink(f, 3, "smug"), mouth="smile", armF=("hip", 0), armB=("hip", 0), head_rot=0.06)
    if f < s(3):   # hook: holds up the arrow -> "makes him a general"
        return dict(expr=blink(f, 3, "joy"), mouth="smile", armF=("raise", 0.05*math.sin(f*0.2)), armB=("hip", 0))
    if f < s(7):   # strides in
        walk = f < s(7) - 4
        sw = math.sin(f*0.45)
        return dict(expr=blink(f, 3, "anger"), mouth="closed", armF=("hip", 0), armB=("down", -0.15*sw if walk else 0), bob=abs(sw)*12 if walk else 0)
    if f < s(8):   # "Who shot my horse?"
        return dict(expr="anger", mouth=lip("G", f, "tight"), armF=("point", 0.03*math.sin(f*0.3)), armB=("hip", 0), lean=0.04)
    if f < s(13):
        return dict(expr=blink(f, 3, "neutral"), mouth="tight", armF=("hip", 0), armB=("hip", 0))
    if f < s(14):  # stares
        return dict(expr="neutral", mouth="tight", armF=("hip", 0), armB=("hip", 0), head_rot=0.03)
    if f < s(15):  # speaks
        return dict(expr=blink(f, 3, "neutral"), mouth=lip("G", f, "closed"), armF=("hip", 0), armB=("hip", 0))
    return dict(expr=blink(f, 3, "joy"), mouth="smile", armF=("raise", 0.04*math.sin(f*0.2)), armB=("hip", 0))

def jebe(f):
    sc = scene(f)
    if sc == 'battle':
        if f < s(1) or (f >= s(5) and f < REL()):  # drawing the bow, aiming
            return dict(expr="anger", mouth="closed", armF=("point", 0), armB=("chest", 0), lean=0.04)
        if f >= REL() and f >= s(5):
            return dict(expr=blink(f, 5, "smug"), mouth="smile", armF=("point", 0.1), armB=("down", 0))
        return dict(expr=blink(f, 5, "anger"), mouth="closed", armF=("hold", 0), armB=("hip", 0))
    if sc == 'gallop':
        return dict(expr="anger", mouth="tight" if (f//12) % 2 else "smile", armF=("raise", 0.1*math.sin(f*0.3)), armB=("hip", 0), lean=0.06, bob=abs(math.sin(f*0.55))*10)
    if f < s(2):   # hook: sheepish grin
        return dict(expr=blink(f, 5, "joy"), mouth="smile", armF=("hold", 0), armB=("hip", 0), head_rot=-0.05)
    if f < s(3):   # "wait till you hear how he says sorry": side-eye smirk
        return dict(expr="smug", mouth="smile", armF=("hold", 0), armB=("hip", 0), head_rot=0.06)
    if f < s(9):   # in the prisoner line
        return dict(expr=blink(f, 5, "neutral"), mouth="tight", armF=("chest", 0), armB=("chest", 0))
    if f < s(11):  # steps out
        sw = math.sin(f*0.45); walk = s(9) + 6 <= f < s(9) + 30
        return dict(expr=blink(f, 5, "neutral"), mouth="tight", armF=("chest", 0), armB=("down", 0), bob=abs(sw)*10 if walk else 0)
    if f < s(13):  # "I did. Kill me if you want. Or spare me..."
        return dict(expr="neutral" if f < s(12) else "joy", mouth=lip("J", f, "closed"), armF=("chest", 0.04*math.sin(f*0.3)), armB=("down", 0))
    if f < s(14):
        return dict(expr="fear", mouth="closed", armF=("chest", 0), armB=("down", 0))
    if f < s(15):
        return dict(expr="shock", mouth="closed", armF=("chest", 0), armB=("down", 0))
    return dict(expr=blink(f, 5, "joy"), mouth="smile", armF=("down", 0), armB=("down", 0))

def warrior(f):
    sc = scene(f)
    if sc in ('battle', 'gallop'):
        return dict(expr="anger", mouth="wide" if (f//9) % 3 == 0 else "closed", armF=("raise", 0.1*math.sin(f*0.4)), armB=("hip", 0), bob=abs(math.sin(f*0.55))*10)
    if sc == 'end':
        return dict(expr=blink(f, 9, "joy"), mouth="smile", armF=("hip", 0), armB=("hip", 0))
    return dict(expr=blink(f, 9, "neutral"), mouth="closed", armF=("hip", 0), armB=("hip", 0))

def prisoner(f):
    sc = scene(f)
    if sc == 'battle':
        return dict(expr="anger", mouth="closed", armF=("point", 0.05*math.sin(f*0.2)), armB=("hip", 0))
    if s(9) <= f < s(11):
        return dict(expr="shock", mouth="closed", armF=("chest", 0), armB=("chest", 0))
    return dict(expr=blink(f, 13, "fear"), mouth="tight", armF=("chest", 0), armB=("chest", 0), head_rot=0.06*math.sin(f*0.15))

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


def main():
    FN = {"genghis": (genghis, 1.0), "jebe": (jebe, 0.97), "warrior": (warrior, 0.97), "prisoner": (prisoner, 0.95)}
    man = {}
    for n, (fn, sc) in FN.items():
        os.makedirs(os.path.join(OUT, n), exist_ok=True)
        m = {}
        for f in range(DUR):
            if n == "jebe" and scene(f) == "end": continue
            if n == "prisoner" and scene(f) in ("gallop", "end"): continue
            if n == "genghis" and scene(f) == "gallop": continue
            m[str(f)] = sprite(n, f, fn(f), sc, folder=n)
        man[n] = {"frames": m, "kind": "stand", "g": G_STAND}
        print(n, len(set(m.values())), flush=True)
    json.dump(man, open(os.path.join(PROJ, "src", "sprites.json"), "w"))

if __name__ == "__main__":
    main()
