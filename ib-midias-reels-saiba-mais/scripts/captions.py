from pathlib import Path
import json,re,unicodedata
from PIL import ImageFont
r=Path(__file__).resolve().parents[1];spec=json.loads((r/'edit.json').read_text());caps=json.loads((r/'captions-reviewed.json').read_text());out=[]
BLUE='CD3101';WHITE='FFFFFF';LIME='01FCB9';SHADOW='2B1407'
head='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Text,Open Sans,60,&H00CD3101,&H00CD3101,&H00CD3101,&HFF000000,0,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
Style: Heading,Inter ExtraBold,80,&H00FFFFFF,&H00FFFFFF,&H00CD3101,&HFF000000,0,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
Style: Shape,Open Sans,1,&H00FFFFFF,&H00FFFFFF,&H00CD3101,&HFF000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
def ts(t):
 n=round(t*100);return f'{n//360000}:{n//6000%60:02d}:{n//100%60:02d}.{n%100:02d}'
def ev(layer,a,b,style,text):
 if b-a>.01:out.append(f'Dialogue: {layer},{ts(a)},{ts(b)},{style},,0,0,0,,{text}')
def rect(w,h,rr=18):
 w,h=round(w),round(h);rr=min(rr,w//2,h//2);return f'm {rr} 0 l {w-rr} 0 b {w-rr//2} 0 {w} {rr//2} {w} {rr} l {w} {h-rr} b {w} {h-rr//2} {w-rr//2} {h} {w-rr} {h} l {rr} {h} b {rr//2} {h} 0 {h-rr//2} 0 {h-rr} l 0 {rr} b 0 {rr//2} {rr//2} 0 {rr} 0'
def shape(layer,a,b,x,y,w,h,color,border=0,alpha='00',blur=0):
 ev(layer,a,b,'Shape',f'{{\\an7\\move({x:.2f},{y+7:.2f},{x:.2f},{y:.2f},0,130)\\fad(65,70)\\c&H{color}&\\alpha&H{alpha}&\\3c&H{BLUE}&\\bord{border}\\blur{blur}\\shad0\\p1}}{rect(w,h)}{{\\p0}}')
def norm(t):return re.sub('[^a-z0-9-]','',unicodedata.normalize('NFD',t.lower()).encode('ascii','ignore').decode())
keys={'e-commerce','marketing','pixel','crm','proprio','50','vender','tiktok','shop','shopee','kollinas'}
for c in caps:
 a,b=c['start'],c['end'];y=c['y'];words=c['text'].split();size=44
 while True:
  font=ImageFont.truetype(str(r/'public/fonts/OpenSans-Regular.ttf'),size);widths=[font.getlength(w) for w in words];space=font.getlength(' ');tw=sum(widths)+space*(len(words)-1)
  if tw<=824 or size<=38:break
  size-=2
 assert tw<=824,(c['text'],tw)
 bw=tw+48;bh=size*1.3+28;x=540-bw/2;top=y-bh/2
 shape(0,a,b,x,top+4,bw,bh,SHADOW,alpha='D0',blur=3);shape(1,a,b,x,top,bw,bh,WHITE,border=2)
 cursor=x+24;count=0
 for w,ww in zip(words,widths):
  key=norm(w);highlight=key in keys and count<2
  if 'eu quero' in c['text'].lower():highlight=key in {'eu','quero'}
  if highlight:shape(2,a,b,cursor-5,y-size*.65,ww+10,size*1.3,LIME);count+=1
  cx=cursor+ww/2
  ev(3,a,b,'Text',f'{{\\an5\\move({cx:.2f},{y+7},{cx:.2f},{y},0,130)\\fad(65,70)\\fs{size*60/44:.3f}\\c&H{BLUE}&\\bord0\\shad0}}'+w.replace('{','').replace('}',''))
  cursor+=ww+space
 c['fontSize']=size;c['boxWidth']=bw
# Opening hook lives in the empty wall area above the monitor.
a,b=.08,spec['hookEnd'];shape(5,a,b,100,156,880,180,BLUE)
font=ImageFont.truetype(str(r/'public/fonts/Inter-ExtraBold.ttf'),56)
for text,y,col in [('SUA LOJA PRECISA',211,WHITE),('DE UM SISTEMA PRÓPRIO?',282,LIME)]:
 size=56
 while ImageFont.truetype(str(r/'public/fonts/Inter-ExtraBold.ttf'),size).getlength(text)>792:size-=2
 ev(6,a,b,'Heading',f'{{\\an5\\move(540,{y+7},540,{y},0,130)\\fad(65,90)\\fs{size*1.21:.2f}\\c&H{col}&}}'+text)
# A text signature uses the correct brand spelling without inventing a symbol.
a,b=3.6,spec['duration'];shape(6,a,b,100,160,230,64,BLUE)
ev(7,a,b,'Heading',f'{{\\an5\\pos(215,192)\\fs40\\c&H{WHITE}&\\fad(100,100)}}iB Mídias')
a,b=spec['ctaStart'],spec['duration'];shape(6,a,b,240,230,600,200,BLUE)
ev(7,a,b,'Heading',f'{{\\an5\\pos(540,293)\\fs54\\c&H{WHITE}&\\fad(100,100)}}CLIQUE EM')
ev(7,a,b,'Heading',f'{{\\an5\\pos(540,376)\\fs86\\c&H{LIME}&\\fad(100,100)}}SAIBA MAIS')
(r/'captions.ass').write_text(head+'\n'.join(out)+'\n');(r/'captions-layout.json').write_text(json.dumps(caps,ensure_ascii=False,indent=2))
def srt(t):
 n=round(t*1000);return f'{n//3600000:02d}:{n//60000%60:02d}:{n//1000%60:02d},{n%1000:03d}'
d=r.parent/'entregas/ib-midias-reels-saiba-mais';d.mkdir(parents=True,exist_ok=True)
(d/'ib-midias-reels-saiba-mais-legendas.srt').write_text('\n\n'.join(f"{i+1}\n{srt(c['start'])} --> {srt(c['end'])}\n{c['text']}" for i,c in enumerate(caps))+'\n')
print(len(caps),'brand captions ready')
