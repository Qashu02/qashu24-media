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
# realistic giant sounds
def gstep(g=1,L=2.4,debris=1):
    t=T(L);sub=np.sin(2*np.pi*np.cumsum(30+46*np.exp(-t*16))/SR)*np.exp(-t*3.6)*1.5;body=S.lp(nz(L),150)*np.exp(-t*4.5)*5.0;hit=S.bp(nz(L),90,900)*np.exp(-t*24)*2.2;rum=S.lp(nz(L),70)*np.exp(-t*1.5)*np.minimum(1,t*9)*4.0
    dirt=S.bp(nz(L),700,3800)*np.exp(-t*4.2)*np.minimum(1,t*30)*(rng.random(len(t))>.985).astype('f4');dirt=np.convolve(dirt,np.exp(-np.arange(240)/50),'same')*.9*debris
    o=sub+body+hit+rum+dirt;d=int(.27*SR);o[d:]+=S.lp(o[:-d].copy(),260)*.30;return fade(np.tanh(o*.9*g),.002,.5)
def gmove(L=.9,g=1,creakg=.3):# a huge arm moving through the air, cloth and joints
    t=T(L);q=t/L;e=np.sin(np.pi*q)**1.3;o=S.lp(nz(L),260)*e*2.6+S.bp(nz(L),180,700)*e**2*.55;c=S.bp(np.sign(np.sin(2*np.pi*np.cumsum(38+16*np.sin(2*np.pi*1.3*t))/SR)),70,520)*e*creakg*.5;return fade((o+c)*g,.05,.12)
def rattle(L=.9,g=1):# planks, windows and pots shaking
    o=np.zeros(int(L*SR))
    for k in range(int(L*26)):
        l=.07;x=S.bp(nz(l),rng.uniform(250,900),rng.uniform(1500,4200))*np.exp(-T(l)*rng.uniform(40,90));i=int(rng.uniform(0,1)**1.7*(L-l)*SR);o[i:i+len(x)]+=x*rng.uniform(.3,1)
    return fade(o*.7*g,.004,.1)
def scream(L=.6,n=16,g=1):# a crowd lifted off its feet
    o=np.zeros(int((L+.2)*SR))
    for k in range(n):
        l=L*rng.uniform(.6,1);t=T(l);f=rng.uniform(260,620);ph=2*np.pi*np.cumsum(f*(1+.35*np.sin(np.pi*t/l)))/SR;v=S.bp(sum(np.sin(ph*h)/h for h in range(1,9)),500,3000)*np.sin(np.pi*t/l)**.7;i=int(rng.uniform(0,.12)*SR);o[i:i+len(v)]+=v[:len(o)-i]*rng.uniform(.4,1)
    return fade(o/np.sqrt(n)*.8*g,.01,.1)

def drone(f0,f1,n=38,g=1,mv=.09):# dark low pad: detuned saws, slow filter
    L=(f1-f0)/30;t=T(L);f=440*2**((n-69)/12);o=sum(np.sin(2*np.pi*f*r*t+3*np.sin(2*np.pi*mv*r*t)+i)/(1+.6*i) for i,r in enumerate((1,1.004,.5,1.498,2.003,2.99)));return fade((S.lp(o,420)*.5+S.lp(nz(L),140)*.8)*g*(.75+.25*np.sin(2*np.pi*.11*t)),.6,.6)
def strings(f0,f1,ns,g=1,trem=9):# tense tremolo strings, rising
    L=(f1-f0)/30;t=T(L);q=t/L;o=np.zeros(len(t))
    for n in ns:
        f=440*2**((n-69)/12)
        for d in(-.004,.003,.007):o+=S.bp(2*((f*(1+d)*t+.1*np.sin(2*np.pi*5*t)*.02)%1)-1,250,4200)
    return fade(o/len(ns)/3*(.45+.55*np.sin(2*np.pi*trem*t)**2)*(.12+.88*q**1.6)*g,.2,.05)
def heart(f0,f1,d=26,g=1):
    f=f0
    while f<f1:
        for dd,a in((0,1),(6,.7)):t=T(.28);ev(np.sin(2*np.pi*np.cumsum(38+34*np.exp(-t*26))/SR)*np.exp(-t*13)*1.5*g*a,f+dd,.9)
        f+=d
def sting2(L=1.8,g=1):# scare hit: low brass + screech
    t=T(L);o=sum(S.bp(2*((f*t)%1)-1,60,1400) for f in(41.2,43.6,61.7,65.4))*np.exp(-t*1.6)*.7+sum(S.bp(2*((f*(1-.02*t)*t)%1)-1,900,6000) for f in(830,879,932,988))*np.exp(-t*3.2)*.22+S.lp(nz(L),120)*np.exp(-t*3)*4;return fade(np.tanh(o*g),.004,.4)
def nwind(f0,f1,g=1):
    L=(f1-f0)/30;t=T(L);c=.5+.5*np.sin(2*np.pi*.17*t+1);return fade((S.bp(nz(L),180,700)*(.3+.7*c)+S.bp(nz(L),700,1500)*c**3*.35)*.5*g,.4,.4)
def rcreak(L=.7,f=120):t=T(L);ph=2*np.pi*np.cumsum(f*(1+.5*np.sin(np.pi*t/L))*(1+.08*np.sin(2*np.pi*11*t)))/SR;return fade(S.bp(np.sign(np.sin(ph))*(np.sin(2*np.pi*27*t)>.1),240,2200)*np.sin(np.pi*t/L)*.35,.03,.08)
def paper(L=.4):return fade(S.bp(nz(L),1800,7500)*(rng.random(int(L*SR))>.5)*np.abs(np.sin(2*np.pi*7*T(L)))**2*.5,.01,.06)
def flame(f0,f1,g=.3):put(firef((f1-f0)/30)*g,f0,.8)
def breath(L=2.0,g=1):t=T(L);q=t/L;return fade(S.bp(nz(L),70,520)*np.sin(np.pi*q)**.8*(.8+.2*np.sin(2*np.pi*13*t))*2.0*g,.1,.2)
sB=[1165];c=lambda n:s_(n,-5)
put(nwind(0,NF,1.0),0,1.2)
S.add(M,drone(0,c(4),33),0,.9);S.add(M,drone(c(4),c(9),31),c(4)/30,1.0);S.add(M,drone(c(9),c(11),30),c(9)/30,1.1);S.add(M,drone(c(11),c(13),33),c(11)/30,1.0);S.add(M,drone(c(13),c(16),36,.9),c(13)/30,.9);S.add(M,drone(c(16),NF,31,1.1),c(16)/30,1.1)
ev(S.whoosh(1.2),2,.7);ev(bell(196,3.0),s_(0,-6),.35)
flame(c(1),c(2));ev(paper(.5),s_(1,-3),.8);ev(sting2(1.2,.5),e_(1,-18),.35)
ev(creak(.5),s_(2,-2),.8);ev(rcreak(.8,110),s_(2,14),1.0);ev(rcreak(.7,95),s_(2,38),1.0)
ev(rcreak(.8,90),c(3)+4,.8);S.add(M,strings(c(3),e_(3,4),[57,58],.6),c(3)/30,.5);ev(S.pop(),e_(3,2),.35);ev(breath(1.0,.4),e_(3,3),.4)
heart(c(4),e_(4,2),24,.7)
for h,a in((e_(4,7),2.5),(e_(4,24),2.0)):ev(gstep(1.5,2.8),h,a);ev(rattle(1.2),h+1,1.2);ev(scream(.8,20),h+2,1.0)
ev(rcreak(.6,70),e_(5,-34),.4)
for k in range(3):ev(rcreak(.5,140+20*k),e_(5,-14)+k*13,1.6);ev(wood(.8),e_(5,-13)+k*13,.7)
heart(e_(5,-12),c(7),18,.9);S.add(M,strings(e_(5,-14),c(6),[62,63],.7),e_(5,-14)/30,.6)
ev(paper(.6),s_(6,-4),1.1);ev(paper(.4),s_(7,-4),.8);flame(c(6),c(8))
for k in range(5):ev(rcreak(.5,80+9*(k%3)),c(8)+6+k*14,.9)
ev(breath(2.4,.6),c(8)+10,.6)
heart(c(9),e_(9,-20),20,1.0);S.add(M,strings(c(9),e_(9,-18),[57,58,63],1.0),c(9)/30,.9);ev(breath(1.6,1.0),c(9)+8,1.0)
ev(gmove(.7,1.0,.6),e_(9,-20),1.2);ev(sting2(2.0,1.0),e_(9,-17),1.5)
heart(c(10),c(11),22,.7);ev(breath(1.6,.9),c(10)+6,.9)
ev(S.whoosh(.7),s_(11,-8),.6);ev(fanlow() if 'fanlow' in globals() else gstep(1.0),s_(11,0),1.4);ev(moo(1.15,72,1.6),e_(11,2),1.7);ev(horn(1.2,58),e_(11,2),.5);ev(gstep(.9),e_(11,14),1.3)
for h,a in((s_(12,5),1.9),(e_(12,4),2.4),(e_(12,20),2.8)):ev(gstep(1.6,2.8),h,a);ev(rattle(.9,.6),h+1,.7)
heart(c(12),c(13),14,1.0);S.add(M,strings(c(12),c(13)+2,[56,57,62,63],1.1),c(12)/30,1.0)
ev(breath(1.4,1.0),c(13)+2,.8);ev(gmove(1.5,1.6,.8),s_(13,6),1.8);ev(wind(1.0,1.2),s_(13,18),.7)
for k,n in enumerate((57,60,64,69)):S.add(M,S.pluck(n,1.4) if hasattr(S,'pluck') else 0,(c(14)+8+k*7)/30,.6)
ev(murmur(2.2,.7),c(14),.7);ev(cheer(1.0,.3),e_(14,-14),.4)
flame(c(15),c(16));ev(paper(.5),s_(15,4),.7);ev(sting2(1.2,.5),e_(15,-22),.4)
S.add(M,strings(s_(16,-3),e_(16,14),[50,57,58],.9),s_(16,-3)/30,.8)
ev(gstep(2.2,3.0),e_(16,14),3.4);ev(rattle(1.2),e_(16,15),1.2);ev(scream(.9,24),e_(16,16),.8);ev(sting2(1.4,.8),e_(16,14),.8)
finish()
