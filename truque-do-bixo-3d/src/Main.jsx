import React from 'react';
import {AbsoluteFill,Audio,staticFile,useCurrentFrame} from 'remotion';
import {Scene3D,taps} from './Scene3D.jsx';
import {Phone} from './Phone.jsx';
import words from '../data/words.json';
import './style.css';
const groups=[];let current=[];
for(const w of words){if(current.length&&(w.utterance!==current[0].utterance||current.length>=4||current.map(q=>q.text).join(' ').length+w.text.length>31)){groups.push(current);current=[];}current.push(w);if(/[.!?]$/.test(w.text)){groups.push(current);current=[];}}if(current.length)groups.push(current);
function Captions({t}){let group=null;for(const g of groups)if(t>=g[0].start-.03&&t<g[g.length-1].end+.14)group=g;if(!group)return null;const start=group[0].start;const pop=Math.min(1,(t-start+.03)/.10);return <div style={{position:'absolute',left:65,right:65,bottom:t>=48?258:220,display:'flex',justifyContent:'center',zIndex:6,transform:`scale(${.96+.04*pop})`,opacity:Math.min(1,pop*2)}}><div style={{background:'#040906df',border:'1px solid #bcce9540',borderRadius:22,padding:'14px 25px',textAlign:'center',fontFamily:'Montserrat',fontSize:52,lineHeight:1.30,fontWeight:800,boxShadow:'0 8px 30px #0008',color:'#fff'}}>{group.map((w,i)=><React.Fragment key={i}><span style={{color:t>=w.start&&t<w.end?'#B9FC01':t>=w.end?'#fff':'#d4dbc9'}}>{w.text}</span>{i<group.length-1?' ':''}</React.Fragment>)}</div></div>}
export function Main(){const f=useCurrentFrame(),t=f/30;const outro=t>=48;const demo=t>=15&&t<48;return <AbsoluteFill style={{background:'#070b09',overflow:'hidden',fontFamily:'Montserrat'}}>
 <style>{`@font-face{font-family:Montserrat;src:url('${staticFile('fonts/Montserrat-ExtraBold.ttf')}') format('truetype');font-weight:800;font-display:block}`}</style>
 <AbsoluteFill style={{zIndex:0,background:'radial-gradient(ellipse at 20% 35%,#64401b55,transparent 54%),radial-gradient(ellipse at 90% 50%,#33512440,transparent 52%),linear-gradient(#090b0a,#17140e 75%,#090d09)'}}/>
 <div style={{position:'absolute',left:0,right:0,bottom:220,height:400,background:'radial-gradient(ellipse at center,#000b,transparent 68%)'}}/>
 {Array.from({length:15},(_,i)=><div key={i} style={{position:'absolute',left:((i*173)%1080)+18*Math.sin(t*.14+i),top:100+(i*131)%1600+25*Math.cos(t*.21+i),width:5+i%4*3,height:5+i%4*3,borderRadius:'50%',background:i%3?'#dbad55':'#91d75b',filter:`blur(${3+i%3}px)`,opacity:.07+.06*Math.sin(t*.2+i)**2}}/>)}
 {(demo||outro)&&<Phone t={t} outro={outro}/>}
 <Scene3D/>
 {t<7&&<><AbsoluteFill style={{zIndex:4,pointerEvents:'none',background:'radial-gradient(ellipse at 50% 46%,transparent 13%,#0207047d 65%,#010302e8)'}}/><div style={{position:'absolute',top:95,left:0,right:0,textAlign:'center',color:'#c5cdb7',fontSize:24,letterSpacing:4,zIndex:5}}>● CENA FICTÍCIA</div></>}
 {t>=7.8&&t<12&&<div style={{position:'absolute',left:80,right:80,top:225,textAlign:'center',fontSize:62,lineHeight:1.2,color:'#f6e7c9',zIndex:4}}>Milhar por milhar?</div>}
 {t>=12&&t<15&&<div style={{position:'absolute',left:60,right:60,top:215,textAlign:'center',fontSize:67,lineHeight:1.2,color:'#fff0cf',zIndex:4}}>Truque do <span style={{color:'#B9FC01'}}>Bixo</span></div>}
 {demo&&<div style={{position:'absolute',top:75,left:0,right:0,textAlign:'center',fontSize:30,color:'#f5e9cf',zIndex:4}}>Truque do <span style={{color:'#B9FC01'}}>Bixo</span></div>}
 {demo&&taps.map((tap,i)=>{const p=t-tap.time;if(p<0||p>.4)return null;return <div key={i} style={{position:'absolute',left:tap.x-25-p*45,top:tap.y-25-p*45,width:50+p*90,height:50+p*90,borderRadius:'50%',border:'4px solid #B9FC01',boxShadow:'0 0 20px #b9fc0199',opacity:1-p/.4,zIndex:5,pointerEvents:'none'}}/>})}
 {outro&&<><div style={{position:'absolute',top:155,left:35,right:35,textAlign:'center',fontSize:76,lineHeight:1.15,fontWeight:800,color:'#fff3d8',zIndex:4,textShadow:'0 5px 25px #000'}}><span>Truque do </span><span style={{color:'#B9FC01'}}>Bixo</span></div><div style={{position:'absolute',top:260,left:60,right:60,textAlign:'center',fontSize:29,color:'#c3c7b5',zIndex:4}}>Escolha seu bicho. Gere suas milhares.</div><div style={{position:'absolute',left:75,right:75,bottom:128,padding:'20px 10px',textAlign:'center',fontSize:29,lineHeight:1.35,color:'#d5dfcd',background:'#09120de8',border:'1px solid #90af5b4a',borderRadius:20,zIndex:6}}>Gera combinações. Não prevê resultados.</div></>}
 <Captions t={t}/>
 <Audio src={staticFile('audio/mix.wav')}/>
 </AbsoluteFill>}
