import sys;sys.path.insert(0,'/home/claude/work/common')
from asmlib import build
T=1.24;n=lambda a,b,c,gap=.1:('N','n',a,b,T,gap,c,1.03)
L=[n(8.42,13.3,'IN THIS TOWN, 9,000 PEOPLE PRETEND TO BE ONE GIANT COW!',.05),
n(13.55,15.12,'WE ALL MOO TOGETHER...',.12),
n(15.2,16.85,'SO THE FARMER NEVER FINDS OUT!',1.35),
n(17.14,18.2,'BUT THIS MORNING...',.22),
n(18.54,19.62,'HE BROUGHT A BUCKET!',.25)]
build(L,{'n':.98},1.05)
