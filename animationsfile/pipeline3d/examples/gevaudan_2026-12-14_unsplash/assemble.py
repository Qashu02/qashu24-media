import numpy as np, soundfile as sf, subprocess, json
SR=24000; W='/home/claude/beast/vo'
tempo={0:1.08,1:1.12,2:1.14,3:1.16,4:1.12,5:1.16,6:1.14,7:1.04,8:1.08,9:1.16,10:1.1,11:1.18,12:1.1,13:1.16,14:1.16,15:1.12,16:1.02,17:1.16,18:1.16,19:1.04,20:1.04}
gap_before={1:0.08,2:0.45,3:0.08,4:0.12,5:0.3,6:0.1,7:0.18,8:0.35,9:0.3,10:0.4,11:0.25,12:0.3,13:0.25,14:0.12,15:0.3,16:0.55,17:0.15,18:0.35,19:0.4,20:0.55}
lift={1:1.25,8:1.3,12:1.2,15:1.2,19:1.25,20:1.3}
def load(i,t):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{W}/{i:02d}k.wav','-af',f'atempo={t},silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar',str(SR),'-ac','1',f'{W}/l.wav'],check=True)
    y,_=sf.read(f'{W}/l.wav'); return y.astype(np.float32)
out=[np.zeros(int(0.15*SR),np.float32)]; t=0.15; lines=[]
for i in range(21):
    if i: g=np.zeros(int(gap_before[i]*SR),np.float32); out.append(g); t+=len(g)/SR
    y=load(i,round(tempo[i]*1.05,3))*lift.get(i,1.0); lines.append([round(t,3),round(t+len(y)/SR,3)]); out.append(y); t+=len(y)/SR
out.append(np.zeros(int(0.8*SR),np.float32))
v=np.concatenate(out); v=v/np.abs(v).max()*0.9
sf.write('/home/claude/beast/voice.wav',v,SR); json.dump(lines,open('/home/claude/beast/lines.json','w'))
print('dur',len(v)/SR, 'frames',int(np.ceil(len(v)/SR*30)))
