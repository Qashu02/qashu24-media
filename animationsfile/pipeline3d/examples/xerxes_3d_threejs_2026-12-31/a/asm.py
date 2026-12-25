import sys;sys.path.insert(0,'/home/claude/work/common')
from asmlib import build
T=1.3;n=lambda c,gap=.08,g=1.03:('N','n',None,None,T,gap,c,g);x=lambda t,gap,g=1.1:('X','x',None,None,1,gap,t,g);gg=lambda t,gap,g=1.05:('G','g',None,None,1,gap,t,g)
L=[
n('THESE SOLDIERS... ARE WHIPPING THE OCEAN!',.02),#0
n('AND THE OCEAN... IS ABOUT TO WHIP BACK!',.45),#1
n('XERXES! KING OF PERSIA! THE MOST POWERFUL MAN IN THE WORLD!',1.0),#2
n("HE WANTS GREECE! BUT THERE'S A SEA IN THE WAY!",.1),#3
x('BUILD ME A BRIDGE!',.15),#4
n("THEY BUILD IT! IT'S BEAUTIFUL! AND THEN...",.5),#5
n('GONE!',1.25),#6
gg('SIR... IT WAS THE WEATHER!',.2),#7
x('NO! IT WAS... THE SEA! PUNISH IT!',.12),#8
n('ONE HUNDRED! TWO HUNDRED! THREE HUNDRED LASHES!',.3),#9
n('THEY THROW IN CHAINS!',.12),#10
n('AND THE GREEKS SAY THEY EVEN HAD TO INSULT IT!',.55),#11
gg('YOU... SALTY... BITTER... WATER!',.12),#12
gg('...IT STARTED IT!',.95),#13
n('SO HE TRIES AGAIN! HE TIES TOGETHER SIX HUNDRED SHIPS!',.2),#14
n('AND MARCHES ACROSS THE TOP! SEVEN DAYS! SEVEN NIGHTS!',.1),#15
n('IT WORKS! HE BEAT THE SEA!',.35),#16
n('THEN HE LOSES THE BIG BATTLE... AT SEA!',.3),#17
n('AND HIS ARMY RUNS HOME TO THE BRIDGE...',.75),#18
n("AND IT'S GONE! ANOTHER STORM!",.7),#19
x('...SWIM!',.5),#20
n('THE OCEAN GOT HIM BACK!',1.0),
n('SO WHO WON THIS FIGHT?',1.35)]
build(L,{'n':.98,'x':1,'g':1},0.5)
