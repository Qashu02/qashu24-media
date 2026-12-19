import {THREE,B,toon,wet,gloss,glow,skin,clamp,lerp} from './lib.js';
const V=THREE.Vector3,sm=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};
const arr=(R,x)=>{x=clamp(x)*(R.length-1);const i=Math.min(R.length-2,x|0),u=x-i,g=k=>R[Math.max(0,Math.min(R.length-1,k))];const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2);return b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))};
// ring mesh along z: seamless, smooth normals
function ring(N,M,fn,col){const n=(N+1)*M,pos=new Float32Array(n*3),c=new Float32Array(n*3),idx=[];const k=new THREE.Color();for(let i=0;i<=N;i++)for(let j=0;j<M;j++){const t=i/N,a=j/M*Math.PI*2,p=fn(t,a),q=(i*M+j)*3;pos.set(p,q);col(k,t,a,p);c.set([k.r,k.g,k.b],q);if(i<N){const A=i*M+j,B_=i*M+(j+1)%M,C=A+M,D=B_+M;idx.push(A,B_,C,C,B_,D)}}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3));g.setAttribute('color',new THREE.BufferAttribute(c,3));g.setIndex(idx);g.computeVertexNormals();return g}
export function makeLion(o={}){const G=new THREE.Group(),c=new THREE.Color(o.col||'#8a5436'),bel=new THREE.Color(o.belly||'#d9a071'),dk=c.clone().multiplyScalar(.55),mz=c.clone().lerp(bel,.6);
 const NS=44,NR=32;const geo=ring(NS,NR,(t,a)=>[Math.sin(a),Math.cos(a),t],(k,t,a)=>{k.copy(c).lerp(bel,sm(.15,.85,Math.cos(a))*sm(.12,.4,t)*.85).lerp(dk,sm(-.4,-1,Math.cos(a))*.35+(1-sm(0,.18,t))*.5)});
 const aP=geo.attributes.position;const m=new THREE.Mesh(geo,wet);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;G.add(m);
 const rad=t=>Math.max(.03,arr([.04,.15,.28,.365,.385,.345,.285,.24,.225,.215],t));
 const H=new THREE.Group();
 // head: one smooth skull -> muzzle form
 const wx=[0,.15,.205,.228,.232,.222,.198,.17,.152,.146,.138,.112,0],wy=[0,.15,.205,.228,.23,.215,.185,.152,.13,.12,.11,.088,0],cy=[-.03,-.02,-.005,.01,.018,.015,0,-.02,-.035,-.043,-.047,-.045,-.04];
 const hz=t=>lerp(-.27,.455,t<.5?t*1.0:t);
 const hg=ring(46,40,(t,a)=>{const z=-.27+.725*(.5-.5*Math.cos(Math.PI*t)),u=(z+.27)/.725;const edge=Math.sqrt(Math.max(0,1-Math.pow(Math.abs(u*2-1),9)));const X=arr(wx.map((v,i)=>i===0?.1:i===12?.1:v),u)*edge,Y=arr(wy.map((v,i)=>i===0?.1:i===12?.08:v),u)*edge;return[Math.sin(a)*X,arr(cy,u)-Math.cos(a)*Y,z]},(k,t,a,p)=>{const f=sm(.1,.34,p[2]),lo=sm(.0,-.14,p[1]);k.copy(c).lerp(mz,clamp(f*.75+lo*.6)).lerp(dk,sm(.1,.2,p[1])*.18)});
 const hm=new THREE.Mesh(hg,wet);hm.castShadow=hm.receiveShadow=true;H.add(hm);const mzc='#'+mz.getHexString(),cc='#'+c.getHexString(),dkc='#'+dk.getHexString();
 const h=new B();for(const s of[-1,1]){h.sph(mzc,[s*.062,-.072,.375],[.083,.062,.085],[0,0,0],30);h.add(new THREE.ConeGeometry(.026,.1,14),cc,[s*.228,.0,-.07],[-2.2,0,s*.35],[1,1,.55]);for(let i=0;i<7;i++)h.sph(dkc,[s*(.085+.018*(i%3)),-.055-.016*((i/3)|0),.43-.012*(i%3)],.0045,[0,0,0],8)}h.sph(mzc,[0,-.125,.33],[.075,.04,.085],[0,0,0],26);
 if(o.cap){h.cyl(.2,.2,.09,'#1f3f96',[0,.235,-.06],[-.12,0,0],36);h.lathe([[.2,0],[.285,.045],[.297,.06],[.29,.085],[.2,.115],[0,.125]],'#fbfbf8',[0,.265,-.065],[-.12,0,0],undefined,44);h.cyl(.203,.203,.032,o.band||'#e0352f',[0,.232,-.06],[-.12,0,0],36)}
 if(o.bow){for(const s of[-1,1])h.sph('#ff6a98',[.215+s*.07,.17,.04],[.075,.05,.03],[0,0,s*.5],22);h.sph('#ffb3cb',[.215,.17,.055],.032)}
 H.add(h.mesh({mat:wet}));
 const nb=new B().sph('#1a1214',[0,-.012,.445],[.052,.036,.032],[-.25,0,0],28).sph('#1a1214',[0,-.04,.455],[.02,.03,.016],[0,0,0],16);for(const s of[-1,1])nb.sph('#000',[s*.022,-.016,.473],[.011,.008,.006],[0,0,0],12);H.add(nb.mesh({mat:gloss}));
 // whiskers: thin, pale, drooping
 const wb=new B();for(const s of[-1,1])for(let i=0;i<6;i++){const y=-.05-.013*i,l=.2+.03*(i%3),q=new THREE.QuadraticBezierCurve3(new V(s*.1,y,.40-.012*i),new V(s*(.1+l*.6),y+.02-.006*i,.43-.03*i),new V(s*(.1+l),y-.06-.018*i,.37-.035*i));wb.add(new THREE.TubeGeometry(q,10,.0026,5),'#f4ead8')}H.add(wb.mesh({cast:false}));
 // mouth line
 const ml=new B();for(const s of[-1,1]){const q=new THREE.QuadraticBezierCurve3(new V(0,-.1,.452),new V(s*.06,-.142,.45),new V(s*.135,-.095,.35));ml.add(new THREE.TubeGeometry(q,16,.0045,6),'#2a1512')}const mlm=ml.mesh({cast:false});H.add(mlm);
 // eyes: big, dark, glossy like a real sea lion
 const eyes=[];for(const s of[-1,1]){const E=new THREE.Group();E.position.set(s*.138,.062,.155);E.rotation.set(-.05,s*.45,-s*.34);E.add(new B().sph('#'+c.clone().lerp(dk,.45).getHexString(),[0,0,-.014],[.082,.082,.05],[0,0,0],30).mesh({mat:wet,cast:false}));
  E.add(new B().sph('#1c0f0b',[0,0,0],[.069,.072,.06],[0,0,0],34).mesh({mat:gloss,cast:false}));const P=new B().sph('#ffffff',[.02-s*.004,.025,.05],[.016,.018,.006],[0,0,0],14).sph('#ffffff',[-.02,-.024,.053],[.006,.006,.004],[0,0,0],10).mesh({mat:glow,cast:false,recv:false});E.add(P);
  const lm=new B().add(new THREE.SphereGeometry(1,30,14,0,Math.PI*2,0,Math.PI/2),cc).mesh({mat:wet,cast:false});lm.scale.set(.077,.08,.068);E.add(lm);H.add(E);eyes.push({E,P,lm})}
 const mo=new B().sph('#4a1218',[0,0,0],[1,1,.6],[0,0,0],26).sph('#e8707c',[0,-.35,.35],[.62,.42,.45],[0,0,0],22).mesh({mat:gloss,cast:false});mo.position.set(0,-.125,.375);H.add(mo);
 const fish=herring();fish.scale.setScalar(.75);fish.position.set(0,-.11,.46);H.add(fish);G.add(H);G.H=H;
 const flip=(L,Wd,th)=>ring(26,22,(t,a)=>{const w=Wd*arr([.45,.75,.98,1,.86,.62,.36,.05],t),k=th*arr([1.5,1.15,.85,.6,.45,.32,.22,.05],t);return[Math.sin(a)*k,-t*L,Math.cos(a)*w-.1*t*t*L]},(k,t)=>k.copy(c).lerp(dk,sm(.15,.8,t)*.8));
 const mk=(g)=>{const x=new THREE.Mesh(g,wet);x.material=wet;x.castShadow=x.receiveShadow=true;return x};wet.side=THREE.DoubleSide;
 const fl=[];for(const s of[-1,1]){const F=new THREE.Group();F.add(mk(flip(.8,.17,.06)));G.add(F);fl.push([F,s])}
 const tf=[];for(const s of[-1,1]){const F=new THREE.Group();const x=mk(flip(.46,.12,.035));x.rotation.set(Math.PI/2,0,Math.PI/2);F.add(x);G.add(F);tf.push([F,s])}
 const P0={sit:[[0,.1,-1.15],[0,.2,-.85],[0,.36,-.4],[0,.55,0],[0,.9,.16],[0,1.22,.2],[0,1.4,.24]],swim:[[0,0,-1.45],[0,0,-1.05],[0,0,-.6],[0,0,-.15],[0,0,.25],[0,0,.55],[0,0,.78]]};
 const X=new V(1,0,0);
 G.pose=(p={})=>{const f=p.f||0,sw=p.mode==='swim',ph=f*.32+(o.off||0);const C=P0[sw?'swim':'sit'].map((q,i)=>new V(q[0]+(sw?0:Math.sin(f*.09+i*.5+(o.off||0))*.015*i+(p.lean||0)*i*i*.012),q[1]+(sw?Math.sin(ph-i*.75)*.13*(1.15-i*.14)+(p.arch||0)*(1-Math.pow((i-3)/3,2))*.45:(p.bob||0)*i*.16),q[2]));
  const cv=new THREE.CatmullRomCurve3(C),pt=new V(),tg=new V(),N=new V();
  for(let i=0;i<=NS;i++){const t=i/NS;cv.getPoint(t,pt);cv.getTangent(t,tg);N.crossVectors(X,tg).normalize();const r=rad(t);for(let j=0;j<NR;j++){const a=j/NR*Math.PI*2,ca=Math.cos(a),sa=Math.sin(a);aP.setXYZ(i*NR+j,pt.x+sa*r,pt.y+N.y*ca*r,pt.z+N.z*ca*r)}}
  aP.needsUpdate=true;geo.computeVertexNormals();geo.attributes.normal.needsUpdate=true;
  const e=C[6];H.position.set(e.x,e.y+(sw?.03:.07),e.z+(sw?.08:.05));H.rotation.set(p.nod||0,p.turn||0,p.tilt||0);
  const bl=((f+(o.off||0)*17)%71)<4?0:1,op=(p.open??.75)*bl;eyes.forEach((E,i)=>{const w=p.wink&&i===1?0:op;E.lm.rotation.x=lerp(1.45,-.95,clamp(w*1.15));E.P.visible=w>.22;E.P.position.set((p.gx||0)*.012,(p.gy||0)*.01-(w<.6?.018:0),0)});
  const mm=p.mouth||0;mo.visible=mm>.05;mlm.visible=!mo.visible&&!p.fish;mo.scale.set(.07,.022+.06*mm,.085);fish.visible=!!p.fish;
  fl.forEach(([F,s])=>{if(sw){F.position.set(s*.27,(C[3].y+C[4].y)/2-.08,.1);F.rotation.set(.5,0,s*(1.15+Math.sin(ph*1.1)*.55))}else{const cl=p.clap?Math.abs(Math.sin(f*.45)):0;F.position.set(s*.27,.8,.17);F.rotation.set(p.clap?-1.15:-.22,p.clap?-s*.2*cl:0,p.clap?s*(.35-.75*cl):s*.4)}if(p.salute&&s>0){F.rotation.set(-.5,0,2.35);}});
  tf.forEach(([F,s])=>{const q=C[0];F.position.set(s*.05,q.y,q.z+.06);F.rotation.set(sw?Math.cos(ph+.5)*.5:0,s*.3,0)})};
 G.pose();return G}
export function herring(){const b=new B();b.sph('#7fa9cc',[0,0,0],[.28,.1,.055],[0,0,0],22).sph('#eef6fb',[.02,-.03,0],[.245,.075,.051],[0,0,0],20);b.prism([[0,0],[-.16,.11],[-.11,0],[-.16,-.11]],.02,'#6d9cc4',[-.24,0,0]);b.prism([[-.07,0],[.07,0],[-.05,.09]],.014,'#6d9cc4',[0,.09,0]);for(const s of[-1,1])b.sph('#15101a',[.2,.02,s*.04],[.017,.017,.012],[0,0,0],10);return b.mesh({mat:wet})}
