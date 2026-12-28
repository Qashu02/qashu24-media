import sys;sys.path.insert(0,'/home/claude/work/common');exec(open('/home/claude/work/common/mixlib.py').read())
def moo(L=1.0,f=105,g=1,op=1.0):
    t=T(L);q=t/L;ph=2*np.pi*np.cumsum(f*(.86+.22*np.sin(np.pi*np.minimum(1,q*1.1))-.10*q)*(1+.012*np.sin(2*np.pi*5.5*t)))/SR
    s=sum(np.sin(ph*k)/k**.9 for k in range(1,22));m=np.minimum(1,q*5)
    a=S.bp(s,120,420)*1.0;b=S.bp(s,500,1000)*.9*m*op;c=S.bp(s,1900,2700)*.18*m
    return fade((a+b+c)*np.minimum(1,(1-q)*6)*.35*g,.06,.12)
def crowd(L,n=26,lo=120,hi=330):
    o=np.zeros(int((L+.3)*SR))
    for k in range(n):
        x=moo(L*rng.uniform(.8,1),rng.uniform(lo,hi),rng.uniform(.4,1));i=int(rng.uniform(0,.2)*SR);o[i:i+len(x)]+=x[:len(o)-i]
    return o/np.sqrt(n)*1.6
def ach():return np.concatenate([S.bp(nz(.18),500,2500)*np.linspace(0,.6,int(.18*SR))**1.5,fade(np.tanh((S.bp(nz(.9),300,5000)*np.exp(-T(.9)*4.5)*2.4+sum(np.sin(2*np.pi*150*k*T(.9))/k for k in range(1,7))*np.exp(-T(.9)*6))*1.3),.002,.2)])
def squirt(L=.16):t=T(L);return fade(S.bp(nz(L),900,5200)*np.sin(np.pi*t/L)*.8,.01,.04)
C1=114;MO=e_(1,2);FA=s_(2,-3);KD=s_(3,-4);BU=s_(4,-4)
put(wind(P(0,C1),.5),0,.5);ev(wind(1.6,2.0),0,1.0);ev(S.whoosh(.9),6,1.0);ev(slam(),44,.8);ev(boom(.8,.35),44,.6);ev(moo(.8,98,.6),60,.5);ev(cheer(.8,.35),92,.6)
for k in range(6):ev(tap(.8),C1+k*4.6,.35)
ev(crowd(.75,20),s_(1,14),.55);ev(S.whoosh(.25),MO-3,.7)
ev(moo(1.25,82,1.5),MO,1.5);ev(crowd(1.15,34),MO,1.3);ev(horn(1.1,82),MO,.5);ev(bell(310,1.2),MO+4,.4);ev(bell(330,1.0),MO+15,.35)
ev(slam(),FA+2,1.0);ev(slam(),FA+13,1.2);ev(creak(.5),FA+16,.5)
for k in range(3):ev(gulp(),FA+20+k*8,.35)
ev(slide(0,.5,240,900),KD+6,.4);ev(squeal(.3,620,.35),KD+12,.5)
ev(whistle(.40,1500,380),BU+4,.6);ev(clang(150,2.0),BU+16,1.7);ev(boom(1.2,.6),BU+16,1.1);ev(slam(),BU+16,1.6)
ev(moo(.42,185,1.0,.7),BU+33,1.0)
# tank
a=s_(5,-6);ev(S.whoosh(.3),a,.6);room(a,s_(6,-3));ev(creak(.4),a+6,.9);ev(creak(.35),a+16,.8)
for k in range(2):ev(gulp(),a+18+k*27,.8);ev(clang(900,.4,.2),a+20+k*27,.35)
ev(boing(150,.4),s_(5,26),.5)
# mayor
ev(honk(330,.18),s_(6,-6),.5);ev(cheer(.7,.35),s_(6,30),.6)
# tea
ev(S.clink(),s_(7,2),.6);ev(glug(6,5,300),s_(7,13),.9);ev(hiss(.8,.8),s_(7,14),.6)
# ice cream
ev(slide(1,.35,300,900),s_(8,12),.6);ev(S.whoosh(.3),s_(8,16),.7);ev(slam(),s_(8,30),.7);ev(gulp(),s_(8,31),1.0);ev(bubbles(.5,14,.6),s_(8,32),.7)
# cheese
ev(rubber(.15,240),s_(9,6),.4);ev(S.whoosh(.25),e_(9,-14),.7);ev(slam(),e_(9,-9),1.6);ev(clang(210,1.0),e_(9,-9),.9);ev(creak(.4),e_(9,0),.7);ev(gulp(),e_(9,9),1.2)
# pull
for k in range(4):ev(strain(.32),s_(10,-3)+k*8,.8);ev(creak(.25),s_(10,0)+k*8,.6)
ev(bubbles(1.1,16,.7),s_(10,-2),.8)
a=e_(10,5)
for k in range(6):ev(squirt(),a+k*3.4,1.1);ev(S.bp(nz(.05),1200,5000)*.5,a+k*3.4+3,.6)
ev(slam(),a+15,.9);ev(clang(260,.6),a+15,.5);ev(moo(.4,170,.8,.8),a+3,.5)
# sip
ev(clang(300,.5,.3),s_(11,4),.4);ev(glug(7,5,120),s_(11,15),1.6);ev(clang(240,.6,.4),s_(12,-6),.4)
ev(rubber(.3,140),s_(12,2),.3);ev(S.pop(),s_(13,-2),.8);ev(S.musicbox(79,.6),s_(13,0),.5)
ev(cheer(1.1,.9),s_(14,-3),1.1);fanfare(s_(14,-2),.5)
for k in range(4):ev(S.pop(),s_(14,2)+k*6,.5)
# sneeze
ev(slide(1,.5,160,420),s_(15,6),.5);ev(creak(.5),s_(16,4),.4);ev(slide(1,.6,240,900),s_(16,10),.5)
a=e_(16,6);ev(ach(),a-5.4,2.6);ev(boom(1.4,.8),a,1.4);ev(wind(1.2,2.2),a,1.3);ev(S.pop(),a+3,1.2)
for k in range(5):ev(clang(rng.uniform(400,900),.5,.3),a+4+k*3,.25)
ev(moo(.5,150,1.0),a+4,.7)
ev(slide(0,1.0,1100,300),s_(17,-2),.45)
for k in range(4):ev(S.whoosh(.2),s_(17,0)+k*7,.4)
ev(S.sting(55) if hasattr(S,'sting') else boom(1,.5),s_(18,-3),.7);ev(cheer(1.5,.7),s_(18,0),.9);ev(fade(S.whoosh(.7)),s_(18,14),.7)
for k in range(3):ev(gulp(),s_(19,-3)+k*24,.35)
ev(crowd(.4,8,300,480),e_(19,0),.35)
ev(S.musicbox(74,.6),s_(20,-3),.4);ev(moo(.75,96,1.2),e_(20,11),1.3);ev(bell(330,.8),e_(20,13),.35)
ost(0,MO-2,br,.46,[50,57,55,57]);ost(FA,KD-2,mi,.34,[50,53]);ost(KD,BU+10,mi,.44,[50,53,55,57])
ost(s_(5,24),s_(6,-3),mi,.32,[50,53]);ost(s_(6),e_(9,-14),br,.48,[50,57,55,57]);ost(s_(10,-2),s_(11,-2),ma,.52,[50,57,55,57]);ost(s_(11),s_(12,-14),mi,.28,[50,53]);ost(s_(13),s_(15,-3),br,.52,[50,57,55,57]);ost(s_(15),e_(16,-2),mi,.40,[50,53]);ost(s_(18),s_(19,-6),ma,.52,[50,57,55,57]);ost(s_(20),NF-12,br,.42,[50,57,55,57])
finish()
