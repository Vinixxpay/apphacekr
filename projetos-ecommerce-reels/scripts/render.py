from pathlib import Path
import json,subprocess,sys
r=Path(__file__).resolve().parents[1];src=Path(sys.argv[1]);dest=Path(sys.argv[2]);dest.parent.mkdir(parents=True,exist_ok=True);e=json.loads((r/'edit.json').read_text());segments=e['segments'];f=[]
for idx,n in enumerate([2545,2546]):
 items=[(i,s) for i,s in enumerate(segments) if s['source']==n]
 f.append(f'[{idx}:v]fps=30,scale=1080:1920:flags=lanczos,setsar=1,split={len(items)}'+''.join(f'[s{i}]' for i,s in items))
 for i,s in items:
  a,b=s['start'],s['end'];dur=b-a
  f.append(f'[s{i}]trim=start_frame={round(a*30)}:end_frame={round(b*30)},setpts=PTS-STARTPTS[v{i}]')
  f.append(f'[{idx}:a]atrim=start={a}:end={b},asetpts=PTS-STARTPTS,afade=t=in:d=0.006,afade=t=out:st={dur-.006}:d=0.006,aformat=sample_rates=48000:channel_layouts=stereo[a{i}]')
f.append(''.join(f'[v{i}][a{i}]' for i in range(len(segments)))+f'concat=n={len(segments)}:v=1:a=1[vc][ac]')
f.append(f"[vc]ass=filename={r/'captions.ass'}:fontsdir={r/'public/fonts'}[v]")
f.append('[ac]highpass=f=75,afftdn=nf=-40:nr=4:tn=1,acompressor=threshold=0.1:ratio=2:attack=15:release=180,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000[a]')
(r/'render-filter.txt').write_text(';\n'.join(f))
cmd=['ffmpeg','-hide_banner','-y','-filter_complex_threads','1','-threads','4','-i',str(src/'IMG_2545.MOV'),'-threads','4','-i',str(src/'IMG_2546.MOV'),'-filter_complex_script',str(r/'render-filter.txt'),'-map','[v]','-map','[a]','-map_metadata','-1','-c:v','libx264','-preset','fast','-crf','20','-maxrate','6M','-bufsize','12M','-threads','4','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-progress','/tmp/projetos-ecommerce-progress.txt',str(dest)]
subprocess.run(cmd,check=True)
