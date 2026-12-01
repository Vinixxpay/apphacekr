# iB Mídias — demonstração e encerramento para Reels

Reels único que começa diretamente na demonstração do sistema e termina com o apresentador convidando o público a comentar “eu quero”. A introdução “Mais um diazão finalizado” não faz parte desta versão.

Abertura com o gancho “Sua loja precisa de um sistema próprio?”, inserido sobre o espaço livre acima da tela do computador. Identidade em azul #0131CD, branco #FFFFFF e detalhes verde-lima #B9FC01. Legendas de traço regular em cartões discretos com destaque de palavras-chave, assinatura iB Mídias em texto e chamada “COMENTE / EU QUERO” no encerramento. Os títulos não cobrem o rosto nem as informações centrais da demonstração.

A demonstração reutiliza os cortes revisados de IMG_2581.MOV: a primeira tentativa da apresentação da Kollinas foi retirada e a segunda tentativa completa permaneceu. O encerramento usa IMG_2584.MOV, com pausas e silêncio inicial/final encurtados. Duração nominal: 73,633 s. Fonte, rosto, ambientes e voz originais preservados; sem voz sintética, trilha adicionada ou novas promessas de resultado.

## Imagem e áudio

Estabilização em duas passagens com libvidstab, seguida de intermediário sem compressão para preservar os quadros antes dos cortes e evitar artefatos por reuso de memória. Compensação de borda fixa em cada gravação. Os intermediários são temporários e não estão publicados.

Voz tratada e normalizada separadamente por gravação para volume consistente. Concatenação por filtros com áudio decodificado, evitando os saltos de timestamps que podem ocorrer ao concatenar AAC diretamente.

Exportação: MP4 H.264 + AAC estéreo a 48 kHz, 1080 × 1920, 30 fps, BT.709, yuv420p e faststart.

## Reexportar

Requer FFmpeg com libvidstab, libass e libx264 e Python com Pillow. Os originais não estão incluídos. Execute da raiz do repositório, substituindo os caminhos privados:

```bash
python ib-midias-reels-demo-final/scripts/make_proxy.py 2 /caminho/IMG_2581.MOV /tmp/ib-work
python ib-midias-reels-demo-final/scripts/make_proxy.py 3 /caminho/IMG_2584.MOV /tmp/ib-work
python ib-midias-reels-demo-final/scripts/stabilize.py 2 /tmp/ib-work
python ib-midias-reels-demo-final/scripts/stabilize.py 3 /tmp/ib-work
python ib-midias-reels-demo-final/scripts/captions.py
python ib-midias-reels-demo-final/scripts/render.py /tmp/ib-work /tmp/ib-work entregas/ib-midias-reels-completo/ib-midias-demonstracao-e-final.mp4
```

`edit.json` contém a ordem dos trechos, os cortes e os tempos do gancho e do CTA. `captions-reviewed.json` contém as legendas revisadas; `captions-layout.json` registra os tamanhos usados. `prepare.py` documenta a preparação inicial a partir dos dados de trabalho e do projeto anterior, não sendo necessário para reexportar.

Fontes Open Sans Regular e Inter ExtraBold com licenças em `public/licenses`. A assinatura é textual; nenhum símbolo de marca foi inventado.
