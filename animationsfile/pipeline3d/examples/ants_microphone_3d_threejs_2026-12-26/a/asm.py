import sys;sys.path.insert(0,'/home/claude/work/common')
from asmlib import build
T=1.27;n=lambda a,b,c,gap=.08,g=1.03:('N','n',a,b,T,gap,c,g);l=lambda a,b,c,gap,t=1.1:('L','l',a,b,t,gap,c,1.1);p=lambda a,b,c,gap:('A','p',a,b,1.15,gap,c,1.1)
L=[
n(0,2.62,'WHAT IF... YOU SPIED ON ANTS?',.02),#0
n(3.1,6.1,'ONE BANKER REALLY DID IT! WITH A SECRET MICROPHONE!',.14),#1
n(6.45,10.3,'THIS IS JOHN LUBBOCK! AND HE WANTS TO KNOW... CAN ANTS HEAR?',.14),#2
n(10.7,12.05,'SO HE SHOUTS AT THEM!',.16),#3
l(0,.95,'HELLO, ANTS!!!',.12),#4
n(12.42,13.0,'NOTHING!',.55),#5
n(13.3,14.25,'HE TRIES A PIPE!',.14),#6
n(14.5,15.25,'A DOG WHISTLE!',.5),#7
n(15.48,16.05,'NOTHING!',.75),#8
n(16.55,18.65,'HE PLAYS THEM... THE VIOLIN!',.14),#9
n(18.98,19.75,'STILL NOTHING!',1.25),#10
n(20.15,23.5,'SO HE CALLS THE TELEPHONE MAN! ALEXANDER GRAHAM BELL!',.16),#11
n(23.95,26.95,'AND BELL HIDES A SUPER MICROPHONE... UNDER THE NEST!',.14),#12
n(27.33,28.05,'AND THEY LISTEN!',.14),#13
l(1.4,2.25,'FOOTSTEPS?!',1.35,1.0),#14
n(28.52,32.6,"IT'S TINY ANT FEET... WALKING! AND NOT ONE WORD!",.12),#15
p(0,1.25,"SHHH! HE'S LISTENING!",.14),#16
n(33.2,35.95,"SO HE THINKS... ANTS HEAR SOUNDS THAT WE CAN'T!",.18),#17
l(2.98,3.89,'GOOD NIGHT, ANTS!',.16),#18
p(2.2,2.78,'IS HE GONE?',1.0),#19
p(3.28,3.86,'PARTY!!!',.6),#20
n(36.5,37.64,'WHAT DO YOU THINK ANTS SAY?',2.0),#21
]
build(L,{'n':.98,'l':.94,'p':1.42},0.75)
