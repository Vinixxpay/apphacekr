from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,json,sys
r=Path(__file__).resolve().parents[1];source=Path(sys.argv[1]);work=Path(sys.argv[2]);dest=Path(sys.argv[3]);work.mkdir(parents=True,exist_ok=True);dest.mkdir(parents=True,exist_ok=True);e=json.loads((r/'edit.json').read_text())
def render(s):
 x,y,w,h=s['crop'];d=s['duration'];speed=s['speed'];out=work/f"shot-{s['index']:02d}.mp4"
 vf=f"setpts=(PTS-STARTPTS)/{speed:.10f},fps=30,crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1,eq=contrast=1.025:saturation=1.035,unsharp=3:3:0.15:3:3:0,tpad=stop_mode=clone:stop_duration=0.15"
 cmd=['ffmpeg','-hide_banner','-y','-filter_threads','1','-ss',str(s['sourceStart']),'-threads','1','-i',str(source),'-t',str(d),'-vf',vf,'-an','-frames:v',str(s['frames']),'-c:v','libx264','-preset','fast','-crf','19','-maxrate','6M','-bufsize','12M','-threads','2','-pix_fmt','yuv420p','-r','30','-map_metadata','-1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-video_track_timescale','15360',str(out)]
 with (work/f"shot-{s['index']:02d}.log").open('w') as log:subprocess.run(cmd,stdout=log,stderr=log,check=True)
 print('SHOT READY',s['index'],flush=True);return out
with ThreadPoolExecutor(max_workers=3) as pool:parts=list(pool.map(render,e['shots']))
lst=work/'concat.txt';lst.write_text('\n'.join("file '"+str(p)+"'" for p in parts)+'\n')
subprocess.run(['ffmpeg','-hide_banner','-y','-f','concat','-safe','0','-i',str(lst),'-i',str(r/'public/trilha-original-120bpm.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-af','loudnorm=I=-18:TP=-1.5:LRA=9,aresample=48000','-c:a','aac','-b:a','192k','-ar','48000','-t','30','-map_metadata','-1','-movflags','+faststart',str(dest/'ib-midias-bastidores-30s.mp4')],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',str(dest/'ib-midias-bastidores-30s.mp4'),'-map','0:v:0','-c:v','copy','-an','-movflags','+faststart',str(dest/'ib-midias-bastidores-30s-sem-trilha.mp4')],check=True)
