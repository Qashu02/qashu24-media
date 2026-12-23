import {THREE,ink,clamp,lerp,rnd,makeChar} from './lib.js';
import * as WD from './world2.js';
import {K,sign,stencil,R,pick,PI,h1} from './kit.js';
import {initM,A,flagWave,lab} from './sets.js';
import * as TW from './town.js';
import * as FR from './front.js';
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/examples/jsm/postprocessing/RenderPass.js';
import {GTAOPass} from 'three/examples/jsm/postprocessing/GTAOPass.js';
import {UnrealBloomPass} from 'three/examples/jsm/postprocessing/UnrealBloomPass.js';
import {ShaderPass} from 'three/examples/jsm/postprocessing/ShaderPass.js';
import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js';
const W=window.RW||1080,H=W*16/9,SS=window.SSF||1.15,SW=Math.round(W*SS),SH2=Math.round(H*SS),{fbm,ss,tex}=WD,V=(...a)=>new THREE.Vector3(...a);
const SUN0=V(.70,.50,.56).normalize();
const io=t=>{t=clamp(t);return t*t*(3-2*t)},seg=(f,a,b)=>clamp((f-a)/(b-a)),eo=t=>1-Math.pow(1-clamp(t),3),back=t=>{t=clamp(t);const c=1.9;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};
let sc,cam,comp,ren,ao,sun,hemi,PL=[],sky,skyM,M,ST={},ch={},spool=[],si=0,ftex,deb=[],P={},grade,flk,rkM;
// time-stop clock: the world stops at FZ while the camera swings, then moves on
const wt=f=>f;
const talk=(k,f)=>{const e=window.ENV[k];return e?clamp((e[window.NF2|0]||0)*1.15):0};
window.init=async()=>{await document.fonts.load('80px Luckiest');ren=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});ren.setPixelRatio(1);ren.setSize(SW,SH2);ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFSoftShadowMap;ren.toneMapping=THREE.ACESFilmicToneMapping;
 sc=new THREE.Scene();cam=new THREE.PerspectiveCamera(50,9/16,.15,1400);sc.fog=new THREE.Fog('#f0c49a',60,420);
 skyM=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,uniforms:{sd:{value:SUN0},t:{value:0},st:{value:0},c0:{value:V(1.3,.55,.2)},c1:{value:V(.8,.4,.45)},c2:{value:V(.12,.2,.6)},c3:{value:V(.02,.06,.34)},cl:{value:V(1,1,1)},sr:{value:0}},vertexShader:`varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec3 p;uniform vec3 sd;uniform float t,st,sr;uniform vec3 c0,c1,c2,c3,cl;float h(vec2 q){return fract(sin(dot(q,vec2(127.1,311.7)))*43758.5453);}float n(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}float F(vec2 q){float s=0.,a=.5;for(int i=0;i<7;i++){s+=a*n(q);q=mat2(1.6,1.2,-1.2,1.6)*q;a*=.5;}return s;}
 void main(){vec3 d=normalize(p);float y=d.y;vec3 k=mix(c0,c1,smoothstep(0.,.16,y));k=mix(k,c2,smoothstep(.10,.36,y));k=mix(k,c3,smoothstep(.28,.75,y));{vec2 g=vec2(atan(d.z,d.x)*60.,y*70.);vec2 id=floor(g);vec2 o=fract(g)-.5;float r=h(id);k+=sr*step(.965,r)*smoothstep(.16,.02,length(o))*smoothstep(.12,.4,y)*vec3(1.,1.05,1.3)*(.5+r);}k+=vec3(.6,.28,.08)*pow(max(dot(d,sd),0.),5.);
 vec2 q=d.xz/(max(y,.02)+.16);q=mat2(.82,.57,-.57,.82)*q;q.x+=t;vec2 w=q*vec2(.55,2.4);w+=vec2(F(q*1.3)*1.6,F(q*1.1+7.)*1.2);float c=F(w*1.25);float m=smoothstep(.5,.86,c)*smoothstep(.03,.2,y)*(.35+.65*smoothstep(.3,.62,F(q*.55+3.)));
 vec2 u=vec2(atan(d.z,d.x)*5.,y*13.);float cu=F(u*vec2(1.,1.3)+vec2(0.,F(u*2.)*.8));float cm=smoothstep(.50,.60,cu-abs(y-.17)*2.0)*step(.02,y);float lt=smoothstep(.0,.16,F(u*vec2(1.,1.3)+vec2(-.12,.22)+vec2(0.,F(u*2.)*.8))-cu+.10);
 vec3 cc=mix(vec3(1.2,.78,.54),vec3(1.1,.98,.90),smoothstep(.12,.6,y));k=mix(k,cc*cl,m*.6);k=mix(k,mix(vec3(1.35,.95,.72),vec3(.55,.40,.60),lt)*cl,cm*.9);float q2=F(q*1.6+3.),q3=F(q*3.1+q2*1.4);vec3 g=mix(vec3(.62,.66,.72),vec3(.27,.32,.41),smoothstep(0.,.55,y));g*=.72+.62*q3;k=mix(k,g,st);gl_FragColor=vec4(k,1.);
 #include <colorspace_fragment>
 }`});sky=new THREE.Mesh(new THREE.SphereGeometry(900,64,40),skyM);sc.add(sky);
 {const es=new THREE.Scene();es.add(new THREE.Mesh(new THREE.SphereGeometry(50,32,24),skyM));const gd=new THREE.Mesh(new THREE.CircleGeometry(50,32),new THREE.MeshBasicMaterial({color:'#a87a5a'}));gd.rotation.x=-PI/2;gd.position.y=-2;es.add(gd);sc.environment=new THREE.PMREMGenerator(ren).fromScene(es,.01).texture}
 sun=new THREE.DirectionalLight('#ffd2a0',6.2);sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);sun.shadow.bias=-.0004;sun.shadow.normalBias=.04;sc.add(sun,sun.target);hemi=new THREE.HemisphereLight('#9cc0ee','#a8764c',1.1);sc.add(hemi);
 for(let i=0;i<3;i++){const p=new THREE.PointLight('#ffb060',0,0,1.6);sc.add(p);PL.push(p)}
 M=initM();TW.initT(M);TW.makeFlag();FR.initF(M);ST={front:FR.front(),lab:lab()};for(const s of Object.values(ST)){s.visible=false;sc.add(s)}
 if(A.flag){ST.front.add(A.flag);A.flag.position.set(-95.95,5.6,-6);A.flag.scale.setScalar(.8)}
 const mk=(n,o)=>{const g=makeChar(o);g.visible=false;sc.add(g);ch[n]=g;return g};
 const US={coat:'#77744a',pants:'#6b6a44',collar:'#6b6a44',belt:'#5a4630',btn:'#c9b27a',hat:'helmet',hatC:'#5d6440',cuff:'#77744a',shoe:'#4a3424'};
 mk('wh',{...US,glasses:1,hair:'#6a4a2c',skin:'#f0b892',off:23,iris:'#3f7fb0',mil:1});
 mk('sA',{...US,stache:1,hair:'#2a1c16',skin:'#dfa076',off:5,iris:'#6b4423'});
 mk('sB',{...US,hair:'#c8843a',skin:'#f5c0a0',off:61,iris:'#4f9a5a'});
 mk('sC',{...US,hair:'#1c1412',skin:'#b27850',skin2:'#9a6440',off:37,iris:'#5a3a22'});
 mk('sD',{...US,stache:1,hair:'#4a2c1c',skin:'#eeb08c',off:17,iris:'#6b4423'});
 mk('om',{...US,hair:'#8a5a2c',skin:'#f5bd98',off:11,iris:'#4f7f4a'});
 mk('ar1',{...US,hat:'garrison',hatC:'#6b6a44',hatB:'#6b6a44',hair:'#2a1c16',skin:'#e8a880',off:41,iris:'#6b4423'});
 mk('ar2',{...US,stache:1,hair:'#4a2c1c',skin:'#d89a70',off:57,iris:'#6b4423'});
 mk('offi',{...US,hat:'police',hatC:'#5f6238',mil:1,stache:1,hair:'#d8d2c8',skin:'#f0a888',off:23,iris:'#3f7fb0'});
 const GE={coat:'#6f7468',pants:'#5d6258',collar:'#8a3a2a',belt:'#2a2420',btn:'#b8b8a8',hat:'helmet',hatC:'#5c6158',cuff:'#6f7468',shoe:'#2a2420'};
 mk('g1',{...GE,stache:1,hair:'#3a2a1c',skin:'#eeb08c',off:5,iris:'#5a6a7a'});mk('g2',{...GE,hair:'#a87a4a',skin:'#f0b892',off:41,iris:'#5a6a7a'});mk('g3',{...GE,stache:1,hair:'#2a1c16',skin:'#e0a07a',off:17,iris:'#5a6a7a'});
 mk('doc',{coat:'#f2efe6',pants:'#6b6a44',collar:'#fff',btn:'#d0312a',belt:'#d0312a',stache:1,hair:'#8a8478',skin:'#f0b090',off:23,iris:'#3f7fb0',glasses:1});
 mk('sci',{hr:1,coat:'#f4f6f8',pants:'#3a4258',collar:'#fff',tie:'#2f6fb0',btn:'#c9c2b0',glasses:1,hair:'#2a1c16',skin:'#c88a60',skin2:'#b07450',off:11,iris:'#5a3a22'});
 mk('sci2',{hr:2,lady:1,coat:'#f4f6f8',trim:'#7ab0e0',hair:'#6a3f22',skin:'#f8caa8',off:37,iris:'#4f7f4a',cuff:'#f4f6f8'});
 const prop=(n,g)=>{g.visible=false;sc.add(g);P[n]=g;return g};
 for(const n of['pg','pg2','pg3'])prop(n,FR.pigeon({can:1}));prop('pw',FR.pigeon({patch:1,band:1,oneleg:1}));prop('pwood',FR.pigeon({patch:1,band:1,wood:1}));prop('pc',FR.pigeon({patch:1,wood:1}));
 {const k=new K();k.box(.9,.06,.6,M.wood,[0,0,0]);for(const x of[-.45,.45])for(const z of[-.3,.3])k.box(.05,.62,.05,M.dark,[x,.31,z]);for(const z of[-.3,.3]){k.box(.92,.05,.05,M.wood,[0,.6,z]);for(let i=1;i<8;i++)k.box(.018,.6,.018,M.wood,[-.45+i*.1125,.3,z])}for(const x of[-.45,.45]){k.box(.05,.05,.62,M.wood,[x,.6,0]);for(let i=1;i<6;i++)k.box(.018,.6,.018,M.wood,[x,.3,-.3+i*.1])}prop('bask',k.build())}
 {const k=new K();k.box(1.3,1.1,1.1,M.dark,[0,.55,0],[0,0,0],1.2);k.box(1.36,.08,1.16,M.wood,[0,1.12,0]);const G=new THREE.Group();G.add(k.build());const gl=new THREE.Mesh(new THREE.BoxGeometry(1.2,1.0,1.0),new THREE.MeshPhysicalMaterial({color:'#dfeef4',roughness:.05,transparent:true,opacity:.06,depthWrite:false}));gl.position.y=1.66;G.add(gl);const e=new THREE.Mesh(new THREE.BoxGeometry(1.22,.03,1.02),M.wood);e.position.y=2.16;G.add(e);prop('case',G)}
 {const k=new K();k.cyl(.012,.004,.5,M.chrome,[0,0,0],[0,0,0],8);k.cyl(.03,.03,.16,M.white,[0,.3,0],[0,0,0],10);prop('pip',k.build())}
 {const k=new K();k.box(.03,.02,.3,M.chrome,[0,0,.15]);k.box(.05,.05,.24,M.dark,[0,0,-.12]);prop('knife',k.build())}
 {const k=new K();k.cyl(.04,.03,.4,M.wood,[0,0,0],[0,0,0],8);prop('wleg',k.build())}
 {const k=new K();k.box(.5,.03,.65,M.paper,[0,0,0]);k.box(.04,.04,.4,M.dark,[.32,.03,0],[0,.3,0]);prop('pad',k.build())}
 {const k=new K();for(let i=0;i<16;i++){k.cyl(.04,.04,.3,M.glass,[(i%8)*.12-.42,.15,((i/8)|0)*.14],[0,0,0],10)}k.box(1.1,.06,.36,M.wood,[0,0,.07]);prop('tubes',k.build())}
 {const k=new K();k.box(.06,.08,1.5,M.dark,[0,0,0]);k.box(.04,.04,.7,M.steel,[0,.03,.85]);k.box(.07,.16,.3,M.dark,[0,-.08,-.4]);prop('rf1',k.build());prop('rf2',k.build());prop('rf3',k.build())}
 M.cream.color.set('#3f93c4');{const k=new K();for(let r=0;r<2;r++)for(let i=0;i<5-r;i++)k.sph(M.canvas,[-1.3+i*.64+r*.3,.14+r*.24,0],[.37,.16,.25],[0,.1*i,0],16);k.sph(M.olive,[.55,.62,.0],[.33,.22,.33],[0,0,.2],20);prop('fg',k.build());const q=new K();q.cyl(.05,.06,2.2,M.dark,[0,1.1,0],[0,0,.08],8);for(const y of[1.75,1.3,.8])q.tube([[-1.6,y+.1,0],[-.8,y-.08,.1],[0,y,0],[.8,y-.1,-.1],[1.7,y+.05,0]],.013,M.steel,30,5);for(const y of[1.75,1.3,.8])for(let x=-1.5;x<1.6;x+=.3)q.box(.09,.012,.012,M.steel,[x,y-.02+.05*Math.cos(x*4),0],[0,0,x*5]);prop('wire',q.build())}
 deb=[];for(let i=0;i<40;i++){const m=new THREE.Mesh(new THREE.DodecahedronGeometry(.09+.07*h1(i,1),0),new THREE.MeshStandardMaterial({color:i%3?'#4b3626':'#6a5040',roughness:1}));m.castShadow=true;m.visible=false;sc.add(m);deb.push(m)}
 // feathers
 {const g=new THREE.PlaneGeometry(.09,.03);P.fth=[];for(let i=0;i<24;i++){const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:i%3?'#b8bec8':'#6e7886',roughness:.8,side:THREE.DoubleSide}));m.visible=false;sc.add(m);P.fth.push(m)}}
 const card=(n,w,h,fn,ds)=>{const g=sign(w,h,fn,{tr:false,ds:1,px:360});g.material.roughness=.95;g.castShadow=true;g.material.side=THREE.FrontSide;const bk=new THREE.Mesh(new THREE.PlaneGeometry(w,h),M.paper);bk.position.z=-.006;g.add(bk);return prop(n,g)};
 const T=(g,t,x,y,s,c,mw)=>{g.fillStyle=c;g.font=`${s}px Luckiest`;g.textAlign='center';g.fillText(t,x,y,mw)},paper=(g,w,h)=>{g.fillStyle='#f7eed6';g.fillRect(0,0,w,h);for(let i=0;i<500;i++){g.fillStyle=`rgba(150,110,60,${rnd()*.06})`;g.fillRect(rnd()*w,rnd()*h,rnd()*50,2)}};

 card('note',1.0,1.3,(g,w,h)=>{paper(g,w,h);g.fillStyle='#2b3a6a';g.font=`bold ${h*.054}px serif`;g.textAlign='left';['TO HEADQUARTERS:','','We are along the road','parallel 276.4.','','Our own artillery is','dropping a barrage','directly on us.','','For heaven\'s sake','stop it.','','   - WHITTLESEY'].forEach((t,i)=>g.fillText(t,w*.08,h*(.1+i*.062)));});
 card('male',1.7,1.0,(g,w,h)=>{g.fillStyle='#f7f2e2';g.fillRect(0,0,w,h);g.strokeStyle='#2f6fb0';g.lineWidth=h*.06;g.strokeRect(h*.06,h*.06,w-h*.12,h-h*.12);T(g,'DNA RESULT',w/2,h*.27,h*.16,'#2b2a30',w*.8);T(g,'MALE \u2642',w/2,h*.72,h*.42,'#2f6fb0',w*.86)});
 card('dna',2.6,1.9,(g,w,h)=>{g.fillStyle='#16324f';g.fillRect(0,0,w,h);for(let i=0;i<46;i++){const y=h*.1+i*h*.018,a=i*.36,x1=w*.5+Math.sin(a)*w*.16,x2=w*.5-Math.sin(a)*w*.16;g.strokeStyle=['#ff6a5a','#ffd25a','#6ad0ff','#8aff9a'][i%4];g.lineWidth=7;g.beginPath();g.moveTo(x1,y);g.lineTo(x2,y);g.stroke();g.fillStyle='#fff';g.beginPath();g.arc(x1,y,9,0,7);g.arc(x2,y,9,0,7);g.fill()}T(g,'DNA TEST',w*.5,h*.97,h*.1,'#fff',w*.8)});
 card('label',.7,.22,(g,w,h)=>{g.fillStyle='#2a2420';g.fillRect(0,0,w,h);T(g,'CHER AMI - 1918',w/2,h*.68,h*.48,'#f2d27a',w*.9)});
 card('smith',3.4,.55,(g,w,h)=>{g.fillStyle='#24324a';g.fillRect(0,0,w,h);T(g,'MUSEUM LAB - 2021',w/2,h*.72,h*.58,'#f4f1e6',w*.9)});
 card('cross',.7,.7,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);g.fillStyle='#d0312a';g.fillRect(w*.38,h*.12,w*.24,h*.76);g.fillRect(w*.12,h*.38,w*.76,h*.24)});

 flk=new THREE.InstancedMesh(new THREE.SphereGeometry(.028,8,6),new THREE.MeshBasicMaterial({color:'#f6faff'}),900);flk.frustumCulled=false;flk.userData.noAO=1;flk.visible=false;sc.add(flk);
 rkM=new THREE.InstancedMesh(new THREE.DodecahedronGeometry(.1,0),new THREE.MeshStandardMaterial({color:'#7d7c7c',roughness:1}),170);rkM.frustumCulled=false;rkM.castShadow=true;rkM.visible=false;sc.add(rkM);
 // smoke/fire puffs
 const puff=(soft)=>tex(256,256,(g,w)=>{const im=g.createImageData(w,w);for(let j=0;j<w;j++)for(let i=0;i<w;i++){const x=i/w*2-1,y=j/w*2-1,r=Math.hypot(x,y),n=fbm(x*2.6+9,y*2.6+9,5),a=clamp((1-r-(.62-n)*soft)*2.6);const l=clamp(.62+.9*(n-.45)-.3*y);const o=(j*w+i)*4;im.data[o]=im.data[o+1]=im.data[o+2]=255*l;im.data[o+3]=255*a*a*(3-2*a)}g.putImageData(im,0,0)});ftex=[puff(1.1),puff(1.35)];
 for(let i=0;i<230;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:ftex[i%2],transparent:true,depthWrite:false}));s.visible=false;sc.add(s);spool.push(s)}
 const rt=new THREE.WebGLRenderTarget(SW,SH2,{type:THREE.HalfFloatType,samples:4});comp=new EffectComposer(ren,rt);comp.setPixelRatio(1);comp.setSize(SW,SH2);comp.addPass(new RenderPass(sc,cam));ao=new GTAOPass(sc,cam,SW,SH2);ao.updateGtaoMaterial({radius:.6,distanceExponent:1.2,thickness:1.2,scale:1.2,samples:12});ao.blendIntensity=.85;const ov=ao.overrideVisibility.bind(ao),hid=[];sc.traverse(o=>{if(o.isSprite||o===sky||o.userData.noAO||(o.material&&o.material.wireframe))hid.push(o)});ao.overrideVisibility=function(){ov();hid.forEach(o=>{o._v=o.visible;o.visible=false})};const rv=ao.restoreVisibility.bind(ao);ao.restoreVisibility=function(){rv();hid.forEach(o=>o.visible=o._v)};comp.addPass(ao);comp.addPass(new UnrealBloomPass(new THREE.Vector2(SW,SH2),.26,.6,.95));comp.addPass(new OutputPass());
 grade=new ShaderPass({uniforms:{tDiffuse:{value:null},fz:{value:0},sat:{value:1.2}},vertexShader:`varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec2 v;uniform sampler2D tDiffuse;uniform float fz,sat;void main(){vec3 c=texture2D(tDiffuse,v).rgb;float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,sat);c+=mix(vec3(-.014,.0,.045),vec3(.034,.008,-.030),smoothstep(.08,.6,l));c=clamp(c,0.,1.);c=mix(c,c*c*(3.-2.*c),.38);float l2=dot(c,vec3(.3,.59,.11));vec3 cold=mix(vec3(l2),c,.58)*vec3(.84,.98,1.16)+vec3(0.,.008,.03);float r=length((v-.5)*vec2(1.,1.2));float vg=1.-(.14+.2*fz)*smoothstep(.35,.95,r);gl_FragColor=vec4(mix(c,cold,fz*.85)*vg,1.);}`});comp.addPass(grade);
 const C2=document.createElement('canvas');C2.width=W;C2.height=H;window.C2=C2;return true};
// ---------------- per-frame helpers
const mood=(dir,col,I,hs,hg,hi,env,ex,foc,rg)=>{sun.color.set(col);sun.intensity=I;hemi.color.set(hs);hemi.groundColor.set(hg);hemi.intensity=hi;sc.environmentIntensity=env;ren.toneMappingExposure=ex;sun.target.position.set(...foc);sun.position.copy(sun.target.position).addScaledVector(dir,rg*2.2);const c=sun.shadow.camera;c.left=c.bottom=-rg;c.right=c.top=rg;c.near=.5;c.far=rg*4.6;c.updateProjectionMatrix();sun.shadow.normalBias=rg>14?.05:.02};
const lamp=(i,c,I,p)=>{PL[i].color.set(c);PL[i].intensity=I;PL[i].position.set(...p)};
const SUNH=V(-.62,.55,.56).normalize();
// outdoor: n=set, st 0 clear .. 1 storm
const ext=(n,foc=[0,0,0],rg=16,st=0)=>{ST[n].visible=sky.visible=true;sc.background=null;const dir=n==='sta'||n==='snow'?SUNH:SUN0;skyM.uniforms.sd.value=dir;skyM.uniforms.st.value=st;const a=new THREE.Color('#f0c49a'),b=new THREE.Color('#98a4b2');sc.fog.color.copy(a.lerp(b,st));sc.fog.near=lerp(60,18,st);sc.fog.far=lerp(430,190,st);mood(dir,st>.5?'#dfe8f2':'#ffd0a0',lerp(5.6,1.5,st),st>.5?'#b4c6da':'#9cc0ee',st>.5?'#7a6a5c':'#b08058',lerp(1.15,2.3,st),lerp(.62,.75,st),.92,foc,rg)};
const IN={lab:()=>{mood(V(-.5,.75,.75).normalize(),'#ffdcb0',3.0,'#fff0d8','#8a6a4c',.95,.45,.95,[0,0,-1.5],10);lamp(0,'#ffbe70',12,[3.2,2.3,-1.4]);lamp(1,'#ffc880',14,[-5,3.2,-.6])},office:()=>{mood(V(.5,.75,.8).normalize(),'#ffd8a8',3.1,'#ffeed6','#8a5a40',.9,.5,.95,[0,0,-1.5],10);lamp(0,'#ffb860',10,[-1.9,2.3,-1.3]);lamp(1,'#ffd090',16,[0,3.6,-4.4])}};
const inn=n=>{ST[n].visible=true;sc.background=new THREE.Color('#1a1412');sc.fog.near=400;sc.fog.far=900;IN[n]()};
const put=(n,x,y,z,ry,p)=>{const g=ch[n];g.visible=true;g.position.set(x,y,z);g.rotation.set(0,ry,0);g.pose(p);if(p.sit){for(const i of[2,3])g.children[i].rotation.x=-1.45}g.updateMatrixWorld();return g};
const rel=(n,p)=>{const g=typeof n==='string'?ch[n]:n;return V(...p).multiplyScalar(g.scale.x).applyEuler(g.rotation).add(g.position)};
const C=(a,b,fov=46,roll=0)=>{const v=q=>Array.isArray(q)?V(...q):q;cam.fov=fov;const B0=v(b);let A=v(a);A=B0.clone().add(A.clone().sub(B0).multiplyScalar(window.ZK||1));const BX=window.BX||[-6.75,6.75,-5.3,5.3,4.0];A.x=clamp(A.x,BX[0],BX[1]);A.z=clamp(A.z,BX[2],BX[3]);A.y=Math.min(A.y,BX[4]);A.y=Math.max(A.y,.25);cam.position.copy(A);cam.lookAt(v(b));if(roll)cam.rotateZ(roll);cam.updateProjectionMatrix();cam.updateMatrixWorld()};
const L3=(a,b,t)=>a.map((x,i)=>lerp(x,b[i],t));
// camera travels from person A to person B: cam a0->a1, look b0->b1
const PAN=(a0,b0,a1,b1,t,fov=46)=>C(L3(a0,a1,io(t)),L3(b0,b1,io(t)),fov);
const obj=(n,x,y,z,r=[0,0,0],s=1)=>{const g=P[n];g.visible=true;g.position.set(x,y,z);g.rotation.set(...r);g.scale.setScalar(s);return g};
const hold=(n,who,p,r=[0,0,0],s=1,d=[0,0,0])=>{const q=rel(who,p);return obj(n,q.x+d[0],q.y+d[1],q.z+d[2],r,s)};
const spr=(x,y,z,s,c,o,r=0)=>{if(si>=spool.length||o<=.01)return;const q=spool[si++];q.visible=true;q.position.set(x,y,z);q.scale.setScalar(s);q.material.color.setRGB(...c);q.material.opacity=o;q.material.rotation=r};
const fcol=q=>q<.22?L3([3.2,1.9,.55],[2.7,.80,.09],q/.22):q<.55?L3([2.7,.80,.09],[1.0,.2,.04],(q-.22)/.33):L3([.85,.2,.05],[.16,.13,.12],(q-.55)/.3>1?1:(q-.55)/.3);
const boom=(t,x,y,z,s,n=56,sd=1)=>{if(t<0)return;for(let i=0;i<n;i++){const a=h1(i,sd)*6.283,e=Math.asin(h1(i,sd+1)),v=.35+.65*h1(i,sd+2),l=.7+1.1*h1(i,sd+3),q=t/l;if(q>=1.25)continue;const r=s*v*(1-Math.exp(-t*6));spr(x+Math.cos(a)*Math.cos(e)*r,y+Math.sin(e)*r*1.1+s*.55*t,z+Math.sin(a)*Math.cos(e)*r,s*(.45+.6*Math.min(1,q)*1.1),fcol(q*.9),clamp((1.25-q)*2.2)*clamp(t*14),a+t*(h1(i,9)-.5)*2)}};
const airb=(t,x,y,z,s,n=26,sd=1)=>{if(t<0)return;for(let i=0;i<n;i++){const a=h1(i,sd)*6.283,e=Math.asin(h1(i,sd+1)*2-1),l=.8+.9*h1(i,sd+3),q=t/l;if(q>=1.25)continue;const r=s*(.35+.65*h1(i,sd+2))*(1-Math.exp(-t*7));spr(x+Math.cos(a)*Math.cos(e)*r,y+Math.sin(e)*r,z+Math.sin(a)*Math.cos(e)*r,s*(.5+.6*Math.min(1,q)),fcol(q*.8),clamp((1.25-q)*2.2)*clamp(t*14),a+t*(h1(i,9)-.5))}};
const puffs=(t,x,y,z,s,n=9,sd=3,dir=[0,1,0],c=[.92,.86,.78])=>{if(t<0||t>1.6)return;for(let i=0;i<n;i++){const v=s*(.5+h1(i,sd))*(1-Math.exp(-t*4)),q=t/1.6;spr(x+dir[0]*v+(h1(i,sd+1)-.5)*s*.7*(.4+q*1.6),y+dir[1]*v+.3*s*q+(h1(i,sd+2)-.5)*s*.5,z+dir[2]*v+(h1(i,sd+3)-.5)*s*.7,s*(.35+.7*q),c,.8*(1-q)*clamp(t*20),i)}};
const cumu=(x,y,z,s,sd=1,g=1)=>{for(let i=0;i<13;i++){const a=(i/12-.5)*2,h=1-a*a;const px=a*s*1.0,py=(h1(i,sd)*h*.55+.02)*s;spr(x+px,y+py,z+(h1(i,sd+1)-.5)*s*.5,s*(.55+.45*h),[1.55*g,1.45*g,1.38*g],.95,h1(i,sd+2)*6)}};
const smoke=(f,x,y,z,s,n=14,sd=5,c=[.2,.17,.16],o=.55,h=5)=>{for(let i=0;i<n;i++){const q=((f/90+i/n)%1);spr(x+(h1(i,sd)-.5)*s*(.5+q*2)+q*s*1.2,y+q*s*h,z+(h1(i,sd+1)-.5)*s,s*(.7+q*2.0),L3(c,[.75,.58,.48],q*.8),o*(1-q)*Math.min(1,q*8),h1(i,2)*6+q*2)}};
const debris=(t,x,y,z,s,n=40,o=0)=>{if(t<0)return;for(let i=0;i<n;i++){const g=deb[i+o];if(!g)return;const a=h1(i,21)*6.283,v=s*(.5+h1(i,22)),vy=s*(1.1+1.5*h1(i,23));const Y=y+vy*t-.5*9.8*t*t;g.visible=Y>-.2;g.position.set(x+Math.cos(a)*v*t,Math.max(.04,Y),z+Math.sin(a)*v*t);g.rotation.set(t*(h1(i,24)-.5)*16,a,t*(h1(i,25)-.5)*16)}};
const spark=(f,x,y,z,s=1)=>{for(let i=0;i<4;i++)spr(x+(h1(i,f)-.5)*.06*s,y+(h1(i,f+3)-.2)*.09*s,z+(h1(i,f+5)-.5)*.06*s,(.10+.08*h1(i,f+9))*s,[3.2,2.0,.7],.9,i)};
const O3=new THREE.Object3D();
const shk=(t,a)=>t>=0?a*Math.exp(-t*4.5):0,S3=(f,s)=>[Math.sin(f*2.9)*s,Math.sin(f*3.7+1)*s,Math.sin(f*2.3+2)*s*.5],add=(a,b)=>a.map((x,i)=>x+b[i]);
const RY=0,PY=0;
// ---------------- Cher Ami helpers
const hg=FR.hgt,G2=FR.A2;
const pp=(n,x,z,ry,p)=>put(n,x,hg(x,z),z,ry,p);
const SK={R:[[1.5,.46,.14],[.62,.24,.42],[.07,.13,.52],[.015,.045,.29],[.8,.55,.8],.9,'#4a4478',50,520,[-.72,.42,.60],'#ffb27a',4.2,'#7f9cff','#4c4048',2.3,.6],
S:[[1.6,.70,.2],[1.05,.42,.34],[.22,.32,.72],[.04,.12,.48],[1.05,.8,.75],0,'#a8687a',90,760,[-.62,.40,.66],'#ffb060',5.6,'#7a98ff','#7a4a34',1.25,.55]};
const FW=(foc=[0,0,0],rg=12,m='R')=>{const q=SK[m];ST.front.visible=sky.visible=true;sc.background=null;const U=skyM.uniforms;U.c0.value.set(...q[0]);U.c1.value.set(...q[1]);U.c2.value.set(...q[2]);U.c3.value.set(...q[3]);U.cl.value.set(...q[4]);U.sr.value=q[5];U.st.value=0;const d=V(...q[9]).normalize();U.sd.value=m==='R'?V(.5,.06,-.85).normalize():V(-.45,.08,-.88).normalize();sc.fog.color.set(q[6]);sc.fog.near=q[7];sc.fog.far=q[8];mood(d,q[10],q[11],q[12],q[13],q[14],q[15],1.0,foc,rg);if(m==='R'){lamp(0,'#ff9a40',7,[-1.08,1.63,-2.9]);lamp(1,'#ff9a40',7,[2.62,1.63,-2.95])}};
// pigeon: n prop, pos, yaw, flap phase, amp, fold, pitch, roll, scale
const pg=(n,x,y,z,ry,ph,amp=1,fold=0,pit=0,rol=0,s=.5)=>{const g=obj(n,x,y,z,[0,0,0],s);if(fold)pit-=.32;g.rotation.set(pit,ry,rol,'YXZ');g.lg.rotation.x=fold?-pit:.9;g.flap(ph,amp,fold);return g};
const fth=(t,x,y,z,s=1,n=24)=>{if(t<0)return;for(let i=0;i<n;i++){const m=P.fth[i];const a=h1(i,3)*6.283,v=(.6+h1(i,4))*s;m.visible=t<3;m.position.set(x+Math.cos(a)*v*(1-Math.exp(-t*5))+.3*Math.sin(t*3+i)*t,y+(h1(i,5)-.3)*v*(1-Math.exp(-t*5))-t*.55*s,z+Math.sin(a)*v*(1-Math.exp(-t*5)));m.rotation.set(t*4+i,t*3*h1(i,6),t*5);m.scale.setScalar(s*1.2)}};
const flak=(t,x,y,z,s=1)=>{if(t<0)return;airb(t,x,y,z,s*.7,10,7);puffs(t,x,y,z,s*1.1,10,4,[0,.2,0],[.26,.25,.25])};
const muz=(t,x,y,z,s=1)=>{if(t<0||t>1.4)return;boom(t*1.6,x,y,z,s*.5,16,3);puffs(t,x,y,z,s*1.5,10,5,[-1,.3,0],[.8,.76,.7])};
const sh=(f,t0,a=.06)=>S3(f,shk((f-t0)/30,a));
const wing=f=>f*1.15;
const POS={sA:[-1.5,-1.3,.25],sB:[1.6,-1.5,-.25],sC:[-2.9,-2.4,.4],sD:[3.0,-2.5,-.4]};
const soldiers=(f,o={})=>{for(const n in POS){if(o.skip&&o.skip.includes(n))continue;const[x,z,r]=POS[n],i=n.charCodeAt(1);pp(n,x,z,r,{f:f+i*9,open:o.open??.85,brow:o.brow??.4,sad:o.sad??.5,frown:o.happy?0:1,mouth:o.m?o.m*(.7+.3*Math.sin(f*.5+i)):0,l:o.up&&i%2?'up':'down',r:o.up&&!(i%2)?'up':(i%2?'hip':'down'),gy:o.gy??0,bob:o.up?.07*Math.abs(Math.sin(f*.35+i)):0})}};
const WH=(f,o={},x=0,z=-.2,ry=0)=>pp('wh',x,z,ry,{f,open:.9,brow:.5,sad:.4,frown:1,mouth:0,l:'hip',r:'down',...o});
const ridge=(f)=>{[['g1',.75,-23.2],['g2',2,-22.4],['g3',3.2,-23.4]].forEach(([n,x,z],i)=>{pp(n,x,z,.12*(1-i),{f:f+i*13,open:.6,angry:1,brow:-.3,frown:1,mouth:0,l:[-.12,1.22,.45],r:[.24,1.02,.36]});const p=rel(n,[.05,1.14,.46]);obj('rf'+(i+1),p.x,p.y,p.z,[-.9,ch[n].rotation.y-1.2,0])})};
const FG=(x,z,ry=0,s=1)=>obj('fg',x,hg(x,z)-.05,z,[0,ry,0],s);
const WR=(x,z,ry=0,s=1)=>obj('wire',x,hg(x,z)-.1,z,[0,ry,0],s);
const TBL=1.045;
const stand=(n,x,z,y,ry,s)=>pg(n,x,y+.29*s,z,ry,0,0,1,0,0,s);
const inhand=(n,who,ry,s=.5,dy=0)=>{const b=rel(who,[0,1.27+dy,.52]);return pg(n,b.x,b.y+.29*s-.02,b.z,ch[who].rotation.y+ry,0,0,1,0,0,s)};
const HOLD={l:[-.13,1.22,.5],r:[.13,1.22,.5]};
const LAB=(cs=1)=>{inn('lab');mood(V(-.5,.6,.75).normalize(),'#ffb878',2.6,'#8fa4ff','#6a4430',.95,.4,1.0,[0,0,-1.5],10);lamp(0,'#ffae58',16,[3.2,2.3,-1.4]);lamp(1,'#ff9f50',18,[-4,3.4,.6]);A.board.visible=false;obj('dna',-.3,3.35,-4.8);obj('smith',3.2,4.4,-4.88,[0,0,0],.8);if(cs){obj('case',-2.6,0,-2.7);stand('pc',-2.6,-2.7,1.165,.9,.85);obj('label',-2.6,.75,-2.13,[0,0,0],.95)}obj('tubes',2.1,1.4,-1.35)};
const guns=(f,fire=[])=>{G2.guns.forEach((g,i)=>{const t=fire[i]!=null?(f-fire[i])/30:-1;g.position.x=84+i*7+(t>0&&t<.5?.25*Math.exp(-t*8):0);if(t>=0){const m=FR_muz(g);muz(t,m.x,m.y,m.z,1.2)}})};
const FR_muz=g=>{g.updateMatrixWorld();return V(...g.muzzle).applyMatrix4(g.matrixWorld)};
const crew0=f=>{put('ar2',90.5,0,-.2,-1.2,{f,open:.6,brow:.6,sad:.5,mouth:.2,l:'ear',r:'ear'});put('ar1',83.6,0,-1.6,-1.0,{f:f+7,open:.6,brow:.6,mouth:.25,l:'ear',r:'ear'});put('offi',88,0,3.2,-.9,{f,open:.85,brow:-.1,mouth:0,l:'fold',r:'fold',nod:-.05})};
const camp=(f,x=-92,z=2)=>FW([x,0,z],10,'S');
const crew=f=>{put('ar2',92.2,hg(92.2,-1.1),-1.1,-1.2,{f,open:.5,brow:.4,frown:1,l:'ear',r:'ear'});put('ar1',86,hg(86,-2.6),-2.6,-1.0,{f:f+7,open:.5,brow:.4,frown:1,l:'ear',r:'ear'})};
const SH=[
[0,(f,u)=>{FW([0,20,-6],10,'S');const z=lerp(-5.2,-3.7,u),hit=22,t=(f-hit)/30;const r=t>0?.9*Math.sin(Math.min(t,1)*PI*1.4):.12*Math.sin(f*.3);pg('pg',.1*Math.sin(f*.1)+.25*u,28+(t>0?-.5*t*t:0),z,-.65,wing(f),1,0,-.12,r,1.15);flak((f-6)/30,-1.7,29.5,-8,1.3);flak((f-hit+2)/30,1.0,28.7,z-1.0,1.0);fth(t,.1,28,z+.2,.9);C(add([1.0,27.55,-.2],sh(f,hit,.08)),[0,28.2,-5],54,.06)}],
[34,(f,u)=>{FW([0,20,-4],10,'S');const X=lerp(-1.0,1.2,u),t=(f-28)/30;pg('pg',X,28-.8*Math.sin(u*PI*.8),-4,PI/2-.3,wing(f)*1.4,1.1,0,.25,1.3*Math.sin(u*PI*1.5),1.15);fth(t,-.6,28,-3.9,.9);flak((f-48)/30,-2.6,29,-8,1.3);C(add([X-.7,28.5,-.9],sh(f,48,.05)),[X,27.75,-4],52,-.08)}],
// lost a leg
[62,(f,u)=>{camp(f,-100,7);pp('doc',-100.55,7.0,.3,{f,open:.9,brow:.7,sad:.9,frown:1,l:'hip',r:[.42,1.2,.5],gx:.3,gy:-.6,nod:.18});stand('pw',-99.75,7.95,TBL,.95+.12*Math.sin(f*.1),.95);C(L3([-99.0,1.5,10.7],[-99.1,1.42,10.3],u),[-99.95,1.5,7.6],46,.03)}],
// saved 194 soldiers
[95,(f,u)=>{FW([0,0,0],9);soldiers(f,{up:1,m:.75,brow:.9,open:1,happy:1});WH(f,{open:1,brow:.8,sad:0,frown:0,mouth:.55,l:'hip',r:'hip'});FG(-.9,2.4,.1);C(L3([.5,1.0,5.6],[.35,1.1,5.1],u),[0,1.75,-1],58,-.03)}],
[136,(f,u)=>{FW([0,0,0],9);soldiers(f,{up:1,m:.6,brow:.9,open:1,happy:1});WH(f,{sad:0,frown:0});PAN([-2.7,1.65,1.9],[-2.5,1.62,-2.2],[-1.2,1.65,2.3],[-1.35,1.6,-1.2],u,50)}],
// or so the legend goes: museum
[192,(f,u)=>{LAB();C(L3([-1.6,2.1,.2],[-1.75,2.02,-.2],u),[-2.6,1.55,-2.7],50,.03)}],
// Whittlesey trapped in a forest
[238,(f,u)=>{FW([0,0,-4],16);soldiers(f);WH(f);smoke(f,-7,0,-7,1.3,9);WR(.9,6.6,.15,1.15);C(L3([1.4,3.9,10.6],[.9,2.9,9.0],io(u)),[0,2.9,-6],60)}],
[272,(f,u)=>{FW([0,0,0],8);soldiers(f,{skip:['sB']});const s=Math.sin((f-272)*.11);WH(f,{open:1,brow:.8,sad:.7,turn:.45*s,gx:.5*s});C(L3([.75,1.15,3.1],[.65,1.2,2.8],u),[0,1.62,-.4],52,.04)}],
[300,(f,u)=>{FW([0,0,0],8);soldiers(f,{gy:.3,sad:.9});WH(f,{gx:-.6,turn:-.3});FG(-1.1,1.4,.1,.8);PAN([.2,1.6,2.9],[0,1.6,-.3],[-1.1,1.55,2.1],[-1.6,1.58,-1.4],seg(f,304,322),50)}],
// Germans all around them
[326,(f,u)=>{FW([2,5,-22],8);ridge(f);const h=hg(2,-22);C(L3([2.5,h+.1,-16.2],[2.4,h+.2,-16.7],u),[2,h+1.9,-22.6],54,-.06)}],
[358,(f,u)=>{FW([0,0,0],8);soldiers(f,{gy:.8,brow:1,sad:1,open:1});WH(f,{open:1,brow:1,sad:.8,gy:.8,nod:-.18});FG(.9,1.6,-.1,.85);C(L3([1.5,.95,3.0],[1.4,.98,2.7],u),[.7,1.75,-.9],56,.05)}],
// shells start falling
[390,(f,u)=>{FW([0,0,-2],10);const t=(f-396)/30;soldiers(f,{brow:1,sad:1,open:1,m:t>0?.8:0});WH(f,{open:1,brow:1,sad:.8,mouth:t>0?.8:0});boom(t,-2.2,hg(-2,-6),-6.2,2.6,64,2);debris(t,-2.2,.3,-5.6,4);if(t>0)lamp(2,'#ff7a20',90*Math.exp(-t*3),[-2,2.2,-5]);smoke(f,-6.5,0,-6,1.5,8);C(add(L3([.6,1.3,5.2],[.5,1.3,4.9],u),sh(f,397,.12)),[-.3,1.95,-2],58,-.05)}],
[414,(f,u)=>{FW([0,0,-2],10);const t=(f-416)/30;soldiers(f,{brow:1,sad:1,open:1,m:.9});boom(t,3.0,hg(3,-6),-6,2.3,60,5);debris(t,3,.3,-5.4,3.6);if(t>0)lamp(2,'#ff7a20',90*Math.exp(-t*3),[3,2.2,-5]);smoke(f,-3,0,-6.2,1.7,10);C(add(L3([2.4,1.5,2.4],[2.35,1.5,2.2],u),sh(f,417,.1)),[1.9,1.65,-1.8],54,.06)}],
// Sir! Those are OUR shells!
[434,(f,u)=>{FW([-1,0,0],8);const m=talk('S',f);soldiers(f,{skip:['sA'],brow:.9,sad:.9});pp('sA',-1.5,-.9,.25,{f,open:1,brow:1,sad:.6,frown:1,mouth:m,nod:-.12*m,l:'hip',r:[.55,1.62,.36]});smoke(f,-5,0,-6,1.6,12);smoke(f,3,0,-6,1.5,10,3);C(L3([-.75,1.4,1.95],[-.8,1.42,1.75],u),[-1.35,1.68,-.9],50,.04)}],
[468,(f,u)=>{FW([0,0,0],8);const m=talk('S',f);soldiers(f,{skip:['sA','sC'],brow:.9,sad:.9});pp('sA',-1.35,-.5,.75,{f,open:1,brow:1,sad:.5,frown:1,mouth:m,l:'hip',r:'hip',gx:.4});WH(f,{open:1,brow:1,sad:.8,mouth:f>488?.6:0,gx:-.5,turn:-.25},0,-.2,-.25);smoke(f,3,0,-6,1.6,12);PAN([-.9,1.6,2.3],[-1.3,1.62,-.5],[.45,1.6,2.6],[.05,1.62,-.3],seg(f,470,490),50)}],
// Yep! Their own army is bombing them: muzzle into the lens
[501,(f,u)=>{FW([90,0,-1],10,'S');crew(f);guns(f,[null,516,null]);C(add(L3([86.3,1.55,-.7],[86.45,1.5,-.85],u),sh(f,517,.1)),[91.3,1.65,-2.1],56,-.05)}],
[532,(f,u)=>{FW([90,0,0],12,'S');crew(f);guns(f,[552,534,562]);put('offi',88.3,hg(88.3,1.6),1.6,-.25,{f,open:.6,brow:-.1,mouth:0,l:'hip',r:'hip',nod:-.06,tilt:.06});C(add(L3([87.6,1.25,5.3],[87.7,1.25,5.0],u),sh(f,553,.05)),[88.7,1.75,-.5],56,.04)}],
// For heaven's sake, stop it!
[580,(f,u)=>{FW([0,0,0],8);const m=talk('W',f);soldiers(f,{brow:.9,sad:1});WH(f,{open:1,brow:.8,angry:.6,mouth:m,nod:-.14*m,gy:.4,l:'hip',r:'down'});const t=(f-604)/30;boom(t,-3.6,.2,-7,2.0,40,9);smoke(f,3.5,0,-6,1.6,10);C(add(L3([-.6,1.2,2.25],[-.5,1.25,2.0],u),sh(f,605,.05)),[0,1.7,-.3],54,-.05)}],
// so he writes a note
[634,(f,u)=>{FW([0,0,0],6);soldiers(f,{brow:.6});WH(f,{open:.8,brow:.2,angry:.4,gy:-.7,nod:.16,l:[-.16,1.18,.48],r:[.12+.05*Math.sin(f*1.1),1.24,.55]});const p=rel('wh',[-.02,1.17,.58]);obj('note',p.x,p.y+.1,p.z+.05,[-.95,0,.04],.42);C(L3([.35,2.35,2.1],[.3,2.3,1.9],u),[0,1.5,.1],48,.03)}],
[650,(f,u)=>{FW([0,0,0],6);obj('note',0,1.6,.6,[0,0,.02*Math.sin(f*.2)],1.1);soldiers(f);C(L3([.12,1.5,3.0],[.08,1.48,2.8],u),[0,1.36,.6],50,.03)}],
// and grabs a pigeon
[668,(f,u)=>{FW([1,0,0],8);const t=io(seg(f,670,682));obj('bask',1.75,hg(1.75,.75),.75,[0,.2,0],1.15);if(f<760)stand('pg',1.75,.75,hg(1.75,.75)+.08,-.6,.6);WH(f,{brow:.4,sad:.1},-.35,-.6,.4);pp('om',.75,-.1,.1,{f,open:.9,brow:.6,sad:.1,l:L3([-.33,.62,.06],HOLD.l,t),r:L3([.33,.62,.06],HOLD.r,t),gy:-.4});const b=rel('om',[0,1.27,.52]);pg('pg2',lerp(1.7,b.x,t),lerp(.75,b.y+.14,t),lerp(.75,b.z,t),1.1,0,0,1,0,0,.6);C(L3([1.0,1.35,3.7],[.95,1.4,3.3],u),[.55,1.45,-.1],52,-.03)}],
// BOOM - it flies away without the note
[700,(f,u)=>{FW([0,0,-1],9);const t=(f-703)/30,j=Math.max(0,t);soldiers(f,{skip:['sB'],brow:1,sad:1,open:1,m:.8});boom(t,-1.6,.2,-5.6,2.7,64,3);debris(t,-1.6,.3,-5.2,4);if(t>0)lamp(2,'#ff7a20',110*Math.exp(-t*3),[-1.5,2.4,-4.4]);pp('om',.55,-.1,0,{f,open:1,brow:1,sad:.9,mouth:t>0?.9:0,l:t>.1?[-.45,1.5,.35]:HOLD.l,r:t>.1?[.45,1.5,.35]:HOLD.r,nod:-.1});const b=rel('om',[0,1.41,.52]);pg('pg2',b.x+j*.8,b.y+j*1.9,b.z+j*.8,.8,wing(f)*1.6,t>0?1:0,t>0?0:1,t>0?-.5:0,0,.6);fth(t,b.x,b.y,b.z,.4,10);C(add(L3([.3,1.35,3.6],[.3,1.4,3.4],u),sh(f,704,.13)),[.4,1.85,-.4],56,.05)}],
[726,(f,u)=>{FW([0,20,-6],10);pg('pg2',lerp(-.7,.7,u),lerp(17.5,18.7,u),-5,PI/2-.35,wing(f)*1.4,1,0,-.35,.1*Math.sin(f*.3),1.1);C(L3([-.4,17.1,-1.3],[-.1,17.3,-1.5],u),[lerp(-.4,.4,u),18.2,-5],54,-.06)}],
[752,(f,u)=>{FW([0,0,0],7);soldiers(f,{gy:.8,sad:.6});WH(f,{open:1,brow:1,sad:.7,gy:lerp(.9,0,seg(f,762,768)),nod:-.12,gx:.2,l:'hip',r:[.36,1.5,.5]});const p=rel('wh',[.37,1.74,.54]);obj('note',p.x,p.y,p.z,[0,.1,.05*Math.sin(f*.25)],.42);C(L3([.5,1.35,2.6],[.45,1.38,2.35],u),[.12,1.66,-.1],50,.03)}],
// Hey! You forgot the note!
[777,(f,u)=>{FW([0,0,0],8);const m=talk('W',f);soldiers(f,{gy:.8,brow:.9});WH(f,{open:1,brow:.8,angry:.5,mouth:m,nod:-.25,gy:.9,l:[-.42,1.75,.3],r:[.46,2.0+.08*Math.sin(f*.8),.3]});const p=rel('wh',[.47,2.22+.08*Math.sin(f*.8),.34]);obj('note',p.x,p.y,p.z,[0,.05,.12*Math.sin(f*.8)],.36);pp('om',1.25,-.3,-.35,{f,open:1,brow:.9,sad:1,frown:1,gy:.8,l:'down',r:'down'});C(L3([.6,.9,3.3],[.55,.95,3.05],u),[.35,1.78,-.2],56,-.04)}],
// one bird left... Cher Ami
[821,(f,u)=>{FW([2,0,0],6);const y=hg(1.75,.75);obj('bask',1.75,y,.75,[0,.2,0],1.3);stand('pg',1.75,.75,y+.08,.35+.35*Math.sin((f-821)*.12),.95);lamp(2,'#ffb060',5,[2.3,1.5,1.9]);C(L3([1.35,1.55,2.75],[1.42,1.35,2.45],io(u)),[1.75,y+.5,.75],46,.03)}],
[852,(f,u)=>{FW([1,0,0],7);soldiers(f,{skip:['sB'],brow:.5});pp('om',1.0,-.2,-.05,{f,open:1,brow:.7,sad:.2,l:[-.15,1.05,.5],r:[.15,1.05,.5],gy:-.4,nod:.06});inhand('pg','om',.95,.72,-.18);WH(f,{brow:.6,sad:.1,frown:0,gx:.7,turn:.35},-.3,-.6,.3);C(L3([1.0,1.45,2.6],[.95,1.48,2.35],u),[.75,1.62,-.1],50,-.03)}],
// BANG! She's hit! And she keeps flying
[880,(f,u)=>{FW([2,5,-22],8);const h=hg(2,-23);pp('g2',2,-23,1.0,{f,open:.7,angry:1,brow:-.4,frown:1,l:[-.05,1.62,.66],r:[.2,1.5,.36],gy:.6,nod:-.12});const p=rel('g2',[.06,1.66,.55]);obj('rf2',p.x,p.y,p.z,[-.28,1.0,0]);const q=rel('g2',[.06,2.0,1.75]);muz((f-884)/30,q.x,q.y,q.z,.5);if(f>883)lamp(2,'#ffa040',50*Math.exp(-(f-884)/5),[q.x,q.y,q.z]);C(add(L3([3.4,h+1.0,-19.6],[3.35,h+1.02,-19.8],u),sh(f,884,.07)),[2.2,h+1.8,-22.6],52,.06)}],
[897,(f,u)=>{FW([0,20,-8],10,'S');const hit=900,t=(f-hit)/30,X=lerp(-.8,.8,u);pg('pg',X,28-(t>0?.7*Math.sin(Math.min(t,.6)*5):0),-8,PI/2-.3,t<0?wing(f)*1.4:f*.6,t<0?1:.6,0,t>0?.5*Math.sin(t*6):-.1,t>0?1.5*Math.sin(t*4):0,1.15);fth(t,X,28,-7.8,.9);puffs(t,X,28,-8.2,.7,8,2,[0,.1,0],[1.0,.85,.75]);C(add([X-.6,28.3,-4.7],sh(f,hit,.08)),[X,27.8,-8],52,-.07)}],
[918,(f,u)=>{FW([0,20,-8],10,'S');const X=lerp(-1.4,.9,u);pg('pg',X*.5,lerp(27.4,28.6,io(u)),lerp(-9,-7.2,u),.55,wing(f)*1.3,1.05,0,-.25,.15*Math.sin(f*.2),1.2);C(L3([.9,27.0,-4.2],[.8,27.2,-4.3],u),[0,28.2,-8],54,.07)}],
[938,(f,u)=>{FW([0,20,-10],10,'S');const X=lerp(-3,3,u);pg('pg',X,29,-10,PI/2+.12,wing(f)*1.3,1,0,-.08,.1*Math.sin(f*.3),1.15);C([X-1.3,28.55,-6.4],[X+.2,28.95,-10],50,-.03)}],
[958,(f,u)=>{FW([-34,10,-12],34,'S');const X=lerp(-24,-38,u);pg('pg',X,33,-12,-PI/2-.25,wing(f)*1.3,1,0,-.02,.12*Math.sin(f*.12),1.7);C(L3([X+5.2,35.4,-6.6],[X+4.8,35.1,-6.9],u),[X-1.6,31.9,-13.4],60,.05)}],
// home + shelling stops
[1000,(f,u)=>{camp(f,-90,0);const t=io(seg(f,1000,1014));pg('pw',lerp(-88.8,-89.7,t),lerp(3.6,1.98+.29*.95,t),lerp(1.0,-1.5,t),PI-.4+1.2*t,f>1014?0:wing(f)*1.3,f>1014?0:1,f>1014?1:0,-.2*(1-t),0,.95);put('ar1',-88.35,hg(-88.35,-.6),-.6,-.75,{f,open:1,brow:1,sad:.5,mouth:f>1010?.7:0,l:'down',r:'hip',gx:-.5});C(L3([-88.7,1.6,4.6],[-88.8,1.65,4.2],u),[-89.75,2.2,-1.2],58,.03)}],
[1024,(f,u)=>{FW([0,0,0],8);soldiers(f,{gy:.3,brow:.7,sad:.1,happy:1,m:.4});WH(f,{open:1,brow:.8,sad:0,frown:0,gy:.5,mouth:f>1036?.45:0});smoke(f,3.5,0,-6.5,1.3,8);PAN([-1.0,1.5,2.6],[-1.4,1.62,-1.2],[.5,1.45,2.9],[.05,1.65,-.3],seg(f,1030,1046),54)}],
// tiny wooden leg
[1056,(f,u)=>{camp(f,-100,7);const x=-100.35;pp('sA',x,6.95,.2,{f,open:.8,brow:.4,l:[-.1,1.24,.52],r:[.18+.06*Math.sin(f*.8),1.32,.52],gy:-.6,nod:.15});const a=rel('sA',[-.06,1.32,.6]),b=rel('sA',[.18+.06*Math.sin(f*.8),1.38,.6]);obj('wleg',a.x,a.y,a.z,[0,0,1.2],1);obj('knife',b.x,b.y,b.z,[0,-1.0,.2],1);for(let i=0;i<7;i++){const q=((f*.06+i/7)%1);spr(a.x+.1+.2*q*h1(i,2),a.y-q*.3,a.z+.05,.05,[1.4,.95,.5],1-q,i)}pp('sB',-99.05,6.75,-.35,{f,open:.9,brow:.5,l:'hip',r:'down',gx:-.5,gy:-.4});stand('pw',-99.6,7.95,TBL,-.5,.8);C(L3([-99.6,1.6,10.6],[-99.65,1.55,10.2],u),[-99.85,1.6,7.2],50,-.03)}],
[1094,(f,u)=>{camp(f,-100,7);const s=.03*Math.abs(Math.sin(f*.3));stand('pwood',-99.85,8.0,TBL+s,.75+.3*Math.sin((f-1094)*.1),.85);pp('sA',-100.9,6.7,.4,{f,open:.9,brow:.8,l:'hip',r:'hip',gx:.4,gy:-.3,mouth:.35});C(L3([-99.2,1.3,10.0],[-99.3,1.28,9.7],u),[-99.82,1.42,7.8],50,.04)}],
// but here's the twist... a hundred years later, DNA
[1130,(f,u)=>{LAB();C(L3([-1.5,1.75,.5],[-1.75,1.72,.0],io(u)),[-2.6,1.55,-2.7],50,-.04)}],
[1164,(f,u)=>{LAB();const x=lerp(.7,-1.0,u);put('sci',x,0,-.05,-PI/2+.35,{f,walk:f/3.2,bob:.03*Math.abs(Math.sin(f/3.2)),open:.9,brow:.4,l:'down',r:'down'});C(L3([.9,1.5,3.7],[.3,1.5,3.5],u),[x-.35,1.65,-1.2],54,.03)}],
[1200,(f,u)=>{LAB();put('sci',1.35,0,-2.75,0,{f,open:.9,brow:.6,l:'hip',r:[.32,1.6,.52],gx:.3,gy:-.3,nod:.06});const p=rel('sci',[.34,1.66,.56]);obj('pip',p.x,p.y-.12,p.z,[0,0,.15],1.1);put('sci2',-1.35,0,-.95,.45,{f,open:.9,brow:.6,l:'down',r:'hip',gx:.5});C(L3([1.9,1.75,.5],[1.8,1.78,.3],u),[1.4,1.72,-2.6],50,-.04)}],
[1224,(f,u)=>{LAB();put('sci2',-1.2,0,-.6,.25,{f,open:1,brow:.8,sad:.1,l:'hip',r:'chin',gx:-.4});C(L3([-.7,1.45,2.4],[-.75,1.48,2.2],u),[-1.25,1.62,-.7],52,.04)}],
// and Cher Ami... was a BOY
[1242,(f,u)=>{LAB();C(L3([-1.95,1.62,-.75],[-2.05,1.6,-1.0],io(u)),[-2.6,1.5,-2.7],48,.04)}],
[1276,(f,u)=>{LAB();const sl=1282,t=(f-sl)/30;put('sci2',-1.35,0,.1,0,{f,open:1,brow:1,mouth:f>sl?.85:.3,l:[-.5,1.12,.46],r:[.5,1.12,.46],nod:-.05});const s=t<0?.5*io(seg(f,1276,sl)):1+.2*Math.exp(-t*9)*Math.cos(t*30);const p=rel('sci2',[0,1.02,.66]);obj('male',p.x,p.y,p.z,[-.05,0,.02],.62*s);C(add(L3([-1.1,1.4,2.7],[-1.15,1.4,2.55],u),sh(f,sl,.07)),[-1.35,1.2,0],56,-.03)}],
[1294,(f,u)=>{LAB();const j=.04*Math.abs(Math.sin(f*.5));put('sci',-.15,j,.35,-.35,{f,open:1,brow:1,mouth:.85,tilt:.06*Math.sin(f*.4),l:'hip',r:'hip',gx:-.5});put('sci2',-1.45,0,.1,.3,{f,open:1,brow:1,mouth:.75,l:'hip',r:'down',gx:.5});C([-.75,1.4,3.6],[-.8,1.6,0],54,.04)}],
// follow... loops to the hook
[1309,(f,u)=>{FW([0,20,-10],10,'S');const X=lerp(2.6,-2.6,u);pg('pwood',X,29,-10,-PI/2-.12,wing(f)*1.3,1,0,-.08,.08*Math.sin(f*.2),1.15);C([X+1.3,28.5,-6.4],[X-.2,28.95,-10],50,.03)}],
[1336,(f,u)=>{FW([0,20,-8],10,'S');pg('pwood',lerp(.6,-.4,u),28.4,lerp(-9.5,-7,u),-.5,wing(f),1,0,-.15,.1*Math.sin(f*.2),1.15);C(L3([-.8,27.3,-4.0],[-.7,27.4,-4.1],u),[0,28.3,-8],54,-.05)}],
[1361,(f,u)=>{FW([0,20,-6],10,'S');const z=lerp(-7.4,-5.25,u);pg('pg',.1*Math.sin(f*.1),28,z,-.65,wing(f-1407),1,0,-.12,.12*Math.sin((f-1407)*.3),1.15);C([1.0,27.55,-.2],[0,28.2,-5],54,.06)}],
];

const NF=1650,cut=SH.map(s=>s[0]).concat([NF]);window.CUTS=cut;
let cap;function drawCap(g,f){const c=window.CAP.find(c=>f>=c[0]&&f<c[1]);if(!c)return;const t=f-c[0],s=t<5?.72+.28*back((t+1)/5):1;g.save();g.translate(W/2,H*.775);g.scale(s,s);let z=W*.145;g.font=`${z}px Luckiest`;const w=g.measureText(c[2]).width;if(w>W*.84){z*=W*.84/w;g.font=`${z}px Luckiest`}g.textAlign='center';g.lineJoin='round';g.strokeStyle='#1d1014';g.lineWidth=z*.2;g.shadowColor='rgba(0,0,0,.45)';g.shadowOffsetY=z*.07;g.strokeText(c[2],0,z*.35);g.shadowColor='transparent';g.fillStyle='#ffd83a';g.fillText(c[2],0,z*.35);g.restore()}
const reset=()=>{window.ZK=1.6;window.BX=null;for(const s of Object.values(ST))s.visible=false;sky.visible=false;for(const c of Object.values(ch))c.visible=false;for(const k in P){const p=P[k];if(Array.isArray(p))p.forEach(m=>m.visible=false);else p.visible=false}for(const s of spool)s.visible=false;for(const d of deb)d.visible=false;for(const p of PL)p.intensity=0;si=0;flk.visible=rkM.visible=false;if(A.board)A.board.visible=true};
const one=(i,f)=>{const a=SH[i][0],b=cut[i+1];reset();SH[i][1](f,clamp((f-a)/(b-a),0,1.4));skyM.uniforms.t.value=f*.00035;if(A.flag)flagWave(f);grade.uniforms.fz.value=0;sky.position.copy(cam.position);comp.render()};
const draw=(f)=>{let i=SH.length-1;while(f<SH[i][0])i--;const g=window.C2.getContext('2d');g.globalAlpha=1;g.imageSmoothingQuality='high';one(i,f);g.drawImage(ren.domElement,0,0,W,H);return g};
const warp=f=>{const W=window.WARP;for(let i=1;i<W.length;i++){if(f<=W[i][0]){const a=W[i-1],b=W[i];return a[1]+(b[1]-a[1])*(b[0]>a[0]?(f-a[0])/(b[0]-a[0]):0)}}return 1649};window.frame=f=>{window.NF2=f;const g=draw(warp(f));drawCap(g,f);return window.C2.toDataURL("image/jpeg",.94)};
window.raw=f=>{draw(f);return window.C2.toDataURL('image/jpeg',.94)};
window.thumb=()=>{reset();FW([0,20,-6],10,'S');pg('pw',.1,27.75,-3.3,-.7,1.3,1,0,-.12,.18,1.3);flak(.3,-1.5,28.2,-7,1.5);flak(.4,1.7,26.9,-7,1.2);fth(.3,.2,27.8,-3.4,.7,12);C([.7,27.35,-.5],[0,28.0,-3.5],52,.05);sky.position.copy(cam.position);grade.uniforms.fz.value=0;comp.render();const g=window.C2.getContext('2d');g.drawImage(ren.domElement,0,0,W,H);const T=(t,y,z,c)=>{g.font=`${z}px Luckiest`;const w=g.measureText(t).width;if(w>W*.88){z*=W*.88/w;g.font=`${z}px Luckiest`}g.textAlign='center';g.lineJoin='round';g.strokeStyle='#1d1014';g.lineWidth=z*.2;g.shadowColor='rgba(0,0,0,.5)';g.shadowOffsetY=z*.06;g.strokeText(t,W/2,y);g.shadowColor='transparent';g.fillStyle=c;g.fillText(t,W/2,y)};T('THIS PIGEON',H*.145,W*.15,'#fff3d8');T('SAVED 194!',H*.235,W*.19,'#ffd83a');return window.C2.toDataURL('image/jpeg',.93)};
