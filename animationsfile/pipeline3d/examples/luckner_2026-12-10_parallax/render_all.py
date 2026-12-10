import sys, os; sys.path.insert(0,'/home/claude/work')
from shots import *
k,n=int(sys.argv[1]),int(sys.argv[2]); a=int(sys.argv[3]) if len(sys.argv)>3 else 0; b=int(sys.argv[4]) if len(sys.argv)>4 else TOTAL
for f in range(a,b):
    if f%n!=k: continue
    p=f'frames/{f:04d}.jpg'
    if os.path.exists(p) and len(sys.argv)<=3: continue
    frame(f).save(p,quality=93)
    if f%50==0: print(f,flush=True)
