from pathlib import Path
import json,copy
r=Path(__file__).resolve().parents[1];base=r.parent/'ib-midias-reels-demo-final';spec=json.loads((base/'edit.json').read_text());oldcaps=json.loads((base/'captions-reviewed.json').read_text())
# Replace the hesitant second opening with the clean alternate recording.
intervals2=[(.5,3.7),(4,8.5),(8.8,12.3),(12.7,18.5333333333),(18.7333333333,29.9333333333),(42.4,45.3),(52.7666666667,58.9),(59.3,63.5),(63.7333333333,65.5),(65.8333333333,79.3)]
intervals3=[(.9,10.2666666667),(10.5,12.4666666667),(14.6,16.2666666667)]
def make(n,intervals):
 out=[];o=0
 for a,b in intervals:
  a,b=round(a*30)/30,round(b*30)/30;out.append({'source':n,'start':a,'end':b,'outputStart':o,'outputEnd':o+b-a});o+=b-a
 return out,o
s2,d2=make(2,intervals2);s3,d3=make(3,intervals3)
def map2(t):
 for s in s2:
  if s['start']<=t<=s['end']:return s['outputStart']+t-s['start']
 raise ValueError(t)
new=[]
for c in oldcaps:
 if c['clip']==2:
  if c['end']<=28.234:new.append(copy.deepcopy(c))
  elif c['start']>=33.28:
   c=copy.deepcopy(c);c['start']-=2;c['end']-=2;new.append(c)
new.extend([{'start':map2(42.52),'end':map2(44.0),'text':'E esse outro projeto é esse aqui,','clip':2,'y':1510},{'start':map2(44.26),'end':map2(45.24)+.03,'text':'Da loja Kollinas,','clip':2,'y':1510}])
new.sort(key=lambda c:c['start'])
for c in oldcaps:
 if c['clip']==3 and c['start']<70.0:
  c=copy.deepcopy(c);c['start']-=2;c['end']=min(c['end']-2,d2+s3[1]['outputEnd']);new.append(c)
# Retain the natural main clause after removing the request to comment and its 'que'.
end=d2+d3;a=d2+s3[-1]['outputStart']
new.extend([{'start':a,'end':end-.02,'text':'Eu vou te explicar como é que funciona.','clip':3,'y':1600}])
new.sort(key=lambda c:c['start'])
for i,c in enumerate(new):c['end']=min(c['end'],new[i+1]['start'] if i+1<len(new) else end-.02)
spec['clips'][0].update(segments=s2,duration=d2,note='Apresentação da Kollinas usa a tomada alternativa mais fluida; a explicação completa continua a partir de 52,767 s do original.')
spec['clips'][1].update(segments=s3,duration=d3,note='Removido o pedido para comentar eu quero; mantido eu vou te explicar como funciona.')
spec.update(duration=end,ctaStart=end-3.5,cta='Clique em Saiba mais',export='ib-midias-reels-saiba-mais.mp4')
(r/'edit.json').write_text(json.dumps(spec,ensure_ascii=False,indent=2));(r/'clip-3/edit.json').write_text(json.dumps(spec['clips'][1],ensure_ascii=False,indent=2));(r/'captions-reviewed.json').write_text(json.dumps(new,ensure_ascii=False,indent=2))
print('duration',end,'demo',d2,'closing',d3,'CTA',spec['ctaStart'],'captions',len(new))
