import numpy as np, soundfile as sf, subprocess, json, os
W='/home/claude/work/vo'; SR=24000
lines=[l.rstrip('\n').split('\t') for l in open('script.tsv') if l.strip()]
TEMPO={'N':1.16,'L':1.06,'B':1.02,'P':1.12}
SPEC={0:1.12,1:1.18,2:1.2,3:1.24,4:1.24,6:1.22,7:1.2,8:1.1,10:1.16,11:1.24,12:1.14,13:1.12,14:1.22,16:1.04,17:1.02,18:1.06}   # per-line tempo overrides (suspense slower, action faster)
GAP_BEFORE={1:0.06,2:0.18,3:0.3,4:0.04,5:0.08,6:0.22,7:0.12,8:0.4,9:0.12,10:0.25,11:0.06,12:0.12,13:0.2,14:0.22,15:0.1,16:0.3,17:0.5,18:0.45}
LIFT={1:1.15,5:1.1,8:1.15,9:1.1,10:1.1,13:1.1,17:1.25,18:1.25}
def load(i,who):
    p=f'{W}/{i:02d}k.wav'
    t=TEMPO[who]*1.0; t=SPEC.get(i,t) if who=='N' else t
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p,'-af',f'atempo={t},silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar',str(SR),'-ac','1','/home/claude/work/vo/l.wav'],check=True)
    y,_=sf.read('/home/claude/work/vo/l.wav'); return y.astype(np.float32)
out=[np.zeros(int(0.05*SR),np.float32)]; t=0.05; L=[]
env={'L':[], 'B':[], 'P':[], 'N':[]}
segs=[]
for i,(who,_,txt) in enumerate(lines):
    g=GAP_BEFORE.get(i,0.12) if i else 0
    out.append(np.zeros(int(g*SR),np.float32)); t+=g
    y=load(i,who)*LIFT.get(i,1.0)
    if who!='N': y=y*0.95
    out.append(y); L.append([t,t+len(y)/SR,who]); segs.append((t,y,who)); t+=len(y)/SR
out.append(np.zeros(int(0.9*SR),np.float32)); t+=0.9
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
for p in ['lines_f.json','dur.json']: subprocess.run(['cp',p,'/home/claude/work/'])
print('total',round(t,2),'s',N,'frames')
for i,(a,b,w) in enumerate(LF): print(i,w,a,b,lines[i][2])
