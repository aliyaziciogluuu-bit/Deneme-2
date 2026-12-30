#!/bin/bash
# Tam kalite çizim: kaldığı yerden sürer (var olan kareyi atlar), düşen işçiyi yeniden başlatır.
S=/tmp/claude-0/s/300773791732/scratchpad; C=$S/film; mkdir -p $C; cd "$(dirname "$0")"
N=$(python3 -c "import json,math;print(math.ceil(json.load(open('zaman.json'))[-1]*30))")
for t in 1 2 3 4; do
  find $C -name '*.png' -size -20k -delete
  for k in 0 1 2 3; do OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 $S/bv/bin/python film.py $C "[*range(0,$N)][$k::4]" 100 6 >>$S/film$k.txt 2>&1 & done; wait
  [ $(ls $C | wc -l) -ge $N ] && break
done; echo BITTI $(ls $C | wc -l)/$N > $S/film_bitti.txt
