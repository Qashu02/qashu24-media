exec(open('sfxlib.py').read())
LF=json.load(open('lines_f.json'))
s=lambda i: LF[i][0]/30; e=lambda i: LF[i][1]/30
def crunch():
    t=np.arange(int(0.16*SR))/SR
    return (S.bp(noise(0.16),900,6000)*np.exp(-t*22)*(0.6+0.4*(rng.uniform(0,1,len(t))>0.6))*0.5).astype(np.float32)
def crackle(sec):
    n=np.zeros(int(sec*SR),np.float32)
    for _ in range(int(sec*14)):
        i=int(rng.uniform(0,sec-0.05)*SR); c=S.bp(noise(0.03),1200,7000)*np.exp(-np.arange(int(0.03*SR))/SR*150)
        n[i:i+len(c)]+=c*rng.uniform(0.2,1)
    return fade(n*0.35+S.lp(noise(sec),300)*0.15,0.2,0.2)
def bubble(sec):
    out=np.zeros(int(sec*SR),np.float32)
    for _ in range(int(sec*9)):
        b=S.drip()*0.5; i=int(rng.uniform(0,sec-0.2)*SR); out[i:i+len(b)]+=b
    return out
def sniff():
    L0=0.5; t=np.arange(int(L0*SR))/SR
    return (S.bp(noise(L0),1500,5000)*(np.sin(np.pi*t/L0)**2)*0.35).astype(np.float32)
def crash():
    x=wood_slam(1.2); y=S.hit(60,0.9)*0.8
    out=np.zeros(int(1.0*SR),np.float32); out[:len(x)]+=x; out[int(0.08*SR):int(0.08*SR)+len(y)]+=y[:len(out)-int(0.08*SR)]
    out[int(0.2*SR):int(0.2*SR)+len(x)]+=wood_slam(0.6)[:len(out)-int(0.2*SR)]
    return out
def scrape(L0=0.7):
    t=np.arange(int(L0*SR))/SR
    return (S.bp(noise(L0),1500,6000)*np.exp(-t*3)*0.4 + np.sin(2*np.pi*(2400+300*np.sin(t*40))*t)*np.exp(-t*5)*0.05).astype(np.float32)
def jingle(L0=0.9):
    out=np.zeros(int(L0*SR),np.float32)
    for k in range(9):
        c=S.clink()*0.5; i=int(rng.uniform(0,L0-0.4)*SR); out[i:i+len(c)]+=c
    return out
def click():
    t=np.arange(int(0.08*SR))/SR
    return (S.bp(noise(0.08),2000,8000)*np.exp(-t*90)+np.sin(2*np.pi*3100*t)*np.exp(-t*60)*0.4).astype(np.float32)
def hoof(L0=0.12):
    t=np.arange(int(L0*SR))/SR
    return (np.sin(2*np.pi*(140-200*t)*t)*np.exp(-t*35)+S.lp(noise(L0),900)*np.exp(-t*40)*0.5).astype(np.float32)
def gallop(sec):
    out=np.zeros(int(sec*SR),np.float32); t=0
    while t<sec-0.15:
        for d in (0,0.08,0.16):
            h=hoof()*rng.uniform(0.6,1); i=int((t+d)*SR); out[i:i+len(h)]+=h[:len(out)-i]
        t+=0.42
    return out
def whinny(L0=1.1):
    t=np.arange(int(L0*SR))/SR
    f0=700+250*np.sin(2*np.pi*9*t)*np.exp(-t*1.5)-200*t
    s=np.sign(np.sin(2*np.pi*np.cumsum(f0)/SR))*0.4+np.sin(2*np.pi*np.cumsum(f0*2)/SR)*0.3
    return (S.bp(s.astype(np.float32)+0.3*noise(L0),400,3500)*S.env(L0,0.05,0.6,0.5,0.3)*0.4).astype(np.float32)
def snort():
    t=np.arange(int(0.4*SR))/SR
    return (S.lp(noise(0.4),700)*np.exp(-t*8)*0.5).astype(np.float32)
def rope(L0=0.9): return paper(L0)*0.8 + S.lp(noise(L0),500)*0.1*S.env(L0,0.05,0.5,0.4,0.2)
def dive():
    x=S.whoosh(0.8); t=np.arange(len(x))/SR
    return (x+np.sin(2*np.pi*(80+300*t)*t)*S.env(0.8,0.3,1,1,0.1)*0.3).astype(np.float32)

D=DUR
put(wind(D),0,0.75,-0.1)                       # winter wind all through (lower inside below)
put(snort(),0.6,0.5,0.6)
for k in range(3): put(boot(),0.2+k*0.5,0.0)
put(crunch(),0.25,0.8,-0.2); put(crunch(),1.1,0.8,0.2)
put(S.whoosh(0.35),s(1)-0.15,0.6)              # cut to top-down
put(rope(0.8),s(1)+0.1,0.8); put(S.thud(),s(1)+0.2,0.5)
put(S.whoosh(0.4),s(2)-0.05,0.8,0.3)           # whip-pan up
put(door_creak(0.7),s(2)+0.1,0.8,0.3)
put(dive(),s(3)+0.9,0.9)                       # into the eye
put(S.whoosh(0.6),s(4),0.5)
put(snort(),s(4)+1.0,0.3,0.5)
t=s(5)
while t<s(6)+0.3: put(crunch(),t,0.9,-0.3+0.1*rng.uniform()); t+=0.27   # boys in the snow
put(S.clink(),s(5)+0.4,0.25,0.2)               # milk can
put(door_creak(0.9),s(6)-0.3,1.0)              # door crack
put(S.whoosh(0.5),s(6)+0.8,0.7)                # fly through
put(crackle(e(21)-s(7)),s(7),0.9)              # stove fire inside
put(room(e(21)-s(7)),s(7),0.6)
put(boot(),s(8)+0.05,0.7)
put(bubble(2.5),s(11),0.9,-0.3); put(sniff(),s(11)+0.8,0.9,0.1)
put(S.whoosh(0.3),s(13)-0.1,0.6)               # snap push
put(S.whoosh(0.35),s(15)+0.05,0.7)             # whip to the thief
put(crash(),s(16)+0.25,1.0)                    # lunge, chair tips
put(scrape(0.8),s(17),1.0,-0.2)                # gun slides
put(clack(),s(17)+0.75,0.7)
put(jingle(1.6),s(18)+0.5,0.8,0.2)             # keys fumbling
put(click(),s(19),1.0); put(S.clink(),s(19)+0.35,0.6)  # cuffs open + drop
put(rope(1.2),s(21),0.9)
put(door_creak(0.8),s(21)+1.0,0.7)
put(whinny(),s(21)+1.2,0.8,0.3); put(gallop(2.6),s(21)+1.4,0.9,0.2)
put(dive(),s(22)-0.4,0.7)
put(door_creak(1.0),s(23)-0.1,0.9)
for k in range(5): put(crunch(),s(24)+0.3+k*0.45,0.7)
mix=np.stack([L,R],1); mix/=np.max(np.abs(mix))+1e-9
sf.write('sfx.wav',mix*0.9,SR); print('sfx ok')
