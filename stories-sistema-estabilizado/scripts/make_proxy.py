from pathlib import Path
import sys,subprocess,os
root=Path(__file__).resolve().parents[1];n=int(sys.argv[1]);source=Path(sys.argv[2]);work=Path(sys.argv[3]);work.mkdir(parents=True,exist_ok=True);(root/'motion').mkdir(exist_ok=True)
f=f'fps=30,scale=1080:1920:flags=lanczos,setsar=1,vidstabdetect=shakiness=5:accuracy=12:stepsize=12:mincontrast=0.25:result={root/f"motion/clip-{n}.trf"}'
env=os.environ.copy();env['OMP_NUM_THREADS']='2'
subprocess.run(['ffmpeg','-hide_banner','-y','-filter_threads','2','-threads','3','-i',str(source),'-map','0:v:0','-map','0:a:0','-vf',f,'-c:v','libx264','-preset','ultrafast','-crf','18','-threads','2','-c:a','pcm_s16le','-ar','48000','-map_metadata','-1',str(work/f'proxy-{n}.mkv')],check=True,env=env)
