from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,subprocess,re,hashlib
import numpy as np
from PIL import Image,ImageDraw,ImageOps
r=Path(__file__).resolve().parents[1];src=r/'out/truque_do_bixo_3d.mp4';work=r/'work/verification';work.mkdir(parents=True,exist_ok=True)
p=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(src)]));v=next(s for s in p['streams'] if s['codec_type']=='video');a=next(s for s in p['streams'] if s['codec_type']=='audio');duration=float(p['format']['duration'])
assert 55<=duration<=65;assert (v['width'],v['height'])==(1080,1920);assert v['codec_name']=='h264' and a['codec_name']=='aac';assert v['r_frame_rate']=='30/1';assert int(v['nb_frames'])==1800
with (work/'decode-audio.log').open('w') as f:subprocess.run(['ffmpeg','-hide_banner','-threads','1','-i',str(src),'-af','ebur128=peak=true','-f','null','-'],stdout=f,stderr=f,check=True)
log=(work/'decode-audio.log').read_text();lufs=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',log)[-1]);peak=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',log)[-1]);assert peak<=.1
# Compare decoded final speech/music with the exact source mix to detect accidental AV offsets.
def get_audio(p):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-vn','-map','0:a:0','-ar','16000','-ac','1','-f','f32le','-']),dtype=np.float32)
x=get_audio(src);y=get_audio(r/'public/audio/mix.wav');n=min(len(x),len(y));correlation=float(np.corrcoef(x[:n],y[:n])[0,1]);assert correlation>.97,correlation
# Review frames are extracted from the final encoded MP4, not from an intermediate scene.
ts=[2.4,8.4,13.1,17.8,25.3,30,35.8,40.5,45.3,49,55,59]
def frame(pair):
 i,t=pair;target=work/f'frame-{i:02d}.png';subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-threads','1','-i',str(src),'-frames:v','1','-threads','1','-y',str(target)],check=True);return target
with ThreadPoolExecutor(max_workers=3) as pool:frames=list(pool.map(frame,enumerate(ts)))
contact=Image.new('RGB',(1080,1512),'#080e0b');draw=ImageDraw.Draw(contact)
for i,(t,pth) in enumerate(zip(ts,frames)):
 x=i%4*270;y=i//4*504;contact.paste(Image.open(pth).resize((270,480)),(x,y+24));draw.text((x+5,y+5),f'{t:.1f}s',fill='white')
contact.save(r/'REVISAO-DO-VIDEO.jpg',quality=93)
def ocr_card(im,col,row,key):
 x=219+col*330;y=623+row*95;crop=im.crop((x+24,y+8,x+290,y+76)).convert('L');crop=ImageOps.invert(crop.point(lambda v:255 if v>145 else 0));target=work/f'ocr-{key}.png';crop.save(target)
 out=subprocess.check_output(['tesseract',str(target),'stdout','--psm','7','-c','tessedit_char_whitelist=0123456789'],stderr=subprocess.DEVNULL,text=True);return re.sub(r'\D','',out)
img=Image.open(frames[3]);tiger=[ocr_card(img,i%2,i//2,f'tiger{i}') for i in range(4)]
img=Image.open(frames[5]);lion=[ocr_card(img,i%2,i//2,f'lion{i}') for i in range(8)]
assert tiger==['3285','0786','5487','9188'],tiger
assert all(len(n)==4 and n[-2:] in ['61','62','63','64'] for n in lion),lion
checks=json.loads((r/'data/checks.json').read_text());report=dict(durationSeconds=duration,width=v['width'],height=v['height'],fps=30,frames=int(v['nb_frames']),videoCodec=v['codec_name'],audioCodec=a['codec_name'],audioSampleRate=int(a['sample_rate']),integratedLUFS=lufs,truePeakDBFS=peak,sourceMixCorrelation=correlation,fullDecode='passed',tigerListReadFromFinalVideo=tiger,lionListReadFromFinalVideo=lion,scriptChecks=checks,renderEngine='Remotion + Three.js',nativeInterfaceResolution=[1080,1920],internal3DResolution=[720,1280],mainPoseRate=15,foregroundHandsAndGraphicsRate=30,sha256=hashlib.sha256(src.read_bytes()).hexdigest())
(r/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False,indent=2))
