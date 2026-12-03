"""Görselin üst/alt (ve yan) siyah bantlarını bulur, kalan alanı ortadan 9:16'ya kırpıp 768x1344'e büyütür (3 Ara 2026).
Kullanım: python3 bant_kirp.py girdi.jpg [çıktı.jpg]"""
import sys
import numpy as np
from PIL import Image
g = sys.argv[1]; c = sys.argv[2] if len(sys.argv) > 2 else g
im = Image.open(g).convert("RGB"); a = np.asarray(im).astype(int).sum(2)
satir = np.where(a.mean(1) > 30)[0]; sutun = np.where(a.mean(0) > 30)[0]
y0, y1, x0, x1 = satir[0], satir[-1] + 1, sutun[0], sutun[-1] + 1
w, h = x1 - x0, y1 - y0
if w / h > 9 / 16:
    yw = round(h * 9 / 16); x0 += (w - yw) // 2; x1 = x0 + yw
else:
    yh = round(w * 16 / 9); y0 += (h - yh) // 2; y1 = y0 + yh
im.crop((x0, y0, x1, y1)).resize((768, 1344), Image.LANCZOS).save(c, quality=93)
print(f"{g}: kırpıldı ({x0},{y0})-({x1},{y1})")
