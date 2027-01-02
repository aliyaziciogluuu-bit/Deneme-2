#!/bin/bash
# cek.sh stil "kareler" boy örnek klasör
P=/tmp/claude-0/s/300773791732/scratchpad/bv/bin/python;SP=/tmp/claude-0/s/929839556212/scratchpad;cd "$(dirname "$0")";mkdir -p $5
for k in $(seq 0 $((${6:-4}-1)));do OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 $P film.py $5 "($2)[$k::${6:-4}]" $3 $4 $1 $SP/kafalar.npz $SP/insan.npz >$5.$k.txt 2>&1 & done;wait;grep -h -B3 Error $5.?.txt|head -20
