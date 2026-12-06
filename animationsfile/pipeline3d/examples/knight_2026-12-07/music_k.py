import sys, json, numpy as np, soundfile as sf
sys.path.insert(0,'/home/claude/work/celkit')
from kit import sound as S
LF=json.load(open('lines_f.json')); DUR=json.load(open('dur.json'))['frames']/30
S.set_total(DUR+1); SR=S.SR
s=lambda i: LF[i][0]/30; e=lambda i: LF[i][1]/30
M=S.z()
BPM=112; b=60/BPM; e8=b/2
def ostinato(t0,t1,notes,g=0.5,oct=0):
    t=t0;k=0
    while t<t1-0.05:
        S.add(M,S.pluck(notes[k%len(notes)]+oct,0.45),t,g); t+=e8; k+=1
def bass(t0,t1,notes,g=0.6):
    t=t0;k=0
    while t<t1-0.05:
        S.add(M,S.pluck(notes[k%len(notes)]-12,0.7),t,g); t+=b; k+=1
def ticks(t0,t1,g=0.25,rate=1):
    t=t0;k=0
    while t<t1: S.add(M,S.tick(k%2==0),t,g); t+=e8/rate; k+=1
def pad(t0,t1,notes,g=0.25,br=900):
    L=t1-t0
    if L>0.2: S.add(M,S.pad(notes,L,br),t0,g)
Dm=[62,65,69,68]; sneak=[50,53,55,56,57,56,55,53]
# hook: mysterious minor ostinato + ticking clock + low pad
ostinato(0.0,s(3),[62,69,65,69,64,69,65,69],0.45); ticks(0,s(3),0.18); pad(0,s(4),[50,57,62],0.22,700)
S.add(M,S.sting(57),s(1)-0.05,0.35)                       # flash-forward sting
S.add(M,S.hit(45,1.2),s(2)+0.25,0.5)
# "how does that even happen?" rising question
for k,n in enumerate([62,64,65,67,69,70]): S.add(M,S.musicbox(n+12,0.9),s(3)+k*0.16,0.35)
# flashback: sneaky western pizzicato walk
bass(s(4),s(7),sneak,0.5); ostinato(s(5),s(7),[74,77,74,72,74,77,79,77],0.3)
# inside: tense pad + slow ostinato
pad(s(7),s(13),[50,53,57,60],0.2,800); bass(s(7),s(13),[50,50,49,49,48,48,47,47],0.4)
ostinato(s(9),s(11),[69,70,69,70],0.18)
for k,n in enumerate([74,77,81]): S.add(M,S.musicbox(n,1.2),s(11)+0.3+k*0.35,0.25)  # the stew smells good
# build: thief's eyes -> heartbeat + faster ticks + rising ostinato
ticks(s(13),s(15),0.22,2)
for k in range(int((s(15)-s(13))/0.62)): S.add(M,S.heartbeat(),s(13)+k*0.62,0.5)
ostinato(s(13),s(15)-0.1,[62,63,62,63,64,65,64,65],0.32,0)
# "Big mistake" -> silence, then the crash hit
S.add(M,S.hit(40,1.4),s(16)+0.25,0.7)
ostinato(s(16)+0.6,s(18),[74,72,70,69,67,65,64,62],0.35)
# counting stabs
cnt=e(18)-s(18)
for k in range(1,4): S.add(M,S.sting(55+k*2),s(18)+cnt*(k/4)+0.05,0.28)
# cuffs off -> sneaky getaway
bass(s(19),s(22)-0.3,sneak,0.5); ostinato(s(20),s(22)-0.3,[74,77,79,81,79,77,74,72],0.3); ticks(s(21),s(22)-0.3,0.15,2)
# "So who finds him?" pause, then twist twinkle
pad(s(22)+0.2,s(23),[62,65,69],0.18,600)
for k,n in enumerate([74,78,81,86]): S.add(M,S.musicbox(n,1.4),s(23)+k*0.13,0.4)
# ending: playful resolve
bass(s(24),DUR-0.8,[50,57,53,57],0.45); ostinato(s(24)+0.5,DUR-1.0,[74,69,77,69],0.25)
S.add(M,S.pad([50,57,62,65],2.0,800),DUR-1.6,0.3)
M=S.lp(M,8000); M/=np.max(np.abs(M))+1e-9
sf.write('music.wav',M*0.8,SR); print('music ok')
