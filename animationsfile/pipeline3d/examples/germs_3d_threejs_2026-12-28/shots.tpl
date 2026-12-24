// ---------------- shots: he drank the germs
const SH=[
// THIS DOCTOR...   the cup with germs in hard hats -> his face
[@0-2,(f,u)=>{LAB([0,1,0],7);const e=io(seg(f,@0+26,@0+52));const c=DRINK('bar',0,0,1,f,{at:[0,0,-1.15,0],f:9,open:lerp(.7,1,e),brow:lerp(0,.5,e),nod:.22*(1-e),gy:-.8*(1-e),l:'hip'});ch.bar.pose({f:9,open:lerp(.7,1,e),brow:lerp(0,.6,e),nod:lerp(.25,0,e),gy:-(1-e),l:'hip',r:[.46,1.20,.46]});SWIM(c,f,3,.105,{mouth:1});const q=c.localToWorld(V(0,.24,0));C([q.x+lerp(.10,-.55,io(u)),q.y+lerp(.20,.55,e),q.z+lerp(1.15,3.1,e)],[lerp(q.x,.02,e),lerp(q.y+.03,1.62,e),-.9],lerp(40,46,e),lerp(.05,-.02,u))}],
// ...IS ABOUT TO DRINK A CUP OF GERMS!   half circle around the bench
[@0+52,(f,u)=>{LAB([0,1,0],8);const c=DRINK('bar',0,0,1,f,{at:[0,0,-1.15,.1],f:9,open:.95,brow:.5,gy:-.4,gx:.3,l:'hip'});SWIM(c,f,3,.105,{mouth:1});OR([0,1.5,-1.0],[5.9,-.62,.35],[4.6,.35,.15],io(u),46,lerp(-.03,.03,u))},'l'],
// ON PURPOSE!   he looks at the cup, the cup looks at him
[@1-1,(f,u)=>{LAB([0,1,0],7);const k=io(seg(f,@1+2,@1e));const c=DRINK('bar',.75*k,0,1,f,{at:[0,0,-1.15,.0],f:9,open:1,brow:.8,gy:-.8,nod:.1,l:'hip'});SWIM(c,f,3,.105,{p:{gy:1}});OR([.1,1.62,-.8],[3.1,.6,.15],[2.5,.12,.1],io(u),42,.03,[.08,1.60,-.8])},'z'],
// AND HIS WIFE...   the kitchen
[@2-1,(f,u)=>{KIT([-1.6,1,-1],8);const s=f*.28;put('adr',-2.0,0,-1.95,PI-.9+.12*Math.sin(f*.2),{f,open:.7,brow:.5,turn:-.35,l:'hip',r:[.36,1.24,.55+.05*Math.sin(s)],bob:.04*Math.abs(Math.sin(f*.2))});obj('pot',-3.05,1.17,-2.75,[0,.2,0],1);for(let i=0;i<5;i++){const t=((i/5+f*.02)%1);spr(-3.05+.1*Math.sin(i*2+f*.1),1.6+.9*t,-2.75,.12+.3*t,[1.3,1.3,1.3],.5*(1-t),i)}const k=io(u);C([lerp(2.6,.7,k),lerp(2.4,1.9,k),lerp(4.6,3.2,k)],[lerp(-1.2,-1.8,k),lerp(1.5,1.55,k),-2],50,lerp(.03,-.02,k))},'l'],
// ...HAS NO IDEA!   then the glug
[@2+30,(f,u)=>{LAB([0,1,0],7);const k=io(seg(f,@2+31,@2e-2)),t=.55*io(seg(f,@2e+1,@2e+9));const c=DRINK('bar',k,t,1,f,{at:[0,0,-1.15,.0],f:9,open:lerp(1,.35,t*1.8),brow:.6,nod:.05,l:'hip'});SWIM(c,f,3,.105,{mouth:1});OR([.05,1.62,-.8],[3.6,-.75,.15],[2.3,-.25,.05],io(u),44,-.03)},'r'],
// FOR YEARS EVERYBODY SAYS...   crane down to the beach
[@3-10,(f,u)=>{ext('bea',[0,0,1],18);SEA(f);STR(f,.3);gul(0,lerp(-7,1,u),8.4,-5,1.2,f,1.4);gul(1,lerp(6,-1,u),10,-9,-1.2,f+20,1.2);const k=io(u);C([lerp(8,2.0,k),lerp(8,2.4,k),lerp(16,7.6,k)],[lerp(-1,0,k),lerp(4.4,1.1,k),lerp(-6,0,k)],54,.03)},'d'],
// ULCERS COME FROM STRESS!   circle the kettle man
[@3+42,(f,u)=>{ext('bea',[0,0,1],9);SEA(f);STR(f,1);OR([0,1.25,.2],[6.0,.65,.4],[4.6,-.25,.2],io(u),48,lerp(.04,-.03,u))},'l'],
// RELAX!   the expert fans him
[@4-1,(f,u)=>{ext('bea',[0,0,1],9);SEA(f);STR(f,.8);put('x0',1.55,0,.7,-.95,{f:9,open:.8,brow:.4,mouth:.35,l:'hip',r:[.30,1.12+.08*Math.sin(f*.5),.62]});HELD('ice','x0',[.30,1.30+.08*Math.sin(f*.5),.76],[.4,0,0],1);const k=io(u);C([lerp(2.3,.8,k),1.9,lerp(6.6,6.0,k)],[lerp(1.0,.55,k),1.4,.3],50,.03)},'r'],
// CALM DOWN!   with a megaphone: he boils over
[@5-1,(f,u)=>{ext('bea',[0,0,1],9);SEA(f);const m=.5+.5*Math.abs(Math.sin(f*.9));STR(f,1.6,1);put('x1',-1.62,0,.9,1.05,{f:9,open:.9,brow:-.3,angry:.8,l:'hip',r:[.16,1.5,.52]});HELD('mph','x1',[.10,1.56,.52],[0,0,0],1.1);put('x0',1.42,0,.6,-.95,{f:9,open:1,brow:1,mouth:.5,l:'ear',r:'ear'});for(let i=0;i<4;i++){const q=((f*.09+i/4)%1);spr(-1.1+.9*q,1.6,1.2-.55*q,.12+.3*q,[1.4,1.4,1.2],.4*(1-q),i)}C(add([lerp(-1.0,.7,io(u)),2.0,8.6],[0,.03*Math.sin(f*2.2),0]),[0,1.4,.4],50,-.03)},'z'],
// BUT A YOUNG AUSTRALIAN DOCTOR...   lab, camera around the microscope
[@6-1,(f,u)=>{LAB([0,1,0],8);put('bar',1.15,0,-1.05,.1,{f:9,open:.45,brow:.2,nod:.42,l:[-.1,1.25,.55],r:[.40,1.2,.62],bob:-.05});obj('cup0',.35,1.05,.1,[0,0,0],1.1).lv(1,f);OR([.9,1.5,-.6],[6.2,.8,.7],[4.4,-.3,.15],io(u),48,lerp(.04,-.03,u))},'l'],
// BARRY MARSHALL, SAYS...   he looks up from the microscope
[@6+50,(f,u)=>{LAB([0,1,0],8);const e=io(seg(f,@6+54,@6+66));put('bar',1.15,0,-1.05,lerp(.1,-.15,e),{f:9,open:lerp(.45,1,e),brow:lerp(.2,.9,e),nod:lerp(.42,-.02,e),l:lerp(0,1,e)>.5?'hip':[-.1,1.25,.55],r:[lerp(.40,.45,e),lerp(1.2,1.15,e),.55],bob:-.05*(1-e)});obj('cup0',.35,1.05,.1,[0,0,0],1.1).lv(1,f);OR([1.05,1.6,-.7],[4.4,-.75,.1],[3.2,-.30,.05],io(u),46,.02,[1.08,1.64,-.8])},'r'],
// NOPE!
[@7-1,(f,u)=>{LAB([0,1,0],8);const w=.42*Math.sin((f-@7)*.75);put('bar',0,0,-1.15,0,{f:9,open:.8,brow:-.1,turn:w,l:'hip',r:[.32+.16*Math.sin(f*.75),1.62,.45]});C([lerp(-.5,.4,u),1.7,2.5],[.04,1.6,-1.1],44,.03)},'z'],
// IT'S A GERM!   through the microscope
[@8-1,(f,u)=>{BEL([0,1,0],7);const e=back(seg(f,@8+3,@8+10));GRM(0,0,lerp(-1.6,0,e),.4,.0,{f,open:1,mouth:.75,l:'wave',r:'wave',gy:.2},1.3);GRM(5,-1.5,0,-1.4,.5,{f:f+7,open:1,mouth:.3,l:'up',r:'up'},.9);GRM(6,1.55,0,-1.3,-.5,{f:f+17,open:1,mouth:.3,l:'up',r:'up'},.9);C([.25*Math.sin(f*.09),1.25,lerp(5.2,4.6,u)],[.1*Math.sin(f*.11),.95,0],44,.05*Math.sin(f*.08));MASK()},'z'],
// HAHAHA! A GERM?!   along the row of experts
[@9-4,(f,u)=>{HAL([-1,1,1.4],8);AUD(f,1);const k=io(u);C([lerp(-3.4,1.6,k),lerp(1.7,2.1,k),lerp(-2.6,-3.4,k)],[lerp(-2.4,.3,k),lerp(1.3,1.35,k),1.9],52,lerp(-.04,.04,k))},'l'],
// THE EXPERTS LAUGH!   over their heads to the stage
[@10-2,(f,u)=>{HAL([-1,1,-3],9);AUD(f,1);put('bar',-1.1,.5,-3.6,.15,{f:9,open:.8,brow:.2,sad:.6,frown:1,l:'down',r:'down',turn:.12*Math.sin(f*.1)});const k=io(u);C([lerp(2.8,.7,k),lerp(3.4,3.2,k),lerp(4.4,1.9,k)],[lerp(-.1,-.45,k),lerp(1.9,1.95,k),-4],lerp(54,48,k),lerp(.03,-.02,k))},'r'],
// HE NEEDS PROOF...   the piglet gets the cup
[@11-1,(f,u)=>{LAB([0,1,1],8);obj('cup0',.05,0,1.75,[0,0,0],1.5).lv(1,f);SWIM(P.cup0,f,3,.13,{});put('pig',.95,0,1.75,-PI/2,{f:9,open:1,nod:.28+.05*Math.sin(f*.9),brow:.3,ear:.2});put('bar',-1.15,0,1.45,.75,{f:9,open:1,brow:.5,nod:.25,l:'hip',r:'chin'});const k=io(u);C([lerp(-1.6,.9,k),lerp(2.0,1.5,k),lerp(6.6,7.2,k)],[lerp(-.5,.22,k),lerp(1.2,.85,k),1.6],48,lerp(-.03,.03,k))},'l'],
// AND HE CAN'T GET IT!   the piglet feels great
[@11+36,(f,u)=>{LAB([0,1,1],8);const j=Math.abs(Math.sin((f-@11)*.30));const a=(f-@11-36)*.16;put('pig',.55+.35*Math.cos(a),.55*j,1.7+.3*Math.sin(a),-a-PI/2+PI,{f:9,open:1,brow:.8,mouth:.4,ear:.5+.5*j});obj('cup0',-.15,0,2.1,[0,0,-PI/2+.05],1.3).lv(0,f);P.cup0.position.y=.2;put('bar',-1.0,0,1.2,.5,{f:9,open:.55,brow:-.1,sad:.7,frown:1,nod:.12,tilt:.08,l:'hip',r:'ear'});OR([.0,1.1,1.5],[7.0,.25,.35],[6.4,-.25,.2],io(u),48,.03)},'r'],
// SO IN 1984 HE PICKS A TEST PATIENT!   everybody steps back
[@12-1,(f,u)=>{LAB([0,1,1],8);const e=io(seg(f,@12+22,@12+38));[['dc2',-1.32,2.7],['x2',0,2.5],['x4',1.32,2.7]].forEach(([n,x,z],i)=>{put(n,x,0,z-1.25*e,-x*.1,{f:f+i*9,open:lerp(.8,1,e),brow:lerp(.2,1,e),frown:e>.5?1:0,walk:e>0&&e<1?f*.7:null,l:e>.5?'up':'down',r:e>.5?'up':'down',turn:e>.5?0:.3*(1-i),mouth:e>.6?.3:0})});const k=io(u);C([lerp(-1.1,.8,k),lerp(1.9,1.8,k),lerp(8.9,8.6,k)],[lerp(-.15,.1,k),1.4,2],52,lerp(.03,-.03,k))},'l'],
// HIMSELF!   in the mirror
[@13-1,(f,u)=>{LAB([0,1,0],8);const e=io(seg(f,@13+1,@13+8));obj('mir',0,1.75,1.55,[0,0,0],1);put('bar',0,0,.95,0,{f:9,open:1,brow:.9,l:'down',r:L3([.33,.7,.15],[.06,1.12,.36],e),nod:.04});C([lerp(.8,-.35,io(u)),1.75,lerp(6.9,6.1,io(u))],[0,1.70,1.5],46,lerp(.04,-.02,u))},'z'],
// HE STIRS THE GERMS...   the whirlpool ride
[@14-6,(f,u)=>{LAB([0,1,0],6);const c=obj('cup0',0,1.05,.1,[0,0,0],1.5);c.lv(1,f*3);SWIM(c,f,3,.13,{sp:.2,r:.078,mouth:1,ry:null});const a=f*.2+1.0;obj('spo',.05*Math.cos(a),1.35,.1+.05*Math.sin(a),[.22*Math.sin(a),0,-.22*Math.cos(a)],1.15);P.spo.updateMatrixWorld();{const pp={f:9,open:.9,brow:.4,gy:-1,nod:.35,l:[-.4,1.12,.5]},g=put('bar',0,0,-1.0,0,{...pp,r:'down'}),t=g.worldToLocal(P.spo.localToWorld(V(0,.52,0)));put('bar',0,0,-1.0,0,{...pp,r:[t.x+.06,t.y-.06,t.z-.04]})}const q=io(u);C([.75*Math.sin(lerp(-.7,.9,q)),lerp(2.15,1.75,q),.1+lerp(1.15,1.5,q)*Math.cos(lerp(-.7,.9,q))],[0,1.38,.05],44,lerp(-.05,.05,u))},'l'],
// ...INTO A CLOUDY SOUP!   pull back, he picks it up
[@14+42,(f,u)=>{LAB([0,1,0],7);const k=.5*io(seg(f,@14+46,@15));const c=DRINK('bar',k,0,1,f*2,{at:[0,0,-1.15,.0],f:9,open:1,brow:.6,gy:-.7,nod:.1,l:'hip'});SWIM(c,f,3,.105,{p:{gy:1}});OR([.05,1.5,-.9],[2.6,.5,.35],[4.4,-.35,.2],io(u),46,.02)},'r'],
// AND DOWN IT GOES!   glug glug glug
[@15-1,(f,u)=>{LAB([0,1,0],7);const t=io(seg(f,@15+4,@15+16)),lv=1-seg(f,@15+14,@15e+16);const c=DRINK('bar',1,t,Math.max(.02,lv),f,{at:[0,0,-1.15,.0],f:9,open:lerp(.9,.05,t),brow:.5,l:'hip',bob:t>.8?.025*Math.sin(f*.9):0});if(f<@15+12)SWIM(c,f,3,.105,{mouth:1});OR([.05,1.62,-.85],[3.6,.75,.0],[2.9,-.55,.05],io(u),46,lerp(.04,-.04,u))},'l'],
// the slide down the throat
[@15e+16,(f,u)=>{ROOM('thr',[0,0,0],30,1.6,{d:[0,.6,.8],c:'#ffd8c8',h:1.5,g:'#e06a70',sky:0,L:[['#ffd0c0',60,[0,1,2]]]});const cv=ST.thr.cv,q0=.02+.62*seg(f,@15e+14,@16-6);const at=t=>cv.getPoint(clamp(t,0,1)).add(V(0,60,0));ST.thr.position.y=60;const A=at(q0),B=at(q0+.05);PL[0].position.copy(A).add(V(0,1.2,0));PL[0].intensity=26;for(let i=0;i<4;i++){const p=at(q0+.075+.022*i),t=at(q0+.09+.022*i),a=i*1.9+f*.05;const d=t.clone().sub(p).normalize();GRM(i,p.x+1.25*Math.cos(a),p.y-.9+.45*Math.sin(f*.3+i*2),p.z,0,{f:f+i*9,open:1,mouth:.8,l:'up',r:'up',gy:.4},.95);ch['g'+i].rotation.set(-.35,.4*Math.sin(f*.12+i),.35*Math.sin(f*.2+i));ch['g'+i].updateMatrixWorld()}C([A.x,A.y+.6,A.z],[B.x,B.y-.2,B.z],64,.25*Math.sin(f*.09))},'z'],
// WOOHOO! NEW HOUSE!   they land and look around
[@16-6,(f,u)=>{BEL();SEA(f);HSE(f,back(seg(f,@16+10,@16+18)));[[0,0,1.7,@16-6],[1,-1.5,1.3,@16-3],[2,1.5,1.35,@16-1],[3,-.7,.2,@16+3]].forEach(([i,x,z,h])=>{const t=(f-h)/9,y=t<1?6*(1-Math.min(1,Math.max(0,t))):.35*Math.abs(Math.sin((f-h)*.28));if(t<0)return;GRM(i,x,y,z,-x*.15,{f:f+i*7,open:1,mouth:talk('M',f)*.9+.1,l:'up',r:'up'},1.05)});dust((f-@16-3)/30,0,.1,1.7,.9,8);OR([0,1.2,.4],[8.2,-.55,.9],[7.2,.35,.5],io(u),52,lerp(-.04,.04,u))},'d'],
// DAY ONE! FINE!   jogging
[@17-4,(f,u)=>{ext('bea',[lerp(-2,2,u),0,1],10);SEA(f);const x=lerp(-3.2,-.05,u);obj('db1',1.35,0,-1.2,[0,-.1,0],1);put('bbe',x,0,1.2,PI/2-.35,{f:9,walk:f*.55,open:.9,brow:.5,turn:-.5,l:[-.3,1.15,.4+.15*Math.sin(f*.55)],r:[.3,1.15,.4-.15*Math.sin(f*.55)],bob:.09*Math.abs(Math.sin(f*.55))});C([lerp(-2.0,.8,io(u)),1.8,8.2],[lerp(-1.6,.55,io(u)),1.4,.6],50,lerp(-.03,.03,u))},'l'],
// DAY THREE! FINE!   ball on the finger
[@18-1,(f,u)=>{ext('bea',[0,0,1],9);SEA(f);obj('db3',1.2,0,-.6,[0,-.15,0],1);const b=Math.abs(Math.sin((f-@18)*.26));put('bbe',-.85,.10*(1-b),1.0,.12,{f:9,open:1,brow:.7,gy:.8,nod:-.2,l:'hip',r:[.40,1.85+.08*b,.2]});const q=rel('bbe',[.42,2.35+1.1*b,.22]);obj('bal',q.x,q.y,q.z,[f*.2,f*.1,0],1);OR([.1,1.75,.5],[8.2,-.45,.0],[7.8,.12,.2],io(u),50,.03)},'r'],
// DAY FIVE...   he stops
[@19-1,(f,u)=>{ext('bea',[0,0,1],9);SEA(f);obj('db5',1.45,0,-.5,[0,-.2,0],1);const t=seg(f,@19-2,@19+14);put('bbe',lerp(-2.0,-.35,t),0,1.1,lerp(PI/2-.3,.1,io(seg(f,@19+12,@19+20))),{f:9,walk:t<1?f*.4:null,open:1,brow:t<1?.4:.9,frown:t<1?0:1,turn:t<1?-.4:0,nod:.3*io(seg(f,@19+16,@19+22)),gy:t<1?0:-1,l:'down',r:'down'});obj('crb',-1.35,0,1.9,[0,.5,0],1);C([lerp(-.8,.5,io(u)),1.9,8.4],[lerp(-.1,.35,io(u)),1.4,.6],50,.03)},'l'],
// (stomach thunder)   the belly shakes, gulls and crab run
[@19e+2,(f,u)=>{ext('bea',[0,0,1],8);SEA(f);const s=Math.sin(f*2.1)*.03;obj('db5',1.45,0,-.5,[0,-.2,s],1);put('bbe',-.35+s,0,1.1,.1,{f:9,open:1,brow:1,frown:1,nod:.35,gy:-1,l:[-.11,.95,.28],r:[.11,.93,.28]});for(let i=0;i<3;i++)gul(i,[-2.4,2.3,-3.3][i]+(f-@19e)*[-.05,.05,.0][i],1.0+(f-@19e)*.14+i*.3,-2.4,i-1,f*1.6,1.1);const c=(f-@19e-4);obj('crb',-1.35-Math.max(0,c)*.13,0,1.9,[0,.2,.12*Math.sin(f*1.4)],1);OR(add([-.35,1.15,1.2],[0,s,0]),[3.4,-.4,.1],[2.7,.25,-.05],io(u),50,.05*Math.sin(f*1.7))},'z'],
// NOT FINE!   he sits down, stars around his head
[@20-2,(f,u)=>{ext('bea',[0,0,1],8);SEA(f);obj('db5',1.45,0,-.5,[0,-.2,0],1);const e=io(seg(f,@20-2,@20+6));put('bbe',-.35,lerp(0,-.55,e),1.1,.1,{f:9,sit:e>.5?1:0,open:.35,brow:-.1,sad:1,frown:1,tilt:.14*Math.sin(f*.16),l:[-.11,.98,.28],r:[.11,.96,.28]});const h=rel('bbe',[0,2.42,0]);STARS(f,h.x,h.y,h.z);dust((f-@20-5)/30,-.35,0,1.3,.9,9);obj('crb',-1.25,0,1.9,[0,.6,0],1);OR([.25,1.0,.8],[7.2,.3,.6],[6.8,-.15,.35],io(u),48,lerp(.04,-.03,u))},'r'],
// DAY TEN! THEY LOOK INSIDE!   bed -> the screen
[@21-6,(f,u)=>{CLI([0,1,0],8);BED(f,{});const k=io(seg(f,@21+16,@21+38));C([lerp(-1.8,1.7,k),lerp(2.4,2.1,k),lerp(5.0,4.3,k)],[lerp(-.7,2.1,k),lerp(1.35,1.9,k),lerp(-.6,-1.2,k)],lerp(52,46,k),lerp(.03,-.03,k))},'l'],
// AND THE GERMS ARE EVERYWHERE!   the party
[@22-1,(f,u)=>{BEL();SEA(f);PARTY(f);const k=io(u);OR([0,1.3,-.6],[9.4,.7,1.6],[8.0,-.4,.6],k,54,lerp(.04,-.03,u))},'z'],
// EXACTLY THE PROOF HE NEEDED!
[@23-1,(f,u)=>{CLI([0,1,0],8);BED(f,{ok:1});OR([-.5,1.6,-.6],[5.0,.55,.35],[4.4,-.25,.1],io(u),48,lerp(-.03,.03,u))},'r'],
// THERE'S ONE TINY PROBLEM!   in front of the door
[@24-3,(f,u)=>{KIT([5,1,.3],7);obj('dor',4.8,0,-.56,[0,0,0],1);put('bar',6.25,0,.35,-PI/2+1.15,{f:9,open:1,brow:.9,sad:.8,frown:1,gx:-.6*Math.abs(Math.sin(f*.12)),turn:.1,l:[-.1,1.05,.38],r:[.1,1.05,.38]});for(let i=0;i<3;i++){const q=((f*.04+i/3)%1),p=rel('bar',[-.24,2.0-.4*q,.2]);spr(p.x,p.y,p.z,.055,[.7,1.1,1.7],1-q*q,0)}const k=io(u);C([lerp(9.6,8.0,k),lerp(1.9,1.75,k),lerp(4.2,3.9,k)],[lerp(6.0,6.0,k),1.6,.3],46,lerp(.04,-.02,k))},'d'],
// NOW HE HAS TO TELL HIS WIFE!   from the inside: she cooks, the door behind her
[@25-1,(f,u)=>{KIT([0,1,-1],8);obj('dor',4.8,0,-.56,[0,f>@25+30?.05*Math.abs(Math.sin(f*.8)):0,0],1);put('adr',-.4,0,-1.75,PI-.5,{f,open:.8,brow:.3,l:'hip',r:[.36,1.24,.55+.05*Math.sin(f*.3)],turn:-.3});obj('pot',-.75,1.12,-2.95,[0,0,0],1);const k=io(u);C([lerp(-2.6,-.6,k),lerp(2.0,1.8,k),lerp(3.6,2.2,k)],[lerp(-.6,4.8,k),1.45,lerp(-1.7,.25,k)],54,lerp(-.03,.03,k))},'l'],
// (creeeak)   the door opens, she turns around
[@25e+2,(f,u)=>{KIT([2,1,0],8);const o=io(seg(f,@25e+3,@25e+20)),e=io(seg(f,@25e+12,@25e+20));obj('dor',4.8,0,-.56,[0,-1.5*o,0],1);put('bar',5.7,0,.35,-PI/2-.1,{f:9,open:1,brow:1,sad:.8,frown:1,l:[-.12,1.1,.36],r:[.12,1.1,.36],tilt:.08});put('adr',2.5,0,-.75,lerp(PI-.5,PI/2-.35,e),{f:9,open:1,brow:-.3*e,angry:.7*e,frown:1,l:'hip',r:[.36,1.35,.42]});HELD('lad','adr',[.38,1.5,.50],[0,0,-.1],1);const k=io(u);C([lerp(-2.4,-1.4,k),lerp(2.1,2.0,k),lerp(2.6,1.9,k)],[4.6,1.45,lerp(-.55,-.4,k)],50,lerp(.03,-.03,k))},'r'],
// AND SHE GIVES HIM...   finger on the calendar
[@26-1,(f,u)=>{KIT([0,1,-1],8);obj('cal',1.45,2.5,-3.42,[0,0,0],1);obj('dor',4.8,0,-.56,[0,0,0],1);put('adr',2.62,0,-2.45,-.35,{f:9,open:.95,brow:-.2,angry:.7,frown:1,r:'hip',l:[-.52,1.8,-.2],turn:-.45});put('bar',.25,0,-1.9,.75,{f:9,open:1,brow:.9,sad:.6,l:'chin',r:'down',turn:.4,gy:.5});OR([1.42,1.75,-2.5],[7.0,.45,.2],[6.2,-.2,.1],io(u),48,lerp(-.03,.03,u))},'l'],
// TILL THE WEEKEND!   zoom on the circle
[@26+34,(f,u)=>{KIT([0,1,-1],8);obj('cal',1.45,2.5,-3.42,[0,0,0],1);obj('dor',4.8,0,-.56,[0,0,0],1);const t=.05*Math.abs(Math.sin(f*.6));put('adr',2.62,0,-2.45,-.35,{f:9,open:.95,brow:-.2,angry:.7,frown:1,r:'hip',l:[-.52-t,1.83,-.2],turn:-.45});put('bar',.05,0,-2.1,.9,{f:9,open:1,brow:.8,l:'down',r:'down',nod:.25*Math.abs(Math.sin((f-@26)*.35))});C([lerp(1.2,1.75,io(u)),lerp(2.0,2.3,io(u)),lerp(2.6,1.0,io(u))],[lerp(1.5,1.85,io(u)),lerp(2.1,2.42,io(u)),-3.2],46,lerp(.04,-.02,u))},'z'],
// SO HE TAKES THE PILLS!
[@27-3,(f,u)=>{KIT([0,1,0],8);const k=io(seg(f,@27+4,@27+20)),t=seg(f,@27+20,@27+27);put('bar',0,0,.4,0,{f:9,open:lerp(1,.3,t),brow:.5,l:'hip',r:L3([.36,1.3,.5],[.08,1.55,.48],k),nod:-.2*t});if(t<.6)for(let i=0;i<2;i++)HELD('pil'+i,'bar',L3([.36+i*.09-.04,1.45,.56],[.07+i*.05,1.58,.52],k),[0,0,.9-i*1.5],.19);put('adr',-1.5,0,-.2,.55,{f:9,open:.8,brow:-.1,angry:.3,l:'fold',r:'fold'});OR([-.25,1.6,.3],[5.4,.5,.1],[3.7,-.2,.0],io(u),46,.02,[-.15,1.55,.35])},'l'],
// UH OH...   they look up
[@28-6,(f,u)=>{BEL();SEA(f);const m=talk('M',f);HSE(f,1);[[0,0,1.6],[1,-1.45,1.1],[2,1.45,1.1],[3,-.75,-.4],[4,.9,-.5]].forEach(([i,x,z],j)=>GRM(i,x,0,z,-x*.12,{f:9,open:1,gy:1,nod:-.42,mouth:m*.8,frown:1,l:'head',r:'head',bob:.02*Math.sin(f*1.5+j)},1.0));for(let i=0;i<4;i++){const y=9.5-(f-@28)*.10-i*1.1;obj('pil'+i,-1.8+i*1.25,y,-.4+.5*(i%2),[.3+f*.05,i,.4+f*.07],1.25)}C([lerp(-1.0,.7,io(u)),lerp(4.4,3.4,io(u)),lerp(7.4,6.6,io(u))],[0,lerp(1.3,1.9,io(u)),.2],54,lerp(.03,-.04,u))},'z'],
// pop pop pop
[@28e+4,(f,u)=>{BEL();SEA(f);HSE(f,1);const t0=@28e+6;[[0,0,1.6],[1,-1.45,1.1],[2,1.45,1.1],[3,-.75,-.4],[4,.9,-.5]].forEach(([i,x,z],j)=>{const h=t0+j*3.6+1,a=seg(f,h-4,h);if(f<h)GRM(i,x,0,z,-x*.12,{f:9,open:1,gy:1,nod:-.3,mouth:.7,l:'up',r:'up',bob:.03*Math.sin(f*1.7+j)},1.0);else POP((f-h)/30,x,.8,z,1.3);const y=lerp(7,.8,a);if(f<h&&a>0)obj('pil'+j,x,y+.6,z,[.3+f*.1,j,.4+f*.12],1.1);else if(f>=h){const q=(f-h)/30;obj('pil'+j,x+(j%2?1:-1)*2.0*q,Math.max(.3,.9+3.2*q-7*q*q),z+1.2*q,[f*.15,j,f*.2],1.1)}});OR([0,1.2,.4],[8.4,.35,.6],[7.4,-.2,.4],io(u),52,.03,add([0,1.2,.4],sh(f,t0,.05)))},'r'],
// AND HE WAS RIGHT!   the experts stop laughing
[@29-2,(f,u)=>{HAL([-1,1,1.4],8);AUD(f,0);const k=io(u);C([lerp(1.4,-1.6,k),1.9,lerp(-3.3,-2.6,k)],[lerp(.2,-1.2,k),1.4,1.8],50,lerp(.04,-.03,k))},'l'],
// TODAY PILLS CAN CURE...   the kettle man is happy now
[@30-1,(f,u)=>{ext('bea',[0,0,1],9);SEA(f);put('sth',0,-.10,.35,0,{f,sit:1,open:.8,brow:.6,l:[-.42,1.05,.3],r:[.26,1.36,.52],bob:.03*Math.sin(f*.3)});HELD('ice','sth',[.26,1.46,.62],[-.15,0,0],1);DCH();obj('crb',1.4,0,1.5,[0,-.4,0],1);gul(0,-5+4*u,7,-5,1.2,f,1.3);const k=io(u);OR([0,1.2,.3],[7.6,-.6,1.2],[5.0,.2,.2],k,50,lerp(-.03,.03,u))},'d'],
// ...MOST OF THOSE ULCERS!   everybody dances
[@30+38,(f,u)=>{ext('bea',[0,0,1],10);SEA(f);[['x0',-1.6,.2],['sth',-.1,1.0],['x4',1.45,.2]].forEach(([n,x,z],i)=>put(n,x,.14*Math.abs(Math.sin(f*.32+i)),z,.35*Math.sin(f*.16+i),{f:9+i,open:.9,brow:.7,mouth:.45,l:Math.sin(f*.16+i)>0?'up':'hip',r:Math.sin(f*.16+i)>0?'hip':'up',tilt:.12*Math.sin(f*.32+i)}));const k=io(u);C([lerp(1.7,-1.0,k),lerp(1.5,2.0,k),7.8],[lerp(.2,-.1,k),1.4,.4],52,lerp(.03,-.03,k))},'l'],
// AND IN 2005...   crane down in the great hall
[@31-2,(f,u)=>{NOB([0,1,0],14);STG(f,0);CROWD(f);const k=io(u);C([lerp(5.4,2.6,k),lerp(6.6,4.1,k),lerp(11.5,7.2,k)],[lerp(0,-.1,k),lerp(3.6,2.1,k),-5],54,lerp(.03,-.02,k))},'d'],
// THE MAN THEY LAUGHED AT...   the experts clap very politely
[@31+34,(f,u)=>{NOB([0,1,2.4],9);CROWD(f);const k=io(u);C([lerp(-2.6,1.6,k),lerp(1.7,1.8,k),lerp(-1.3,-1.6,k)],[lerp(-1.7,.6,k),1.5,2.6],52,lerp(-.03,.03,k))},'l'],
// WINS THE NOBEL PRIZE!   medal up, confetti
[@31+66,(f,u)=>{NOB([0,1,-4],9);STG(f,1);if(f>@31e-6)CONF(f,0,1.2,-3.4,2.4);OR([0,2.2,-4.1],[8.0,-.45,.1],[7.0,.25,.05],io(u),48,lerp(.03,-.03,u))},'r'],
// the waiter brings... soup
[@32-34,(f,u)=>{NOB([0,1,3],9);TABLE(f,0);const t=io(seg(f,@32-36,@32-20));put('wai',lerp(-4.0,-2.35,t),0,3.0,lerp(PI/2,1.2,t),{f:9,walk:t<1?f*.45:null,open:.8,brow:.4,l:'hip',r:[.42,1.42,.42]});HELD('try','wai',[.42,1.54,.50],[0,0,0],.8);HELD('bwl3','wai',[.42,1.57,.50],[0,0,0],.9);const k=io(u);C([lerp(-2.4,-.8,k),lerp(2.2,2.0,k),lerp(10.4,9.8,k)],[lerp(-1.4,-.65,k),1.45,2.6],50,lerp(.03,-.02,k))},'l'],
// a germ waves out of the soup.   ...NO, THANK YOU!
[@32-8,(f,u)=>{NOB([0,1,3],8);const e=f>@32-1?1:0,m=talk('E',f);TABLE(f,e,m);const k=io(seg(f,@32-8,@32+4));if(f<@NF-1)GRM(0,0,1.10+.10*back(seg(f,@32-7,@32-2)),3.62,0,{f,open:1,mouth:.6,l:'wave',r:'wave'},.36);C([lerp(.35,-.3,io(u)),lerp(1.55,2.0,k),lerp(5.6,9.3,k)],[0,lerp(1.28,1.45,k),3.0],lerp(40,50,k),lerp(.04,-.02,u))},'z'],
];
