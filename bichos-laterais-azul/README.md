# Demonstração com laterais azuis e animais 3D

Vídeo de 64,17 segundos. A demonstração central e a sequência da gravação são preservadas. As laterais foram refeitas em azul, branco e verde-lima #B9FC01, mantendo o nome MANSÃO JB e o conteúdo principal da referência.

Tigre, leão e águia são ilustrações com aparência 3D geradas para esta edição. As figuras alternam a cada 16 segundos, com flutuação suave e dissoluções. Não são modelos 3D articulados.

A voz recebeu uma alteração de −0,6 semitom com preservação de formantes e velocidade, filtro de graves abaixo de 65 Hz e normalização de volume. O resultado é exportado em MP4 H.264 + AAC, 30 fps, 1920 × 1256, mantendo a proporção da referência.

## Reproduzir

Requisitos: Python com Pillow e FFmpeg com libx264 e rubberband.

```bash
python bichos-laterais-azul/scripts/panels.py
python bichos-laterais-azul/scripts/render.py /caminho/original.mp4 entregas/bichos-laterais-azul/mansao-jb-azul-animais-3d.mp4
```

O original privado não está incluído. As imagens e a fonte usadas na composição estão em `public/`.
