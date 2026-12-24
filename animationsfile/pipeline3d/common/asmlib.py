import numpy as np,soundfile as sf,subprocess,json,os
SR=24000
def trim(y,th=.012):
    h=240;e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]);i=np.where(e>th)[0]
    return y[max(0,i[0]-3)*h:(i[-1]+6)*h]
def squeeze(y,mx=.11,th=.01):
    h=240;n=len(y)//h;e=[np.sqrt((y[i*h:(i+1)*h]**2).mean())<th for i in range(n)];o=[];run=0
    for i in range(n):
        run=run+1 if e[i] else 0
        if run*.01<=mx:o.append(y[i*h:(i+1)*h])
    return np.concatenate(o)
def est(cap,tp=1):return (.16+sum(len(w.strip('.,!?'))/17.5+.045+(.16 if w.endswith('...') else .05 if w[-1] in '.,!?' else 0) for w in cap.split()))*(1.3/tp if tp>1 else 1)
def build(L,PD,TAIL,years=()):
    """L: (who,src,a,b,tempo,gap,caption,gain); a None or missing src file -> estimated length, silent"""
    out=[np.zeros(int(.04*SR),'f4')];t=.04;P=[];S=[]
    for k,(w,s,a,b,tp,gap,cap,g) in enumerate(L):
        if a is None or not os.path.exists(s+'.wav'):y=np.zeros(int(est(cap,tp)*SR),'f4')
        else:
            x,_=sf.read(s+'.wav');x=x[int(a*SR):int(b*SR)];sf.write('_i.wav',x,SR);r=PD.get(s,1)
            subprocess.run(['ffmpeg','-y','-loglevel','error','-i','_i.wav','-af',f'asetrate={int(SR*r)},aresample={SR},atempo={tp/r}','_o.wav'],check=True)
            y,_=sf.read('_o.wav');y=squeeze(trim(y.astype('f4')));y=y/np.percentile(abs(y),99.5)*.6*g;y=np.tanh(y*1.1)/1.1;n=int(.006*SR);y[:n]*=np.linspace(0,1,n);y[-n*3:]*=np.linspace(1,0,n*3)
        out.append(np.zeros(int(gap*SR),'f4'));t+=gap;P.append([w,cap,round(t,3),round(t+len(y)/SR,3)]);S.append((w,t,y));out.append(y.astype('f4'));t+=len(y)/SR
    out.append(np.zeros(int(TAIL*SR),'f4'));v=np.concatenate(out);sf.write('voice.wav',v/max(1e-6,abs(v).max())*.9,SR)
    NF=int(len(v)/SR*30);env={}
    for w,t0,y in S:
        if w=='N':continue
        e=env.setdefault(w,[0]*NF)
        for k in range(int(len(y)/SR*30)):
            q=float(np.sqrt((y[int(k*SR/30):int((k+1)*SR/30)]**2).mean())*4.2);f=int(t0*30)+k
            if not y.any():q=.5+.4*np.sin(k*.9)
            if f<NF:e[f]=round(0 if q<.15 else min(1,q),2)
    caps=[]
    for k,(w,s,a,b) in enumerate(P):
        ws=s.split();n=[len(x.strip('.,!?:'))+1.8+(2.2 if x[-1] in '.,?!:' else 0) for x in ws];n[-1]-=2.2
        for y in years:
            if y in ws:n[ws.index(y)]=12
        tt=a
        for i,(x,m) in enumerate(zip(ws,n)):
            e=tt+(b-a)*m/sum(n);e2=e if i<len(ws)-1 else min(b+.2,P[k+1][2] if k+1<len(P) else b+.5);caps.append([round(tt*30),round(e2*30),x.rstrip(':')]);tt=e
    mg=[]
    for c in caps:
        if mg and c[2]=='AT' and mg[-1][2][-1] not in '.!?,' and len(mg[-1][2])<14:mg[-1][1]=c[1];mg[-1][2]+=' AT'
        elif mg and mg[-1][1]-mg[-1][0]<9 and len(mg[-1][2]+c[2])<15 and c[0]-mg[-1][1]<2 and mg[-1][2][-1] not in '.!?,':mg[-1][1]=c[1];mg[-1][2]+=' '+c[2]
        else:mg.append(c)
    caps=mg
    for i in range(len(caps)-1):
        if 0<caps[i+1][0]-caps[i][1]<9:caps[i][1]=caps[i+1][0]
    json.dump(P,open('P.json','w'));open('../data.js','w').write('window.CAP='+json.dumps(caps)+';window.ENV='+json.dumps(env)+f';window.NF={NF}')
    json.dump({'s':[round(p[2]*30) for p in P],'e':[round(p[3]*30) for p in P],'NF':NF},open('../mk.json','w'))
    print('dur',len(v)/SR,'NF',NF)
    for i,(w,s,a,b) in enumerate(P):print(i,w,round(a*30),round(b*30),s)
