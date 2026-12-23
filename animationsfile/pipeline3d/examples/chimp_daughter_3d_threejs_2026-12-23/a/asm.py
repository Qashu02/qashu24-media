import numpy as np,soundfile as sf,subprocess,json
SR=24000
# who,src,a,b,tempo,gap,caption,gain
T=1.22
L=[
('N','n',0,3.6,T,0.02,"THIS SCIENTIST RAISED A BABY CHIMP AS HIS OWN DAUGHTER...",1.04),
('N','n',3.75,6.45,T,0.08,"AND BEFORE THE YEAR WAS OVER, ONE OF HIS KIDS WAS...",1.0),
('N','n',6.5,7.25,1.0,0.18,"BARKING!",1.1),
('N','n',7.8,13.85,T,0.18,"YOU SEE, IN 1931, WINTHROP KELLOGG HAD ONE WILD QUESTION. CAN AN APE GROW UP HUMAN?",1.0),
('N','n',14.15,15.8,T,0.12,"SO HE BRINGS HOME BABY GUA!",1.04),
('N','n',16.05,17.35,T,0.06,"PUTS HER IN LITTLE SHOES,",1.0),
('N','n',17.5,21.7,T,0.06,"SITS HER RIGHT NEXT TO HIS BABY SON DONALD... AND KISSES THEM BOTH GOOD NIGHT!",1.0),
('N','n',22.05,23.65,T,0.12,"HIS WIFE? NOT HAPPY!",1.04),
('W','w',0,2.44,1.06,0.07,"A CHIMP?! IN OUR HOUSE?!",1.04),
('K','k',0,1.05,1.04,0.07,"IT'S FOR SCIENCE.",1.0),
('N','n',24.25,25.15,T,0.12,"AND IT WORKS!",1.04),
('N','n',25.35,27.1,T,0.07,"SPOON? GUA WINS!",1.04),
('N','n',27.28,28.5,T,0.06,"CUP? GUA!",1.04),
('N','n',28.72,33.35,T,0.06,"DOORS? GUA AGAIN! HAHA! THE CHIMP IS BEATING HIS OWN SON!",1.05),
('N','n',34.1,35.65,T,0.18,"THEN ONE DAY... AT THE TABLE...",1.0),
('N','n',36.1,37.3,T,0.18,"SOMEBODY BARKS.",1.0),
('N','n',37.9,39.85,T,0.24,"KELLOGG LOOKS AT GUA. NOPE!",1.0),
('N','n',40.12,42.0,T,0.07,"SHE'S JUST SITTING THERE, EATING WITH HER SPOON.",1.0),
('N','n',42.55,44.05,T,0.18,"SO... WHO BARKED?",1.0),
('N','n',44.8,45.42,1.0,0.36,"DONALD!",1.12),
('N','n',45.8,46.85,T,0.3,"AT AN ORANGE!",1.06),
('N','n',47.2,52.25,T,0.18,"YOU SEE, BABIES COPY WHOEVER THEY PLAY WITH... AND NOBODY TOLD DONALD WHO THE HUMAN WAS!",1.0),
('N','n',52.5,53.8,T,0.09,"SO HE CRAWLED MORE.",1.0),
('N','n',54.0,55.05,T,0.06,"HE CHEWED UP A SHOE!",1.04),
('N','n',55.3,58.43,T,0.07,"AND ONE OF HIS VERY FIRST WORDS? HIS SISTER'S NAME!",1.0),
('D','d2',1.3,1.94,1.0,0.24,"GUA!",1.1)]
PD={'n':.975,'w':1.0,'k':.95,'d2':1.0}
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
TAIL=1.2;out.append(np.zeros(int(TAIL*SR),'f4'));v=np.concatenate(out);sf.write('voice.wav',v/abs(v).max()*.9,SR)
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
    if '1931,' in ws:n[ws.index('1931,')]=14
    tt=a
    for i,(x,m) in enumerate(zip(ws,n)):
        e=tt+(b-a)*m/sum(n);e2=e if i<len(ws)-1 else min(b+.2,P[k+1][2] if k+1<len(P) else b+.5);caps.append([round(tt*30),round(e2*30),x.rstrip(':')]);tt=e
json.dump(P,open('P.json','w'));open('../data.js','w').write('window.CAP='+json.dumps(caps)+';window.ENV='+json.dumps(env)+f';window.NF={NF}')
print('dur',len(v)/SR,'NF',NF)
for w,s,a,b in P:print(w,round(a*30),round(b*30),s)
