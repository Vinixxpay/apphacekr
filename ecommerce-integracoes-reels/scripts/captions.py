from pathlib import Path
import json,re
from PIL import ImageFont
r=Path(__file__).resolve().parents[1];ws=json.loads((r/'transcript-reviewed.json').read_text())['words'];duration=json.loads((r/'edit.json').read_text())['duration']
# Keep the caption focused on the clearly spoken core of the first explanation.
ws=[w for w in ws if not (w['source']==2545 and 2.9<=w['sourceStart']<3.74)]
for w in ws:
 if w['source']==2545 and w['sourceStart']==3.74:w['start']-=.45
clean=[];k=0
while k<len(ws):
 if ws[k]['text'].lower()=='tá' and k+1<len(ws) and ws[k+1]['text'].lower()=='bem?':k+=2;continue
 if ws[k]['text'].lower()=='tá?':k+=1;continue
 clean.append(ws[k]);k+=1
ws=clean
f=ImageFont.truetype(str(r/'public/fonts/OpenSans-Regular.ttf'),44);groups=[];i=0
stops={'e','o','a','os','as','de','do','da','pra','para','em','no','na','um','uma','que','tá','seu','sua','com'}
while i<len(ws):
 g=[];j=i
 while j<len(ws):
  w=ws[j];trial=' '.join(x['text'] for x in g+[w]);pause=bool(g and w['start']-g[-1]['end']>.35);change=bool(g and w['source']!=g[-1]['source'])
  if g and (len(g)>=7 or f.getlength(trial)>875 or pause or change):break
  g.append(w);j+=1
  if re.search(r'[,?!\.]$',w['text']):break
 if len(g)>2:
  while len(g)>2 and re.sub(r'[^a-záàãâéêíóôõúç]','',g[-1]['text'].lower()) in stops:g.pop();j-=1
 groups.append(g);i=j
# Merge short trailing fragments into their preceding reading group.
merged=[]
for g in groups:
 if merged and len(g)<=2 and g[-1]['end']-g[0]['start']<.55 and g[0]['start']-merged[-1][-1]['end']<.3 and f.getlength(' '.join(w['text'] for w in merged[-1]+g))<900:
  merged[-1].extend(g)
 else:merged.append(g)
groups=merged
# Avoid a very short filler flashing on its own before the final invitation.
merged=[];i=0
while i<len(groups):
 g=groups[i]
 if i+1<len(groups) and g[-1]['end']-g[0]['start']<.45 and f.getlength(' '.join(w['text'] for w in g+groups[i+1]))<900:g=g+groups[i+1];i+=1
 merged.append(g);i+=1
groups=merged
def ts(t):
 n=round(t*100);return f'{n//360000}:{n//6000%60:02d}:{n//100%60:02d}.{n%100:02d}'
header='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
YCbCr Matrix: TV.709
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Caption,Open Sans,60,&H00FFFFFF,&H00FFFFFF,&H00232323,&H70000000,0,0,0,0,100,100,0,0,1,1.5,1,5,90,90,340,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
rows=[];out=[]
for i,g in enumerate(groups):
 start=g[0]['start'];end=min(groups[i+1][0]['start'] if i+1<len(groups) else duration,g[-1]['end']+.24)
 if i==len(groups)-1:end=duration-.02
 text=' '.join(w['text'] for w in g).replace('{','').replace('}','');text=text[0].upper()+text[1:]
 rows.append(f'Dialogue: 0,{ts(start)},{ts(end)},Caption,,0,0,0,,{{\\an5\\pos(540,1510)\\fad(45,65)}}'+text)
 out.append({'start':start,'end':end,'text':text})
(r/'captions.ass').write_text(header+'\n'.join(rows)+'\n');(r/'captions.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
def srt(t):
 n=round(t*1000);return f'{n//3600000:02d}:{n//60000%60:02d}:{n//1000%60:02d},{n%1000:03d}'
d=r.parent/'entregas/ecommerce-integracoes';d.mkdir(parents=True,exist_ok=True)
(d/'ecommerce-integracoes-legendas.srt').write_text('\n\n'.join(f"{i+1}\n{srt(c['start'])} --> {srt(c['end'])}\n{c['text']}" for i,c in enumerate(out))+'\n')
print(len(out),'captions')
