"""om_split.py <project> <take.wav> <start s> [tempo] : one long voice take -> audio/lines/segNN.wav (cut at the sentence pauses found by forced alignment, inner pauses shortened, tempo)."""
import json, unicodedata, re, subprocess, sys, pathlib, numpy as np, soundfile as sf
from pocketsphinx import Decoder
p = pathlib.Path(sys.argv[1]).resolve(); a = p / "audio"; (a / "lines").mkdir(exist_ok=True); x, sr = sf.read(sys.argv[2]); x = x[int(float(sys.argv[3]) * sr):]; tempo = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
seg = json.load(open(a / "segments.json"))["segments"]; PR = json.load(open(a / "pron.json")); W = [[w for w in re.sub(r"[^a-z' ]", " ", unicodedata.normalize("NFKD", s["vo"]).encode("ascii", "ignore").decode().lower().replace("-", " ")).split() if w.strip("'")] for s in seg]
sf.write("/tmp/_t.wav", x, sr, subtype="PCM_16"); pcm = subprocess.run("ffmpeg -v error -i /tmp/_t.wav -ar 16000 -ac 1 -f s16le -", shell=True, capture_output=True).stdout
d = Decoder(samprate=16000, lm=None, loglevel="FATAL", beam=1e-60, pbeam=1e-60, wbeam=1e-60)
for w, ph in PR.items():
    if d.lookup_word(w) is None: d.add_word(w, ph, True)
miss = sorted({w for q in W for w in q if d.lookup_word(w) is None})
if miss: sys.exit(f'NOT IN DICTIONARY, add to pron.json: {miss}')
d.set_align_text(" ".join(w for q in W for w in q)); d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt(); g = [(q.start_frame / 100, (q.end_frame + 1) / 100, q.word) for q in d.seg() if not q.word.startswith("<") and not q.word.startswith("[")]
FL = [w for q in W for w in q]; g += [(g[-1][1] - .02, g[-1][1], w) for w in FL[len(g):]] if 0 < len(FL) - len(g) <= 2 else []      # last word(s) merged into the one before
assert len(g) == sum(map(len, W)), (len(g), sum(map(len, W))); k = 0; n = int(sr * .01); env = np.array([np.abs(x[i:i + n]).max() for i in range(0, len(x) - n, n)])
def quiet(t0, t1):
    """middle of the longest silence between two sentences"""
    i, j = max(0, int((t0 - .12) * 100)), int((t1 + .45) * 100); q = env[i:j] < 10 ** (-34 / 20); best = (0, 0); r = 0
    for k_, v in enumerate(list(q) + [False]):
        if v: r += 1
        else: best = max(best, (r, k_ - r)); r = 0
    return (i + best[1] + best[0] / 2) / 100 if best[0] > 3 else (i + int(np.argmin(env[i:j]))) / 100
cuts = [0.0]
for q in W[:-1]: k += len(q); cuts.append(quiet(g[k - 1][1] - .12, g[k][0] + .12))
cuts.append(len(x) / sr)
for i, s in enumerate(seg):
    y = x[int(cuts[i] * sr):int(cuts[i + 1] * sr)]; e = np.array([np.abs(y[j:j + n]).max() for j in range(0, len(y) - n, n)]); q = e < 10 ** (-36 / 20); out = []; j = 0
    while j < len(q):
        m = j
        while m < len(q) and q[m] == q[j]: m += 1
        z = y[j * n:m * n]; edge = j == 0 or m == len(q); lim = .04 if edge else .17
        if q[j] and (m - j) * .01 > lim: h = int(sr * lim / 2); z = np.concatenate([z[:h], z[-h:]])
        out.append(z); j = m
    y = np.concatenate(out); f = int(.01 * sr); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); sf.write("/tmp/_s.wav", y, sr, subtype="PCM_16"); o = a / f"lines/seg{s['id']:02d}.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "/tmp/_s.wav", "-af", f"atempo={tempo}", "-c:a", "pcm_s16le", str(o)], check=True); print(s["id"], round(cuts[i], 2), round(len(y) / sr / tempo, 2))
