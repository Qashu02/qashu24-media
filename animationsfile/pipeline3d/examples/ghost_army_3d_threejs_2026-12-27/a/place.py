import numpy as np,soundfile as sf,subprocess,re,json
SR=24000;v,sr=sf.read('voice_pre.wav');assert sr==SR;NF=1813;v=np.pad(v[:int(1773/30*SR)],(0,max(0,int(NF/30*SR)-int(1773/30*SR))))
src=open('asm.py').read()
ns={'np':np};exec('SR=24000\n'+src[src.index('def trim'):src.index('out=[np.zeros')],ns)
n0=v[int(2/30*SR):int(55/30*SR)];ref=np.sqrt((n0[abs(n0)>.02]**2).mean())
s=open('../data.pre.js').read();cap=json.loads(re.search(r'window\.CAP=(\[\[.*?\]\]);',s).group(1));env=json.loads(re.search(r'window\.ENV=(\{.*?\});',s).group(1))
cap=[c for c in cap if not(1149<=c[0]<1308 or 1612<=c[0]<1722 or c[0]>=1777)]
def one(w,f,a,b,pd,tp,f0,env_=None,g=1.0):
    x,_=sf.read(f);x=x[int(a*SR):int(b*SR)];sf.write('_i.wav',x,SR)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','_i.wav','-af',f'asetrate={int(SR*pd)},aresample={SR},atempo={tp/pd}','_o.wav'],check=True)
    y,_=sf.read('_o.wav');y=ns['trim'](y.astype('f4'));y=y*(ref/np.sqrt((y[abs(y)>.02]**2).mean()))*g;y=np.tanh(y*1.15)/1.15;m=int(.006*SR);y[:m]*=np.linspace(0,1,m);y[-3*m:]*=np.linspace(1,0,3*m)
    i=int(f0/30*SR);v[i:i+len(y)]+=y;e=f0+len(y)/SR*30
    if env_ is not None:
        for k in range(int(len(y)/SR*30)):
            q=float(np.sqrt((y[int(k*SR/30):int((k+1)*SR/30)]**2).mean())*4.2);env[env_][int(f0)+k]=round(0 if q<.15 else min(1,q),2)
    return e
for a,b in((1140,1262),(1605,1722)):v[int(a/30*SR):int(b/30*SR)]=0
for k in('C','K'):env[k]=[0]*NF
C=lambda a,b,t:cap.append([round(a),round(b),t])
t=1150;L=[]
for a,b,w in((0,.60,['NOBODY','MOVE!']),(.88,1.75,['NOBODY','BREATHE!']),(1.86,2.56,['AND NOBODY...']),(2.92,3.40,['TOUCH']),(3.70,4.34,['ANYTHING!'])):
    e=one('C','c.wav',a,b,.9,1.0,t,'C',1.1);L.append((t,e,w));t=e+3
print('colonel ends',e,L)
for i,(a,e,w) in enumerate(L):
    z=L[i+1][0] if i+1<len(L) else e+6
    if len(w)==2:C(a,z,' '.join(w))
    else:C(a,z,w[0])
e=one('K','k.wav',0,.88,1.14,1.12,1612,'K');C(1612,e+2,'GRANDPA!');s2=e+3;e=one('K','k.wav',1.62,3.36,1.14,1.22,s2,'K');d=(e-s2)/7
print('kid ends',e);C(s2,s2+2.2*d,'WHAT DID');C(s2+2.2*d,s2+3.6*d,'YOU DO');C(s2+3.6*d,s2+5.4*d,'IN THE');C(s2+5.4*d,1681,'WAR?')
e=one('C','c.wav',8.0,9.1,.9,1.0,1682,'C',1.1);print('tanks ends',e);C(1682,1682+(e-1682)*.52,'I BLEW');C(1682+(e-1682)*.52,1722,'UP TANKS!')
e=one('N','q.wav',0,.91,.98,1.12,1777);print('q ends',e);C(1777,1777+(e-1777)*.42,'WOULD YOU');C(1777+(e-1777)*.42,1813,'BELIEVE IT?')
cap.sort();sf.write('voice.wav',v/max(1,abs(v).max()/.9),SR)
s=re.sub(r'window\.CAP=\[\[.*?\]\];',lambda m:'window.CAP='+json.dumps(cap)+';',s);s=re.sub(r'window\.ENV=\{.*?\};',lambda m:'window.ENV='+json.dumps(env)+';',s);open('../data.js','w').write(s)
print([c for c in cap if c[0]>=1149])
