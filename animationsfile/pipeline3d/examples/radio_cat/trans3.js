const preS=()=>{for(const n in MSKG)MSKG[n].visible=false};
let HB=[];
const DROP=[],NXT=i=>{let j=i+1;while(DROP.includes(j))j++;return j};
const TN=5,whip=(i,f)=>{const a=SH[i][0],b=cut[i+1],kin=i>0?SH[i][2]||'l':'c',nx=NXT(i),kout=nx<SH.length?SH[nx][2]||'l':'c';const o={x:0,y:0,z:0};const ap=(k,v)=>{if(k==='l')o.x+=v;if(k==='r')o.x-=v;if(k==='u')o.y+=v;if(k==='d')o.y-=v;if(k==='z')o.z+=v};
 // outgoing accelerates 0..1, incoming settles -1..0
 const TN=Math.min(5,Math.max(3,Math.round((b-a)/8)));const e=(b-f)/TN,s=(f-a+1)/TN;if(f>=b-TN&&e>0)ap(kout,Math.pow(1-e+.2,2.2));if(f<a+TN-1)ap(kin,-Math.pow(1-s,2.2));return o};
// ---- true motion blur: velocity of every pixel from the positions 0.4 frame before and after
let VR,VM,MBP,VPA=new THREE.Matrix4(),VPB=new THREE.Matrix4(),VL=[],MM=new THREE.Matrix4();
const mbInit=()=>{VR=new THREE.WebGLRenderTarget(SW>>1,SH2>>1,{type:THREE.FloatType,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter});
 VM=new THREE.ShaderMaterial({side:THREE.DoubleSide,uniforms:{pA:{value:new THREE.Matrix4()},pB:{value:new THREE.Matrix4()}},vertexShader:`uniform mat4 pA,pB;varying vec4 a,b;void main(){vec4 p=vec4(position,1.);
 #ifdef USE_INSTANCING
 p=instanceMatrix*p;
 #endif
 a=pA*p;b=pB*p;gl_Position=projectionMatrix*modelViewMatrix*p;}`,fragmentShader:`varying vec4 a,b;void main(){vec2 v=a.w>.01&&b.w>.01?(b.xy/b.w-a.xy/a.w)*.5:vec2(0.);gl_FragColor=vec4(v,0.,1.);}`});
 sc.traverse(o=>{if(o.isMesh){VL.push(o);o.mA=new THREE.Matrix4();o.mB=new THREE.Matrix4();o.onBeforeRender=(r,s,c,g,m)=>{if(m===VM){m.uniforms.pA.value.multiplyMatrices(VPA,o.mA);m.uniforms.pB.value.multiplyMatrices(VPB,o.mB);m.uniformsNeedUpdate=true}}}});
 MBP.uniforms.tV.value=VR.texture};
const snap=(i,f,k)=>{const a=SH[i][0],b=cut[i+1];reset();preS();SH[i][1](f,clamp((f-a)/(b-a),0,1.4));(sky.position.copy(cam.position),P.dom.position.copy(cam.position));sc.updateMatrixWorld();cam.updateMatrixWorld();(k==='mA'?VPA:VPB).multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);sc.traverseVisible(o=>{if(o.isMesh&&o[k]){o[k].copy(o.matrixWorld);o['t'+k]=SNTK}})};
let SNTK=0;
// an object that is not visible in one of the two half steps gets no speed of its own (else a sign that switches text smears for one frame)
const fixV=()=>{sc.updateMatrixWorld();sc.traverseVisible(o=>{if(!o.isMesh||!o.mA)return;const a=o.tmA===SNTK,b=o.tmB===SNTK;if(!a&&!b){o.mA.copy(o.matrixWorld);o.mB.copy(o.matrixWorld)}else if(!a)o.mA.copy(o.mB);else if(!b)o.mB.copy(o.mA)})};
const one=(i,f)=>{const a=SH[i][0],b=cut[i+1];if(!VR)mbInit();SNTK++;snap(i,f-.33,'mA');snap(i,f+.33,'mB');reset();preS();SH[i][1](f,clamp((f-a)/(b-a),0,1.4));fixV();for(const q of spool)if(q.visible){const d=q.position.distanceTo(cam.position)/q.scale.x;q.material.opacity*=clamp((d-.55)/.75)}const o=whip(i,f),p=whip(i,Math.max(a,f-1)),n=whip(i,Math.min(b-1,f+1));
 {const hi=clamp((cam.position.y-6)/14);HB.forEach(([m,b])=>m.bumpScale=b*(1-.93*hi))}(sky.position.copy(cam.position),P.dom.position.copy(cam.position));
 // velocity pass (no sprites, no shadows)
 {const hs=[];sc.traverse(o=>{if(o.isSprite&&o.visible){hs.push(o);o.visible=false}});sc.overrideMaterial=VM;const sa=ren.shadowMap.autoUpdate;ren.shadowMap.autoUpdate=false;ren.setRenderTarget(VR);ren.setClearColor(0,1);ren.clear();ren.render(sc,cam);ren.setRenderTarget(null);sc.overrideMaterial=null;ren.shadowMap.autoUpdate=sa;hs.forEach(o=>o.visible=true)}
 const ha=2*Math.atan(Math.tan(cam.fov*PI/360)*9/16);if(o.x)cam.rotateOnWorldAxis(V(0,1,0),-o.x*ha*.75);if(o.y)cam.rotateX(-o.y*cam.fov*PI/180*.45);if(o.z){cam.fov*=1-.42*o.z;cam.updateProjectionMatrix()}cam.updateMatrixWorld();
 window.MB={x:(n.x-p.x)/2*.75,y:(n.y-p.y)/2*.45,z:(n.z-p.z)/2*.5};MBP.uniforms.k.value=(o.x||o.y||o.z)&&Math.abs(o.x)+Math.abs(o.y)+Math.abs(o.z)>.05?0:1;
 skyM.uniforms.t.value=f*.00035;grade.uniforms.fz.value=0;comp.render()};
const draw=(f)=>{let i=SH.length-1;while(f<SH[i][0])i--;const g=window.C2.getContext('2d');g.globalAlpha=1;g.imageSmoothingQuality='high';one(i,f);const m=window.MB;let L=Math.max(Math.abs(m.x)*W,Math.abs(m.y)*H,Math.abs(m.z)*W*.6);
 if(L<6){g.drawImage(ren.domElement,0,0,W,H);return g}
 // motion smear: average of shifted (or scaled) copies, always covering the frame
 const N=Math.min(44,Math.ceil(L/9)+2);const c1=window.C3||(window.C3=document.createElement('canvas'));if(!c1.width||c1.width!==W){c1.width=W;c1.height=H}const h=c1.getContext('2d');h.imageSmoothingQuality='high';h.drawImage(ren.domElement,0,0,W,H);
 for(let k=0;k<N;k++){const t=k/(N-1)-.5;g.globalAlpha=1/(k+1);const s=1+Math.abs(m.x)+Math.abs(m.y)+Math.abs(m.z)*(t+.5)*1.2,w=W*s,q=H*s;g.drawImage(c1,(W-w)/2+m.x*W*t,(H-q)/2+m.y*H*t,w,q)}g.globalAlpha=1;return g};
window.CNT=()=>{const t=o=>{let n=0;o.traverse(q=>{if(q.isMesh)n+=(q.geometry.index?q.geometry.index.count:q.geometry.attributes.position.count)/3*(q.isInstancedMesh?1:1)});return Math.round(n/1000)};return JSON.stringify([ST,ch,P].map(g=>Object.fromEntries(Object.entries(g).map(([k,v])=>[k,t(v)]).filter(e=>e[1]>25))))};
