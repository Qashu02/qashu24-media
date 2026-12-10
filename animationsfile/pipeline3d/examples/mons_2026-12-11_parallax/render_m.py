import sys, os; sys.path.insert(0,'/home/claude/mons'); sys.path.insert(1,'/home/claude/work')
from shots_m import *
import engine
k,n=int(sys.argv[1]),int(sys.argv[2])
for f in range(TOTAL):
    if f%n!=k: continue
    p=f'/home/claude/mons/frames/{f:04d}.jpg'
    if os.path.exists(p): continue
    frame(f).save(p,quality=93)
    if f%40==0:
        engine._img.clear(); engine._cc.clear(); engine._gh.clear()
