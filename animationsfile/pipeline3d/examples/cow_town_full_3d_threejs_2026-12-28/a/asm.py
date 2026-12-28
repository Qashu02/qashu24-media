import sys;sys.path.insert(0,'/home/claude/work/common')
from asmlib import build
T=1.24
def L_(w,s,tp=T,g=1.03):return lambda a,b,c,gap=.1:(w,s,a,b,tp,gap,c,g)
n=L_('N','n');p=L_('N','p',1.27);m=L_('M','m',1.1,1.1);f=L_('F','f',1.05,1.1);u=L_('U','u',1.05,1.1)
L=[n(8.42,13.3,'IN THIS TOWN, 9,000 PEOPLE PRETEND TO BE ONE GIANT COW!',.05),
('N','p',0,1.62,1.24,.12,'WE ALL SAY MOO TOGETHER...',1.03),
n(15.2,16.85,'SO THE FARMER NEVER FINDS OUT!',1.35),
n(17.14,18.2,'BUT THIS MORNING...',.22),
n(18.54,19.62,'HE BROUGHT A BUCKET!',.25),
p(2.3,4.42,'OUR COW... HAS NO MILK!',.75),#5
m(0,1.86,'EVERYBODY! EMPTY YOUR FRIDGES!',.12),#6
p(5.5,7.3,'GRANDMA THROWS IN HER TEA!',.18),#7
p(7.7,9.78,'THE BAKER THROWS IN ICE CREAM!',.12),#8
p(10.48,12.92,'AND ONE GUY THROWS IN... CHEESE.',.12),#9
p(13.4,14.52,'AND WE ALL PULL!',.5),#10
p(15.63,17.0,'THE FARMER TAKES A SIP...',1.0),#11
f(0,.85,'MMMMM!',.95),#12
f(1.5,2.32,'CHEESY!',.1),#13
p(17.93,18.82,'WE DID IT!',.12),#14
p(19.28,20.86,'THEN HE SNEEZES!',.4),#15
f(4.78,6.85,'AH... AAAH...',.08),#16
p(21.3,22.4,'AND UNDER HIS HAT...',.95),#17
p(22.78,24.88,'WERE 9,000 MORE PEOPLE!',.3),#18
u(0,1.69,"UMM... PLEASE DON'T TELL THE COW!",.3),#19
p(25.3,26.43,'WOULD YOU KEEP THE SECRET?',.35),#20
]
build(L,{'n':.98,'p':.98,'m':.92,'f':.86,'u':1.18},1.1)
