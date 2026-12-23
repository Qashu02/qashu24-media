 M=initM();ST={home:home(),school:school(),garden:garden()};for(const s of Object.values(ST)){s.visible=false;sc.add(s)}
 const mk=(n,o,s=1)=>{const g=makeChar(o);g.visible=false;sc.add(g);ch[n]=g;g.scale.setScalar(s);return g};
 mk('kel',{coat:'#5a5e72',pants:'#43465a',collar:'#fff',tie:'#b8392e',btn:'#2a2a30',glasses:1,hair:'#3a2618',skin:'#f0b892',off:11,iris:'#4a6a8a',cuff:'#fff',shoe:'#2a1c16'});
 mk('lu',{lady:1,coat:'#3f7f8f',trim:'#f4ecd8',hair:'#7a4424',skin:'#f6c6a6',off:37,iris:'#4f7f4a',cuff:'#3f7f8f'});
 const don=mk('don',{coat:'#f2f0ea',pants:'#f2f0ea',collar:'#8ab4e0',btn:'#8ab4e0',hair:'#e6c27a',skin:'#f9cdb0',off:5,iris:'#3f7fb0',shoe:'#f4f4f4',cuff:'#f2f0ea'},.5);don.H.scale.setScalar(1.32);
 const gua=mk('gua',{coat:'#ea8fae',pants:'#3a2416',collar:'#fff',btn:'#fff',hair:'#2e1c12',skin:'#caa07a',skin2:'#b8875f',off:41,iris:'#3a2210',shoe:'#f6f6f6',cuff:'#ea8fae',lid:'#a07a58'},.5);gua.H.scale.setScalar(1.32);
 {const f=new B(),t=new B(),FU='#2e1c12',TN='#caa07a';f.sph(FU,[0,.52,-.09],[.29,.36,.29]);f.sph(FU,[0,.2,-.08],[.24,.2,.2]);for(const s of[-1,1]){t.sph(TN,[s*.31,.44,-.03],[.12,.15,.05],[0,s*.3,0]);t.sph('#a87a56',[s*.325,.44,-.01],[.075,.095,.03],[0,s*.3,0])}
  t.sph('#b88c64',[0,.6,.19],[.21,.065,.09]);t.sph('#d6ae86',[0,.22,.3],[.21,.17,.17]);t.sph('#3a2418',[-.04,.3,.462],[.02,.013,.01]);t.sph('#3a2418',[.04,.3,.462],[.02,.013,.01]);t.sph('#5a2c20',[0,.17,.462],[.075,.009,.012]);
  gua.H.add(f.mesh());gua.H.add(t.mesh({mat:skin}))}
 const prop=(n,g)=>{g.visible=false;sc.add(g);P[n]=g;return g};
 {const k=new K();k.box(.03,.012,.2,M.chrome,[0,0,.1]);k.sph(M.chrome,[0,0,.22],[.035,.012,.05]);prop('sp1',k.build());prop('sp2',k.build())}
 {const k=new K();k.lathe([[0,0],[.045,0],[.05,.11],[.046,.11],[0,.01]],M.whitep,[0,0,0],[0,0,0],1,24);prop('cup1',k.build());prop('cup2',k.build())}
 const OR=new THREE.MeshStandardMaterial({color:'#f08a1c',roughness:.55});{const k=new K();k.sph(OR,[0,0,0],.07,[0,0,0],20);k.cyl(.006,.006,.02,M.olive,[0,.07,0]);prop('or1',k.build())}
 {const k=new K();k.sph(M.white,[0,.05,.05],[.07,.05,.13]);k.box(.12,.03,.26,M.dark,[0,.015,.02]);k.cyl(.06,.06,.08,M.white,[0,.1,-.06]);prop('shoe',k.build())}
 {const k=new K();k.box(.32,.44,.02,M.wood,[0,0,0]);k.box(.28,.36,.005,M.paper,[0,-.02,.013]);k.box(.1,.04,.02,M.chrome,[0,.21,.015]);prop('clip',k.build())}
 const card=(n,w,h,fn)=>{const g=sign(w,h,fn,{tr:false,px:300});return prop(n,g)};
 const T=(g,t,x,y,s,c,mw)=>{g.fillStyle=c;g.font=`${s}px Luckiest`;g.textAlign='center';g.fillText(t,x,y,mw)};
 for(let i=0;i<3;i++){card('tk'+i,.36,.36,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='#5ee06a';g.lineWidth=w*.13;g.lineCap='round';g.beginPath();g.moveTo(w*.15,h*.55);g.lineTo(w*.42,h*.8);g.lineTo(w*.86,h*.2);g.stroke()});P['tk'+i].material.transparent=true;
  card('x'+i,.32,.32,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='#ff5a4a';g.lineWidth=w*.13;g.lineCap='round';g.beginPath();g.moveTo(w*.2,h*.2);g.lineTo(w*.8,h*.8);g.moveTo(w*.8,h*.2);g.lineTo(w*.2,h*.8);g.stroke()});P['x'+i].material.transparent=true}
 card('page',.9,.62,(g,w,h)=>{g.fillStyle='#f7eed6';g.fillRect(0,0,w,h);g.strokeStyle='rgba(80,110,170,.35)';g.lineWidth=2;for(let y=h*.12;y<h;y+=h*.09){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}T(g,'1931',w*.2,h*.2,h*.12,'#9a2a22',w*.3);T(g,'CAN AN APE',w/2,h*.48,h*.17,'#22305a',w*.9);T(g,'GROW UP HUMAN?',w/2,h*.72,h*.17,'#22305a',w*.92);g.strokeStyle='#b8392e';g.lineWidth=5;g.beginPath();g.ellipse(w/2,h*.6,w*.47,h*.3,0,0,7);g.stroke()});
 deb=[];
