from pathlib import Path
import json
r=Path(__file__).resolve().parents[1];rows=json.loads((r/'tracks.json').read_text())
def stamp(t):
 c=round(t*100);return f'{c//360000}:{c//6000%60:02d}:{c//100%60:02d}.{c%100:02d}'
head='''[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1256
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Montserrat ExtraBold,16,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
events=[]
def event(layer,a,b,body):events.append(f'Dialogue: {layer},{stamp(a)},{stamp(b)},Default,,0,0,0,,{body}')
def box(a,b,x,y,x2,y2,w,h,color):
 event(0,a,b,f'{{\\an7\\move({x:.2f},{y:.2f},{x2:.2f},{y2:.2f})\\1c&H{color}&\\p1}}m 0 0 l {w:.2f} 0 l {w:.2f} {h:.2f} l 0 {h:.2f}')
for i,row in enumerate(rows):
 a=row['time'];b=min(a+.25,64.166667)
 if b<=a:continue
 nxt=rows[min(i+1,len(rows)-1)]
 for label in ['header','course']:
  q=row.get(label)
  if not q:continue
  q2=nxt.get(label,q);s=q['scale'];s2=q2['scale']
  ox=10 if label=='header' else 10;oy=25 if label=='header' else 7
  x=2*q['x']+ox*s;y=2*q['y']+oy*s;x2=2*q2['x']+ox*s2;y2=2*q2['y']+oy*s2
  width=200*max(s,s2);height=27*max(s,s2);color='16100D' if label=='header' else '40302C'
  box(a,b,x,y,x2,y2,width,height,color)
  text='TRUQUE DO BICHO' if label=='header' else 'Curso Truque do Bicho';fs=(14 if label=='header' else 13)*s
  event(1,a,b,f'{{\\an7\\move({x+4:.2f},{y+3:.2f},{x2+4:.2f},{y2+3:.2f})\\fs{fs:.2f}}}{text}')
 h=row['browserHeight']
 if h:
  box(a,b,566,0,566,0,794,h*2,'160B05')
  event(1,a,b,f'{{\\an7\\pos(586,{max(4,h-10)})\\fs18}}TRUQUE DO BICHO')
(r/'renomeacao.ass').write_text(head+'\n'.join(events)+'\n')
