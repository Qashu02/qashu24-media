"""om_ass.py <project> <out.ass> : one-word subtitles; numbers from audio/spoken.json, yellow words from audio/yellow.json."""
import json, re, sys, pathlib
p = pathlib.Path(sys.argv[1]).resolve(); src = open("/home/claude/scripts/make_ass.py").read()
SP = json.load(open(p / "audio/spoken.json")); KY = set(json.load(open(p / "audio/yellow.json")))
src = re.sub(r"SPOKEN = \{.*?\}\nKEY = \{.*?\}\n", lambda m: f"SPOKEN = {SP!r}\nKEY = {KY!r}\n", src, flags=re.S)
sys.argv = ["make_ass.py", str(p), sys.argv[2], "1080", "1920"]; exec(compile(src, "make_ass", "exec"))
