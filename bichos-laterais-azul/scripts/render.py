from pathlib import Path
import subprocess,sys,json
r=Path(__file__).resolve().parents[1];src=Path(sys.argv[1]);dest=Path(sys.argv[2]);dest.parent.mkdir(parents=True,exist_ok=True)
preview='--preview' in sys.argv
filters=['[0:v]fps=30,setsar=1[base]','[1:v]loop=loop=-1:size=1:start=0,setpts=N/(30*TB)[bg]','[base][bg]overlay=0:0:format=auto[panels]','[2:v]loop=loop=-1:size=1:start=0,setpts=N/(30*TB),format=rgba,split=8[s0][s1][s2][s3][s4][s5][s6][s7]']
spec=[(0,190,350,650,180,62,100,0),(350,190,390,650,200,799,100,0),(0,190,350,650,180,62,100,16),(1180,190,356,650,180,810,100,16)]
spec+= [(x,y,w,h,sw,ox,oy,start+32) for x,y,w,h,sw,ox,oy,start in spec]
for i,(x,y,w,h,sw,ox,oy,start) in enumerate(spec):
 filters.append(f"[s{i}]crop={w}:{h}:{x}:{y},scale={sw}:-1,format=rgba,fade=t=in:st={start}:d=0.6:alpha=1,fade=t=out:st={start+15.4}:d=0.6:alpha=1[animal{i}]")
 before='panels' if i==0 else f'v{i-1}'
 filters.append(f"[{before}][animal{i}]overlay=x='{ox}+2*sin(t*0.7+{i%4})':y='{oy}+4*sin(t*1.05+{i%4})':format=auto[v{i}]")
filters.append('[v7]scale=1920:1256:flags=lanczos,format=yuv420p[outv]')
if not preview:filters.append('[0:a]highpass=f=65,rubberband=pitch=0.965936:tempo=1:formant=preserved:pitchq=quality,loudnorm=I=-18:TP=-1.5:LRA=9,apad=whole_dur=64.166667,atrim=duration=64.166667,aresample=48000[outa]')
cmd=['ffmpeg','-hide_banner','-y','-filter_complex_threads','2','-threads','2','-i',str(src),'-framerate','30','-i',str(r/'public/laterais.png'),'-framerate','30','-i',str(r/'public/animais-3d.png'),'-filter_complex',';'.join(filters),'-map','[outv]']
if preview:cmd+=['-ss','3','-frames:v','1','-update','1',str(dest)]
else:cmd+=['-map','[outa]','-t','64.166667','-c:v','libx264','-preset','veryfast','-crf','19','-maxrate','7M','-bufsize','14M','-threads','4','-c:a','aac','-b:a','192k','-movflags','+faststart',str(dest)]
subprocess.run(cmd,check=True)
