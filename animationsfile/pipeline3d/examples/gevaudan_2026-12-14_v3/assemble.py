import numpy as np, soundfile as sf, subprocess, json
SR=24000; W='/home/claude/beast3/vo'
who=[l.split('\t')[0] for l in open('/home/claude/beast3/script.tsv') if l.strip()]
tempo={0:1.13,1:1.18,2:1.2,3:1.22,4:1.18,5:1.1,6:1.2,7:1.05,8:1.1,9:1.18,10:1.22,11:1.15,12:1.22,13:1.22,14:1.12,15:1.05,16:1.07,17:1.12,18:1.22,19:1.0,20:1.09}
gap={1:0.08,2:0.4,3:0.08,4:0.12,5:0.25,6:0.25,7:0.15,8:0.25,9:0.3,10:0.25,11:0.35,12:0.25,13:0.12,14:0.25,15:0.2,16:0.5,17:0.3,18:0.35,19:0.3,20:0.5}
lift={1:1.25,9:1.2,11:1.2,15:1.25,19:1.2,20:1.3}
def load(i,t):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{W}/{i:02d}k.wav','-af',f'atempo={t},silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar',str(SR),'-ac','1',f'{W}/l.wav'],check=True)
    y,_=sf.read(f'{W}/l.wav'); return y.astype(np.float32)
out=[np.zeros(int(0.15*SR),np.float32)]; t=0.15; lines=[]; segs=[]
for i in range(len(who)):
    if i: g=np.zeros(int(gap[i]*SR),np.float32); out.append(g); t+=len(g)/SR
    y=load(i,tempo[i])*lift.get(i,1.0); y=y/(np.abs(y).max()+1e-9)*0.8*lift.get(i,1.0)
    lines.append([round(t,3),round(t+len(y)/SR,3)]); segs.append((who[i],t,y)); out.append(y); t+=len(y)/SR
out.append(np.zeros(int(0.8*SR),np.float32))
v=np.concatenate(out); v=v/np.abs(v).max()*0.9
sf.write('/home/claude/beast3/voice.wav',v,SR); json.dump(lines,open('/home/claude/beast3/lines.json','w'))
# per-speaker mouth envelope per video frame (30 fps) for lip-sync
NF=int(np.ceil(len(v)/SR*30)); env={}
for w,t0,y in segs:
    if w=='N': continue
    e=env.setdefault(w,[0.0]*NF)
    for k in range(int(len(y)/SR*30)):
        a=y[int(k*SR/30):int((k+1)*SR/30)]; f=int(t0*30)+k
        if f<NF: e[f]=float(min(1,np.sqrt((a**2).mean())*9))
json.dump(env,open('/home/claude/beast3/env.json','w'))
print('dur',len(v)/SR,'frames',NF, {k:sum(1 for x in e if x>0.12) for k,e in env.items()})
