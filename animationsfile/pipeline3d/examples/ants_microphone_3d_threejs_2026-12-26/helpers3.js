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
const DOG=(f,x,z,ry,p={},y=0,s=1)=>{const g=put('dog',x,y,z,ry,{f,...p,st:p.sit||0,sit:0});g.scale.setScalar(s);g.updateMatrixWorld();return g};
const MSKG={};
// ---------------- ants
const ANT=(i,x,y,z,ry,p)=>put('a'+i,x,y,z,ry,p);
const STU=(f,foc=[0,1,0],rg=6)=>{ROOM('home',foc,rg,2.9,{L:[['#ffd8a0',10,[-1.4,2.6,-1.8]],['#dff0ff',8,[2.6,3.2,3.4]]]});obj('tbl',.75,0,.2);const n=obj('nes',.75,1.055,.2);n.run(f)};
const NIT=(f,foc=[0,1,0],rg=6)=>{ROOM('home',foc,rg,.55,{c:'#8fb0ff',h:.30,ex:.95,L:[['#8fb0ff',4,[2.2,3.0,-2.2]]]});sc.environmentIntensity=.16;skyM.uniforms.st.value=1;obj('tbl',.75,0,.2);const n=obj('nes',.75,1.055,.2);n.run(f)};
const NST=(f,foc=[0,1,0],rg=8,o={})=>{ST.nst.visible=true;sc.background=new THREE.Color('#2a1408');sc.fog.color.set('#5a3018');sc.fog.near=16;sc.fog.far=60;const d=o.dark||0;mood(V(-.35,.85,.75).normalize(),'#ffd8a0',lerp(4.0,.10,d),'#ffe6c0','#a8643a',lerp(1.15,.10,d),lerp(.5,.06,d),1.0,foc,rg);lamp(0,'#ff9a50',lerp(16,1.2,d),[-6.4,1.8,-2.2]);lamp(1,'#7fd0ff',lerp(9,2.2,d),[4.8,3.6,2.4])};
const PAR=(f,foc=[0,1,0],rg=9)=>{NST(f,foc,rg);const C=['#ff4a6a','#4ad0ff','#ffd83a','#8a5aff','#5af07a'],q0=f/20,b=Math.floor(q0),mx=io(q0-b),k=.82+.10*Math.sin(f*.21),cm=i=>new THREE.Color(C[(b+i)%5]).lerp(new THREE.Color(C[(b+i+1)%5]),mx);sun.intensity=1.9;hemi.intensity=.95;lamp(0,cm(0),40*k,[-3.4,3.2,1.6]);lamp(1,cm(2),40*k,[3.4,3.2,1.6]);lamp(2,cm(3),30*k,[0,3.4,-2.4]);const D=obj('dis',0,4.15,-.8,[0,0,0],1);D.m.rotation.y=f*.06;for(let i=0;i<30;i++){const a=i*2.4+f*.03,r=2+4.6*h1(i,1);spr(Math.cos(a)*r,.4+4*h1(i,2),-3.6+Math.sin(a)*1.4,.16,new THREE.Color(C[i%5]).multiplyScalar(2.2).toArray(),.75,0)}};
const OUT=(f,foc=[0,1,0],rg=9,o={})=>{ST.out.visible=true;sc.background=new THREE.Color(o.n?'#141830':'#d8c090');sc.fog.color.set(o.n?'#141830':'#e8d4a4');sc.fog.near=60;sc.fog.far=260;if(o.n){mood(V(-.3,.8,.7).normalize(),'#a8c0ff',.9,'#5a74b0','#2a2838',.5,.14,1.0,foc,rg)}else{mood(V(-.35,.75,.8).normalize(),'#ffe2b8',3.6,'#fff0dc','#b08050',1.25,.55,.98,foc,rg)}};
// the giant man behind the glass. face height about y+15
const BIG=(f,x,y,z,ry,p,s=9)=>{const g=put('lbg',x,y,z,ry,p);g.scale.setScalar(s);g.updateMatrixWorld();return g};
const MARCH=(f,L,v=.030,o={})=>L.forEach(([i,x,z],k)=>ANT(i,x+f*v,0,z,PI/2+(o.r||0),{f,walk:f*.55+k*1.7,open:.85,ant:.6,gx:0,...o}));
const NOT=(f,x,y,z,n=8,w=3,s=.8,up=3)=>{for(let i=0;i<n;i++){const q=((f*.018*(1+.4*h1(i,1))+h1(i,2))%1);const m=obj('no'+i,x+(h1(i,3)-.5)*2*w+.3*Math.sin(f*.12+i),y+up*q,z+(h1(i,4)-.5)*w*.6,[0,0,0],1);m.scale.setScalar(s*(.7+.5*h1(i,5)));m.material.opacity=Math.sin(q*PI);m.material.rotation=.25*Math.sin(f*.15+i)}};
const RING=(f,x,y,z,r0,r1,n=4,sp=.03,ry=0)=>{for(let i=0;i<n;i++){const q=((f*sp+i/n)%1);const m=obj('rg'+i,x,y,z,[0,ry,0],lerp(r0,r1,q));m.material.opacity=.75*(1-q)}};
const EAR=(f,n,s=1,k='hs0')=>{HELD(k,n,[s*.40,1.82,.15],[0,0,s*.10],1.1)};
const EYB=(s,x,y,z,k=1)=>{const i=s>0?1:0;obj('ew'+i,x,y,z,[0,0,0],1).scale.set(.13*k,.15*k,.08*k);obj('eb'+i,x,y,z+.07*k,[0,0,0],1).scale.set(.055*k,.065*k,.03*k)};
const PUFF=(f,x,y,z,n=16,v=1)=>{for(let i=0;i<n;i++){const q=((f*.05+h1(i,1))%1);spr(x+(h1(i,2)-.5)*(1+7*q),y+(h1(i,3)-.5)*(1+4*q),z+9*q*v,.4+1.4*q,[1.25,1.22,1.15],.30*Math.sin(q*PI),i)}};
