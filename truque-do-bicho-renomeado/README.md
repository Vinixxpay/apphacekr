# Truque do Bicho — atualização da marca visual

Atualização do vídeo com laterais azuis, animais com aparência 3D e demonstração central. Substitui os títulos das duas artes laterais por TRUQUE DO BICHO e sobrepõe rótulos rastreados ao nome na área de membros e no curso. As abas do navegador recebem uma faixa com a nova marca.

Mantém a duração de 64,166667 segundos, 1920 × 1256 e 30 fps. O áudio AAC é copiado sem recodificação. A captura do sistema permanece como base; as alterações são gráficas e não modificam o aplicativo real.

`tracks.json` registra posições estimadas a cada 0,25 segundo. A posição do curso é vinculada à posição do cabeçalho da área de membros para evitar falsos rastreamentos quando a mão encobre a tela. `tracks-detected.json` mantém as detecções antes desse ajuste.

## Exportar

Requer Python com Pillow e FFmpeg com libass/libx264.

```bash
python truque-do-bicho-renomeado/scripts/headers.py
python truque-do-bicho-renomeado/scripts/labels.py
python truque-do-bicho-renomeado/scripts/render.py entregas/bichos-laterais-azul/mansao-jb-azul-animais-3d.mp4 entregas/truque-do-bicho-renomeado/truque-do-bicho-animais-3d.mp4
```
