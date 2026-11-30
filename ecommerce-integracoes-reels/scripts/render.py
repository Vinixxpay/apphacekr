from pathlib import Path
import json,subprocess,sys
r=Path(__file__).resolve().parents[1];source=Path(sys.argv[1]);out=Path(sys.argv[2]);out.parent.mkdir(parents=True,exist_ok=True);e=json.loads((r/'edit.json').read_text());segments=e['segments'];f=[]
f.append(f'[0:v]fps=30,scale=1080:1920:flags=lanczos,setsar=1,split={len(segments)}'+''.join(f'[s{i}]' for i in range(len(segments))))
for i,s in enumerate(segments):
 a,b=s['start'],s['end'];d=b-a
 f.append(f'[s{i}]trim=start_frame={round(a*30)}:end_frame={round(b*30)},setpts=PTS-STARTPTS[v{i}]')
 f.append(f'[0:a]atrim=start={a}:end={b},asetpts=PTS-STARTPTS,afade=t=in:d=0.006,afade=t=out:st={d-.006}:d=0.006,aformat=sample_rates=48000:channel_layouts=stereo[a{i}]')
f.append(''.join(f'[v{i}][a{i}]' for i in range(len(segments)))+f'concat=n={len(segments)}:v=1:a=1[vc][ac]')
f.append(f"[vc]ass=filename={r/'captions.ass'}:fontsdir={r/'public/fonts'}[v]")
f.append('[ac]highpass=f=75,afftdn=nf=-42:nr=5:tn=1,acompressor=threshold=0.1:ratio=2:attack=15:release=180,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000[a]')
(r/'render-filter.txt').write_text(';\n'.join(f))
subprocess.run(['ffmpeg','-hide_banner','-y','-filter_complex_threads','1','-threads','4','-i',str(source),'-filter_complex_script',str(r/'render-filter.txt'),'-map','[v]','-map','[a]','-map_metadata','-1','-c:v','libx264','-preset','fast','-crf','20','-maxrate','6M','-bufsize','12M','-threads','4','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-progress','/tmp/ecommerce-integracoes-progress.txt',str(out)],check=True)
