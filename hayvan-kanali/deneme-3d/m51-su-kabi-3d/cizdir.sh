#!/bin/bash
# Tam kalite çizim: kaldığı yerden sürer (var olan kareyi atlar), düşen işçiyi yeniden başlatır.
S=/tmp/claude-0/s/300773791732/scratchpad; C=${C:-$S/m51/film}; B=${B:-100}; mkdir -p $C; cd "$(dirname "$0")"
N=$(python3 -c 'import json,math;print(math.ceil((json.load(open("zaman.json"))[-1]-1.15)*30))')
for t in 1 2 3 4; do
  find $C -name '*.png' -size -${MIN:-20}k -delete
  for k in 0 1 2 3; do OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 $S/bv/bin/python film.py $C "([*range(0,$N,4)]+[*range(2,$N,4)]+[*range(1,$N,2)])[$k::4]" $B ${O:-6} >>$C-$k.txt 2>&1 & done; wait
  [ $(ls $C | wc -l) -ge $N ] && break
done; echo BITTI $(ls $C | wc -l)/$N > $C-bitti.txt
