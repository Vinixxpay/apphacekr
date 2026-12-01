# Stories — introdução e demonstração estabilizadas

Dois vídeos para publicar em sequência:

- Introdução: IMG_2580.MOV, editada para 13,17 s.
- Sistema: IMG_2581.MOV, editado para 58,70 s.

Formato 9:16, 1080 × 1920 a 30 fps, H.264 + AAC estéreo a 48 kHz, faststart. Os originais são gravações 4K e não estão publicados.

## Edição

Na demonstração foi retirada a primeira tentativa da apresentação da loja Kollinas, junto com o anúncio redundante que a precedia. A segunda tentativa, iniciada perto de 48 s no original, foi mantida com a explicação completa. Também foram encurtadas pausas e o silêncio final. Permanecem o motivo dos 50%, as funcionalidades do sistema, o contexto de que o novo projeto ainda é um escopo inicial e as integrações de marketing, TikTok Shop e Shopee.

A introdução mantém a fala completa, com pausas mais curtas. Os cortes exatos e tempos por palavra constam em `clip-1/edit.json`, `clip-2/edit.json` e respectivas transcrições revisadas.

## Estabilização

Análise de movimento em duas passagens com libvidstab, sobre imagens já normalizadas para Full HD e 30 fps. Suavização de 20 quadros, interpolação bicúbica, limite de deslocamento de 35 pixels e rotação de 0,018 radianos. A ampliação de compensação é fixa durante cada vídeo: aproximadamente 4,27% na introdução e 1,81% na demonstração. Não há zoom automático variando durante a fala. Os quadros estabilizados são materializados em um intermediário sem compressão antes dos cortes para impedir artefatos por reuso de memória entre os filtros.

A estabilização reduz o movimento da câmera e preserva os movimentos naturais da pessoa. Não é usada deformação facial nem reconstrução artificial do sistema mostrado. A nitidez continua limitada pela gravação original nos momentos de desfoque ou movimento.

## Legendas e áudio

Open Sans Regular branca, sem caixas, com contorno e sombra discretos. A legenda fica abaixo do rosto na introdução e sobre a área do teclado/trackpad na demonstração, respeitando o rodapé dos Stories. Grafia revisada de Kollinas, e-commerce, remarketing, TikTok Shop e Shopee. Alguns apoios de fala são omitidos das legendas, permanecendo no áudio quando naturais.

Voz original em velocidade natural, com redução leve de ruído e normalização de volume. Sem trilha, efeitos sonoros ou vinheta adicionados.

## Exportar novamente

Requer FFmpeg com libvidstab, libass e libx264, além de Python com Pillow. A fonte acompanha a licença em `public/fonts`. Execute da raiz do repositório, substituindo os caminhos privados dos originais:

```bash
python stories-sistema-estabilizado/scripts/make_proxy.py 1 /caminho/IMG_2580.MOV /tmp/stories-work
python stories-sistema-estabilizado/scripts/make_proxy.py 2 /caminho/IMG_2581.MOV /tmp/stories-work
python stories-sistema-estabilizado/scripts/captions.py stories-sistema-estabilizado/clip-1 entregas/stories-sistema/story-1-introducao-legendas.srt
python stories-sistema-estabilizado/scripts/captions.py stories-sistema-estabilizado/clip-2 entregas/stories-sistema/story-2-sistema-legendas.srt
python stories-sistema-estabilizado/scripts/stabilize.py 1 /tmp/stories-work
python stories-sistema-estabilizado/scripts/stabilize.py 2 /tmp/stories-work
python stories-sistema-estabilizado/scripts/render.py 1 /tmp/stories-work entregas/stories-sistema
python stories-sistema-estabilizado/scripts/render.py 2 /tmp/stories-work entregas/stories-sistema
```

`prepare.py` documenta a preparação inicial a partir das transcrições de trabalho e não é necessário para reexportar. Os dados de movimento já foram incluídos em `motion`.
