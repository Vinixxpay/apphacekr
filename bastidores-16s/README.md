# iB Mídias — bastidores de trabalho em 16 segundos

Montagem vertical de sete planos da gravação VID_20261211_085621.mp4. Prioriza celular, digitação e análise das telas, sem a chegada à cadeira, o desligamento da câmera ou gestos de mexer no cabelo.

Full HD 1080 × 1920, 30 fps, H.264. O original não contém áudio. A versão principal inclui instrumental sintetizado original a 120 BPM; a alternativa não contém trilha, para adicionar música no Instagram. Não foi inventada uma fala ou uma confirmação de envio de áudio.

Os intervalos, velocidades e enquadramentos estáticos estão em `edit.json`. O original privado não está incluído.

## Renderizar

Requisitos: FFmpeg com libx264, Python, NumPy e SoundFile.

```bash
python bastidores-16s/scripts/music.py
python bastidores-16s/scripts/render.py /caminho/original.mp4 /tmp/bastidores-16s entregas/bastidores-16s
```
