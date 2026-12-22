// ---------------- Cher Ami helpers
const hg=FR.hgt,G2=FR.A2;
const pp=(n,x,z,ry,p)=>put(n,x,hg(x,z),z,ry,p);
const SK={R:[[1.5,.46,.14],[.62,.24,.42],[.07,.13,.52],[.015,.045,.29],[.8,.55,.8],.9,'#4a4478',50,520,[-.72,.42,.60],'#ffb27a',4.2,'#7f9cff','#4c4048',2.3,.6],
S:[[1.6,.70,.2],[1.05,.42,.34],[.22,.32,.72],[.04,.12,.48],[1.05,.8,.75],0,'#a8687a',90,760,[-.62,.40,.66],'#ffb060',5.6,'#7a98ff','#7a4a34',1.25,.55]};
const FW=(foc=[0,0,0],rg=12,m='R')=>{const q=SK[m];ST.front.visible=sky.visible=true;sc.background=null;const U=skyM.uniforms;U.c0.value.set(...q[0]);U.c1.value.set(...q[1]);U.c2.value.set(...q[2]);U.c3.value.set(...q[3]);U.cl.value.set(...q[4]);U.sr.value=q[5];U.st.value=0;const d=V(...q[9]).normalize();U.sd.value=m==='R'?V(.5,.06,-.85).normalize():V(-.45,.08,-.88).normalize();sc.fog.color.set(q[6]);sc.fog.near=q[7];sc.fog.far=q[8];mood(d,q[10],q[11],q[12],q[13],q[14],q[15],1.0,foc,rg);if(m==='R'){lamp(0,'#ff9a40',7,[-1.08,1.63,-2.9]);lamp(1,'#ff9a40',7,[2.62,1.63,-2.95])}};
// pigeon: n prop, pos, yaw, flap phase, amp, fold, pitch, roll, scale
const pg=(n,x,y,z,ry,ph,amp=1,fold=0,pit=0,rol=0,s=.5)=>{const g=obj(n,x,y,z,[0,0,0],s);if(fold)pit-=.32;g.rotation.set(pit,ry,rol,'YXZ');g.lg.rotation.x=fold?-pit:.9;g.flap(ph,amp,fold);return g};
const fth=(t,x,y,z,s=1,n=24)=>{if(t<0)return;for(let i=0;i<n;i++){const m=P.fth[i];const a=h1(i,3)*6.283,v=(.6+h1(i,4))*s;m.visible=t<3;m.position.set(x+Math.cos(a)*v*(1-Math.exp(-t*5))+.3*Math.sin(t*3+i)*t,y+(h1(i,5)-.3)*v*(1-Math.exp(-t*5))-t*.55*s,z+Math.sin(a)*v*(1-Math.exp(-t*5)));m.rotation.set(t*4+i,t*3*h1(i,6),t*5);m.scale.setScalar(s*1.2)}};
const flak=(t,x,y,z,s=1)=>{if(t<0)return;airb(t,x,y,z,s*.7,10,7);puffs(t,x,y,z,s*1.1,10,4,[0,.2,0],[.26,.25,.25])};
const muz=(t,x,y,z,s=1)=>{if(t<0||t>1.4)return;boom(t*1.6,x,y,z,s*.5,16,3);puffs(t,x,y,z,s*1.5,10,5,[-1,.3,0],[.8,.76,.7])};
const sh=(f,t0,a=.06)=>S3(f,shk((f-t0)/30,a));
const wing=f=>f*1.15;
const POS={sA:[-1.5,-1.3,.25],sB:[1.6,-1.5,-.25],sC:[-2.9,-2.4,.4],sD:[3.0,-2.5,-.4]};
const soldiers=(f,o={})=>{for(const n in POS){if(o.skip&&o.skip.includes(n))continue;const[x,z,r]=POS[n],i=n.charCodeAt(1);pp(n,x,z,r,{f:f+i*9,open:o.open??.85,brow:o.brow??.4,sad:o.sad??.5,frown:o.happy?0:1,mouth:o.m?o.m*(.7+.3*Math.sin(f*.5+i)):0,l:o.up&&i%2?'up':'down',r:o.up&&!(i%2)?'up':(i%2?'hip':'down'),gy:o.gy??0,bob:o.up?.07*Math.abs(Math.sin(f*.35+i)):0})}};
const WH=(f,o={},x=0,z=-.2,ry=0)=>pp('wh',x,z,ry,{f,open:.9,brow:.5,sad:.4,frown:1,mouth:0,l:'hip',r:'down',...o});
const ridge=(f)=>{[['g1',.75,-23.2],['g2',2,-22.4],['g3',3.2,-23.4]].forEach(([n,x,z],i)=>{pp(n,x,z,.12*(1-i),{f:f+i*13,open:.6,angry:1,brow:-.3,frown:1,mouth:0,l:[-.12,1.22,.45],r:[.24,1.02,.36]});const p=rel(n,[.05,1.14,.46]);obj('rf'+(i+1),p.x,p.y,p.z,[-.9,ch[n].rotation.y-1.2,0])})};
const FG=(x,z,ry=0,s=1)=>obj('fg',x,hg(x,z)-.05,z,[0,ry,0],s);
const WR=(x,z,ry=0,s=1)=>obj('wire',x,hg(x,z)-.1,z,[0,ry,0],s);
const TBL=1.045;
const stand=(n,x,z,y,ry,s)=>pg(n,x,y+.29*s,z,ry,0,0,1,0,0,s);
const inhand=(n,who,ry,s=.5,dy=0)=>{const b=rel(who,[0,1.27+dy,.52]);return pg(n,b.x,b.y+.29*s-.02,b.z,ch[who].rotation.y+ry,0,0,1,0,0,s)};
const HOLD={l:[-.13,1.22,.5],r:[.13,1.22,.5]};
const LAB=(cs=1)=>{inn('lab');mood(V(-.5,.6,.75).normalize(),'#ffb878',2.6,'#8fa4ff','#6a4430',.95,.4,1.0,[0,0,-1.5],10);lamp(0,'#ffae58',16,[3.2,2.3,-1.4]);lamp(1,'#ff9f50',18,[-4,3.4,.6]);A.board.visible=false;obj('dna',-.3,3.35,-4.8);obj('smith',3.2,4.4,-4.88,[0,0,0],.8);if(cs){obj('case',-2.6,0,-2.7);stand('pc',-2.6,-2.7,1.165,.9,.85);obj('label',-2.6,.75,-2.13,[0,0,0],.95)}obj('tubes',2.1,1.4,-1.35)};
const guns=(f,fire=[])=>{G2.guns.forEach((g,i)=>{const t=fire[i]!=null?(f-fire[i])/30:-1;g.position.x=84+i*7+(t>0&&t<.5?.25*Math.exp(-t*8):0);if(t>=0){const m=FR_muz(g);muz(t,m.x,m.y,m.z,1.2)}})};
const FR_muz=g=>{g.updateMatrixWorld();return V(...g.muzzle).applyMatrix4(g.matrixWorld)};
const crew0=f=>{put('ar2',90.5,0,-.2,-1.2,{f,open:.6,brow:.6,sad:.5,mouth:.2,l:'ear',r:'ear'});put('ar1',83.6,0,-1.6,-1.0,{f:f+7,open:.6,brow:.6,mouth:.25,l:'ear',r:'ear'});put('offi',88,0,3.2,-.9,{f,open:.85,brow:-.1,mouth:0,l:'fold',r:'fold',nod:-.05})};
const camp=(f,x=-92,z=2)=>FW([x,0,z],10,'S');
const crew=f=>{put('ar2',92.2,hg(92.2,-1.1),-1.1,-1.2,{f,open:.5,brow:.4,frown:1,l:'ear',r:'ear'});put('ar1',86,hg(86,-2.6),-2.6,-1.0,{f:f+7,open:.5,brow:.4,frown:1,l:'ear',r:'ear'})};
const SH=[
[0,(f,u)=>{FW([0,20,-6],10,'S');const z=lerp(-5.2,-3.7,u),hit=22,t=(f-hit)/30;const r=t>0?.9*Math.sin(Math.min(t,1)*PI*1.4):.12*Math.sin(f*.3);pg('pg',.1*Math.sin(f*.1)+.25*u,28+(t>0?-.5*t*t:0),z,-.65,wing(f),1,0,-.12,r,1.15);flak((f-6)/30,-1.7,29.5,-8,1.3);flak((f-hit+2)/30,1.0,28.7,z-1.0,1.0);fth(t,.1,28,z+.2,.9);C(add([1.0,27.55,-.2],sh(f,hit,.08)),[0,28.2,-5],54,.06)}],
[34,(f,u)=>{FW([0,20,-4],10,'S');const X=lerp(-1.0,1.2,u),t=(f-28)/30;pg('pg',X,28-.8*Math.sin(u*PI*.8),-4,PI/2-.3,wing(f)*1.4,1.1,0,.25,1.3*Math.sin(u*PI*1.5),1.15);fth(t,-.6,28,-3.9,.9);flak((f-48)/30,-2.6,29,-8,1.3);C(add([X-.7,28.5,-.9],sh(f,48,.05)),[X,27.75,-4],52,-.08)}],
// lost a leg
[62,(f,u)=>{camp(f,-100,7);pp('doc',-100.55,7.0,.3,{f,open:.9,brow:.7,sad:.9,frown:1,l:'hip',r:[.42,1.2,.5],gx:.3,gy:-.6,nod:.18});stand('pw',-99.75,7.95,TBL,.95+.12*Math.sin(f*.1),.95);C(L3([-99.0,1.5,10.7],[-99.1,1.42,10.3],u),[-99.95,1.5,7.6],46,.03)}],
// saved 194 soldiers
[95,(f,u)=>{FW([0,0,0],9);soldiers(f,{up:1,m:.75,brow:.9,open:1,happy:1});WH(f,{open:1,brow:.8,sad:0,frown:0,mouth:.55,l:'hip',r:'hip'});FG(-.9,2.4,.1);C(L3([.5,1.0,5.6],[.35,1.1,5.1],u),[0,1.75,-1],58,-.03)}],
[136,(f,u)=>{FW([0,0,0],9);soldiers(f,{up:1,m:.6,brow:.9,open:1,happy:1});WH(f,{sad:0,frown:0});PAN([-2.7,1.65,1.9],[-2.5,1.62,-2.2],[-1.2,1.65,2.3],[-1.35,1.6,-1.2],u,50)}],
// or so the legend goes: museum
[192,(f,u)=>{LAB();C(L3([-1.6,2.1,.2],[-1.75,2.02,-.2],u),[-2.6,1.55,-2.7],50,.03)}],
// Whittlesey trapped in a forest
[238,(f,u)=>{FW([0,0,-4],16);soldiers(f);WH(f);smoke(f,-7,0,-7,1.3,9);WR(.9,6.6,.15,1.15);C(L3([1.4,3.9,10.6],[.9,2.9,9.0],io(u)),[0,2.9,-6],60)}],
[272,(f,u)=>{FW([0,0,0],8);soldiers(f,{skip:['sB']});const s=Math.sin((f-272)*.11);WH(f,{open:1,brow:.8,sad:.7,turn:.45*s,gx:.5*s});C(L3([.75,1.15,3.1],[.65,1.2,2.8],u),[0,1.62,-.4],52,.04)}],
[300,(f,u)=>{FW([0,0,0],8);soldiers(f,{gy:.3,sad:.9});WH(f,{gx:-.6,turn:-.3});FG(-1.1,1.4,.1,.8);PAN([.2,1.6,2.9],[0,1.6,-.3],[-1.1,1.55,2.1],[-1.6,1.58,-1.4],seg(f,304,322),50)}],
// Germans all around them
[326,(f,u)=>{FW([2,5,-22],8);ridge(f);const h=hg(2,-22);C(L3([2.5,h+.1,-16.2],[2.4,h+.2,-16.7],u),[2,h+1.9,-22.6],54,-.06)}],
[358,(f,u)=>{FW([0,0,0],8);soldiers(f,{gy:.8,brow:1,sad:1,open:1});WH(f,{open:1,brow:1,sad:.8,gy:.8,nod:-.18});FG(.9,1.6,-.1,.85);C(L3([1.5,.95,3.0],[1.4,.98,2.7],u),[.7,1.75,-.9],56,.05)}],
// shells start falling
[390,(f,u)=>{FW([0,0,-2],10);const t=(f-396)/30;soldiers(f,{brow:1,sad:1,open:1,m:t>0?.8:0});WH(f,{open:1,brow:1,sad:.8,mouth:t>0?.8:0});boom(t,-2.2,hg(-2,-6),-6.2,2.6,64,2);debris(t,-2.2,.3,-5.6,4);if(t>0)lamp(2,'#ff7a20',90*Math.exp(-t*3),[-2,2.2,-5]);smoke(f,-6.5,0,-6,1.5,8);C(add(L3([.6,1.3,5.2],[.5,1.3,4.9],u),sh(f,397,.12)),[-.3,1.95,-2],58,-.05)}],
[414,(f,u)=>{FW([0,0,-2],10);const t=(f-416)/30;soldiers(f,{brow:1,sad:1,open:1,m:.9});boom(t,3.0,hg(3,-6),-6,2.3,60,5);debris(t,3,.3,-5.4,3.6);if(t>0)lamp(2,'#ff7a20',90*Math.exp(-t*3),[3,2.2,-5]);smoke(f,-3,0,-6.2,1.7,10);C(add(L3([2.4,1.5,2.4],[2.35,1.5,2.2],u),sh(f,417,.1)),[1.9,1.65,-1.8],54,.06)}],
// Sir! Those are OUR shells!
[434,(f,u)=>{FW([-1,0,0],8);const m=talk('S',f);soldiers(f,{skip:['sA'],brow:.9,sad:.9});pp('sA',-1.5,-.9,.25,{f,open:1,brow:1,sad:.6,frown:1,mouth:m,nod:-.12*m,l:'hip',r:[.55,1.62,.36]});smoke(f,-5,0,-6,1.6,12);smoke(f,3,0,-6,1.5,10,3);C(L3([-.75,1.4,1.95],[-.8,1.42,1.75],u),[-1.35,1.68,-.9],50,.04)}],
[468,(f,u)=>{FW([0,0,0],8);const m=talk('S',f);soldiers(f,{skip:['sA','sC'],brow:.9,sad:.9});pp('sA',-1.35,-.5,.75,{f,open:1,brow:1,sad:.5,frown:1,mouth:m,l:'hip',r:'hip',gx:.4});WH(f,{open:1,brow:1,sad:.8,mouth:f>488?.6:0,gx:-.5,turn:-.25},0,-.2,-.25);smoke(f,3,0,-6,1.6,12);PAN([-.9,1.6,2.3],[-1.3,1.62,-.5],[.45,1.6,2.6],[.05,1.62,-.3],seg(f,470,490),50)}],
// Yep! Their own army is bombing them: muzzle into the lens
[501,(f,u)=>{FW([90,0,-1],10,'S');crew(f);guns(f,[null,516,null]);C(add(L3([86.3,1.55,-.7],[86.45,1.5,-.85],u),sh(f,517,.1)),[91.3,1.65,-2.1],56,-.05)}],
[532,(f,u)=>{FW([90,0,0],12,'S');crew(f);guns(f,[552,534,562]);put('offi',88.3,hg(88.3,1.6),1.6,-.25,{f,open:.6,brow:-.1,mouth:0,l:'hip',r:'hip',nod:-.06,tilt:.06});C(add(L3([87.6,1.25,5.3],[87.7,1.25,5.0],u),sh(f,553,.05)),[88.7,1.75,-.5],56,.04)}],
// For heaven's sake, stop it!
[580,(f,u)=>{FW([0,0,0],8);const m=talk('W',f);soldiers(f,{brow:.9,sad:1});WH(f,{open:1,brow:.8,angry:.6,mouth:m,nod:-.14*m,gy:.4,l:'hip',r:'down'});const t=(f-604)/30;boom(t,-3.6,.2,-7,2.0,40,9);smoke(f,3.5,0,-6,1.6,10);C(add(L3([-.6,1.2,2.25],[-.5,1.25,2.0],u),sh(f,605,.05)),[0,1.7,-.3],54,-.05)}],
// so he writes a note
[634,(f,u)=>{FW([0,0,0],6);soldiers(f,{brow:.6});WH(f,{open:.8,brow:.2,angry:.4,gy:-.7,nod:.16,l:[-.16,1.18,.48],r:[.12+.05*Math.sin(f*1.1),1.24,.55]});const p=rel('wh',[-.02,1.17,.58]);obj('note',p.x,p.y+.1,p.z+.05,[-.95,0,.04],.42);C(L3([.35,2.35,2.1],[.3,2.3,1.9],u),[0,1.5,.1],48,.03)}],
[650,(f,u)=>{FW([0,0,0],6);obj('note',0,1.6,.6,[0,0,.02*Math.sin(f*.2)],1.1);soldiers(f);C(L3([.12,1.5,3.0],[.08,1.48,2.8],u),[0,1.36,.6],50,.03)}],
// and grabs a pigeon
[668,(f,u)=>{FW([1,0,0],8);const t=io(seg(f,670,682));obj('bask',1.75,hg(1.75,.75),.75,[0,.2,0],1.15);if(f<760)stand('pg',1.75,.75,hg(1.75,.75)+.08,-.6,.6);WH(f,{brow:.4,sad:.1},-.35,-.6,.4);pp('om',.75,-.1,.1,{f,open:.9,brow:.6,sad:.1,l:L3([-.33,.62,.06],HOLD.l,t),r:L3([.33,.62,.06],HOLD.r,t),gy:-.4});const b=rel('om',[0,1.27,.52]);pg('pg2',lerp(1.7,b.x,t),lerp(.75,b.y+.14,t),lerp(.75,b.z,t),1.1,0,0,1,0,0,.6);C(L3([1.0,1.35,3.7],[.95,1.4,3.3],u),[.55,1.45,-.1],52,-.03)}],
// BOOM - it flies away without the note
[700,(f,u)=>{FW([0,0,-1],9);const t=(f-703)/30,j=Math.max(0,t);soldiers(f,{skip:['sB'],brow:1,sad:1,open:1,m:.8});boom(t,-1.6,.2,-5.6,2.7,64,3);debris(t,-1.6,.3,-5.2,4);if(t>0)lamp(2,'#ff7a20',110*Math.exp(-t*3),[-1.5,2.4,-4.4]);pp('om',.55,-.1,0,{f,open:1,brow:1,sad:.9,mouth:t>0?.9:0,l:t>.1?[-.45,1.5,.35]:HOLD.l,r:t>.1?[.45,1.5,.35]:HOLD.r,nod:-.1});const b=rel('om',[0,1.41,.52]);pg('pg2',b.x+j*.8,b.y+j*1.9,b.z+j*.8,.8,wing(f)*1.6,t>0?1:0,t>0?0:1,t>0?-.5:0,0,.6);fth(t,b.x,b.y,b.z,.4,10);C(add(L3([.3,1.35,3.6],[.3,1.4,3.4],u),sh(f,704,.13)),[.4,1.85,-.4],56,.05)}],
[726,(f,u)=>{FW([0,20,-6],10);pg('pg2',lerp(-.7,.7,u),lerp(17.5,18.7,u),-5,PI/2-.35,wing(f)*1.4,1,0,-.35,.1*Math.sin(f*.3),1.1);C(L3([-.4,17.1,-1.3],[-.1,17.3,-1.5],u),[lerp(-.4,.4,u),18.2,-5],54,-.06)}],
[752,(f,u)=>{FW([0,0,0],7);soldiers(f,{gy:.8,sad:.6});WH(f,{open:1,brow:1,sad:.7,gy:lerp(.9,0,seg(f,762,768)),nod:-.12,gx:.2,l:'hip',r:[.36,1.5,.5]});const p=rel('wh',[.37,1.74,.54]);obj('note',p.x,p.y,p.z,[0,.1,.05*Math.sin(f*.25)],.42);C(L3([.5,1.35,2.6],[.45,1.38,2.35],u),[.12,1.66,-.1],50,.03)}],
// Hey! You forgot the note!
[777,(f,u)=>{FW([0,0,0],8);const m=talk('W',f);soldiers(f,{gy:.8,brow:.9});WH(f,{open:1,brow:.8,angry:.5,mouth:m,nod:-.25,gy:.9,l:[-.42,1.75,.3],r:[.46,2.0+.08*Math.sin(f*.8),.3]});const p=rel('wh',[.47,2.22+.08*Math.sin(f*.8),.34]);obj('note',p.x,p.y,p.z,[0,.05,.12*Math.sin(f*.8)],.36);pp('om',1.25,-.3,-.35,{f,open:1,brow:.9,sad:1,frown:1,gy:.8,l:'down',r:'down'});C(L3([.6,.9,3.3],[.55,.95,3.05],u),[.35,1.78,-.2],56,-.04)}],
// one bird left... Cher Ami
[821,(f,u)=>{FW([2,0,0],6);const y=hg(1.75,.75);obj('bask',1.75,y,.75,[0,.2,0],1.3);stand('pg',1.75,.75,y+.08,.35+.35*Math.sin((f-821)*.12),.95);lamp(2,'#ffb060',5,[2.3,1.5,1.9]);C(L3([1.35,1.55,2.75],[1.42,1.35,2.45],io(u)),[1.75,y+.5,.75],46,.03)}],
[852,(f,u)=>{FW([1,0,0],7);soldiers(f,{skip:['sB'],brow:.5});pp('om',1.0,-.2,-.05,{f,open:1,brow:.7,sad:.2,l:[-.15,1.05,.5],r:[.15,1.05,.5],gy:-.4,nod:.06});inhand('pg','om',.95,.72,-.18);WH(f,{brow:.6,sad:.1,frown:0,gx:.7,turn:.35},-.3,-.6,.3);C(L3([1.0,1.45,2.6],[.95,1.48,2.35],u),[.75,1.62,-.1],50,-.03)}],
// BANG! She's hit! And she keeps flying
[880,(f,u)=>{FW([2,5,-22],8);const h=hg(2,-23);pp('g2',2,-23,1.0,{f,open:.7,angry:1,brow:-.4,frown:1,l:[-.05,1.62,.66],r:[.2,1.5,.36],gy:.6,nod:-.12});const p=rel('g2',[.06,1.66,.55]);obj('rf2',p.x,p.y,p.z,[-.28,1.0,0]);const q=rel('g2',[.06,2.0,1.75]);muz((f-884)/30,q.x,q.y,q.z,.5);if(f>883)lamp(2,'#ffa040',50*Math.exp(-(f-884)/5),[q.x,q.y,q.z]);C(add(L3([3.4,h+1.0,-19.6],[3.35,h+1.02,-19.8],u),sh(f,884,.07)),[2.2,h+1.8,-22.6],52,.06)}],
[897,(f,u)=>{FW([0,20,-8],10,'S');const hit=900,t=(f-hit)/30,X=lerp(-.8,.8,u);pg('pg',X,28-(t>0?.7*Math.sin(Math.min(t,.6)*5):0),-8,PI/2-.3,t<0?wing(f)*1.4:f*.6,t<0?1:.6,0,t>0?.5*Math.sin(t*6):-.1,t>0?1.5*Math.sin(t*4):0,1.15);fth(t,X,28,-7.8,.9);puffs(t,X,28,-8.2,.7,8,2,[0,.1,0],[1.0,.85,.75]);C(add([X-.6,28.3,-4.7],sh(f,hit,.08)),[X,27.8,-8],52,-.07)}],
[918,(f,u)=>{FW([0,20,-8],10,'S');const X=lerp(-1.4,.9,u);pg('pg',X*.5,lerp(27.4,28.6,io(u)),lerp(-9,-7.2,u),.55,wing(f)*1.3,1.05,0,-.25,.15*Math.sin(f*.2),1.2);C(L3([.9,27.0,-4.2],[.8,27.2,-4.3],u),[0,28.2,-8],54,.07)}],
[938,(f,u)=>{FW([0,20,-10],10,'S');const X=lerp(-3,3,u);pg('pg',X,29,-10,PI/2+.12,wing(f)*1.3,1,0,-.08,.1*Math.sin(f*.3),1.15);C([X-1.3,28.55,-6.4],[X+.2,28.95,-10],50,-.03)}],
[958,(f,u)=>{FW([-34,10,-12],34,'S');const X=lerp(-24,-38,u);pg('pg',X,33,-12,-PI/2-.25,wing(f)*1.3,1,0,-.02,.12*Math.sin(f*.12),1.7);C(L3([X+5.2,35.4,-6.6],[X+4.8,35.1,-6.9],u),[X-1.6,31.9,-13.4],60,.05)}],
// home + shelling stops
[1000,(f,u)=>{camp(f,-90,0);const t=io(seg(f,1000,1014));pg('pw',lerp(-88.8,-89.7,t),lerp(3.6,1.98+.29*.95,t),lerp(1.0,-1.5,t),PI-.4+1.2*t,f>1014?0:wing(f)*1.3,f>1014?0:1,f>1014?1:0,-.2*(1-t),0,.95);put('ar1',-88.35,hg(-88.35,-.6),-.6,-.75,{f,open:1,brow:1,sad:.5,mouth:f>1010?.7:0,l:'down',r:'hip',gx:-.5});C(L3([-88.7,1.6,4.6],[-88.8,1.65,4.2],u),[-89.75,2.2,-1.2],58,.03)}],
[1024,(f,u)=>{FW([0,0,0],8);soldiers(f,{gy:.3,brow:.7,sad:.1,happy:1,m:.4});WH(f,{open:1,brow:.8,sad:0,frown:0,gy:.5,mouth:f>1036?.45:0});smoke(f,3.5,0,-6.5,1.3,8);PAN([-1.0,1.5,2.6],[-1.4,1.62,-1.2],[.5,1.45,2.9],[.05,1.65,-.3],seg(f,1030,1046),54)}],
// tiny wooden leg
[1056,(f,u)=>{camp(f,-100,7);const x=-100.35;pp('sA',x,6.95,.2,{f,open:.8,brow:.4,l:[-.1,1.24,.52],r:[.18+.06*Math.sin(f*.8),1.32,.52],gy:-.6,nod:.15});const a=rel('sA',[-.06,1.32,.6]),b=rel('sA',[.18+.06*Math.sin(f*.8),1.38,.6]);obj('wleg',a.x,a.y,a.z,[0,0,1.2],1);obj('knife',b.x,b.y,b.z,[0,-1.0,.2],1);for(let i=0;i<7;i++){const q=((f*.06+i/7)%1);spr(a.x+.1+.2*q*h1(i,2),a.y-q*.3,a.z+.05,.05,[1.4,.95,.5],1-q,i)}pp('sB',-99.05,6.75,-.35,{f,open:.9,brow:.5,l:'hip',r:'down',gx:-.5,gy:-.4});stand('pw',-99.6,7.95,TBL,-.5,.8);C(L3([-99.6,1.6,10.6],[-99.65,1.55,10.2],u),[-99.85,1.6,7.2],50,-.03)}],
[1094,(f,u)=>{camp(f,-100,7);const s=.03*Math.abs(Math.sin(f*.3));stand('pwood',-99.85,8.0,TBL+s,.75+.3*Math.sin((f-1094)*.1),.85);pp('sA',-100.9,6.7,.4,{f,open:.9,brow:.8,l:'hip',r:'hip',gx:.4,gy:-.3,mouth:.35});C(L3([-99.2,1.3,10.0],[-99.3,1.28,9.7],u),[-99.82,1.42,7.8],50,.04)}],
// but here's the twist... a hundred years later, DNA
[1130,(f,u)=>{LAB();C(L3([-1.5,1.75,.5],[-1.75,1.72,.0],io(u)),[-2.6,1.55,-2.7],50,-.04)}],
[1164,(f,u)=>{LAB();const x=lerp(.7,-1.0,u);put('sci',x,0,-.05,-PI/2+.35,{f,walk:f/3.2,bob:.03*Math.abs(Math.sin(f/3.2)),open:.9,brow:.4,l:'down',r:'down'});C(L3([.9,1.5,3.7],[.3,1.5,3.5],u),[x-.35,1.65,-1.2],54,.03)}],
[1200,(f,u)=>{LAB();put('sci',1.35,0,-2.75,0,{f,open:.9,brow:.6,l:'hip',r:[.32,1.6,.52],gx:.3,gy:-.3,nod:.06});const p=rel('sci',[.34,1.66,.56]);obj('pip',p.x,p.y-.12,p.z,[0,0,.15],1.1);put('sci2',-1.35,0,-.95,.45,{f,open:.9,brow:.6,l:'down',r:'hip',gx:.5});C(L3([1.9,1.75,.5],[1.8,1.78,.3],u),[1.4,1.72,-2.6],50,-.04)}],
[1224,(f,u)=>{LAB();put('sci2',-1.2,0,-.6,.25,{f,open:1,brow:.8,sad:.1,l:'hip',r:'chin',gx:-.4});C(L3([-.7,1.45,2.4],[-.75,1.48,2.2],u),[-1.25,1.62,-.7],52,.04)}],
// and Cher Ami... was a BOY
[1242,(f,u)=>{LAB();C(L3([-1.95,1.62,-.75],[-2.05,1.6,-1.0],io(u)),[-2.6,1.5,-2.7],48,.04)}],
[1276,(f,u)=>{LAB();const sl=1282,t=(f-sl)/30;put('sci2',-1.35,0,.1,0,{f,open:1,brow:1,mouth:f>sl?.85:.3,l:[-.5,1.12,.46],r:[.5,1.12,.46],nod:-.05});const s=t<0?.5*io(seg(f,1276,sl)):1+.2*Math.exp(-t*9)*Math.cos(t*30);const p=rel('sci2',[0,1.02,.66]);obj('male',p.x,p.y,p.z,[-.05,0,.02],.62*s);C(add(L3([-1.1,1.4,2.7],[-1.15,1.4,2.55],u),sh(f,sl,.07)),[-1.35,1.2,0],56,-.03)}],
[1294,(f,u)=>{LAB();const j=.04*Math.abs(Math.sin(f*.5));put('sci',-.15,j,.35,-.35,{f,open:1,brow:1,mouth:.85,tilt:.06*Math.sin(f*.4),l:'hip',r:'hip',gx:-.5});put('sci2',-1.45,0,.1,.3,{f,open:1,brow:1,mouth:.75,l:'hip',r:'down',gx:.5});C([-.75,1.4,3.6],[-.8,1.6,0],54,.04)}],
// follow... loops to the hook
[1309,(f,u)=>{FW([0,20,-10],10,'S');const X=lerp(2.6,-2.6,u);pg('pwood',X,29,-10,-PI/2-.12,wing(f)*1.3,1,0,-.08,.08*Math.sin(f*.2),1.15);C([X+1.3,28.5,-6.4],[X-.2,28.95,-10],50,.03)}],
[1336,(f,u)=>{FW([0,20,-8],10,'S');pg('pwood',lerp(.6,-.4,u),28.4,lerp(-9.5,-7,u),-.5,wing(f),1,0,-.15,.1*Math.sin(f*.2),1.15);C(L3([-.8,27.3,-4.0],[-.7,27.4,-4.1],u),[0,28.3,-8],54,-.05)}],
[1361,(f,u)=>{FW([0,20,-6],10,'S');const z=lerp(-7.4,-5.25,u);pg('pg',.1*Math.sin(f*.1),28,z,-.65,wing(f-1407),1,0,-.12,.12*Math.sin((f-1407)*.3),1.15);C([1.0,27.55,-.2],[0,28.2,-5],54,.06)}],
];
