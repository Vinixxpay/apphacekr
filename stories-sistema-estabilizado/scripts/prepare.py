from pathlib import Path
import json,copy
r=Path(__file__).resolve().parents[1];work=Path('/workspace/scratch/stories-dez01')
specs={1:{'start':.35,'end':14.8,'remove':[(2.95,3.35),(5.6,6),(9.1,9.6)],'subtitleY':1600,'export':'story-1-introducao-hd.mp4'},2:{'start':.5,'end':79.3,'remove':[(3.7,4),(8.5,8.8),(12.3,12.7),(18.52,18.72),(29.95,47.7),(49.23,49.4),(58.9,59.3),(63.5,63.73),(65.5,65.85)],'subtitleY':1510,'export':'story-2-sistema-hd.mp4'}}
for n,spec in specs.items():
 c=r/f'clip-{n}';intervals=[(round(a*30)/30,round(b*30)/30) for a,b in spec['remove']];last=round(spec['start']*30)/30;end=round(spec['end']*30)/30;o=0;segments=[]
 for a,b in intervals+[(end,end)]:
  if a>last:segments.append({'source':n,'start':last,'end':a,'outputStart':o,'outputEnd':o+a-last});o+=a-last
  last=b
 ws=[copy.deepcopy(w) for s in json.loads((work/f'transcript-{n}-medium.json').read_text()) for w in s['words']]
 # The small-model pass captures the beginning of the successful retake accurately.
 if n==2:
  repl=[copy.deepcopy(w) for s in json.loads((work/'transcript-2-small.json').read_text()) for w in s['words'] if 47.4<=w['start']<52.8]
  ws=[w for w in ws if not (47.4<=w['start']<52.9)]+repl;ws.sort(key=lambda w:w['start'])
 merged=[];i=0
 while i<len(ws):
  w=ws[i]
  if w['text']=='e' and i+1<len(ws) and ws[i+1]['text'].startswith('-commerce'):
   w['text']='e-commerce'+ws[i+1]['text'][9:];w['end']=ws[i+1]['end'];i+=1
  clean=w['text'].lower().rstrip(',.?!')
  if clean=='colinas':w['text']='Kollinas'+w['text'][len(clean):]
  if clean=='tiktok':w['text']='TikTok'
  if clean=='shop':w['text']='Shop'+w['text'][len(clean):]
  if clean in ['remarket','remarketing']:w['text']='remarketing'+w['text'][len(clean):]
  merged.append(w);i+=1
 out=[]
 for w in merged:
  a,b=w['start'],max(w['end'],w['start']+.03);parts=[]
  for seg in segments:
   lo,hi=max(a,seg['start']),min(b,seg['end'])
   if hi>lo:parts.append((seg['outputStart']+lo-seg['start'],seg['outputStart']+hi-seg['start']))
  if parts:out.append({'text':w['text'],'start':parts[0][0],'end':parts[-1][1],'source':n,'sourceStart':a,'sourceEnd':b})
 config={'fps':30,'resolution':[1080,1920],'duration':o,'export':spec['export'],'subtitleY':spec['subtitleY'],'segments':segments,'removed':intervals,'stabilization':{'smoothing':20,'maxshift':35,'maxangle':.018,'optzoom':1,'interpolation':'bicubic'},'note':'Retirada a primeira apresentação repetida da Kollinas e o anúncio redundante que a precedia; mantida a segunda tentativa completa e as condições de projeto ainda em desenvolvimento.' if n==2 else 'Introdução preservada com pausas mais curtas.'}
 (c/'edit.json').write_text(json.dumps(config,ensure_ascii=False,indent=2));(c/'transcript-reviewed.json').write_text(json.dumps({'words':out},ensure_ascii=False,indent=2));print(n,'seconds',o,'words',len(out))
