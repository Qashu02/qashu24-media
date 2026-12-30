const SH=[
// THIS CAR HAS NO ENGINE!   low, straight at us
[0,(f,u)=>{const z=-30+.15*f;PAR(f,z);CYN(f,z,{z,x:-.4,s:0,H:{r:[.52,2.0+.12*Math.sin(f*.45),.2],mouth:.6,brow:.8}});PEOPLE(f,-22);CR(-.4,z,[lerp(1.5,.5,io(u)),lerp(.55,.8,u),lerp(9.2,7.6,io(u))],[0,2.15,0],54,lerp(-.04,.02,u))},'c'],
// IT HAS... TWO DOGS!   from the side
[@1-2,(f,u)=>{const z=-26+.15*(f-@1);PAR(f,z);CYN(f,z,{z,x:-3.1,s:0});CR(-3.1,z,[7.7,lerp(1.7,1.25,io(u)),lerp(-1.4,1.2,io(u))],[0,1.75,.45],59,lerp(.03,-.02,u))},'l'],
// INSIDE THE WHEELS!   high, from behind
[@1+36,(f,u)=>{const z=-34+.15*(f-@1);PAR(f,z);CYN(f,z,{z,x:-1,s:0});PEOPLE(f,-26);CR(-1,z,[lerp(3.6,2.2,io(u)),lerp(5.6,4.4,io(u)),lerp(-6.6,-6.0,u)],[.2,1.1,1.2],54,lerp(-.03,.03,u))},'z'],
// FRANCE! 1875!   down from the sky
[@2-6,(f,u)=>{const k=io(u);PAR(f,-20,'gold',{rg:34,dn:.007});const z=-34+.10*(f-@2);CYN(f,z,{z,x:-.6,s:0});PEOPLE(f,-22,{});C([lerp(-2.5,1.2,k),lerp(27,7.5,k),lerp(20,4,k)],[lerp(0,-.3,k),lerp(8,3.2,k),lerp(-46,-34,k)],lerp(58,52,k),lerp(.06,-.01,k))},'u'],
// A MECHANIC NAMED HURET...   the workshop
[@3-3,(f,u)=>{ATL(f);put('hu',-.3,0,-.5,.25,{f:9,open:1,brow:.2,frown:1,l:'hip',r:[.20,1.95+.05*Math.sin(f*.9),.18],tilt:.10+.05*Math.sin(f*.3),gx:.5});obj('crt',-2.4,0,.4,[0,.4,0],1.1);C([lerp(-3.6,-1.4,io(u)),lerp(2.0,2.6,u),lerp(9.0,8.2,u)],[lerp(-.6,.2,u),2.35,-1.5],54,lerp(-.03,.02,u))},'z'],
// WANTS A NEW KIND OF CAR!   at the blackboard, over his shoulder
[@3+36,(f,u)=>{ATL(f);const t=.5+.5*Math.sin(f*.35);put('hu',1.15,0,-1.7,PI*.80,{f:9,open:1,brow:.6,l:'hip',r:[.50,1.75+.25*t,.35],turn:.2,nod:-.05});C([lerp(-1.6,-.4,io(u)),lerp(3.0,2.5,u),lerp(2.6,2.0,u)],[2.1,1.95,-3.0],52,lerp(.04,-.02,u))},'l'],
// SO HE LOOKS...   his face
[@4-5,(f,u)=>{ATL(f);const k=io(seg(f,@4+4,@4+20));put('hu',-.5,0,.6,lerp(-.15,.35,k),{f:9,open:1,brow:lerp(.2,1,k),nod:lerp(-.08,.24,k),gx:lerp(-.6,.5,k),gy:lerp(.4,-.6,k),l:'fold',r:'chin',turn:lerp(-.2,.35,k)});C([lerp(-1.5,-.7,io(u)),lerp(2.3,2.6,u),lerp(6.0,5.2,io(u))],[-.35,1.95,.6],46,lerp(-.03,.03,u))},'l'],
// AT HIS DOGS!   low on the floor
[@4+27,(f,u)=>{ATL(f);const h=back(seg(f,@4+34,@4+42));[['dA',-.52,.10],['dB',.52,-.10]].forEach(([n,x,r],i)=>{put(n,x,0,1.4,r,{f,st:1,open:1,brow:.8,wag:1,gy:.6,nod:-.18,tilt:(i?-1:1)*.38*clamp(h),ears:.75,tongue:i,mouth:i?.2:0}).scale.setScalar(1)});C([lerp(.5,-.2,io(u)),lerp(.7,1.0,u),lerp(6.1,5.3,io(u))],[0,.80,1.2],46,lerp(.02,-.02,u))},'r'],
// YOU TWO!   over the dogs' heads
[@5-5,(f,u)=>{ATL(f);const m=talk('H',f);[['dA',-1.0],['dB',1.0]].forEach(([n,x],i)=>put(n,x,0,2.6,PI,{f,st:1,open:1,wag:.6,ears:.8,nod:-.25,ew:i}).scale.setScalar(1));put('hu',.0,0,-.5,0,{f:9,open:1,brow:.8,mouth:m,l:'hip',r:[.16,1.45+.08*m,.68],nod:.10,tilt:.05*Math.sin(f*.4)});C([lerp(.7,-.2,io(u)),lerp(1.5,1.75,u),lerp(7.4,6.8,u)],[0,1.65,0],52,lerp(-.04,.02,u))},'z'],
// YOU ARE THE ENGINE!   from above, the dogs look at each other
[@5+27,(f,u)=>{ATL(f);const m=talk('H',f),k=io(seg(f,@5+42,@5+50));put('hu',0,0,-.4,0,{f:9,open:1,brow:1,mouth:m,l:'up',r:'up',nod:.12,tilt:.06*Math.sin(f*.5)});[['dA',-.62,1],['dB',.62,-1]].forEach(([n,x,s],i)=>put(n,x,0,1.7,PI-.0,{f,st:1,open:1,brow:1,ears:.8,turn:-s*1.15*k,nod:lerp(-.25,.0,k),frown:1}).scale.setScalar(1));C([lerp(3.8,2.6,io(u)),lerp(4.9,4.3,u),lerp(4.6,5.0,u)],[-.1,1.1,.7],56,lerp(.04,-.03,u))},'l'],
// THE DOGS RUN!   nose to nose with a dog in the wheel
[@6-4,(f,u)=>{const z=-32+.15*(f-@6);PAR(f,z,'gold');CYN(f,z,{z,x:-1.2,s:0});CR(-1.2,z,[lerp(3.0,2.6,u),lerp(.7,.9,u),lerp(5.0,4.3,io(u))],[1.28,.98,0],38,lerp(.05,-.03,u))},'z'],
// THE WHEELS TURN!   on the stones, the wheel rolls by
[@6+23,(f,u)=>{const z=-22+.15*(f-@6);PAR(f,z,'gold');CYN(f,z,{z,x:-2.6,s:0});CR(-2.6,z,[lerp(6.6,5.6,io(u)),.45,lerp(5.2,3.4,io(u))],[.3,1.75,.1],60,lerp(-.06,.02,u))},'l'],
// 6 MILES AN HOUR!   a boy overtakes it
[@7-4,(f,u)=>{const z=-26+.13*(f-@7);PAR(f,-21,'gold');CYN(f,z,{z,x:-2.6,s:0,H:{turn:.75*io(seg(f,@7+6,@7+16)),brow:1}});const kz=-28.5+.30*(f-@7);put('kd',.55,.03,kz,0,{f:9,open:1,brow:.6,mouth:.5,walk:f*.75,turn:-.5,l:'hip',r:[.45,2.1+.1*Math.sin(f*.8),.1]});C([lerp(4.6,3.9,u),lerp(1.5,1.9,u),lerp(-12.6,-13.6,u)],[lerp(-1.6,-1.1,u),1.75,lerp(-24,-21.5,u)],50,lerp(.02,-.03,u))},'z'],
// HOW DO YOU GO FASTER?   high in front
[@8-4,(f,u)=>{const z=-34+.13*(f-@8);PAR(f,z);CYN(f,z,{z,x:-.8,s:0,H:{l:'chin',r:[.28,1.12,.62],nod:.28,gy:-.8,brow:.4,mouth:.2}});PEOPLE(f,-28);CR(-.8,z,[lerp(-2.6,-1.4,io(u)),lerp(4.7,5.2,u),lerp(7.0,6.2,u)],[0,1.75,.2],52,lerp(-.04,.02,u))},'u'],
// SAUSAGE!   the dogs' eyes
[@8+12,(f,u)=>{const z=-30+.13*(f-@8),k=back(seg(f,@8+17,@8+25)),w=f>@8+23;const D={gy:w?.5:0,brow:1,mouth:w?.8:.2,nod:w?-.10:0,ears:w?1:.4,open:1};PAR(f,z);CYN(f,z,{z,x:-.6,s:clamp(k),A:D,B:D});CR(-.6,z,[lerp(.9,.2,io(u)),lerp(1.0,1.2,u),lerp(9.0,8.2,io(u))],[0,1.75,.6],52,lerp(.03,-.03,u))},'z'],
// (zoom!)   past the camera
[@8e+8,(f,u)=>{const t=f-@8e-8,z=-33+.55*t+.018*t*t;PAR(f,-20);CYN(f,z,{z,x:-1.7,sp:1.7,H:{l:'up',r:[.28,1.12,.62],mouth:.9,brow:1,nod:-.25}});C(add([3.3,1.1,-13.5],S3(f,.03*seg(f,@8e+12,@8e+22))),[lerp(-1.2,-1.9,u),1.9,Math.min(z,-8)+.5],56,lerp(-.03,.05,u))},'l'],
// AND HOW DO YOU STOP?   he asks himself
[@9-4,(f,u)=>{const z=-36+.30*(f-@9),t=io(seg(f,@9+16,@9+26));PAR(f,z);CYN(f,z,{z,x:-.6,sp:1.6,H:{brow:1,sad:.8,frown:1,mouth:0,l:L3([-.28,1.12,.62],[-.58,1.45,.35],t),r:L3([.28,1.12,.62],[.58,1.45,.35],t),tilt:.12*Math.sin(f*.7),bob:.03*Math.sin(f*1.7),turn:.3*Math.sin(f*.35)}});CR(-.6,z,add([lerp(-1.3,-.3,io(u)),lerp(3.0,3.4,u),lerp(5.6,4.9,u)],S3(f,.03)),[0,3.2,0],40,.03*Math.sin(f*.3))},'z'],
// NOBODY KNOWS.   from behind, everybody jumps aside
[@9+25,(f,u)=>{const z=-30+.30*(f-@9-25);PAR(f,z,'dusk');CYN(f,z,{z,x:-.6,sp:1.6,H:{l:'up',r:'up'}});[['c0',-3.2,-1],['c5',2.6,1],['c7',2.9,1],['kd',-3.4,-1]].forEach(([n,x,s],i)=>{const zz=-22+i*4.2,k=seg(z,zz-9,zz-4),y=.9*Math.sin(k*PI);put(n,x+s*2.6*k-s*1.4,.05+y+(k>.9?.12:0),zz,PI-s*.4,{f:9,open:1,brow:1,mouth:.8,l:'up',r:'up'})});CR(-.6,z,add([lerp(-3.0,-1.6,io(u)),lerp(1.0,1.7,u),lerp(-7.8,-8.8,u)],S3(f,.03)),[.2,1.7,3],56,lerp(.05,-.03,u))},'l'],
// THEN THE ENGINE SEES...   both heads turn
[@10-4,(f,u)=>{const z=-32+.15*(f-@10),k=back(seg(f,@10+8,@10+14)),D={turn:.95*k,gx:.9*k,brow:1,ears:1,mouth:lerp(.4,0,k),tongue:k<.5?1:0,nod:.0};PAR(f,z);CYN(f,z,{z,x:-.6,s:1,A:D,B:D,H:{turn:-.3}});CR(-.6,z,[lerp(-1.6,-.4,io(u)),lerp(.8,1.05,u),lerp(9.0,8.2,io(u))],[.0,1.75,.4],52,lerp(-.03,.03,u))},'z'],
// A CAT!
[@10+27,(f,u)=>{PAR(f,-14);const w=f>@10e+2,z=-30+.16*(f-@10);CYN(f,z,{z,x:-1.9,H:{}});put('cat',2.25,.05,-7.4,.18,{f,sit:1,open:w?1:.45,lick:!w,wide:w?1:.1,ts:.16,nod:w?-.05:.18,mouth:w?.3:0,turn:w?.0:-.1}).scale.setScalar(1.25);C([lerp(3.3,2.5,io(u)),lerp(.55,.75,u),lerp(-2.6,-3.4,io(u))],[lerp(1.6,1.55,u),lerp(1.05,1.2,u),-8.5],52,lerp(.04,-.02,u))},'r'],
// LEFT! LEFT!   the chase, low in front
[@11-5,(f,u)=>{const t=f-@11,z=-40+.34*t,x=-.4+1.1*Math.sin(t*.16),m=talk('H',f);PAR(f,z);CYN(f,z,{z,x,sp:1.8,ry:.35*Math.cos(t*.16),H:{mouth:m,brow:1,sad:.4,l:[-.62,1.5,.3],r:[.28,1.12,.62],nod:-.05},A:{mouth:.8},B:{mouth:.8}});put('cat',x*.8+.5+.3*Math.sin(t*.4),.03+.12*Math.abs(Math.sin(t*.55)),z+5.1,.2*Math.cos(t*.2),{f,walk:t*1.1,open:1,wide:1,mouth:.5,up:.6,ts:.5}).scale.setScalar(1.2);CR(0,z,add([lerp(1.9,.6,io(u)),lerp(.75,1.0,u),lerp(11.4,10.6,u)],S3(f,.025)),[.1,1.85,1.5],52,.05*Math.sin(f*.17))},'z'],
// NO! THE OTHER LEFT!   from the roof
[@11+37,(f,u)=>{const t=f-@11-37,z=-34+.32*t,X=s=>1.9*Math.sin(s*.17),x=X(t);PAR(f,z,'gold',{rg:16,dn:.004,a:'#27324a',b:'#a8806a'});CYN(f,z,{z,x,sp:1.8,ry:Math.atan2(X(t+1)-X(t-1),.64),H:{mouth:talk('H',f),l:'up',r:'up',brow:1}});const s=t+13;put('cat',X(s),.03+.1*Math.abs(Math.sin(t*.55)),-34+.32*s+1,Math.atan2(X(s+1)-X(s-1),.64),{f,walk:t*1.1,open:1,wide:1,up:.6,ts:.5}).scale.setScalar(1.3);[['c0',-3.5],['c5',3.9],['c7',-3.8],['kd',3.1]].forEach(([n,xx],i)=>{const zz=-25+i*3.4;put(n,xx,.05+.5*Math.abs(Math.sin(f*.3+i)),zz,xx>0?-1.4:1.4,{f:9,open:1,brow:1,mouth:.8,l:'up',r:'up'})});C([lerp(3.2,1.2,io(u)),lerp(11.5,12.6,u),z+lerp(9.5,8,u)],[0,.8,z+1.6],54,lerp(.08,-.06,u))},'u'],
// AND ONE ENGINE...   the grey dog stops
[@12-7,(f,u)=>{const z=-30+.10*(f-@12)*(1-.6*u),k=io(seg(f,@12+8,@12+26));PAR(f,z);CYN(f,z,{z,x:-3.0,B:{open:lerp(1,.02,k),st:k,walk:k>.1?undefined:f*.95,mouth:lerp(.4,.0,k),tongue:1-k>.5?1:0,nod:.75*k,lean:.10*k,ears:lerp(.6,.0,k),bob:0,wag:1-k},H:{turn:.4,gx:.5,brow:.6}});CR(-3.0,z,[lerp(7.6,6.7,io(u)),lerp(1.5,1.2,u),lerp(2.0,.9,io(u))],[.4,1.55,.2],55,lerp(-.03,.02,u))},'l'],
// TAKES A NAP!   zzz
[@12+34,(f,u)=>{const z=-28;PAR(f,z);CYN(f,f*.06,{z,x:-2.4,still:1,B:{open:.02,st:1,mouth:.10+.10*Math.sin(f*.2),tongue:1,nod:.62,ears:0,wag:0,bob:.015*Math.sin(f*.2)},H:{turn:.75,nod:.35,gy:-.8,brow:1,frown:1,l:'hip',r:'chin'}});for(let i=0;i<3;i++){const q=((f*.022+i/3)%1),p=P.cyn.localToWorld(V(1.55+.6*q,1.75+1.6*q,1.0));const o=obj('zz'+i,p.x,p.y,p.z,[0,0,.3*Math.sin(q*6)],.55+.7*q);o.quaternion.copy(cam.quaternion)}CR(-2.4,z,[lerp(4.2,3.6,io(u)),lerp(1.6,1.9,u),lerp(5.6,5.0,u)],[.75,1.55,.25],50,lerp(.03,-.03,u))},'z'],
// (round and round)   from above
[@12e+4,(f,u)=>{const t=f-@12e-4,a=.10*t+.0032*t*t;PAR(f,-20,'dusk',{rg:14,hi:2.0,dn:.010});CYN(f,a*3,{z:-20,x:0,ry:-a,sp:1.6,s:1,B:{open:.02,st:1,mouth:.1,nod:.62,ears:0,wag:0},H:{mouth:.9,brow:1,l:'up',r:'up'}});PEOPLE(f,-21);C([lerp(4.0,2.6,io(u)),lerp(8.6,7.4,u),lerp(-10.8,-11.4,u)],[0,1.2,-20],50,lerp(-.05,.05,u))},'z'],
// (dizzy)   the camera rides along
[@12e+23,(f,u)=>{const t=f-@12e-23,a=2.6+.26*t*(1-.45*u);PAR(f,-20);const g=CYN(f,a*3,{z:-20,x:0,ry:-a,sp:1.6,B:{open:.02,st:1,nod:.62,ears:0},H:{mouth:.35,frown:1,brow:.6,sad:.8,open:.6,gx:.8*Math.sin(f*.6),gy:.8*Math.cos(f*.6),tilt:.25*Math.sin(f*.35)}});for(let i=0;i<4;i++){const b=f*.25+i*PI/2,p=ch.hu.H.localToWorld(V(.42*Math.cos(b),1.0+.05*Math.sin(b*2),.42*Math.sin(b)));obj('dz'+i,p.x,p.y,p.z,[0,-a,f*.1],.13)}const w=q=>g.localToWorld(V(...q)).toArray();C(w([lerp(-.8,.6,u),3.1,4.7]),w([0,2.75,0]),46,.10*Math.sin(f*.2))},'z'],
// BUT HE GETS THE PATENT!
[@13-5,(f,u)=>{ATL(f);const h=@13+17,k=seg(f,h-6,h),b=f>=h?.10*Math.exp(-(f-h)*.25):0;put('hu',0,0,.6,.05,{f:9,open:1,brow:.8,mouth:f>h?.7:.25,l:[-.46,1.02,.50],r:[.46,1.02,.50],tilt:.06*Math.sin(f*.3)});obj('crt1',0,1.12-b,1.14,[-.10,.05,0],.80);if(k>0)obj('stp',.34,.92-b,1.20+2.2*(1-k),[-.10,0,-.25+1.2*(1-k)],.80);[['dA',-1.12,.35],['dB',1.12,-.35]].forEach(([n,x,r],i)=>put(n,x,0,.9,r,{f,st:1,open:1,brow:.8,wag:1,turn:i?-.4:.4,tongue:1,mouth:.3}).scale.setScalar(1));if(f>h)CONF(f,0,2.4,1.6,1.8);C(add([lerp(.9,-.3,io(u)),lerp(1.8,2.1,u),lerp(7.6,6.7,io(u))],KQ(f,[h],.08)),[0,1.35,.6],50,lerp(-.03,.03,u))},'z'],
// AND IN 1876 IT GOES...   the great hall
[@14-6,(f,u)=>{FAI(f);const a=f*.02;CYN(f,f*.05,{y:.46,ry:a,still:0,H:{l:'hip',r:[.52,2.0+.12*Math.sin(f*.45),.2]}});C([lerp(-3.0,1.5,io(u)),lerp(9.0,4.6,io(u)),lerp(20,14.5,io(u))],[0,lerp(5.6,4.2,u),-4],56,lerp(.03,-.02,u))},'u'],
// ...TO THE WORLD'S FAIR IN AMERICA!   low at the stage
[@14+39,(f,u)=>{FAI(f);const a=f*.02;CYN(f,f*.05,{y:.46,ry:a,H:{l:'up',r:'up',mouth:.7,brow:1}});C([lerp(-3.4,-1.0,io(u)),lerp(.8,1.3,u),lerp(9.8,9.0,u)],[0,2.7,0],54,lerp(-.05,.02,u))},'l'],
// BUT THE DOGS HAVE...   a look
[@15-4,(f,u)=>{FAI(f);CYN(f,0,{y:.46,z:-1.0,A:null,B:null,still:1,H:{turn:-.7,l:'hip',r:'up',mouth:.5}});const k=back(seg(f,@15+4,@15+12)),n=seg(f,@15+16,@15+24);[['dA',-.55,1],['dB',.55,-1]].forEach(([q,x,s],i)=>put(q,x,.46,2.6,0,{f,st:1,open:lerp(1,.55,k),brow:lerp(.8,.2,k),angry:.5*k,turn:s*1.0*k,gx:0,ears:.8,nod:i?.18*Math.sin(n*PI*2):0,wag:1}).scale.setScalar(1));C([lerp(-.8,.4,io(u)),lerp(1.2,1.45,u),lerp(7.6,6.9,io(u))],[0,1.55,2],48,lerp(.03,-.02,u))},'z'],
// ...A BETTER IDEA.   tilt up to the new drivers
[@15+28,(f,u)=>{const z=-32+.12*(f-@15),k=io(seg(f,@15+28,@15+50));PAR(f,z,'nite');CYN(f,z,{z,x:-.5,A:null,B:null,H:null,s:0});SEATD(f,{up:.45});MEN(f,.45,[['hu2',1,{}],['c5',-1,{}]]);CR(-.5,z,[lerp(1.6,.8,io(u)),lerp(1.0,2.9,k),lerp(6.6,7.2,k)],[0,lerp(.9,2.35,k),0],50,lerp(-.03,.02,u))},'u'],
// THIS IS...   from the side
[@16-9,(f,u)=>{const z=-30+.12*(f-@16);PAR(f,z,'nite');CYN(f,z,{z,x:-3.1,A:null,B:null,H:null});SEATD(f,{up:.50,A:{turn:-.4},B:{turn:.5}});MEN(f,.45,[['hu2',1,{mouth:Math.max(.3,talk('H',f)),turn:.5,nod:.0}],['c5',-1,{}]]);CR(-3.1,z,[7.7,lerp(2.3,2.9,u),lerp(2.4,.4,io(u))],[.1,2.15,.3],60,lerp(.03,-.02,u))},'l'],
// ...NOT... FAIR!   three quarter, close to the wheel
[@16+25,(f,u)=>{const z=-26+.12*(f-@16);PAR(f,z,'nite');CYN(f,z,{z,x:-1.2,A:null,B:null,H:null,s:0});SEATD(f,{up:.45,B:{turn:.3,mouth:.6}});MEN(f,.45,[['hu2',1,{mouth:Math.max(.25,talk('H',f)),sad:1,turn:.25,nod:-.08}],['c5',-1,{}]]);CR(-1.2,z,[lerp(4.8,4.0,io(u)),lerp(2.3,2.7,u),lerp(6.2,5.6,u)],[.55,2.05,.2],54,lerp(-.03,.03,u))},'z'],
// WOULD YOU...   the dogs ask you
[@17-7,(f,u)=>{PAR(f,-24,'nite');CYN(f,1.2,{z:-24,x:0,A:null,B:null,H:null,still:1});[['dA',-.62,.12],['dB',.62,-.12]].forEach(([n,x,r],i)=>put(n,x,.05,-19.6,r,{f,st:1,open:1,brow:.8,wag:1,ears:.8,tongue:1,mouth:.3+.2*Math.sin(f*.5+i),tilt:(i?-1:1)*.25*io(seg(f,@17+2,@17+10)),sal:i?0:.0}).scale.setScalar(1.05));ATT('tht',ch.dA.H,[0,.27,-.02],[-.10,0,.12],.80);ATT('shd',ch.dB.H,[0,.115,.30],[0,0,0],.98);C([lerp(-1.6,-.4,io(u)),lerp(.8,1.05,u),lerp(-13.6,-14.4,io(u))],[0,1.35,-20],50,lerp(.03,-.02,u))},'z'],
// ...RIDE IT?   and who is driving?
[@17e+3,(f,u)=>{PAR(f,-24,'nite');CYN(f,1.2+.0*f,{z:-24,x:0,H:null,still:1,A:{walk:undefined,open:1,brow:1,turn:-.35,gy:.8,nod:-.35,mouth:0,tongue:0,wag:0},B:{open:1,brow:1,turn:.35,gy:.8,nod:-.35,mouth:0,tongue:0,wag:0}});const g=P.cyn,w=g.localToWorld(V(0,PA.WR+.47,.02));const c=put('cat',w.x,w.y,w.z,0,{f,sit:1,open:f>@17e+14&&f<@17e+20?.0:.6,wide:.25,ts:.2,mouth:.0,tilt:.10*Math.sin(f*.2)});c.scale.setScalar(1.3);c.updateMatrixWorld();ATT('tht',c.H,[0,.24,.0],[-.08,0,.10],.52);put('hu2',1.45,.05,-20.4,-.25,{f:9,open:1,brow:1,sad:.8,frown:1,l:'hip',r:[.10,1.98,.18],nod:-.05,turn:-.35});C([lerp(-1.4,.5,io(u)),lerp(1.3,2.1,io(u)),lerp(-13.4,-14.2,u)],[.3,2.0,-23],54,lerp(-.03,.02,u))},'l'],
];
