#!/bin/zsh
# 720P-Filme -> 4K (3840x2160) mit Real-ESRGAN x2plus auf der Apple-GPU (gemeinsamer Ordner ~/Library/Caches/video-upscale).
# Aufruf: tools/upscale4k.sh fv1   (assets-roh/video/<n>-720.mp4 -> assets-roh/video/4k/<n>.mp4). Vorher: pgrep -f upscale_vid.py muss leer sein.
cd "${0:A:h}/.."
C=~/Library/Caches/video-upscale
mkdir -p assets-roh/video/4k
for n in "$@"; do
  echo "== $n $(date +%H:%M)"
  $C/venv/bin/python $C/upscale_vid.py --gewichte $C/RealESRGAN_x2plus.pth --in assets-roh/video/$n-720.mp4 --out assets-roh/video/4k/$n.mp4 --breite 3840 || exit 1
done
echo "ALLE FERTIG $(date +%H:%M)"
