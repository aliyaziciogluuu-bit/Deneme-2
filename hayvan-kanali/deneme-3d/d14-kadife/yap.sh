#!/bin/bash
# tam video: 1056 kare, çekim sınırlarında parçalanır. ./yap.sh [genişlik]
R=/tmp/claude-0/s/929839556212/scratchpad; cd $(dirname $0); rm -rf $R/kv; mkdir -p $R/kv
P="0 62;62 124;124 186;186 248;248 326;326 381;381 466;466 497;497 559;559 621;621 667;667 698;698 776;776 823;823 885;885 932;932 994;994 1056"
echo "$P" | tr ';' '\n' | xargs -P 4 -L 1 sh -c 'node cek.mjs '$R'/kv "Array.from({length:$1-$0},(_,i)=>i+$0)" '${1:-1080}' || echo HATA $0'
