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
const CT=(foc=[0,0,0],rg=9,nd)=>{if(!nd)obj('dock',0,0,0);ST.court.visible=sky.visible=true;sc.background=null;skyM.uniforms.sd.value=SUN0;skyM.uniforms.st.value=0;sc.fog.color.set('#e8cfae');sc.fog.near=70;sc.fog.far=430;mood(V(.42,.80,.60).normalize(),'#ffe0b8',2.9,'#fff0d8','#9a7a58',1.05,.55,.98,foc,rg);lamp(0,'#ffcf90',16,[0,4.6,1.0]);lamp(1,'#ffd9a8',9,[3.2,3.2,3.6]);lamp(2,'#bcd8f4',7,[-4.2,3.8,-4.6])};
const DOOR=(o=0)=>{const a=o*1.75;obj('dl',7.05,0,-1.38,[0,-a,0],1);const g=obj('dr',7.05,0,1.38,[0,PI+a,0],1);return g};
// judge behind his bench (platform .9); y offset lets him lean
const JU=(p,o={})=>put('jud',o.x||0,.9+(o.y||0),o.z??-4.25,o.ry||0,p);
const CLK=(p,ry=.75)=>put('clk',-4.3,.42,-2.12,ry,p);
const BOOK=(w,n)=>{const g=obj('bok',-4.3,1.30,-1.36,[.32,0,0],.95);g.show(w,n);return g};
const QU=(who,p=[.33,1.2,.5])=>HELD('qui',who,p,[.2,0,-.35],.8);
const GAV=p=>{const g=ch.jud,H=g.hr,q=rel(g,[H[0],H[1]+.05,H[2]+.02]),o=obj('gav',q.x,q.y,q.z,[0,0,0],.95),up=clamp((p[1]-1.48)*2.6,0,1.1);HQ.setFromEuler(new THREE.Euler(-up,lerp(-.3,.12,up/1.1),0,'YXZ'));o.quaternion.copy(g.quaternion).multiply(HQ);return o};
const STK=(a,b)=>{const A=V(...a),B=V(...b),g=obj('stk',0,0,0);g.position.copy(A).add(B).multiplyScalar(.5);g.lookAt(B);return g};
const HAL=(i,n)=>{const g=ch[n],q=rel(n,[.42,0,.22]);return obj('hal'+i,q.x,q.y+.02,q.z,[0,g.rotation.y-PI/2,0],.86)};
const PIG=(x,z,ry,p={},y=0)=>put('pig',x,y,z,ry,p);
const LIT=(i,x,z,ry,p={},y=0)=>put('b'+i,x,y,z,ry,p);
const HOP=(f,i=0,sp=.35,a=.14)=>a*Math.abs(Math.sin(f*sp+i*1.3));
const BEN=(o={})=>{put('w1',-5.3,0,1.7,PI/2,{open:.9,l:'hip',r:'down',...o});put('p1',-5.4,0,3.0,PI/2,{open:.9,l:'down',r:'hip',...o})};
const HN=(i,x,y,z,ry,f)=>obj('hen'+i,x,y+.05*Math.abs(Math.sin(f*.3+i*2)),z,[.12*Math.max(0,Math.sin(f*.5+i)),ry,0],1);
// small torch flame (smooth)
const smkT=(f,x,y,z)=>{for(let i=0;i<5;i++){const t=((i/5+f*.05)%1);spr(x+.04*Math.sin(i*2+f*.2),y+.42*t,z,(.17+.03*Math.sin(f*.4+i))*(1.25-t),[2.4,.95-.4*t,.12],.8*Math.sin(t*PI),0)}};
// judge without his hat (hat is part of the head mesh: a bald cap is not needed, we hide the whole head hat by swapping characters)
const HATOFF=on=>{ch.jud=on?ch.jud2:ch.jud1};
// clerk writes word W: n letters done, his hand holds the quill
const WRITE=(f,W,n,m,w)=>{BOOK(W,n);const q=P.bok.localToWorld(V(.13+.125*n+w*.5,.12,.05));const Q=obj('qui',q.x,q.y,q.z,[-.55,0,-.22],.8);const pp={f:9,open:.95,brow:.4,mouth:m,l:[-.42,1.09,.56],nod:.16,gy:-1,gx:.25};CLK({...pp,r:'down'},0);const g=Q.localToWorld(V(.01,.2,0)),t=ch.clk.worldToLocal(g);CLK({...pp,r:[t.x+.02,t.y-.07,t.z-.05]},0)};
