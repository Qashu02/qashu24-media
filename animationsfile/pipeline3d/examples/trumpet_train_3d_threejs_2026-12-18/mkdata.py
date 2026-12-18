import json,soundfile as sf,numpy as np
P=[("IN 1845,",.1,1.05),("A SCIENTIST PUT A TRUMPET BAND ON A SPEEDING TRAIN...",1.15,4.0),("ON PURPOSE!",4.38,4.98),("PLAY!",5.15,5.6),("AND DO NOT STOP!",5.88,7.02),("HIS NAME?",7.2,7.52),("BUYS BALLOT.",7.84,8.4),("AND HE'S TESTING A WILD IDEA:",8.78,10.4),("THAT A MOVING SOUND CHANGES ITS PITCH!",10.62,12.78),("FIRST TRY?",12.92,13.42),("FEBRUARY.",13.68,14.15),("FREEZING!",14.38,14.8),("HAIL!",14.95,15.3),("SNOW!",15.35,15.8),("THE TRUMPETERS CAN'T EVEN PLAY!",16.08,17.5),("MY LIPS...",18.08,18.6),("ARE FROZEN!",18.98,20.1),("SO...",20.38,20.6),("THEY WAIT FOR JUNE.",20.78,21.42),("THE TRAIN ROARS PAST,",21.55,22.55),("AND THE TRUMPETS HOLD ONE NOTE...",22.55,24.15),("WHOA!",24.5,25.0),("IT WENT UP...",25.32,26.0),("THEN DOWN!",26.58,27.35),("HIGHER COMING IN!",27.52,28.3),("LOWER GOING AWAY!",28.58,29.45),("DOPPLER WAS RIGHT!",29.62,30.9),("BUT HERE'S THE FUNNY PART.",31.28,32.2),("BUYS BALLOT",32.72,33.27),("PROVED IT...",33.36,33.78),("AND STILL DIDN'T BELIEVE IT FOR THE STARS!",33.88,35.85),("AND TODAY?",36.18,36.66),("POLICE RADAR USES THAT SAME TRICK...",37.03,38.95),("TO CATCH YOU SPEEDING!",38.95,40.25)]
cap=[]
for k,(s,a,b) in enumerate(P):
    w=s.split(); n=[len(x.strip('.,!?:'))+1.6 for x in w]
    if w[0]=='IN' and len(w)==2: n=[2,8]
    t=a
    for i,(x,m) in enumerate(zip(w,n)):
        e=t+(b-a)*m/sum(n); e2=e if i<len(w)-1 else min(b+.2,(P[k+1][1] if k+1<len(P) else 40.6)); cap.append([round(t*30),round(e2*30),x.rstrip(':')]); t=e
x,sr=sf.read('../../old/a.wav'); env={}
for who,a,b in(('B',5.1,7.05),('T',18.0,20.15),('L',24.45,27.4)):
    e=[0]*1240
    for f in range(int(a*30),int(b*30)): y=x[int(f*sr/30):int((f+1)*sr/30)]; v=float(np.sqrt((y**2).mean())*5.5); e[f]=round(0 if v<.18 else min(1,v),2)
    env[who]=e
open('data.js','w').write('window.CAP='+json.dumps(cap)+';window.ENV='+json.dumps(env))
