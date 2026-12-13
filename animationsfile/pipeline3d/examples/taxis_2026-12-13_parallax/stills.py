import sys; sys.path.insert(0,'/home/claude/taxi'); sys.path.insert(1,'/home/claude/work')
from shots_x import *
fr=[int(x) for x in sys.argv[1].split(',')]
for f in fr:
    frame(f).resize((360,640)).save(f'/home/claude/taxi/st_{f:04d}.jpg',quality=85)
