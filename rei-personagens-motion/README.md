# Duas alternativas em motion narrado

Variações com uma mulher fictícia e um senhor fictício, ilustrações fotográficas geradas para este projeto. Mantêm o roteiro da referência e a demonstração do sistema na segunda parte. O material depois do anúncio, que mostra um cachorro, foi excluído.

**Estas versões usam imagens com movimentos de câmera e narração. Não têm sincronia labial, gestos reproduzidos nem substituição quadro a quadro da atriz original.**

Voz feminina brasileira Kokoro pf_dora e voz masculina brasileira Kokoro pm_alex. As falas são sintetizadas sem imitar a identidade da voz original. O roteiro foi transcrito da gravação, com correções ortográficas nos textos, sem adicionar resultados ou depoimentos. A reprodução do roteiro não verifica as alegações da referência.

Entrega: 1080 × 1920, 30 fps, MP4 H.264 + AAC. Cada versão dura aproximadamente 40 segundos. Legendas brancas com contorno escuro. Na segunda parte, o recorte superior do vídeo de referência preserva a demonstração; a nova personagem permanece na parte inferior.

## Renderização

Requer Python, NumPy, SoundFile, kokoro_onnx, onnxruntime e FFmpeg com libass/libx264. Os modelos de voz locais usados estão em `../motion-alto-valor/work/models/`.

```bash
python rei-personagens-motion/scripts/voice.py
python rei-personagens-motion/scripts/render.py /caminho/referencia.mp4 entregas/rei-personagens-motion
```

As imagens novas, vozes finais, legendas e linhas do tempo estão neste projeto. O vídeo de referência não está incluído. Os WAV de cada frase são arquivos intermediários regeneráveis.
