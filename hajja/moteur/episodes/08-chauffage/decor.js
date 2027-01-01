// ============ NUIT D'HIVER CHEZ LA HAJJA : thermostat geant, radiateur, rideau de fer, neige
const bxx=(a,b,c)=>new THREE.BoxGeometry(a,b,c);
const thT=tex(512,512,()=>0);const th=(n,c='#7dff7a',pr=0)=>{const k=n+c+pr;if(th.k==k)return;th.k=k;const q=thT.g;q.fillStyle='#14102e';q.fillRect(0,0,512,512);q.textAlign='center';q.textBaseline='middle';q.fillStyle=c;q.font='800 270px Poppins';q.globalAlpha=1-.72*pr;q.fillText(n,232,262);q.font='800 120px Poppins';q.fillText('°',418,190);q.globalAlpha=1;q.font='800 46px Poppins';q.fillText('CHAUFFAGE',256,82);
 if(pr){q.save();q.globalAlpha=pr;q.translate(262,286);q.rotate(.35);q.scale(1.16,1.16);q.fillStyle='#fff4d8';q.beginPath();q.ellipse(0,-50,78,112,0,0,7);q.fill();q.beginPath();q.ellipse(0,110,56,62,0,0,7);q.fill();q.beginPath();q.moveTo(-34,-140);q.quadraticCurveTo(4,-240,46,-214);q.quadraticCurveTo(26,-190,40,-136);q.fill();q.strokeStyle='#14102e';q.lineWidth=9;for(let i=0;i<5;i++){q.beginPath();q.moveTo(-64,-118+i*34);q.lineTo(64,-118+i*34);q.stroke()}for(let i=0;i<3;i++){q.beginPath();q.moveTo(-44,84+i*28);q.lineTo(44,84+i*28);q.stroke()}q.restore()}
 thT.needsUpdate=true};
const TX=.56,TY=2.86,TZ=-2.06;
const En=(()=>{const sc=new THREE.Scene(),o={sc};B.lights(sc,{key:'#ffe0b0',sky:'#9fa8ff',gr:'#6a4aa0',hi:1.7,ki:2.3,dir:[-2.2,4.2,4.8],r:6});sc.background=B.grad('#0c1244','#1f2f7a','#5a62c0');
 const fl=tex(256,256,(g)=>{for(let i=0;i<4;i++){g.fillStyle=i%2?'#c47a46':'#b56b3c';g.fillRect(i*64,0,64,256);g.fillStyle='#8f4f2c';g.fillRect(i*64,0,4,256);g.fillRect(i*64,(i*90)%256,64,4)}});fl.wrapS=fl.wrapT=THREE.RepeatWrapping;fl.repeat.set(5,3);M(new THREE.PlaneGeometry(10,9),mat('#fff',{map:fl}),{to:sc,p:[0,0,2],r:[-PI/2,0,0],line:0});
 for(const[r,c,y]of[[1.9,'#1f6f8f',.015],[1.66,'#fff0d2',.018],[1.52,'#e8603c',.021],[.8,'#ffcb3d',.024]])M(cyl(r,r,.02,48),c,{to:sc,p:[0,y,.3],line:0});
 const wp=tex(256,256,(g,w)=>{g.fillStyle='#4fb3a6';g.fillRect(0,0,w,w);g.fillStyle='#46a598';g.fillRect(0,0,64,w);g.fillRect(128,0,64,w);g.fillStyle='#8fdccb';for(const[x,y]of[[32,40],[160,168],[96,104],[224,232]]){g.beginPath();g.moveTo(x,y-17);g.lineTo(x+12,y);g.lineTo(x,y+17);g.lineTo(x-12,y);g.fill()}});wp.wrapS=wp.wrapT=THREE.RepeatWrapping;wp.repeat.set(.8,.8);
 const WX=-1.15,S=new THREE.Shape();S.moveTo(-5,0);S.lineTo(5,0);S.lineTo(5,6);S.lineTo(-5,6);const P=new THREE.Path();P.moveTo(WX-.6,1.3);P.lineTo(WX+.6,1.3);P.lineTo(WX+.6,2.95);P.lineTo(WX-.6,2.95);S.holes.push(P);M(new THREE.ExtrudeGeometry(S,{depth:.3,bevelEnabled:false}),mat('#fff',{map:wp}),{to:sc,p:[0,0,-2.5]});
 for(const s of[-1,1])M(new THREE.PlaneGeometry(9,6),mat('#fff',{map:wp}),{to:sc,p:[s*3.1,3,2],r:[0,-s*PI/2,0],line:0});
 M(bxx(10,.24,.08),'#fff0d2',{to:sc,p:[0,.12,-2.16]});
 // fenetre, toits enneiges, neige
 for(const x of[-.66,0,.66])M(bxx(x?.12:.06,1.75,.12),'#fff3dc',{to:sc,p:[WX+x,2.12,-2.17]});for(const y of[1.26,2.12,2.98])M(bxx(1.44,y==2.12?.06:.12,y<2?.3:.12),'#fff3dc',{to:sc,p:[WX,y,-2.15]});
 for(let i=0;i<5;i++){const x=WX-2.4+i*1.15,h=1.3+rnd(i)*.9;M(bxx(1.0,h*2,.6),['#3a3f9a','#4a3f9f','#34508f'][i%3],{to:sc,p:[x,h*.5,-6],cast:false});M(rbox(1.15,.2,.8,.08),'#fff',{to:sc,p:[x,h*1.5+.05,-6],cast:false});for(let k=0;k<2;k++)M(bxx(.2,.26,.05),'#ffd368',{to:sc,p:[x-.2+k*.42,h*1.5-.5,-5.68],basic:true,line:0})}
 o.sn=inst(sph(1,7,5),90,mat('#fff',{basic:true,fog:false}),false,sc);
 for(let i=0;i<6;i++)M(sph(.1+.05*rnd(i),10,8),'#fff',{to:sc,p:[WX-.5+i*.2,1.3,-2.38],s:[1.3,.6,1]});
 // rideau de fer
 o.fer=G(sc,[WX,3.0,-2.04]);for(let i=0;i<11;i++)M(rbox(1.5,.15,.08,.03),i%2?'#8d97b5':'#a9b3cf',{to:o.fer,p:[0,-.08-i*.165,0]});M(rbox(1.6,.26,.3,.06),'#5d6685',{to:sc,p:[WX,3.14,-2.02]});
 // thermostat
 const TH=o.th=G(sc,[TX,TY,TZ]);M(cyl(.60,.64,.14,48),'#ffcb3d',{to:TH,r:[PI/2,0,0]});M(cyl(.53,.53,.18,48),'#fff3dc',{to:TH,r:[PI/2,0,0]});M(rbox(.80,.66,.06,.05),'#14102e',{to:TH,p:[0,0,.10]});M(new THREE.PlaneGeometry(.74,.60),mat('#fff',{map:thT,basic:true}),{to:TH,p:[0,0,.145],line:0});for(let i=0;i<24;i++)if(i%24!=18)M(bxx(.02,i%6?.05:.09,.02),'#e8305a',{to:TH,p:[sin(i*PI/12)*.565,cos(i*PI/12)*.565,.08],r:[0,0,-i*PI/12],line:0});
 o.al=M(sph(.13,18,12),mat('#ff3b4e',{unique:1,basic:true}),{to:sc,p:[TX,TY+.78,TZ],s:[1,1.1,1]});M(cyl(.17,.17,.07,20),'#5d6685',{to:sc,p:[TX,TY+.67,TZ]});
 // radiateur
 o.rad=G(sc,[TX,0,-1.98]);o.rm=mat('#fff3e4',{unique:1});for(let i=0;i<8;i++)M(rbox(.17,1.0,.26,.07),o.rm,{to:o.rad,p:[-.70+i*.20,.72,0]});M(cyl(.045,.045,1.9,12),'#c98a4a',{to:o.rad,p:[0,.16,0],r:[0,0,PI/2]});M(cyl(.09,.09,.12,14),'#e8305a',{to:o.rad,p:[-.95,.34,0],r:[0,0,PI/2]});
 // buffet, theiere, cadre
 {const b=G(sc,[-2.1,0,-1.6]);M(rbox(1.1,.95,.6,.05),'#a34e35',{to:b,p:[0,.5,0]});M(rbox(.8,.66,.05,.04),'#c4643f',{to:b,p:[0,.48,.31]});const tp=C.Teapot();tp.position.set(.2,.98,0);b.add(tp)}
 for(const[x,y,c]of[[1.62,2.5,'#ff8a3d'],[1.75,3.35,'#8a5cf0']]){const g=G(sc,[x,y,-2.15]);M(rbox(.5,.6,.06,.03),'#ffcb3d',{to:g});M(new THREE.PlaneGeometry(.38,.48),c,{to:g,p:[0,0,.045],line:0});M(sph(.1,12,9),'#e2a77c',{to:g,p:[0,.06,.05],s:[1,1.1,.25]});M(sph(.15,12,9),'#2b2140',{to:g,p:[0,-.15,.05],s:[1,.55,.2]})}
 // lampe d'interrogatoire et cone de lumiere
 o.lamp=G(sc,[0,6,-.2]);M(cyl(.016,.016,2.7,6),'#2b2140',{to:o.lamp,p:[0,-1.35,0]});M(new THREE.ConeGeometry(.46,.40,24,1,true),'#e8305a',{to:o.lamp,p:[0,-2.85,0],side:2});M(sph(.16,16,12),'#fff3a0',{to:o.lamp,p:[0,-3.02,0],basic:true});
 o.cone=M(new THREE.ConeGeometry(1.35,3.2,32,1,true),new THREE.MeshBasicMaterial({color:'#ffe89a',transparent:true,opacity:.20,side:2,depthWrite:false}),{to:o.lamp,p:[0,-4.5,0],line:0,cast:false,recv:false});
 o.tab=G(sc,[0,0,.75]);M(cyl(.85,.85,.08,36),'#a34e35',{to:o.tab,p:[0,.80,0]});M(cyl(.07,.1,.8,12),'#8d3f2b',{to:o.tab,p:[0,.4,0]});
 o.etat=(T,{n=20,c,hot=0,dark=0,shut=0,pr=0,al=0,w=0,lx=-.9,ly=0,tab=0,lp=1}={})=>{th(n,c||(n>=20?'#ff5d5d':n==19?'#ffd23f':'#7dff7a'),pr);o.fer.scale.y=Math.max(.001,shut);o.fer.visible=shut>0;o.al.visible=true;o.al.material.color.set(al&&sin(T*16)>0?'#ff2038':'#7a1c34');o.th.rotation.z=sin(T*34)*w*.12;o.rm.color.set('#fff3e4').lerp(new THREE.Color('#ff6a3c'),hot);o.rad.rotation.z=sin(T*40)*w*.03;
  sc.L.d.intensity=lerp(2.3,.75,dark);sc.L.h.intensity=lerp(1.7,.55,dark);o.cone.visible=dark>.2;o.lamp.visible=!!lp;o.lamp.position.set(lx,6.2+ly,-.2);o.lamp.rotation.z=sin(T*2.2)*(.02+w*.05);o.tab.visible=!!tab;
  for(let i=0;i<90;i++){const y=((rnd(i+3)*5-T*(.7+rnd(i)*.5))%5+5)%5;o.sn.set(i,[WX+(rnd(i)-.5)*4+sin(T+i)*.15,y,-3.2-rnd(i+8)*2],[0,0,0],.03+rnd(i+5)*.035)}o.sn.up()};
 return o})();
// ============ CHEZ FATMA : 25 degres, palmier, ventilateur
const Fa=(()=>{const sc=new THREE.Scene(),o={sc};B.lights(sc,{key:'#fff0c0',sky:'#ffd0a0',gr:'#e0803c',hi:2.0,ki:2.6,dir:[2.2,4.2,4.8],r:5});sc.background=B.grad('#ff8a3d','#ffb84a','#ffe08a');
 const t=tex(512,512,(g)=>{g.fillStyle='#ff9f43';g.fillRect(0,0,512,512);g.translate(256,256);for(let i=0;i<16;i++){g.fillStyle=i%2?'#ffc14f':'#ff9f43';g.beginPath();g.moveTo(0,0);g.arc(0,0,480,i*PI/8,(i+1)*PI/8);g.fill()}g.fillStyle='#fff0a0';g.beginPath();g.arc(0,0,120,0,7);g.fill()});M(new THREE.PlaneGeometry(9,9),mat('#fff',{map:t}),{to:sc,p:[0,2.4,-2.6],line:0});o.bg=sc.children[sc.children.length-1];M(new THREE.PlaneGeometry(12,8),'#f3c37a',{to:sc,r:[-PI/2,0,0],line:0});
 o.pl=[-1,1].map(s=>{const g=G(sc,[s*1.05,0,-1.1]);for(let i=0;i<7;i++)M(cyl(.10,.13,.32,12),i%2?'#a5683a':'#b87a46',{to:g,p:[s*-.03*i,.16+i*.3,0]});for(let i=0;i<8;i++){const a=i*PI/4;M(sph(.5,12,8),i%2?'#3fae5a':'#58c46a',{to:g,p:[-s*.2+cos(a)*.48,2.35-.10*(i%2),sin(a)*.4],s:[1,.14,.34],r:[0,-a,-.35]})}return g});
 o.etat=T=>{o.bg.rotation.z=T*.25;o.pl.forEach((p,i)=>p.rotation.z=sin(T*2+i)*.03)};return o})();
// ---- accessoires
const valise=c=>{const g=G();M(rbox(.62,.50,.24,.07),c,{to:g,p:[0,.27,0]});for(const x of[-.18,.18])M(rbox(.06,.52,.26,.02),'#ffcb3d',{to:g,p:[x,.27,0]});M(tor(.10,.022,8,18,PI),'#26143f',{to:g,p:[0,.52,0]});return g};
const va1=valise('#e8203c'),va2=valise('#2f8bff'),va3=valise('#8a4fd0');
const event=G();for(let i=0;i<7;i++){const a=(i-3)*.24;M(rbox(.10,.44,.015,.006),i%2?'#ff5d73':'#fff0d2',{to:event,p:[sin(a)*.27,cos(a)*.27,i*.006],r:[0,0,-a]})}
const loupe=G();M(tor(.24,.035,10,34),'#ffcb3d',{to:loupe});M(cyl(.035,.045,.36,12),'#7a3b1e',{to:loupe,p:[0,-.44,0]});{const q=new THREE.Mesh(new THREE.CircleGeometry(.23,30),new THREE.MeshBasicMaterial({color:'#bfe8ff',transparent:true,opacity:.22,depthWrite:false}));loupe.add(q)}
// la facture qui se deroule
const facT=tex(256,1024,(g,w,h)=>{g.fillStyle='#fffdf2';g.fillRect(0,0,w,h);g.textAlign='center';g.fillStyle='#e8203c';g.font='800 46px Poppins';g.fillText('FACTURE',128,64);g.fillStyle='#26143f';for(let i=0;i<22;i++){g.fillRect(22,104+i*40,112+rnd(i)*26,12);g.fillStyle=i%4==3?'#e8203c':'#26143f';g.font='800 30px Poppins';g.fillText('€€€',208,118+i*40);g.fillStyle='#26143f'}});facT.wrapT=THREE.RepeatWrapping;
const facV=M(new THREE.PlaneGeometry(.52,1),mat('#fff',{map:facT,side:2}),{line:0}),facS=M(new THREE.PlaneGeometry(.52,1),mat('#fff',{map:facT,side:2,unique:1}),{line:0}),facR=M(cyl(.12,.12,.54,20),'#fff6dc');const fac=G();fac.add(facV,facS,facR);
// bonnet a pompon, echarpes (les trois pulls)
const bon=G();M(new THREE.SphereGeometry(.55,30,14,0,PI*2,0,PI/2),'#e8305a',{to:bon,s:[1.02,1.05,1.04]});M(tor(.55,.085,10,36),'#fff3dc',{to:bon,p:[0,.02,0],r:[PI/2,0,0]});M(tor(.47,.05,8,32),'#ffd23f',{to:bon,p:[0,.28,0],r:[PI/2,0,0]});for(let i=0;i<14;i++)M(sph(.085,9,7),'#fff',{to:bon,p:[sin(i*2.4)*.11*Math.sqrt(1-((i/7-1)**2)*.9),.68+(i/13-.5)*.22,cos(i*2.4)*.11*Math.sqrt(1-((i/7-1)**2)*.9)]});
const pul=[0,1,2].map(i=>M(tor(.33+.035*i,.085,10,34),['#ffd23f','#6cc04a','#e8305a'][i],{r:[PI/2,0,0]}));
function resetProps(){for(const w of[va1,va2,va3,event,loupe,fac]){w.rotation.set(0,0,0);w.scale.setScalar(1)}hd.cap.visible=true;bon.visible=false;pul.forEach(p=>p.visible=false);hd.cap.position.set(0,.325,-.01);hd.cap.rotation.set(-.17,0,0);fo.root.rotation.order=hd.root.rotation.order='XYZ';ha.feet.forEach((f,i)=>{f.scale.setScalar(1);f.position.y=.05;f.rotation.x=0});co.root.visible=true;En.sc.L.h.intensity=1.7}
