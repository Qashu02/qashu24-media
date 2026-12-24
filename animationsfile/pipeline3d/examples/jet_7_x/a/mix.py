import sys;sys.path.insert(0,'/home/claude/work/common');exec(open('/home/claude/work/common/mixlib.py').read())
def moo(L=1.0,f=118,g=1):
    t=T(L);q=f*(1+.22*np.sin(np.pi*np.minimum(1,t/L*1.3))-.12*(t/L)**2);ph=2*np.pi*np.cumsum(q*(1+.012*np.sin(2*np.pi*6*t)))/SR;o=sum(np.sin(ph*h)/h**.8 for h in range(1,14));a=np.minimum(1,t/L*4);return fade(np.tanh((S.bp(o,150,700)*.7+S.bp(o,700,1600)*(.25+.6*a)+S.bp(nz(L),300,1500)*.08)*.8)*np.sin(np.pi*np.minimum(1,.08+t/L*.92))**.5*g,.05,.12)
def jetn(L,f=300,g=1):# whine + rumble
    t=T(L);ph=2*np.pi*np.cumsum(f*np.ones(len(t))*(1+.01*np.sin(2*np.pi*3*t)))/SR;return fade((S.lp(nz(L),420)*.55+S.bp(nz(L),900,4200)*.13+np.sin(ph*6)*.028+np.sin(ph*9.03)*.018)*g,.1,.2)
def pass_(L=1.6,g=1):t=T(L);e=np.exp(-((t-L*.42)/(L*.17))**2);k=1.25-.5*(t>L*.42);ph=2*np.pi*np.cumsum(420*k)/SR;return fade(np.tanh((S.lp(nz(L),700)*1.6+S.bp(nz(L),700,5000)*.5+np.sin(ph)*.12)*e*1.5)*g,.05,.2)
def wub(L=.16,f=150):t=T(L);return fade((S.lp(nz(L),900)*.9+np.sin(2*np.pi*np.cumsum(f*(1+.6*np.sin(np.pi*t/L)))/SR)*.7)*np.sin(np.pi*t/L)**2,.01,.02)
def ding(f=1760,L=1.1):t=T(L);return fade((np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t)*np.exp(-t*4))*np.exp(-t*4.5)*.5,.001,.1)
def slidesnow(L):t=T(L);q=1-t/L;return fade((S.bp(nz(L),300,3500)*.55+S.lp(nz(L),240)*.9*(.6+.4*np.sin(2*np.pi*11*t)))*(q**.7)*1.1,.02,.25)
def radio(L=.12):return fade(S.bp(nz(L),1200,3000)*.5,.004,.02)
def chew(f,n=3,d=10,g=.35):
    for k in range(n):ev(fade(S.bp(nz(.09),300,1800)*.5,.02,.04),f+k*d,g)
def bellc(g=.4):t=T(.5);return fade(sum(np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,d in((640,9),(1010,12),(1720,18)))*.3*g,.001,.05)
SKYS=((0,s_(1,-1),1.0),(s_(3,-7),s_(5,31),.8),(s_(6,-2),s_(8,24),1.0),(s_(9,-2),s_(11,-2),.7))
for a,b,g in SKYS:put(wind(P(a,b),1.4),a,1.0);put(jetn(P(a,b),300,g),a,1.0)
for a,b in((s_(11,-2),s_(12,-2)),(s_(13,34),s_(14,-2))):put(wind(P(a,b),1.7),a,1.2)
put(jetn(P(s_(12,-2),s_(13,34)),340,.8),s_(12,-2),.9);put(jetn(P(s_(14,-2),s_(14,44)),240,.35),s_(14,-2),.8);put(wind(P(s_(14,-2),s_(14,44)),1.2),s_(14,-2),.8)
for a,b in((s_(1,-1),s_(3,-7)),(e_(5,3),s_(6,-2)),(s_(14,44),s_(19,-2)),(e_(19,3),s_(21,-1))):put(wind(P(a,b),.9),a,.8)
put(jetn(P(s_(16,-6),s_(19,-2)),260,.6),s_(16,-6),.8);put(jetn(P(e_(19,3),e_(20,16)),260,.45),e_(19,3),.8)
for a,b in((s_(19,-2),e_(19,3)),(s_(21,-1),s_(21,57)),(s_(22,-2),NF)):room(a,b)
# hook
ev(clank(.25)*.4,s_(0,44),.6);ev(squeak(1400,.12),s_(0,52),.4);ev(squeak(1300,.12),s_(0,62),.4)
ev(whistle(P(s_(1,2),e_(1,6)),1500,420),s_(1,2),.9);chew(s_(1,4),2);ev(bellc(),s_(1,22),.8);ev(pass_(1.5,1.3),s_(2,-14),1.6);ev(moo(.75,125),s_(2,1),1.0);ev(bellc(),s_(2,14),1.0)
# chase
ev(ding(1200,.8),s_(3),.4);ev(drum(80),s_(3,18),.7)
for k in range(3):ev(pass_(1.0,.7),s_(4,2)+k*17,.9)
ev(strain(.4),s_(4,64),.8);ev(slide(0,.5,240,760),s_(4,72),.7)
f=s_(4,74)
while f<s_(6,-3):ev(wub(),f,.9);f+=7.5 if f<s_(5) else 6
ev(S.pop(),s_(5,12),1.0);ev(boing(210,.35),s_(5,14),.6);ev(cluck and squeak(900,.1),e_(5,8),.4);ev(bellc(),e_(5,6),.8);ev(bellc(),e_(5,16),.8)
# cockpit
f=s_(6)
while f<s_(8,18):ev(wub(.14,170),f,.55);f+=6
for k in range(9):ev(clank(.18),s_(6,3)+k*7,.55);ev(tap(.8),s_(6,5)+k*7,.5)
for k in range(12):ev(beep(1500,.05),s_(6,2)+k*12,.3)
ev(whistle(P(s_(7),e_(7)),1500,480)*.5,s_(7),.8)
for o in(42,63):ev(S.tick(True),s_(7,o),1.0);ev(slam(),s_(7,o),.6)
ev(creak(.25),s_(8,7),.6);ev(clank(.3),s_(8,18),.9);ev(boom(2.0,1.2),e_(8,5),1.9);ev(S.whoosh(.8),e_(8,6),1.1);ev(whistle(.8,500,1500),e_(8,8),.7)
f=s_(9);d=6.
while f<e_(9,14):ev(wub(.18,140),f,.8);f+=d;d*=1.28
ev(ding(1760,1.3),e_(9,18),1.8);ev(S.musicbox(79,.8),s_(10,2),.6);ev(pass_(1.2,.6),s_(10,8),.9);ev(pass_(1.6,.6),s_(10,40),.9)
ev(flapc(.5),s_(11,-1),1.2);ev(creak(.3),s_(11,24),.4);ev(pass_(1.8,.45),s_(11,56),.8);ev(slide(0,.5,260,520),s_(11,84),.45)
for o in(26,30):ev(radio(),s_(12,o),.7)
ev(radio(),s_(13,-4),.8);ev(radio(),e_(13,2),.8);ev(boing(120,.35),s_(13,50),.4)
# landing
ev(whistle(1.2,700,420)*.4,s_(14,4),.6);ev(pass_(1.3,.8),s_(14,56),1.0);a=e_(14,2);b=s_(15,0)+0
stop=e_(15,-4)
ev(S.thud(),a,1.8);ev(boom(.9,.5),a,1.2);ev(slidesnow(P(a,stop)),a,1.7);ev(S.whoosh(.4),s_(15,12),.6);ev(creak(.4),stop-10,.8);ev(clank(.25),stop,1.0);ev(squeaks and scratchq(.15),stop+1,.9)
ev(moo(.7,112),s_(16),1.0);ev(bellc(),s_(16,10),.9);chew(s_(16,16),2)
for k in range(8):ev(fade(S.bp(nz(.13),900,5000)*.6,.02,.05),s_(17,-2)+k*8.7,.7)
ev(jetn(1.2,320,1.0),s_(17,46),1.0);ev(flapc(.3),s_(17,52),.6);ev(clank(.2),s_(18,4),.5)
for k in range(5):ev(tap(.9),s_(18,8)+k*8,.5)
ev(bell(980,.5),s_(19,-2),.7);ev(S.clink(),s_(19,4),.4);ev(boing(140,.3),s_(19,42),.4)
# waiting
f=e_(19,4);k=0
while f<e_(20):ev(S.tick(k%2==0),f,1.0);f+=5;k+=1
ev(snore2(.6),s_(20,34),.7);ev(snore2(.6),s_(20,52),.8);ev(bellc(),s_(20,22),.7)
for o in(5,11):ev(backfire(),e_(20,o),1.5)
ev(slide(0,.7,120,420),e_(20,16),1.0);ev(steam(.6),e_(20,17),.8);ev(ding(990,.7),e_(20,24),.5)
# repair
ev(S.pop(),s_(21,14),.5)
f=s_(21,34);k=0
while f<s_(21,55):ev(clang(420+60*(k%2),.3,1),f,.75);f+=7.5 if k%2 else 3.4;k+=1
ev(pass_(1.4,1.3),s_(21,56),1.5);ev(jetn(.9,380,1.4),s_(21,57),1.0);steps(s_(22),5,10,.6)
ev(slide(1,.3,300,620),s_(22,54),.4);ev(ding(1568,1.0),s_(22,66),1.0);ev(cheer(1.0),s_(22,64),.9)
ev(murmur(4.0,.7),s_(23),.6);ev(S.musicbox(74,.8),s_(23,2),.5);ev(S.crack(),s_(24,14),.25)
for k in range(4):ev(S.musicbox(84+k*2,.7),s_(24,62)+k*7,.55)
ev(moo(.95,128,1.2),s_(25),1.5);ev(S.crack(),s_(25,-3),.4);ev(bellc(),s_(25,16),1.0);laugh(s_(25,16),4,300,.3)
ost(0,s_(1,20),mi,.42,[50,53,55,57]);ost(s_(3,-6),s_(4,66),br,.5,[50,57,55,57]);ost(s_(6),s_(8,18),mi,.5,[50,53,55,57]);ost(s_(10),s_(12),ma,.48,[50,57,55,57]);ost(s_(12),s_(14),ma,.36,[50,57]);ost(s_(14),e_(14),mi,.36,None)
ost(s_(17),s_(19),ma,.44,[50,57,55,57]);ost(s_(19),e_(19),ma,.32,[50,57]);ost(e_(19,4),e_(20),mi,.3,None);ost(s_(21),s_(23),br,.5,[50,57,55,57]);ost(s_(23),s_(25,-6),ma,.46,[50,57,55,57])
finish()
