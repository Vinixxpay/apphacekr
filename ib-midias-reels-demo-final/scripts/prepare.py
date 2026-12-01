from pathlib import Path
import json,copy
r=Path(__file__).resolve().parents[1];old=r.parent/'stories-sistema-estabilizado/clip-2';d=json.loads((old/'edit.json').read_text());d['clip']=2
# The introduction was explicitly removed from this Reels version.
intervals=[[.9,10.2666666667],[10.5,12.4666666667],[12.6666666667,16.2666666667]];o=0;segs=[]
for a,b in intervals:
 a,b=round(a*30)/30,round(b*30)/30;segs.append({'source':3,'start':a,'end':b,'outputStart':o,'outputEnd':o+b-a});o+=b-a
final={'clip':3,'duration':o,'segments':segs,'subtitleY':1600,'sourceName':'IMG_2584.MOV'}
(r/'clip-3/edit.json').write_text(json.dumps(final,ensure_ascii=False,indent=2))
def map3(t):
 for s in segs:
  if s['start']<=t<=s['end']:return s['outputStart']+t-s['start']
 return min((s['outputStart'] for s in segs if s['start']>t),default=o)
reviewed=[(.72,2.82,'E se você ficou interessado'),(2.82,4.34,'E quer entender um pouco mais'),(4.34,6.2,'Sobre e-commerce próprio,'),(6.2,8.12,'Marketing ou lateralizar seu negócio'),(8.12,8.8,'Para dentro das plataformas,'),(9.28,11.38,'Como Shopee e TikTok Shop'),(11.38,12.8,'E outras plataformas,'),(12.8,14.24,'Comenta “eu quero” aqui nesse post'),(14.24,15.28,'Que eu vou te explicar'),(15.28,16.0,'Como é que funciona.')]
caps=[]
for c in json.loads((old/'captions.json').read_text()):caps.append({**c,'clip':2,'y':1510})
for a,b,text in reviewed:
 a=max(a,intervals[0][0]);a,b=map3(a),map3(b);caps.append({'start':d['duration']+a,'end':d['duration']+b+.1,'text':text,'clip':3,'y':1600})
total=d['duration']+o
for i,c in enumerate(caps):
 c['end']=min(c['end'],caps[i+1]['start'] if i+1<len(caps) else total-.02)
caps[-1]['end']=total-.02
spec={'fps':30,'resolution':[1080,1920],'duration':total,'includedClips':[2,3],'introductionIncluded':False,'clips':[d,final],'colors':{'blue':'#0131CD','white':'#FFFFFF','lime':'#B9FC01'},'hook':'Sua loja precisa de um sistema próprio?','hookEnd':3.5,'ctaStart':d['duration']+map3(12.8),'cta':'Comente “eu quero”','export':'ib-midias-demonstracao-e-final.mp4'}
(r/'edit.json').write_text(json.dumps(spec,ensure_ascii=False,indent=2));(r/'captions-reviewed.json').write_text(json.dumps(caps,ensure_ascii=False,indent=2));print('Duration',total,'CTA',spec['ctaStart'],'groups',len(caps))
