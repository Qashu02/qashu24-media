import numpy as np,soundfile as sf,subprocess,json
SR=24000
# who,src,a,b,tempo,gap,caption,gain
T=1.08
L=[
('N','n',0,1.08,T,.05,"IN 1943,",1),('N','n',1.2,3.0,T,.16,"THE US ARMY BUILT A BOMB...",1),('N','n',3.3,5.02,T,.26,"FULL OF LIVE BATS!",1.06),
('N','n',5.18,5.5,1.0,.16,"YEP!",1),('N','n',5.66,7.2,T,.14,"AND THE IDEA CAME FROM...",1),('N','n',7.34,8.22,1.04,.28,"A DENTIST!",1.06),
('D','d',0,2.63,1.06,.14,"EVERY BAT CARRIES A TINY FIRE BOMB!",1.05),
('N','n',8.4,9.5,T,.2,"HE WRITES TO THE WHITE HOUSE.",1),('N','n',9.5,10.85,T,.12,"AND PRESIDENT ROOSEVELT SAYS...",1),('N','n',10.93,11.8,1.0,.26,"YES!",1.08),
('N','n',11.92,14.15,T,.2,"SO THE ARMY CATCHES THOUSANDS OF BATS,",1),('N','n',14.22,15.9,T,.1,"AND COOLS THEM DOWN, TO MAKE THEM SLEEP.",1),
('N','n',16.3,17.0,T,.26,"FIRST TEST!",1.04),('N','n',17.12,18.42,T,.12,"THE PLANE DROPS THE BOMB.",1),('N','n',18.5,19.28,T,.12,"IT OPENS!",1.04),('N','n',19.35,20.25,T,.16,"AND THE BATS ARE...",1),('N','n',20.55,22.0,1.04,.38,"STILL ASLEEP! HAHA!",1.06),
('N','n',22.35,23.05,T,.28,"THEN ONE DAY,",1),('N','n',23.15,24.6,T,.1,"SOMEBODY LEAVES A DOOR OPEN...",1),
('S','s',0,9,1.06,.2,"UH... SIR? THE BATS ARE GONE!",1.05),
('N','n',24.82,27.5,1.04,.55,"AND THESE ONES ARE CARRYING REAL FIRE BOMBS!",1.04),
('N','n',27.68,29.15,T,.5,"THEY HIDE IN THE ARMY'S OWN HANGAR.",1),('N','n',29.28,29.86,1.0,.18,"AND...",1),('N','n',29.9,30.58,1.0,.3,"BOOM!",1.12),
('N','n',30.6,31.5,T,.3,"THERE GOES THE HANGAR!",1.03),('N','n',31.74,33.15,T,.14,"THERE GOES THE GENERAL'S CAR!",1.04),
('G','g',.25,1.28,1.0,.14,"MY CAR!",1.12),
('N','n',33.62,34.9,T,.3,"TWO MILLION DOLLARS LATER,",1),('N','n',34.92,35.75,T,.1,"IT'S CANCELLED!",1.03),
('N','n',35.9,38.15,T,.3,"AND THE ONLY REAL TARGET THE BAT BOMB EVER HIT?",1),('N','n',38.32,39.91,1.02,.42,"AMERICA'S OWN BASE! HAHA!",1.08)]
PD={'n':.975,'d':.95,'s':.94,'g':.8}
def trim(y,th=.012):
    h=240;e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]);i=np.where(e>th)[0]
    return y[max(0,i[0]-3)*h:(i[-1]+6)*h]
def squeeze(y,mx=.2,th=.01):
    h=240;n=len(y)//h;e=[np.sqrt((y[i*h:(i+1)*h]**2).mean())<th for i in range(n)];o=[];run=0
    for i in range(n):
        run=run+1 if e[i] else 0
        if run*.01<=mx:o.append(y[i*h:(i+1)*h])
    return np.concatenate(o)
out=[np.zeros(int(.04*SR),'f4')];t=.04;P=[];S=[]
for k,(w,s,a,b,tp,gap,cap,g) in enumerate(L):
    x,_=sf.read(s+'.wav');x=x[int(a*SR):int(b*SR)]
    sf.write('i.wav',x,SR)
    r=PD[s];subprocess.run(['ffmpeg','-y','-loglevel','error','-i','i.wav','-af',f'asetrate={int(SR*r)},aresample={SR},atempo={tp/r}','o.wav'],check=True)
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
    if '1943,' in ws:n[1]=9
    tt=a
    for i,(x,m) in enumerate(zip(ws,n)):
        e=tt+(b-a)*m/sum(n);e2=e if i<len(ws)-1 else min(b+.2,P[k+1][2] if k+1<len(P) else b+.5);caps.append([round(tt*30),round(e2*30),x.rstrip(':')]);tt=e
json.dump(P,open('P.json','w'));open('../data.js','w').write('window.CAP='+json.dumps(caps)+';window.ENV='+json.dumps(env)+f';window.NF={NF}')
print('dur',len(v)/SR,'NF',NF)
for w,s,a,b in P:print(w,round(a*30),round(b*30),s)
