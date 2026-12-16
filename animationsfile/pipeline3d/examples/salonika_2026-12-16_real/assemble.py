import numpy as np, soundfile as sf, subprocess, json, sys
SR=24000; W='/home/claude/today/vo'; TAG=sys.argv[1] if len(sys.argv)>1 else 'k'
who=[l.split('\t')[0] for l in open('/home/claude/today/script.tsv') if l.strip()]
tempo={0:1.22,1:1.28,2:1.2,3:1.3,4:1.25,5:1.18,6:1.25,7:1.27,8:1.3,9:1.15,10:1.22,11:1.3,12:1.3,13:1.27,14:1.0,15:1.25,16:1.08}
gap={1:0.1,2:0.35,3:0.1,4:0.12,5:0.15,6:0.1,7:0.2,8:0.1,9:0.15,10:0.15,11:0.3,12:0.08,13:0.15,14:0.05,15:0.15,16:0.45}
lift={1:1.15,5:1.2,7:1.15,10:1.15,12:1.2,14:1.25,16:1.2}
def load(i,t):
    tag='k' if who[i]!='N' else TAG
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{W}/{i:02d}{tag}.wav','-af',f'atempo={t},silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar',str(SR),'-ac','1',f'{W}/l.wav'],check=True)
    y,_=sf.read(f'{W}/l.wav'); return y.astype(np.float32)
out=[np.zeros(int(0.12*SR),np.float32)]; t=0.12; lines=[]; segs=[]
for i in range(len(who)):
    if i: g=np.zeros(int(gap[i]*SR),np.float32); out.append(g); t+=len(g)/SR
    y=load(i,tempo[i]); y=y/(np.abs(y).max()+1e-9)*0.75*lift.get(i,1.0)
    lines.append([round(t,3),round(t+len(y)/SR,3)]); segs.append((who[i],t,y)); out.append(y); t+=len(y)/SR
out.append(np.zeros(int(0.9*SR),np.float32))
v=np.concatenate(out); v=v/np.abs(v).max()*0.9
sf.write('/home/claude/today/voice.wav',v,SR); json.dump(lines,open('/home/claude/today/lines.json','w'))
NF=int(np.ceil(len(v)/SR*30)); env={}
for w,t0,y in segs:
    if w=='N': continue
    e=env.setdefault(w,[0.0]*NF)
    for k in range(int(len(y)/SR*30)):
        a=y[int(k*SR/30):int((k+1)*SR/30)]; f=int(t0*30)+k
        if f<NF: e[f]=float(min(1,np.sqrt((a**2).mean())*9))
json.dump(env,open('/home/claude/today/env.json','w'))
print('dur',round(len(v)/SR,2),'frames',NF, [round(a,2) for a,b in lines])
