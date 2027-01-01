#!/bin/bash
# Şamata Tayfa araçları: yeni kapta bir kez çalıştır (arka planda, ~5-10 dk). Betikler bu sabit yolu kullanıyor.
set -e
S=/tmp/claude-0/s/300773791732/scratchpad; mkdir -p $S/koro/zirt/ch $S/koro/zirt2 $S/koro/zirt3 $S/koro/kimlik $S/koro/insan; cd $S
( [ -x bv/bin/python ] || { python3 -m venv bv && bv/bin/pip install -q bpy==5.3.1 numpy pillow scipy scikit-image; }; bv/bin/python -c "import bpy;print('blender',bpy.app.version_string)" ) &
( [ -x $HOME/melo_venv/bin/python ] || { python3 -m venv $HOME/melo_venv && $HOME/melo_venv/bin/pip install -q "setuptools<81" numpy scipy soundfile pyworld praat-parselmouth faster-whisper pillow opencv-python-headless; }; $HOME/melo_venv/bin/python -c "import pyworld,parselmouth,faster_whisper;print('ses araçları tamam')" ) &
( [ -x chim/release/chimera ] || { rm -rf chim_src; git clone -q https://github.com/jamesondh/chimera-vocal-synth chim_src && cd chim_src && git checkout -q 15fe6d2 && CARGO_TARGET_DIR=$S/chim cargo build --release -q; }; ls -la $S/chim/release/chimera ) &
wait
fc-list | grep -qi "Inter-ExtraBold.otf" && echo "yazı tipi tamam" || echo "EKSİK: /usr/share/fonts/opentype/inter/Inter-ExtraBold.otf (apt install fonts-inter)"
