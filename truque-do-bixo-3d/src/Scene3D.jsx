import React,{useEffect,useLayoutEffect,useRef,useState} from 'react';
import {delayRender,continueRender,cancelRender,staticFile,useCurrentFrame} from 'remotion';
import * as THREE from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import jaw from '../data/jaw.json';
import words from '../data/words.json';
const clamp=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
const ease=(v)=>{v=clamp(v);return v*v*(3-2*v);};
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const taps=[{time:16.4,x:373,y:375,actor:'lion'},{time:24.2,x:750,y:508,actor:'lion'},{time:28.4,x:707,y:375,actor:'lion'},{time:35.1,x:540,y:1074,actor:'tiger'},{time:39.8,x:540,y:1156,actor:'tiger'},{time:44.3,x:540,y:1244,actor:'tiger'}];
export {taps};
function mergeStatic(parent,filter){
 parent.updateWorldMatrix(true,true);const groups=new Map();
 for(const o of [...parent.children]){
  if(!o.isMesh||!filter(o)||Array.isArray(o.material))continue;
  const g=o.geometry.clone();for(const k of Object.keys(g.attributes))if(!['position','normal'].includes(k))g.deleteAttribute(k);if(!g.getAttribute('normal'))g.computeVertexNormals();
  const geo=g.index?g.toNonIndexed():g;const mat=new THREE.Matrix4().copy(parent.matrixWorld).invert().multiply(o.matrixWorld);geo.applyMatrix4(mat);
  const key=o.material.uuid;if(!groups.has(key))groups.set(key,{m:o.material,g:[],objects:[]});groups.get(key).g.push(geo);groups.get(key).objects.push(o);
 }
 for(const {m,g,objects} of groups.values()){
  if(!g.length)continue;const geometry=mergeGeometries(g,false);if(!geometry)continue;const ob=new THREE.Mesh(geometry,m);ob.name=parent.name+'_merged_'+m.name;parent.add(ob);objects.forEach(o=>parent.remove(o));
 }
}
function betweenBone(o,p1,p2,radius=1){const d=p2.clone().sub(p1);o.position.copy(p1).add(p2).multiplyScalar(.5);o.quaternion.setFromUnitVectors(V(0,1,0),d.clone().normalize());o.scale.set(radius,d.length(),radius);}
function screenWorld(camera,x,y,z=1){const p=V(x/1080*2-1,1-y/1920*2,.4).unproject(camera);const dir=p.sub(camera.position).normalize();return camera.position.clone().addScaledVector(dir,(z-camera.position.z)/dir.z);}
function viseme(actor,t,energy){
 const w=words.find(w=>w.actor===actor&&t>=w.start&&t<w.end);if(!w)return {open:energy,width:1};
 const text=w.text.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z]/g,'');const p=clamp((t-w.start)/Math.max(.04,w.end-w.start));const ch=text[Math.min(text.length-1,Math.floor(p*text.length))]||'a';
 return {open:energy*('mbp'.includes(ch)?.17:'ou'.includes(ch)?.78:1),width:'ou'.includes(ch)?.76:'ei'.includes(ch)?1.08:1};
}
export function Scene3D(){
 const frame=useCurrentFrame();const base=useRef(null),front=useRef(null),state=useRef(null);const [ready,setReady]=useState(false);const [handle]=useState(()=>delayRender('Modelos 3D e materiais'));
 useEffect(()=>{
  let disposed=false;let r1,r2;
  try{
   const opts={alpha:true,antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'};r1=new THREE.WebGLRenderer({...opts,canvas:base.current});r2=new THREE.WebGLRenderer({...opts,canvas:front.current});
   for(const r of [r1,r2]){r.setSize(720,1280,false);r.setPixelRatio(1);r.setClearColor(0,0);r.outputColorSpace=THREE.SRGBColorSpace;r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=1.13;}
   const scene=new THREE.Scene();const camera=new THREE.PerspectiveCamera(40,1080/1920,.1,100);camera.position.set(0,1.4,8);
   const ambient=new THREE.HemisphereLight(0xffe3b5,0x17281d,.65);const key=new THREE.DirectionalLight(0xffc886,3.1);key.position.set(-3,5,5);const fill=new THREE.DirectionalLight(0xa2c8e2,.65);fill.position.set(4,2,4);const rim=new THREE.DirectionalLight(0x83dd54,2);rim.position.set(3,3,-4);const warmRim=new THREE.DirectionalLight(0xffa749,.8);warmRim.position.set(-4,2,-3);
   for(const light of [ambient,key,fill,rim,warmRim]){light.layers.enable(1);scene.add(light);}
   new GLTFLoader().load(staticFile('mascotes.glb'),g=>{
    if(disposed)return;const matCache=new Map();g.scene.traverse(o=>{if(o.isMesh&&!Array.isArray(o.material)){let m=o.material;if(!matCache.has(m.uuid)){let n=new THREE.MeshLambertMaterial({color:m.color.clone(),side:m.side});n.name=m.name;matCache.set(m.uuid,n);}o.material=matCache.get(m.uuid);}});scene.add(g.scene);g.scene.updateWorldMatrix(true,true);
    for(const actor of ['tiger','lion']){
     const root=g.scene.getObjectByName(actor),head=g.scene.getObjectByName(actor+'_head');
     mergeStatic(head,o=>!o.name.includes('_brow_'));
     for(const side of ['L','R'])mergeStatic(g.scene.getObjectByName(actor+'_hand_'+side),()=>true);
     mergeStatic(root,o=>!o.name.includes('_upper_')&&!o.name.includes('_fore_'));
    }
    const nodes={};g.scene.traverse(o=>{nodes[o.name]=o;if(o.isMesh){o.frustumCulled=false;if(o.material){o.material.roughness=.5;o.material.metalness=Math.min(o.material.metalness||0,.16);}}});
    const hands={};for(const actor of ['tiger','lion']){const hand=nodes[actor+'_hand_R'].clone(true);hand.name=actor+'_demoHand';hand.traverse(o=>o.layers.set(1));scene.add(hand);hands[actor]=hand;}
    const armMaterial=new THREE.MeshLambertMaterial({color:0xcb8d4a});const fore=new THREE.Mesh(new THREE.CylinderGeometry(.105,.13,1,16),armMaterial);fore.layers.set(1);scene.add(fore);
    state.current={r1,r2,scene,camera,nodes,ambient,key,fill,rim,warmRim,hands,fore};setReady(true);continueRender(handle);
   },undefined,e=>cancelRender(e));
  }catch(e){cancelRender(e)}
  return()=>{disposed=true;r1?.dispose();r2?.dispose();};
 },[]);
 useLayoutEffect(()=>{
  if(!ready||!state.current)return;const s=state.current,poseFrame=Math.floor(frame/2)*2,t=poseFrame/30,rt=frame/30,{nodes:n,camera:c}=s;const reveal=ease((t-7)/.7);const demo=t>=15&&t<48;const outro=t>=48;
  s.ambient.intensity=.018+.63*reveal;s.key.intensity=.035+3.05*reveal;s.fill.intensity=.008+.62*reveal;s.rim.intensity=.14+1.4*reveal;s.warmRim.intensity=.03+.85*reveal;
  if(t<7.8){const k=ease((t-7)/.8);c.position.set(THREE.MathUtils.lerp(-.98,-.15,k),THREE.MathUtils.lerp(2.08,1.68,k),THREE.MathUtils.lerp(4.4,8.4,k));c.lookAt(THREE.MathUtils.lerp(-.98,0,k),THREE.MathUtils.lerp(2.06,1.5,k),.05);}
  else if(t<12){c.position.set(0,1.72,8.4);c.lookAt(0,1.48,0);}
  else if(t<15){c.position.set(.50,1.86,7.0);c.lookAt(.42,1.62,0);}
  else if(demo){c.position.set(0,1.0,8.0);c.lookAt(0,1.0,0);}
  else{c.position.set(0,1.48,8.6);c.lookAt(0,1.44,0);}
  c.updateMatrixWorld();
  for(const actor of ['tiger','lion']){
   const root=n[actor],head=n[actor+'_head'];root.visible=true;const sign=actor==='tiger'?-1:1;root.scale.setScalar(demo?.60:outro?.86:.92);root.position.set(sign*(demo?1.17:outro?1.00:.93),demo?-1.90:0,0);root.rotation.set(0,0,0);
   if(t<7&&actor==='tiger'){root.scale.setScalar(1);root.position.z=.03*Math.min(t,4);root.position.x=-.98;}
   if(t<7&&actor==='lion')root.visible=false;
   const energy=jaw[actor][Math.min(1799,poseFrame)]||0;const v=viseme(actor,t,energy);head.rotation.set(.015*Math.sin(t*2+.8),.025*Math.sin(t*1.4+sign),.014*Math.sin(t*1.7+sign));
   if(t<3&&actor==='tiger')head.rotation.y=.16*Math.sin(t*3.3);else if(t<7&&actor==='tiger')head.rotation.y=.015;
   const blinkPhase=(t+sign*.71)%3.7;const blink=1-.96*Math.exp(-Math.pow((blinkPhase-1.9)/.075,2));for(const side of ['L','R']){
    n[actor+'_eye_'+side].scale.set(.9,.86*blink,1);n[actor+'_pupil_'+side].position.x=t<3&&actor==='tiger'?.035*Math.sin(t*3.3):.005*Math.sin(t*.9);
    n[actor+'_brow_'+side].rotation.z=(side==='L'?.15:-.15)+(actor==='tiger'&&t<7?(side==='L'?.13:-.13):0)+.035*Math.sin(t*2.4)*energy;
   }
   n[actor+'_tongue'].visible=v.open>.32;n[actor+'_jaw'].position.y=-.12*v.open;n[actor+'_jaw'].rotation.x=.09*v.open;n[actor+'_cavity'].scale.y=.065*(.16+2.75*v.open);n[actor+'_cavity'].scale.x=.245*v.width;n[actor+'_teeth'].scale.x=.94+.06*v.width;
   if(n[actor+'_phone'])n[actor+'_phone'].visible=actor==='lion'&&!demo&&!outro;
   for(const [side,dir] of [['L',-1],['R',1]]){
    const shoulder=V(dir*.49,1.42,0),wrist=V(dir*.66,.83+.035*Math.sin(t*2+dir),.24);let elbow=V(dir*.74,1.03,.12);
    if(!demo&&actor==='lion'&&side==='L'){wrist.set(-.38,1.03,.64);elbow.set(-.79,1.07,.14);}
    if(t<7&&actor==='tiger'&&side==='L'){const k=ease((t-2.2)/.6)*(1-ease((t-5.3)/.5));wrist.lerp(V(-.42,1.98,.56),k);elbow.lerp(V(-.78,1.45,.22),k);}
    if(t>=7.7&&t<12&&actor==='tiger'&&side==='R'){const k=.8*ease((t-7.7)/.6);wrist.lerp(V(.90,1.25,.60),k);elbow.lerp(V(.72,1.26,.2),k);}
    if(outro){if((actor==='tiger'&&side==='R')||(actor==='lion'&&side==='L'))wrist.set(dir*.63,1.06,.5);else wrist.y+=energy*.18;}
    betweenBone(n[actor+'_upper_'+side],shoulder,elbow);betweenBone(n[actor+'_fore_'+side],elbow,wrist);const hand=n[actor+'_hand_'+side];hand.position.copy(wrist);hand.rotation.set(-.06,0,dir*-.24+.07*Math.sin(t*2)*energy);if(t>=7.7&&t<12&&actor==='tiger'&&side==='R')hand.rotation.z=-1.75;
   }
  }
  let active=null;for(const tap of taps){if(rt>=tap.time-.7&&rt<=tap.time+.48){active=tap;break;}}
  for(const h of Object.values(s.hands))h.visible=false;s.fore.visible=false;
  if(active&&demo){
   const p=rt-active.time;const amount=p<-.1?ease((p+.7)/.6):p>.06?1-ease((p-.06)/.42):1;const x=THREE.MathUtils.lerp(1190,active.x+27,amount);const y=THREE.MathUtils.lerp(active.y+240,active.y+56,amount);const point=screenWorld(c,x,y,1.05);const hand=s.hands[active.actor];hand.visible=true;hand.position.copy(point);hand.scale.setScalar(.54);hand.rotation.set(.10*amount,0,.45);const armEnd=screenWorld(c,1170,y+200,1);const wrist=point.clone().add(V(.05,-.09,-.02));betweenBone(s.fore,wrist,armEnd);s.fore.material.color.set(active.actor==='tiger'?0xe48131:0xc99b55);s.fore.visible=true;
  }
  c.layers.set(0);if(s.baseSample!==poseFrame){s.r1.render(s.scene,c);s.baseSample=poseFrame;}if(active&&demo){c.layers.set(1);s.r2.render(s.scene,c);}else if(s.wasForeground){s.r2.clear();}s.wasForeground=!!(active&&demo);c.layers.set(0);
 },[frame,ready]);
 return <><canvas ref={base} style={{position:'absolute',inset:0,width:'100%',height:'100%',zIndex:1}}/><canvas ref={front} style={{position:'absolute',inset:0,width:'100%',height:'100%',zIndex:3,pointerEvents:'none',visibility:taps.some(p=>frame/30>=p.time-.7&&frame/30<=p.time+.48)?'visible':'hidden'}}/></>;
}
