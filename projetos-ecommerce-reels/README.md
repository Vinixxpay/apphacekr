# Demonstrações de e-commerce — Stories / Reels

Montagem única dos arquivos IMG_2545.MOV e IMG_2546.MOV, nessa ordem, fornecidos pelo usuário via Drive. O primeiro take apresenta o projeto de moda finalizado; o segundo apresenta o projeto da Kollinas em desenvolvimento e termina com a chamada para contato.

Edição simples: cortes em pausas e remoção do silêncio final, mantendo as explicações, a velocidade natural e o enquadramento original. Sem zooms artificiais, trilha, vinheta ou elementos que cubram as demonstrações. Duração nominal de 59,433 s.

Legendas brancas em Open Sans Regular, com contorno e sombra discretos, posicionadas sobre a região do teclado, acima da área inferior dos botões. Grupos de leitura curtos e entradas suaves. Grafia de Kollinas, e-commerce, TikTok Shop e Shopee revisada; alguns apoios de fala foram omitidos das legendas para reduzir flashes de texto, permanecendo no áudio.

Áudio original: filtro de graves, redução leve de ruído, compressão e normalização, com volume consistente entre os takes. Não usa voz sintética nem altera a velocidade da fala.

## Exportar

Coloque os originais em uma pasta local privada. Requer FFmpeg com libass/libx264 e Python com Pillow. A fonte acompanha sua licença. Os cortes e a transcrição revisada já estão incluídos.

```bash
python projetos-ecommerce-reels/scripts/captions.py
python projetos-ecommerce-reels/scripts/render.py \
  /caminho/para/os/originais \
  entregas/projetos-ecommerce/projetos-ecommerce-reels.mp4
```

A pasta de entrada precisa conter `IMG_2545.MOV` e `IMG_2546.MOV`. `prepare.py` documenta a preparação inicial a partir das transcrições de trabalho; não é necessário executá-lo para exportar novamente.

Saída: MP4, H.264 + AAC estéreo 48 kHz, 1080 × 1920, 30 fps, BT.709, yuv420p e faststart. Os arquivos originais de 4K e seus metadados privados não são publicados.
