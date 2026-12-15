from pathlib import Path
import zipfile,shutil
r=Path(__file__).resolve().parents[1];delivery=r.parent/'entregas/truque-do-bixo-3d';delivery.mkdir(parents=True,exist_ok=True)
shutil.copy2(r/'out/truque_do_bixo_3d.mp4',delivery/'truque_do_bixo_3d.mp4');shutil.copy2(r/'out/previa-10s.mp4',delivery/'previa-10s.mp4')
if (r/'REVISAO-DO-VIDEO.jpg').exists():shutil.copy2(r/'REVISAO-DO-VIDEO.jpg',delivery/'REVISAO-DO-VIDEO.jpg')
excluded={'node_modules','work','out','.venv','.git'};dest=delivery/'truque_do_bixo_3d_projeto_editavel.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(r.rglob('*')):
  rel=p.relative_to(r)
  if not p.is_file() or excluded.intersection(rel.parts) or p.suffix in ['.blend1','.log'] or p.name=='.DS_Store':continue
  z.write(p,str(Path('truque-do-bixo-3d')/rel))
with zipfile.ZipFile(dest) as z:assert z.testzip() is None;print('PROJECT_FILES',len(z.namelist()))
print('DELIVERY',[(p.name,p.stat().st_size) for p in delivery.iterdir() if p.is_file()])
