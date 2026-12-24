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
// ---------------- day 5 helpers
const ROOM=(n,foc=[0,1,0],rg=8,I=2.7,o={})=>{ST[n].visible=true;sky.visible=o.sky!==0;sc.background=null;skyM.uniforms.sd.value=SUN0;skyM.uniforms.st.value=0;sc.fog.color.set('#e8d8bc');sc.fog.near=70;sc.fog.far=430;mood(V(...(o.d||[.45,.85,.75])).normalize(),o.c||'#ffe8c8',I,'#fff4e4',o.g||'#a08868',o.h||1.05,.55,o.ex||.98,foc,rg);(o.L||[[ '#ffe6c0',9,[2.6,3.4,3.6]],['#dff0ff',7,[-3,3.4,2]]]).forEach((l,i)=>lamp(i,...l))};
const LAB=(foc,rg)=>ROOM('lab',foc,rg||8,2.6,{L:[['#fff0d8',9,[2.4,3.6,2.8]],['#dff4ff',9,[-2.6,3.6,2.4]]]});
const KIT=(foc,rg)=>ROOM('kit',foc,rg||8,2.7,{L:[['#ffd090',10,[0,3.0,.6]],['#fff0dc',8,[2.6,3.4,3.8]]]});
const CLI=(foc,rg)=>ROOM('cli',foc,rg||8,2.6,{});
const HAL=(foc,rg)=>ROOM('hal',foc||[0,1,1],rg||10,2.3,{d:[.35,.9,.25],L:[['#ffd9a0',16,[4,4.4,0]],['#ffd9a0',16,[-4,4.4,4]],['#fff4e0',14,[0,4.8,-2.6]]],sky:0});
const NOB=(foc,rg)=>ROOM('nob',foc||[0,1,0],rg||12,2.5,{d:[.3,.9,.45],L:[['#ffd9a0',20,[0,5.8,1]],['#ffd9a0',18,[0,5.8,7]],['#fff4e0',16,[0,4.8,-2.6]]],sky:0});
const BEL=(foc,rg)=>{ROOM('bel',foc||[0,1,0],rg||9,2.6,{d:[.3,.95,.5],c:'#ffd8c8',g:'#c84a58',h:1.35,L:[['#ffe0a0',14,[0,6,2]],['#d8ff8a',14,[-3,1.6,-5]],['#ffb0b0',12,[4,3,4]]],sky:0});WD.waterU&&0};
const SEA=f=>{WD.waterU.t.value=f/30};
const GRM=(i,x,y,z,ry,p,s=.8)=>{const g=put('g'+i,x,y,z,ry,p);g.scale.setScalar(s);g.updateMatrixWorld();return g};
// a cup held in both/one hand of a person; returns the group. q = level
const CUP=(who,p,r,lv=1,f=0,s=1,i=0)=>{const g=HELD('cup'+i,who,p,r,s);g.lv(lv,f);return g};
// tiny germs swimming in a cup
const SWIM=(cup,f,n=3,s=.10,o={})=>{for(let i=0;i<n;i++){const a=i*2.1+f*(o.sp||.05),r=(o.r??.075),g=ch['g'+i];g.visible=true;g.pose({f:f+i*9,open:1,mouth:o.mouth?.4+.4*Math.sin(f*.5+i):0,l:'up',r:'up',gx:0,...o.p});g.scale.setScalar(s);const p=cup.localToWorld(V(r*Math.cos(a),.21+.012*Math.sin(f*.3+i*2),r*Math.sin(a)));g.position.copy(p);g.rotation.set(0,o.ry??.2*Math.sin(f*.1+i),0);g.updateMatrixWorld()}};
const SPOUT=(f,x,y,z,k=1,s=1)=>{for(const q of[-1,1])for(let i=0;i<5;i++){const t=((i/5+f*.06)%1);spr(x+q*(.26+.75*t)*s,y+.42*t*s,z,(.1+.34*t)*s,[1.3,1.3,1.3],.7*(1-t)*k*clamp(t*8),i)}};
const CONF=(f,x,y,z,w=3)=>{deb.forEach((m,i)=>{const t=((h1(i,1)+f*.012*(1+h1(i,2)))%1);m.visible=true;m.position.set(x+(h1(i,3)-.5)*2*w+.2*Math.sin(f*.12+i),y+3.4-4.6*t,z+(h1(i,4)-.5)*w);m.rotation.set(f*.2*h1(i,5)+i,f*.13+i,i)})};
const STARS=(f,x,y,z,r=.42)=>{for(let i=0;i<5;i++){const a=f*.14+i*1.257;obj('sta'+i,x+r*Math.cos(a),y+.05*Math.sin(a*2),z+r*Math.sin(a),[0,0,0],.055)}};
const HAH=(f,i)=>({f:9,open:.12+.1*Math.abs(Math.sin(f*.5+i)),brow:.6,mouth:.55+.4*Math.abs(Math.sin(f*.55+i*1.7)),nod:-.12+.12*Math.sin(f*.55+i*1.7),bob:.05*Math.abs(Math.sin(f*.55+i*1.7))});
// expert i sits on seat [row,col]
const SITX=(i,r,c,p)=>{const x=-4.2+c*1.4,z=1.4+r*1.9,y=r*.34;const g=put('x'+i,x,y+.64-.70,z-.02,PI,{...p,...(i===3?{}:{sit:1})});return g};
const POP=(t,x,y,z,s=1,c=[.75,1.5,.95])=>{if(t<0||t>.5)return;for(let i=0;i<14;i++){const a=h1(i,1)*6.28,b=h1(i,2)*2-1,q=1-Math.exp(-t*9);spr(x+Math.cos(a)*q*s,y+b*q*s,z+Math.sin(a)*q*s*.6,s*(.12+.16*h1(i,3))*(1-t),c,1.0*(1-t*2),i)}};
const MIC=()=>{const g=P.msk;if(!g)return};
const MASK=()=>{const g=P.msk,h=2*Math.tan(cam.fov*PI/360)*1.02;g.visible=true;g.position.copy(cam.position).add(V(0,0,-1).applyQuaternion(cam.quaternion));g.quaternion.copy(cam.quaternion);g.scale.set(h*.5625,h,1)};
// drinking pose: cup in the right hand, k 0 held at the chest .. 1 at the mouth, t tilt
const DRINK=(who,k,t,lv,f,p={})=>{const h=L3([.46,1.20,.46],[.10,1.36,.56],k);put(who,...p.at,{open:1,brow:.3,...p,r:h,nod:-.22*t});const c=CUP(who,[h[0]-.02,h[1]-.02+.07*k,h[2]+.10-.03*k],[-1.05*t,0,0],lv,f,1.15);return c};
const DOCK=0;
// stressed man on his deck chair; s = steam
const DCH=()=>{const g=P.dch;if(g){g.visible=true;g.position.set(0,0,0)}};
const STR=(f,s,b=0)=>{DCH();const j=.02*Math.sin(f*2.2)*Math.min(1.5,s);put('str',j,-.10,.35,0,{f:9,sit:1,open:1,brow:-.3,angry:1,frown:1,mouth:b?.9:0,l:b?'ear':[-.16,1.0,.36],r:b?'ear':[.36,1.72,.12],nod:b?-.1:.05+.05*Math.sin(f*1.1),bob:.02*Math.sin(f*1.7)*s});obj('cas',-.95,.72,.9,[0,.4,0],1);const h=rel('str',[0,1.85,0]);SPOUT(f,h.x,h.y,h.z,Math.min(1,s),.8+.5*s)};
// the audience: 6 experts, front row and second row
const AUD=(f,on)=>{const S6=[[0,0,1],[1,0,2],[3,0,3],[2,0,4],[4,1,1],[5,1,3]];S6.forEach(([i,r,c],j)=>SITX(i,r,c,on?{...HAH(f,j),l:j%3===0?[-.18,1.0,.34]:'hip',r:j%2?[.28,1.35,.45]:'hip'}:{f:9,open:1,brow:1,mouth:lerp(.2,.8,seg(f,@29+2+j*2,@29+8+j*2)),l:'hip',r:j%2?'chin':'hip'}))};
const HSE=(f,k)=>{if(k<=.02)return;const g=obj('gh0',2.6,0,-2.2,[0,-.4,0],1.3*Math.max(.05,k));obj('gh1',-3.0,0,-2.8,[0,.45,0],1.15*Math.max(.05,k))};
const PARTY=f=>{HSE(f,1);obj('gh2',.2,0,-4.6,[0,0,0],1.2);obj('gh3',-5.0,0,-.4,[0,1.0,0],1.0);obj('sof0',-1.9,0,.2,[0,.45,0],.95);obj('sof1',2.2,0,.7,[0,-.5,0],.95);const D=[[0,-1.9,.5,.3,.45],[1,2.2,.5,.95,-.5]];for(const[i,x,y,z,r]of D)GRM(i,x,y,z,r,{f:f+i*9,open:.9,mouth:.35,l:'hip',r:'wave'},.85);const Q=[[2,0,1.9],[3,-1.0,2.5],[4,1.0,2.4],[5,-3.4,1.2],[6,3.6,1.6],[7,-.6,-1.3],[8,.9,-1.5],[9,-1.9,-2.4],[10,2.0,-3.2],[11,-3.9,-1.5],[12,4.2,-.6],[13,.1,-2.9]];Q.forEach(([i,x,z],j)=>GRM(i,x,.3*Math.abs(Math.sin(f*.3+j*1.3)),z,.5*Math.sin(f*.15+j),{f:f+j*7,open:1,mouth:.5,l:'up',r:'up',tilt:.15*Math.sin(f*.3+j)},.85))};
const BED=(f,o)=>{const g=put('bar',-.75,.38,-.55,o.ok?.35:.55,{f:9,sit:1,open:1,brow:o.ok?1:.5,l:o.ok?[-.45,1.9+.08*Math.sin(f*.5),.2]:'hip',r:o.ok?[.45,1.9+.08*Math.sin(f*.5+1),.2]:'hip',turn:o.ok?0:.4,gx:.3});put('dc2',1.05,0,-1.75,o.ok?-.2:.75,{f:9,open:1,brow:o.ok?.9:.5,mouth:o.ok?.4:0,l:'hip',r:o.ok?[.42,1.65,.45]:[.40,1.55,.42],turn:.1});const t=obj('tv',2.5,2.02,-1.355,[0,0,0],1);t.position.y=2.02;};
const STG=(f,on)=>{const e=on?1:0;put('btx',-1.0,.62,-4.2,.12,{f:9,open:.95,brow:.6,l:'down',r:on?[.52,1.52,.42]:'down'});put('war',1.0,.62,-4.2,-.12,{f:9,open:.9,brow:.5,l:on?[-.52,1.48,.42]:'down',r:'down'});if(on){HELD('md0','btx',[.54,1.02,.50],[0,0,0],1.15);HELD('md1','war',[-.54,.98,.50],[0,0,0],1.15)}};
const CROWD=f=>{[[0,-2.0,2.6],[1,-1.0,2.5],[3,0,2.6],[2,1.0,2.5],[4,2.0,2.6],[5,-.5,4.2]].forEach(([i,x,z],j)=>{const c=.10+.10*Math.abs(Math.sin(f*.5+j*.9));put('x'+i,x,0,z,PI,{f:9,open:.9,brow:.3,frown:j%2,l:[-c,1.25,.46],r:[c,1.25,.46],nod:.05*Math.sin(f*.2+j),turn:.12*Math.sin(f*.09+j)})})};
const TABLE=(f,e,m=0)=>{obj('tab',0,0,3.6);[[0,-1.25],[1,0],[2,1.25]].forEach(([i,x],j)=>{put('x'+i,x,0,2.55,-x*.08,{f:9,open:1,brow:e?1:.3,mouth:i===1?m:e?.15:0,frown:e,nod:e?-.05:.2,gy:e?-.6:-.8,l:e?[-.42,1.55,.35]:'hip',r:e?[.42,1.55,.35]:'hip'})});for(let i=0;i<3;i++)obj('bwl'+i,(i-1)*1.25,1.0,3.62+(e?.12:0),[0,0,0],i===1?1.45:.95)};

// the wife points at the green circle on the calendar
const ADC=t=>{const pp={f:9,open:.95,brow:-.2,angry:.7,frown:1,r:'hip',turn:-.45},g=put('adr',2.66,0,-2.92,-.30,{...pp,l:'down'}),a=g.worldToLocal(V(2.06-t,2.02,-3.24));put('adr',2.66,0,-2.92,-.30,{...pp,l:[a.x,a.y,a.z]})};
