import numpy as np,soundfile as sf,subprocess,json
SR=24000
# who,src,a,b,tempo,gap,caption,gain
T=1.3
L=[
('N','n',0,.95,T,0.02,'THIS PIG...',1.05),
('N','n',1.05,2.15,T,0.04,'IS ON TRIAL!',1.04),
('N','n',2.35,3.4,T,0.05,'FOR MURDER!',1.08),
('N','n',3.85,5.3,T,0.1,'AND SHE DID NOT COME ALONE!',1.06),
('N','n',6.0,7.75,T,1.15,"IT'S 1457!",1),
('N','n',7.76,9.1,T,0.04,'SAVIGNY, FRANCE!',1.02),
('N','n',9.15,11.95,T,0.1,'A BIG MOTHER PIG IS ACCUSED OF A TERRIBLE CRIME!',1),
('N','n',12.2,13.4,T,0.14,'DO THEY JUST GRAB HER?',1.02),
('N','n',13.45,14.25,T,0.06,'NO!',1.08),
('N','n',14.45,15.65,T,0.06,'THEY ARREST HER!',1.08),
('N','n',16.0,17.2,T,0.72,'A REAL JUDGE!',1.03),
('N','n',17.22,18.42,T,0.06,'REAL LAWYERS!',1.03),
('N','n',18.44,19.7,T,0.06,'REAL WITNESSES!',1.03),
('J','j',0,1.1,1.05,0.42,'SILENCE!',1.1),
('J','j',1.35,3.5,1.08,0.1,'BRING IN... THE PIG!',1.08),
('N','n',20.2,21.35,T,0.5,'THEN IT GETS CRAZIER!',1.02),
('N','n',21.4,23.25,T,0.08,"THEY DON'T CHARGE ONE PIG...",1),
('N','n',23.28,24.7,T,0.06,'THEY CHARGE SEVEN!',1.06),
('N','n',24.8,26.3,T,0.2,'HER SIX LITTLE PIGLETS!',1.04),
('N','n',26.32,28.0,T,0.06,'AS HER ACCOMPLICES!',1.06),
('J','j',3.8,5.1,1.06,0.3,'HOW DO YOU PLEAD?',1.06),
('C','c',0,1.45,1.0,1.55,'O... I... N... K...',1.0),
('N','n',28.2,28.58,T,0.75,'ONE!',1.05),
('N','n',28.68,28.98,1.15,0.16,'TWO!',1.05),
('N','n',29.08,29.46,1.15,0.16,'THREE!',1.05),
('N','n',29.5,29.76,1.1,0.16,'FOUR!',1.05),
('N','n',29.77,30.04,1.1,0.16,'FIVE!',1.05),
('N','n',30.04,31.75,T,0.16,'SIX TINY SUSPECTS!',1.05),
('N','n',32.1,33.2,T,0.2,'AND THE EVIDENCE?',1.02),
('N','n',33.4,35.7,T,0.12,'THEY WERE STANDING NEAR THE CRIME!',1.03),
('C','c',1.9,4.55,1.06,0.22,"MY LORD! THEY'RE BABIES!",1.08),
('N','n',36.05,37.35,T,0.2,'SO THE JUDGE THINKS...',1),
('N','n',37.6,38.45,T,0.55,'AND THINKS...',1),
('N','n',38.65,39.55,T,0.6,'MAMA PIG?',1.03),
('N','n',39.85,40.65,T,0.2,'GUILTY!',1.08),
('N','n',41.0,42.0,T,0.6,'AND THE PIGLETS?',1.03),
('J','j',5.4,6.5,1.02,0.62,'NOT GUILTY!',1.12),
('N','n',42.4,43.85,T,0.72,'BECAUSE NOBODY CAN PROVE IT!',1.02),
('N','n',43.86,44.8,T,0.05,"AND THEY'RE TOO YOUNG!",1.04),
('N','n',45.4,46.7,T,0.3,"AND SHE WASN'T THE ONLY ONE!",1.02),
('N','n',47.05,48.45,T,0.1,'IN ANOTHER FRENCH TOWN...',1),
('N','n',48.47,50.7,T,0.05,'THEY PUT A GUILTY PIG IN A JACKET...',1.02),
('N','n',50.8,52.0,T,0.32,'AND PANTS!',1.1),
('J','j',6.85,8.19,1.04,1.25,'STOP THAT PIG!',1.12),
('C','c',5.6,7.45,1.05,0.75,'S... T... O... P...',1.0)]
PD={'n':.97,'j':.9,'c':1.0}
def trim(y,th=.012):
    h=240;e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]);i=np.where(e>th)[0]
    return y[max(0,i[0]-3)*h:(i[-1]+6)*h]
def squeeze(y,mx=.11,th=.01):
    h=240;n=len(y)//h;e=[np.sqrt((y[i*h:(i+1)*h]**2).mean())<th for i in range(n)];o=[];run=0
    for i in range(n):
        run=run+1 if e[i] else 0
        if run*.01<=mx:o.append(y[i*h:(i+1)*h])
    return np.concatenate(o)
out=[np.zeros(int(.04*SR),'f4')];t=.04;P=[];S=[]
for k,(w,s,a,b,tp,gap,cap,g) in enumerate(L):
    x,_=sf.read(s+'.wav');x=x[int(a*SR):int(b*SR)]
    sf.write('_i.wav',x,SR)
    r=PD[s];subprocess.run(['ffmpeg','-y','-loglevel','error','-i','_i.wav','-af',f'asetrate={int(SR*r)},aresample={SR},atempo={tp/r}','_o.wav'],check=True)
    y,_=sf.read('_o.wav');y=squeeze(trim(y.astype('f4')))
    y=y/np.percentile(abs(y),99.5)*.6*g;y=np.tanh(y*1.1)/1.1
    n=int(.006*SR);y[:n]*=np.linspace(0,1,n);y[-n*3:]*=np.linspace(1,0,n*3)
    out.append(np.zeros(int(gap*SR),'f4'));t+=gap;P.append([w,cap,round(t,3),round(t+len(y)/SR,3)]);S.append((w,t,y));out.append(y.astype('f4'));t+=len(y)/SR
TAIL=1.0;out.append(np.zeros(int(TAIL*SR),'f4'));v=np.concatenate(out);sf.write('voice.wav',v/abs(v).max()*.9,SR)
NF=int(len(v)/SR*30);env={}
for w,t0,y in S:
    if w=='N':continue
    e=env.setdefault(w,[0]*NF)
    for k in range(int(len(y)/SR*30)):
        q=float(np.sqrt((y[int(k*SR/30):int((k+1)*SR/30)]**2).mean())*4.2);f=int(t0*30)+k
        if f<NF:e[f]=round(0 if q<.15 else min(1,q),2)
caps=[]
for k,(w,s,a,b) in enumerate(P):
    ws=s.split();n=[len(x.strip('.,!?:'))+1.8+(2.2 if x[-1] in '.,?!:' else 0) for x in ws];n[-1]-=2.2
    if '1457!' in ws:n[ws.index('1457!')]=12
    tt=a
    for i,(x,m) in enumerate(zip(ws,n)):
        e=tt+(b-a)*m/sum(n);e2=e if i<len(ws)-1 else min(b+.2,P[k+1][2] if k+1<len(P) else b+.5);caps.append([round(tt*30),round(e2*30),x.rstrip(':')]);tt=e
mg=[]
ends={x for w,l,a,b in P for x in[l.split()[-1]]}
brk=False
for c in caps:
    if mg and not brk and mg[-1][1]-mg[-1][0]<9 and len(mg[-1][2]+c[2])<15 and c[0]-mg[-1][1]<2 and mg[-1][2][-1] not in '.!?,':mg[-1][1]=c[1];mg[-1][2]+=' '+c[2]
    else:mg.append(c)
caps=mg
for i in range(len(caps)-1):
    if 0<caps[i+1][0]-caps[i][1]<9:caps[i][1]=caps[i+1][0]
json.dump(P,open('P.json','w'));open('../data.js','w').write('window.CAP='+json.dumps(caps)+';window.ENV='+json.dumps(env)+f';window.NF={NF}')
print('dur',len(v)/SR,'NF',NF)
for w,s,a,b in P:print(w,round(a*30),round(b*30),s)
