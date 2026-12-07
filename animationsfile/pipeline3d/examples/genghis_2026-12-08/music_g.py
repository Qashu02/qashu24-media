import sys, json, numpy as np, soundfile as sf
sys.path.insert(0,'/home/claude/w/celkit')
from kit import sound as S
LF=json.load(open('lines_f.json')); DUR=json.load(open('dur.json'))['frames']/30
S.set_total(DUR+1); SR=S.SR
s=lambda i: LF[i][0]/30; e=lambda i: LF[i][1]/30
M=S.z()
BPM=116; b=60/BPM; e8=b/2
def ostinato(t0,t1,notes,g=0.5,oct=0):
    t=t0;k=0
    while t<t1-0.05: S.add(M,S.pluck(notes[k%len(notes)]+oct,0.45),t,g); t+=e8; k+=1
def bass(t0,t1,notes,g=0.6):
    t=t0;k=0
    while t<t1-0.05: S.add(M,S.pluck(notes[k%len(notes)]-12,0.7),t,g); t+=b; k+=1
def ticks(t0,t1,g=0.25,rate=1):
    t=t0;k=0
    while t<t1: S.add(M,S.tick(k%2==0),t,g); t+=e8/rate; k+=1
def drums(t0,t1,g=0.5):
    t=t0;k=0
    while t<t1-0.05:
        S.add(M,S.hit(48 if k%4==0 else 55,0.5),t,g*(1 if k%2==0 else 0.6)); t+=e8; k+=1
def pad(t0,t1,notes,g=0.25,br=900):
    if t1-t0>0.2: S.add(M,S.pad(notes,t1-t0,br),t0,g)
HIT=s(5)+15/30
# hook: mysterious minor ostinato + ticking + low pad; sting on the twist promise
ostinato(0.0,s(3)-0.1,[62,69,65,69,64,69,65,69],0.42); ticks(0,s(3),0.18); pad(0,s(3),[50,57,62],0.22,700)
S.add(M,S.sting(57),s(1)-0.05,0.35)
for k,n in enumerate([62,65,69,72]): S.add(M,S.musicbox(n+12,0.9),s(2)+0.2+k*0.14,0.3)
# battle: war drums + driving bass
drums(s(3),HIT-0.35,0.45); bass(s(3),HIT-0.35,[50,50,53,55],0.5); pad(s(3),HIT,[50,57,62,65],0.18,900)
S.add(M,S.hit(40,1.6),HIT,0.6)                                   # silence before the shot, then the hit
# camp: tense pad + slow bass, heartbeat build to the archer stepping out
pad(s(6),s(11),[50,53,57,60],0.2,800); bass(s(6),s(9),[50,50,49,49,48,48,47,47],0.4)
ticks(s(8),s(10),0.2,2)
for k in range(int((s(10)-s(8))/0.6)): S.add(M,S.heartbeat(),s(8)+k*0.6,0.5)
S.add(M,S.hit(45,1.0),s(10)+0.05,0.4)                            # "what he says next?"
# confession: hush pad, then warmth when Genghis spares him
pad(s(11),s(14),[50,53,57],0.16,600)
pad(s(14),s(16),[50,57,62,66],0.2,900)
for k,n in enumerate([74,78,81]): S.add(M,S.musicbox(n,1.2),e(15)-0.4+k*0.14,0.35)   # "arrow"
# legend montage: heroic gallop
drums(s(16),s(17),0.45); ostinato(s(16),s(17),[62,66,69,74,69,66],0.38); bass(s(16),s(17),[50,57,55,57],0.5)
# "here's the crazy part": ticks build, then drop to silence before the twist
ticks(s(17),s(18)-0.1,0.22,2); pad(s(17),s(18)-0.1,[50,53,57],0.18,700)
for k,n in enumerate([74,78,81,86]): S.add(M,S.musicbox(n,1.4),s(19)+0.05+k*0.13,0.4)  # twist twinkle
# playful resolve
bass(s(20),DUR-0.6,[50,57,53,57],0.45); ostinato(s(20)+0.1,DUR-0.8,[74,69,77,69],0.25)
S.add(M,S.pad([50,57,62,66],1.8,800),DUR-1.8,0.3)
M=S.lp(M,8000); M/=np.max(np.abs(M))+1e-9
sf.write('music.wav',M*0.8,SR); print('music ok')
