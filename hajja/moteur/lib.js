import * as THREE from 'three';
import {mergeGeometries,mergeVertices} from 'three/addons/utils/BufferGeometryUtils.js';
export {THREE};
export const W=1080,H=1920;
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
export const back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},out=x=>1-Math.pow(1-cl(x),3);
export const rnd=s=>{const v=Math.sin(s*127.1+311.7)*43758.5453;return v-Math.floor(v)};
// ---- toon
const ramp=new THREE.DataTexture(new Uint8Array([150,150,150,255, 150,150,150,255, 205,205,205,255, 255,255,255,255, 255,255,255,255].filter((_,i)=>i%4==0)),5,1,THREE.RedFormat);
ramp.magFilter=ramp.minFilter=THREE.NearestFilter;ramp.needsUpdate=true;
export const rim={value:new THREE.Color('#8f7bff').multiplyScalar(.35)};
const mats=new Map();
export function mat(color,o={}){const key=o.map||o.unique?null:JSON.stringify([color,o.basic,o.alpha,o.side,o.add,o.fog,o.vc,o.em,o.ei]);if(key&&mats.has(key))return mats.get(key);
 const m=o.basic?new THREE.MeshBasicMaterial({color,map:o.map||null,transparent:!!o.alpha,opacity:o.alpha||1,side:o.side||0,depthWrite:!o.alpha,blending:o.add?THREE.AdditiveBlending:THREE.NormalBlending,fog:o.fog!==false}):
 new THREE.MeshToonMaterial({color,map:o.map||null,gradientMap:ramp,vertexColors:!!o.vc,side:o.side||0,emissive:o.em||0,emissiveIntensity:o.ei??1,transparent:!!o.alpha,opacity:o.alpha||1});
 if(!o.basic)m.onBeforeCompile=s=>{s.uniforms.rimC=rim;s.fragmentShader=s.fragmentShader.replace('void main() {','uniform vec3 rimC;\nvoid main() {').replace('#include <opaque_fragment>','float rf=1.-abs(dot(normalize(vViewPosition),normal));outgoingLight+=rimC*smoothstep(.62,.72,rf)*(.35+diffuseColor.rgb);\n#include <opaque_fragment>')};
 if(key)mats.set(key,m);return m}
export const ink=new THREE.ShaderMaterial({side:THREE.BackSide,uniforms:{c:{value:new THREE.Color('#1c0f2e')},k:{value:1}},vertexShader:`attribute vec3 sn;uniform float k;void main(){vec4 p=vec4(position,1.);vec3 n=sn;
#ifdef USE_INSTANCING
p=instanceMatrix*p;n=mat3(instanceMatrix)*n;
#endif
gl_Position=projectionMatrix*modelViewMatrix*p;vec3 q=normalize(mat3(modelViewMatrix)*n);vec2 d=normalize((projectionMatrix*vec4(q,0.)).xy+1e-5);float px=clamp(34.*k/gl_Position.w,1.6,7.5);gl_Position.xy+=d*vec2(1.,.5625)*px/540.*gl_Position.w*length(q.xy);}`,fragmentShader:`uniform vec3 c;void main(){gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
}`});
export function smoothN(g){if(g.attributes.sn)return g;const p=g.attributes.position,n=g.attributes.normal,m=new Map(),K=i=>[p.getX(i),p.getY(i),p.getZ(i)].map(v=>Math.round(v*2000)).join();
 for(let i=0;i<p.count;i++){const k=K(i),v=m.get(k)||[0,0,0];v[0]+=n.getX(i);v[1]+=n.getY(i);v[2]+=n.getZ(i);m.set(k,v)}
 const a=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){const v=m.get(K(i)),l=Math.hypot(...v)||1;a.set([v[0]/l,v[1]/l,v[2]/l],i*3)}g.setAttribute('sn',new THREE.BufferAttribute(a,3));return g}
export function M(geo,color,o={}){const m=new THREE.Mesh(geo,color.isMaterial?color:mat(color,o));m.castShadow=o.cast!==false&&!o.basic;m.receiveShadow=o.recv!==false&&!o.basic;
 if(o.line!==0&&!o.basic&&!o.alpha){const l=new THREE.Mesh(smoothN(geo),ink);l.isInk=true;m.add(l)}
 if(o.p)m.position.set(...o.p);if(o.r)m.rotation.set(...o.r);if(o.s)Array.isArray(o.s)?m.scale.set(...o.s):m.scale.setScalar(o.s);if(o.to)o.to.add(m);return m}
export const G=(to,p,r)=>{const g=new THREE.Group();if(p)g.position.set(...p);if(r)g.rotation.set(...r);to&&to.add(g);return g};
export const sph=(r=1,a=28,b=20)=>new THREE.SphereGeometry(r,a,b),cyl=(a,b,h,n=24,open=false)=>new THREE.CylinderGeometry(a,b,h,n,1,open),tor=(r,t,a=12,b=36,arc=Math.PI*2)=>new THREE.TorusGeometry(r,t,a,b,arc),cap=(r,l)=>new THREE.CapsuleGeometry(r,l,8,16);
export const lathe=(pts,n=40)=>{const c=new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(p[0],p[1],0)));return new THREE.LatheGeometry(c.getPoints(pts.length*4).map(v=>new THREE.Vector2(Math.max(0.0001,v.x),v.y)),n)};
export const latheS=(pts,n=32)=>new THREE.LatheGeometry(pts.map(p=>new THREE.Vector2(...p)),n);
export function rbox(w,h,d,r=.04,seg=3){const s=new THREE.Shape(),x=w/2-r,y=h/2-r;s.moveTo(-x,-y-r);s.lineTo(x,-y-r);s.absarc(x,-y,r,-Math.PI/2,0);s.lineTo(x+r,y);s.absarc(x,y,r,0,Math.PI/2);s.lineTo(-x,y+r);s.absarc(-x,y,r,Math.PI/2,Math.PI);s.lineTo(-x-r,-y);s.absarc(-x,-y,r,Math.PI,Math.PI*1.5);
 const g=new THREE.ExtrudeGeometry(s,{depth:Math.max(.001,d-2*r*.6),bevelEnabled:true,bevelSize:r*.6,bevelThickness:r*.6,bevelOffset:-r*.6,bevelSegments:2,curveSegments:seg});g.translate(0,0,-(d-2*r*.6)/2);return g}
export function merge(parts){return mergeGeometries(parts.map(([g,c,m])=>{let q=g.index?g.toNonIndexed():g.clone();for(const k of Object.keys(q.attributes))if(!['position','normal'].includes(k))q.deleteAttribute(k);if(m)q.applyMatrix4(m);const C=new THREE.Color(c),n=q.attributes.position.count,a=new Float32Array(n*3);for(let i=0;i<n;i++)a.set([C.r,C.g,C.b],i*3);q.setAttribute('color',new THREE.BufferAttribute(a,3));return q}))}
export const X=(p=[0,0,0],r=[0,0,0],s=1)=>new THREE.Matrix4().compose(new THREE.Vector3(...p),new THREE.Quaternion().setFromEuler(new THREE.Euler(...r)),Array.isArray(s)?new THREE.Vector3(...s):new THREE.Vector3(s,s,s));
export function inst(geo,n,material,line=true,to){const m=new THREE.InstancedMesh(geo,material,n);m.frustumCulled=false;m.castShadow=m.receiveShadow=true;if(line){const l=new THREE.InstancedMesh(smoothN(geo),ink,n);l.instanceMatrix=m.instanceMatrix;l.frustumCulled=false;m.add(l);m.lineM=l}
 m.set=(i,p,r,s)=>m.setMatrixAt(i,X(p,r,s));m.up=c=>{m.instanceMatrix.needsUpdate=true;if(c!==undefined){m.count=c;if(m.lineM)m.lineM.count=c}};to&&to.add(m);return m}
export function tex(w,h,f,rep){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');f(g,w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;if(rep){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(...rep)}t.g=g;return t}
export const texW=(...a)=>{const t=tex(...a);t.wrapS=THREE.RepeatWrapping;return t};
// ---- bras 2 segments
const V=(...a)=>new THREE.Vector3(...a),UP=V(0,1,0);
export class Arm{constructor(root,o){this.o=o;this.root=root;const L=o.len;this.L=L;
  this.a=M(cyl(o.r*1.0,o.r*.95,1,16),o.color,o.mo||{});this.b=M(cyl(o.r*(o.flare||1),o.r*.92,1,18),o.color,o.mo||{});this.el=M(sph(o.r*.97,16,12),o.color,o.mo||{});this.sh=M(sph(o.r*1.03,16,12),o.color,o.mo||{});
  this.h=G();const S=o.hand;const hd=this.h;M(sph(S,18,14),o.skin,{to:hd,p:[0,S*.55,0],s:[1,1.05,.62]});
  this.f=[];const nf=o.fingers||4;for(let i=0;i<nf;i++){const x=(i-(nf-1)/2)*S*(1.55/nf*1.0);const g=G(hd,[x,S*1.25,0]);M(cap(S*(.92/nf+.03),S*.55),o.skin,{to:g,p:[0,S*.25,0]});this.f.push(g)}
  this.th=G(hd,[-S*.85*o.side,S*.55,0],[0,0,.9*o.side]);M(cap(S*.27,S*.45),o.skin,{to:this.th,p:[0,S*.25,0]});
  if(o.cuff)M(tor(o.r*(o.flare||1)*1.0,o.r*.13,8,24),o.cuff,{to:hd,p:[0,-S*.12,0],r:[Math.PI/2,0,0]});
  root.add(this.a,this.b,this.el,this.sh,hd)}
 // cible, pole, roulis main, repli doigts
 set(T,pole,o={}){const s=V(...this.o.sh),t=V(...T),L=this.L,d=t.clone().sub(s);let l=d.length();const mx=L*1.98;if(l>mx){t.copy(s).add(d.multiplyScalar(mx/l));l=mx}
  const dir=t.clone().sub(s).normalize(),P=V(...(pole||[this.o.side*-1*1.2,-.8,-.4]));P.sub(dir.clone().multiplyScalar(P.dot(dir))).normalize();const h=Math.sqrt(Math.max(0,L*L-l*l/4)),e=s.clone().add(t).multiplyScalar(.5).add(P.multiplyScalar(h));
  const seg=(m,a,b)=>{m.position.copy(a).add(b).multiplyScalar(.5);m.scale.set(1,a.distanceTo(b),1);m.quaternion.setFromUnitVectors(UP,b.clone().sub(a).normalize())};seg(this.a,s,e);seg(this.b,e,t);this.sh.position.copy(s);this.el.position.copy(e);
  this.h.position.copy(t);const hd=o.dir?V(...o.dir).normalize():t.clone().sub(e).normalize();this.h.quaternion.setFromUnitVectors(UP,hd);this.h.rotateY(o.roll||0);
  const c=o.curl??.35;this.f.forEach((g,i)=>{const on=o.point&&i==(this.o.side>0?0:this.f.length-1);g.rotation.x=(on?0:c*2.1)*(o.flip?-1:1);g.scale.set(1,on?1.5:1,1)});this.th.rotation.x=c*.6;}
}
