#!/bin/bash
# Render 5 versi (beza hook pembuka). Output: ../video/BarrelPant_V{n}.mp4
set -e
for v in 1 2 3 4 5; do
  python3 cut.py $v && python3 build.py $v
  npx hyperframes render . -q delivery --video-frame-format png -o out_v$v.mp4
  ffmpeg -v error -y -i out_v$v.mp4 -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart ../video/BarrelPant_V$v.mp4
  echo "V$v done"
done
