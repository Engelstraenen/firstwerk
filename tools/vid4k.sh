#!/bin/zsh
# 4K-Master assets-roh/video/4k/<n>.mp4 -> neu/assets/video/<n>.mp4 (3840, Desktop) + <n>-m.mp4 (1920, Handy)
# Aufruf: tools/vid4k.sh f1 scroll | tools/vid4k.sh f2 loop
# scroll = ALL-INTRA (-g 1): jedes Bild eigenständig. Mit Keyframe-Abstand 6 + B-Bildern zeigte Chrome (Mac, Hardware-Decoder)
# beim schnellen Spulen in 4K Blockfehler/Geisterbilder (Eugen 27.11.2026).
cd "${0:A:h}/.."
n=$1; src=assets-roh/video/4k/$n.mp4; out=neu/assets/video/$n
if [[ "$2" == loop ]]; then g=30; q=22; qm=23; else g=1; q=25; qm=24; fi
ffmpeg -v error -y -i $src -an -r 30 -vf "unsharp=5:5:${SHARP:-0.5}" -c:v libx264 -preset slow -crf ${CRF:-$q} -g $g -keyint_min 1 -pix_fmt yuv420p -movflags +faststart $out.mp4
ffmpeg -v error -y -i $src -an -r 30 -vf "scale=1920:-2:flags=lanczos,unsharp=5:5:${SHARP:-0.5}" -c:v libx264 -preset slow -crf $qm -g $g -keyint_min 1 -pix_fmt yuv420p -movflags +faststart $out-m.mp4
rm -f $out-720.mp4
ls -la $out.mp4 $out-m.mp4 | awk '{print $5, $9}'
