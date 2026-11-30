from pathlib import Path
import json,copy,re
r=Path(__file__).resolve().parents[1];src=Path('/workspace/scratch/reels-nov30')
cuts={2545:[[0,14.35],[14.85,24.97]],2546:[[0,10.18],[10.5,14.45],[14.9,21.35],[21.65,31.35],[31.65,36.42]]}
segments=[];offset=0;words=[]
for n,intervals in cuts.items():
 ss=[]
 for a,b in intervals:
  a,b=round(a*30)/30,round(b*30)/30
  s={'source':n,'start':a,'end':b,'outputStart':offset,'outputEnd':offset+b-a};segments.append(s);ss.append(s);offset+=b-a
 # Use both passes to recover words missed in the quiet original audio.
 if n==2545:
  ws=[copy.deepcopy(w) for x in json.loads((src/f'transcript-checked-{n}.json').read_text()) for w in x['words']]
 else:
  checked=[copy.deepcopy(w) for x in json.loads((src/f'transcript-checked-{n}.json').read_text()) for w in x['words']]
  small=[copy.deepcopy(w) for x in json.loads((src/f'transcript-small-{n}.json').read_text()) for w in x['words']]
  ws=[w for w in checked if w['start']<24.6]+[w for w in small if 24.6<=w['start']<29.7]+[w for w in checked if w['start']>=29.7]
 # Merge the e-commerce spelling into one word.
 merged=[];i=0
 while i<len(ws):
  w=ws[i]
  if w['text']=='e' and i+1<len(ws) and ws[i+1]['text'].startswith('-commerce'):
   w['text']='e-commerce'+ws[i+1]['text'][9:];w['end']=ws[i+1]['end'];i+=1
  if w['text'].lower().rstrip(',.') in ['colinas','kollinas']:w['text']='Kollinas,'
  if w['text'].lower().rstrip(',.')=='shopping':w['text']='Shopee'+(',' if ',' in w['text'] else '')
  if w['text'].lower().rstrip(',')=='tiktok':w['text']='TikTok'
  if w['text'].lower().rstrip(',')=='shop':w['text']='Shop,'
  if w['text']=='scope':w['text']='escopo'
  if n==2545 and w['text']=='Mas' and w['start']==0:w['text']='Mais'
  if n==2545 and w['text']=='o' and w['start']==.22:w['text']='um'
  if n==2545 and w['text']=='tá' and w['start']==.62:w['text']=''
  merged.append(w);i+=1
 for w in merged:
  if not w['text']:continue
  a,b=w['start'],max(w['end'],w['start']+.03)
  overlaps=[]
  for s in ss:
   lo,hi=max(a,s['start']),min(b,s['end'])
   if hi>lo:overlaps.append((s['outputStart']+lo-s['start'],s['outputStart']+hi-s['start']))
  if not overlaps:continue
  words.append({'text':w['text'],'start':overlaps[0][0],'end':overlaps[-1][1],'source':n,'sourceStart':a,'sourceEnd':b})
(r/'edit.json').write_text(json.dumps({'fps':30,'resolution':[1080,1920],'duration':offset,'segments':segments,'order':['IMG_2545.MOV','IMG_2546.MOV'],'notes':'Cortes em pausas e no silêncio final. Voz e velocidade naturais. Sem trilha ou elementos gráficos adicionais.'},ensure_ascii=False,indent=2))
(r/'transcript-reviewed.json').write_text(json.dumps({'words':words},ensure_ascii=False,indent=2))
print('Duration:',offset,'words:',len(words))
