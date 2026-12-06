import numpy as np, soundfile as sf, subprocess, json, os
W='/home/claude/work/vo'; SR=24000
lines=[l.rstrip('\n').split('\t') for l in open('script.tsv') if l.strip()]
TEMPO={'N':1.13,'S':1.02,'W':1.04}
SPEC={2:1.08,15:1.0,22:1.08,23:1.05,4:1.18,16:1.2,17:1.2,5:1.17}   # per-line tempo overrides (suspense slower, action faster)
GAP_BEFORE={1:0.08,2:0.15,3:0.35,4:0.3,8:0.1,9:0.15,11:0.3,13:0.25,15:0.45,16:0.1,17:0.02,18:0.15,19:0.3,20:0.25,21:0.2,22:0.5,23:0.45,24:0.5}
LIFT={2:1.25,15:1.3,23:1.25,21:1.1}
def load(i,who):
    p=f'{W}/{i:02d}{"c" if who=="N" else "k"}.wav'
    t=TEMPO[who]*1.0; t=SPEC.get(i,t) if who=='N' else t
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p,'-af',f'atempo={t},silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar',str(SR),'-ac','1','/tmp/l.wav'],check=True)
    y,_=sf.read('/tmp/l.wav'); return y.astype(np.float32)
out=[np.zeros(int(0.15*SR),np.float32)]; t=0.15; L=[]
env={'S':[], 'W':[], 'N':[]}
segs=[]
for i,(who,_,txt) in enumerate(lines):
    g=GAP_BEFORE.get(i,0.12) if i else 0
    out.append(np.zeros(int(g*SR),np.float32)); t+=g
    y=load(i,who)*LIFT.get(i,1.0)
    if who!='N': y=y*0.95
    out.append(y); L.append([t,t+len(y)/SR,who]); segs.append((t,y,who)); t+=len(y)/SR
out.append(np.zeros(int(1.4*SR),np.float32)); t+=1.4
v=np.concatenate(out); sf.write('voice.wav',v,SR)
N=int(np.ceil(t*30))
for k in env: env[k]=[0.0]*N
for t0,y,who in segs:
    for fr in range(int(t0*30),int((t0+len(y)/SR)*30)+1):
        a=int((fr/30-t0)*SR); b=a+SR//30
        if 0<=a<len(y) and fr<N: env[who][fr]=float(np.sqrt((y[a:b]**2).mean()))
for k in env:
    m=max(env[k]) or 1; env[k]=[round(x/m*1.6,3) for x in env[k]]
LF=[[int(round(a*30)),int(round(b*30)),w] for a,b,w in L]
json.dump(LF,open('lines_f.json','w')); json.dump(env,open('env.json','w')); json.dump({'frames':N},open('dur.json','w'))
for p in ['lines_f.json','dur.json']: subprocess.run(['cp',p,'/home/claude/work/proj/src/'])
print('total',round(t,2),'s',N,'frames')
for i,(a,b,w) in enumerate(LF): print(i,w,a,b,lines[i][2])
