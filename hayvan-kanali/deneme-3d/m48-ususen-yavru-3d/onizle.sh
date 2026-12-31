#!/bin/bash
# onizle.sh KLASOR "KARE LİSTESİ" boy örnek
S=/tmp/claude-0/s/300773791732/scratchpad; mkdir -p $1
for k in 0 1 2; do $S/bv/bin/python film.py $1 "($2)[$k::3]" ${3:-24} ${4:-6} >$S/f$k.txt 2>&1 & done; wait; grep -h -E "Error|line " $S/f?.txt | sort | uniq -c | head
