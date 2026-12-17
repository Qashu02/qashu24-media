import sys, os; sys.path.insert(0,'/home/claude/today')
from shots_a import *
k,n=int(sys.argv[1]),int(sys.argv[2]); os.makedirs('/home/claude/today/frames2',exist_ok=True)
for f in range(TOTAL):
    if f%n!=k: continue
    p=f'/home/claude/today/frames2/{f:04d}.jpg'
    if os.path.exists(p): continue
    frame(f).save(p+'.t.jpg',quality=93); os.replace(p+'.t.jpg',p)
    if f%12==k: engine._img.clear(); engine._cc.clear(); engine._gh.clear()
print('done',k)
