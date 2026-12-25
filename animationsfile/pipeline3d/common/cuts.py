"""cuts.py wN frames|caps|mix|seq   -- shortens a video by whole shots. wN/cuts.json = {"shots":[start indexes in SH (0-based) to drop]}
frames: prints the frame ranges to render; caps: cleans captions in data.js; mix: a/mix.wav -> a/mixc.wav; seq: seq/%04d.jpg links for ffmpeg"""
import sys,re,json,os
W=f'/home/claude/work/{sys.argv[1]}';C=sys.argv[2]
D=json.load(open(W+'/cuts.json'))['shots'];src=open(W+'/data.js').read();NF=int(re.search(r'NF=(\d+)',src).group(1))
c=[int(x) for x in re.findall(r'^\[(\d+),\(f',open(W+'/shots3.js').read(),re.M)]+[NF]
R=[]
for i,(a,b) in enumerate(zip(c,c[1:])):
    if i in D:continue
    if R and R[-1][1]==a:R[-1][1]=b
    else:R.append([a,b])
if C=='frames':print(' '.join(f'{a}-{b}' for a,b in R))
if C=='info':print(R,'frames',sum(b-a for a,b in R),'sec',round(sum(b-a for a,b in R)/30,1))
if C=='caps':
    m=re.search(r'window\.CAP=(\[\[.*?\]\]);',src);o=[]
    for a,b,t,*y in json.loads(m.group(1)):
        k=[r for r in R if r[0]<=a<r[1]]
        if k:o.append([a,min(b,k[0][1]),t,*y])
    J=json.load(open(W+'/cuts.json'));mk=json.load(open(W+'/mk.json')) if os.path.exists(W+'/mk.json') else None
    if mk and 'qy' in J:o=[(x[:3]+[J['qy']] if x[0]>=mk['s'][-1]-2 else x) for x in o]
    open(W+'/data.js','w').write(src.replace(m.group(1),json.dumps(o)))
if C=='mix':
    import numpy as np,soundfile as sf
    x,sr=sf.read(W+'/a/mix.wav');h=int(.02*sr);o=None
    for a,b in R:
        i,j=int(a/30*sr),int(b/30*sr);p=x[max(0,i-h):min(len(x),j+h)].copy();lo,hi=i-max(0,i-h),min(len(x),j+h)-j
        if lo:p[:2*h]*=np.sin(np.linspace(0,np.pi/2,2*h))[:,None]
        if hi>=h:p[-2*h:]*=np.cos(np.linspace(0,np.pi/2,2*h))[:,None]
        if o is None:o=p
        else:o[-2*h:]+=p[:2*h];o=np.concatenate([o,p[2*h:]])
    sf.write(W+'/a/mixc.wav',o,sr);print(len(o)/sr)
if C=='seq':
    os.system(f'rm -rf {W}/seq; mkdir {W}/seq');n=0
    for a,b in R:
        for f in range(a,b):os.symlink(f'{W}/out/{f:04d}.jpg',f'{W}/seq/{n:04d}.jpg');n+=1
    print(n)
