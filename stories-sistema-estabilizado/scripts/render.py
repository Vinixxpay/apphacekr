from pathlib import Path
import json,sys,subprocess,os
root=Path(__file__).resolve().parents[1];n=int(sys.argv[1]);work=Path(sys.argv[2]);dest=Path(sys.argv[3]);r=root/f'clip-{n}';e=json.loads((r/'edit.json').read_text());segs=e['segments'];dest.mkdir(parents=True,exist_ok=True);f=[]
f.append(f"[0:v]setsar=1,split={len(segs)}"+''.join(f'[s{i}]' for i in range(len(segs))))
for i,s in enumerate(segs):
 a,b=s['start'],s['end'];d=b-a
 f.append(f'[s{i}]trim=start_frame={round(a*30)}:end_frame={round(b*30)},setpts=PTS-STARTPTS[v{i}]')
 f.append(f'[1:a]atrim=start={a}:end={b},asetpts=PTS-STARTPTS,afade=t=in:d=0.006,afade=t=out:st={d-.006}:d=0.006,aformat=sample_rates=48000:channel_layouts=stereo[a{i}]')
f.append(''.join(f'[v{i}][a{i}]' for i in range(len(segs)))+f'concat=n={len(segs)}:v=1:a=1[vc][ac]')
f.append(f"[vc]ass=filename={r/'captions.ass'}:fontsdir={root/'public/fonts'}[v]")
f.append('[ac]highpass=f=75,afftdn=nf=-45:nr=5:tn=1,acompressor=threshold=0.1:ratio=2:attack=15:release=180,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000[a]')
(r/'render-filter.txt').write_text(';\n'.join(f));env=os.environ.copy();env['OMP_NUM_THREADS']='2'
subprocess.run(['ffmpeg','-hide_banner','-y','-filter_complex_threads','1','-threads','2','-f','rawvideo','-pixel_format','yuv420p','-video_size','1080x1920','-framerate','30','-i',str(work/f'stable-{n}.yuv'),'-i',str(work/f'proxy-{n}.mkv'),'-filter_complex_script',str(r/'render-filter.txt'),'-map','[v]','-map','[a]','-map_metadata','-1','-c:v','libx264','-preset','fast','-crf','18','-maxrate','6M','-bufsize','12M','-threads','2','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-progress',f'/tmp/stories-dez01-render-{n}-progress.txt',str(dest/e['export'])],check=True,env=env)
