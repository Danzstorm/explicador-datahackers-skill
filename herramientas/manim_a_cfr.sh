#!/usr/bin/env bash
# Recodifica un clip de ManimGX a 30 fps constantes y con la duración EXACTA de la escena.
#   bash manim_a_cfr.sh Escena.mp4 salida.mp4 DURACION_SEGUNDOS
# Por qué: `manimgx render` deja cuadros variables y pierde la cola quieta (verificado: un clip de
# 3,5 s salía de 2,93 s al pasarlo por `fps=30`). tpad repite el último cuadro y -t corta a la duración pedida.
set -euo pipefail
ffmpeg -hide_banner -loglevel error -y -i "$1" -vf "fps=30,tpad=stop_mode=clone:stop_duration=3" -t "$3" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -an -movflags +faststart "$2"
echo "$2: $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$2") s"
