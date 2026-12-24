import numpy as np,soundfile as sf,subprocess,json
SR=24000
# who,src,a,b,tempo,gap,caption,gain
T=1.22
L=[
('N','n',0,2.6,T,0.02,'THIS TANK... HAS WINGS!',1.06),
('N','n',2.85,3.6,T,0.08,'AND A TAIL!',1.04),
('N','n',3.8,4.15,T,0.1,'YEP!',1.05),
('N','n',4.4,5.7,T,0.1,'AND IT REALLY FLEW!',1.06),
('N','n',6.4,7.75,T,0.2,"IT'S 1942!",1),
('N','n',7.95,10.75,T,0.06,'SOVIET PLANES CAN DROP SOLDIERS BEHIND ENEMY LINES!',1),
('N','n',10.95,11.95,T,0.1,'BUT TANKS?',1.04),
('N','n',12.7,13.95,T,0.14,'THE TANK LANDS HERE...',1.02),
('N','n',14.15,15.7,T,0.08,'AND THE CREW LANDS WAY OVER THERE!',1.04),
('N','n',16.05,16.65,T,0.12,'OOPS!',1.06),
('N','n',17.5,20.2,T,0.16,'SO A DESIGNER NAMED OLEG ANTONOV SAYS...',1),
('N','n',20.6,21.3,T,0.1,'FINE!',1.08),
('A','a',0,2.21,1.1,0.1,'GIVE THE TANK WINGS!',1.06),
('N','n',22.1,23.8,T,0.12,'BIG WOODEN WINGS!',1.04),
('N','n',24.25,25.2,T,0.06,'TWO ROWS OF THEM!',1.02),
('N','n',26.2,27.3,T,0.18,"BUT NOW IT'S TOO HEAVY!",1.02),
('N','n',27.5,29.0,T,0.06,'SO OUT GOES THE GUN!',1.02),
('N','n',29.15,29.9,T,0.06,'THE AMMO!',1.03),
('N','n',30.0,30.95,T,0.06,'THE HEADLIGHTS!',1.03),
('N','n',31.15,32.25,T,0.06,'EVEN MOST OF THE FUEL!',1.05),
('N','n',33.35,35.75,T,0.2,"SO NOW IT'S A TANK... THAT CAN'T SHOOT!",1.04),
('N','n',36.45,37.1,T,0.06,'HAHA!',1.02),
('N','n',37.75,38.5,T,0.18,'TEST DAY!',1.06),
('N','n',38.8,40.4,T,0.08,'A GIANT BOMBER PULLS...',1),
('N','n',40.8,41.75,T,0.08,'AND PULLS...',1),
('N','n',42.25,43.45,T,0.16,'AND THE TANK TAKES OFF!',1.1),
('N','n',44.6,46.2,T,0.2,"BUT THE BOMBER'S ENGINES ARE COOKING!",1.03),
('B','b',0,2.68,1.1,0.1,"YOU'RE TOO HEAVY! I'M LETTING GO!",1.05),
('N','n',47.05,47.7,T,0.1,'SNAP!',1.1),
('N','n',48.8,49.85,T,0.2,"NOW IT'S JUST SERGEI...",1),
('N','n',50.2,52.55,T,0.08,'FLYING A TANK... WITH NO PROPELLER!',1.05),
('N','n',53.65,55.7,T,0.18,'SO HE STARTS THE TRACKS SPINNING IN THE AIR...',1.03),
('N','n',56.4,57.2,T,0.16,'AND LANDS IT!',1.08),
('N','n',57.6,58.35,T,0.16,'SMOOTH!',1.03),
('N','n',59.35,60.45,T,0.16,'HE DROPS THE WINGS...',1),
('N','n',60.9,61.8,T,0.08,'AND DRIVES IT HOME!',1.06),
('N','n',62.45,63.1,T,0.05,'HAHA!',1.02),
('N','n',63.7,65.0,T,0.2,"SO WHY DON'T TANKS FLY TODAY?",1),
('N','n',66.2,68.1,T,0.12,'BECAUSE NO PLANE WAS STRONG ENOUGH TO PULL ONE!',1.02),
('N','n',68.7,69.7,T,0.18,'THE TANK COULD FLY...',1),
('N','n',70.3,72.5,T,0.12,"THE PLANE COULDN'T KEEP UP!",1.08),
('N','n',73.3,73.71,T,0.08,'HAHA!',1)]
PD={'n':1.0,'a':.97,'b':.72}
def trim(y,th=.012):
    h=240;e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]);i=np.where(e>th)[0]
    return y[max(0,i[0]-3)*h:(i[-1]+6)*h]
def squeeze(y,mx=.13,th=.01):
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
    if '1942!' in ws:n[ws.index('1942!')]=12
    tt=a
    for i,(x,m) in enumerate(zip(ws,n)):
        e=tt+(b-a)*m/sum(n);e2=e if i<len(ws)-1 else min(b+.2,P[k+1][2] if k+1<len(P) else b+.5);caps.append([round(tt*30),round(e2*30),x.rstrip(':')]);tt=e
json.dump(P,open('P.json','w'));open('../data.js','w').write('window.CAP='+json.dumps(caps)+';window.ENV='+json.dumps(env)+f';window.NF={NF}')
print('dur',len(v)/SR,'NF',NF)
for w,s,a,b in P:print(w,round(a*30),round(b*30),s)
