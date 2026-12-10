# iB Mídias — bastidores em 30 segundos

Montagem vertical de 11 planos selecionados da gravação original de aproximadamente 7min40. Foram excluídos os momentos de mexer no cabelo e os trechos sem ação. Os cortes alternam enquadramentos estáticos e velocidades entre 1× e 3×.

Entrega: 1080 × 1920, 30 fps, H.264. A gravação original não contém áudio. A versão principal inclui uma trilha instrumental original sintetizada; a alternativa sem trilha permite escolher música no Instagram.

## Reproduzir a edição

Requisitos: FFmpeg com libx264, Python, NumPy e SoundFile.

```bash
python bastidores-30s/scripts/prepare.py
python bastidores-30s/scripts/music.py
python bastidores-30s/scripts/render.py /caminho/original.mp4 /tmp/bastidores-work entregas/bastidores-30s
```

Os intervalos e enquadramentos estão em `edit.json`. O original privado não está incluído.

Verificação: duração de 30 segundos / 900 quadros, decodificação completa e revisão visual dos cortes. Áudio final: −18,2 LUFS, pico verdadeiro −1,2 dBFS.
