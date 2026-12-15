# Truque do Bixo — comercial 3D de 60 segundos

Projeto editável em React/Remotion e Three.js, com os dois mascotes originais modelados em Blender. Exportação final: 1080 × 1920, 30 fps, MP4 H.264 + AAC, português brasileiro.

## Abrir e exportar

Com Node.js e Chromium instalados:

```bash
npm install --cache ./work/npm-cache
npm run studio
npm run check
npm run preview
npm run render
```

O render está configurado para o Chromium em `/usr/bin/chromium`, com WebGL por software. Ajuste `browserExecutable` em `scripts/render.mjs` para outro sistema. O vídeo final sai em `out/truque_do_bixo_3d.mp4`; a prévia tem os 10 segundos iniciais. O arquivo `.blend` abre no Blender 4.3 ou mais recente.

## Editar

- `data/script.json`: falas exatas e janelas de cada fala.
- `data/timeline.json`: vozes e tempos reais dos clipes narrados.
- `data/words.json`: palavras com tempos para legendas e visemas.
- `data/jaw.json`: envelope de abertura da mandíbula por personagem, 30 amostras por segundo.
- `src/Scene3D.jsx`: câmera, luzes, olhos, boca, braços e mãos; animação determinística por quadro.
- `src/Phone.jsx` e `src/ui.js`: interface vetorial de demonstração, botões, números, confirmação e mensagem do WhatsApp.
- `src/Main.jsx`: cenografia, legendas, vinheta da abertura e encerramento.
- `mascotes-editaveis.blend`: geometria, materiais e controles nomeados dos dois mascotes.
- `scripts/model.py`: reconstrói os modelos e exporta `public/mascotes.glb`.

A boca é animada em 3D usando a energia do áudio e visemas estimados a partir das palavras alinhadas. Olhos e mãos também são objetos 3D animados. O arquivo Blender contém os modelos, seus controles e keyframes de boca, olhos, braços, câmera e luz. A animação do comercial completo, incluindo a interface e as mãos em primeiro plano, está no código React/Three.js. Para refazer os keyframes no Blender após mudar o áudio, execute `blender -b --python scripts/bake.py`.

## Voz e trilha

As vozes brasileiras são sintetizadas com Kokoro: `pm_alex` para o Tigre e `pm_santa` para o Leão. A abertura do Tigre fica mais baixa para o tom de confidência. As trilhas e os efeitos são sintetizados originalmente para este projeto, sem músicas ou amostras de terceiros. Os WAV finais já estão incluídos para editar e exportar sem instalar o sintetizador. `mix.wav` é a mixagem usada no MP4; `narracao-normalizada.wav` e `trilha-efeitos.wav` separam voz e música/efeitos. `tiger.wav` e `lion.wav` mantêm as falas individuais em suas posições na linha do tempo. Para ajustar o balanço, troque a camada `Audio` de `mix.wav` em `src/Main.jsx` por duas camadas de voz e trilha, com os volumes desejados.

Para recriar as vozes após alterar as falas:

```bash
bash scripts/setup-voice.sh
npm run check
npm run render
```

O procedimento opcional baixa os modelos Kokoro v1.0. O alinhamento usa Faster Whisper. Requer FFmpeg e Python 3. Os pesos dos modelos não estão incluídos no pacote.

## Interface e revisão

Não havia código do gerador real no projeto. A interface é uma demonstração gráfica dos controles pedidos; o WhatsApp é uma prévia visual de mensagem, sem envio externo. Os números são strings de quatro dígitos, preservando `0786`. As listas do Leão usam apenas finais 61, 62, 63 e 64. A tela começa sem seleção e gera a primeira lista com o toque em Tigre.

A abertura mantém a fala solicitada e é identificada como cena fictícia. O encerramento inclui: “Gera combinações. Não prevê resultados.”. As verificações funcionais estão em `npm run check`; a revisão visual e a verificação do MP4 estão registradas em `verification.json` após a exportação.

A atuação principal usa poses a cada dois quadros, como animação em duplas; interface, mãos em primeiro plano e legendas são atualizadas a 30 fps.

O visor 3D usa resolução interna de 720 × 1280 para renderização por software. Interface, legendas e composição final são renderizadas em 1080 × 1920. Com GPU disponível, altere `setSize` em `src/Scene3D.jsx` para 1080 × 1920.

Após exportar, a conferência do arquivo e a criação do pacote podem ser feitas com:

```bash
.venv/bin/python scripts/verify.py
python3 scripts/package.py
```

A conferência usa FFmpeg, Pillow, NumPy e Tesseract para ler diretamente do MP4 os quatro números iniciais e os finais do grupo Leão, além de verificar resolução, duração, áudio e decodificação completa.
