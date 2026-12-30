// Moteur 3D « imagine » : avatars Rocketbox (MIT) dans Three.js. Unites : metres.
import * as THREE from 'three';
import {FBXLoader} from 'three/addons/loaders/FBXLoader.js';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';
export {THREE};
const fl=new FBXLoader(),tl=new THREE.TextureLoader();
const tex=async(u,srgb)=>{const t=await tl.loadAsync(u);if(srgb)t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;return t};
const clips={};
export async function animation(n){return clips[n]??=(async()=>{const o=await fl.loadAsync('/rb/an/'+n+'.fbx');return o.animations.reduce((a,b)=>b.duration*b.tracks.length>a.duration*a.tracks.length?b:a)})()}
export class Perso{
  static async creer(nom,anims,o={}){
    const p=new Perso();p.nom=nom;const g=await fl.loadAsync(`/rb/av/${nom}/m.fbx`);p.g=new THREE.Group();p.g.add(g);p.fbx=g;g.scale.setScalar(.01);p.maillages=[];p.os={};
    const cache={};const T=(k,s)=>cache[k]??=tex(`/rb/av/${nom}/${k}.png`,s).catch(()=>null);
    const mats=[];
    g.traverse(m=>{if(m.isBone)p.os[m.name]??=m;if(m.isMesh){m.castShadow=m.receiveShadow=true;m.frustumCulled=false;p.maillages.push(m);mats.push(m)}});
    for(const m of mats){const f=async mt=>{const n=mt.name.toLowerCase();const k=n.includes('opacity')?'opacity':n.includes('head')?'head':n.includes('helmet')?'helmet':n.includes('stetos')?'stetoskop':'body';
        const r=new THREE.MeshStandardMaterial({name:mt.name,map:await T(k+'_color',true),roughness:k=='head'?.62:.85,metalness:0});if(k!='opacity')r.normalMap=await T(k+'_normal');
        if(k=='opacity'){r.transparent=true;r.alphaTest=.35;r.side=THREE.DoubleSide;r.depthWrite=true}
        return r};
      m.material=Array.isArray(m.material)?await Promise.all(m.material.map(f)):await f(m.material)}
    p.mix=new THREE.AnimationMixer(g);p.act={};
    for(const a of anims){const c=(await animation(a)).clone();if(o.surPlace!==false)c.tracks=c.tracks.filter(t=>!(o.sansPosition&&/position/.test(t.name)));p.act[a]=p.mix.clipAction(c);p.act[a].play();p.act[a].weight=0}
    p.mo={};for(const m of p.maillages)if(m.morphTargetDictionary)for(const k in m.morphTargetDictionary)(p.mo[k.replace(/^.*\./,'')]??=[]).push([m,m.morphTargetDictionary[k]]);
    return p}
  // pose exacte au temps t : jouer({anim:poids},t)
  jouer(w,t){if(this._tete){for(const [o,q] of this._tete)o.quaternion.copy(q);this._tete=null}/* sinon tete() s'accumule quand la pose ne change pas */for(const k in this.act){const a=this.act[k];a.setEffectiveWeight(w[k]??0);a.time=((t%a.getClip().duration)+a.getClip().duration)%a.getClip().duration}this.mix.update(0)}
  visage(v){for(const k in this.mo)for(const [m,i] of this.mo[k])m.morphTargetInfluences[i]=0;for(const k in v)for(const [m,i] of this.mo[k]||[])m.morphTargetInfluences[i]=v[k]}
  tourner(os,x,y,z){const b=this.os[os];if(b){b.rotateX(x);b.rotateY(y);b.rotateZ(z)}}
  place(x,y,z,r=0){this.g.position.set(x,y,z);this.g.rotation.y=r;return this}
}
// --- mimiques : v entre 0 et 1. Cles : bouche sourire triste sourcils(haut) colere inquiet yeux(ecarquilles) clin plisse rond regardX regardY
const MIM={bouche:{AK_25_JawOpen:.75},sourire:{AK_44_MouthSmileLeft:.8,AK_45_MouthSmileRight:.8,AK_07_CheekSquintLeft:.4,AK_08_CheekSquintRight:.4},triste:{AK_30_MouthFrownLeft:.9,AK_31_MouthFrownRight:.9,AK_42_MouthShrugLower:.4},sourcils:{AK_03_BrowInnerUp:.8,AK_04_BrowOuterUpLeft:.9,AK_05_BrowOuterUpRight:.9},inquiet:{AK_03_BrowInnerUp:1},colere:{AK_01_BrowDownLeft:.8,AK_02_BrowDownRight:.8},yeux:{AK_21_EyeWideLeft:.9,AK_22_EyeWideRight:.9},clin:{AK_09_EyeBlinkLeft:1,AK_10_EyeBlinkRight:1},plisse:{AK_19_EyeSquintLeft:.8,AK_20_EyeSquintRight:.8},rond:{AK_32_MouthFunnel:.8},etire:{AK_46_MouthStretchLeft:.8,AK_47_MouthStretchRight:.8,AK_34_MouthLowerDownLeft:.5,AK_35_MouthLowerDownRight:.5}};
Perso.prototype.mimique=function(v,t=0){const o={};const add=(k,x)=>o[k]=Math.min(1,(o[k]||0)+x);
  const q=((t+this.nom.length*.37)%2.9);const cl=q<.14?Math.sin(q/.14*Math.PI):0;v={...v,clin:Math.max(v.clin||0,cl)};
  for(const k in v){if(MIM[k])for(const m in MIM[k])add(m,MIM[k][m]*v[k])}
  const x=v.regardX||0,y=v.regardY||0;if(x>0){add('AK_15_EyeLookOutLeft',x);add('AK_14_EyeLookInRight',x)}if(x<0){add('AK_13_EyeLookInLeft',-x);add('AK_16_EyeLookOutRight',-x)}
  if(y>0){add('AK_17_EyeLookUpLeft',y);add('AK_18_EyeLookUpRight',y)}if(y<0){add('AK_11_EyeLookDownLeft',-y);add('AK_12_EyeLookDownRight',-y)}
  this.visage(o)};
// tete : hoche (+ = vers le bas), tourne (+ = vers sa gauche), penche. Appeler APRES jouer().
Perso.prototype.tete=function(hoche=0,tourne=0,penche=0){this._tete??=['Bip01_Neck','Bip01_Head'].map(b=>[this.os[b],this.os[b].quaternion.clone()]);for(const [b,k] of [['Bip01_Neck',.35],['Bip01_Head',.65]]){const o=this.os[b];o.rotateX(tourne*k);o.rotateZ(hoche*k);o.rotateY(penche*k)}};
Perso.prototype.posTete=function(){this.g.updateMatrixWorld(true);return this.os.Bip01_Head.getWorldPosition(new THREE.Vector3())};
// accroche un objet a la tete (repere : y haut, z devant)
Perso.prototype.surTete=function(obj,dy=0,dz=0){this.g.updateMatrixWorld(true);const h=this.os.Bip01_Head,q=h.getWorldQuaternion(new THREE.Quaternion()),b=new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(new THREE.Vector3(0,0,1),new THREE.Vector3(1,0,0),new THREE.Vector3(0,1,0)));
  obj.quaternion.copy(q.multiply(b));const p=h.getWorldPosition(new THREE.Vector3());obj.position.copy(new THREE.Vector3(0,dy,dz).applyQuaternion(obj.quaternion).add(p))};
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k,adouci=x=>{x=cl(x);return x*x*(3-2*x)},elast=x=>x<=0?0:x>=1?1:1+Math.pow(2,-10*x)*Math.sin((x*10-.75)*2.0944);
export const hasard=(i,s=0)=>{const x=Math.sin(i*127.1+s*311.7)*43758.5453;return x-Math.floor(x)};
// --- studio : rendu WebGL + calque 2D (sous-titres, bulles). window.image(t) renvoie un JPEG en base64.
export async function studio(dessin,{w=1080,h=1920}={}){
  const f=new FontFace('M9','url(/m/node_modules/@fontsource/montserrat/files/montserrat-latin-900-normal.woff2)');document.fonts.add(await f.load());
  const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(w,h);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFSoftShadowMap;r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=1.02;
  const c=document.createElement('canvas');c.width=w;c.height=h;document.body.append(c);const g=c.getContext('2d');
  const scene=new THREE.Scene(),cam=new THREE.PerspectiveCamera(38,w/h,.05,2000);
  const hemi=new THREE.HemisphereLight(0xdcecff,0xb79f80,1.75);scene.add(hemi);const sol=new THREE.DirectionalLight(0xfff0d6,3.6);sol.castShadow=true;sol.shadow.mapSize.set(2048,2048);sol.shadow.bias=-.0004;sol.shadow.normalBias=.02;scene.add(sol,sol.target);
  const S={r,g,scene,cam,sol,hemi,w,h,soleil(x,y,z,taille=6,dir=[3.5,6,5]){sol.target.position.set(x,y,z);sol.position.set(x+dir[0]*taille/4,y+dir[1]*taille/4,z+dir[2]*taille/4);const k=sol.shadow.camera;k.left=k.bottom=-taille;k.right=k.top=taille;k.near=.1;k.far=taille*8;k.updateProjectionMatrix()},
    camera(p,v,fov=38,roulis=0){cam.fov=fov;cam.updateProjectionMatrix();cam.position.set(...p);cam.up.set(Math.sin(roulis),Math.cos(roulis),0);cam.lookAt(...v)},
    ecran(v){cam.updateMatrixWorld();const q=v.clone().project(cam);return[(q.x+1)/2*w,(1-q.y)/2*h]}};
  await dessin(S);
  window.image=(t,q=.93)=>{S.apres=null;S.image(t);r.render(S.rendu||scene,cam);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.drawImage(r.domElement,0,0);S.calque?.(t);return c.toDataURL('image/jpeg',q).slice(23)};
  return S}
// sous-titres mot a mot : groupes de 1 a 3 mots, mot actif en jaune, mots forts (p:1) en rouge et plus gros
export function sousTitres(g,mots,t,{y=1330,w=1080,taille=92}={}){
  if(!mots._g){const G=[];let a=[];for(const m of mots){const n=a.reduce((s,x)=>s+x.t.length+1,0);if(a.length&&(a.length>=3||n+m.t.length>15||m.l!==a[0].l||/[.,!?:…]$/.test(a.at(-1).t))){G.push(a);a=[]}a.push(m)}if(a.length)G.push(a);G.forEach((q,i)=>{q.s=q[0].s;const n=G[i+1]?.[0].s??1e9;q.e=Math.min(G[i+1]&&G[i+1][0].l!==q[0].l?n-.13:n,q.at(-1).e+.35)});mots._g=G}
  const q=mots._g.find(q=>t>=q.s-.03&&t<q.e);if(!q)return;const k=Math.min(1,(t-q.s+.05)/.11),z=.8+.2*k+.08*Math.sin(k*Math.PI);
  let T=taille*(q.some(m=>m.p)?1.14:1);g.save();g.font=`900 ${T}px M9`;const tx=q.map(m=>m.t.toUpperCase()),es=T*.27;let L=tx.map(x=>g.measureText(x).width),tot=L.reduce((a,b)=>a+b,0)+es*(q.length-1);if(tot>w-110){T*=(w-110)/tot;g.font=`900 ${T}px M9`;L=tx.map(x=>g.measureText(x).width);tot=L.reduce((a,b)=>a+b,0)+T*.27*(q.length-1)}
  g.translate(w/2,y);g.scale(z,z);g.textBaseline='middle';g.lineJoin='round';let x=-tot/2;q.forEach((m,i)=>{const on=t>=m.s-.03&&(i==q.length-1||t<q[i+1].s-.03);g.lineWidth=T*.27;g.strokeStyle='#0b0b0f';g.strokeText(tx[i],x,6);g.fillStyle=m.p?'#ff3b30':on?'#ffe128':'#fff';g.fillText(tx[i],x,0);x+=L[i]+T*.27});g.restore()}
// bulle de BD : pointe vers (px,py)
export function bulle(g,txt,x,y,px,py,k=1,o={}){if(k<=0)return;const T=o.taille||74;g.save();g.translate(x,y);g.scale(k,k);g.rotate(o.rot||-.03);g.font=`900 ${T}px M9`;const li=txt.split('\n'),W=Math.max(...li.map(l=>g.measureText(l).width))+90,H=li.length*T*1.08+60;g.lineWidth=10;g.strokeStyle='#111';g.fillStyle=o.fond||'#fff';const dx=px-x,dy=py-y,s=Math.sign(dy)||1,b=Math.max(-W*.3,Math.min(W*.3,dx*.4));
  const pt=()=>{g.beginPath();g.moveTo(b-34,s*(H/2-12));g.lineTo(dx,dy);g.lineTo(b+34,s*(H/2-12))};pt();g.stroke();g.beginPath();g.roundRect(-W/2,-H/2,W,H,Math.min(60,H/2));g.stroke();g.fill();pt();g.fill();g.fillStyle=o.encre||'#111';g.textAlign='center';g.textBaseline='middle';li.forEach((l,i)=>g.fillText(l,0,(i-(li.length-1)/2)*T*1.08+4));g.restore()}
