import React from 'react';
import {uiState} from './ui.js';
const GREEN='#B9FC01';
const text={fontFamily:'Montserrat, sans-serif',color:'#f8f5ec'};
function AnimalIcon({lion=false}){return <svg viewBox="0 0 90 90" width="57" height="57"><circle cx="45" cy="45" r={lion?39:31} fill={lion?'#9e5b21':'#e1802b'}/>{lion&&Array.from({length:10},(_,i)=><ellipse key={i} cx="45" cy="18" rx="14" ry="19" fill="#a96825" transform={`rotate(${i*36} 45 45)`}/>)}<circle cx="25" cy="22" r="12" fill="#b66a25"/><circle cx="65" cy="22" r="12" fill="#b66a25"/><circle cx="45" cy="43" r="28" fill={lion?'#d3a157':'#ed8d37'}/>{!lion&&<g stroke="#222" strokeWidth="6" strokeLinecap="round"><path d="M45 19v13M23 35l10 5M67 35l-10 5"/></g>}<ellipse cx="37" cy="54" rx="13" ry="10" fill="#f1d8a3"/><ellipse cx="53" cy="54" rx="13" ry="10" fill="#f1d8a3"/><path d="M39 46h12l-6 8z" fill="#29221c"/><circle cx="33" cy="39" r="3" fill="#241e17"/><circle cx="57" cy="39" r="3" fill="#241e17"/></svg>}
function Icon({type,size=28}){return <svg width={size} height={size} viewBox="0 0 32 32" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">{type==='refresh'?<><path d="M26 12a11 11 0 10.3 8M26 5v8h-8"/></>:type==='copy'?<><rect x="10" y="9" width="15" height="18" rx="3"/><path d="M20 9V5H6v18h4"/></>:<><path d="M27 15.5A11 11 0 1110 6a11 11 0 0117 9.5zM7 24l-2 5 7-2"/><path d="M12 10c-2 4 5 11 9 9l-3-3-2 1-2-3 1-2z"/></>}</svg>}
export function Phone({t,outro=false}){
 const s=uiState(t);return <div data-testid="phone" style={{position:'absolute',left:170,top:170,width:740,height:1260,borderRadius:72,background:'linear-gradient(120deg,#545956,#131816 16%,#050807 72%,#474e48)',boxShadow:'0 35px 100px #000c, 0 0 55px #93cc1520',padding:16,boxSizing:'border-box',...text,transform:outro?'translate(168px,420px) scale(.55)':'none',transformOrigin:'top left',zIndex:outro?0:2}}>
 <div style={{position:'absolute',inset:15,borderRadius:58,background:'linear-gradient(145deg,#121d18,#080e0c)',overflow:'hidden',border:'2px solid #6e7e6860'}}>
 <div style={{position:'absolute',left:270,top:0,width:170,height:28,borderRadius:'0 0 24px 24px',background:'#030504'}}/>
 {s.share&&!outro?<Share numbers={s.numbers}/>:<>
 <div style={{position:'absolute',left:35,top:58,fontSize:33,fontWeight:800}}>Truque do <span style={{color:GREEN}}>Bixo</span></div>
 <div style={{position:'absolute',right:30,top:69,fontSize:16,color:'#92a196',letterSpacing:2}}>DEMONSTRAÇÃO</div>
 <div style={{position:'absolute',left:35,top:111,fontSize:23,color:'#b1c3b4'}}>Qual bicho você escolheu?</div>
 <div style={{position:'absolute',left:34,right:34,top:145,display:'flex',gap:18}}>{['Tigre','Leão'].map((a,i)=><div key={a} data-selected={s.animal===a} style={{height:90,width:306,borderRadius:20,display:'flex',alignItems:'center',justifyContent:'center',gap:15,fontSize:29,background:s.animal===a?'#29432a':'#18241c',border:`2px solid ${s.animal===a?GREEN:'#304336'}`,color:s.animal===a?GREEN:'#e8e9df'}}><AnimalIcon lion={i===1}/>{a}</div>)}</div>
 <div style={{position:'absolute',top:263,left:35,fontSize:23,color:'#b1c3b4'}}>Quantidade de milhares</div>
 <div style={{position:'absolute',top:305,left:34,right:34,display:'flex',gap:18}}>{[4,6,8].map(q=><div key={q} style={{height:56,flex:1,borderRadius:15,display:'flex',alignItems:'center',justifyContent:'center',fontSize:32,background:q===s.quantity?GREEN:'#1a281e',color:q===s.quantity?'#173212':'#dce3d9',boxShadow:q===s.quantity?'0 0 22px #b9fc0129':'none'}}>{q}</div>)}</div>
 <div style={{position:'absolute',top:389,left:35,fontSize:25,fontWeight:800}}>Suas combinações <span style={{fontSize:20,color:'#8ba18f'}}>{s.animal?'· '+s.animal:''}</span></div>
 {!s.numbers.length&&<div style={{position:'absolute',top:515,left:65,right:65,textAlign:'center',fontSize:30,lineHeight:1.6,color:'#8fa893'}}>Toque em Tigre ou Leão<br/>para gerar combinações.</div>}
 <div data-testid="numbers" style={{position:'absolute',left:34,right:34,top:438,display:'grid',gridTemplateColumns:'1fr 1fr',gap:'12px 16px'}}>{s.numbers.map((n,i)=><div key={n} data-number={n} style={{height:83,borderRadius:18,border:'1px solid #426338',background:'linear-gradient(130deg,#21351e,#142319)',display:'flex',alignItems:'center',justifyContent:'center',fontSize:49,letterSpacing:4,color:'#f7e2a3',fontVariantNumeric:'tabular-nums',boxShadow:'inset 0 1px 0 #9da76419'}}>{n}</div>)}</div>
 <Button top={870} type="refresh" label="Gerar novamente" active={t>=34.9&&t<35.5}/>
 <Button top={952} type="copy" label="Copiar todas" active={t>=39.6&&t<40.3}/>
 <Button top={1034} type="wa" label="Compartilhar no WhatsApp" green active={t>=44.1&&t<44.7}/>
 <div style={{position:'absolute',top:1144,left:20,right:20,textAlign:'center',fontSize:18,color:'#8b9c8c'}}>Combinações organizadas em quatro dígitos</div>
 {s.toast&&<div data-testid="copied" style={{position:'absolute',left:82,right:82,top:742,height:78,borderRadius:18,background:'#b9fc01',color:'#163109',display:'flex',alignItems:'center',justifyContent:'center',fontSize:28,boxShadow:'0 15px 45px #000a'}}>✓&nbsp; Milhares copiadas</div>}
 </>}
 </div>
 </div>;
}
function Button({top,type,label,green=false,active}){return <div style={{position:'absolute',left:34,right:34,top,height:68,borderRadius:17,display:'flex',alignItems:'center',justifyContent:'center',gap:16,fontSize:type==='wa'?25:27,background:green?'#24a85a':active?'#405b27':'#25351f',color:green?'#fff':'#e5eccf',border:`1px solid ${active?'#b9fc01':green?'#5acc7f':'#426039'}`,transform:active?'scale(.985)':'none'}}><Icon type={type}/>{label}</div>}
function Share({numbers}){return <>
 <div style={{position:'absolute',top:45,left:0,right:0,height:110,background:'#124f37',display:'flex',alignItems:'center',gap:20,paddingLeft:38,fontSize:32}}><Icon type="wa" size={38}/>WhatsApp</div>
 <div style={{position:'absolute',left:35,top:183,fontSize:23,color:'#a9bcae'}}>Prévia da mensagem</div>
 <div data-testid="whatsapp-message" style={{position:'absolute',left:34,right:34,top:241,borderRadius:'24px 24px 24px 5px',background:'#194d36',padding:'34px 30px',fontSize:29,lineHeight:1.7,color:'#f1f8ed',boxShadow:'0 10px 25px #0005'}}>
 <div style={{fontSize:28,fontWeight:800,marginBottom:20}}>Minhas combinações · Leão</div>
 {Array.from({length:4},(_,i)=><div key={i} style={{letterSpacing:2,fontVariantNumeric:'tabular-nums'}}>{numbers[i*2]}&nbsp; · &nbsp;{numbers[i*2+1]}</div>)}
 <div style={{fontSize:22,color:'#b5d4bd',marginTop:28}}>Truque do Bixo</div>
 </div>
 <div style={{position:'absolute',top:890,left:55,right:55,fontSize:27,textAlign:'center',color:'#b6d2bf',lineHeight:1.6}}>Os números já estão na mensagem.</div>
 <div style={{position:'absolute',top:1040,left:34,right:34,height:75,borderRadius:18,background:'#253d2d',fontSize:26,display:'flex',alignItems:'center',justifyContent:'center'}}>← Voltar ao gerador</div>
 </>}
