import numpy as np,soundfile as sf,subprocess,json
SR=24000
# who,src,a,b,tempo,gap,caption,gain
T=1.14
L=[
('N','n',.86,1.66,T,.02,"THIS TRAIN...",1),('N','n',1.7,3.45,T,.05,"HAS JET ENGINES!",1.06),('N','n',3.55,4.45,T,.16,"ON THE ROOF!",1.04),
('N','n',4.6,5.1,1.0,.14,"YEP!",1),('N','n',5.2,6.6,T,.05,"FROM A REAL BOMBER!",1.05),
('N','n',7.1,10.3,T,.26,"IN 1966, TRAINS ARE LOSING TO PLANES!",1),('N','n',10.42,12.04,T,.14,"SO THE RAILROAD BOSS SAYS...",1),
('P','p',0,9,1.0,.18,"FINE! THEN PUT A PLANE... ON THE TRAIN!",1.06),
('N','n',12.9,15.6,T,.24,"HE GIVES HIS ENGINEER, DON, JUST 30 DAYS!",1),
('N','n',15.8,19.35,T,.18,"DON BUYS TWO USED JET ENGINES, FOR $5,000!",1),('N','n',19.58,20.9,T,.16,"HE WANTS THEM ON THE BACK!",1),
('N','n',21.2,23.6,T,.16,"BUT HIS WIFE RUTH, AN ARTIST, SAYS...",1),
('R','r',0,9,1.08,.16,"DON, HONEY... PUT THEM ON THE FRONT. IT LOOKS BETTER!",1.05),
('N','n',24.6,26.4,T,.24,"SO THEY TEST IT IN A WIND TUNNEL...",1),('N','n',26.7,28.05,1.08,.26,"AND RUTH IS RIGHT!",1.06),
('N','n',29.12,29.95,T,.32,"RACE DAY!",1.05),('N','n',30.08,31.6,T,.12,"DON HITS THE POWER!",1.04),
('N','n',31.8,32.6,1.08,.42,"100!",1.03),('N','n',32.8,33.7,1.08,.22,"150!",1.05),('N','n',34.02,36.75,1.12,.22,"183 MILES AN HOUR!",1.08),
('N','n',37.0,39.0,T,.14,"THE FASTEST TRAIN IN AMERICA!",1.03),('N','n',39.45,42.1,T,.22,"AND DON WAS ALREADY SLOWING DOWN! HAHA!",1.05),
('N','n',42.48,44.0,T,.24,"SO WHAT HAPPENS TO THE JET TRAIN?",1),('N','n',44.32,45.4,T,.2,"THE JETS COME OFF...",1),('N','n',45.82,48.0,T,.12,"AND IT GOES BACK TO BEING A NORMAL COMMUTER TRAIN!",1),
('N','n',48.65,49.85,T,.24,"AND THE JET ENGINES?",1),('N','n',50.18,52.8,1.1,.34,"THEY BECOME A GIANT SNOW BLOWER!",1.07),
('N','n',53.48,55.1,T,.2,"AND IT BLOWS AWAY THE SNOW...",1),('N','n',55.5,58.06,1.1,.26,"AND THE ROCKS UNDER THE TRACK! HAHA!",1.08)]
PD={'n':.94,'p':.94,'r':1.0}
def trim(y,th=.012):
    h=240;e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]);i=np.where(e>th)[0]
    return y[max(0,i[0]-3)*h:(i[-1]+4)*h]
def squeeze(y,mx=.12,th=.01):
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
TAIL=.9;out.append(np.zeros(int(TAIL*SR),'f4'));v=np.concatenate(out);sf.write('voice.wav',v/abs(v).max()*.9,SR)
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
    if '1966,' in ws:n[1]=12
    if '30' in ws:n[-2]=6
    if '$5,000.' in ws:n[-1]=13
    if '183' in ws:n[0]=13
    tt=a
    for i,(x,m) in enumerate(zip(ws,n)):
        e=tt+(b-a)*m/sum(n);e2=e if i<len(ws)-1 else min(b+.2,P[k+1][2] if k+1<len(P) else b+.5);caps.append([round(tt*30),round(e2*30),x.rstrip(':')]);tt=e
json.dump(P,open('P.json','w'));open('../data.js','w').write('window.CAP='+json.dumps(caps)+';window.ENV='+json.dumps(env)+f';window.NF={NF}')
print('dur',len(v)/SR,'NF',NF)
for w,s,a,b in P:print(w,round(a*30),round(b*30),s)
