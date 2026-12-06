from pathlib import Path
import subprocess,sys,os
root=Path(__file__).resolve().parents[1];n=int(sys.argv[1]);work=Path(sys.argv[2]);env=os.environ.copy();env['OMP_NUM_THREADS']='2'
f=f"vidstabtransform=input={root/f'motion/clip-{n}.trf'}:smoothing=20:optzoom=1:maxshift=35:maxangle=0.018:interpol=bicubic:crop=keep,format=yuv420p"
# Write complete frames synchronously before branching the editing timeline.
subprocess.run(['ffmpeg','-hide_banner','-y','-filter_threads','1','-threads','2','-i',str(work/f'proxy-{n}.mkv'),'-vf',f,'-an','-c:v','rawvideo','-threads:v','1','-pix_fmt','yuv420p','-f','rawvideo','-progress',f'/tmp/stories-dez01-stable-{n}-progress.txt',str(work/f'stable-{n}.yuv')],check=True,env=env)
