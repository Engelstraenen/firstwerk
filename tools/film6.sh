#!/bin/zsh
# WETTERSEITE V6: Sinkflug-Film 720p -> 4K (Real-ESRGAN x2plus, Apple-GPU) -> web_video (Scroll, all-intra, Desktop + 9:16 Handy).
# Aufruf: tools/film6.sh h1 0.55   (assets-roh/video/v6/h1-720.mp4 -> neu/assets/video/h1-d.mp4, h1-m.mp4, Poster)
# Wartet, bis kein fremder Upscale läuft (strenges pgrep, Masterfile V2.85), nie zwei gleichzeitig.
cd "${0:A:h}/.."
C=~/Library/Caches/video-upscale
n=$1; x=${2:-0.5}
mkdir -p assets-roh/video/v6/4k neu/assets/video
while pgrep -f "python[^ ]* [^ ]*upscale_vid[.]py --gewichte" >/dev/null; do sleep 60; done
fps=$(ffprobe -v error -select_streams v:0 -show_entries stream=avg_frame_rate -of csv=p=0 assets-roh/video/v6/$n-720.mp4)
f=$(python3 -c "a,b='$fps'.split('/');print(round(int(a)/int(b)))")
echo "== $n fps $f $(date +%H:%M)"
$C/venv/bin/python $C/upscale_vid.py --gewichte $C/RealESRGAN_x2plus.pth --in assets-roh/video/v6/$n-720.mp4 \
  --out assets-roh/video/v6/4k/$n.mp4 --breite 3840 --fps $f || exit 1
python3 ~/.claude/tools/web_video.py assets-roh/video/v6/4k/$n.mp4 neu/assets/video --name $n --typ scroll --hoch $x || exit 1
echo "FERTIG $n $(date +%H:%M)"
