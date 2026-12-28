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
C1=114;MO=e_(1,3);FA=s_(2,-3);KD=s_(3,-4);BU=s_(4,-4)
put(wind(P(0,C1),.5),0,.5);ev(moo(.8,98,.5),4,.35);ev(S.whoosh(.8),62,1.0);ev(cheer(1.1,.4),84,.8)
for k in range(6):ev(tap(.8),C1+k*4.6,.35)
ev(crowd(.75,20),s_(1,8),.55);ev(S.whoosh(.25),MO-3,.7)
ev(moo(1.25,82,1.5),MO,1.5);ev(crowd(1.15,34),MO,1.3);ev(horn(1.1,82),MO,.5);ev(bell(310,1.2),MO+4,.4);ev(bell(330,1.0),MO+15,.35)
ev(slam(),FA+2,1.0);ev(slam(),FA+13,1.2);ev(creak(.5),FA+16,.5)
for k in range(3):ev(gulp(),FA+20+k*8,.35)
ev(slide(0,.5,240,900),KD+6,.4);ev(squeal(.3,620,.35),KD+12,.5)
ev(whistle(.40,1500,380),BU+4,.7);ev(clang(150,2.0),BU+16,1.7);ev(boom(1.2,.6),BU+16,1.1);ev(slam(),BU+16,1.6)
ev(moo(.42,185,1.0,.7),BU+36,1.0)
ost(0,MO-2,br,.46,[50,57,55,57]);ost(FA,KD-2,mi,.34,[50,53]);ost(KD,BU+10,mi,.44,[50,53,55,57])
finish()
