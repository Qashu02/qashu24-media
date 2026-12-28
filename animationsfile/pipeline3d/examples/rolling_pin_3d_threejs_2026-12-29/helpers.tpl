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
