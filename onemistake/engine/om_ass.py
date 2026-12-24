"""om_ass.py <project> <out.ass> : one-word subtitles; numbers from audio/spoken.json, yellow words from audio/yellow.json."""
import json, re, sys, pathlib
p = pathlib.Path(sys.argv[1]).resolve(); src = open("/home/claude/scripts/make_ass.py").read()
SP = json.load(open(p / "audio/spoken.json")); KY = set(json.load(open(p / "audio/yellow.json")))
src = re.sub(r"SPOKEN = \{.*?\}\nKEY = \{.*?\}\n", lambda m: f"SPOKEN = {SP!r}\nKEY = {KY!r}\n", src, flags=re.S)
if (p / "audio/words.json").exists():
    src = src.replace("WT = word_times(proj, SPOKEN)", "WT = {int(i): ([w[0] for w in v], [w[1] for w in v] + [v[-1][2]]) for i, v in json.load(open(proj / 'audio/words.json')).items()}")
src = src.replace('tk).upper()', 'tk).upper().strip(chr(34))')
src = src.replace("end = t1 if i < len(toks) - 1 else seg[\"end\"] + 0.25", "end = t1 if i < len(toks) - 1 else min([seg[\"end\"] + 0.25] + [q[\"start\"] - 0.01 for q in segs if q[\"start\"] >= seg[\"end\"] - 0.02])  # NXT")
sys.argv = ["make_ass.py", str(p), sys.argv[2], "1080", "1920"]; exec(compile(src, "make_ass", "exec"))
