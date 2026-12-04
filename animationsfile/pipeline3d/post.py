"""Post: whip smear + channel captions (Luckiest, cream + yellow active word). CLEAN picture:
NO old-TV finish (no grain, vignette, sepia, weave, dust) - user rule since 2026-12-04.
Usage: WORK=<dir> N=<frames> SMEAR="298-312,1063-1072" python3 post.py [f0 f1]
Reads $WORK/proj/out/seq/%04d.jpg, $WORK/script.txt, $WORK/lines.json; writes $WORK/proj/out/fin/%04d.jpg"""
import sys, os, json, re, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
WORK = os.environ.get('WORK', '.'); SEQ = f'{WORK}/proj/out/seq'; OUTD = f'{WORK}/proj/out/fin'
os.makedirs(OUTD, exist_ok=True)
WD, HT, FPS = 1440, 2560, 30
K = WD / 1080
SMEAR = [tuple(map(int, p.split('-'))) for p in os.environ.get('SMEAR', '').split(',') if p]
WTS = [0.1, 0.2, 0.4, 0.2, 0.1]

FONT = ImageFont.truetype(os.environ.get('FONT', f'{WORK}/fonts/Luckiest.ttf'), int(92*K))

# ---- caption chunks from the voice line timings
LINES = [l.strip() for l in open(f'{WORK}/script.txt') if l.strip()]
TIMES = json.load(open(f'{WORK}/lines.json'))
SUBS = json.loads(os.environ.get('SUBS', '[]'))  # e.g. [[["forty","dollars"],"$40"]]
def chunks():
    out = []
    for line, (t0, t1) in zip(LINES, TIMES):
        ws = re.findall(r"[A-Za-z0-9'-]+[.!?,]*", line)
        toks = []; i = 0
        while i < len(ws):
            hit = False
            for seq, rep in SUBS:
                n = len(seq)
                if [re.sub(r'[^a-z]', '', w.lower()) for w in ws[i:i+n]] == seq:
                    toks.append(rep + re.sub(r"[A-Za-z0-9'-]", '', ws[i+n-1])); i += n; hit = True; break
            if not hit: toks.append(ws[i]); i += 1
        L = [len(w) + 1.5 for w in toks]; tot = sum(L); t = t0; d = t1 - t0
        timed = []
        for w, l in zip(toks, L):
            timed.append(dict(w=w, t0=t, t1=t + d*l/tot)); t += d*l/tot
        cur = []
        for k, tk in enumerate(timed):
            cur.append(tk)
            if len(cur) >= 3 or k == len(timed) - 1 or (tk['w'][-1] in '.!?,' and len(cur) >= 2):
                out.append(cur); cur = []
    res = []
    for k, c in enumerate(out):
        nt = out[k+1][0]['t0'] if k + 1 < len(out) else c[-1]['t1'] + 0.8
        res.append(dict(toks=c, t0=c[0]['t0'], t1=min(nt, c[-1]['t1'] + 0.5)))
    return res
CH = chunks()

def captions(im, t):
    for c in CH:
        if c['t0'] <= t < c['t1']:
            d = ImageDraw.Draw(im)
            words = [w['w'].upper() for w in c['toks']]
            act = [w['t0'] <= t for w in c['toks']]
            lines = [words] if d.textlength(' '.join(words), font=FONT) < 820*K else [words[:2], words[2:]]
            y = 1390*K; k = 0
            for ln in lines:
                if not ln: continue
                tw = d.textlength(' '.join(ln), font=FONT); x = 500*K - tw/2
                for w in ln:
                    col = (255, 214, 92) if act[k] and (k == len(act)-1 or not act[k+1]) else (255, 243, 214)
                    d.text((x, y), w, font=FONT, fill=col, stroke_width=int(11*K), stroke_fill=(23, 11, 8))
                    x += d.textlength(w + ' ', font=FONT); k += 1
                y += 108*K
            return

N = int(os.environ.get('N', '1200'))
def load(i):
    i = min(N-1, max(0, i))
    return np.asarray(Image.open(f'{SEQ}/{i:04d}.jpg').convert('RGB'), np.float32)

def frame(fi):
    if any(a <= fi <= b for a, b in SMEAR):
        arr = sum(w*load(fi + k - 2) for k, w in enumerate(WTS))
    else:
        arr = load(fi)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    captions(im, fi/FPS)
    im.save(f'{OUTD}/{fi:04d}.jpg', quality=93)

if __name__ == '__main__':
    a, b = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, N)
    for fi in range(a, b): frame(fi)
    print('post', a, b)
