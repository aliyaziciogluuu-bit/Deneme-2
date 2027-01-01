#!/bin/bash
# bütün kareler (4 işçi) + altyazı + ses → video.mp4
S=/tmp/claude-0/s/300773791732/scratchpad;cd "$(dirname "$0")";W=$S/koro/zirt3;O=$W/kare;SON=$(python3 -c "import json;print(json.load(open('olay.json'))['son'])");N=$(python3 -c "print(round($SON*30))");mkdir -p $O
for k in 0 1 2 3;do OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 $S/bv/bin/python film.py $O "list(range($N))[$k::4]" 62 4 >$W/c$k.txt 2>&1 & done;wait
grep -h -E "Error" $W/c?.txt;n=$(ls $O|wc -l);echo kare $n;[ $n -eq $N ]||exit 1
Y=$($S/bv/bin/python yazi.py $W)||exit 1;G="";for i in $(seq 0 $((Y-1)));do G="$G -i $W/y$i.png";done
sed -i "s/1345/1345/" $W/suz.txt;ffmpeg -nostdin -v error -y -framerate 30 -i $O/k%04d.png -i ses.wav $G -filter_complex "$(cat $W/suz.txt)" -map "[v$Y]" -map 1:a -c:v libx264 -crf 19 -maxrate 10M -bufsize 14M -preset fast -g 30 -pix_fmt yuv420p -profile:v high -c:a aac -b:a 192k -t $SON -movflags +faststart video.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt,duration -of csv=p=0 video.mp4;ffmpeg -nostdin -v error -i video.mp4 -f null - && echo COZULDU
