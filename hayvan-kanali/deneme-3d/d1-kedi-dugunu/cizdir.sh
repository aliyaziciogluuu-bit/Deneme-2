#!/bin/bash
# bütün kareler, 4 işçi (720x1280 çizilir, 1080x1920'ye büyütülür) → video.mp4
S=/tmp/claude-0/s/300773791732/scratchpad;cd "$(dirname "$0")";O=$S/koro/kare;mkdir -p $O
for k in 0 1 2 3;do OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 $S/bv/bin/python film.py $O "list(range(384))[$k::4]" 67 4 >$S/koro/c$k.txt 2>&1 & done;wait
grep -h -E "Error" $S/koro/c?.txt;n=$(ls $O|wc -l);echo kare $n;[ $n -eq 384 ]||exit 1
ffmpeg -nostdin -v error -y -framerate 30 -i $O/k%04d.png -i ses.wav -vf "scale=1080:1920:flags=lanczos,unsharp=5:5:.4" -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -profile:v high -c:a aac -b:a 192k -shortest -movflags +faststart video.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt,duration -of csv=p=0 video.mp4;ffmpeg -nostdin -v error -i video.mp4 -f null - && echo COZULDU
