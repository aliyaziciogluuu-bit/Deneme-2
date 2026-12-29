"""Fotoğrafa derinlik hareketi (29.12.2026, kanal sahibi onayı): öndeki hayvan ile arka plan farklı hızda kayar.
Hayvan oynatılmaz, yalnız kamera hareketi eklenir. Ücretsiz; Depth Anything V2 (küçük) işlemcide çalışır.

  python paralaks.py 20-kurt ad1 ad2 ...   # NN/derinlik/ad.png (16 bit) üretir; dosya varsa video.py ve kurgu_kur.py kullanır
Bozulan fotoğrafın derinlik/ad.png dosyası silinirse eski düz yakınlaşmaya döner.
"""
import pathlib, sys, urllib.request, zlib
import cv2
import numpy as np
from PIL import Image

KAYMA = 26       # px: öne/arkaya en çok sapma (1920 genişlikte, tek yön)
ESNEME = .22     # izin verilen en büyük yerel uzama
YAKIN = 1.045    # kenardan boşluk görünmesin diye iç yakınlaştırma
MODEL = pathlib.Path.home() / "modeller" / "derinlik.onnx"
ADRES = "https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx"
_IZGARA = {}


def oku(yol):
    d = cv2.imread(str(yol), cv2.IMREAD_UNCHANGED)
    return None if d is None else d.astype(np.float32) / 65535


def yon(ad):
    return 1 if zlib.crc32(ad.encode()) % 2 else -1


def kare(g, d, kutu, p, yn=1, G=1920, Y=1080):
    """g: PIL görsel, d: 0-1 derinlik (1 = yakın), kutu: kaynak kesit, p: 0-1 ilerleme."""
    x0, y0, x1, y1 = kutu
    K = 1.1
    bg, by = round(G * K), round(Y * K)
    buyuk = np.asarray(g.resize((bg, by), Image.BICUBIC, box=kutu))
    if (G, Y) not in _IZGARA:
        yy, xx = np.mgrid[0:Y, 0:G].astype(np.float32)
        _IZGARA[(G, Y)] = ((xx - G / 2) / YAKIN + G / 2, (yy - Y / 2) / YAKIN + Y / 2)
    X, V = _IZGARA[(G, Y)]
    dh, dw = d.shape
    M = np.float32([[dw / g.width * (x1 - x0) / G, 0, x0 * dw / g.width], [0, dh / g.height * (y1 - y0) / Y, y0 * dh / g.height]])
    dd = cv2.warpAffine(d, M, (G, Y), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    f = dd - .5
    u = (p * 2 - 1) * yn
    mx = X + 2 * KAYMA * u * f - (X - G / 2) * .03 * f * p
    my = V - (V - Y / 2) * .03 * f * p
    return Image.fromarray(cv2.remap(buyuk, mx * K, my * K, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))


def uret(klasor, adlar):
    import onnxruntime as ort
    if not MODEL.exists():
        MODEL.parent.mkdir(exist_ok=True); urllib.request.urlretrieve(ADRES, MODEL)
    o = ort.InferenceSession(str(MODEL), providers=["CPUExecutionProvider"])
    (klasor / "derinlik").mkdir(exist_ok=True)
    for ad in adlar:
        g = Image.open(klasor / "gorseller" / f"{ad}.jpg").convert("RGB")
        s = 770 / max(g.size)
        w, h = (max(14, round(v * s / 14) * 14) for v in g.size)
        x = (np.asarray(g.resize((w, h), Image.BICUBIC), np.float32) / 255 - [.485, .456, .406]) / [.229, .224, .225]
        d = o.run(None, {o.get_inputs()[0].name: x.transpose(2, 0, 1)[None].astype(np.float32)})[0][0]
        a, b = np.percentile(d, 2), np.percentile(d, 98)
        d = np.clip((d - a) / max(b - a, 1e-6), 0, 1).astype(np.float32)
        d = cv2.GaussianBlur(cv2.dilate(d, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))), (0, 0), 12)
        # Esneme sınırı: kenarda en çok ESNEME kadar uzama; aşan fotoğrafta hareket kısılır (yoksa burun ve kulak yırtılıyor)
        gx, gy = np.gradient(d, axis=1), np.gradient(d, axis=0)
        en = min(w, h * 16 / 9)  # en geniş kadrajın harita genişliği
        egim = float(np.percentile(np.hypot(gx, gy), 99.9)) * 2 * KAYMA * en / 1920
        k = min(1.0, ESNEME / max(egim, 1e-6))
        d = .5 + (d - .5) * k
        cv2.imwrite(str(klasor / "derinlik" / f"{ad}.png"), (d * 65535).astype(np.uint16))
        print("derinlik:", ad, "güç %.2f" % k)


if __name__ == "__main__":
    uret(pathlib.Path(__file__).parent / sys.argv[1], sys.argv[2:])
