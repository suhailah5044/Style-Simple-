#!/bin/bash
# Render 10 versi (beza hook). Output: ../video/BarrelPantGrey_V{n}.mp4
set -e
for v in 1 2 3 4 5 6 7 8 9 10; do
  python3 cut.py $v && python3 build.py
  npx hyperframes render . -q delivery --video-frame-format png -o out_v$v.mp4
  ffmpeg -v error -y -i out_v$v.mp4 -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart ../video/BarrelPantGrey_V$v.mp4
  echo "V$v done"
done
