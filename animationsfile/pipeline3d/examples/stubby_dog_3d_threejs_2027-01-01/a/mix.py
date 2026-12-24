import sys;sys.path.insert(0,'/home/claude/work/common');exec(open('/home/claude/work/common/mixlib.py').read())
def woof(f=330,L=.20,g=1):# small dog bark: fast rise and fall with a rough edge
    t=T(L);q=f*(1+.9*np.sin(np.pi*np.minimum(1,t/L*1.4))*np.exp(-t*3));ph=2*np.pi*np.cumsum(q*(1+.03*np.sin(2*np.pi*70*t)))/SR;o=sum(np.sin(ph*h)/h**.7 for h in range(1,10));return fade(np.tanh((S.bp(o,350,3200)*.8+S.bp(nz(L),500,3500)*.5)*1.4)*np.sin(np.pi*np.minimum(1,t/L*1.05))**.6*g,.004,.04)
def woofs(f,n=2,d=9,g=1.1,p=330):
    for k in range(n):ev(woof(p*(1+.05*(k%2))),f+k*d,g)
def grrr(L=.6,g=1):t=T(L);ph=2*np.pi*np.cumsum(115+18*np.sin(2*np.pi*3*t))/SR;return fade(S.bp(np.sign(np.sin(ph))*(np.sin(2*np.pi*31*t)>-.3)+nz(L)*.5,200,1800)*.45*g,.05,.08)
def sniff(n=3):
    o=[]
    for k in range(n):L=.09;t=T(L);o+=[S.bp(nz(L),1200,5000)*np.sin(np.pi*t/L)*.55,np.zeros(int(.05*SR))]
    return np.concatenate(o)
def lick(f,n=8,d=5,g=.5):
    for k in range(n):t=T(.08);ev(fade(S.bp(nz(.08),700,2600)*np.sin(np.pi*t/.08)*.7,.005,.02),f+k*d,g);ev(slide(1,.06,500,900)*.4,f+k*d+1,g)
def rip(L=.45):t=T(L);return fade(S.bp(nz(L),900,6500)*(.35+.65*(np.sin(2*np.pi*(38+40*t/L)*t)>0))*1.1,.004,.05)
def ding(f=1760,L=1.1):t=T(L);return fade((np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t)*np.exp(-t*4))*np.exp(-t*4.5)*.5,.001,.1)
def shell(f,g=1):ev(whistle(.85,2300,520),f-24,.9*g);ev(boom(2.0,1.2),f,1.8*g)
def paws(a,b,d=3.4,g=.35):
    f=a
    while f<b:ev(tap(.9),f,g);f+=d
def march(a,b,d=13,g=.5):
    f=a
    while f<b:t=T(.1);ev(S.lp(nz(.1),700)*np.exp(-t*40)*1.4,f,g);f+=d
def hbell(n,d=8,g=1):# hand bell
    o=np.zeros(int((n*d/30+1.0)*SR))
    for k in range(n):
        t=T(1.0);x=sum(a*np.sin(2*np.pi*1180*r*t)*np.exp(-t*q)for r,a,q in((1,1,4),(2.01,.7,6),(2.98,.5,8),(5.4,.3,12)))*.35;i=int(k*d/30*SR);o[i:i+len(x)]+=x[:len(o)-i]
    return fade(o*g,.001,.1)
def oompah(a,b,g=.8):
    k=0;f=a
    while f<b:ev(tuba(38 if k%4<2 else 45,.22),f,g) if k%2==0 else ev(honk(294,.10)*.5,f,g*.6);ev(drum(75),f,g*.6) if k%2==0 else None;f+=7.5;k+=1
def crowd(a,b,g=1):put(cheer(P(a,b),1.0),a,g)
# trench
for a,b in((0,s_(3,-3)),(s_(11,-3),s_(16,-3)),(s_(19,-3),s_(20,-2))):battle(int(a),int(b))
ev(boing(300,.4),s_(0,6),1.3);ev(squeak(1500,.12),s_(0,4),.6)
for k in range(3):ev(S.whoosh(.35),s_(0,16)+k*2,.8);ev(flop(),s_(0,23)+k*2,1.0)
ev(clank(.3),s_(0,30),.8);ev(clank(.25),s_(0,35),.6);ev(splat() if 'splat' in globals() else flapc(.25),s_(0,36),.8)
woofs(s_(1,2),2,10,1.2)
shell(e_(1,17),1.2);ev(crash(1.9)*.5,e_(1,20),.8)
for k in range(4):ev(S.pop(),s_(2,6)+k*5,.5)
ev(ding(1318,.9),e_(2,2),.7)
# camp
birds(s_(3),s_(5,-4));march(s_(3),s_(4),13,.6);ev(S.whoosh(.6),s_(3,2),.4);paws(s_(3,44),s_(4,20),3.2,.5);woofs(s_(3,70),1,9,.7,380)
ev(slide(0,.35,700,300),s_(4,2),.4)
for k in range(8):ev(S.whoosh(.12),s_(4,24)+k*3,.5)
ev(S.musicbox(83,.8),s_(4,50),.6);woofs(s_(4,64),2,8,.8,390)
# ship
gulls(s_(5),s_(6,-4),4);waves(s_(5,-2),s_(6,-4),.8);ev(horn(1.6,98),s_(5,2),1.0);steps(s_(5,4),6,9,.5);ev(S.pop(),s_(5,30),.7)
ev(rubber(.2),e_(5,2),.5);ev(sneeze(),e_(5,10),1.2);ev(gulp(),e_(5,20),.9)
# cabin
room(s_(6,-3),s_(11,-3));steps(s_(6),3,8,.7);ev(flapc(.35),s_(6,20),1.1);ev(slide(1,.25,300,800),s_(6,22),.6);ev(S.pop(),s_(6,28),.6)
ev(slam(),s_(7,-2),.5);ev(gulp(),s_(8,8),.8)
ev(boing(420,.3),s_(8,34),.9);ev(ding(1568,1.2),s_(8,40),1.2);ev(fade(S.pluck(74,.6)),s_(9,-4),.4)
fanfare(s_(9,-2),.55);ev(S.musicbox(76,.8),s_(10,2),.5);ev(tap(1.2),s_(10,8),.7)
# shells
shell(s_(11,10));shell(s_(11,26));shell(s_(11,44),1.1)
ev(boing(320,.4),s_(12,14),1.3);ev(squeak(1600,.12),s_(12,12),.6);woofs(s_(12,36),2,10,1.2)
for k in range(3):ev(clank(.12),s_(12,50)+k*3,.4)
ev(S.whoosh(.4),e_(13,2),.8);ev(whistle(.4,500,1300)*.5,e_(13,3),.6);ev(flop(),e_(13,11),1.0);ev(clank(.3),e_(13,27),1.0);ev(flapc(.25),e_(13,28),1.0);shell(e_(13,36),1.1)
# gas
ev(sniff(3),s_(14,-1),1.0);ev(sniff(4),s_(14,16),1.0);put(hiss(P(s_(14,-2),s_(16,-3)),1.0),s_(14,-2),.8);woofs(s_(14,38),1,9,.9)
ev(rubber(.35),s_(15,8),.7);ev(S.pop(),s_(15,22),.7);ev(S.lp(woof(300),700)*2.2,s_(15,50),1.2);ev(S.lp(woof(320),700)*2.2,s_(15,59),1.2)
# night
crick(s_(16,-2),s_(19,-4));paws(s_(16),s_(16,30),4,.3);ev(sniff(4),s_(16,14),.8)
for o in(33,42):ev(flapc(.2),s_(16,o),.4)
ev(S.crack(),s_(16,44),.5);ev(boing(260,.35),e_(16,-12),1.0);woofs(e_(16,-6),2,7,1.2,300)
paws(s_(17),s_(17,34),2.4,.5);ev(grrr(.8),s_(17,2),1.0);ev(grrr(.6),s_(17,34),1.0);ev(rip(),s_(17,48),1.6);ev(slide(1,.3,320,980),s_(17,51),.8)
ev(wood(1),s_(18,-15),.8)
for a in(-12,20,42):ev(grrr(.5),s_(18,a),.8)
# battles
for o in(2,16,29,42):ev(wood(1.2),s_(19,o),1.1);ev(boom(1.4,.9),s_(19,o)+1,1.3)
ev(ding(1760,1.2),s_(19,44),.9);woofs(s_(19,52),1,9,.9)
# presidents
birds(s_(20),s_(21,46));ev(S.pop(),s_(20,4),.6);ev(S.pop(),s_(20,19),.6);ev(S.pop(),s_(20,35),.6)
ev(fade(S.bp(nz(.9),200,1800)*(np.sin(2*np.pi*13*T(.9))>0)*.45,.05,.1),s_(21,16),.9);ev(ding(1318,1.3),s_(21,34),1.1);fanfare(s_(21,48),.9);ev(cheer(1.0),s_(21,52),.8);ev(clank(.2),s_(21,60),.6)
# stadium
crowd(s_(22,-3),s_(24,-24),.9);ev(tweet(2,2900),s_(22,2),.7);paws(s_(23),s_(23,36),2.6,.5)
for k in range(5):ev(drum(130)*.5,s_(23,2)+k*7,.6)
ev(tweet(3,2900),s_(23,36),.9);ev(cheer(1.6,1.4),s_(23,38),1.5);woofs(s_(23,60),2,9,.9)
# parade
oompah(s_(24,-24),s_(24,24),1.0);ev(boing(320,.4),s_(24,26),1.3)
ev(S.whoosh(.35),e_(24,14),.8)
for k in range(6):ev(flop(),e_(24,18)+k*2.6,.9)
ev(tuba(33,.7),e_(24,22),1.2);ev(clang(240,1.3),e_(24,31),.9);ev(drum(70),e_(24,34),1.2);ev(clank(.2),e_(24,41),.5)
ev(hbell(4),s_(25,-13),1.1);ev(hbell(3),s_(25,18),.9)
lick(s_(25,24),10,6,.6);laugh(s_(25,62),4,150,.3);woofs(NF-22,1,9,1.1,360)
ost(0,s_(3,-6),mi,.42,[50,53,55,57]);ost(s_(3),s_(5,-4),ma,.46,[50,57,55,57]);ost(s_(5),s_(7,-4),br,.42,[50,57,55,57]);ost(s_(9),s_(11,-4),ma,.44,[50,57]);ost(s_(11),s_(14,-4),mi,.48,[50,53,55,57]);ost(s_(14),s_(16,-4),mi,.36,None)
ost(s_(16),s_(17),mi,.32,None);ost(s_(17),s_(19,-4),mi,.46,[50,53,55,57]);ost(s_(19),s_(24,-26),br,.48,[50,57,55,57]);ost(s_(25,16),NF,ma,.48,[50,57,55,57])
finish()
