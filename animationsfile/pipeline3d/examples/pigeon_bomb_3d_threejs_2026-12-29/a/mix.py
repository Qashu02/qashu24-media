import sys;sys.path.insert(0,'/home/claude/work/common');exec(open('/home/claude/work/common/mixlib.py').read())
def coo(L=.42,f=330,g=1):t=T(L);q=f*(1+.18*np.sin(np.pi*t/L));ph=2*np.pi*np.cumsum(q)/SR;return fade(S.bp((np.sin(ph)+.35*np.sin(2*ph))*(.6+.4*np.sin(2*np.pi*27*t)),180,1800)*np.sin(np.pi*t/L)**.7*.8*g,.02,.06)
def peck(g=1):t=T(.09);return fade((np.sin(2*np.pi*1350*t)*np.exp(-t*70)+np.sin(2*np.pi*620*t)*np.exp(-t*55)*.8+S.bp(nz(.09),900,6000)*np.exp(-t*110)*1.2)*g,.001,.02)
def ding(f=1760,L=1.1):t=T(L);return fade((np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t)*np.exp(-t*4)+.25*np.sin(2*np.pi*f*3.02*t)*np.exp(-t*8))*np.exp(-t*4.5)*.5,.001,.1)
def crunch(L=.28):
    o=np.zeros(int(L*SR))
    for k in range(9):c=S.bp(nz(.03),1200,7000)*np.exp(-T(.03)*90);i=int(rng.uniform(0,len(o)-len(c)));o[i:i+len(c)]+=c*rng.uniform(.4,1)
    return fade(o*1.2,.002,.03)
def rattle(n=12,g=.4):
    o=np.zeros(int(.9*SR))
    for k in range(n):c=peck(.35);i=int(rng.uniform(0,.75)*SR);o[i:i+len(c)]+=c
    return o*g
OUT=((s_(3,-2),s_(5,-3)),(s_(22,-4),e_(24,8)))
for a,b in((0,s_(2,-4)),):put(wind(P(a,b),1.4),a,1.2);ev(whistle(P(a,b)*.98,900,520)*.35,a,.8)
put(waves and water(P(s_(2,-4),s_(3,-2))),s_(2,-4),1.6);gulls(s_(2,-4),s_(2,50),2)
for a,b in OUT:put(wind(P(a,b),.3),a,.5);birds(a,b,.16)
for a,b in((s_(5,-3),s_(22,-4)),(e_(24,8),NF)):room(a,b)
# hook
ev(coo(.4,340),s_(0,34),.8);ev(coo(.5,380),s_(1,10),.6);ev(slide(1,.3,300,560),s_(1,30),.3)
for k in range(2):ev(peck(1.4),e_(1,9+k*8),1.6);ev(crunch(),e_(1,10+k*8),1.0)
ev(squeaks and creak(.5),e_(1,6),.5);ev(coo(.3,420),e_(1,18),.7)
# missing
ev(horn(1.0,120),s_(2,-2),.45);ev(whistle(P(s_(2,32),e_(2,2)),2300,380),s_(2,32),1.5);ev(crash(1.9)*.35,e_(2,2),.5);ev(boom(1.6,.7),e_(2,2),1.2);ev(fade(S.bp(nz(1.6),500,7000)*np.exp(-T(1.6)*2.0)*1.3,.01,.3),e_(2,2),1.4);ev(clank(.3),e_(2,12),.3)
# professor
for f in range(s_(3,4),s_(4,-4),9):ev(flapc(.12),f,.16)
for k in range(5):ev(coo(.32,rng.uniform(280,420)),s_(3,8)+k*20,.35)
ev(scratchq(.2),s_(3,30),.4);ev(scratchq(.2),s_(3,40),.4);ev(slide(1,.35,260,620),s_(3,58),.5);ev(S.rustle(.3),s_(4,-3),.6);ev(boing(190,.35),s_(4,-2),.5)
for k in range(3):ev(S.pop(),s_(4,48)+k*3,1.1);ev(boing(230+40*k,.25),s_(4,49)+k*3,.5)
# screen
ev(tap(1.0),s_(5,29),.8);ev(coo(.3,360),s_(5,34),.6);ev(beep(900,.08),s_(5,44),.35)
for k in range(2):ev(peck(1.3),s_(6,9)+k*11,1.4)
ev(ding(),s_(6,28),1.3);ev(rattle(14,1.0),s_(6,34),1.1);ev(coo(.3,430),s_(6,33),.6)
for k in range(2):ev(crunch(),s_(6,48)+k*8,1.2)
# machine gun
f=s_(7,-10)
while f<s_(7,44):ev(peck(.9),f,.85);f+=3.4
while f<e_(7,5):ev(peck(.9),f,.9);f+=2.6
for f in range(s_(7,-10),e_(7,4),6):ev(S.tick(True),f,.25)
ev(steam(1.0),s_(7,62),.6);ev(ding(1320,.9),e_(7,6),1.2);ev(coo(.35,300),e_(7,14),.7)
# bomb nose
for k in range(5):ev(clank(.35),s_(8,2)+k*9,.75);ev(fade(S.hp(nz(.12),3000)*.5,.005,.05),s_(8,2)+k*9,.7)
for i in range(3):ev(slide(0,.25,300,700),s_(8,47+i*8),.35);ev(boing(170+35*i,.4),s_(8,56+i*8),1.3);ev(coo(.22,340+50*i),s_(8,60+i*8),.5)
for L_ in(9,10):
    for k in range(2):
        for j in range(3):ev(peck(1.1),s_(L_,4)+k*9+j*.7,.9)
for k in range(5):ev(peck(1.1),s_(11,6)+k*12,.9)
ev(coo(.3,470),s_(11,22),.6);ev(creak(.4),s_(12,6),.5);ev(slide(0,.4,200,420),s_(12,8),.45);ev(coo(.35,240),s_(12,26),.5)
ev(peck(1.6),e_(13,4),2.4);ev(slam(),e_(13,4),.5);ev(peck(1.6),e_(13,10),2.6);ev(slam(),e_(13,10),.6)
for k in range(4):ev(S.tick(k%2==0),e_(13,13)+k*3,.4)
# money
ev(slide(1,.4,240,480),s_(14,5),.4);ev(S.clink(),s_(14,17),.7);ev(S.thud(),s_(14,52),1.4);ev(S.clink(),s_(14,53),1.2);ev(S.clink(),s_(14,56),.8);ev(boing(260,.3),s_(14,72),.6);ev(ding(2100,.8),s_(14,54),.8)
# demo
fanfare(s_(15),.55);ev(creak(.6),s_(15,33),.8)
for i in range(3):steps(s_(15,38)+i*3,5,8.7,.55)
for k in range(2):ev(peck(1.3),s_(16,14)+k*10,1.4)
for k in range(3):ev(ding(1568+262*k,1.0),s_(16,34)+k*7,1.3)
ev(cheer(1.0,.5),e_(16,-10),.7);ev(S.pop(),e_(16,-12),.8);ev(coo(.3,430),e_(16,2),.5)
crick(e_(16,10),s_(17,-2));ev(coo(.45,250),s_(17,36),1.0);ev(flapc(.3),s_(17,38),.6)
for k in range(5):laugh(s_(18)+k*12,6,150+45*(k%3),.6)
ev(cheer(1.9,.5),s_(18),.8);ev(slam(),s_(19,-1),2.2);ev(S.thud(),s_(19,-1),1.4);ev(boom(.8,.35),s_(19,-1),.9);ev(coo(.35,220),s_(19,14),.7)
for k in range(5):ev(peck(1.1),s_(20,6)+k*8,.9)
steps(s_(20,-2),3,6,.6);ev(honk(260,.25),s_(20,20),.4);ev(slide(1,.4,200,520),e_(21,-22),.4);ev(slam(),e_(21,-10),2.3);ev(S.thud(),e_(21,-10),1.5);ev(boom(.8,.35),e_(21,-10),1.0)
# home
steps(s_(22,-2),5,7.6,.4)
for i in range(3):
    for k in range(4):ev(tap(.35),s_(22,0)+k*9+i*3,.35)
for k in range(6):ev(coo(.3,rng.uniform(300,460)),s_(22,40)+k*6,.45)
ev(S.musicbox(76,.7),s_(22,40),.5);steps(s_(23,-2),5,9,.4);ev(tap(1.0),s_(23,41),.8);ev(S.tick(True),e_(23,4),.7);ev(S.tick(False),e_(23,12),.7);ev(S.tick(True),e_(23,20),.7);ev(slide(1,.25,240,420),s_(24,-9),.4)
for k in range(4):ev(peck(1.5),s_(24,-1)+k*8,2.0 if k==0 else 1.1)
ev(ding(1760,1.0),s_(24),1.1);ev(cheer(1.2),s_(24,2),1.0);ev(S.pop(),s_(24,1),.9)
for f in range(e_(24,8),s_(25,-5),4):ev(flapc(.14),f,.4)
ev(slide(0,.3,240,700),s_(25,-11),.5);ev(slam(),s_(25,-5),2.6);ev(S.thud(),s_(25,-5),1.5);ev(boing(140,.5),s_(25,-3),.8)
for k in range(5):ev(coo(.16,380+50*(k%3)),e_(25,4)+k*4,.7)
ev(S.musicbox(74,1.0),e_(25,10),.5);ev(S.musicbox(81,1.0),e_(25,16),.5)
ost(0,e_(1,6),mi,.42,[50,53,55,57]);ost(s_(2),s_(2,30),mi,.4,[50,53]);ost(s_(3),s_(5),ma,.42,[50,57,55,57]);ost(s_(5),s_(6,28),br,.42,[50,57,55,57]);ost(s_(7,-10),e_(7),br,.5,[50,57,55,57]);ost(s_(8),s_(11),ma,.46,[50,57,55,57]);ost(s_(11),s_(13,-2),mi,.38,None)
ost(s_(14),s_(16),ma,.44,[50,57,55,57]);ost(s_(16),e_(16),br,.45,[50,57,55,57]);ost(s_(18),s_(19,-6),ma,.4,[50,57,55,57]);ost(s_(20),e_(21,-20),mi,.4,[50,53]);ost(s_(22),s_(23),ma,.36,[50,57]);ost(s_(23),e_(23),mi,.3,None);ost(s_(24,2),e_(24,8),br,.55,[50,57,55,57]);ost(e_(24,8),s_(25,-10),mi,.36,[50,53])
finish()
