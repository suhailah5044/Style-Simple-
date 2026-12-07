#!/bin/bash
# render semua variant, 2 serentak, kemudian mampat <100MB ke ../video
cd "$(dirname "$0")"
OUT=../video
r(){ v=$1; (cd build/$v && npx hyperframes render . -q delivery --video-frame-format png -o raw.mp4 >/dev/null 2>&1) && ffmpeg -nostdin -v error -y -i build/$v/raw.mp4 -c:v libx264 -crf 19 -preset slow -pix_fmt yuv420p -c:a copy -movflags +faststart $OUT/FlowerBracelet_${v}_FINAL.mp4 && rm build/$v/raw.mp4 && echo "DONE $v" || echo "FAIL $v"; }
export -f r; export OUT
printf '%s\n' ${@:-V3 V4 V5 V6 V7 V8 V9 V10 V11 V12} | xargs -P 2 -I{} bash -c 'r {}'
echo ALLDONE
