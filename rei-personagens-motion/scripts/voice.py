from pathlib import Path
import numpy as np,soundfile as sf,onnxruntime as ort,subprocess,json
import kokoro_onnx
r=Path(__file__).resolve().parents[1];models=r.parent/'motion-alto-valor/work/models'
def session(p):
 o=ort.SessionOptions();o.intra_op_num_threads=2;o.inter_op_num_threads=1;return ort.InferenceSession(p,o,providers=['CPUExecutionProvider'])
kokoro_onnx.create_session=session
k=kokoro_onnx.Kokoro(str(models/'kokoro.onnx'),str(models/'voices.bin'))
ss=json.loads((r/'transcript-reference.json').read_text());print('Portuguese voices',[v for v in k.get_voices() if v.startswith('p')],flush=True)
# Preserve the source script, correcting only orthography in the written captions.
texts=['Se você nunca pegou a milhar na cabeça, faça isso.','Você joga no bicho, né?','Você nunca pegou a milhar na cabeça, né?','Ou até pegou há uns oito anos atrás, né?','Você só perde dinheiro e fala que o jogo não funciona.','Ou que depende de sorte, né?','Se você se identificou com tudo que eu falei, parabéns.','Você recebeu a oportunidade de mudar a sua situação hoje.','Presta atenção, esse é o gerador de milhares.','Uma ferramenta do bicho que gera milhares usando a soma das loterias.','Se você quer pegar milhar na cabeça ainda hoje,','deixei uma aula gratuita te explicando tudo no botão aí na tela.','Se ainda estiver disponível, é só tocar em cima. Se não,','sinto muito.']
for label,voice in [('mulher','pf_dora'),('senhor','pm_alex')]:
 sr=24000;pieces=[np.zeros(round(.12*sr),dtype=np.float32)];cursor=.12;timeline=[]
 for i,text in enumerate(texts):
  f=r/f'public/audio/{label}-{i:02d}.wav'
  if f.exists():a,sr=sf.read(f,dtype='float32')
  else:a,sr=k.create(text,voice=voice,speed=1.08,lang='pt-br',sentence_pause=.12,clause_pause=.06);sf.write(f,a,sr)
  duration=len(a)/sr;timeline.append(dict(start=round(cursor,4),end=round(cursor+duration,4),text=text));pieces.append(a);cursor+=duration
  pause=.18 if i<len(texts)-1 else .7;pieces.append(np.zeros(round(pause*sr),dtype=np.float32));cursor+=pause
  print(label,i,round(duration,2),flush=True)
 out=np.concatenate(pieces);sf.write(r/f'public/audio/{label}.wav',out,sr)
 (r/f'timeline-{label}.json').write_text(json.dumps(dict(duration=len(out)/sr,voice=voice,scenes=timeline),ensure_ascii=False,indent=2))
