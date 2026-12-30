import sys;sys.path.insert(0,'/home/claude/work/common')
from asmlib import build
T=1.27;n=lambda s,a,b,c,gap=.1,t=T:('N',s,a,b,t,gap,c,1.03);h=lambda a,b,c,gap,t=1.1:('H','h',a,b,t,gap,c,1.1)
L=[
n('n',0,1.93,'THIS CAR HAS NO ENGINE!',.02),#0
n('n',2.32,5.57,'IT HAS... TWO DOGS! INSIDE THE WHEELS!',.12),#1
n('f',.08,2.58,'FRANCE! 1875!',.45),#2
n('f',3.0,6.13,'A MECHANIC NAMED HURET WANTS A NEW KIND OF CAR!',.12),#3
n('f',6.58,9.47,'SO HE LOOKS... AT HIS DOGS!',.2),#4
h(0,1.88,'YOU TWO! YOU ARE THE ENGINE!',.3),#5
n('n',15.09,17.32,'THE DOGS RUN! THE WHEELS TURN!',.4),#6
n('n',17.63,18.8,'6 MILES AN HOUR!',.25),#7
n('n',19.45,21.73,'HOW DO YOU GO FASTER? SAUSAGE!',.35),#8
n('n',22.45,24.65,'AND HOW DO YOU STOP? NOBODY KNOWS.',.9),#9
n('n',25.2,27.33,'THEN THE ENGINE SEES... A CAT!',.55),#10
h(2.21,5.32,'LEFT! LEFT! NO! THE OTHER LEFT!',.75),#11
n('n',27.88,30.46,'AND ONE ENGINE... TAKES A NAP!',1.0),#12
n('n',30.96,32.17,'BUT HE GETS THE PATENT!',1.62),#13
n('n',32.62,35.86,"AND IN 1876 IT GOES TO THE WORLD'S FAIR IN AMERICA!",.4),#14
n('n',36.41,38.03,'BUT THE DOGS HAVE A BETTER IDEA.',.45),#15
h(6.94,8.27,'THIS IS... NOT... FAIR!',.9,1.0),#16
n('f',10.18,10.99,'WOULD YOU RIDE IT?',1.0,1.0),#17
]
build(L,{'n':.98,'f':.98,'h':.97},.95,('1875','1876','6'))
