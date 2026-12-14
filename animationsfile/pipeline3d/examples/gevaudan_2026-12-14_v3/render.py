import sys, os; sys.path.insert(0,'/home/claude/beast3'); sys.path.insert(1,'/home/claude/look')
from shots3 import *
from grade_mod import grade
k,n=int(sys.argv[1]),int(sys.argv[2])
for f in range(TOTAL):
    if f%n!=k: continue
    p=f'/home/claude/beast3/frames/{f:04d}.jpg'
    if os.path.exists(p): continue
    im,(y0,y1)=frame(f); grade(im,y0,y1,seed=f).save(p+'.tmp.jpg',quality=92); os.replace(p+'.tmp.jpg',p)
    if f%20==k: engine._img.clear(); engine._cc.clear(); engine._gh.clear(); PL.clear()
print('done',k)
