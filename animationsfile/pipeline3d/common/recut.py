"""recut.py wN  "idx,idx,..."  -- set the dropped shots (0-based) of a video whose frames exist, patch trans3.js, clean captions, list frames to redo -> wN/redo.txt"""
import sys,re,json,os
w=sys.argv[1];W=f'/home/claude/work/{w}';D=sorted(int(x) for x in sys.argv[2].split(','))
json.dump({'shots':D},open(W+'/cuts.json','w'));t=open(W+'/trans3.js').read();old=re.search(r'const DROP=(\[[^\]]*\])',t);O=json.loads(old.group(1)) if old else []
if old:t=t.replace(old.group(0),'const DROP='+json.dumps(D))
else:t=t.replace("kout=i<SH.length-1?SH[i+1][2]||'l':'c'","nx=NXT(i),kout=nx<SH.length?SH[nx][2]||'l':'c'").replace('const TN=5',f'const DROP={json.dumps(D)},NXT=i=>{{let j=i+1;while(DROP.includes(j))j++;return j}};\nconst TN=5',1)
a="for(const o of VL)if(o.visible)o[k].copy(o.matrixWorld)};"
if a in t:
    c="if(!VR)mbInit();snap(i,f-.33,'mA');snap(i,f+.33,'mB');reset();preS();SH[i][1](f,clamp((f-a)/(b-a),0,1.4));"
    if c not in t:c=c.replace('preS();','')
    assert c in t,'one()'
    t=t.replace(a,"sc.traverseVisible(o=>{if(o.isMesh&&o[k]){o[k].copy(o.matrixWorld);o['t'+k]=SNTK}})};\nlet SNTK=0;\nconst fixV=()=>{sc.updateMatrixWorld();sc.traverseVisible(o=>{if(!o.isMesh||!o.mA)return;const a=o.tmA===SNTK,b=o.tmB===SNTK;if(!a&&!b){o.mA.copy(o.matrixWorld);o.mB.copy(o.matrixWorld)}else if(!a)o.mA.copy(o.mB);else if(!b)o.mB.copy(o.mA)})};").replace(c,"if(!VR)mbInit();SNTK++;"+c[len("if(!VR)mbInit();"):]+"fixV();")
open(W+'/trans3.js','w').write(t)
L=[l for l in open(W+'/shots3.js').read().split('\n') if re.match(r'\[\d+,\(f',l)];s=[int(re.match(r'\[(\d+)',l).group(1)) for l in L];kd=[(re.search(r"\},'(\w)'\],?$",l) or [0,'l'])[1] for l in L]
nx=lambda i,X:next((j for j in range(i+1,len(s)) if j not in X),None)
cap=lambda:json.loads(re.search(r'window\.CAP=(\[\[.*?\]\]);',open(W+'/data.js').read()).group(1))
A=cap();os.system(f'python3 /home/claude/work/common/cuts.py {w} caps');B=cap()
NF=int(re.search(r'NF=(\d+)',open(W+'/data.js').read()).group(1));e=s[1:]+[NF];g=lambda C,f:next((tuple(c[2:]) for c in C if c[0]<=f<c[1]),None);R=[]
for i in range(len(s)):
    if i in D:continue
    p,q=nx(i,O),nx(i,D);k=lambda j:kd[j] if j is not None else 'c'
    for f in range(s[i],e[i]):
        if (k(p)!=k(q) and f>=e[i]-6) or g(A,f)!=g(B,f) or i in O or not os.path.exists(f'{W}/out/{f:04d}.jpg'):R.append(f)
open(W+'/redo.txt','w').write(' '.join(map(str,R)));print(len(R),'to redo');os.system(f'python3 /home/claude/work/common/cuts.py {w} info')
