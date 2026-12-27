import sys;sys.path.insert(0,'/home/claude/work/common')
from asmlib import build
T=1.27;n=lambda a,b,c,gap=.1,s='n':('N',s,a,b,T,gap,c,1.03);l=lambda a,b,c,gap:('G','l',a,b,1.05,gap,c,1.1)
L=[
n(0,9,"THIS DENTIST'S NEXT PATIENT... HAS EATEN BEFORE!",.02,'h'),#0
n(5.65,8.95,'MEET GEORGE! 300 POUNDS!',.35),#1
n(9.35,10.8,'HE BITES HIS CAGE!',.14),#2
l(0,1.05,'OW.',1.75),#3
n(11.7,14.45,'NOW THE KING OF THE JUNGLE... EATS SOUP!',.35),#4
n(14.95,16.1,'SO THEY CALL A DENTIST!',.5),#5
n(16.4,18.12,'NO! THREE DENTISTS!',.14),#6
n(18.36,19.8,"THEY'VE NEVER TREATED AN ANIMAL!",.3),#7
n(20.15,21.02,'WHO GOES FIRST?!',.1),#8
n(21.5,23.98,'SLEEPY DART! GOOD NIGHT, GEORGE!',.95),#9
n(24.5,26.2,'THEIR TOOLS? TOO TINY!',1.0),#10
n(26.36,28.13,'SO THEY BUILD GIANT ONES!',.15),#11
n(28.7,32.45,'THREE ROOT CANALS! AND NOBODY... MAKE... A SOUND!',.3),#12
n(32.95,35.62,'AND GEORGE WAKES UP... WITH SILVER TEETH!',2.1),#13
l(2.2,3.3,'DO I GET A LOLLIPOP?',1.78),#14
n(36.15,37.39,'WOULD YOU BE HIS DENTIST?',1.6),#15
]
build(L,{'n':.98,'h':.98,'l':.86},1.5,('300',))
