import numpy as np,soundfile as sf,subprocess,json
SR=24000
# who,src,a,b,tempo,gap,caption,gain
T=1.3
L=[
('N','n',0,2.7,T,0.02,'FOUR MEN... JUST PICKED UP A TANK!',1.05),
('N','n',2.95,4.05,T,0.06,'WITH THEIR HANDS!',1.06),
('N','n',4.15,5.62,T,0.1,'AND IF ONE OF THEM SNEEZES...',1.03),
('N','n',5.7,6.85,T,0.08,'THE WHOLE WAR GOES...',1.04),
('S','s',8.3,8.95,1.0,0.35,'ACHOO!',1.15),
('N','n',8.3,9.6,T,1.45,"IT'S 1944!",1),
('N','n',9.62,10.4,T,0.04,'FRANCE!',1.02),
('N','n',10.65,12.4,T,0.12,'TWO MEN ON BICYCLES RIDE BY...',1),
('N','n',12.6,14.2,T,1.0,"AND THEY CAN'T BELIEVE IT!",1.04),
('N','n',14.45,16.25,T,0.16,'AND AN AMERICAN SOLDIER JUST SAYS...',1),
('S','s',0,2.25,1.05,0.22,'THE AMERICANS... ARE VERY STRONG!',1.08),
('N','n',17.3,18.1,T,0.6,'BUT THE SECRET?',1.02),
('N','n',18.2,20.4,T,0.1,'THE TANK... IS A BALLOON!',1.07),
('N','n',21.0,22.3,T,0.75,'THE GHOST ARMY!',1.06),
('N','n',22.4,23.75,T,0.06,'ELEVEN HUNDRED MEN!',1.02),
('N','n',23.76,24.6,T,0.08,'AND WHO ARE THEY?',1.02),
('N','n',24.8,25.65,T,0.12,'ARTISTS!',1.08),
('N','n',25.7,26.95,T,0.05,'STRAIGHT FROM ART SCHOOL!',1.03),
('S','s',3.1,6.3,1.12,0.18,'DOES THIS CANNON LOOK... SAD TO YOU?',1.06),
('N','n',27.15,28.2,T,0.55,'RUBBER TANKS!',1.04),
('N','n',28.2,29.15,T,0.12,'RUBBER TRUCKS!',1.04),
('N','n',29.2,30.6,T,0.14,'EVEN RUBBER PLANES!',1.06),
('N','n',30.75,33.5,T,0.3,'AND GIANT SPEAKERS PLAYING TANK NOISES!',1),
('N','n',33.6,35.3,T,0.08,'FIFTEEN MILES AWAY!',1.05),
('N','n',35.65,36.5,T,1.35,'THEN THE BIG ONE!',1.04),
('N','n',36.6,38.35,T,0.08,'MARCH 1945!',1),
('N','n',38.5,39.5,T,0.08,'THE RHINE!',1.05),
('N','n',39.65,43.6,T,0.12,'ELEVEN HUNDRED MEN MUST PRETEND TO BE... THIRTY THOUSAND!',1.03),
('C','c',0,3.85,1.05,0.3,'NOBODY MOVE! NOBODY BREATHE! AND NOBODY... TOUCH ANYTHING!',1.1),
('C','c',4.4,6.25,1.0,1.75,'PUMP! PUMP! PUMP!',1.12),
('N','n',43.7,45.4,T,0.7,'AND THE ENEMY BELIEVES IT!',1.05),
('N','n',45.8,49.35,T,0.14,'THEY WATCH THE BALLOONS... WHILE THE REAL ARMY CROSSES SOMEWHERE ELSE!',1),
('N','n',49.85,51.42,T,0.55,'AND NOBODY WAS ALLOWED TO TELL!',1),
('N','n',51.45,52.9,T,0.08,'NOT EVEN THEIR WIVES!',1.04),
('N','n',53.05,54.75,T,0.1,'FOR ABOUT FIFTY YEARS!',1.04),
('K','c',8.7,10.95,1.1,0.3,'GRANDPA! WHAT DID YOU DO IN THE WAR?',1.0),
('C','c',6.85,8.1,1.0,0.35,'I BLEW UP TANKS!',1.12)]
PD={'n':.98,'s':.97,'c':.9}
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
TAIL=1.9;out.append(np.zeros(int(TAIL*SR),'f4'));v=np.concatenate(out);sf.write('voice.wav',v/abs(v).max()*.9,SR)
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
    if '1944!' in ws:n[ws.index('1944!')]=12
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
