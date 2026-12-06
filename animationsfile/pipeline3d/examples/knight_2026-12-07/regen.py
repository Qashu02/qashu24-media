import sys, os, re, numpy as np
sys.path.insert(0,'/home/claude/work/voice')
import narrate, sherpa_onnx
exec(open('gen2.py').read().split("mode=sys.argv[1]")[0])
lines=[l.rstrip('\n').split('\t') for l in open('script.tsv') if l.strip()]
def score(a,b):
    A=re.findall(r"[a-z']+",a.lower()); Bw=re.findall(r"[a-z']+",b.lower().replace('1889','eighteen eighty nine').replace(' 1 ',' one ').replace(' 2',' two').replace(' 3',' three'))
    return len(set(A)&set(Bw))/len(set(A))
mode=sys.argv[1]; ids=[int(x) for x in sys.argv[2:]]
if mode=='clone':
    tts=narrate.make_tts(M); p,psr=narrate.read_wav('/home/claude/work/voice/prompt5.wav'); pt=open('/home/claude/work/voice/prompt5.txt').read().strip()
for i in ids:
    who,sp,t=lines[i]; sp=float(sp); best=None
    tries=[(sp,16),(sp-0.04,20),(sp+0.02,24),(sp-0.08,16)] if mode=='clone' else [(sp,3),(sp,2),(sp-0.05,9),(sp+0.03,6)]
    for a,b in tries:
        if mode=='clone': g=tts.generate(t,pt,p.tolist(),psr,speed=a,num_steps=b); tag='c'
        else:
            sid=b if who=='W' else {'N':16,'S':17}[who]; g=kok.generate(t,sid=sid,speed=a); tag='k'
        y=np.asarray(g.samples,np.float32); y=y/(np.sqrt((y**2).mean())+1e-9)*0.08
        r=asr(y,g.sample_rate); s=score(t,r)
        print(i,a,b,round(s,2),'|',r,flush=True)
        if best is None or s>best[0]+1e-6: best=(s,y,g.sample_rate)
        if s>=0.999: break
    narrate.write_wav(f'{W}/{i:02d}{tag}.wav',best[1],best[2]); print('KEEP',i,round(best[0],2),flush=True)
