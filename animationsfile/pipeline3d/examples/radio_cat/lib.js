import * as THREE from 'three';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
export {THREE};
const V=THREE.Vector3;
export const rnd=(s=>()=>{s=(s*16807)%2147483647;return s/2147483647})(4242);
export const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
export const lerp=(a,b,t)=>a+(b-a)*t;
export const io=t=>{t=clamp(t);return t*t*(3-2*t)}, out=t=>1-Math.pow(1-clamp(t),3), inn=t=>Math.pow(clamp(t),3);
const grad=new THREE.DataTexture(new Uint8Array([120,120,120,255, 185,185,185,255, 255,255,255,255, 255,255,255,255]),4,1);
grad.minFilter=grad.magFilter=THREE.NearestFilter; grad.needsUpdate=true;
const micro=(m,w,a)=>{m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 lp;').replace('#include <begin_vertex>','#include <begin_vertex>\nlp=position;');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 lp;float hq(vec3 p){return fract(sin(dot(p,vec3(12.9,78.2,37.7)))*43758.5);}float nq(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(hq(i),hq(i+vec3(1,0,0)),f.x),mix(hq(i+vec3(0,1,0)),hq(i+vec3(1,1,0)),f.x),f.y),mix(mix(hq(i+vec3(0,0,1)),hq(i+vec3(1,0,1)),f.x),mix(hq(i+vec3(0,1,1)),hq(i+vec3(1,1,1)),f.x),f.y),f.z);}').replace('#include <color_fragment>',`#include <color_fragment>\nfloat fb=nq(lp*9.)*.55+nq(lp*26.)*.45;float wv=${w?'sin(lp.y*420.)*sin((lp.x+lp.z)*420.)':'0.'};diffuseColor.rgb*=1.+${a.toFixed(3)}*(fb-.5)*2.+wv*.035;`)};return m};
export const toon=micro(new THREE.MeshStandardMaterial({vertexColors:true,roughness:.78,metalness:0}),1,.1);
export const toon2=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.62,side:THREE.DoubleSide});
export const skin=micro(new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.55,sheen:.25,sheenRoughness:.6,sheenColor:new THREE.Color('#ffb9a0')}),0,.05);
export const wet=new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.42,clearcoat:.45,clearcoatRoughness:.28});
export const gloss=new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.12,clearcoat:1,clearcoatRoughness:.03});
export const glow=new THREE.MeshBasicMaterial({vertexColors:true,fog:false});
export const ink=new THREE.ShaderMaterial({side:THREE.BackSide,uniforms:{w:{value:0.0026},fogC:{value:new THREE.Color('#cfe6f5')},fogN:{value:60},fogF:{value:260},ink:{value:new THREE.Color('#1c0f14')}},
 vertexShader:`attribute vec3 snormal; uniform float w; varying float d; void main(){ vec4 mv=modelViewMatrix*vec4(position,1.); d=-mv.z; vec3 n=normalize(normalMatrix*snormal); mv.xyz+=n*min(0.045,max(0.006,w*d)); gl_Position=projectionMatrix*mv; }`,
 fragmentShader:`varying float d; uniform vec3 fogC,ink; uniform float fogN,fogF; void main(){ gl_FragColor=vec4(mix(ink,fogC,smoothstep(fogN,fogF,d)),1.);
 #include <colorspace_fragment>
 }`});
const _m=new THREE.Matrix4(),_q=new THREE.Quaternion(),_e=new THREE.Euler();
export const smoothP=(pts,n=26)=>{const c=new THREE.SplineCurve(pts.map(q=>new THREE.Vector2(...q)));return c.getPoints(n).map(v=>[Math.max(0,v.x),v.y])};
export class B{ constructor(){this.g=[]}
 add(geo,col,p=[0,0,0],r=[0,0,0],s=[1,1,1]){ let g=geo.index?geo.toNonIndexed():geo.clone();
  for(const k of Object.keys(g.attributes)) if(k!=='position'&&k!=='normal') g.deleteAttribute(k);
  // smooth normals
  const pos=g.attributes.position,nor=g.attributes.normal,n=pos.count,map=new Map(),keys=[];
  for(let i=0;i<n;i++){const k=pos.getX(i).toFixed(4)+','+pos.getY(i).toFixed(4)+','+pos.getZ(i).toFixed(4);keys.push(k);let a=map.get(k);if(!a)map.set(k,a=new Map());const nk=nor.getX(i).toFixed(2)+','+nor.getY(i).toFixed(2)+','+nor.getZ(i).toFixed(2);a.set(nk,[nor.getX(i),nor.getY(i),nor.getZ(i)])}
  const sn=new Float32Array(n*3);for(let i=0;i<n;i++){let x=0,y=0,z=0;for(const a of map.get(keys[i]).values()){x+=a[0];y+=a[1];z+=a[2]}const l=Math.hypot(x,y,z)||1;sn[3*i]=x/l;sn[3*i+1]=y/l;sn[3*i+2]=z/l}
  g.setAttribute('snormal',new THREE.BufferAttribute(sn,3));
  if(typeof s==='number')s=[s,s,s];
  _m.compose(new V(...p),_q.setFromEuler(_e.set(...r)),new V(...s)); g.applyMatrix4(_m);
  const nm=new THREE.Matrix3().getNormalMatrix(_m),a=g.attributes.snormal,v=new V();for(let i=0;i<n;i++){v.fromBufferAttribute(a,i).applyMatrix3(nm).normalize();a.setXYZ(i,v.x,v.y,v.z)}
  const c=new THREE.Color(col),ca=new Float32Array(n*3);for(let i=0;i<n;i++){ca[3*i]=c.r;ca[3*i+1]=c.g;ca[3*i+2]=c.b}
  g.setAttribute('color',new THREE.BufferAttribute(ca,3)); this.g.push(g); return this}
 box(w,h,d,c,p,r){return this.add(new THREE.BoxGeometry(w,h,d),c,p,r)}
 cyl(a,b,h,c,p,r,seg=28){return this.add(new THREE.CylinderGeometry(a,b,h,seg),c,p,r)}
 sph(c,p,s,r,seg=26){return this.add(new THREE.SphereGeometry(1,seg,Math.max(6,seg*0.7|0)),c,p,r,s)}
 cap(rad,len,c,p,r){return this.add(new THREE.CapsuleGeometry(rad,len,8,18),c,p,r)}
 cone(a,h,c,p,r,seg=14){return this.add(new THREE.ConeGeometry(a,h,seg),c,p,r)}
 lathe(pts,c,p,r,s,seg=34){return this.add(new THREE.LatheGeometry(pts.map(q=>new THREE.Vector2(...q)),seg),c,p,r,s)}
 tor(R,t,c,p,r,seg=28){return this.add(new THREE.TorusGeometry(R,t,8,seg),c,p,r)}
 prism(pts,d,c,p,r){const sh=new THREE.Shape(pts.map(q=>new THREE.Vector2(...q)));const g=new THREE.ExtrudeGeometry(sh,{depth:d,bevelEnabled:false});g.translate(0,0,-d/2);return this.add(g,c,p,r)}
 mesh(o={}){const g=mergeGeometries(this.g);const grp=new THREE.Group();const m=new THREE.Mesh(g,o.mat||(o.ds?toon2:toon));m.castShadow=o.cast!==false;m.receiveShadow=o.recv!==false;grp.add(m);
  return grp}
}
// ---------- characters
export function makeChar(o){
 const G=new THREE.Group(); const sk=o.skin||'#f0b088', sk2=o.skin2||'#e08f6c';
 const H=new THREE.Group(); H.position.set(0,1.40,0); G.add(H);      // head pivot (neck)
 const body=new B(), c=o.coat, pants=o.pants||'#3a3f55';
 if(o.lady||o.robe){ body.lathe([[.0,.06],[.56,.06],[.5,.3],[.36,.75],[.2,1.0],[.21,1.2],[.17,1.34],[.07,1.42]],c); body.lathe([[.575,.04],[.58,.12],[.56,.14]],o.trim||'#fff'); body.add(new THREE.BoxGeometry(.3,.62,.04),o.trim||'#fff',[0,.68,.37],[-.28,0,0]); body.tor(.12,.05,o.trim||'#fff',[0,1.37,0],[Math.PI/2,0,0]) }
 else { body.lathe([[0,.66],[.25,.66],[.27,.675],...smoothP([[.272,.7],[.255,.95],[.24,1.15],[.19,1.33],[.08,1.42]],20)],c,[0,0,0],[0,0,0],[1,1,.86]);
  if(o.tails) body.box(.44,.4,.08,c,[0,.56,-.17],[.12,0,0]);
  body.tor(.11,.045,o.collar||'#fff',[0,1.38,0],[Math.PI/2,0,0]);
  if(o.belt) body.cyl(.262,.268,.07,o.belt,[0,.8,0],[0,0,0]);
  if(!o.sail&&!o.stripe)for(let i=0;i<3;i++) body.sph(o.btn||'#f5c542',[o.mil?-.07:0,.9+i*.13,.215-.012*i],.024,[0,0,0],8), o.mil&&body.sph('#f5c542',[.07,.9+i*.13,.215-.012*i],.024,[0,0,0],8);
  if(o.mil) for(const s of[-1,1]) body.sph('#f5c542',[s*.21,1.3,0],[.1,.04,.1]);
  if(o.tie) body.add(new THREE.ConeGeometry(.07,.12,8),o.tie,[-.06,1.34,.14],[0,0,-Math.PI/2]).add(new THREE.ConeGeometry(.07,.12,8),o.tie,[.06,1.34,.14],[0,0,Math.PI/2]);
  if(o.medals){for(let i=0;i<4;i++){body.box(.045,.07,.02,['#e0352f','#3268b8','#ffcf3a','#57ad4c'][i],[.07+i*.04,1.2,.2-.013*i],[0,.25+i*.1,0]);body.sph('#f5c542',[.07+i*.04,1.14,.215-.013*i],[.024,.024,.012],[0,0,0],8)} for(const s of[-1,1]){body.sph('#f5c542',[s*.215,1.31,0],[.12,.045,.12]);for(let i=0;i<5;i++)body.cyl(.012,.012,.08,'#f5c542',[s*(.27+.03*Math.sin(i)),1.26,-.08+i*.04],[0,0,0],6)} body.box(.05,.5,.03,'#f5c542',[-.13,1.0,.2],[0,0,.25])}
  if(o.sail){body.add(new THREE.BoxGeometry(.36,.2,.03),'#2f62b8',[0,1.24,-.2],[.12,0,0]);for(const s of[-1,1])body.box(.07,.24,.03,'#2f62b8',[s*.085,1.2,.19],[-.15,0,-s*.5]);body.box(.06,.2,.03,'#17203a',[0,1.07,.215])}
  if(o.stripe)for(let i=0;i<5;i++)body.lathe([[.27,0],[.283,.01],[.283,.05],[.27,.06]],o.stripe,[0,.72+i*.12,0],[0,0,0],[1-i*.03,1,.88-i*.03]);
  if(o.vest) body.sph(o.vest,[0,1.0,.075],[.13,.3,.155]);
 }
 const bm=body.mesh(); G.add(bm);
 // legs
 const legs=[]; if(!o.lady&&!o.robe) for(const s of[-1,1]){const L=new THREE.Group();L.position.set(s*.12,.74,0);L.add(new B().cap(.095,.5,pants,[0,-.32,0]).sph(o.shoe||'#2a1c1c',[0,-.67,.07],[.115,.075,.2]).mesh());G.add(L);legs.push(L)}
 // head
 const ck='#'+new THREE.Color(sk).lerp(new THREE.Color('#f58a78'),.38).getHexString(),hair=o.hair||'#4a2c1c';const hh=new B();const h=new B(); h.lathe(smoothP([[0,-.06],[.13,-.045],[.215,.05],[.25,.2],[.255,.42],[.25,.62],[.2,.76],[.1,.83],[0,.85]],34),sk,[0,.03,0],[0,0,0],[1,1,1.02]);
 h.sph(sk2,[0,.36,.31],[.075,.135,.15],[-.25,0,0]); h.sph(sk2,[0,.29,.37],[.095,.085,.09]);
 for(const s of[-1,1]){h.sph(sk,[s*.262,.38,-.02],[.045,.09,.07]);h.sph(ck,[s*.15,.25,.165],[.068,.055,.045]);}
 if(o.lady) {h.sph(hair,[0,.55,-.06],[.285,.36,.27]);h.sph(hair,[0,.5,-.3],[.15,.15,.12]);h.sph('#d8404a',[0,.16,.235],[.07,.035,.03])}
 if(o.side)for(const s of[-1,1])h.sph(hair,[s*.235,.42,.0],[.06,.2,.12]);
 if(o.lady){}else if(!o.bald){for(const s of[-1,1])h.sph(hair,[s*.225,.42,.02],[.055,.2,.1]);h.sph(hair,[0,.5,-.1],[.262,.33,.2])}
 if(o.hr){h.sph(hair,[0,.72,-.03],[.285,.215,.285]);if(o.hr===2){for(const s of[-1,1]){h.sph(hair,[s*.255,.42,-.03],[.075,.33,.17]);h.sph(hair,[s*.13,.80,.13],[.17,.12,.17],[.2,0,s*.35])}h.sph(hair,[0,.93,-.12],[.2,.16,.2])}else{h.sph(hair,[.06,.86,.12],[.2,.09,.17],[-.2,0,-.18]);h.sph(hair,[-.13,.82,.1],[.14,.1,.17])}}
 if(o.beard) h.sph(hair,[0,.05,.1],[.2,.17,.18]); if(o.goat) h.lathe([[0,-.2],[.05,-.12],[.085,0],[.06,.05],[0,.06]],hair,[0,-.01,.2],[-.12,0,0]);
 if(o.stache){for(const s of[-1,1])h.sph(o.stacheC||hair,[s*.085,.205,.262],[.11,.04,.05],[0,s*.35,-s*.28])}
 if(o.glasses) for(const s of[-1,1])h.tor(.095,.014,'#d9a520',[s*.105,.485,.275],[0,0,0],20);
 const hc=o.hatC||'#262230',hb=o.hatB||'#8c2f3c';
 if(o.hat==='top'){h.cyl(.4,.4,.045,hc,[0,.76,0],[-.03,0,0],24);h.lathe([[.26,0],[.25,.2],[.3,.56],[.29,.6],[0,.6]],hc,[0,.77,0]);h.cyl(.268,.272,.1,hb,[0,.84,0],[0,0,0],24)}
 if(o.hat==='kepi'){h.cyl(.29,.285,.3,hc,[0,.86,0],[0,0,0],24);h.cyl(.292,.29,.09,hb,[0,.75,0],[0,0,0],24);h.add(new THREE.CylinderGeometry(.27,.27,.03,20,1,false,-Math.PI/2,Math.PI),'#17131c',[0,.7,.12],[.28,0,0]);h.sph('#f5c542',[0,.88,.28],[.06,.06,.03]);h.cyl(.03,.02,.1,'#f5c542',[0,1.03,.18]);h.sph(o.plume||'#fff',[0,1.17,.18],[.065,.16,.065])}
 if(o.hat==='judge'){h.cyl(.3,.29,.14,'#d9b24a',[0,.72,0],[0,0,0],34);h.tor(.29,.06,'#d9b24a',[0,.72,0],[Math.PI/2,0,0],34);h.lathe([[.27,0],[.33,.2],[.36,.34],[.3,.42],[0,.45]],hc,[0,.76,0]);h.sph('#f5c542',[0,1.22,0],.045)}
 if(o.hat==='coif'){h.sph(hc,[0,.52,-.05],[.285,.4,.29]);h.sph(sk,[0,.36,.1],[.235,.36,.2]);}
 if(o.hat==='hood'){h.sph(hc,[0,.5,-.07],[.31,.44,.31]);h.sph(sk,[0,.36,.11],[.235,.35,.2]);h.lathe([[.16,0],[.36,-.1],[.42,-.26],[.38,-.28],[.2,-.12]],hc,[0,.1,0]);h.cone(.12,.5,hc,[0,.72,-.36],[-2.0,0,0])} if(o.hat==='cap'){h.sph(hc,[0,.72,0],[.33,.17,.34]);h.sph(hc,[0,.68,.26],[.2,.035,.16])}
 if(o.hat==='police'){h.lathe([[.27,0],[.28,.1],[.39,.22],[.36,.28],[0,.31]],hc,[0,.68,0]);h.cyl(.283,.275,.08,'#f2f2f2',[0,.72,0],[0,0,0],22);h.sph('#17131c',[0,.69,.25],[.2,.03,.14],[.25,0,0]);h.sph('#f5c542',[0,.85,.31],[.06,.07,.03])}
 if(o.hat==='garrison'){h.prism([[-.33,0],[.33,0],[.25,.2],[-.29,.2]],.47,hc,[0,.67,0],[0,-Math.PI/2,0]);h.prism([[-.34,0],[.34,0],[.31,.11],[-.33,.11]],.5,hb,[0,.66,0],[0,-Math.PI/2,0]);h.sph('#f5c542',[.2,.77,.17],[.035,.035,.02])}
 if(o.hat==='helmet'){h.lathe([[.36,0],[.35,.03],[.33,.12],[.27,.25],[.15,.34],[0,.37]],hc,[0,.62,0]);h.tor(.355,.018,hc,[0,.62,0],[Math.PI/2,0,0]);for(const s of[-1,1])h.cyl(.012,.012,.42,'#5a4632',[s*.27,.42,.06],[0,0,s*.12],8)}
 if(o.hat==='aviator'){h.sph(hc,[0,.5,-.04],[.295,.42,.29]);h.sph(sk,[0,.36,.1],[.235,.34,.2]);for(const s of[-1,1]){h.tor(.1,.025,'#3a2c20',[s*.115,.78,.2],[-.5,0,0],26);h.sph('#9fd0e0',[s*.115,.78,.2],[.09,.09,.03],[-.5,0,0]);h.sph(hc,[s*.28,.36,-.02],[.06,.12,.11])}}
 if(o.mirror){h.tor(.262,.025,'#2a2630',[0,.62,0],[Math.PI/2,0,0],36);h.cyl(.1,.1,.025,'#e8eef4',[.04,.68,.28],[Math.PI/2-.25,0,0]);h.cyl(.025,.025,.03,'#20242c',[.04,.68,.29],[Math.PI/2-.25,0,0])}
 if(o.hat==='sailor'){h.cyl(.275,.27,.13,hc,[0,.74,0],[0,0,0],24);h.lathe([[.27,0],[.39,.07],[.38,.13],[0,.15]],'#ffffff',[0,.79,0]);h.cyl(.278,.278,.05,hb,[0,.74,0],[0,0,0],24);h.box(.05,.22,.02,hc,[-.1,.62,-.27],[.2,0,.1]).box(.05,.2,.02,hc,[.0,.62,-.28],[.2,0,-.1])}
 if(o.hat==='admiral'){h.cyl(.285,.275,.14,'#1b2340',[0,.74,0],[0,0,0],24);h.lathe([[.28,0],[.43,.1],[.41,.18],[0,.22]],o.hatC||'#fff',[0,.8,0]);h.sph('#17131c',[0,.69,.25],[.23,.03,.17],[.28,0,0]);h.tor(.2,.018,'#f5c542',[0,.695,.28],[1.8,0,0],20);h.sph('#f5c542',[0,.78,.29],[.09,.07,.03]);h.sph('#e0352f',[0,.79,.315],.03)}
 if(o.hat==='swim'){h.sph(hc,[0,.62,-.03],[.285,.28,.285]);h.tor(.272,.03,hb,[0,.6,.0],[1.45,0,0],22)}
 if(o.hat==='bonnet'){h.sph('#fffaf0',[0,.58,-.15],[.34,.37,.36]);h.sph(hair,[0,.7,.07],[.25,.17,.2]);h.tor(.3,.045,'#fffaf0',[0,.55,.0],[0.05,0,0],22);h.sph('#f3e3c4',[0,.2,.16],[.05,.05,.05])}
 if(o.hat==='slouch'){const g=new THREE.CylinderGeometry(.47,.47,.03,44,3),a=g.attributes.position;for(let i=0;i<a.count;i++){const x=a.getX(i),z=a.getZ(i);a.setY(i,a.getY(i)+Math.pow(Math.abs(x)/.47,2)*.13-Math.pow(Math.abs(z)/.47,2)*.05)}g.computeVertexNormals();h.add(g,hc,[0,.74,0],[-.04,0,0]);h.lathe([[.275,0],[.27,.12],[.24,.27],[.15,.32],[0,.29]],hc,[0,.74,0],[0,0,0],[1,1,1.08]);h.cyl(.279,.281,.06,hb,[0,.79,0],[0,0,0],30);if(o.cord)h.sph('#f5c542',[0,.80,.3],[.05,.045,.03])}
 if(o.hat==='beret'){h.tor(.27,.03,hb,[0,.71,0],[Math.PI/2-.08,0,0],34);h.sph(hc,[-.05,.76,-.03],[.37,.1,.36],[0,0,.16]);h.cyl(.015,.02,.09,hc,[-.06,.88,-.03],[0,0,.1],8)}
 if(o.hat==='jet'){const jc=o.hatC||'#f2c12e';h.sph(jc,[0,.60,-.05],[.345,.375,.365]);h.sph(sk,[0,.36,.115],[.237,.36,.2]);h.sph('#1d2a44',[0,.80,.12],[.285,.13,.25]);h.box(.62,.05,.06,'#fffaf0',[0,.70,.20],[0,0,0]);for(const s of[-1,1])h.sph('#fffaf0',[s*.30,.44,-.02],[.075,.14,.13]);h.box(.5,.05,.05,'#3a3a3a',[0,.12,.17],[0,0,0])}
 if(o.hat==='pers'){h.sph(hc,[0,.60,-.05],[.30,.33,.31]);h.sph(sk,[0,.34,.12],[.232,.33,.195]);h.sph(hc,[0,.90,.02],[.17,.15,.19],[.35,0,0]);for(const s of[-1,1])h.sph(hc,[s*.23,.22,-.02],[.08,.24,.13]);h.tor(.262,.032,hb,[0,.70,.0],[Math.PI/2-.06,0,0],34)}
 if(o.hat==='crown'){h.lathe([[.27,0],[.28,.02],[.30,.42],[.33,.46],[.30,.47],[.26,.05]],'#e8b52e',[0,.68,-.01]);h.cyl(.285,.285,.02,'#8a2a5a',[0,1.10,-.01],[0,0,0],30);for(let i=0;i<16;i++){const a=i*Math.PI/8;h.box(.05,.40,.03,'#f7d25a',[Math.sin(a)*.30,.90,Math.cos(a)*.30-.01],[0,a,0])}for(let i=0;i<8;i++){const a=i*Math.PI/4;h.sph(i%2?'#d0312a':'#2f7fd0',[Math.sin(a)*.295,.745,Math.cos(a)*.295-.01],.034)}h.tor(.29,.028,'#f7d25a',[0,.70,-.01],[Math.PI/2,0,0],40);h.tor(.325,.028,'#f7d25a',[0,1.14,-.01],[Math.PI/2,0,0],40)}
 if(o.lbeard){for(let r=0;r<5;r++){const n=5-(r>2?r-2:0);for(let i=0;i<n;i++)h.sph(hair,[(i-(n-1)/2)*.075,.10-r*.085,.17+.03*Math.cos((i-(n-1)/2)*.8)],[.052,.055,.055])}for(const s of[-1,1])for(let r=0;r<3;r++)h.sph(hair,[s*.215,.26-r*.075,.09],[.05,.05,.06])}
 if(o.hat==='bowler'){h.cyl(.4,.4,.035,hc,[0,.74,0],[-.03,0,0],34);h.tor(.39,.025,hc,[0,.75,0],[Math.PI/2,0,0],40);h.lathe([[.275,0],[.28,.1],[.24,.22],[.14,.29],[0,.31]],hc,[0,.75,0]);h.cyl(.281,.281,.06,hb,[0,.79,0],[0,0,0],30)}
 if(o.hat==='straw'){h.cyl(.46,.46,.035,'#f2d583',[0,.74,0],[0,0,0],24);h.sph('#f2d583',[0,.75,0],[.28,.2,.28]);h.cyl(.283,.283,.06,hb,[0,.78,0])}
 H.add(h.mesh({mat:skin}));
 const ice=new B(); for(let i=0;i<5;i++) ice.cone(.025,.12+.06*(i%3),'#bfeaff',[-.12+i*.06,.1-.03*(i%3),.29],[Math.PI,0,0],7); ice.sph('#fff',[0,1.17,0],[.27,.07,.27]); ice.sph('#bfeaff',[0,.19,.42],[.03,.08,.03]);
 const iceM=ice.mesh(); iceM.visible=false; H.add(iceM);
 // eyes
 const eyes=[]; const irc=o.iris||['#6b4423','#3f7fb0','#4f7f4a','#5a3a22'][((o.off||0)*7)%4];
 for(const s of[-1,1]){const E=new THREE.Group();E.position.set(s*.102,.49,.19);
  E.add(new B().sph('#f7f4ee',[0,0,0],[.08,.084,.07],[0,0,0],30).mesh({mat:gloss,cast:false}));
  const P=new THREE.Group();P.add(new B().add(new THREE.SphereGeometry(1,30,20,0,Math.PI*2,0,.62),irc,[0,0,0],[Math.PI/2,0,0],[.0805,.0725,.0845]).add(new THREE.SphereGeometry(1,24,16,0,Math.PI*2,0,.34),'#0c0708',[0,0,0],[Math.PI/2,0,0],[.0815,.0745,.0855]).mesh({mat:gloss,cast:false}));
  const hl=new B().sph('#ffffff',[.018,.024,.07],[.0115,.0115,.006],[0,0,0],12).mesh({mat:glow,cast:false,recv:false});E.add(P,hl);
  const lidc=o.lid||('#'+new THREE.Color(sk).lerp(new THREE.Color('#b5604a'),.16).getHexString());
  const lb=new B();lb.add(new THREE.SphereGeometry(1,30,14,0,Math.PI*2,0,Math.PI/2),lidc);const lm=lb.mesh({mat:skin,cast:false});lm.scale.set(.087,.091,.078);E.add(lm);
  const lw=new B();lw.add(new THREE.SphereGeometry(1,30,14,0,Math.PI*2,0,Math.PI/2),lidc);const lo=lw.mesh({mat:skin,cast:false});lo.scale.set(.0865,.09,.077);lo.rotation.x=Math.PI+.5;E.add(lo);
  const br=new B().cap(.0155,.1,hair==='#fff'?'#ddd':hair,[0,0,0],[0,0,Math.PI/2]).mesh({cast:false});br.position.set(0,.145,.062);E.add(br);
  H.add(E);eyes.push({E,P,lm,br,s})}
 const mo=new B().sph('#5a1420',[0,0,0],[1,1,.35],[0,0,0],16).add(new THREE.BoxGeometry(1.15,.3,.1),'#fffef6',[0,.5,.32]).sph('#e0606a',[0,-.5,.2],[.6,.32,.2]).mesh(); mo.position.set(0,.115,.215); H.add(mo);
 const smile=new B().add(new THREE.TorusGeometry(.08,.011,6,14,Math.PI*.8),'#5a1420',[0,0,0],[0,0,Math.PI*1.1]).mesh({ink:false}); smile.position.set(0,.18,.245); H.add(smile);
 // arms: 2-bone IK
 const arms=[]; for(const s of[-1,1]){const mk=(r0,r1)=>new B().cyl(r1,r0,1,c,[0,.5,0],[0,0,0],12).mesh();const U=mk(.085,.075),F=mk(.075,.07);
  const E=new B().sph(c,[0,0,0],.076).mesh(),Sh=new B().sph(c,[0,0,0],.1).mesh();
  const hd=new B(); hd.cyl(.072,.076,.06,o.cuff||'#fff',[0,-.05,0]); hd.sph(sk,[0,.055,0],[.078,.085,.05]); for(let i=0;i<4;i++)hd.cap(.02,.055,sk,[-.055+i*.037,.15-.008*Math.abs(i-1.5),.008],[.15,0,(1.5-i)*.1]); hd.cap(.022,.045,sk,[-s*-.085,.06,.01],[0,0,-s*.9]); const hm=hd.mesh({mat:skin});
  G.add(U,F,E,Sh,hm); arms.push({U,F,E,Sh,hm,s});(G.hands=G.hands||[]).push(hm)}
 const up=new V(0,1,0),q=new THREE.Quaternion();
 const seg=(m,a,b)=>{const d=b.clone().sub(a),l=d.length();m.position.copy(a);m.scale.set(1,l,1);m.quaternion.setFromUnitVectors(up,d.normalize())};
 const REST={sal:[.24,1.86,.30],down:[.33,.62,.06],hip:[.27,.86,.17],chest:[.02,1.12,.3],up:[.42,2.25,.1],ear:[.33,1.83,.06],fwd:[.2,1.2,.62],back:[.1,.8,-.25],cup:[.13,1.56,.36],chin:[.06,1.42,.3],fold:[-.14,1.08,.24]};
 G.pose=(p={})=>{ const f=p.f||0;
  const bob=p.bob||0; bm.position.y=bob*.5; H.position.y=1.40+bob; H.rotation.set(p.nod||0,p.turn||0,p.tilt||0);
  const bl=((f+(o.off||0))%83)<4?0:1; const open=(p.open??.55)*bl; // 0 closed 1 wide
  for(const e of eyes){ e.lm.rotation.x=lerp(1.35,-.78,open); e.P.rotation.set(-(p.gy||0)*.35+(open<.6?.12:0),(p.gx||0)*.42,0); e.br.position.y=.145+(p.brow||0)*.05+(open>.9?.03:0); e.br.rotation.z=e.s*(p.angry||0)*.5-e.s*(p.sad||0)*.4 }
  const m=p.mouth||0; mo.visible=m>.06; smile.visible=!mo.visible&&!o.beard; mo.scale.set(.085+.03*m,.03+.085*m,.14); smile.scale.y=p.frown?-1:1; smile.position.y=p.frown?.07:.18;
  iceM.visible=!!p.ice;
  const w=p.walk; legs.forEach((L,i)=>L.rotation.x=w==null?0:Math.sin(w+i*Math.PI)*.6);
  {const t=p.r||'down';G.__rt=typeof t==='string'?[REST[t][0],REST[t][1],REST[t][2]]:t}
  arms.forEach((a,i)=>{ let t=(i?p.r:p.l)||'down'; let T=typeof t==='string'?[a.s*REST[t][0],REST[t][1],REST[t][2]]:t; const tg=new V(...T); if(w!=null&&t==='down')tg.z+=Math.sin(w+i*Math.PI+Math.PI)*.22;
   tg.y+=bob; const A=new V(a.s*.235,1.27+bob*.6,0); let d=tg.clone().sub(A),l=d.length(); const la=.36*(p.reach||1),lb=la; if(l>la+lb-.01){tg.copy(A).add(d.multiplyScalar((la+lb-.01)/l));l=la+lb-.01;d=tg.clone().sub(A)}
   const x=l/2,hh=Math.sqrt(Math.max(0,la*la-x*x)); const pole=(t==='up')?new V(a.s,-.2,-.2):new V(a.s*.9,-.6,-.35); const dn=d.clone().normalize(); pole.sub(dn.clone().multiplyScalar(pole.dot(dn))).normalize(); const M=A.clone().add(dn.multiplyScalar(x)).add(pole.multiplyScalar(hh));
   seg(a.U,A,M);seg(a.F,M,tg);a.E.position.copy(M);a.Sh.position.copy(A);a.hm.position.copy(tg);G['h'+(i?'r':'l')]=[tg.x,tg.y,tg.z];a.hm.quaternion.setFromUnitVectors(up,tg.clone().sub(M).normalize()); });
 };
 G.H=H; G.pose(); return G}
export function trumpet(){const b=new B();const g='#f7c331'; b.cyl(.018,.018,.62,g,[0,0,.36],[Math.PI/2,0,0],10); b.cyl(.035,.02,.05,'#fff0b0',[0,0,.03],[-Math.PI/2,0,0],10); b.lathe([[.02,0],[.03,.1],[.06,.2],[.15,.3],[.19,.33],[.17,.335],[.04,.2]],g,[0,0,.62],[Math.PI/2,0,0]); b.tor(.07,.016,g,[0,-.07,.32],[0,Math.PI/2,0],18); b.cyl(.016,.016,.2,g,[0,-.14,.36],[Math.PI/2,0,0],8); for(let i=0;i<3;i++)b.cyl(.016,.016,.13,'#fff0b0',[0,.02,.28+i*.05],[0,0,0],8); return b.mesh({ds:true})}
