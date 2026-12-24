#!/bin/bash
# Yeni oturumda bir kez: Whisper'lı Python ortamı (seslendirme + son kontrol için)
V=${MELO_VENV:-$HOME/melo_venv}
[ -x $V/bin/python ] || { python3 -m venv $V && $V/bin/pip install -q faster-whisper numpy pillow soundfile; }
echo "hazır: $V"
