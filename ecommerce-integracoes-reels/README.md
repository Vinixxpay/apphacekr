# E-commerce e integrações — edição simples para Reels

Edição da gravação IMG_2550.MOV, fornecida por link do Drive. Vídeo final vertical de aproximadamente 39 segundos, preservando a voz, a velocidade da fala e o enquadramento originais.

Cortes em pausas, apoios repetidos, silêncio final e no trecho pouco fluido sobre o escopo, mantendo o contexto de que o segundo projeto está em desenvolvimento. Preservadas as explicações de e-commerce, marketing, pixel, CRM, plataformas e a chamada final para comentar “eu quero”. `edit.json` registra todos os intervalos usados.

Legendas brancas em Open Sans Regular, sem caixas, com contorno/sombra discretos e grupos de leitura curtos. Grafia de e-commerce, CRM e Kollinas revisada. Alguns apoios de fala são omitidos das legendas, permanecendo no áudio quando naturais.

Áudio original com redução leve de ruído, compressão e volume normalizado. Sem música, voz sintética, zooms adicionados, animações ou vinheta.

## Exportar novamente

Requer FFmpeg com libass/libx264 e Python com Pillow. Fonte e licença incluídas. A transcrição revisada e os cortes já estão prontos; o original de 4K não é publicado.

```bash
python ecommerce-integracoes-reels/scripts/captions.py
python ecommerce-integracoes-reels/scripts/render.py \
  /caminho/IMG_2550.MOV \
  entregas/ecommerce-integracoes/ecommerce-integracoes-reels.mp4
```

`prepare.py` documenta a preparação inicial a partir da transcrição de trabalho e não é necessário para exportar novamente.

MP4, H.264 + AAC estéreo a 48 kHz, 1080 × 1920, 30 fps, BT.709, yuv420p e faststart. Metadados privados do original não são incluídos.
