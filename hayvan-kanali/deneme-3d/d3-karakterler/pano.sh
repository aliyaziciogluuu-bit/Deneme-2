#!/bin/bash
# pano.sh boy% örnek → üç karakter yan yana
S=/tmp/claude-0/s/300773791732/scratchpad;cd "$(dirname "$0")";mkdir -p $S/krk
for n in cay uzayli nine;do OMP_NUM_THREADS=2 timeout 110 $S/bv/bin/python ciz.py $S/krk/$n.png $n ${1:-50} ${2:-8} >$S/krk/$n.txt 2>&1 || grep -hE "Error|line [0-9]" $S/krk/$n.txt|tail -3 & done;wait
ffmpeg -nostdin -v error -y -i $S/krk/cay.png -i $S/krk/uzayli.png -i $S/krk/nine.png -filter_complex hstack=3 $S/krk/pano.png
