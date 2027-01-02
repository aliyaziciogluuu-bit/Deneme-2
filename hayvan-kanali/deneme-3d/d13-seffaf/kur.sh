#!/bin/bash
# Çizim aracını kurar: S=çalışma klasörü. Chimera (MIT, github.com/jamesondh/chimera-vocal-synth, 15fe6d2), gövde CC0.
set -e; K=$(cd $(dirname $0); pwd); cd $S; [ -d rig3 ] || { git clone -q https://github.com/jamesondh/chimera-vocal-synth rig3; git -C rig3 checkout -q 15fe6d2; }
cd rig3; bun install; rustup target add wasm32-unknown-unknown; CARGO_TARGET_DIR=$S/wt cargo build -q -p chimera-wasm --release --target wasm32-unknown-unknown; cp $S/wt/wasm32-unknown-unknown/release/chimera_wasm.wasm src/wasm/chimera.wasm
cp $K/{koro,kisiler,sahne}.ts src/; cp $K/koro.html .; mkdir -p public/koro; echo "sonra: python ses.py \$S/rig3/public/koro ; rig3 içinde vite --port 5199 ; G=1080 yap.sh (yap.sh içindeki R=\$S)"
