#!/usr/bin/env bash
# Hoja de 24 cuadros (8x3) repartidos por el video, para revisar de un vistazo.  bash hoja_contacto.sh video.mp4 hoja.png
set -euo pipefail
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
ffmpeg -hide_banner -loglevel error -y -i "$1" -vf "fps=24/$D,scale=270:480,tile=8x3" -frames:v 1 "$2"
echo "hoja: $2 (mira también varios cuadros a resolución completa: las miniaturas engañan con el tamaño)"
