import numpy as np, soundfile as sf, subprocess, json
SR=24000; G='/home/claude/train/gem'
# (who, source, t0, t1, tempo, gap_before, lift)
L=[('N','narr',0,5.54,1.08,0,1.1),('B','bb',0,99,1.0,0.1,1.1),('N','narr',5.54,12.36,1.12,0.12,1.0),('N','narr',12.36,17.93,1.1,0.12,1.05),
   ('T','trump',0,99,1.0,0.1,1.0),('N','narr',17.93,19.44,1.05,0.12,0.95),('N','narr',19.44,22.99,1.1,0.1,1.05),('L','list',0,99,1.05,0.08,1.1),
   ('N','narr',22.99,27.26,1.1,0.1,1.15),('N','narr',27.26,28.74,1.0,0.45,0.85),('N','narr',28.74,32.68,1.1,0.1,1.1),('N','narr',32.68,37.36,1.08,0.35,1.15)]
TXT=["In 1845, a scientist put a TRUMPET band on a speeding train... on purpose!","Play! And do NOT stop!",
 "His name? Buys Ballot. And he's testing a wild idea: that a moving sound changes its pitch!","First try? February. Freezing! Hail! Snow! The trumpeters can't even play!",
 "My lips... are FROZEN!","So... they wait for June.","The train roars past, and the trumpets hold ONE note...","Whoa! It went UP... then DOWN!",
 "Higher coming in! Lower going away! Doppler was RIGHT!","But here's the funny part.","Buys Ballot proved it... and STILL didn't believe it for the stars!",
 "And today? Police radar uses that same trick... to catch YOU speeding!"]
def seg(src,t0,t1,tempo):
    dur=min(t1,99)-t0
    af=f'atrim={t0}:{t1 if t1<99 else 999},asetpts=PTS-STARTPTS,silenceremove=stop_periods=-1:stop_duration=0.28:stop_threshold=-40dB:stop_silence=0.22,atempo={tempo},silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{G}/{src}.wav','-af',af,'-ar',str(SR),'-ac','1','t.wav'],check=True)
    y,_=sf.read('t.wav'); return y.astype(np.float32)
out=[np.zeros(int(0.1*SR),np.float32)]; t=0.1; lines=[]; segs=[]
for who,src,a,b,tp,gap,lift in L:
    g=np.zeros(int(gap*SR),np.float32); out.append(g); t+=gap
    y=seg(src,a,b,tp); y=y/(np.abs(y).max()+1e-9)*0.8*lift
    lines.append([round(t,3),round(t+len(y)/SR,3)]); segs.append((who,t,y)); out.append(y); t+=len(y)/SR
out.append(np.zeros(int(0.8*SR),np.float32))
v=np.concatenate(out); v=v/np.abs(v).max()*0.9
sf.write('/home/claude/train/voice.wav',v,SR); json.dump(lines,open('/home/claude/train/lines.json','w'))
open('/home/claude/train/script.tsv','w').write(''.join(f'{w}\t1.0\t{x}\n' for (w,*_),x in zip(L,TXT)))
NF=int(np.ceil(len(v)/SR*30)); env={}
for w,t0,y in segs:
    if w=='N': continue
    e=env.setdefault(w,[0.0]*NF)
    for k in range(int(len(y)/SR*30)):
        a_=y[int(k*SR/30):int((k+1)*SR/30)]; f=int(t0*30)+k
        if f<NF: e[f]=float(min(1,np.sqrt((a_**2).mean())*9))
json.dump(env,open('/home/claude/train/env.json','w'))
print('dur',round(len(v)/SR,2),[l[0] for l in lines])
