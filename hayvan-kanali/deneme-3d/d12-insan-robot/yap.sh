#!/bin/bash
# yap.sh stil → denemeN.mp4 (540x960 çizim)
SP=/tmp/claude-0/s/929839556212/scratchpad;cd "$(dirname "$0")";rm -rf $SP/v$1;./cek.sh $1 "list(range(167))" 50 6 $SP/v$1 4;n=$(ls $SP/v$1|wc -l);echo stil $1 kare $n;[ $n -eq 167 ]||exit 1
ffmpeg -nostdin -v error -y -framerate 30 -i $SP/v$1/k%04d.png -i ses5.wav -vf "scale=720:1280:flags=lanczos" -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart deneme$1.mp4 && ffmpeg -nostdin -v error -i deneme$1.mp4 -f null - && echo COZULDU
