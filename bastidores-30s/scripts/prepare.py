from pathlib import Path
import json
r=Path(__file__).resolve().parents[1]
# [source start, source end, output seconds, crop x,y,w,h]
shots=[(.8,2.8,2,[120,320,900,1600]),(47.8,49.8,2,[200,576,756,1344]),(88.5,91.5,3,[216,384,864,1536]),(231,238.5,3,[0,576,756,1344]),(287,296,3,[216,384,864,1536]),(318,321,3,[120,320,900,1600]),(350.5,356.5,3,[120,576,756,1344]),(394,403,3,[120,320,900,1600]),(440.2,446.2,3,[324,576,756,1344]),(446.5,449,2.5,[0,576,756,1344]),(449,451.5,2.5,[216,384,864,1536])]
out=[];pos=0
for i,(a,b,d,crop) in enumerate(shots):
 out.append({'index':i,'sourceStart':a,'sourceEnd':b,'duration':d,'speed':(b-a)/d,'frames':round(d*30),'crop':crop,'outputStart':pos,'outputEnd':pos+d});pos+=d
assert pos==30
(r/'edit.json').write_text(json.dumps({'sourceName':'VID_20261210_085827.mp4','sourceDuration':459.966667,'sourceHasAudio':False,'fps':30,'resolution':[1080,1920],'duration':pos,'shots':out,'notes':'Seleção de trechos sem mexer no cabelo; planos de chegada, telefone, mouse e digitação. Reenquadramentos retiram parte da parede vazia e alternam detalhes do trabalho.'},ensure_ascii=False,indent=2))
print('11 shots, 900 frames, 30 seconds')
