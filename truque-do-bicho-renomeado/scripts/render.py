from pathlib import Path
import subprocess,sys
r=Path(__file__).resolve().parents[1];src=Path(sys.argv[1]);out=Path(sys.argv[2]);out.parent.mkdir(parents=True,exist_ok=True)
filters=f"[1:v]loop=loop=-1:size=1:start=0,setpts=N/(30*TB),scale=1920:1256[headers];[0:v][headers]overlay=0:0,ass='{r/'renomeacao.ass'}':fontsdir='{r/'public'}',format=yuv420p[v]"
cmd=['ffmpeg','-hide_banner','-y','-filter_complex_threads','2','-i',str(src),'-framerate','30','-i',str(r/'public/cabecalhos.png'),'-filter_complex',filters,'-map','[v]','-map','0:a:0','-t','64.166667','-c:v','libx264','-preset','veryfast','-crf','19','-maxrate','7M','-bufsize','14M','-threads','4','-c:a','copy','-map_metadata','-1','-movflags','+faststart',str(out)]
subprocess.run(cmd,check=True)
