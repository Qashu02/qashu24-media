const lp=(g,p)=>g.localToWorld(V(...p));
// ---------------- flying tank helpers
const rO=new THREE.Object3D(),rope=(a,b,sag=0,wob=0,f=0)=>{const im=P.RP;im.visible=true;const n=48,A=V(...a),B2=V(...b);const pt=i=>{const t=i/n,q=A.clone().lerp(B2,t);q.y-=sag*4*t*(1-t);q.y+=wob*Math.sin(t*14+f*.9)*t;q.z+=wob*Math.cos(t*11+f*.7)*t;return q};let p=pt(0);for(let i=0;i<n;i++){const q=pt(i+1),d=q.clone().sub(p);rO.position.copy(p).addScaledVector(d,.5);rO.scale.set(1,d.length()*1.03,1);rO.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());rO.updateMatrix();im.setMatrixAt(i,rO.matrix);p=q}im.instanceMatrix.needsUpdate=true};
const lines=(L,r=1)=>{const im=P.RP;im.visible=true;for(let i=0;i<48;i++){if(i<L.length){const p=V(...L[i][0]),d=V(...L[i][1]).sub(p);rO.position.copy(p).addScaledVector(d,.5);rO.scale.set(r,d.length(),r);rO.quaternion.setFromUnitVectors(V(0,1,0),d.normalize())}else rO.scale.set(0,0,0);rO.updateMatrix();im.setMatrixAt(i,rO.matrix)}im.instanceMatrix.needsUpdate=true};
const gul=(i,x,y,z,ry,f,s=1.1)=>{const g=obj('gu'+i,x,y,z,[0,ry,0],s);const a=Math.sin(f*.42+i*1.7);g.w.forEach(([A,q])=>A.rotation.z=q*(.15+.55*a));g.w2.forEach(([T,q])=>T.rotation.z=q*(-.2+.4*Math.sin(f*.42+i*1.7-.8)));return g};
const dust=(t,x,y,z,s,n=12,sd=3)=>{if(t<0||t>1.2)return;for(let i=0;i<n;i++){const a=i/n*6.28+h1(i,sd),q=t/1.2,r=s*(.45+.7*(1-Math.exp(-t*5)));spr(x+Math.cos(a)*r,y+.08+.35*s*q*h1(i,sd+2),z+Math.sin(a)*r*.7,s*(.28+.45*q),[.84,.70,.50],.38*(1-q)*clamp(t*14),i)}};
const trail=(f,x,z,n=12,s=1,v=.16)=>{for(let i=0;i<n;i++){const q=((i/n+f*.035)%1);spr(x-q*5*s,.2+q*1.1*s,z+(h1(i,4)-.5)*2.6,.4+1.5*q*s,[.80,.66,.46],.5*(1-q)*clamp(q*8),i)}};
const wind=(f,x,y,z,r=6,n=16)=>{for(let i=0;i<n;i++){const q=((h1(i,1)+f*.05*(1+h1(i,2)))%1);spr(x+9-q*20,y+(h1(i,3)-.5)*r,z+(h1(i,4)-.5)*r,.12+.2*h1(i,5),[1.4,1.4,1.4],.4*Math.sin(q*PI),0)}};
const clouds=(x,y,z,sd=0,g=1)=>{const c='#dfe9f2';sc.fog.color.set('#e9d3bd');sc.fog.near=150;sc.fog.far=1000;[[-17,-3,-30,22],[15,6,-40,26],[4,-13,-26,20],[-10,15,-52,30],[24,-6,-60,34],[-30,4,-64,36],[2,3,-80,40]].forEach(([a,b,e,q],i)=>{const m=P['cl'+i];m.visible=true;const k=((i*7+sd)%5)-2;m.position.set(x+a+k*1.5,y+b+k*.6,z+e);m.scale.set(q*(i+sd|0)%2?q:q,q*.5625,1)})};
// camera orbit: c centre, [radius, angle from +z toward +x, height above centre]
const OR=(c,p,q,t,fov=50,roll=0,l)=>{const r=lerp(p[0],q[0],t),a=lerp(p[1],q[1],t);C([c[0]+Math.sin(a)*r,c[1]+lerp(p[2],q[2],t),c[2]+Math.cos(a)*r],l||c,fov,roll)};
// bird: o.fl flap 0..1, o.dn look down, o.gx look side
const BRD=(x,y,z,ry,f,o={})=>{const g=obj('brd',x,y,z,[o.rx||0,ry,o.rz||0],o.s||1);const fl=o.fl??1;g.w.forEach(([w,s])=>{w.rotation.set(0,s*(1-fl)*1.35,s*(fl*(.15+.75*Math.sin(f*.85))-(1-fl)*.75));w.scale.setScalar(fl>.5?1:.8)});g.ey.forEach((e,i)=>e.position.set((i?1:-1)*.058+(o.gx||0)*.018,.455-(o.dn||0)*.024,.166-(o.dn||0)*.002));return g};
const smk=(f,x,y,z,s=1,n=9,c=[.30,.27,.26])=>{for(let i=0;i<n;i++){const t=((i/n+f*.018)%1);spr(x+t*1.3*s+.25*Math.sin(i*2.4)*s*t,y+t*3.4*s,z+.25*Math.cos(i*1.7)*s*t,(.35+1.25*t)*s,L3(c,[.72,.66,.60],t),.62*(1-t)*clamp(t*8),i+t*.6)}};

// several polylines with the rope mesh (max 48 pieces)
const ropes=(...L)=>lines(L.flatMap(p=>p.slice(1).map((q,i)=>[p[i],q])),1);
const curl=(p,d,n,f,amp=.18,ph=0)=>Array.from({length:n+1},(_,i)=>{const t=i/n;return[p[0]+d[0]*t+amp*t*Math.sin(t*7+f*.25+ph),p[1]+d[1]*t+(d[3]||0)*Math.sin(t*PI),p[2]+d[2]*t+amp*t*Math.cos(t*6+f*.21+ph)]});
// bear helpers: sit on something of height y (hips on it), hold an object in a person's frame
const SEAT=(n,x,y,z,ry,p)=>{const s=ch[n].scale.x;return put(n,x,y-.5*s,z,ry,{...p,seat:1})};
const HQ=new THREE.Quaternion(),HE=new THREE.Euler();
const HELD=(n,who,p,r=[0,0,0],s=1)=>{const g=typeof who==='string'?ch[who]:who,q=rel(who,p),o=obj(n,q.x,q.y,q.z,[0,0,0],s);HQ.setFromEuler(HE.set(...r));o.quaternion.copy(g.quaternion).multiply(HQ);return o};
// ---------------- day 7 helpers
const ROOM=(n,foc=[0,1,0],rg=8,I=2.7,o={})=>{ST[n].visible=true;sky.visible=o.sky!==0;sc.background=null;skyM.uniforms.sd.value=SUN0;skyM.uniforms.st.value=0;sc.fog.color.set('#e8d8bc');sc.fog.near=70;sc.fog.far=430;mood(V(...(o.d||[.45,.85,.75])).normalize(),o.c||'#ffe8c8',I,'#fff4e4',o.g||'#a08868',o.h||1.05,.55,o.ex||.98,foc,rg);(o.L||[[ '#ffe6c0',9,[2.6,3.4,3.6]],['#dff0ff',7,[-3,3.4,2]]]).forEach((l,i)=>lamp(i,...l))};
const SEA=f=>{WD.waterU.t.value=f/30};
const CONF=(f,x,y,z,w=3)=>{deb.forEach((m,i)=>{const t=((h1(i,1)+f*.012*(1+h1(i,2)))%1);m.visible=true;m.position.set(x+(h1(i,3)-.5)*2*w+.2*Math.sin(f*.12+i),y+3.4-4.6*t,z+(h1(i,4)-.5)*w);m.rotation.set(f*.2*h1(i,5)+i,f*.13+i,i)})};
const STARS=(f,x,y,z,r=.42)=>{for(let i=0;i<5;i++){const a=f*.14+i*1.257;obj('sta'+i,x+r*Math.cos(a),y+.05*Math.sin(a*2),z+r*Math.sin(a),[0,0,0],.055)}};
const HAH=(f,i)=>({f:9,open:.12+.1*Math.abs(Math.sin(f*.5+i)),brow:.6,mouth:.55+.4*Math.abs(Math.sin(f*.55+i*1.7)),nod:-.12+.12*Math.sin(f*.55+i*1.7),bob:.05*Math.abs(Math.sin(f*.55+i*1.7))});
const MASK=()=>{const g=P.msk,h=2*Math.tan(cam.fov*PI/360)*1.02;g.visible=true;g.position.copy(cam.position).add(V(0,0,-1).applyQuaternion(cam.quaternion));g.quaternion.copy(cam.quaternion);g.scale.set(h*.5625,h,1)};
const INB=(n,g,p,ry,ps,s=1)=>{const c=ch[n];c.visible=true;c.pose(ps);const w=g.localToWorld(V(...p));c.position.copy(w);HQ.setFromEuler(HE.set(0,ry,0));c.quaternion.copy(g.quaternion).multiply(HQ);c.scale.setScalar(s);if(ps.sit){for(const i of[2,3])c.children[i].rotation.x=-1.45}c.updateMatrixWorld();return c};
const MEE=(foc,rg)=>ROOM('mee',foc,rg||8,2.6,{L:[['#ffd9a0',12,[0,3.4,1.2]],['#fff0dc',9,[2.8,3.4,4]]]});
// high in the sky above Montana; o = cloud drift
const SKYH=(f,foc,rg=9,o=.15)=>{ext('hi',foc,rg);clouds(foc[0]-f%400*o,foc[1],foc[2],3);for(const i of[1,3,5])P['cl'+i].visible=false;sc.fog.color.set('#c9d8ea');sc.fog.near=260;sc.fog.far=1500;sun.intensity=4.3;hemi.intensity=.95;ren.toneMappingExposure=.80};
const FLDW=(foc,rg=12)=>{ext('fld',foc,rg);sc.fog.color.set('#e6e2e0');sc.fog.near=90;sc.fog.far=520;hemi.color.set('#bcd2ee');hemi.groundColor.set('#cfd8e6');hemi.intensity=1.25;sun.intensity=4.4};
const REP=(foc,rg=11)=>{ROOM('rep',foc,rg,2.6,{L:[['#ffe6c0',26,[-4,6.6,3]],['#ffe6c0',26,[4,6.6,3]],['#dff0ff',16,[0,4,8]]]})};
const MUS=(foc,rg=11)=>{ROOM('mus',foc,rg,2.7,{sky:0,L:[['#ffe6c0',28,[-4,6.6,2]],['#ffe6c0',28,[4,6.6,2]],['#fff4e4',18,[0,4,9]]]})};
// jet n at (x,y,z): yaw, pitch, bank
const JET=(n,x,y,z,ry=0,p=0,b=0,s=1)=>{const g=obj(n,x,y,z,[b,ry,p],s);g.updateMatrixWorld();return g};
const PIL=(n,g,p={})=>INB(n,g,[2.02,.24+(p.y||0),p.z||0],PI/2,{f:9,sit:1,open:1,...p},.5);
const CJ=(g,a,b,fov=46,roll=0)=>C(g.localToWorld(V(...a)),g.localToWorld(V(...b)),fov,roll);
const COW=(x,z,ry,p={},y=0)=>put('cow',x,y,z,ry,p);
const WND=(f,x,y,z,n=16,r=7)=>{for(let i=0;i<n;i++){const q=((h1(i,1)+f*.05*(1+h1(i,2)))%1);spr(x+10-q*21,y+(h1(i,3)-.5)*r,z+(h1(i,4)-.5)*r,.14+.22*h1(i,5),[1.4,1.4,1.4],.45*Math.sin(q*PI),0)}};
// snow spray behind a sliding body
const SPR=(f,x,y,z,dx,k=1,s=1,n=26)=>{for(let i=0;i<n;i++){const q=((i/n+f*.055)%1),a=(h1(i,2)-.5)*2.4;spr(x+dx*(1+5.5*q)*s*(.5+h1(i,5)),y+(2.6*q-2.3*q*q)*s*(.6+h1(i,3)),z+a*(1+2.2*q)*s,(.35+1.1*q)*s,[1.35,1.4,1.48],.8*(1-q)*k*clamp(q*10),i+q)}};
const CHK=(t,x,y,z,s=2.6)=>{if(t<0||t>1.6)return;deb.forEach((m,i)=>{const a=i*2.4,v=s*(.5+h1(i,3)),yy=y+(1.5+3.2*h1(i,5))*t-4.9*t*t;if(yy<.0)return;m.visible=true;m.position.set(x+Math.cos(a)*v*t,yy,z+Math.sin(a)*v*t);m.rotation.set(t*7*h1(i,1),a,t*9*h1(i,2))})};
// the long slide: heading -x, round the rocks, stops at x=0
const SL0=@14e+2,SL1=@15e-4,SLX=t=>50*Math.pow(1-t,2.1),SLZ=x=>-2-5.6*Math.exp(-Math.pow((x-8.8)/5.2,2));
const SLIDE=(f)=>{const t=clamp((f-SL0)/(SL1-SL0)),x=SLX(t),z=SLZ(x),dz=(SLZ(x+.2)-SLZ(x))/.2,k=1-t;const g=JET('jt0',x,.50+.05*Math.sin(f*1.7)*k,z,PI+Math.atan(-dz)*-1*-1,0,.05*Math.sin(f*.9)*k);if(t<1&&t>0)SPR(f,x+3.4,.1,z,1,Math.min(1,k*2.2),.7+.6*k);return[x,z,t,g]};
const PARK=()=>{ST.fld.near.visible=false;ST.fld.far.visible=true;return JET('jt0',0,.50,-2,PI,0,0)};
const EXH=(f,k=1)=>{for(let i=0;i<20;i++){const q=((i/20+f*.055)%1);spr(5.9+7.5*q,.70+.35*Math.sin(i*2+f*.2)*q+.9*q*q,-2+.7*Math.cos(i*1.7)*q,.45+1.7*q,L3([.42,.38,.36],[.80,.80,.82],q),.62*(1-q)*Math.min(1.3,k)*clamp(q*9),i)}for(let i=0;i<9;i++){const q=((i/9+f*.13)%1);spr(5.25+1.9*q,.62,-1.95,.78*(1-.62*q),q<.4?[3.0,1.5,.35]:[2.6,.75,.12],.95*(1-q*.8),i+f)}for(let i=0;i<14;i++){const q=((i/14+f*.07)%1);spr(5.6+6*q,.06+.55*Math.sin(q*PI)*h1(i,3),-2+(h1(i,2)-.5)*2.6*q,.10+.30*q,[1.35,1.38,1.42],.8*(1-q)*clamp(q*8),i)}};
const WNDU=(f,x,y,z)=>{for(let i=0;i<18;i++){const q=((h1(i,1)+f*.06*(1+h1(i,2)))%1);spr(x+(h1(i,3)-.5)*14,y-9+20*q,z+(h1(i,4)-.5)*8,.16+.25*h1(i,5),[1.4,1.4,1.4],.5*Math.sin(q*PI),0)}};
// Gary under the parachute
const GCH=(f,Y,p,ry=0)=>{const s=.10*Math.sin(f*.07);const g=obj('cht',0,Y+1.62,0,[.04*Math.sin(f*.09),ry,s],1);put('gar',.0-1.5*s*0,Y,0,ry,{f:9,l:[-.44,2.0,.05],r:[.44,2.0,.05],...p});ch.gar.rotation.set(0,ry,s*.6);ch.gar.children[2].rotation.x=-.25+.15*Math.sin(f*.12);ch.gar.children[3].rotation.x=-.1+.15*Math.sin(f*.12+1);ch.gar.updateMatrixWorld()};
const SHF=(f,x,z,ry,p,y=0)=>{put('shf',x,y,z,ry,{f:9,...p});HELD('bdg','shf',[-.12,1.18,.225],[-.08,0,0],1)};
// waiting at the running jet; t 0..1 = 1 h 45
const WAIT=(f,t)=>{const g=PARK();g.C.visible=g.seat.visible=false;EXH(f);const a=lerp(-.9,1.1,t);sun.position.copy(sun.target.position).addScaledVector(V(Math.sin(a),.62,.75).normalize(),22);obj('clk',-2.55,2.95+.03*Math.sin(f*1.7),.4,[0,.0,.03*Math.sin(f*1.9)],1.0).set(9+t*1.75*1);P.clk.m.rotation.z=-t*1.75*PI*2;const z=.5+.5*Math.sin(f*.11);SHF(f,-1.55,1.5,.05,{sit:1,open:lerp(.6,.0,seg(t,.35,.8)),nod:lerp(.05,.42,seg(t,.35,.8))+.03*Math.sin(f*.2),brow:0,l:[-.18,1.0,.4],r:[.18,1.0,.4],mouth:t>.7?.25*z:0},-.18);obj('cr7',-1.55,0,1.42,[0,.1,0],1);COW(-3.65,1.0,.55,{f:f*1.6,open:.5,chew:1});const s=seg(t,.1,1);const c=rel('cow',[0,2.42,1.05]),h=rel('shf',[0,2.42,.0]);if(s>0){obj('scp0',c.x,c.y,c.z,[0,.4,0],.3+.9*s);const q=ch.shf.localToWorld(V(0,2.36,ch.shf.H.rotation.x*.75));obj('scp1',q.x,q.y-.35*ch.shf.H.rotation.x,q.z,[ch.shf.H.rotation.x,1,0],.3+.95*s);const w=rel('cow',[0,1.86,-.2]);obj('scp2',w.x,w.y,w.z,[0,.55,0],.4+1.6*s)}for(let i=0;i<22;i++){const q=((h1(i,1)+f*.03*(1+h1(i,2)))%1);spr(-2.3+(h1(i,3)-.5)*7+.6*Math.sin(q*6+i),5-5*q,1.4+(h1(i,4)-.5)*4,.05+.05*h1(i,5),[1.5,1.5,1.55],.9,0)}};
const MJ=()=>{obj('rop',0,.0,4.6-.6,[0,0,0],1);obj('plq',3.4,0,4.6,[0,-.1,0],1);return JET('jtg',.2,1.55,-1.2,PI-.32,0,0)};
const VIS=f=>{put('v1',-3.2,0,5.1,PI+.35,{f,l:'hip',r:[.42,1.65,.45],open:1});put('v2',-1.7,0,5.3,PI-.2,{f:f+20,l:'hip',r:'chin'});put('v3',-.6,0,5.0,PI+.1,{f,l:'up',r:'up',bob:.06*Math.abs(Math.sin(f*.3))});put('gr2',5.2,0,5.0,PI+.5,{f,l:'hip',r:'hip'})};
