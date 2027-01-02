#!/bin/bash
# tüm kareleri 4 parçada çizer, birleştirir. yap.sh GENİŞLİK ÇIKTI
R=/tmp/claude-0/s/929839556212/scratchpad; cd $(dirname $0); rm -rf $R/kf; i=0
for a in "0 39" "39 78" "78 105" "105 132" "132 167"; do set -- $a $1 $2; W=${G:-720}; node cek.mjs $R/kf "Array.from({length:$2-$1},(_,i)=>i+$1)" $W > $R/kf_$1.log 2>&1 & done; wait; cat $R/kf_*.log
ffmpeg -y -loglevel error -framerate 30 -i $R/kf/k%04d.png -i $R/rig3/public/koro/ses.wav -vf scale=1080:1920:flags=lanczos,format=yuv420p -c:v libx264 -crf 21 -preset fast -c:a aac -b:a 192k -t 5.567 -movflags +faststart deneme.mp4
