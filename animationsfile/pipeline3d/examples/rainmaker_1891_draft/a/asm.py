import numpy as np,soundfile as sf,subprocess,json
SR=24000
# who,src,a,b,tempo,gap,caption,gain
T=1.17
L=[
('N','n',0,1.5,T,.02,"THE US GOVERNMENT...",1),('N','n',1.86,3.7,T,.1,"BOMBED THE SKY!",1.06),('N','n',4.2,4.62,1.0,.12,"YEP!",1),('N','n',5.1,6.5,T,.08,"WITH REAL DYNAMITE!",1.03),
('N','n',6.82,7.4,1.05,.2,"WHY?",1),('N','n',7.95,9.0,1.12,.16,"TO MAKE IT RAIN!",1.06),
('N','n',9.55,13.3,T,.26,"IN 1891, PEOPLE BELIEVED BIG BATTLES BRING RAIN.",1),
('N','n',13.5,16.2,T,.16,"SO CONGRESS PAYS MAJOR DYRENFORTH TO FIGHT...",1),('N','n',16.5,17.6,1.12,.16,"THE CLOUDS!",1.05),
('N','n',17.88,18.8,T,.16,"AND HE'S...",1),('N','n',19.08,20.3,1.14,.16,"A PATENT LAWYER!",1.05),
('D','d',0,9,1.0,.18,"GENTLEMEN! FIRE AT THE CLOUDS!",1.08),
('N','n',20.6,23.2,T,.3,"THEY STUFF DYNAMITE DOWN PRAIRIE DOG HOLES.",1),('N','n',23.5,25.1,T,.12,"THEY BLOW UP GIANT BALLOONS!",1.04),
 ('N','n',27.7,28.6,T,.18,"AND THE MORTARS...",1),('N','n',28.87,30.05,1.1,.12,"BLOW THEMSELVES UP!",1.06),
('N','n',31.55,32.3,T,.24,"BUT THEN...",1),('N','n',32.83,33.9,1.12,.3,"IT RAINS!",1.08),
('N','n',34.2,35.7,T,.2,"THE PAPERS GO CRAZY.",1),('N','n',36.0,37.1,T,.1,"THEY MADE RAIN!",1.05),
('N','n',37.6,40.2,T,.24,"THEN THE GOVERNMENT'S OWN WEATHERMAN CHECKS HIS CUP...",1),
('W','w',0,9,1.2,.2,"UH... SIR? IT'S TWO HUNDREDTHS OF AN INCH!",1.05),
('N','n',40.9,42.0,T,.24,"SO CONGRESS...",1),('N','n',42.4,43.6,1.14,.2,"GIVES HIM MORE MONEY!",1.05),
('N','n',44.3,45.3,T,.3,"SAN ANTONIO.",1),('N','n',45.65,46.5,T,.1,"FIRST BLAST...",1),('N','n',46.8,47.5,1.0,.2,"BOOM!",1.12),
('N','n',47.92,48.8,T,.4,"ONE TREE,",1),('N','n',48.95,49.5,1.04,.06,"GONE.",1),('N','n',49.94,51.2,T,.14,"EVERY WINDOW IN THE HOTEL,",1),('N','n',51.5,52.2,1.04,.06,"GONE!",1.05),
('N','n',52.47,53.3,T,.2,"AND THE RAIN?",1),('N','n',53.67,55.5,1.14,.3,"NOT ENOUGH TO BATHE A CANARY!",1.05),
('N','n',56.13,57.5,T,.26,"BUT WAY DOWN IN LAREDO...",1),('N','n',58.0,59.2,1.04,.26,"IT POURS!",1.08),
('N','n',59.34,61.85,T,.16,"AND LAREDO SENDS HIM... CONGRATULATIONS!",1.04),
('N','n',62.85,64.5,T,.16,"SO THE PAPERS GAVE HIM A NEW NAME.",1),('N','n',65.55,68.3,1.12,.3,"DRY HENCEFORTH! HAHA!",1.08)]
PD={'n':1.0,'d':.92,'w':.97}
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
TAIL=.7;out.append(np.zeros(int(TAIL*SR),'f4'));v=np.concatenate(out);sf.write('voice.wav',v/abs(v).max()*.9,SR)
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
    if '1891,' in ws:n[1]=11
    tt=a
    for i,(x,m) in enumerate(zip(ws,n)):
        e=tt+(b-a)*m/sum(n);e2=e if i<len(ws)-1 else min(b+.2,P[k+1][2] if k+1<len(P) else b+.5);caps.append([round(tt*30),round(e2*30),x.rstrip(':')]);tt=e
json.dump(P,open('P.json','w'));open('../data.js','w').write('window.CAP='+json.dumps(caps)+';window.ENV='+json.dumps(env)+f';window.NF={NF}')
print('dur',len(v)/SR,'NF',NF)
for w,s,a,b in P:print(w,round(a*30),round(b*30),s)
