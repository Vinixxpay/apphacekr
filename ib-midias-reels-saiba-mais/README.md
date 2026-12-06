# iB Mídias — Reels com chamada Saiba mais

Reels de demonstração do sistema seguido do encerramento com o apresentador. A abertura mantém o gancho “Sua loja precisa de um sistema próprio?” e a identidade azul #0131CD, branca #FFFFFF e verde-lima #B9FC01.

A apresentação da loja Kollinas usa a tomada alternativa mais fluida, do trecho 42,4–45,3 s de IMG_2581.MOV, emendada à explicação completa a partir de 52,767 s. Isso elimina a apresentação hesitante sem sintetizar nem regravar a voz.

No encerramento, o pedido para comentar “eu quero” foi retirado do áudio e das legendas. O vídeo emenda a lista de plataformas à explicação final. A chamada visual foi substituída por “CLIQUE EM / SAIBA MAIS”, visível nos últimos 3,5 segundos. Duração nominal: 69,7 s.

Imagem estabilizada, voz original, cores e estilo de legenda preservados. Os quadros estabilizados são lidos de intermediários sem compressão antes dos cortes para evitar artefatos de memória. Os originais e esses intermediários não estão publicados.

## Exportar novamente

Requer FFmpeg com libvidstab, libass e libx264 e Python com Pillow. Execute da raiz do repositório, substituindo os caminhos privados:

```bash
python ib-midias-reels-saiba-mais/scripts/make_proxy.py 2 /caminho/IMG_2581.MOV /tmp/ib-work
python ib-midias-reels-saiba-mais/scripts/make_proxy.py 3 /caminho/IMG_2584.MOV /tmp/ib-work
python ib-midias-reels-saiba-mais/scripts/stabilize.py 2 /tmp/ib-work
python ib-midias-reels-saiba-mais/scripts/stabilize.py 3 /tmp/ib-work
python ib-midias-reels-saiba-mais/scripts/captions.py
python ib-midias-reels-saiba-mais/scripts/render.py /tmp/ib-work /tmp/ib-work entregas/ib-midias-reels-saiba-mais/ib-midias-reels-saiba-mais.mp4
```

Os cortes e as legendas revisadas já estão prontos. `revise.py` documenta a revisão a partir do projeto anterior, não sendo necessário executá-lo para exportar. `edit.json` registra os intervalos e a chamada visual; `captions-reviewed.json` contém as legendas finais.

MP4 H.264 + AAC estéreo, 1080 × 1920, 30 fps, BT.709, yuv420p e faststart. Fontes Open Sans Regular e Inter ExtraBold com licenças em `public/licenses`.
