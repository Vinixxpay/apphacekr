from pathlib import Path
import json,copy
r=Path(__file__).resolve().parents[1];src=Path('/workspace/scratch/reels-nov30-novo')
removed=[(2.85,4.1),(7.3,8.2),(12.5,12.8),(17.12,18.38),(19.9,20.3),(21.4,21.77),(24.5,27.95),(33,33.28),(41.2,42.7333333),(45.18,45.6)]
removed=[(round(a*30)/30,round(b*30)/30) for a,b in removed];start=round(.2*30)/30;end=round(49.3*30)/30
segments=[];last=start;offset=0
for a,b in removed+[(end,end)]:
 if a>last:
  segments.append({'source':2550,'start':last,'end':a,'outputStart':offset,'outputEnd':offset+a-last});offset+=a-last
 last=b
ws=[copy.deepcopy(w) for s in json.loads((src/'transcript-medium.json').read_text()) for w in s['words']];merged=[];i=0
while i<len(ws):
 w=ws[i]
 if w['text']=='e' and i+1<len(ws) and ws[i+1]['text'].startswith('-commerce'):
  w['text']='e-commerce'+ws[i+1]['text'][9:];w['end']=ws[i+1]['end'];i+=1
 if w['text']=='site' and 18<w['start']<21:w['start']=19.22;w['end']=19.78
 if w['text']=='extremamente' and 19<w['start']<22:w['start']=20.48;w['end']=20.9
 if w['text'].lower().rstrip(',.')=='colinas':w['text']='Kollinas,'
 merged.append(w);i+=1
out=[]
for w in merged:
 a,b=w['start'],max(w['end'],w['start']+.03);parts=[]
 for s in segments:
  lo,hi=max(a,s['start']),min(b,s['end'])
  if hi>lo:parts.append((s['outputStart']+lo-s['start'],s['outputStart']+hi-s['start']))
 if parts:out.append({'text':w['text'],'start':parts[0][0],'end':parts[-1][1],'source':2550,'sourceStart':a,'sourceEnd':b})
(r/'edit.json').write_text(json.dumps({'fps':30,'resolution':[1080,1920],'sourceName':'IMG_2550.MOV','duration':offset,'segments':segments,'removed':removed,'notes':'Pausas, apoios repetidos e trecho pouco fluido sobre escopo removidos. Preservados implementação, integrações, início do novo projeto e CTA de comentar eu quero.'},ensure_ascii=False,indent=2))
(r/'transcript-reviewed.json').write_text(json.dumps({'words':out},ensure_ascii=False,indent=2));print('Duration',offset,'words',len(out))
s=(r.parent/'projetos-ecommerce-reels/scripts/captions.py').read_text().replace("entregas/projetos-ecommerce","entregas/ecommerce-integracoes").replace('projetos-ecommerce-legendas.srt','ecommerce-integracoes-legendas.srt')
s=s.replace("'que','tá','seu','sua'","'que','tá','seu','sua','com'")
(r/'scripts/captions.py').write_text(s)
