"""om_align.py <project> : exact word times. Forced alignment (pocketsphinx) of audio/lines/segNN.wav with the script, written on the
final clock of audio/timing.json -> audio/words.json {id:[[word,start,end],...]} (used by om_clock.py and om_ass.py).
audio/pron.json {word: ARPABET} for names that are not in the dictionary."""
import json, unicodedata, re, subprocess, sys, pathlib
from pocketsphinx import Decoder
p = pathlib.Path(sys.argv[1]).resolve(); a = p / "audio"; SP = json.load(open(a / "spoken.json")); PR = json.load(open(a / "pron.json")) if (a / "pron.json").exists() else {}
tm = json.load(open(a / "timing.json")); out = {}
for s in tm["segments"]:
    f = a / f"lines/seg{s['id']:02d}.wav"; pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ar", "16000", "-ac", "1", "-f", "s16le", "-"], capture_output=True).stdout; dur = len(pcm) / 32000; PAD = .25; pcm = b"\0" * 8000 + pcm + b"\0" * 8000
    toks = s["caption"].split(); words = []; first = []
    for k in toks: first.append(len(words)); words += [w for w in re.sub(r"[^a-z' ]", " ", unicodedata.normalize("NFKD", SP.get(k, k)).encode("ascii", "ignore").decode().lower().replace("-", " ")).split() if w.strip("'")]
    d = Decoder(samprate=16000, lm=None, loglevel="FATAL", beam=1e-60, pbeam=1e-60, wbeam=1e-60)
    for w, ph in PR.items():
        if d.lookup_word(w) is None: d.add_word(w, ph, True)
    miss = [w for w in words if d.lookup_word(w) is None]
    if miss: print("NOT IN DICTIONARY (add to pron.json):", s["id"], miss); sys.exit(1)
    d.set_align_text(" ".join(words)); d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt()
    got = [(g.word, min(dur, max(0, g.start_frame / 100 - PAD)), min(dur, max(0, (g.end_frame + 1) / 100 - PAD))) for g in d.seg() if not g.word.startswith("<") and g.word not in ("[NOISE]", "[SPEECH]")]
    miss_ = len(words) - len(got)                          # the last word(s) spoken merged into the one before: share its time
    if 0 < miss_ <= 2: w_, a_, b_ = got[-1]; n_ = miss_ + 1; got = got[:-1] + [(words[len(got) - 1 + q], a_ + (b_ - a_) * q / n_, a_ + (b_ - a_) * (q + 1) / n_) for q in range(n_)]
    if len(got) != len(words): print("ALIGN MISMATCH", s["id"], len(got), len(words)); sys.exit(1)
    k = (s["end"] - s["start"]) / dur; W = []
    for i, tk in enumerate(toks): j = first[i]; e = first[i + 1] - 1 if i + 1 < len(toks) else len(words) - 1; W.append([tk, round(s["start"] + got[j][1] * k, 3), round(s["start"] + got[e][2] * k, 3)])
    out[s["id"]] = W; print(s["id"], " ".join(f"{w}@{t:.2f}" for w, t, _ in W))
json.dump(out, open(a / "words.json", "w"))
