import numpy as np,soundfile as sf,subprocess,json
SR=24000
# who,src,a,b,tempo,gap,caption,gain
L=[
('N','orus',.06,3.72,1.22,.06,"IN 1917, THE ROYAL NAVY SENT SEA LIONS...",1),
('N','orus',3.8,5.48,1.22,.05,"TO HUNT GERMAN U-BOATS!",1),
('N','orus',5.57,5.92,1.1,.16,"YEP!",1),('N','orus',6.05,6.85,1.15,.06,"SEA LIONS!",1.1),
('A','adm',0,2.06,1.12,.12,"YOU HIRED... A CIRCUS?!",1.1),
('N','orus',7.15,8.32,1.2,.12,"OH, THEY WERE DESPERATE!",1),
('N','orus',8.64,13.62,1.25,.12,"THE OLD PLAN? ROW UP TO A PERISCOPE... AND SMASH IT WITH A HAMMER! SERIOUSLY!",1),
('N','orus',13.7,15.38,1.22,.22,"SO IN COMES CAPTAIN WOODWARD!",1),
('N','orus',15.53,16.4,1.2,.06,"A CIRCUS TRAINER...",1),
('N','orus',16.52,17.36,1.2,.05,"WITH HIS STAR,",1),('N','orus',17.5,18.08,1.08,.06,"QUEENIE!",1.1),
('W','wood',0,2.32,1.15,.12,"SHE CAN HEAR ANYTHING, SIR!",1.05),
('N','orus',18.55,19.15,1.15,.15,"THE PLAN?",1),
('N','orus',19.45,20.52,1.2,.07,"HEAR THE SUBMARINE...",1),('N','orus',20.6,21.75,1.2,.07,"CHASE THE SUBMARINE...",1),('N','orus',21.93,23.05,1.15,.08,"GET A HERRING! HAHA!",1.05),
('N','orus',23.1,25.85,1.25,.1,"THEY EVEN TRAINED IN A PUBLIC SWIMMING POOL!",1),
('N','orus',26.38,27.48,1.2,.22,"THEN COMES THE BIG DAY!",1),
('N','orus',27.78,28.52,1.18,.06,"REAL SEA!",1),('N','orus',28.58,29.53,1.18,.06,"REAL SUBMARINE!",1),
('N','orus',29.82,30.34,1.1,.1,"READY...",1),('N','orus',30.65,31.23,1.1,.1,"SET...",1),('N','orus',31.8,32.14,1.0,.22,"GO!",1.15),
('N','orus',32.77,34.15,1.22,.12,"AND THE SEA LIONS ZOOM OFF...",1),
('N','orus',34.24,35.68,1.12,.22,"STRAIGHT PAST THE SUBMARINE!",1.08),
('O','oi',0,1.68,1.0,.1,"OI! I'M OVER HERE!",1.1),
('N','orus',36.28,37.7,1.15,.14,"THEY'D FOUND FISH! HAHA!",1.1),
('N','orus',37.75,38.6,1.15,.07,"AND THEY WERE GONE...",1),('N','orus',38.9,39.85,1.08,.18,"FOR HOURS!",1.08),
('N','orus',40.38,41.15,1.15,.2,"U-BOATS CAUGHT?",1),('N','orus',41.5,42.25,1.05,.22,"ZERO!",1.1),
('A','adm',5.02,7,1.12,.12,"YOU'RE ALL SACKED! OUT!",1.12),
('N','orus',42.84,43.82,1.15,.2,"BUT HERE'S THE BEST PART!",1),
('N','orus',44.14,46.46,1.25,.1,"WOODWARD PUTS THEM BACK ON STAGE... AS:",1),
('W','wood',3.62,9.55,1.15,.2,"THE ACTUAL U-BOAT SEA LIONS!",1.1),
('N','orus',47.1,48.72,1.2,.2,"WORST SUB HUNTERS EVER...",1),('N','orus',49.22,50.98,1.1,.14,"BEST POSTER EVER! HAHA!",1.1)]
PD={'orus':.93,'oi':.76,'adm':.93,'wood':.95}
def trim(y,th=.012):
    h=240;e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]);i=np.where(e>th)[0]
    return y[max(0,i[0]-3)*h:(i[-1]+6)*h]
def squeeze(y,mx=.16,th=.01):
    h=240;n=len(y)//h;e=[np.sqrt((y[i*h:(i+1)*h]**2).mean())<th for i in range(n)];o=[];run=0
    for i in range(n):
        run=run+1 if e[i] else 0
        if run*.01<=mx:o.append(y[i*h:(i+1)*h])
    return np.concatenate(o)
out=[np.zeros(int(.04*SR),'f4')];t=.04;P=[];S=[]
for k,(w,s,a,b,tp,gap,cap,g) in enumerate(L):
    x,_=sf.read(s+'.wav');x=x[int(a*SR):int(b*SR)]
    sf.write('i.wav',x,SR)
    r=PD[s];subprocess.run(['ffmpeg','-y','-loglevel','error','-i','i.wav','-af',f'asetrate={int(SR*r)},aresample={SR},atempo={tp*(1.11 if w=='N' else 1.09)/r}','o.wav'],check=True)
    y,_=sf.read('o.wav');y=squeeze(trim(y.astype('f4')))
    y=y/np.percentile(abs(y),99.5)*.6*g;y=np.tanh(y*1.1)/1.1
    n=int(.006*SR);y[:n]*=np.linspace(0,1,n);y[-n*3:]*=np.linspace(1,0,n*3)
    out.append(np.zeros(int(gap*SR),'f4'));t+=gap;P.append([w,cap,round(t,3),round(t+len(y)/SR,3)]);S.append((w,t,y));out.append(y.astype('f4'));t+=len(y)/SR
TAIL=.75;out.append(np.zeros(int(TAIL*SR),'f4'));v=np.concatenate(out);sf.write('voice.wav',v/abs(v).max()*.9,SR)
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
    if '1917,' in ws:n[1]=12
    tt=a
    for i,(x,m) in enumerate(zip(ws,n)):
        e=tt+(b-a)*m/sum(n);e2=e if i<len(ws)-1 else min(b+.2,P[k+1][2] if k+1<len(P) else b+.5);caps.append([round(tt*30),round(e2*30),x.rstrip(':')]);tt=e
json.dump(P,open('P.json','w'));open('../v/data.js','w').write('window.CAP='+json.dumps(caps)+';window.ENV='+json.dumps(env)+f';window.NF={NF}')
print('dur',len(v)/SR,'NF',NF)
for w,s,a,b in P:print(w,round(a*30),round(b*30),s)
