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
// ---------------- day 6 helpers
const ROOM=(n,foc=[0,1,0],rg=8,I=2.7,o={})=>{ST[n].visible=true;sky.visible=o.sky!==0;sc.background=null;skyM.uniforms.sd.value=SUN0;skyM.uniforms.st.value=0;sc.fog.color.set('#e8d8bc');sc.fog.near=70;sc.fog.far=430;mood(V(...(o.d||[.45,.85,.75])).normalize(),o.c||'#ffe8c8',I,'#fff4e4',o.g||'#a08868',o.h||1.05,.55,o.ex||.98,foc,rg);(o.L||[[ '#ffe6c0',9,[2.6,3.4,3.6]],['#dff0ff',7,[-3,3.4,2]]]).forEach((l,i)=>lamp(i,...l))};
const SEA=f=>{WD.waterU.t.value=f/30};
const CONF=(f,x,y,z,w=3)=>{deb.forEach((m,i)=>{const t=((h1(i,1)+f*.012*(1+h1(i,2)))%1);m.visible=true;m.position.set(x+(h1(i,3)-.5)*2*w+.2*Math.sin(f*.12+i),y+3.4-4.6*t,z+(h1(i,4)-.5)*w);m.rotation.set(f*.2*h1(i,5)+i,f*.13+i,i)})};
const STARS=(f,x,y,z,r=.42)=>{for(let i=0;i<5;i++){const a=f*.14+i*1.257;obj('sta'+i,x+r*Math.cos(a),y+.05*Math.sin(a*2),z+r*Math.sin(a),[0,0,0],.055)}};
const HAH=(f,i)=>({f:9,open:.12+.1*Math.abs(Math.sin(f*.5+i)),brow:.6,mouth:.55+.4*Math.abs(Math.sin(f*.55+i*1.7)),nod:-.12+.12*Math.sin(f*.55+i*1.7),bob:.05*Math.abs(Math.sin(f*.55+i*1.7))});
const MASK=()=>{const g=P.msk,h=2*Math.tan(cam.fov*PI/360)*1.02;g.visible=true;g.position.copy(cam.position).add(V(0,0,-1).applyQuaternion(cam.quaternion));g.quaternion.copy(cam.quaternion);g.scale.set(h*.5625,h,1)};
const LAB=(foc,rg)=>ROOM('lab',foc,rg||8,2.7,{L:[['#fff0d8',10,[2.2,3.4,1.4]],['#ffe8c8',10,[-2.2,3.4,1.4]]]});
const MEE=(foc,rg)=>ROOM('mee',foc,rg||8,2.6,{L:[['#ffd9a0',12,[0,3.4,1.2]],['#fff0dc',9,[2.8,3.4,4]]]});
const NOS=(foc,rg)=>ROOM('nos',foc||[0,1,0],rg||6,2.6,{d:[.3,.7,.9],h:1.3,sky:0,L:[['#ffe6c0',10,[0,3.6,2.2]],['#bfe8ff',9,[-2.0,2.6,.4]],['#ffc890',9,[2.0,1.0,2.4]]]});
// sky high above the sea
const SKY=(f,foc,rg=8)=>{ext('sea',foc,rg);SEA(f);clouds(foc[0],foc[1],foc[2],3)};
// a pigeon standing in the frame of a group (bomb): p local position, ry local heading
const INB=(n,g,p,ry,ps,s=1)=>{const c=ch[n];c.visible=true;c.pose(ps);const w=g.localToWorld(V(...p));c.position.copy(w);HQ.setFromEuler(HE.set(0,ry,0));c.quaternion.copy(g.quaternion).multiply(HQ);c.scale.setScalar(s);c.updateMatrixWorld();return c};
const PJN=(n,x,y,z,ry,p,s=1)=>{const g=put(n,x,y,z,ry,p);g.scale.setScalar(s);g.updateMatrixWorld();return g};
// peck wave: sharp hit at phase 0 of period d
const PK=(f,t0,d)=>{const q=(((f-t0)%d)+d)%d/d;return q<.25?1-q*1.2:q<.6?.7*(1-(q-.25)/.35):q>.85?(q-.85)/.15:0};
const FLY=(n,x,y,z,ry,f,s=1)=>PJN(n,x,y,z,ry,{f,fly:1,lean:.75,neck:-.5,legs:0,open:1},s);
const KERN=(f,t0,x,y,z,n=14)=>{for(let i=0;i<n;i++){const t=(f-t0-i*1.1)/30;if(t<0)continue;const vx=(h1(i,1)-.5)*.5,vz=(h1(i,2)-.5)*.35,Y=Math.max(0,.75-4.9*t*t),b=Y<=0?.07*Math.abs(Math.sin(t*22))*Math.exp(-t*3):0;obj('kn'+i,x+vx*Math.min(1,t*2.4),y+Y+b+.03*(i%3),z+vz*Math.min(1,t*2.4),[t*9,i,0],1)}};
const SPLASH=(t,x,y,z,s=1)=>{if(t<0||t>1.6)return;for(let i=0;i<60;i++){const a=h1(i,1)*6.28,v=s*(.4+1.6*h1(i,2)),up=s*(5+8.5*h1(i,3)),Y=up*t-9*t*t*1.1;if(Y<0)continue;const r=s*(.035+.055*h1(i,4))*clamp(2-t*1.1);const m=obj('dr'+i,x+Math.cos(a)*v*t,y+Y,z+Math.sin(a)*v*t+.4,[0,0,0],1);m.scale.set(r,r*1.5,r)}for(let i=0;i<34;i++){const a=h1(i,6)*6.28,v=s*(.2+.75*h1(i,7)),Y=s*(3.5+6.5*h1(i,8))*t-9.4*t*t;if(Y<.55)continue;spr(x+Math.cos(a)*v*t,y+Y,z+Math.sin(a)*v*t+.4,s*(.42+.40*h1(i,9))*(1+.5*t),[1.5,1.6,1.68],.85*clamp(1.5-t),i)}for(let i=0;i<16;i++){const a=i*.393,r=s*(.5+1.7*t),q=s*(.26+.06*h1(i,5))*(1+.8*t);const m=obj('fo'+i,x+Math.cos(a)*r,y+.05,z+Math.sin(a)*r,[0,a,0],1);m.scale.set(q*1.1,q*.10,q*1.7)}};
const BMB=(n,x,y,z,r)=>{const g=obj(n,x,y,z,r,1);g.updateMatrixWorld();return g};
// trio in the cockpits. o.d[i] = target x on the disc, o.k peck 0..1
const TRIO=(f,o)=>{[0,1,2].forEach(i=>{const x=[-1.15,0,1.15][i],q=(o.p&&o.p[i])||{};PJN('p'+i,x,.31+(q.y||0),-.12,(o.d?o.d[i]*.55:0)+(q.ry||0),{f:f+i*7,open:1,peck:(o.k?o.k[i]:0),...q});const D=obj('dsc'+i,x,1.0,.86,[0,0,0],1);D.dot(o.d?o.d[i]*.2:0,.02,o.d?1:0)})};
const SKL=(f,n,p)=>put(n,...p.at,{f:9,open:1,brow:.6,...p});
const HATM=v=>{ch.o1h.mk.visible=!!v};
const POPS=(t,x,y,z,s=.6)=>{if(t<0||t>.45)return;for(let i=0;i<9;i++){const a=i*.7,q=1-Math.exp(-t*9);spr(x+Math.cos(a)*q*s,y+Math.sin(a)*q*s,z,.12*(1-t),[1.6,1.5,1.2],1-t*2.2,i)}};
// the flock circles
const FLK=(f,x,y,z,s)=>{['p3','p4','p5','p6','p7'].forEach((n,i)=>{const a=f*.045+i*1.25,r=2.2+.5*(i%2);FLY(n,x+r*Math.cos(a),y+.5*Math.sin(a*1.7+i),z+r*.6*Math.sin(a),-a,f+i*5,s*.8)})};
// pigeon + training screen on a table of height y at (x,z). o.pk peck, o.hit lamp, o.p extra pose
const RIG=(f,o,b,y,z,sz)=>{const j=o.jit||0;PJN(b,-.38,y,z+.12,PI/2-.35+(o.p&&o.p.ry||0),{f:9,open:1,peck:(o.pk||0)*.62,...(o.p||{})});obj('scr0',.55+j*Math.sin(f*2.7),y+.80,z,[0,-PI/2+.62,(o.rz||0)],.8).hit(o.hit||0)};
const PSC=(f,o)=>RIG(f,o,'p0',1.0,0);
const DEMO=(f,o)=>RIG(f,o,'p0',1.07,-1.0);
const YSC=(f,o)=>RIG(f,o,'p0',.905,1.4);
// folder on the table and a stamp coming down at frame h, held by person n
const STAMP=(f,fo,h,n)=>{const F=obj(fo,0,1.085,-1.22,[0,.08,0],.5);F.C.visible=f>=h;const k=f<h?1-Math.pow(1-seg(f,h-5,h),2):1-io(seg(f,h+5,h+12)),up=f<h?1:.8;const g=put(n,0,0,-1.80,0,{f:9,open:.8,brow:-.4,angry:.7,frown:1,l:'hip',r:L3([.52,1.72*up+(1-up)*1.6,.40],[.10,1.585,.60],k),nod:.24});const q=g.localToWorld(V(...g.hr));obj('stp',q.x-.01,q.y-.355,q.z+.02,[0,0,0],.62);dust((f-h)/30,0,1.15,-1.05,.6,9)};
