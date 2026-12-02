#!/usr/bin/env bash
# Exporta al estándar de redes verticales y mide el volumen.
#   bash exportar.sh video_mudo.mp4 mezcla.wav salida.mp4 [color_hex_fin=F4F1EA]
# - H.264 high@4.1, CRF 18, yuv420p, bt709 (rango tv), 30 fps, 1080x1920
# - AAC 192k, 48 kHz estéreo, +faststart
# - Audio a −16 LUFS integrado (loudnorm de 2 pasadas) con pico real ≤ −1 dBTP
# - Fundido final de 0,9 s (video al color de fondo, audio a silencio)
set -euo pipefail
V="$1"; A="$2"; OUT="$3"; BG="${4:-F4F1EA}"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
FS=$(python3 -c "print(max(0,$D-0.9))")
M=$(ffmpeg -hide_banner -nostats -i "$A" -af "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$M" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
LN="loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true"
ffmpeg -hide_banner -loglevel error -y -i "$V" -i "$A" \
  -vf "scale=1080:1920:flags=lanczos,fps=30,fade=t=out:st=$FS:d=0.9:color=0x$BG,format=yuv420p" \
  -af "$LN,aresample=48000,afade=t=out:st=$FS:d=0.9" -ac 2 \
  -c:v libx264 -preset slow -crf 18 -profile:v high -level 4.1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest "$OUT"
echo "listo: $OUT"
ffmpeg -hide_banner -nostats -i "$OUT" -af "ebur128=peak=true" -f null - 2>&1 | grep -A12 "Summary" | grep -E "I:|Peak:" || true
