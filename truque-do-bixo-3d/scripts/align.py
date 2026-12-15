from pathlib import Path
import os,subprocess,json,re,unicodedata,difflib,numpy as np
r=Path(__file__).resolve().parents[1]
os.environ.setdefault('HF_HOME',str(r/'work/huggingface'));os.environ['HF_HUB_DISABLE_XET']='1'
from faster_whisper import WhisperModel
r=Path(__file__).resolve().parents[1];timeline=json.loads((r/'data/timeline.json').read_text());a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(r/'public/audio/dialogue.wav'),'-ar','16000','-ac','1','-f','f32le','-']),dtype=np.float32)
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3,num_workers=1);ss,_=m.transcribe(a,language='pt',word_timestamps=True,vad_filter=True,beam_size=3,initial_prompt='Truque do Bixo. Tigre. Leão. Milhar, milhares. WhatsApp. Bicheiros.')
words=[]
for s in ss:
 print(round(s.start,2),s.text,flush=True)
 for w in s.words:words.append(dict(text=w.word.strip(),start=w.start,end=w.end))
def key(s):return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode()).replace('bixo','bicho')
allwords=[];report=[]
for i,u in enumerate(timeline['utterances']):
 expected=u['text'].split();found=[w for w in words if w['start']>=u['start']-.3 and w['start']<u['end']+.2];sm=difflib.SequenceMatcher(None,[key(x) for x in expected],[key(w['text']) for w in found],autojunk=False);mapping={}
 for block in sm.get_matching_blocks():
  for j in range(block.size):mapping[block.a+j]=found[block.b+j]
 count=len(expected);anchors=[]
 for j,text in enumerate(expected):
  if j in mapping:st=max(u['start'],mapping[j]['start']);en=min(u['end'],mapping[j]['end'])
  else:
   prev=max([q for q in mapping if q<j],default=-1);nxt=min([q for q in mapping if q>j],default=count);lo=mapping[prev]['end'] if prev>=0 else u['start'];hi=mapping[nxt]['start'] if nxt<count else u['end'];st=lo+(hi-lo)*(j-prev-1)/(nxt-prev);en=lo+(hi-lo)*(j-prev)/(nxt-prev)
  st=round(max(st,u['start']),4);en=round(max(st+.035,min(en,u['end'])),4);allwords.append(dict(text=text,start=st,end=en,actor=u['actor'],utterance=i))
 report.append(dict(utterance=i,matched=len(mapping),expected=count))
(r/'data/words.json').write_text(json.dumps(allwords,ensure_ascii=False,indent=2));(r/'data/alignment-report.json').write_text(json.dumps(report,indent=2));print('ALIGNMENT',report,flush=True)
