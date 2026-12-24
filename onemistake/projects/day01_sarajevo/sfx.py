import sys; sys.path.insert(0, "/home/claude/qashu24-media/onemistake/engine")
from omsfx import *
t = T; room(); cams()
# hook
engine_(0, t["stopped"], 0.08); screech(t["stopped"] - 0.15); unfold(t["starting"] - 0.4, 0.4)
for i in range(4): pop(t["starting"] + 0.1 + i * 0.12, 0.25)
# the city unfolds, buildings fold up, the motorcade, six assassins
unfold(t["heir"] + 0.35, 0.5, 0.16)
for i in range(16): pop(t["heir"] + 0.8 + i * 0.045, 0.12, rng.uniform(-0.6, 0.6))
engine_(t["heir"] + 0.9, t["exploded"], 0.09); crowd(t["rode"] - 0.2, t["bomb"], 0.05)
for i in range(6): pop(t["six"] - 0.42 + i * 0.13, 0.34, -0.5 + i * 0.2)
fuse(t["bomb"] - 0.2, t["exploded"]); clonk(t["bounced"] + 0.13); clonk(t["bounced"] + 0.5, 0.15)
boom(t["exploded"], 0.55, 3.0, 36); debris(t["exploded"]); crowd(t["exploded"] + 0.5, t["fix"], 0.06)
# new plan, nobody told the drivers
pop(t["fix"], 0.35); pop(t["straight"] - 0.3, 0.35); paper(t["nobody"] - 0.45, t["nobody"] - 0.05, 0.1); stamp(t["nobody"] + 0.4)
# the wrong turn
engine_(t["l4"] - 0.2, t["brakes"] + 0.1, 0.09); pop(t["shouts"], 0.3); screech(t["brakes"] - 0.05, 0.6, 0.12); thud(t["brakes"] + 0.35, 0.3)
pop(t["l5"] - 0.1, 0.35); shot(t["shots"] - 0.1); shot(t["shots"] + 0.35); clonk(t["eleven"], 0.12)
k = t["eleven"]
while k < t["whatif"] - 0.2: click(k, 0.14); k += 0.5
# what if
boom(t["whatif"] - 0.05, 0.3, 1.6, 50); engine_(t["whatif"] + 0.2, t["anger"], 0.06)
for i in range(4): pop(t["anger"] - 0.05 + i * 0.12, 0.3)
pop(t["police"] - 0.1, 0.3); stamp(t["didnt"] - 0.1)
# war
paper(t["month"] + 0.2, t["month"] + 0.6, 0.12)
for i in range(6): pop(t["month"] + 0.5 + i * 0.05, 0.2)
boom(t["declared"], 0.35, 2.0); boots(t["declared"], t["weeks"], 0.16)
for i in range(6): pop(t["weeks"] + 0.3 + i * 0.12, 0.3)
boots(t["weeks"] + 0.4, t["museum"] - 0.4, 0.1)
pop(t["museum"] - 0.2, 0.35); stamp(t["plate"] - 0.2, 0.25); paper(t["nums"] - 0.1, t["nums"] + 0.2, 0.12); stamp(t["nums"] + 0.5)
save()
