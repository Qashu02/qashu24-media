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
LINES_CARD
 card('note',1.0,1.3,(g,w,h)=>{paper(g,w,h);g.fillStyle='#2b3a6a';g.font=`bold ${h*.054}px serif`;g.textAlign='left';['TO HEADQUARTERS:','','We are along the road','parallel 276.4.','','Our own artillery is','dropping a barrage','directly on us.','','For heaven\'s sake','stop it.','','   - WHITTLESEY'].forEach((t,i)=>g.fillText(t,w*.08,h*(.1+i*.062)));});
 card('male',1.7,1.0,(g,w,h)=>{g.fillStyle='#f7f2e2';g.fillRect(0,0,w,h);g.strokeStyle='#2f6fb0';g.lineWidth=h*.06;g.strokeRect(h*.06,h*.06,w-h*.12,h-h*.12);T(g,'DNA RESULT',w/2,h*.27,h*.16,'#2b2a30',w*.8);T(g,'MALE \u2642',w/2,h*.72,h*.42,'#2f6fb0',w*.86)});
 card('dna',2.6,1.9,(g,w,h)=>{g.fillStyle='#16324f';g.fillRect(0,0,w,h);for(let i=0;i<46;i++){const y=h*.1+i*h*.018,a=i*.36,x1=w*.5+Math.sin(a)*w*.16,x2=w*.5-Math.sin(a)*w*.16;g.strokeStyle=['#ff6a5a','#ffd25a','#6ad0ff','#8aff9a'][i%4];g.lineWidth=7;g.beginPath();g.moveTo(x1,y);g.lineTo(x2,y);g.stroke();g.fillStyle='#fff';g.beginPath();g.arc(x1,y,9,0,7);g.arc(x2,y,9,0,7);g.fill()}T(g,'DNA TEST',w*.5,h*.97,h*.1,'#fff',w*.8)});
 card('label',.7,.22,(g,w,h)=>{g.fillStyle='#2a2420';g.fillRect(0,0,w,h);T(g,'CHER AMI - 1918',w/2,h*.68,h*.48,'#f2d27a',w*.9)});
 card('smith',3.4,.55,(g,w,h)=>{g.fillStyle='#24324a';g.fillRect(0,0,w,h);T(g,'MUSEUM LAB - 2021',w/2,h*.72,h*.58,'#f4f1e6',w*.9)});
 card('cross',.7,.7,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);g.fillStyle='#d0312a';g.fillRect(w*.38,h*.12,w*.24,h*.76);g.fillRect(w*.12,h*.38,w*.76,h*.24)});
