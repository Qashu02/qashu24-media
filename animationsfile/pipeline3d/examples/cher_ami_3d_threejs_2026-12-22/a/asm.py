import numpy as np,soundfile as sf,subprocess,json
SR=24000
# who,src,a,b,tempo,gap,caption,gain
T=1.08
L=[
('N','n2',0,2.06,T,.04,"THIS PIGEON GOT SHOT OUT OF THE SKY!",1.04),('N','n2',2.24,3.3,T,.12,"IT LOST A LEG!",1.03),('N','n2',3.45,6.86,T,.14,"AND IT STILL SAVED 194 SOLDIERS!",1.06),('N','n2',7.3,8.74,T,.2,"OR SO THE LEGEND GOES!",1),
('N','n2',9.24,12.26,T,.2,"MAJOR WHITTLESEY AND HIS MEN ARE TRAPPED IN A FOREST IN FRANCE!",1),
('N','n2',12.36,13.8,T,.14,"GERMANS ALL AROUND THEM!",1.02),('N','n2',14.08,14.58,T,.2,"AND THEN...",1),('N','n2',14.86,16.24,T,.3,"SHELLS START FALLING!",1.04),
('S','s',0,2.26,1.06,.12,"SIR! THOSE ARE OUR SHELLS!",1.04),
('N','n2',16.56,16.84,1.0,.14,"YEP!",1),('N','n2',17.1,19.48,T,.14,"THEIR OWN ARMY IS BOMBING THEM!",1.05),
('W','w',4.0,5.8,1.06,.14,"FOR HEAVEN'S SAKE, STOP IT!",1.05),
('N','n2',19.52,20.66,T,.16,"SO HE WRITES A NOTE...",1),('N','n2',20.88,21.88,T,.14,"AND GRABS A PIGEON!",1.03),
('N','n2',22.24,22.85,1.0,.2,"BOOM!",1.12),('N','n2',22.85,24.76,T,.12,"IT FLIES AWAY... WITHOUT THE NOTE!",1.05),
('W','h',0,1.38,1.04,.12,"HEY! YOU FORGOT THE NOTE!",1.05),
('N','n2',25.24,26.28,T,.24,"ONE BIRD LEFT...",1),('N','n2',26.54,27.32,1.04,.16,"CHER AMI!",1.06),
('N','n2',27.75,28.92,T,.2,"BANG! SHE'S HIT!",1.1),('N','n2',29.22,30.58,T,.2,"AND SHE KEEPS FLYING!",1.04),
('N','n2',30.82,32.22,T,.16,"25 MILES!",1.04),('N','n2',32.5,33.18,T,.2,"AND THE SHELLING...",1),('N','n2',33.46,34.2,1.0,.26,"STOPS!",1.1),
('N','n2',34.6,37.1,T,.26,"THE SOLDIERS EVEN CARVE HER A TINY WOODEN LEG!",1),
('N','n2',37.5,38.42,T,.4,"BUT HERE'S THE TWIST...",1.02),('N','n2',38.65,41.26,T,.2,"A HUNDRED YEARS LATER, SCIENTISTS TEST HER DNA...",1),
('N','n2',41.52,42.38,T,.24,"AND CHER AMI...",1),('N','n2',42.8,43.8,1.02,.45,"WAS A BOY!",1.1),
('N','n2',43.8,45.65,T,.26,"FOLLOW FOR MORE CRAZY TRUE HISTORY!",.94),('N','n2',45.65,46.6,T,.12,"BECAUSE THIS PIGEON...",1)]
PD={'n2':.975,'h':.92,'s':.88,'w':.9}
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
    if '194' in ws:n[ws.index('194')]=12
    if '25' in ws:n[0]=7
    tt=a
    for i,(x,m) in enumerate(zip(ws,n)):
        e=tt+(b-a)*m/sum(n);e2=e if i<len(ws)-1 else min(b+.2,P[k+1][2] if k+1<len(P) else b+.5);caps.append([round(tt*30),round(e2*30),x.rstrip(':')]);tt=e
json.dump(P,open('P.json','w'));open('../data.js','w').write('window.CAP='+json.dumps(caps)+';window.ENV='+json.dumps(env)+f';window.NF={NF}')
print('dur',len(v)/SR,'NF',NF)
for w,s,a,b in P:print(w,round(a*30),round(b*30),s)
