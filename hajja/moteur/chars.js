import {THREE,M,G,mat,sph,cyl,tor,cap,lathe,latheS,rbox,merge,X,inst,tex,texW,Arm,cl,lerp,ss,rnd} from './lib.js';
const PI=Math.PI;
const flower=(g,x,y,r,c,d)=>{g.fillStyle=c;for(let i=0;i<5;i++){const a=i*PI*.4+x;g.beginPath();g.ellipse(x+Math.cos(a)*r*.6,y+Math.sin(a)*r*.6,r*.48,r*.36,a,0,7);g.fill()}g.fillStyle=d;g.beginPath();g.arc(x,y,r*.28,0,7);g.fill()};
const wrapDraw=(w,h,f)=>{for(const dx of[-w,0,w])for(const dy of[-h,0,h])f(dx,dy)};
export const SK='#e2a77c',SKD='#b9764f';
// ===================== LA HAJJA
export function Hajja(mkSlip){const R=.56,root=G(),bod=G(root),o={root,bod,mkSlip};
 const dj=texW(1536,512,(g,w,h)=>{g.fillStyle='#13a39a';g.fillRect(0,0,w,h);g.fillStyle='#0f8f8a';for(let i=0;i<48;i+=2)g.fillRect(i*w/48,0,w/48,h);
  g.fillStyle='#f6c445';g.fillRect(0,h-34,w,10);g.fillRect(0,h-104,w,8);for(let i=0;i<32;i++){const x=(i+.5)*w/32;g.fillStyle=i%2?'#ff6b57':'#fff3d6';g.beginPath();g.moveTo(x,h-94);g.lineTo(x+20,h-66);g.lineTo(x,h-38);g.lineTo(x-20,h-66);g.fill()}
  for(const c of[0,w]){g.fillStyle='#f6c445';g.fillRect(c-30,0,60,h-104);g.fillStyle='#13a39a';g.fillRect(c-20,0,40,h-104);g.fillStyle='#fff3d6';for(let y=20;y<h-110;y+=34){g.beginPath();g.arc(c,y,9,0,7);g.fill()}}});
 o.robe=M(lathe([[.60,.05],[.585,.12],[.52,.34],[.45,.6],[.40,.8],[.33,.98],[.18,1.12]],48),mat('#fff',{map:dj}),{to:bod});M(tor(.59,.028,8,48),'#f6c445',{to:bod,p:[0,.07,0],r:[PI/2,0,0]});
 // babouches
 if(!mkSlip){o.feet=[-1,1].map(s=>{const f=G(root,[s*.24,0,.47],[0,s*.18,0]);f.scale.setScalar(1.2);M(sph(.15,20,14),'#ffb627',{to:f,p:[0,.075,.06],s:[.85,.55,1.45]});M(new THREE.ConeGeometry(.055,.16,12),'#ffb627',{to:f,p:[0,.14,.30],r:[.7,0,0]});M(sph(.05,10,8),'#ff5d73',{to:f,p:[0,.155,.12]});return f});}else{o.feet=[-1,1].map(s=>{const f=G(root,[s*.24,.05,.42],[0,s*.18,0]);const sl=o.mkSlip?o.mkSlip():G();f.slip=sl;f.add(sl);f.sock=G(f);M(sph(.13,18,12),'#fff3e6',{to:f.sock,p:[0,.03,.04],s:[.9,.62,1.7]});for(const z of[.0,.1])M(tor(.105,.018,6,20),'#ff5d73',{to:f.sock,p:[0,.03,z],s:[1,.72,1],line:0});f.sock.visible=false;return f});}
 // tete
 const hd=o.head=G(root,[0,1.47,0]);
 const FC=768,ft=tex(FC,FC,g=>{g.fillStyle=SK;g.fillRect(0,0,FC,FC)});const hg=sph(R,44,32),p=hg.attributes.position,uv=hg.attributes.uv;for(let i=0;i<p.count;i++)uv.setXY(i,p.getX(i)/R*.5+.5,p.getY(i)/R*.5+.5);
 M(hg,mat('#fff',{map:ft}),{to:hd,s:[1.04,.97,1]});
 M(sph(.088,18,14),SK,{to:hd,p:[0,-.085,.565],s:[1.12,.92,1]});
 // foulard
 const sc=texW(1024,1024,(g,w,h)=>{g.fillStyle='#ff5d73';g.fillRect(0,0,w,h);for(let i=0;i<30;i++){const x=rnd(i)*w,y=(i%6+rnd(i+50)*.6)/6*h,r=44+rnd(i+90)*22;wrapDraw(w,h,(a,b)=>flower(g,x+a,y+b,r,i%3?'#fff3e2':'#ffd23f',i%3?'#ffb627':'#e23b5a'))}for(let i=0;i<60;i++){g.fillStyle='#d93a5b';g.beginPath();g.arc(rnd(i+200)*w,rnd(i+300)*h,9,0,7);g.fill()}});sc.wrapT=THREE.RepeatWrapping;
 {const nu=72,nv=26,pos=[],uvs=[],idx=[];const rims=[[.97,0],[1.06,-.03],[1.17,.02],[1.2,.09]];for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const a=i/nu*PI*2,up=Math.sin(a);let t0=lerp(1.05,1.0,cl(up*.5+.5))+.10*Math.abs(Math.cos(a))+(up<0?-.02*up:0);let rr,th;if(j<4){rr=rims[j][0];th=t0+rims[j][1]}else{const q=(j-4)/(nv-4);th=lerp(t0+.13,PI,q);rr=1.2-.05*ss(0,.3,q)+.02*Math.sin(a*9)*Math.sin(q*PI)*(up<0?1:.3)}
  const x=Math.sin(th)*Math.cos(a)*rr*R*1.02,y=Math.sin(th)*up*rr*R*(up>0?1.0:.97),z=Math.cos(th)*rr*R;pos.push(x,y,z);uvs.push(a/PI/2*4,th*1.1)}
  for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const a=j*(nu+1)+i,b=a+1,c=a+nu+1,d=c+1;idx.push(a,c,b,b,c,d)}
  let g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uvs,2));g.setIndex(idx);g.computeVertexNormals();
  // orientation
  const n=g.attributes.normal,P=g.attributes.position,k=(nu+1)*14+5;if(n.getX(k)*P.getX(k)+n.getY(k)*P.getY(k)+n.getZ(k)*P.getZ(k)<0){const ix=g.index.array;for(let i=0;i<ix.length;i+=3){const t=ix[i];ix[i]=ix[i+1];ix[i+1]=t}g.computeVertexNormals()}
  o.scarf=M(g,mat('#fff',{map:sc}),{to:hd})}
 const cape=lathe([[.52,-.70],[.585,-.68],[.60,-.60],[.52,-.46],[.44,-.30],[.40,-.1]],48);{const P=cape.attributes.position;for(let i=0;i<P.count;i++){const y=P.getY(i),a=Math.atan2(P.getX(i),P.getZ(i)),k=cl((-.25-y)/.45);P.setY(i,y-k*.13*Math.pow(Math.max(0,Math.cos(a)),3)+k*.02*Math.sin(a*8));P.setZ(i,P.getZ(i)*(1+k*.02*Math.sin(a*8)))}cape.computeVertexNormals();const u=cape.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*4,u.getY(i)*1.1)}
 o.cape=M(cape,mat('#fff',{map:sc}),{to:hd});M(sph(.05,14,10),'#ffd23f',{to:hd,p:[.16,-.50,.50]});
 // lunettes
 const gl=o.glasses=G(hd,[0,.025,.545]);o.lens=[];for(const s of[-1,1]){const q=G(gl,[s*.215,0,-.035],[0,s*.28,0]);M(tor(.178,.022,10,36),'#ffcf3f',{to:q});const l=new THREE.Mesh(new THREE.CircleGeometry(.17,32),new THREE.MeshBasicMaterial({color:'#fff',transparent:true,opacity:0,depthWrite:false}));l.position.z=.012;q.add(l);
   const st=new THREE.Mesh(new THREE.PlaneGeometry(.05,.24),new THREE.MeshBasicMaterial({color:'#fff',transparent:true,opacity:.28,depthWrite:false}));st.rotation.z=-.6;st.position.set(-.06,.03,.016);q.add(st);o.lens.push([l,st])}
 M(tor(.045,.018,8,16,PI),'#ffcf3f',{to:gl,p:[0,.01,.015]});
 const ao={len:.36,r:.105,flare:1.55,color:'#13a39a',skin:SK,hand:.115,cuff:'#f6c445'};
 o.R=new Arm(root,{...ao,side:1,sh:[-.36,.93,.05]});o.L=new Arm(root,{...ao,side:-1,sh:[.36,.93,.05]});
 // expression
 let last='';o.face=(e)=>{e={by:0,ba:0,eye:1,lx:0,ly:0,mo:0,sm:0,tear:0,pupil:1,...e};for(const k in e)if(typeof e[k]=='number')e[k]=Math.round(e[k]*40)/40;const k=JSON.stringify(e);if(k==last)return;last=k;const g=ft.g,C=FC/2;g.save();g.fillStyle=SK;g.fillRect(0,0,FC,FC);g.lineCap=g.lineJoin='round';
  g.fillStyle='rgba(240,95,95,.42)';for(const s of[-1,1]){g.beginPath();g.ellipse(C+s*205,C+110,66,46,0,0,7);g.fill()}
  g.strokeStyle=SKD;g.lineWidth=6;for(const s of[-1,1]){for(const q of[0,1,2]){g.beginPath();g.moveTo(C+s*(278),C-22+q*22);g.lineTo(C+s*(316-q*3),C-40+q*32);g.stroke()}g.beginPath();g.moveTo(C+s*82,C+96);g.quadraticCurveTo(C+s*132,C+130,C+s*140,C+190);g.stroke()}
  g.beginPath();g.moveTo(C-60,C-232);g.quadraticCurveTo(C,C-246,C+60,C-232);g.moveTo(C-44,C-206);g.quadraticCurveTo(C,C-218,C+44,C-206);g.stroke();
  for(const s of[-1,1]){const ex=C+s*146,ey=C-18,rx=88,ry=84;
   if(e.eye=='happy'){g.strokeStyle='#2a1420';g.lineWidth=17;g.beginPath();g.arc(ex,ey+32,62,PI*1.12,PI*1.88);g.stroke()}
   else{const op=(e.wink&&s==1)?0.04:cl(e.eye,0.04,1.15);g.save();g.beginPath();g.ellipse(ex,ey,rx,ry*Math.min(1,op+.0),0,0,7);if(op<.95){g.restore();g.save();g.beginPath();const top=ey+ry-2*ry*op;{const q=e.ba*s*26;g.moveTo(ex-rx-8,top-q);g.lineTo(ex+rx+8,top+q);g.lineTo(ex+rx+8,ey+ry+40);g.lineTo(ex-rx-8,ey+ry+40);g.closePath()}g.clip();g.beginPath();g.ellipse(ex,ey,rx,ry,0,0,7)}
     g.fillStyle='#fffdf5';g.fill();g.clip();const px=ex+e.lx*30-s*8,py=ey+e.ly*28+4,pr=50*e.pupil;g.fillStyle='#6b3a1c';g.beginPath();g.arc(px,py,pr,0,7);g.fill();g.fillStyle='#24100c';g.beginPath();g.arc(px,py,pr*.62,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(px-pr*.35,py-pr*.4,pr*.3,0,7);g.arc(px+pr*.35,py+pr*.35,pr*.14,0,7);g.fill();g.restore();
     g.strokeStyle='#2a1420';g.lineWidth=13;g.beginPath();const ty=ey+ry-2*ry*Math.min(1,op);if(op<.95){const hw=rx*Math.sqrt(Math.max(.05,1-Math.pow((ty-ey)/ry,2)));g.moveTo(ex-hw-8,ty-e.ba*s*26*hw/rx);g.lineTo(ex+hw+8,ty+e.ba*s*26*hw/rx);}else g.ellipse(ex,ey,rx,ry,0,PI*1.05,PI*1.95);g.stroke();
     if(op>.3){g.lineWidth=8;for(const q of[0,1]){g.beginPath();g.moveTo(ex+s*(rx-4),ey-20-q*22);g.lineTo(ex+s*(rx+20),ey-38-q*26);g.stroke()}}}
   g.save();g.translate(ex+s*(e.ba<0?e.ba*10:0),ey-142-e.by*22);g.rotate(s*e.ba*.42);g.fillStyle='#fbf6f0';g.strokeStyle='#4a3a48';g.lineWidth=8;g.beginPath();g.moveTo(-82,16);g.quadraticCurveTo(0,-46,82,6);g.quadraticCurveTo(84,34,62,34);g.quadraticCurveTo(0,4,-64,44);g.quadraticCurveTo(-90,42,-82,16);g.fill();g.stroke();g.restore();
   if(e.tear>0){g.fillStyle='#8fe0ff';g.strokeStyle='#3a8fc9';g.lineWidth=5;g.beginPath();g.ellipse(ex+s*20,ey+90+e.tear*50,15,24,0,0,7);g.fill();g.stroke()}}
  // bouche
  const mx=C,my=C+192,w=84+e.sm*18-e.mo*10,h=e.mo*84;g.strokeStyle='#5c1f22';g.lineWidth=11;if(e.mo<.09){g.beginPath();g.moveTo(mx-w,my-e.sm*16);g.quadraticCurveTo(mx,my+e.sm*30,mx+w,my-e.sm*16);g.stroke()}else{const Q=new Path2D();Q.moveTo(mx-w,my-e.sm*14);Q.quadraticCurveTo(mx,my-18-(e.sm<0?14:0),mx+w,my-e.sm*14);Q.quadraticCurveTo(mx+w*.8,my+h*1.35,mx,my+h*1.35);Q.quadraticCurveTo(mx-w*.8,my+h*1.35,mx-w,my-e.sm*14);g.save();g.fillStyle='#6d1626';g.fill(Q);g.clip(Q);g.fillStyle='#ff7d86';g.beginPath();g.ellipse(mx,my+h*1.25,w*.6,h*.55,0,0,7);g.fill();g.fillStyle='#fff8ea';g.fillRect(mx-w,my-34,w*2,34+Math.min(10,h*.2));g.fillStyle='#ffc93c';g.fillRect(mx+14,my-34,24,34+Math.min(10,h*.2));g.restore();g.stroke(Q)}
  g.restore();ft.needsUpdate=true};
 o.setLens=(k,c='#fff')=>o.lens.forEach(([l,s])=>{l.material.opacity=k;l.material.color.set(c);s.visible=k<.6});
 o.rest=(t=0)=>{o.R.set([-.62,.52,.18],null,{curl:.3});o.L.set([.62,.52,.18],null,{curl:.3});bod.scale.y=1+Math.sin(t*3)*.012;hd.position.y=1.47+Math.sin(t*3)*.012;hd.rotation.set(0,0,0);root.scale.set(1,1,1);root.rotation.set(0,0,0)};
 o.face({});o.rest();return o}
// ===================== oeil 3D
function eye(to,p,r,skin,iris){const g=G(to,p);M(sph(r,22,16),'#fffef2',{to:g});const b=G(g);M(sph(r*.62,18,12),iris,{to:b,p:[0,0,r*.55],s:[1,1,.75],line:0});M(sph(r*.4,16,12),'#17081f',{to:b,p:[0,0,r*.82],s:[1,1,.62],line:0});M(sph(r*.13,8,6),'#fff',{to:b,p:[-r*.2,r*.22,r*1.03],line:0,basic:true});
 const half=new THREE.SphereGeometry(r*1.09,22,10,0,PI*2,0,PI/2),up=G(g),lo=G(g);M(half,skin,{to:up});M(half,skin,{to:lo,r:[PI,0,0]});
 return{g,set(op,lx=0,ly=0,tilt=0){b.rotation.set(-ly*.6,lx*.6,0);up.rotation.set(lerp(1.35,-.75,op),0,tilt);lo.rotation.set(lerp(-.2,.55,op),0,0)}}}
// ===================== ROI BLORG
export function King(){const C='#a55af0',root=G(),o={root};const FC=1024,ft=tex(FC,FC,g=>0);
 const pts=[[.001,.02],[.8,.03],[1.12,.3],[1.2,.8],[1.08,1.4],[.9,1.95],[.74,2.4],[.5,2.72],[.001,2.86]];const bg=lathe(pts,56),p=bg.attributes.position,uv=bg.attributes.uv;for(let i=0;i<p.count;i++)uv.setXY(i,p.getZ(i)>-.1?p.getX(i)/3+.5:.02,p.getY(i)/3);
 o.body=G(root);M(bg,mat('#fff',{map:ft}),{to:o.body});
 for(let i=0;i<9;i++){const a=rnd(i)*4-2+PI,y=.5+rnd(i+9)*1.6;M(sph(.13,12,8),'#8038cc',{to:o.body,p:[Math.sin(a)*1.08*(1-y*.12),y,Math.cos(a)*1.08*(1-y*.12)],s:[1,1,.4],line:0})}
 // cape
 const cg=new THREE.LatheGeometry([[1.75,.02],[1.6,.5],[1.35,1.3],[1.05,1.9]].map(q=>new THREE.Vector2(...q)),30,PI*.42,PI*1.16);M(cg,'#e8305a',{to:o.body,side:2});
 for(let i=0;i<11;i++){const a=PI*.36+i/10*PI*1.28;M(sph(.2,14,10),i%2?'#fff':'#fff6e0',{to:o.body,p:[Math.sin(a)*1.02,1.93+Math.cos(a)*.04,Math.cos(a)*1.02]})}
 // yeux
 o.eyes=[eye(o.body,[0,2.32,.66],.33,C,'#ffb21e')];o.st=[];for(const s of[-1,1]){const st=G(o.body,[s*.42,2.5,.12],[0,0,-s*.42]);M(cyl(.09,.14,.62,14),C,{to:st,p:[0,.25,0]});o.st.push(st);o.eyes.push(eye(st,[0,.68,.02],.25,C,'#ffb21e'))}
 // couronne
 const cr=o.crown=G(o.body,[0,2.78,-.02],[-.12,0,.1]);M(cyl(.34,.3,.2,28),'#ffc928',{to:cr,p:[0,.1,0]});for(let i=0;i<7;i++){const a=i/7*PI*2;M(new THREE.ConeGeometry(.085,.26,8),'#ffc928',{to:cr,p:[Math.sin(a)*.29,.3,Math.cos(a)*.29]});M(sph(.05,10,8),i%2?'#ff4d6d':'#38e0c8',{to:cr,p:[Math.sin(a)*.3,.46,Math.cos(a)*.3]})}M(sph(.075,12,8),'#ff4d6d',{to:cr,p:[0,.1,.33]});
 for(const s of[-1,1]){M(sph(.3,16,12),'#fff',{to:root,p:[s*.55,.14,.75],s:[.9,.6,1.3]});for(let i=0;i<3;i++)M(tor(.24-.02*i,.035,8,20),['#ff4d6d','#38e0c8','#ffc928'][i],{to:root,p:[s*.55,.16,.62+i*.16],r:[0,0,0],s:[1.1,.72,1],line:0})}
 const ao={len:.72,r:.17,color:C,skin:C,hand:.24,fingers:3,cuff:'#ffc928'};o.R=new Arm(root,{...ao,side:1,sh:[-.92,1.72,.2]});o.L=new Arm(root,{...ao,side:-1,sh:[.92,1.72,.2]});
 let last='';o.face=e=>{e={eye:1,lx:0,ly:0,mo:0,sm:.5,by:0,ba:0,tear:0,sweat:0,...e};o.eyes.forEach((q,i)=>q.set(e.eye*(i?1:1),e.lx,e.ly,i==1?e.ba*.35:i==2?-e.ba*.35:0));o.st.forEach((s,i)=>s.rotation.z=(i?-1:1)*(.42+e.by*-.12));
  const q=['mo','sm','ba','tear','sweat','by'].map(k=>Math.round(e[k]*30)/30),k=q.join();if(k==last)return;last=k;const[mo,sm,ba,tear,sweat,by]=q,g=ft.g,cx=512;g.fillStyle=C;g.fillRect(0,0,FC,FC);g.fillStyle='#c98bff';g.beginPath();g.ellipse(cx,FC-250,270,230,0,0,7);g.fill();g.fillStyle='#b76ff5';for(let i=0;i<4;i++){g.beginPath();g.ellipse(cx,FC-120-i*85,190-i*18,9,0,0,7);g.fill()}
  g.lineCap=g.lineJoin='round';const y=FC-592;g.fillStyle='rgba(255,90,160,.4)';for(const s of[-1,1]){g.beginPath();g.ellipse(cx+s*205,y+8,44,30,0,0,7);g.fill()}
  // sourcil central
  g.strokeStyle='#3a1260';g.lineWidth=30;const by0=FC-925-by*20;g.beginPath();g.moveTo(cx-92,by0-ba*-26*-1);g.quadraticCurveTo(cx,by0+ba*44-(1-Math.abs(ba))*14,cx+92,by0-ba*26);g.stroke();
  const w=168+sm*20,h=mo*150;g.strokeStyle='#3a1260';g.lineWidth=15;g.beginPath();if(mo<.07){g.moveTo(cx-w,y-sm*46);g.quadraticCurveTo(cx,y+sm*56,cx+w,y-sm*46);g.stroke();if(sm>0){g.fillStyle='#fffbe8';for(const s of[-1,1]){g.beginPath();g.moveTo(cx+s*70,y-sm*2);g.lineTo(cx+s*92,y-40);g.lineTo(cx+s*110,y-sm*12);g.fill();g.lineWidth=7;g.stroke()}}}
  else{const Q=new Path2D();Q.moveTo(cx-w,y-sm*46);Q.quadraticCurveTo(cx,y+sm*20-(sm<0?40:0),cx+w,y-sm*46);Q.quadraticCurveTo(cx+w*.85,y+h*1.2,cx,y+h*1.25);Q.quadraticCurveTo(cx-w*.85,y+h*1.2,cx-w,y-sm*46);g.save();g.fillStyle='#3d0a3f';g.fill(Q);g.clip(Q);g.fillStyle='#ff6fa8';g.beginPath();g.ellipse(cx,y+h*1.25,w*.62,h*.55,0,0,7);g.fill();g.fillStyle='#fffbe8';for(let i=-2;i<3;i++){g.beginPath();const x=cx+i*62;g.moveTo(x-27,y-60);g.lineTo(x+27,y-60);g.lineTo(x+20,y-6+Math.abs(i)*-9);g.lineTo(x,y+26-Math.abs(i)*14);g.lineTo(x-20,y-6+Math.abs(i)*-9);g.fill()}g.restore();g.stroke(Q)}
  if(tear>0){g.fillStyle='#8fe6ff';g.strokeStyle='#3a8fd9';g.lineWidth=7;for(const s of[-1,1]){g.beginPath();g.moveTo(cx+s*78,FC-740);g.quadraticCurveTo(cx+s*170,FC-640,cx+s*150,FC-640+tear*260);g.lineTo(cx+s*112,FC-640+tear*260);g.quadraticCurveTo(cx+s*130,FC-650,cx+s*50,FC-720);g.fill();g.stroke()}}
  if(sweat>0){g.fillStyle='#aef0ff';g.strokeStyle='#3a8fd9';g.lineWidth=7;for(const[a,b]of[[-190,-800],[200,-770],[-225,-690]]){const Y=FC+b+sweat*40;g.beginPath();g.moveTo(cx+a,Y-40);g.quadraticCurveTo(cx+a+28,Y+4,cx+a,Y+16);g.quadraticCurveTo(cx+a-28,Y+4,cx+a,Y-40);g.fill();g.stroke()}}
  ft.needsUpdate=true};
 o.rest=(t=0)=>{o.R.set([-1.3,.95,.5],null,{curl:.3});o.L.set([1.3,.95,.5],null,{curl:.3});const b=Math.sin(t*2.6)*.012;o.body.scale.set(1-b,1+b,1-b);root.rotation.set(0,0,0);root.scale.setScalar(1);o.body.rotation.set(0,0,0)};o.face({});o.rest();return o}
// ===================== petits aliens (instances)
export function alienGeo(c,d,feet='sock',arms='down',eyeOpen=1){const P=[];const add=(g,col,...m)=>P.push([g,col,X(...m)]);
 add(lathe([[.001,.1],[.2,.12],[.3,.28],[.31,.5],[.27,.72],[.2,.9],[.001,.98]],20),c);add(sph(.17,14,10),d,[0,.36,.17],[0,0,0],[1,1.1,.85]);
 add(sph(.175,18,14),'#fffef2',[0,.7,.2]);add(sph(.105,14,10),'#ff7a1e',[0,.7,.3],[0,0,0],[1,1,.8]);add(sph(.066,12,8),'#1a0a20',[0,.7,.355],[0,0,0],[1,1,.6]);add(sph(.022,6,5),'#fff',[-.035,.74,.39]);
 add(new THREE.SphereGeometry(.19,16,8,0,PI*2,0,PI/2),c,[0,.7,.195],[lerp(.9,-.7,eyeOpen),0,0]);
 add(cap(.03,.1),'#2b0b2a',[0,.46,.3],[0,0,PI/2],[.8,1,.5]);
 for(const s of[-1,1]){add(cyl(.018,.022,.22,6),c,[s*.1,1.04,0],[0,0,-s*.35]);add(sph(.05,10,8),'#ffd23f',[s*.145,1.15,0]);
  if(feet=='boot'){add(cyl(.1,.105,.2,12),'#3b3560',[s*.14,.12,.03]);add(sph(.12,12,8),'#3b3560',[s*.14,.06,.1],[0,0,0],[.95,.6,1.35])}
  else{const q=s<0?['#ff4d6d','#fff']:['#4d7dff','#ffe14d'];for(let i=0;i<4;i++)add(cyl(.082,.082,.05,12),q[i%2],[s*.14,.2-i*.048,.02]);add(sph(.1,12,8),q[0],[s*.14,.055,.09],[0,0,0],[.9,.6,1.35]);add(sph(.055,10,6),q[1],[s*.14,.055,.2],[0,0,0],[1.3,.8,.7])}
  const A={down:[[s*.33,.42,.05],[0,0,s*.35]],up:[[s*.33,.78,.05],[0,0,-s*.5]],aim:[[s*.24,.5,.25],[1.35,0,-s*.25]],eat:[[s*.2,.46,.28],[-1.0,0,s*.6]]}[arms];add(cap(.045,.24),c,...A);
  if(arms=='up')add(sph(.065,10,8),c,[s*.41,.95,.05]);if(arms=='down')add(sph(.065,10,8),c,[s*.39,.26,.05]);}
 if(arms=='aim'){add(cyl(.05,.07,.4,10),'#c9cfe8',[0,.47,.5],[PI/2,0,0]);add(sph(.075,10,8),'#ff3d6e',[0,.47,.72]);add(tor(.085,.02,6,14),'#ffd23f',[0,.47,.6])}
 if(arms=='eat'){add(cyl(.2,.13,.08,18),'#fff',[0,.4,.42]);add(sph(.17,14,8),'#f5c451',[0,.43,.42],[0,0,0],[1,.6,1]);add(sph(.045,8,6),'#ff7a1e',[.05,.53,.45]);add(sph(.04,8,6),'#6cc04a',[-.06,.52,.44])}
 return merge(P)}
const cols=[['#8edb3c','#c9f27e'],['#3fd0b0','#a5f2dc'],['#ffa23f','#ffd596']];const gc=new Map();
export class Crowd{constructor(to,n){this.g=G(to);this.n=n;this.m={}}
 mesh(st){if(!this.m[st]){const[f,a,e]=st.split('|');this.m[st]=cols.map((c,i)=>{const k=st+i;if(!gc.has(k))gc.set(k,alienGeo(c[0],c[1],f,a,+e));return inst(gc.get(k),Math.ceil(this.n/3),mat('#fff',{vc:1}),true,this.g)})}return this.m[st]}
 show(st,fn){for(const k in this.m)this.m[k].forEach(q=>q.visible=k==st);const ms=this.mesh(st);const c=[0,0,0];for(let i=0;i<this.n;i++){const r=fn(i);if(!r)continue;const j=i%3;ms[j].set(c[j]++,...r)}ms.forEach((q,j)=>{q.visible=c[j]>0;q.up(c[j])})}}
// ===================== accessoires
export function Tup(o={}){const r=G();const C=o.c||'#2f8bff';const s=.42,h=.36;for(const[a,b,w,d]of[[0,s/2-.02,s,.04],[0,-s/2+.02,s,.04],[s/2-.02,0,.04,s],[-s/2+.02,0,.04,s]])0;
 const sh=(w,q)=>{const S=new THREE.Shape(),x=w-q;S.moveTo(-x,-w);S.lineTo(x,-w);S.absarc(x,-x,q,-PI/2,0);S.lineTo(w,x);S.absarc(x,x,q,0,PI/2);S.lineTo(-x,w);S.absarc(-x,x,q,PI/2,PI);S.lineTo(-w,-x);S.absarc(-x,-x,q,PI,PI*1.5);return S};
 const ring=(w,t,h,q)=>{const S=sh(w,q);S.holes.push(new THREE.Path(sh(w-t,q*.8).getPoints(6).reverse()));const g=new THREE.ExtrudeGeometry(S,{depth:h,bevelEnabled:false,curveSegments:6});g.rotateX(-PI/2);return g};
 M(ring(.3,.03,.34,.09),C,{to:r});M(ring(.335,.05,.05,.1),'#1b62d6',{to:r,p:[0,.31,0]});const b=new THREE.ExtrudeGeometry(sh(.3,.09),{depth:.03,bevelEnabled:false});b.rotateX(-PI/2);M(b,C,{to:r});
 const lb=tex(256,128,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);g.fillStyle='#e23b5a';g.font='800 46px Poppins';g.textAlign='center';g.fillText('HAJJA ♥',w/2,h/2+18)});for(const q of[0,PI]){const g=G(r,[0,.17,0],[0,q,0]);M(new THREE.PlaneGeometry(.4,.19),'#fff',{to:g,p:[0,0,.303],basic:true,map:lb})}
 const f=r.food=G(r,[0,.27,0]);if(o.food!==0){couscous(f,.25,.17)}return Object.assign(r,{food:f})}
export const grain=texW(512,512,(g,w,h)=>{g.fillStyle='#f3c14d';g.fillRect(0,0,w,h);for(let i=0;i<5200;i++){g.fillStyle=['#ffdf86','#e0a02f','#ffe9a8','#d8952a'][i%4];g.beginPath();g.arc(rnd(i)*w,rnd(i+7000)*h,2.6+rnd(i+99)*2.4,0,7);g.fill()}});grain.wrapT=THREE.RepeatWrapping;
export function couscous(to,r,h,veg=1){M(new THREE.SphereGeometry(r,28,12,0,PI*2,0,PI/2),mat('#fff',{map:grain}),{to,s:[1,h/r,1]});if(!veg)return;for(let i=0;i<9;i++){const a=i*2.4,q=r*(.2+.55*rnd(i+3)),y=h*Math.sqrt(Math.max(0,1-(q/r)**2));const c=['#ff7a1e','#6cc04a','#f6e3b0'][i%3];const g=i%3==2?sph(r*.12,10,8):cyl(r*.11,r*.11,r*.5,10);M(g,c,{to,p:[Math.sin(a)*q,y+r*.04,Math.cos(a)*q],r:[1.2,a,rnd(i)*2]})}}
export function Lid(c='#1b62d6'){const g=G();M(rbox(.68,.68,.06,.1),c,{to:g});M(rbox(.5,.5,.08,.08),'#2f8bff',{to:g});return g}
export function Bag(){const g=G();M(rbox(.62,.44,.26,.1),'#7a3b1e',{to:g});M(rbox(.64,.22,.285,.08),'#94502a',{to:g,p:[0,.12,0]});M(sph(.05,14,10),'#ffd23f',{to:g,p:[0,.03,.16]});for(const z of[-.08,.08])M(tor(.17,.025,8,24,PI),'#4e2412',{to:g,p:[0,.21,z]});return g}
export function Tray(){const g=G();const t=tex(512,512,(c,w)=>{c.fillStyle='#ffd867';c.fillRect(0,0,w,w);c.translate(256,256);c.strokeStyle='#c98a1c';c.lineWidth=7;for(const r of[225,190,120,60]){c.beginPath();c.arc(0,0,r,0,7);c.stroke()}for(let i=0;i<16;i++){c.save();c.rotate(i*PI/8);c.beginPath();c.moveTo(0,-122);c.quadraticCurveTo(26,-155,0,-188);c.quadraticCurveTo(-26,-155,0,-122);c.stroke();c.beginPath();c.moveTo(0,-62);c.lineTo(14,-90);c.lineTo(0,-118);c.lineTo(-14,-90);c.closePath();c.stroke();c.restore()}});
 const d=M(cyl(.72,.66,.07,44),'#ffcb3d',{to:g,r:[PI/2,0,0]});const f=new THREE.Mesh(new THREE.CircleGeometry(.68,44),mat('#fff',{map:t}));f.position.z=.04;g.add(f);M(tor(.72,.04,10,48),'#ffb01f',{to:g,p:[0,0,.03]});return g}
export function Teapot(){const g=G();M(lathe([[.001,0],[.13,.01],[.2,.12],[.17,.25],[.09,.32],[.1,.36]],26),'#dfe6f2',{to:g});M(new THREE.ConeGeometry(.11,.14,20),'#dfe6f2',{to:g,p:[0,.43,0]});M(sph(.035,10,8),'#ffcb3d',{to:g,p:[0,.52,0]});M(cyl(.022,.045,.26,10),'#dfe6f2',{to:g,p:[.24,.2,0],r:[0,0,-.9]});M(tor(.12,.022,8,18,PI),'#ffcb3d',{to:g,p:[-.18,.18,0],r:[0,0,PI/2]});return g}
export function Ladle(){const g=G();M(cyl(.03,.035,1.5,12),'#ffcb3d',{to:g,p:[0,.75,0]});M(new THREE.SphereGeometry(.26,26,14,0,PI*2,PI/2,PI/2),'#ffcb3d',{to:g,p:[0,1.62,.2],side:2});M(tor(.26,.025,8,30),'#ffb01f',{to:g,p:[0,1.62,.2],r:[PI/2,0,0]});M(tor(.06,.022,8,16),'#ffb01f',{to:g,p:[0,-.04,0]});g.c=G(g,[0,1.6,.2]);couscous(g.c,.25,.2,1);return g}
export function Cooker(){const g=G();M(cyl(.62,.58,.72,40),'#cfd6e6',{to:g,p:[0,.36,0]});M(tor(.63,.045,10,44),'#aab3c9',{to:g,p:[0,.74,0],r:[PI/2,0,0]});M(lathe([[.63,.75],[.58,.86],[.35,.96],[.001,.99]],40),'#dfe5f1',{to:g});for(const s of[-1,1]){M(rbox(.34,.12,.18,.05),'#26223c',{to:g,p:[s*.76,.6,0]})}M(cyl(.05,.05,.12,12),'#26223c',{to:g,p:[0,1.03,-.38]});g.v=M(sph(.07,12,8),'#ff4d6d',{to:g,p:[0,1.12,-.38]});for(const s of[-1,1])for(const z of[-1,1])M(new THREE.ConeGeometry(.13,.3,14,1,true),'#8b93ad',{to:g,p:[s*.3,-.1,z*.3],side:2});
 M(rbox(.5,.2,.02,.05),'#ff4d6d',{to:g,p:[0,.4,.6],r:[0,0,0]});g.fl=[];for(const s of[-1,1])for(const z of[-1,1]){const f=G(g,[s*.3,-.25,z*.3]);M(new THREE.ConeGeometry(.16,.9,12),'#ff8a1e',{to:f,p:[0,-.4,0],r:[PI,0,0],basic:1});M(new THREE.ConeGeometry(.09,.55,10),'#fff2a0',{to:f,p:[0,-.24,.02],r:[PI,0,0],basic:1});g.fl.push(f)}return g}
