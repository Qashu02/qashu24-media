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
const CONF=(f,x,y,z,w=3)=>{for(let i=0;i<40;i++){const t=((h1(i,1)+f*.012*(1+h1(i,2)))%1);obj('cf'+i,x+(h1(i,3)-.5)*2*w+.2*Math.sin(f*.12+i),y+3.4-4.6*t,z+(h1(i,4)-.5)*w,[f*.2*h1(i,5)+i,f*.13+i,i],1)}};
const ROOM=(n,foc=[0,1,0],rg=8,I=2.7,o={})=>{ST[n].visible=true;sky.visible=o.sky!==0;sc.background=null;skyM.uniforms.sd.value=SUN0;skyM.uniforms.st.value=0;sc.fog.color.set('#e8d8bc');sc.fog.near=70;sc.fog.far=430;mood(V(...(o.d||[.45,.85,.75])).normalize(),o.c||'#ffe8c8',I,'#fff4e4',o.g||'#a08868',o.h||1.05,.55,o.ex||.98,foc,rg);(o.L||[[ '#ffe6c0',9,[2.6,3.4,3.6]],['#dff0ff',7,[-3,3.4,2]]]).forEach((l,i)=>lamp(i,...l))};
const MSKG={};
const RING=(f,x,y,z,r0,r1,n=4,sp=.03,ry=0)=>{for(let i=0;i<n;i++){const q=((f*sp+i/n)%1);const m=obj('rg'+i,x,y,z,[0,ry,0],lerp(r0,r1,q));m.material.opacity=.75*(1-q)}};
const EAR=(f,n,s=1,k='hs0')=>{HELD(k,n,[s*.40,1.82,.15],[0,0,s*.10],1.1)};
const LEO=(f,x,z,ry,p={},y=0)=>put('leo',x,y,z,ry,{f,open:.9,...p});
const LAY=(f,p={},x=1.3)=>{const g=put('leo',x,1.60,-.6,0,{f:9,open:0,notail:1,l:[-.72,1.2,.35],r:[.72,1.2,.35],...p});g.rotation.order='YXZ';g.rotation.set(-PI/2,PI/2,0);g.updateMatrixWorld();return g};
const STD=()=>{ch.leo.rotation.order='XYZ'};
const RL=[['#fff0d8',6,[2.6,3.4,3.6]],['#dff0ff',5,[-3,3.4,2]]];
const WAI=(foc=[0,1,0],rg=7)=>{STD();ROOM('wai',foc,rg,2.3,{L:RL})};const CLI=(foc=[0,1,0],rg=6)=>{STD();ROOM('cli',foc,rg,2.3,{L:RL})};
const ZOO=(f,foc=[0,1,0],rg=11)=>{STD();ext('zoo',foc,rg);ST.zoo.position.z=-5.6;ch.leo.kit(0,0,0)};
const FACE=()=>{};
const SHA=(i,n)=>HELD('sg'+i,n,[0,1.895,.305],[0,0,0],1);
const TING=(f,a,i,x,y,z,s=1)=>{const t=(f-a)/14;if(t<0||t>1)return;obj('st'+i,x,y,z,[0,0,t*1.6],Math.max(.01,s*Math.sin(t*PI)))};
const FAINT=(n,x,z,ry,k,p={})=>{const g=put(n,x,lerp(0,.27,k)+.25*Math.sin(k*PI),z,ry,{f:9,open:k>.5?.05:1,brow:1,mouth:k>.5?.3:.8,l:k>.4?[-.6,1.5,.1]:'ear',r:k>.4?[.6,1.5,.1]:'ear',...p});g.rotation.order='YXZ';g.rotation.set(-k*PI/2*.98,ry,0);g.updateMatrixWorld();return g};
const DOOR=(x,z,o)=>{const g=obj('doorP',x,0,z,[0,0,0],1);g.D.rotation.y=-1.9*o};

// put both hands on world points
const GRIP=(n,x,y,z,ry,p,a,b)=>{put(n,x,y,z,ry,p);const g=ch[n],q=v=>{const w=g.worldToLocal(v.clone());return[w.x,w.y,w.z]};const A=q(a),B2=q(b);return put(n,x,y,z,ry,{...p,l:A[0]<B2[0]?A:B2,r:A[0]<B2[0]?B2:A})};
