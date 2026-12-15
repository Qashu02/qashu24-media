import sys, os; sys.path.insert(0,'/home/claude/today2')
from shots2 import *
k,n=int(sys.argv[1]),int(sys.argv[2]); os.makedirs('/home/claude/today2/frames',exist_ok=True)
for f in range(TOTAL):
    if f%n!=k: continue
    p=f'/home/claude/today2/frames/{f:04d}.jpg'
    if os.path.exists(p): continue
    frame(f).save(p+'.t.jpg',quality=93); os.replace(p+'.t.jpg',p)
    if f%40==k: engine._img.clear(); engine._cc.clear(); engine._gh.clear()
print('done',k)
