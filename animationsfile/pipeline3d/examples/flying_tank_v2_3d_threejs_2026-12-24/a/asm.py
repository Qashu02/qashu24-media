import numpy as np,soundfile as sf,subprocess,json
SR=24000
# who,src,a,b,tempo,gap,caption,gain
T=1.31
L=[
('N','n',0,2.25,T,0.02,'THIS TANK... HAS WINGS!',1.06),
('N','n',2.3,5.3,T,0.05,"AND ANY SECOND NOW... IT'S GOING TO FALL OUT OF THE SKY!",1.04),
('N','n',5.5,6.9,T,0.22,"IT'S 1942!",1),
('N','n',6.95,8.95,T,0.05,'SOVIET SOLDIERS CAN JUMP OUT OF PLANES!',1),
('N','n',8.97,10.0,T,0.06,'BUT THEIR TANKS?',1.05),
('G','g',0,1.35,1.12,1.15,'MY TANK!',1.1),
('N','n',10.05,11.95,T,0.18,'YEAH... NOT SO MUCH!',1.02),
('N','n',12.1,13.5,T,0.12,'SO THEY TRY A PARACHUTE!',1),
('N','n',13.6,15.15,T,0.1,'THE TANK LANDS HERE!',1.03),
('N','n',15.25,17.7,T,0.22,'AND THE CREW LANDS... WAY OVER THERE!',1.04),
('P','p',0,2.25,1.12,0.12,'HEY! HAS ANYBODY SEEN A TANK?',1.08),
('N','n',17.85,21.4,T,0.18,'SO A DESIGNER NAMED OLEG ANTONOV GETS A CRAZY IDEA!',1),
('A','a',0,1.65,1.1,0.08,'GIVE THE TANK WINGS!',1.06),
('G','g',2.3,4.35,1.1,0.4,'ARE YOU... FEELING OKAY?',1.04),
('N','n',21.5,23.5,T,0.2,"BUT WITH WINGS, IT'S TOO HEAVY!",1.02),
('N','n',23.55,24.87,T,0.05,'SO OUT GOES THE GUN!',1.02),
('N','n',24.87,25.66,T,0.42,'THE AMMO!',1.03),
('N','n',25.7,26.58,T,0.42,'THE HEADLIGHTS!',1.03),
('N','n',26.6,27.68,T,0.4,'EVEN MOST OF THE FUEL!',1.05),
('G','g',5.0,7.98,1.14,0.34,"SO NOW IT'S A TANK... THAT CAN'T SHOOT?!",1.06),
('A','a',1.85,3.09,1.08,0.1,'BUT IT CAN FLY!',1.08),
('N','n',28.1,28.95,T,0.26,'TEST DAY!',1.06),
('N','n',29.1,30.8,T,0.08,'A GIANT BOMBER PULLS...',1),
('N','n',30.95,32.1,T,0.16,'AND PULLS...',1),
('N','n',32.15,33.25,T,0.2,"AND IT'S FLYING!",1.1),
('N','n',35.25,37.55,T,0.3,"UNTIL THE BOMBER'S ENGINES START COOKING!",1.02),
('P','p',3.15,5.03,1.1,0.22,"YOU'RE TOO HEAVY! BYE BYE!",1.06),
('S','s',0,2.05,1.06,0.62,'BYE BYE?! BYE BYE?!',1.08),
('N','n',37.8,38.6,T,0.12,'NO ROPE!',1.02),
('N','n',38.7,39.6,T,0.1,'NO PROPELLER!',1.03),
('N','n',39.7,42.8,T,0.12,'JUST SERGEI... IN SEVEN TONS OF FALLING TANK!',1.04),
('S','y',0,1.15,1.1,0.06,'AAAAAAH!',.92),
('N','n',43.05,44.75,T,0.08,'SO HE DOES SOMETHING CRAZY!',1.02),
('N','n',44.8,47.05,T,0.1,'HE STARTS THE TRACKS... IN THE AIR!',1.04),
('N','n',47.2,49.35,T,0.34,'AND HE LANDS IT! PERFECTLY!',1.08),
('S','y',4.05,4.9,1.0,0.3,"I'M ALIVE!",1.06),
('N','n',49.55,50.62,T,0.22,'HE DROPS THE WINGS...',1),
('N','n',50.65,52.5,T,0.42,'AND JUST DRIVES HOME! HAHA!',1.05),
('N','n',54.2,55.8,T,0.08,'AND THEY NEVER FLEW IT AGAIN!',1.03),
('N','n',55.9,56.6,T,0.14,'WHY?',1.02),
('N','n',56.7,58.0,T,0.1,'BECAUSE THE TANK WAS GREAT!',1.02),
('N','n',58.05,60.0,T,0.12,'IT WAS THE PLANE... THAT WAS TOO WEAK!',1.05),
('S','s',2.62,4.08,1.05,0.8,'HEY! NEED A RIDE?',1.1)]
PD={'n':1.0,'a':.97,'g':.86,'p':.95,'s':1.0,'y':1.0}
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
    sf.write('i.wav',x,SR)
    r=PD[s];subprocess.run(['ffmpeg','-y','-loglevel','error','-i','i.wav','-af',f'asetrate={int(SR*r)},aresample={SR},atempo={tp/r}','o.wav'],check=True)
    y,_=sf.read('o.wav');y=squeeze(trim(y.astype('f4')))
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
