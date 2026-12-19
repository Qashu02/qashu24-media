import {THREE,B,toon,ink,clamp,lerp} from './lib.js';
const V=THREE.Vector3;
// sea lion, faces +z. spine = deformed tube (tail->neck), rigid head + flippers
export function makeLion(o={}){const G=new THREE.Group(),c=new THREE.Color(o.col||'#8a5436'),bel=new THREE.Color(o.belly||'#d9a071');
 const NS=26,NR=20,geo=new THREE.BufferGeometry(),n=(NS+1)*(NR+1);const pos=new Float32Array(n*3),nor=new Float32Array(n*3),sn=new Float32Array(n*3),col=new Float32Array(n*3),idx=[];
 for(let i=0;i<=NS;i++)for(let j=0;j<=NR;j++){const a=j/NR*Math.PI*2,k=(i*(NR+1)+j)*3,b=Math.cos(a)>.55&&i>3?bel:c;col[k]=b.r;col[k+1]=b.g;col[k+2]=b.b;if(i<NS&&j<NR){const p=i*(NR+1)+j,q=p+NR+1;idx.push(p,p+1,q,q,p+1,q+1)}}
 geo.setIndex(idx);const aP=new THREE.BufferAttribute(pos,3),aN=new THREE.BufferAttribute(nor,3),aS=new THREE.BufferAttribute(sn,3);geo.setAttribute('position',aP);geo.setAttribute('normal',aN);geo.setAttribute('snormal',aS);geo.setAttribute('color',new THREE.BufferAttribute(col,3));
 const m=new THREE.Mesh(geo,toon);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;const k=new THREE.Mesh(geo,ink);k.frustumCulled=false;G.add(m,k);
 const rad=t=>{const R=[.05,.16,.29,.37,.38,.33,.26,.215,.2],x=t*(R.length-1),i=Math.min(R.length-2,x|0),u=x-i,s=u*u*(3-2*u);return lerp(R[i],R[i+1],s)};
 const H=new THREE.Group(),hc='#'+c.getHexString(),h=new B();
 h.sph(hc,[0,.03,0],[.235,.235,.27]).sph('#'+bel.getHexString(),[0,-.05,.25],[.155,.115,.15]).sph('#1b1418',[0,.015,.395],[.06,.045,.04]);
 for(const s of[-1,1]){h.sph(hc,[s*.235,.02,-.08],[.03,.035,.085],[.5,s*.3,0],10);for(let i=0;i<3;i++)h.cyl(.006,.004,.26,'#2a1c1c',[s*.22,-.05+(i-1)*.035,.29],[0,s*.35,Math.PI/2+s*(i-1)*.2],5)}
 if(o.cap){h.cyl(.2,.2,.09,'#1f3f96',[0,.24,-.04],[-.12,0,0],22);h.lathe([[.2,0],[.29,.05],[.28,.1],[0,.12]],'#ffffff',[0,.27,-.045],[-.12,0,0]);h.cyl(.205,.205,.03,o.band||'#e0352f',[0,.235,-.04],[-.12,0,0],22)}
 if(o.bow){for(const s of[-1,1])h.cone(.085,.17,'#ff5f8f',[.2+s*.08,.17,.06],[0,0,s*Math.PI/2+.4],10);h.sph('#ffd1df',[.2,.17,.06],.045)}
 H.add(h.mesh());const eyes=[];for(const s of[-1,1]){const E=new THREE.Group();E.position.set(s*.115,.1,.19);E.add(new B().sph('#fffdf5',[0,0,0],[.078,.085,.055],[0,0,0],16).mesh());const P=new B().sph('#15101a',[0,0,0],[.045,.052,.02],[0,0,0],12).sph('#fff',[.015,.02,.016],[.014,.014,.01],[0,0,0],8).mesh({ink:false});E.add(P);
  const lm=new B().add(new THREE.SphereGeometry(1,16,8,0,Math.PI*2,0,Math.PI/2),o.lid||'#6b3f2a').mesh();lm.scale.set(.087,.096,.075);E.add(lm);H.add(E);eyes.push({E,P,lm})}
 const mo=new B().sph('#5a1420',[0,0,0],[1,1,.6],[0,0,0],14).sph('#ee7480',[0,-.35,.3],[.6,.45,.4]).mesh();mo.position.set(0,-.12,.3);H.add(mo);
 const fish=herring();fish.scale.setScalar(.75);fish.position.set(0,-.1,.4);fish.rotation.y=0;H.add(fish);G.add(H);G.H=H;
 const fl=[];for(const s of[-1,1]){const F=new THREE.Group();F.add(new B().sph(hc,[0,-.34,0],[.055,.4,.17],[0,0,0],14).mesh());G.add(F);fl.push([F,s])}
 const tf=[];for(const s of[-1,1]){const F=new THREE.Group();F.add(new B().sph(hc,[0,0,-.2],[.12,.045,.25],[0,s*.35,0],12).mesh());G.add(F);tf.push([F,s])}
 const P0={sit:[[0,.1,-1.15],[0,.2,-.85],[0,.36,-.4],[0,.55,0],[0,.9,.16],[0,1.22,.2],[0,1.4,.24]],swim:[[0,0,-1.45],[0,0,-1.05],[0,0,-.6],[0,0,-.15],[0,0,.25],[0,0,.55],[0,0,.78]]};
 const up=new V(0,1,0),X=new V(1,0,0);
 G.pose=(p={})=>{const f=p.f||0,sw=p.mode==='swim',ph=f*.32+(o.off||0);const C=P0[sw?'swim':'sit'].map((q,i)=>new V(q[0]+(sw?0:Math.sin(f*.09+i*.5+(o.off||0))*.015*i+(p.lean||0)*i*i*.012),q[1]+(sw?Math.sin(ph-i*.75)*.13*(1.15-i*.14)+(p.arch||0)*(1-Math.pow((i-3)/3,2))*.45:(p.bob||0)*i*.16),q[2]));
  const cv=new THREE.CatmullRomCurve3(C);const pt=new V(),tg=new V(),N=new V(),BN=new V();
  for(let i=0;i<=NS;i++){const t=i/NS;cv.getPoint(t,pt);cv.getTangent(t,tg);N.crossVectors(X,tg).normalize();/* dorsal-ish */BN.copy(X);const r=rad(t);for(let j=0;j<=NR;j++){const a=j/NR*Math.PI*2,ca=Math.cos(a),sa=Math.sin(a),k=i*(NR+1)+j;const nx=sa,ny=N.y*ca,nz=N.z*ca;aP.setXYZ(k,pt.x+nx*r,pt.y+ny*r,pt.z+nz*r);aN.setXYZ(k,nx,ny,nz);aS.setXYZ(k,nx,ny,nz)}}
  aP.needsUpdate=aN.needsUpdate=aS.needsUpdate=true;
  const e=C[6];H.position.set(e.x,e.y+(sw?.03:.08),e.z+(sw?.1:.06));H.rotation.set((p.nod||0)+(sw?-.0:0),p.turn||0,p.tilt||0);
  const bl=((f+(o.off||0)*17)%71)<4?0:1,op=(p.open??.75)*bl;eyes.forEach((E,i)=>{const w=p.wink&&i===1?0:op;E.lm.rotation.x=lerp(1.5,-.75,w);E.P.position.set((p.gx||0)*.028,(p.gy||0)*.03-(w<.8?.012:0),.045)});
  const mm=p.mouth||0;mo.visible=mm>.05;mo.scale.set(.09,.03+.08*mm,.1);fish.visible=!!p.fish;
  const b=C[4],a1=C[3];fl.forEach(([F,s])=>{if(sw){F.position.set(s*.28,(C[3].y+C[4].y)/2-.08,.1);F.rotation.set(.5,0,s*(1.15+Math.sin(ph*1.1)*.55))}else{const cl=p.clap?Math.abs(Math.sin(f*.45)):0;F.position.set(s*.26,.82,.2);F.rotation.set(p.clap?-1.15:-.22,p.clap?-s*.2*cl:0,p.clap?s*(.35-.75*cl):s*.42)}if(p.salute&&s>0){F.rotation.set(-.5,0,2.35);}});
  tf.forEach(([F,s])=>{const q=C[0];F.position.set(s*.06,q.y,q.z);F.rotation.set(sw?Math.cos(ph+.5)*.5:0,s*.3,0)})};
 G.pose();return G}
export function herring(){const b=new B();b.sph('#8fb7d8',[0,0,0],[.28,.1,.055],[0,0,0],14).sph('#eef6fb',[.02,-.035,0],[.24,.07,.05],[0,0,0],12);b.prism([[0,0],[-.16,.11],[-.11,0],[-.16,-.11]],.03,'#6d9cc4',[-.24,0,0]);b.prism([[-.07,0],[.07,0],[-.05,.09]],.02,'#6d9cc4',[0,.09,0]);for(const s of[-1,1])b.sph('#fff',[.2,.02,s*.04],[.03,.03,.015],[0,0,0],8).sph('#15101a',[.205,.02,s*.052],[.015,.015,.01],[0,0,0],6);return b.mesh()}
