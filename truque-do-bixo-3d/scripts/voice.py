from pathlib import Path
import os,json,subprocess,numpy as np,soundfile as sf,onnxruntime as ort
import kokoro_onnx
r=Path(__file__).resolve().parents[1];work=Path(os.environ.get('TRUQUE_WORK_DIR',str(r/'work/voice')));work.mkdir(parents=True,exist_ok=True);models=r/'work/models'
if not (models/'kokoro.onnx').exists():models=r.parent/'motion-alto-valor/work/models'
def session(p):
 s=ort.SessionOptions();s.intra_op_num_threads=2;s.inter_op_num_threads=1;return ort.InferenceSession(p,s,providers=['CPUExecutionProvider'])
kokoro_onnx.create_session=session;k=kokoro_onnx.Kokoro(str(models/'kokoro.onnx'),str(models/'voices.bin'))
script=json.loads((r/'data/script.json').read_text());sr=24000;tracks={a:np.zeros(60*sr,dtype=np.float32) for a in ['tiger','lion']}
for i,u in enumerate(script['utterances']):
 p=work/f'{i:02d}.wav';voice='pm_alex' if u['actor']=='tiger' else 'pm_santa';speed=1.03 if u['actor']=='tiger' else .98
 if p.exists():a,sr=sf.read(p,dtype='float32')
 else:a,sr=k.create(u['text'],voice=voice,speed=speed,lang='pt-br',sentence_pause=.16,clause_pause=.07);sf.write(p,a,sr)
 dur=len(a)/sr
 if dur>u['window']:
  ratio=dur/u['window'];assert ratio<1.5,(i,ratio);q=work/f'{i:02d}-fit.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',str(p),'-af',f'atempo={ratio}','-ar',str(sr),str(q)],check=True);a,sr=sf.read(q,dtype='float32');dur=len(a)/sr
 if i==0:a=a*.80
 at=round(u['start']*sr);tracks[u['actor']][at:at+len(a)]+=a;u.update(end=round(u['start']+dur,5),voice=voice,audioDuration=dur);print(i,u['actor'],round(dur,2),u['text'],flush=True)
for actor,a in tracks.items():sf.write(r/f'public/audio/{actor}.wav',a,sr)
voice=tracks['tiger']+tracks['lion'];sf.write(r/'public/audio/dialogue.wav',voice,sr)
subprocess.run(['ffmpeg','-v','error','-y','-i',str(r/'public/audio/dialogue.wav'),'-af','loudnorm=I=-17:TP=-2:LRA=9,aresample=48000','-ac','1',str(r/'public/audio/narracao-normalizada.wav')],check=True)
# Frame-by-frame jaw energy, with a short attack and release, follows the actual speech waveform.
rig={}
for actor,a in tracks.items():
 values=[]
 for frame in range(1800):
  mid=round((frame/30)*sr);seg=a[max(0,mid-300):min(len(a),mid+500)];v=float(np.sqrt(np.mean(seg*seg))) if len(seg) else 0;values.append(v)
 peak=max(np.percentile([v for v in values if v>.001],85),.02);raw=np.clip(np.asarray(values)/peak,0,1);raw=np.where(raw<.07,0,raw);smooth=[];last=0
 for v in raw:
  last=.72*v+.28*last if v>last else .50*v+.50*last;smooth.append(round(float(last),4))
 rig[actor]=smooth
(r/'data/timeline.json').write_text(json.dumps(script,ensure_ascii=False,indent=2)+'\n');(r/'data/jaw.json').write_text(json.dumps(rig,separators=(',',':')))
# Original low-volume instrumental, suspense first, a warmer rhythmic bed after the reveal.
rate=48000;t=np.arange(60*rate)/rate;bed=np.zeros_like(t);rng=np.random.default_rng(212)
for f in [65.406,98,130.813]:bed+=.008*np.sin(2*np.pi*f*t)*(.6+.4*np.sin(2*np.pi*.11*t))
for beat in range(120):
 at=beat*.5
 if at<7:
  if beat%4:continue
  m=(t>=at)&(t<at+.35);u=t[m]-at;bed[m]+=.022*np.sin(2*np.pi*(46*u+.6*(1-np.exp(-u*35))))*np.exp(-u*17)
 else:
  m=(t>=at)&(t<at+.3);u=t[m]-at;root=[130.813,103.826,155.563,116.541][int((at-7)//4)%4];bed[m]+=.012*np.sin(2*np.pi*root*2*u)*np.exp(-u*12)
  if beat%2==0:bed[m]+=.022*np.sin(2*np.pi*(54*u+.9*(1-np.exp(-u*35))))*np.exp(-u*21)
  else:bed[m]+=.006*rng.normal(0,1,len(u))*np.exp(-u*45)
# Discreet touch and confirmation sounds, far below speech.
for at in [16.4,24.2,28.4,35.1,39.8,44.3]:
 m=(t>=at)&(t<at+.065);u=t[m]-at;bed[m]+=.016*np.sin(2*np.pi*850*u)*np.exp(-u*75)
for at in [7,39.9]:
 m=(t>=at)&(t<at+.4);u=t[m]-at;bed[m]+=.015*(np.sin(2*np.pi*784*u)+.4*np.sin(2*np.pi*1175*u))*np.exp(-u*10)
bed*=np.minimum(1,t/.4)*np.minimum(1,(60-t)/.8);sf.write(r/'public/audio/trilha-efeitos.wav',bed,rate)
subprocess.run(['ffmpeg','-v','error','-y','-i',str(r/'public/audio/dialogue.wav'),'-i',str(r/'public/audio/trilha-efeitos.wav'),'-filter_complex','[0:a]loudnorm=I=-17:TP=-2:LRA=9,aresample=48000[v];[v][1:a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95:level=false[a]','-map','[a]','-ar','48000','-ac','2',str(r/'public/audio/mix.wav')],check=True)
