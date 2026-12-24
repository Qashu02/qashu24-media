import numpy as np,soundfile as sf,subprocess,json
SR=24000
# who,src,a,b,tempo,gap,caption,gain
T=1.3
L=[
('N','n',0,1.12,T,0.02,'THIS SOLDIER...',1.04),
('N','n',1.15,2.1,T,0.04,'HAS A RANK!',1.04),
('N','n',2.15,3.45,T,0.08,'A SERIAL NUMBER!',1.04),
('N','n',3.47,4.85,T,0.12,'AND... FUR!',1.1),
('N','n',4.95,7.0,T,0.72,"AND HE'S ABOUT TO WALK INTO A BATTLE!",1.04),
('N','n',7.4,8.8,T,0.45,"IT'S 1942!",1),
('N','n',8.9,11.35,T,0.05,'POLISH SOLDIERS IN IRAN MEET A BOY...',1),
('N','n',11.55,12.85,T,0.1,'WITH A BABY BEAR!',1.03),
('S','s',0,1.4,1.0,0.32,'CAN WE KEEP HIM?',1.08),
('N','n',13.35,16.15,T,0.16,'THEY FEED HIM MILK... FROM AN OLD VODKA BOTTLE!',1.02),
('N','n',16.35,17.8,T,0.42,'THEY CALL HIM WOJTEK!',1.03),
('N','n',18.2,20.4,T,0.16,'AND HE GROWS! AND GROWS!',1.04),
('N','n',20.5,21.5,T,0.1,'HE WRESTLES!',1.03),
('N','n',21.52,22.65,T,0.32,'HE SALUTES!',1.03),
('N','n',22.85,24.5,T,0.16,'AND HE LOVES BEER!',1.04),
('N','n',24.95,26.45,T,0.5,'THEN THE ARMY SAILS FOR ITALY!',1),
('N','n',26.65,27.7,T,0.06,'AND AT THE SHIP...',1),
('O','o',0,.85,1.0,0.14,'NO PETS!',1.12),
('N','n',28.1,28.8,T,0.22,'UH OH!',1.05),
('N','n',29.05,30.2,T,0.1,'SO THE SOLDIERS SAY...',1),
('N','n',30.3,31.2,T,0.04,"HE'S NOT A PET!",1.04),
('S','s',1.9,3.7,1.02,0.1,"HE'S PRIVATE WOJTEK!",1.08),
('O','o',1.5,2.25,1.0,0.75,'...NEXT!',1.1),
('N','n',31.45,33.35,T,0.14,'NUMBER TWO FIVE THREE!',1.03),
('N','n',33.85,34.9,T,0.05,'AND IT WORKS!',1.05),
('N','n',35.3,36.95,T,0.32,'THEN COMES MONTE CASSINO!',1.02),
('N','n',36.98,38.75,T,0.5,'SHELLS SCREAMING!',1.04),
('N','n',38.78,40.4,T,0.1,'HEAVY CRATES EVERYWHERE!',1.03),
('N','n',40.6,42.05,T,0.16,'AND THE BEAR STANDS UP...',1),
('N','n',42.3,43.65,T,0.06,'WATCHES THE MEN...',1),
('N','n',44.2,45.65,T,0.08,'AND STARTS COPYING THEM!',1.05),
('S','s',4.3,6.3,1.04,0.2,'IS THE BEAR... HELPING?!',1.08),
('N','n',45.8,46.5,T,0.3,'ONE!',1.04),
('N','n',46.8,47.6,T,0.28,'TWO!',1.05),
('N','n',47.8,48.6,T,0.28,'THREE!',1.06),
('N','n',48.75,51.7,T,0.3,'AND THE STORY GOES... HE NEVER DROPPED A SINGLE ONE!',1),
('N','n',52.1,53.8,T,0.3,'SO THEY PUT HIM ON THE BADGE!',1.02),
('N','n',54.0,55.1,T,0.06,'AND PROMOTE HIM!',1.02),
('N','n',55.15,56.55,T,0.1,'CORPORAL BEAR!',1.08),
('N','n',56.95,59.5,T,0.4,'AFTER THE WAR, HE MOVES TO EDINBURGH ZOO!',1),
('N','n',59.7,62.25,T,0.1,'YEARS LATER, HIS OLD ARMY BUDDIES COME TO VISIT...',1),
('S','s',7.0,8.38,1.02,0.14,"WOJTEK! IT'S US!",1.08),
('N','n',62.6,63.75,T,0.14,'THEY SPEAK POLISH...',1),
('N','n',63.8,65.7,T,0.1,'AND THE BEAR... LOOKS UP!',1.05),
('O','o',2.8,3.85,1.0,0.95,'PAPERS, PLEASE!',1.08),
('O','o',4.6,5.96,1.0,0.95,'UH... CARRY ON, SIR!',1.08)]
PD={'n':1.03,'o':.92,'s':.95}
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
TAIL=1.15;out.append(np.zeros(int(TAIL*SR),'f4'));v=np.concatenate(out);sf.write('voice.wav',v/abs(v).max()*.9,SR)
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
