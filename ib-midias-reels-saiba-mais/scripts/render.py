from pathlib import Path
import sys,json,subprocess
r=Path(__file__).resolve().parents[1];spec=json.loads((r/'edit.json').read_text());w2=Path(sys.argv[1]);w3=Path(sys.argv[2]);dest=Path(sys.argv[3]);dest.parent.mkdir(parents=True,exist_ok=True);f=[];labels=[];i=0
for ci,clip in enumerate(spec['clips']):
 vi,ai=ci*2,ci*2+1;segs=clip['segments'];count=len(segs)
 f.append(f'[{vi}:v]setsar=1,split={count}'+''.join(f'[s{i+j}]' for j in range(count)))
 f.append(f'[{ai}:a]highpass=f=75,afftdn=nf=-45:nr=5:tn=1,acompressor=threshold=0.1:ratio=2:attack=15:release=180,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000,aformat=channel_layouts=stereo,asplit={count}'+''.join(f'[as{i+j}]' for j in range(count)))
 for s in segs:
  a,b=s['start'],s['end'];dur=b-a
  f.append(f'[s{i}]trim=start_frame={round(a*30)}:end_frame={round(b*30)},setpts=PTS-STARTPTS[v{i}]')
  f.append(f'[as{i}]atrim=start={a}:end={b},asetpts=PTS-STARTPTS,afade=t=in:d=0.006,afade=t=out:st={dur-.006}:d=0.006[a{i}]')
  labels.append(f'[v{i}][a{i}]');i+=1
f.append(''.join(labels)+f'concat=n={len(labels)}:v=1:a=1[vc][ac]')
f.append(f"[vc]ass=filename={r/'captions.ass'}:fontsdir={r/'public/fonts'}[v]")
f.append('[ac]alimiter=limit=0.891:level=0:latency=1[a]')
(r/'render-filter.txt').write_text(';\n'.join(f))
cmd=['ffmpeg','-hide_banner','-y','-filter_complex_threads','1']
for n,w in [(2,w2),(3,w3)]:cmd+=['-f','rawvideo','-pixel_format','yuv420p','-video_size','1080x1920','-framerate','30','-i',str(w/f'stable-{n}.yuv'),'-threads','2','-i',str(w/f'proxy-{n}.mkv')]
cmd+=['-filter_complex_script',str(r/'render-filter.txt'),'-map','[v]','-map','[a]','-map_metadata','-1','-c:v','libx264','-preset','fast','-crf','18','-maxrate','6M','-bufsize','12M','-threads','4','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-progress','/tmp/ib-reels-demo-final-progress.txt',str(dest)]
subprocess.run(cmd,check=True)
