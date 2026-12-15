from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,json,math,sys,textwrap
r=Path(__file__).resolve().parents[1];src=Path(sys.argv[1]);dest=Path(sys.argv[2]);dest.mkdir(parents=True,exist_ok=True)
def timestamp(t):
 c=round(t*100);return f'{c//360000}:{c//6000%60:02d}:{c//100%60:02d}.{c%100:02d}'
def render(label):
 data=json.loads((r/f'timeline-{label}.json').read_text());duration=math.ceil(data['duration']*30)/30;demoStart=data['scenes'][8]['start'];demoDuration=duration-demoStart
 header='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Montserrat ExtraBold,42,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,3,1,2,90,90,180,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
 events=[]
 for s in data['scenes']:
  text=r'\N'.join(textwrap.wrap(s['text'],width=34));events.append(f"Dialogue: 0,{timestamp(s['start'])},{timestamp(s['end']+.12)},Default,,0,0,0,,{{\\fad(70,70)}}{text}")
 ass=r/f'captions-{label}.ass';ass.write_text(header+'\n'.join(events)+'\n')
 filters=[
  '[1:v]loop=loop=-1:size=1:start=0,setpts=N/(30*TB),split=2[portrait1][portrait2]',
  "[portrait1]zoompan=z='1.015+0.012*sin(on/160)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30[full]",
  "[portrait2]scale=1080:1920,crop=1080:960:0:200,zoompan=z='1.01+0.01*sin(on/145)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x960:fps=30[half]",
  f'[0:v]crop=720:632:0:0,scale=1080:948:flags=lanczos,setpts=(PTS-STARTPTS)*{demoDuration/20.4:.9f}+{demoStart}/TB,fps=30[demo]',
  f"[full][half]overlay=0:960:enable='gte(t,{demoStart})'[person]",
  f"[person][demo]overlay=0:0:enable='gte(t,{demoStart})'[layout]",
  f"[layout]drawbox=x=0:y=948:w=1080:h=12:color=0xD3B45E:t=fill:enable='gte(t,{demoStart})',ass='{ass}':fontsdir='{r/'public'}',setsar=1,format=yuv420p[outv]",
  f'[2:a]loudnorm=I=-17:TP=-1.5:LRA=9,aresample=48000,apad=whole_dur={duration},atrim=duration={duration}[outa]'
 ]
 target=dest/f'rei-variacao-{label}-motion.mp4'
 cmd=['ffmpeg','-hide_banner','-y','-filter_complex_threads','1','-ss','28','-t','20.4','-threads','1','-i',str(src),'-framerate','30','-i',str(r/f'public/{label}.png'),'-i',str(r/f'public/audio/{label}.wav'),'-filter_complex',';'.join(filters),'-map','[outv]','-map','[outa]','-t',str(duration),'-r','30','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','5M','-bufsize','10M','-threads','2','-c:a','aac','-b:a','192k','-movflags','+faststart',str(target)]
 with (dest/f'render-{label}.log').open('w') as log:subprocess.run(cmd,stdout=log,stderr=log,check=True)
 print(label,duration,str(target),flush=True)
with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(render,['mulher','senhor']))
