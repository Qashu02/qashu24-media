"""om_clock.py <project> [--dummy] : audio/T.json (story clock) from audio/keys.json {name:[line, word index in caption]}.
--dummy: no voice yet -> writes a stand-in timing.json (3.3 words/s) so the whole scene can be built and checked first."""
import json, re, sys, pathlib
sys.path.insert(0, "/home/claude/scripts")
p = pathlib.Path(sys.argv[1]).resolve(); a = p / "audio"; SP = json.load(open(a / "spoken.json")) if (a / "spoken.json").exists() else {}
seg = json.load(open(a / "segments.json"))["segments"]; keys = json.load(open(a / "keys.json"))
if "--dummy" in sys.argv:
    t = 0.15; out = []
    for s in seg:
        d = len(s["vo"].split()) / 3.9 + 0.1 * len(re.findall(r"[.,?!:]", s["vo"])); out.append({**s, "start": round(t, 3), "end": round(t + d, 3), "duration": round(d, 3)}); t += d + s["gap_after"]
    json.dump({"total_duration": round(out[-1]["end"] + 2.2, 3), "dummy": True, "segments": out}, open(a / "timing.json", "w"), indent=1)
    WT = {}
    for s in out:
        tk = s["caption"].split(); w = [len(re.sub(r"[^A-Za-z]", "", SP.get(k, k))) + 2 + (3 if k[-1] in ".,?!:" else 0) for k in tk]
        WT[s["id"]] = (tk, [s["start"] + (s["end"] - s["start"]) * sum(w[:i]) / sum(w) for i in range(len(tk) + 1)])
elif (a / "words.json").exists():
    WT = {int(i): ([w[0] for w in v], [w[1] for w in v] + [v[-1][2]]) for i, v in json.load(open(a / "words.json")).items()}
else:
    from word_times import word_times
    WT = word_times(p, SP)
S = {s["id"]: s for s in json.load(open(a / "timing.json"))["segments"]}
T = {f"l{i}": s["start"] for i, s in S.items()}
for k, (l, i) in keys.items():
    T[k] = round(WT[l][1][i], 3); print(f"{k:12s} {T[k]:7.2f}  {WT[l][0][i]}")
last = {}
for k, (l, i) in sorted(keys.items(), key=lambda q: q[1]):
    if l in last and T[k] <= last[l][1] + 0.05 and i != last[l][2]: print("WARNING same time:", last[l][0], k)
    last[l] = (k, T[k], i)
T["end"] = S[max(S)]["end"]; json.dump(T, open(a / "T.json", "w")); print("DUR", round(T["end"] + 2.2, 2))
