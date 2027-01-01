#!/bin/bash
# on.sh "kare kare ..." boy% sütun → pano.png
S=/tmp/claude-0/s/300773791732/scratchpad;cd "$(dirname "$0")";W=$S/koro/zirt2;O=$W/on;mkdir -p $O;rm -f $O/k*.png;L="[$(echo $1|tr ' ' ',')]"
for k in 0 1 2 3;do OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 110 $S/bv/bin/python film.py $O "$L[$k::4]" ${2:-30} 4 >$W/f$k.txt 2>&1 & done;wait;grep -h -E "Error|line [0-9]" $W/f?.txt|sort|uniq -c|head;grep -h KARE $W/f?.txt|tail -4
ffmpeg -nostdin -v error -y -pattern_type glob -i "$O/k*.png" -vf "tile=${3:-4}x${4:-1}:padding=4" -frames:v 1 $W/pano.png
