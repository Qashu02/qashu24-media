const lp=(g,p)=>g.localToWorld(V(...p));
// ---------------- flying tank helpers
const rO=new THREE.Object3D(),rope=(a,b,sag=0,wob=0,f=0)=>{const im=P.RP;im.visible=true;const n=48,A=V(...a),B2=V(...b);const pt=i=>{const t=i/n,q=A.clone().lerp(B2,t);q.y-=sag*4*t*(1-t);q.y+=wob*Math.sin(t*14+f*.9)*t;q.z+=wob*Math.cos(t*11+f*.7)*t;return q};let p=pt(0);for(let i=0;i<n;i++){const q=pt(i+1),d=q.clone().sub(p);rO.position.copy(p).addScaledVector(d,.5);rO.scale.set(2.8,d.length()*1.03,2.8);rO.quaternion.setFromUnitVectors(V(0,1,0),d.normalize());rO.updateMatrix();im.setMatrixAt(i,rO.matrix);p=q}im.instanceMatrix.needsUpdate=true};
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
const RLL=[['#fff0d8',6,[2.6,3.4,3.6]],['#dff0ff',5,[-3,3.4,2]]];
const WAI=(foc=[0,1,0],rg=7)=>{STD();ROOM('wai',foc,rg,2.3,{L:RLL})};const CLI=(foc=[0,1,0],rg=6)=>{STD();ROOM('cli',foc,rg,2.3,{L:RLL})};
const ZOO=(f,foc=[0,1,0],rg=11)=>{STD();ext('zoo',foc,rg);ST.zoo.position.z=-5.6;ch.leo.kit(0,0,0)};
const FACE=()=>{};
const SHA=(i,n)=>HELD('sg'+i,n,[0,1.895,.305],[0,0,0],1);
const TING=(f,a,i,x,y,z,s=1)=>{const t=(f-a)/14;if(t<0||t>1)return;obj('st'+i,x,y,z,[0,0,t*1.6],Math.max(.01,s*Math.sin(t*PI)))};
const FAINT=(n,x,z,ry,k,p={})=>{const g=put(n,x,lerp(0,.27,k)+.25*Math.sin(k*PI),z,ry,{f:9,open:k>.5?.05:1,brow:1,mouth:k>.5?.3:.8,l:k>.4?[-.6,1.5,.1]:'ear',r:k>.4?[.6,1.5,.1]:'ear',...p});g.rotation.order='YXZ';g.rotation.set(-k*PI/2*.98,ry,0);g.updateMatrixWorld();return g};
const DOOR=(x,z,o)=>{const g=obj('doorP',x,0,z,[0,0,0],1);g.D.rotation.y=-1.9*o};

// put both hands on world points
const GRIP=(n,x,y,z,ry,p,a,b)=>{put(n,x,y,z,ry,p);const g=ch[n],q=v=>{const w=g.worldToLocal(v.clone());return[w.x,w.y,w.z]};const A=q(a),B2=q(b);return put(n,x,y,z,ry,{...p,l:A[0]<B2[0]?A:B2,r:A[0]<B2[0]?B2:A})};

const LAMPS=L=>{RN.R.lamps=L.slice(0,9).map(([p,c,w,fg])=>({p:Array.isArray(p)?V(...p):p,c,w,fg:fg??1}));LP.forEach((l,i)=>{const q=RN.R.lamps[i];l.intensity=q?q.w*22:0;if(q){l.position.copy(q.p);l.color.setRGB(...q.c)}})};
const WM=[1,.62,.28],CO=[.55,.72,1];
const SKYS={
 nite:{a:'#04081c',b:'#0d1f4e',c:'#2c4a86',sd:[-.42,.30,-.85],sc:[1.5,1.65,2.0],ss:.045,st:1,cl:.45,cc:'#27365c',sun:['#9fbcff',1.15],dir:[-.55,.75,.25],hs:'#4a68b0',hg:'#141a2a',hi:.34,env:.05,ex:1.12,deep:'#06202e',hc:[.045,.085,.18],amb:[.055,.085,.17],dn:.013,bc:[.30,.46,.80],am:[.010,.018,.040],bk:[-40,28,-90,1.2]},
 gold:{a:'#2f64b4',b:'#e88a5a',c:'#ffc070',sd:[-.32,.10,-.94],sc:[5.5,3.2,1.5],ss:.055,st:0,cl:.75,cc:'#f08a5a',sun:['#ffb070',4.4],dir:[-.62,.42,.40],hs:'#a8bfff',hg:'#8a5a40',hi:.95,env:.42,ex:.98,deep:'#0d3f55',hc:[.95,.50,.27],amb:[.34,.30,.32],dn:.0065,bc:[1.0,.52,.22],am:[.05,.035,.03],bk:[-30,10,-90,1.5]},
 day:{a:'#2f74c8',b:'#7fb8ea',c:'#d8ecf6',sd:[.5,.6,-.6],sc:[3,2.8,2.4],ss:.04,st:0,cl:.8,cc:'#ffffff',sun:['#fff0d8',4.2],dir:[.5,.8,.6],hs:'#bcd8ff',hg:'#7a8a8a',hi:1.1,env:.55,ex:.95,deep:'#0b5a72',hc:[.62,.78,.88],amb:[.42,.46,.50],dn:.003,bc:[.6,.7,.8],am:[.06,.07,.08],bk:[20,30,-90,.6]},
 dawn:{a:'#5f86c0',b:'#e8b8b0',c:'#ffe0b8',sd:[.25,.09,-.96],sc:[4.2,3.0,2.0],ss:.05,st:0,cl:.5,cc:'#f4b8a8',sun:['#ffd0a0',3.0],dir:[.55,.50,.45],hs:'#c8d4f4',hg:'#8a7a78',hi:1.0,env:.42,ex:.98,deep:'#1d5a68',hc:[.86,.68,.58],amb:[.36,.35,.38],dn:.022,bc:[.95,.66,.44],am:[.075,.066,.070],bk:[24,10,-80,1.2]},
 dusk:{a:'#1d2a66',b:'#8a4a86',c:'#ff9a5a',sd:[.40,.06,-.90],sc:[4.4,2.0,.9],ss:.05,st:.5,cl:.7,cc:'#a84a6a',sun:['#ff9a60',2.6],dir:[.65,.42,.45],hs:'#8a90e0',hg:'#5a3a40',hi:.72,env:.24,ex:1.05,deep:'#122c4a',hc:[.55,.28,.26],amb:[.20,.17,.25],dn:.010,bc:[.95,.42,.24],am:[.030,.022,.035],bk:[34,8,-80,1.4]},
 storm:{a:'#070b16',b:'#141f34',c:'#2f4258',sd:[-.3,.4,-.9],sc:[.3,.36,.5],ss:.02,st:0,cl:1,cc:'#26344a',sun:['#a8c0e8',.95],dir:[-.45,.8,.45],hs:'#5a78a8',hg:'#1a2430',hi:.50,env:.07,ex:1.15,deep:'#0c2c36',hc:[.075,.11,.16],amb:[.085,.11,.16],dn:.011,bc:[.34,.46,.68],am:[.014,.020,.032],bk:[-20,30,-90,1.0]},
 ice:{a:'#0a1a44',b:'#2f5a9a',c:'#a8c8e8',sd:[.38,.34,-.86],sc:[2.2,2.4,2.8],ss:.05,st:.8,cl:.35,cc:'#5a7ab0',sun:['#c8dcff',2.1],dir:[.55,.70,.45],hs:'#7aa0e8',hg:'#8a9ab8',hi:.75,env:.16,ex:1.05,deep:'#123',hc:[.36,.50,.68],amb:[.24,.32,.46],dn:.010,bc:[.55,.72,1.0],am:[.022,.032,.055],bk:[34,30,-90,1.0]}};
const LK=(f,n,o={})=>{const s={...SKYS[n],...o},d=obj('dom',0,0,0),U=d.U;d.position.copy(cam.position);sky.visible=false;sc.background=null;sc.fog.near=5000;sc.fog.far=9000;U.a.value.set(s.a);U.b.value.set(s.b);U.c.value.set(s.c);U.cc.value.set(s.cc);U.sd.value.set(...s.sd);U.sc.value.set(...s.sc);U.ss.value=s.ss;U.st.value=s.st;U.cl.value=s.cl;U.t.value=f/30;U.fl.value=s.fl||0;if(s.fd)U.fd.value.set(...s.fd);
 mood(V(...s.dir).normalize(),s.sun[0],s.sun[1]*(1),s.hs,s.hg,s.hi*(1+.9*(s.fl||0)),s.env,s.ex,s.foc||[0,3,0],s.rg||20);for(const q of PL)q.intensity=0;
 const w=obj('lake',s.wx||0,s.wy||0,s.wz||0).U;w.amp.value=s.amp??.35;w.rp.value=s.rp??1;w.mode.value=s.mode||0;w.rain.value=s.rain||0;w.deep.value.set(s.deep);w.hc.value.setRGB(...s.hc);w.hd.value=s.hd||240;w.amb.value.set(...s.amb).multiplyScalar(1+1.3*(s.fl||0));w.S1.value.set(0,0,0);
 const g=RN.fogU();g.dn.value=s.dn;g.bc.value.set(...s.bc);g.am.value.set(...s.am).multiplyScalar(1+2*(s.fl||0));g.bk.value.set(...s.bk);g.cn.value=s.cn||0;g.gz.value=s.gz??.12;LAMPS([])};
const FOGIN=(dn,am,L)=>{const g=RN.fogU();g.dn.value=dn;g.am.value.set(...am);g.bk.value.set(0,9,-78,0);g.cn.value=0;g.gz.value=.05;LAMPS(L)};
const SM=(f,g,n=11,s=1,wx=-.9)=>{for(const q of g.smoke){const p=g.localToWorld(q.clone());for(let i=0;i<n;i++){const t=((i/n+f*.011)%1);spr(p.x+wx*t*t*7*s+.3*Math.sin(i*2.4+f*.02)*t,p.y+t*6.2*s,p.z+.4*Math.cos(i*1.7)*t,(.55+2.5*t)*s,[.36,.34,.36],.42*(1-t)*clamp(t*9),i+t*.8)}}};
// the rolling ship. o: ry, rot (drum), y, rz, rx, wake, lan
const SHIP=(f,x,z,o={})=>{const g=obj('ship',x,o.y??.12*Math.sin(f*.05),z,[0,0,0],1);g.nm.visible=true;g.rotation.order='YXZ';g.rotation.set(o.rx||0,o.ry||0,o.rz||0);g.D.rotation.x=o.rot||0;g.updateMatrixWorld();const w=P.lake.U;if(P.lake.visible){w.S0.value.set(x,z,Math.cos(o.ry||0),Math.sin(o.ry||0));w.S1.value.set(13.2,3.4,o.wake??.35)}
 const l=o.lan??1;if(l>0)LAMPS([[g.localToWorld(g.lan[1].clone()),WM,1.35*l,1.1],[g.localToWorld(V(15.6,8.2,0)),WM,.95*l,1.0],[g.localToWorld(g.lan[0].clone()),WM,1.0*l,.9],...(o.L||[])]);if(o.smoke)SM(f,g,11,1,o.wx??-.9);return g};
const SL=(x,y,z)=>P.ship.localToWorld(V(13+x,y,z)).toArray();
const ON=(n,lx,lz,ry,p={},dy=0)=>{const w=P.ship.localToWorld(V(13+lx,RL.DK+dy,lz)),g=put(n,w.x,w.y,w.z,0,{f:9,open:.9,...p});g.quaternion.copy(P.ship.quaternion).multiply(HQ.setFromEuler(HE.set(0,PI/2+ry,0)));g.updateMatrixWorld();return g};
const DUCK=(f,x,y,z,ry,s=1,p={})=>{const g=obj('duck',x,y,z,[p.rx||0,ry,p.rz||0],s);g.pose(f,p);g.updateMatrixWorld();return g};
const SPL=(f,x,z,w,n=16,s=1,c=[.9,.95,1])=>{for(let i=0;i<n;i++){const t=((h1(i,1)+f*.045*(1+.5*h1(i,2)))%1),a=h1(i,3)-.5;spr(x+a*w,.1+2.2*s*t*(1-t)*4*.6*(0.5+h1(i,4)),z+(h1(i,5)-.5)*1.5*s,(.22+.55*t)*s,c,.42*(1-t)*clamp(t*8),i)}};
// foam thrown up along the drum (world space along the axis)
const DS=(f,side,n=26,s=1,c=[.9,.95,1])=>{for(let i=0;i<n;i++){const t=((h1(i,1)+f*.04*(1+.5*h1(i,2)))%1),p=P.ship.localToWorld(V((h1(i,3)-.5)*26,.1+2.0*s*4*t*(1-t)*(.4+.6*h1(i,4)),side*(3.9+1.4*t)));spr(p.x,Math.max(.1,p.y),p.z,(.28+.75*t)*s,c,.40*(1-t)*clamp(t*8),i)}};
const PIER=(x,y,z,ry=0)=>{const s=ST.pier;s.visible=true;s.position.set(x,y,z);s.rotation.y=ry;s.updateMatrixWorld();return s};
const TOWN=(x,z,ry=0)=>{const s=ST.town;s.visible=true;s.position.set(x,0,z);s.rotation.y=ry;return s};
const KQ=(f,hs,k=1)=>{let a=[0,0,0];for(const h of hs){const t=(f-h)/30;if(t>=0&&t<1.2)a=add(a,S3(f*1.15,shk(t,k)))}return a};
const RAIN=(f,s=1,sl=.1,I=1)=>{cam.updateMatrixWorld();P.rn2.visible=true;P.rn2.run(f,cam,s,sl,I)};const SNOW=(f,s=1)=>{cam.updateMatrixWorld();P.snw.visible=true;P.snw.run(f,cam,s)};
const ENG=(f,k)=>{ST.eng.visible=true;sc.background=new THREE.Color('#040507');sc.fog.near=5000;sc.fog.far=9000;mood(V(.35,.8,.8).normalize(),'#b8c8ff',.55,'#8a98c0','#2a1c18',.95,.16,1.16,[0,2,0],8);const w=.92+.05*Math.sin(f*.9)+.04*Math.sin(f*1.7);ST.eng.F.material.color.setRGB(5.5*k*w+.05,1.9*k*w+.03,.32*k*w+.02);ST.eng.C.visible=false;const l=obj('lake',0,.02,-1).U;l.mode.value=2;l.rain.value=0;l.amb.value.set(.05,.055,.075);l.hd.value=900;l.hc.value.setRGB(0,0,0);l.S1.value.set(0,0,0);FOGIN(.030,[.006,.007,.010],[[[0,1.8,-2.2],[1,.42,.10],1.7*k*w,1.1],[[0,4.6,2.2],WM,1.15,.2]])};
const ICI=()=>{const g=P.ici;g.visible=true;g.position.copy(P.ship.position);g.quaternion.copy(P.ship.quaternion);g.scale.setScalar(1)};
// rowing boat: Frederick rows, a partner sits, the duck is the captain
const BOAT=(f,x,z,ry,n)=>{const y=wvh(x,z,f)+.10,b=obj('rwb',x,y,z,[.05*Math.sin(f*.2),ry,.05*Math.sin(f*.16)],1.55);b.updateMatrixWorld();P.lake.U.S0.value.set(x,z,Math.cos(ry),Math.sin(ry));P.lake.U.S1.value.set(3.0,.9,.25);const s=Math.sin(f*.24),c=Math.cos(f*.24),at=(p,nm,r,q)=>{const w=lp(b,p),g=put(nm,w.x,w.y-.50,w.z,ry+r,{f:9,sit:1,...q});return g};
 at([-.1,.36,0],'fk',-PI/2,{open:1,brow:.6,sad:.5,mouth:.45,nod:.10+.16*s,bob:.05*s,l:[-.36,1.30+.06*c,.50+.18*s],r:[.36,1.30+.06*c,.50+.18*s]});at([-1.5,.36,0],'sk',PI/2,{open:.5,brow:.1,l:n>1?'fold':'chin',r:'down',turn:.2*s});
 for(const e of[0,1]){const S_=e?1:-1,h=lp(ch.fk,[S_*-.36*-1,1.30+.06*c,.50+.18*s]),d=lp(b,[.55*0-.55-.9*s,-.28+.32*Math.max(0,c),S_*(ry>1.6?-1:1)*0+S_*2.0]);const side=lp(b,[0,0,S_]).sub(lp(b,[0,0,0])).dot(h.clone().sub(lp(b,[0,0,0])))>0?1:-1;const d2=lp(b,[-.55-.9*s,-.25+.40*Math.max(0,c),S_*side*1.75]);const o=obj('oar'+e,0,0,0,[0,0,0],1.0),v=d2.clone().sub(h).normalize();o.quaternion.setFromUnitVectors(V(0,-1,0),v);o.position.copy(h).addScaledVector(v,1.15)}
 for(let i=0;i<(n>1?3:0);i++){const w=lp(b,[.75+.35*i,.22,(i%2-.5)*.35]);obj('sck'+i,w.x,w.y,w.z,[0,ry+i,0],.95)}{const w=lp(b,[n>1?1.95:1.7,.50,0]);DUCK(f,w.x,w.y,w.z,ry+PI/2-(n>1?.6:-.5),1.15,{hat:1,quack:Math.sin(f*.24)>.6?.7:0,nod:.05*s})}};
const wvh=(x,z,f)=>RL.wv(x,z,f,P.lake.U.amp.value);

const SHE=(f,ex,ez,o={})=>SHIP(f,ex-Math.cos(o.ry||0)*13,ez+Math.sin(o.ry||0)*13,o);

// ---------- characters keep their own clean colours: they are drawn again in neutral white light and laid over the finished background
let LKM=null;let CHP,CM,CC2,NM0,NM1;const chInit=()=>{const o={samples:4,type:THREE.HalfFloatType};CM=new THREE.WebGLRenderTarget(SW,SH2,o);CC2=new THREE.WebGLRenderTarget(SW,SH2,o);NM0=new THREE.MeshBasicMaterial({color:'#000000',fog:false});NM1=new THREE.MeshBasicMaterial({color:'#ffffff',fog:false});CHP=new ShaderPass({uniforms:{tDiffuse:{value:null},m:{value:null},c:{value:null},on:{value:1}},vertexShader:`varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec2 v;uniform sampler2D tDiffuse,m,c;uniform float on;vec3 S(vec3 x){return mix(x*12.92,1.055*pow(max(x,vec3(1e-5)),vec3(.41667))-.055,step(.0031308,x));}void main(){vec4 b=texture2D(tDiffuse,v),q=texture2D(c,v);float a=clamp(texture2D(m,v).r,0.,1.);vec3 k=q.a>.01?q.rgb/q.a:b.rgb;float l=dot(k,vec3(.3,.59,.11));k=max(vec3(0.),mix(vec3(l),k,1.26))*1.12;k=k/(1.+max(vec3(0.),k-.72)*.62);gl_FragColor=vec4(mix(b.rgb,clamp(S(k),0.,1.),a*on),1.);}`});CHP.uniforms.m.value=CM.texture;CHP.uniforms.c.value=CC2.texture;return CHP};
const chPre=()=>{const C_=Object.values(ch).filter(c=>c.visible),hd=[];sc.traverse(o=>{if(o.visible&&(o.isSprite||o.userData.noAO||o.userData.nd)){hd.push(o);o.visible=false}});const bg=sc.background,ot=[];sc.background=null;const ac=ren.autoClear;ren.autoClear=false;ren.setClearColor(0,0);
 ren.shadowMap.autoUpdate=false;C_.forEach(c=>c.visible=false);sc.overrideMaterial=NM0;const lky=P.lake.position.y;if(LKM!==null){P.lake.visible=true;P.lake.position.y=LKM;P.lake.updateMatrixWorld()}ren.setRenderTarget(CM);ren.clear();ren.render(sc,cam);if(LKM!==null){P.lake.position.y=lky;P.lake.updateMatrixWorld();P.lake.visible=false}C_.forEach(c=>c.visible=true);for(const o of[...Object.values(ST),...Object.values(P)])if(o.visible){ot.push(o);o.visible=false}sc.overrideMaterial=NM1;ren.render(sc,cam);sc.overrideMaterial=null;ren.shadowMap.autoUpdate=true;
 const K_=[sun.color.clone(),sun.intensity,hemi.color.clone(),hemi.groundColor.clone(),hemi.intensity,sc.environmentIntensity,sun.position.clone(),PL.map(l=>l.intensity),LP.map(l=>l.intensity),sun.target.position.clone()];sun.color.set('#ffffff');hemi.color.set('#ffffff');hemi.groundColor.set('#d8d4d0');sun.intensity=2.05;hemi.intensity=1.25;sc.environmentIntensity=.22;PL.forEach(l=>l.intensity=0);LP.forEach(l=>l.intensity=0);const r=V(1,0,0).applyQuaternion(cam.quaternion),b=V(0,0,1).applyQuaternion(cam.quaternion);sun.position.copy(sun.target.position).addScaledVector(b,26).addScaledVector(r,-16).add(V(0,V(0,1,0).applyQuaternion(cam.quaternion).y<-.2?-26:26,0));if(V(0,1,0).applyQuaternion(cam.quaternion).y<-.2){hemi.color.set('#d8d4d0');hemi.groundColor.set('#ffffff')}
 ren.setRenderTarget(CC2);ren.clear();ren.render(sc,cam);ren.setRenderTarget(null);sun.color.copy(K_[0]);sun.intensity=K_[1];hemi.color.copy(K_[2]);hemi.groundColor.copy(K_[3]);hemi.intensity=K_[4];sc.environmentIntensity=K_[5];sun.position.copy(K_[6]);K_[7].forEach((v,i)=>PL[i].intensity=v);K_[8].forEach((v,i)=>LP[i].intensity=v);
 ot.forEach(o=>o.visible=true);hd.forEach(o=>o.visible=true);sc.background=bg;ren.autoClear=ac};
const PS={dusk:{dn:.017,sd:[.16,.12,-.95],sc:[4.4,2.2,1.0],sun:['#ffb27a',2.9],dir:[.45,.62,.35],hi:1.45,hs:'#a0aef0',hg:'#5a4048',env:.22,ex:1.10,bk:[10,14,-86,1.5],a:'#22388a',b:'#c06a96',c:'#ffb070',amb:[.2,.18,.26]},
 gold:{dn:.010,sd:[.18,.16,-.95],sc:[5.0,3.4,1.8],sun:['#ffc890',4.4],dir:[.50,.62,.45],hi:1.7,hs:'#bccaff',hg:'#8a6a50',env:.40,ex:1.0,bk:[12,18,-86,1.3],bc:[1,.62,.30],a:'#3a78c8',b:'#f0a878',c:'#ffd9a0',amb:[.36,.32,.32]},
 nite:{dn:.020,sd:[-.25,.42,-.9],sc:[1.6,1.8,2.2],sun:['#9fb8ff',1.7],dir:[-.45,.7,.45],hi:.95,hs:'#6a86d8',hg:'#2a2a40',env:.12,ex:1.15,bk:[-20,24,-86,1.2],bc:[.34,.48,.85],a:'#050a22',b:'#122a66',c:'#3a5aa0',amb:[.09,.12,.22],st:1}};
const PAR=(f,z,key='dusk',o={})=>{LK(f,key,{mode:3,foc:[0,2,z],rg:12,hd:500,cn:.35,gz:.10,...PS[key],...o});ST.par.visible=true;RN.R.hide=[ST.par.st];const L=ST.par.L.map(p=>[p,Math.abs(p.z-(z+1))]).sort((a,b)=>a[1]-b[1]).slice(0,7);LAMPS(L.map(([p])=>[p,[1,.60,.25],key==='gold'?.8:1.15,1]))};
const ATL=(f,o={})=>{LK(f,'dusk',{mode:4,foc:[0,1.5,0],rg:8,dn:.022,sun:['#ffd8a8',2.0],dir:[.45,.9,.65],hi:.85,hs:'#c8d0f0',hg:'#6a4a38',env:.16,ex:.98,amb:[.17,.14,.13],bk:[0,5,-9,.9],bc:[1,.70,.40],am:[.010,.009,.010],hd:9000,gz:.02,cn:.8,...o});P.dom.visible=false;sc.background=new THREE.Color('#0c0a0a');const U=P.lake.U;U.tA.value.set('#a08a70');U.tB.value.set('#86705a');U.ts.value=1.15;ST.atl.visible=true;RN.R.hide=[];LAMPS(ST.atl.L)};
const FAI=(f,o={})=>{LK(f,'dusk',{mode:4,foc:[0,2,0],rg:10,dn:.0045,sun:['#ffe2bc',1.7],dir:[.4,.85,.6],hi:.95,hs:'#c0ccff',hg:'#7a5a48',env:.24,ex:1.0,amb:[.20,.18,.22],bk:[0,18,-60,1.2],hd:9000,gz:.03,cn:.6,...o});const U=P.lake.U;U.tA.value.set('#e8dcc8');U.tB.value.set('#5a6a72');U.ts.value=1.6;const S=ST.fai;S.visible=true;S.W.forEach((w,i)=>w.rotation.z=f*.05*(i?1:-1));RN.R.hide=[];obj('mobF',0,0,0);P.mobF.run(f,.8);obj('mobB',0,0,0);P.mobB.run(f,.7);LAMPS(S.L)};
// the car. d = distance rolled. o: x,y,z,ry, A/B dog poses (null = no dog), H rider pose (null = none), s sausage 0..1, sp running speed
const CYN=(f,d,o={})=>{const sp=o.sp??1,b=(o.still?0:1)*(.02*Math.sin(f*1.1)+.012*Math.sin(f*2.3)),g=obj('cyn',o.x||0,(o.y||0)+b,o.z||0,[0,o.ry||0,0],1);g.rotation.z=o.rz||0;g.W.forEach(w=>w.rotation.x=d/PA.WR);g.F.rotation.x=d/.42;g.updateMatrixWorld();const q=p=>g.localToWorld(V(...p)),ry=o.ry||0;
 [-1,1].forEach((s,i)=>{const n=i?'dB':'dA',e=i?o.B:o.A;if(e!==null){const w=q([s*PA.WX,.215,.06]),r=f*.95*sp+i*1.7;const D=put(n,w.x,w.y+(o.still?0:.05*Math.abs(Math.sin(r))),w.z,ry,{f,walk:o.still?undefined:r,wa:1.75,lean:.06,tongue:1,mouth:.45+.25*Math.sin(f*.5+i),wag:1,open:1,brow:.8,gy:.15,nod:-.02+.05*Math.sin(r*2),ears:.4+.25*Math.sin(r),bob:.02*Math.sin(r*2),ew:1,turn:i?.10*Math.sin(f*.09):-.1,...(e||{})});D.scale.setScalar(1.06);D.updateMatrixWorld()}
  if((o.s??1)>0){const t=q([s*1.18,PA.WR+.95,2.35]);const k=obj('sau'+i,t.x,t.y,t.z,[.16*Math.sin(f*.33+i),ry,.10*Math.sin(f*.27+i)],1);k.scale.setScalar(Math.max(.01,o.s??1))}});
 if(o.H!==null){const m=q([0,PA.WR+.50,-.04]);put('hu',m.x,m.y-.66,m.z,ry,{f:9,sit:1,open:1,brow:.6,mouth:.3+.15*Math.sin(f*.3),l:[-.28,1.12+.02*Math.sin(f*1.1),.62],r:[.28,1.12,.62],tilt:.05*Math.sin(f*.21),nod:-.02,...(o.H||{})})}return g};
const ATT=(n,H,p,r=[0,0,0],s=1)=>{H.updateWorldMatrix(true,false);const o=obj(n,0,0,0,[0,0,0],1),w=H.localToWorld(V(...p)),q=new THREE.Quaternion();H.getWorldQuaternion(q);const c=new THREE.Vector3();H.getWorldScale(c);o.position.copy(w);o.quaternion.copy(q).multiply(HQ.setFromEuler(HE.set(...r)));o.scale.setScalar(s*c.x);o.updateMatrixWorld();return o};
const SEATD=(f,o={})=>{const g=P.cyn,q=p=>g.localToWorld(V(...p));if(o.up){const w=q([0,PA.WR+.48,.0]),c=obj('cus',w.x,w.y,w.z,[0,o.ry||0,0],1);c.scale.set(1,o.up+.05,1)}[['dA',-.27],['dB',.27]].forEach(([n,x],i)=>{const w=q([x,PA.WR+.47+(o.up||0),.02]);const D=put(n,w.x,w.y,w.z,o.ry||0,{f,st:1,open:1,brow:.6,wag:1,ears:.6,turn:i?-.08:.08,mouth:.25,tongue:1,nod:.03*Math.sin(f*.4+i),...(i?o.B:o.A)});D.scale.setScalar(.84);D.updateMatrixWorld()});ATT('tht',ch.dA.H,[0,.27,-.02],[-.10,0,.12],.80);ATT('shd',ch.dB.H,[0,.115,.30],[0,0,0],.98)};
// people running inside the wheels
const MEN=(f,sp,L)=>{const g=P.cyn;L.forEach(([n,s,p])=>{const w=g.localToWorld(V(s*PA.WX,.235,.46));put(n,w.x,w.y+.05*Math.abs(Math.sin(f*sp)),w.z,g.rotation.y,{f:9,open:1,brow:1,sad:.7,walk:f*sp,mouth:.5,nod:.05,l:[-.26,1.15+.12*Math.sin(f*sp),.42],r:[.26,1.15-.12*Math.sin(f*sp),.42],...p})})};
const CR=(x,z,a,b,fov=50,roll=0)=>C([x+a[0],a[1],z+a[2]],[x+b[0],b[1],z+b[2]],fov,roll);
const LK2=(f,n,x,zz,tx,tz,o)=>{const a=Math.atan2(tx-x,tz-zz);put(n,x,Math.abs(x)>4.85?.17:.03,zz,a,{f:9,open:1,brow:.9,mouth:.35,...o})};
const PEOPLE=(f,z,o={})=>{LK2(f,'c0',-5.7,z+2.5,0,z,{l:'chin',r:'chin',...o});LK2(f,'c2',-5.5,z-2,0,z,{l:'hip',r:'chin',...o});LK2(f,'c5',5.6,z+4.5,0,z,{l:'up',r:'up',...o});LK2(f,'c7',5.5,z-3,0,z,{r:[.42,2.1+.1*Math.sin(f*.5),.1],...o})};

// ================= bat hotel
const DK={dusk:{dn:.012,sd:[.30,.10,-.95],sc:[4.6,2.2,1.0],sun:['#ffb27a',2.7],dir:[.50,.60,.55],hi:1.25,hs:'#9aa8f0',hg:'#5a4a40',env:.24,ex:1.08,bk:[26,12,-86,1.5],a:'#20347e',b:'#b0608e',c:'#ffa868',amb:[.2,.18,.26],st:.6},
 gold:{dn:.009,sd:[.30,.17,-.95],sc:[5.0,3.4,1.8],sun:['#ffcc94',4.2],dir:[.55,.62,.55],hi:1.5,hs:'#bccaff',hg:'#7a7250',env:.40,ex:1.0,bk:[26,18,-86,1.2],bc:[1,.66,.34],a:'#3a78c8',b:'#f0b080',c:'#ffdca8',amb:[.36,.33,.32]},
 nite:{dn:.013,sd:[-.22,.50,-.9],sc:[2.0,2.2,2.7],ss:.06,sun:['#a8c0ff',2.1],dir:[-.45,.7,.55],hi:.95,hs:'#6a86d8',hg:'#26303a',env:.13,ex:1.15,bk:[-20,30,-86,1.3],bc:[.34,.50,.88],a:'#060c28',b:'#16307a',c:'#4468b4',amb:[.09,.13,.24],st:1},
 day:{dn:.003,sd:[.4,.55,-.7],sun:['#fff2d8',3.8],dir:[.5,.8,.6],hi:1.25,hs:'#c4dcff',hg:'#8a9a70',env:.5,ex:.95}};
const HT=(n,x,y,z,ry=0,l=1)=>{const g=obj(n,x,y,z,[0,ry,0],1);g.updateMatrixWorld();if(l&&n==='hot')LAMPS([[g.localToWorld(g.lp[0].clone()),[1,.62,.28],.38*l,.55],[g.localToWorld(g.lp[1].clone().add(V(0,.6,1.6))),[1,.72,.38],.42*l,.5],[g.localToWorld(g.lp[2].clone()),[1,.62,.28],.35*l,.6]]);return g};
const HX=.6,HZ=-8.4,HB_=()=>Math.max(-.2,ST.swa.h(HX,HZ))-.1,HH=()=>HB_();
const SWA=(f,key='dusk',o={})=>{LK(f,key,{mode:0,amp:.035,rp:.55,foc:[0,3,-4],rg:17,hd:400,cn:.4,gz:.10,deep:'#1c3a30',...DK[key],...o});ST.swa.visible=true;RN.R.hide=[];if(o.hot!==0)HT('hot',HX,HH(),HZ,0);if(key!=='gold'&&key!=='day'){P.ffy.visible=true;P.ffy.run(f)}};
const LND=(f,set,key='dusk',o={})=>{LKM=null;LK(f,key,{mode:0,amp:0,rp:0,wy:-6,foc:[0,2,-3],rg:15,hd:600,cn:.4,gz:.08,...DK[key],...o});ST[set].visible=true;RN.R.hide=[]};
const INR=(f,set,o={})=>{LKM=null;LK(f,'dusk',{mode:4,wy:o.wy??0,foc:[0,2.5,0],rg:9,dn:.016,sun:['#ffd8a8',1.7],dir:[.35,.9,.7],hi:.95,hs:'#c8d0f0',hg:'#7a5a48',env:.16,ex:1.0,amb:[.16,.13,.14],bk:[0,5,-9,.6],bc:[1,.70,.40],am:[.008,.007,.009],hd:9000,gz:.02,cn:.8,...o});P.dom.visible=false;sc.background=new THREE.Color('#0a0810');const U=P.lake.U;U.tA.value.set('#b0905e');U.tB.value.set('#5a3a30');U.ts.value=1.25;ST[set].visible=true;RN.R.hide=[];LAMPS(ST[set].L)};
const POR=(f,key='dusk',o={})=>{LK(f,key,{mode:0,amp:.03,rp:.6,wy:-.55,foc:[0,2,0],rg:9,hd:400,cn:.4,gz:.10,deep:'#1c3a30',...DK[key],...o});ST.por.visible=true;RN.R.hide=[];LAMPS(ST.por.L)};
const FB=(n,x,y,z,ry,p={},s=1,rx=0,rz=0)=>{const g=ch[n];g.scale.setScalar(s);g.visible=true;g.position.set(x,y,z);g.rotation.order='YXZ';g.rotation.set(rx,ry,rz);g.pose(p);g.updateMatrixWorld();return g};
const CEIL=5.86,BM=[-2.8,-.5,1.8,4.1];
const HNG=(f,n,x,b,ry,p={},s=1.25)=>FB(n,x,CEIL,BM[b],ry,{f,...p},s,0,PI);
const UPS=(n,x,dy,z,ry=0,s=1)=>{const g=obj(n,x,CEIL-dy,z,[0,0,0],s);g.rotation.order='YXZ';g.rotation.set(0,ry,PI);g.updateMatrixWorld();return g};
// upside down camera: written as if the ceiling were the floor (u = height above it, x mirrored back)
const UC=(a,b,fov=50,roll=0,k=1)=>C([a[0],lerp(a[1],CEIL-a[1],1),a[2]],[b[0],CEIL-b[1],b[2]],fov,PI*k+roll);
const STRM=(f,A,M_,B,o={})=>{const g=P.swm;g.visible=true;const sp=o.sp??.010,R=(o.r??2.4)*1.7,s=(o.s??1)*1.15;g.run(f,i=>{const t=((h1(i,1)+f*sp*(.8+.4*h1(i,2)))%1),q=(u)=>[0,1,2].map(k=>(1-u)*(1-u)*A[k]+2*u*(1-u)*M_[k]+u*u*B[k]),p=q(t),d=q(Math.min(1.02,t+.02)),e=o.shape?o.shape(t):Math.min(1,.12+t*1.5),a=h1(i,3)*6.28+f*.03,r=R*e*Math.sqrt(h1(i,4)),w=.16*Math.sin(f*.3+i);const dx=d[0]-p[0],dy=d[1]-p[1],dz=d[2]-p[2];return[p[0]+Math.cos(a)*r+w,p[1]+Math.sin(a)*r*.7+w,p[2]+Math.sin(a*1.7+1)*r*.8,Math.atan2(dx,dz),s*(.8+.5*h1(i,6)),-Math.atan2(dy,Math.hypot(dx,dz))*.7]},Math.round((o.n??520)*.24))};
const FLY=(f,n,x,y,z,ry,p={},s=1)=>FB(n,x,y+.10*Math.sin(f*.9+(p.ph||0)-1.6)*s,z,ry,{f,w:'fly',sp:.95,lean:.35,nod:-.30,legs:.9,open:1,...p},s);
const MQ=(f,i,x,y,z,ry,p={},s=1)=>FB('m'+i,x+.08*Math.sin(f*.5+i*2),y+.10*Math.sin(f*.37+i),z+.06*Math.cos(f*.43+i),ry,{f,...p},s);
const SICK=(f,n,i,x,z,ry,p={})=>{const r=.10*Math.sin(f*.16+i*1.8);const g=obj('rk'+i,x,.06,z,[0,0,0],1);g.rotation.order='YXZ';g.rotation.set(r,ry,0);g.updateMatrixWorld();const w=g.localToWorld(V(0,.04,-.10));const c=put(n,w.x,w.y,w.z,ry,{f:9,sit:n==='g1'?0:1,open:.45,sad:1,brow:.3,mouth:.05,l:[-.24,1.20,.46],r:[.24,1.20,.46],...p});if(n!=='g1')for(const k of[2,3])c.children[k].rotation.x=-1.45;c.rotation.order='YXZ';c.rotation.set(r,ry,0);c.updateMatrixWorld();{const b=P['bl'+i];b.visible=true;b.position.copy(g.position);b.rotation.order='YXZ';b.rotation.copy(g.rotation);b.scale.setScalar(1);b.updateMatrixWorld()}if(p.th!==0)ATT('th'+i,c.H,[0,.86,.03],[.10,0,.10],1);return c};
const SUTA=(j,n,p=[0,-.30,.16],s=1)=>{const g=ch[n],w=g.localToWorld(V(...p));const o=obj('sut'+j,w.x,w.y,w.z,[0,0,0],s*g.scale.x);o.quaternion.copy(g.quaternion);return o};
const PHO=(f,x,z,ry,o={})=>{const g=obj('pho',x,0,z,[0,ry,0],o.s||1);g.D.rotation.y=-f*.28*(o.on??1);g.C.rotation.x=-f*.35*(o.cr??0);const b=(o.on??1)*.045*Math.sin(f*1.5);g.N.scale.set(1+b,1+b,1);g.updateMatrixWorld();return g};
const HWAVE=(f,g,n=6,R0=1.6,R1=5.5,L_=8)=>{const a=g.N.localToWorld(V(0,0,-2.6)),d=g.N.localToWorld(V(0,0,-3.6)).sub(a).normalize();for(let i=0;i<n;i++){const q=((f*.05+i/n)%1),p=a.clone().addScaledVector(d,L_*q);const m=obj('rg'+i,p.x,p.y,p.z,[0,0,0],lerp(R0,R1,q)*g.scale.x);m.quaternion.setFromUnitVectors(V(0,0,1),d);m.material.opacity=.7*(1-q)*clamp(q*8)}};
const ONB=(f,n,x,y,z,ry,p,s=1)=>FB(n,x,y,z,ry,{f,...p},s);

// put a prop into the real hand (side 0 left, 1 right); r = turn in the person's frame, d = shift in the person's frame
const INH=(n,who,side,r=[0,0,0],s=1,d=[0,0,0])=>{const g=ch[who],w=g.hands[side].localToWorld(V(0,.09,.03)),o=obj(n,w.x,w.y,w.z,[0,0,0],s);HQ.setFromEuler(HE.set(...r));o.quaternion.copy(g.quaternion).multiply(HQ);o.position.add(V(...d).applyQuaternion(o.quaternion));return o};

// ================= spider socks
const TWN=(f,key='gold',o={})=>{LND(f,'twn',key,{rg:13,dn:.004,hi:1.35,bk:[14,16,-86,.45],...o})};
const LAVF=(f,key='gold',o={})=>{LND(f,'lav',key,{rg:14,dn:.003,bk:[14,16,-86,.18],sc:[2.2,1.5,.8],c:'#f8c48a',b:'#e89a70',...o});ST.lav.W.rotation.z=f*.03};
const SHP=(f,o={})=>INR(f,'shp',{wy:-6,rg:8,sun:['#ffe0b0',2.0],dir:[-.45,.9,.75],...o});
const PAL=(f,o={})=>{INR(f,'pal',{rg:13,sun:['#ffe6c4',2.0],dir:[.35,.95,.7],hi:1.15,hs:'#d0dcff',hg:'#8a6a50',env:.30,dn:.006,bk:[0,8,-13,.5],...o});const U=P.lake.U;U.tA.value.set('#efe6d6');U.tB.value.set('#4a5a72');U.ts.value=1.0};
const FAC=(f,o={})=>INR(f,'fac',{wy:-6,rg:11,...o});
const FLT=(f,o={})=>{INR(f,'flt',{wy:-6,rg:13,sun:['#ffd8a8',1.9],...o})};
const SQR=(f,o={})=>{LND(f,'sqr','dusk',{rg:24,dn:.0035,hi:1.5,sun:['#ffb98a',3.0],...o})};
const SP_=(f,n,x,y,z,ry,p={},s=1)=>FB(n,x,y,z,ry,{f,...p},s);
// silk thread between points (white rope mesh)
const THR=(...L)=>{ropes(...L)};
const FLYF=(f,i,x,y,z,ry,s=1.6)=>{const g=obj('fly'+i,x+.15*Math.sin(f*.7+i*3),y+.12*Math.sin(f*.9+i),z,[.1,ry,.15*Math.sin(f*.5+i)],s);g.flap(f+i);return g};
const NET=(f,i,n,sd=1)=>INH('net'+i,n,sd,[-.35+.35*Math.sin(f*.45+i*1.7),0,-.1],1,[0,.55,0]);
const CWD=(f,L,p={})=>L.forEach(([n,x,z,r],i)=>put(n,x,0,z,r,{f:9,open:1,brow:.9,mouth:.35+.3*Math.max(0,Math.sin(f*.4+i*1.9)),bob:.0,l:i%3===0?'up':i%3===1?[-.18,1.55+.08*Math.sin(f*.9+i),.45]:'hip',r:i%3===0?'up':i%3===1?[.18,1.55-.08*Math.sin(f*.9+i),.45]:[.45,2.0+.12*Math.sin(f*.5+i),.1],...p}));

// ================= airports in the ocean
const DK_=24;
const SEA=(f,key='gold',o={})=>{LKM=null;LK(f,key,{mode:0,amp:1.1,rp:1.0,foc:[0,20,0],rg:60,hd:620,cn:.35,gz:.06,deep:'#0d5a78',...DK[key],dn:.0006,bk:[26,18,-86,.12],...(key==='gold'?{sc:[3.4,2.2,1.1]}:{}),...o})};
const DRO=(n,x,z,ry=PI,l=0,y=0,s=1)=>{const g=obj(n,x,y,z,[0,ry,0],s);g.updateMatrixWorld();if(l){const lp=P.dro.lp;LAMPS(lp.map((q,i)=>[g.localToWorld(q.clone()),[1,.66,.32],[1.6,1.6,.8,.8][i]*l*3,1.4]))}return g};
const BI=(f,n,x,y,z,ry,rx=0,rz=0,s=1,o={})=>{const g=obj(n,x,y+.12*Math.sin(f*.3+x),z,[0,0,0],s);g.rotation.order='YXZ';g.rotation.set(rx+.02*Math.sin(f*.21+x),ry,rz+.03*Math.sin(f*.17+x));g.P.rotation.z=(o.sp??1)*f*1.35;g.updateMatrixWorld();if(o.pil){const w=g.localToWorld(V(0,-.02,-.95)),c=ch.pil;c.scale.setScalar(.92*s);c.visible=true;c.position.copy(w);c.quaternion.copy(g.quaternion).multiply(HQ.setFromEuler(HE.set(0,o.pil.yaw||0,0)));c.pose({f:9,open:1,brow:.6,mouth:.2,l:[-.22,1.05,.40],r:[.22,1.05,.40],...o.pil});c.updateMatrixWorld()}return g};
const AIR=(f,x,y,z,ry,rx=0,rz=0,s=1)=>{const g=obj('air',x,y,z,[0,0,0],s);g.rotation.order='YXZ';g.rotation.set(rx,ry,rz+.02*Math.sin(f*.12));g.P.forEach((p,i)=>p.rotation.z=f*1.5+i);g.updateMatrixWorld();return g};
const DEEP=(f,o={})=>{LKM=null;LK(f,'day',{mode:0,wy:70,amp:0,foc:[0,-36,0],rg:26,hd:9000,sun:['#c8f4ff',2.6],dir:[.15,.95,.45],hi:1.3,hs:'#7fd8f0',hg:'#1a5a7a',env:.25,ex:1.0,a:'#8fe8f4',b:'#2f9cc4',c:'#0c5078',sd:[.12,.96,-.2],sc:[2.4,3.2,3.4],ss:.16,cl:0,dn:.020,bc:[.35,.85,1.0],am:[.010,.050,.075],bk:[4,40,-60,1.6],cn:.7,gz:0,...o});ST.dep.visible=true;ST.dep.position.y=-62;RN.R.hide=[];P.fis.visible=true;for(let i=0;i<16;i++){const t=((h1(i,1)+f*.006*(1+h1(i,2)))%1);spr((h1(i,3)-.5)*22,-56+40*t,-10+22*h1(i,4),.10+.22*h1(i,5),[.8,1.1,1.2],.5*Math.sin(t*PI),0)}};
const BTH=(f,o={})=>{INR(f,'bth',{rg:8,ex:.80,dn:.004,sun:['#ffe6c0',1.35],dir:[.4,.95,.7],hi:.62,hs:'#d8e4ff',hg:'#9a8a78',env:.30,...o});const U=P.lake.U;U.tA.value.set('#f2efe6');U.tB.value.set('#3a5a72');U.ts.value=.62;LAMPS(ST.bth.L.map(([p,c,w])=>[p,c,w*.22,.12]))};
const WAL=(f,o={})=>{ST.wal.C.visible=f>@11+36;LND(f,'wal','dusk',{rg:14,dn:.012,bk:[8,20,-86,.8],...o});LAMPS(ST.wal.L);P.nts.visible=true};
const TUB=(f,o={})=>{const g=obj('tub',o.x||0,0,o.z||.6,[0,o.ry||0,0],1.18);g.scale.set(1.08,.64,1.08);g.run(f,o.a??.05);g.updateMatrixWorld();return g};
const MINI=(f,t,x=0,dy=0)=>{const w=t.localToWorld(V(x,1.16+dy,0)),g=obj('mini',w.x,w.y,w.z,[0,t.rotation.y+PI,0],.0205);g.updateMatrixWorld();return g};
const WHL=(f,x,y,z,ry,p={},s=1.6,rx=0,rz=0)=>FB('wha',x,y+.12*Math.sin(f*.12),z,ry,{f,...p},s,rx,rz);
const LAF=(f,i)=>({f:9,open:.25,brow:1,mouth:.5+.45*Math.abs(Math.sin(f*.75+i)),bob:.04*Math.abs(Math.sin(f*.75+i)),nod:-.12+.08*Math.sin(f*.75+i),tilt:.08*Math.sin(f*.3+i),l:'hip',r:i%2?[.50,1.7,.55]:[.16,1.05,.42]});

const CU=(a,b,fov=50,roll=0)=>{cam.fov=fov;cam.position.set(...a);cam.lookAt(V(...b));if(roll)cam.rotateZ(roll);cam.updateProjectionMatrix();cam.updateMatrixWorld()};

// ================= ice warship. captions are at the TOP (20%), heads stay under 30%
const HD_=16.46;
const ICS=(x=0,z=0,ry=0,l=1,y=0)=>{const g=obj('ics',x,y,z,[0,ry,0],1);g.updateMatrixWorld();if(l)LAMPS(g.lp.map((q,i)=>[g.localToWorld(q.clone()),[1,.66,.32],[2.4,2.0,2.0][i]*l,1.2]));return g};
const ON2=(x,z,y=0)=>P.ics.localToWorld(V(x,HD_+y,z));
const FT=(f,i,x,y,z,ry,rx=0,rz=0,s=1,on=1)=>{const g=obj('ft'+i,x,y,z,[0,0,0],s);g.rotation.order='YXZ';g.rotation.set(rx,ry,rz);g.P.rotation.z=on?f*1.4+i:i;g.updateMatrixWorld();return g};
const FRZ=(f,o={})=>{INR(f,'frz',{wy:-6,rg:8,ex:.92,dn:.006,sun:['#e4f0ff',1.5],dir:[.4,.95,.7],hi:.72,hs:'#b8dcff',hg:'#5a6a80',env:.30,am:[.012,.020,.030],bk:[0,5,-9,.05],bc:[.6,.85,1.2],...o});LAMPS(ST.frz.L.map(([p,c,w])=>[p,c,w*.32,.2]));for(let i=0;i<10;i++){const t=((h1(i,1)+f*.006)%1);spr((h1(i,2)-.5)*8,.2+1.2*t,-2+4*h1(i,3),1.2+1.5*t,[.8,.95,1.1],.06*Math.sin(t*PI),i+t)}};
const QUE=(f,o={})=>INR(f,'que',{wy:-6,rg:11,sun:['#ffdcb0',1.9],dir:[.4,.95,.7],hi:.95,...o});
const YRD=(f,o={})=>{LND(f,'yrd','dusk',{rg:14,dn:.010,wy:-.7,amp:.12,mode:0,rp:.8,bk:[14,12,-86,.7],...o});LAMPS(ST.yrd.L)};
const LKW=(f,o={})=>LND(f,'lkw','gold',{wy:0,amp:.02,rp:.45,mode:0,rg:20,dn:.0035,bk:[20,30,-86,.4],deep:'#2a6a8a',...o});
const LKS=(f,o={})=>LND(f,'lks','day',{wy:0,amp:.02,rp:.45,mode:0,rg:20,dn:.0018,bk:[20,40,-86,.3],deep:'#2a7a9a',...o});
const ISK={a:'#1f62b8',b:'#3f93dc',c:'#8cc6ec',hc:[.30,.55,.78],bk:[26,18,-86,0],gz:0,hd:1500};
const TST=(f,x,z,ry,m=0)=>{const g=obj('tst',x,.05*Math.sin(f*.09),z,[.012*Math.sin(f*.07),ry,.015*Math.sin(f*.08)],1);g.melt(m);return g};
const BRTH=(f,n,k=1)=>{const g=ch[n],p=g.H.localToWorld(V(0,.16,.42)),d=g.H.localToWorld(V(0,.16,1.4)).sub(p);for(let i=0;i<4;i++){const t=((f*.03+i*.25)%1);spr(p.x+d.x*t*.7,p.y+d.y*t*.7+.15*t,p.z+d.z*t*.7,.12+.45*t,[1.0,1.08,1.15],.32*k*(1-t)*clamp(t*7),i+t)}};
