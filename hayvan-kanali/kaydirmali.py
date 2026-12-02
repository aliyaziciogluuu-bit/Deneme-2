"""Instagram kaydırmalı gönderi (carousel) üretici (2 Aralık 2026).

<klasör>/kaydirmali.json:
  {"sayfalar": [{"gorsel": "k1a", "baslik": "KENE ISIRSA\\nFARK EDER MİSİN?", "metin": "...", "odak": 0.4}, ...],
   "alt_not": "Kaynak: CDC"}
Görseller <klasör>/gorseller/<ad>.jpg; "gorsel": null → koyu düz zemin.
Çıktı: <klasör>/kaydirmali/01.jpg ... (1080x1350, Instagram 4:5). Metinler yalnız onaylı senaryodan alınır.

Kullanım:  python3 kaydirmali.py deneme-3d/z3-kene
"""
import json
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

KOK = pathlib.Path(__file__).parent
G, Y = 1080, 1350
KALIN = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
NORMAL = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
SARI = (255, 214, 0)


def font(yol, boy):
    try:
        return ImageFont.truetype(yol, boy)
    except OSError:
        return ImageFont.truetype(KALIN, boy)


def sar(ciz, metin, f, genislik):
    satirlar = []
    for paragraf in metin.split("\n"):
        kelime, satir = paragraf.split(), ""
        for k in kelime:
            dene = (satir + " " + k).strip()
            if ciz.textlength(dene, font=f) <= genislik:
                satir = dene
            else:
                satirlar.append(satir)
                satir = k
        satirlar.append(satir)
    return satirlar


def zemin(klasor, ad, odak):
    if not ad:
        return Image.new("RGB", (G, Y), (14, 22, 38))
    im = Image.open(klasor / "gorseller" / f"{ad}.jpg").convert("RGB")
    o = G / im.width
    im = im.resize((G, round(im.height * o)), Image.LANCZOS)
    ust = max(0, min(im.height - Y, round(im.height * odak - Y / 2)))
    return im.crop((0, ust, G, ust + Y))


def sayfa(klasor, s, no, toplam, alt_not):
    im = zemin(klasor, s.get("gorsel"), s.get("odak", 0.45))
    # üstte ve altta okunurluk için koyu geçiş
    kat = Image.new("L", (1, Y))
    for y in range(Y):
        u = max(0, 1 - y / 520) * 210
        a = max(0, (y - (Y - 640)) / 640) * 235
        kat.putpixel((0, y), int(max(u, a)))
    karart = Image.new("RGB", (G, Y), (0, 0, 0))
    im = Image.composite(karart, im, kat.resize((G, Y)))
    ciz = ImageDraw.Draw(im)
    fb, fm, fk = font(KALIN, 92), font(NORMAL, 46), font(NORMAL, 30)
    y = 70
    for i, satir in enumerate(sar(ciz, s["baslik"], fb, G - 120)):
        renk = SARI if i == len(sar(ciz, s["baslik"], fb, G - 120)) - 1 else (255, 255, 255)
        ciz.text((G // 2, y), satir, font=fb, fill=renk, anchor="ma", stroke_width=6, stroke_fill=(0, 0, 0))
        y += 104
    if s.get("metin"):
        satirlar = sar(ciz, s["metin"], fm, G - 140)
        y = 360 if not s.get("gorsel") else Y - 110 - len(satirlar) * 60
        if not s.get("gorsel"):
            fm = font(NORMAL, 54)
            satirlar = sar(ciz, s["metin"], fm, G - 140)
        for satir in satirlar:
            ciz.text((70, y), satir, font=fm, fill=SARI if satir.isupper() or satir.startswith("KAYDET") else (255, 255, 255),
                     stroke_width=3, stroke_fill=(0, 0, 0))
            y += 60 if s.get("gorsel") else 72
    ciz.text((G - 50, Y - 55), f"{no}/{toplam}", font=fk, fill=(220, 220, 220), anchor="rs")
    if no == toplam and alt_not:
        ciz.text((50, Y - 55), alt_not, font=fk, fill=(200, 200, 200), anchor="ls")
    if no == 1:
        ciz.text((G - 50, Y - 110), "KAYDIR →", font=font(KALIN, 44), fill=SARI, anchor="rs",
                 stroke_width=4, stroke_fill=(0, 0, 0))
    return im


def uret(klasor):
    d = json.loads((klasor / "kaydirmali.json").read_text(encoding="utf-8"))
    cikti = klasor / "kaydirmali"
    cikti.mkdir(exist_ok=True)
    n = len(d["sayfalar"])
    for i, s in enumerate(d["sayfalar"], 1):
        sayfa(klasor, s, i, n, d.get("alt_not", "")).save(cikti / f"{i:02d}.jpg", quality=92)
    print(f"{n} sayfa → {cikti}")


if __name__ == "__main__":
    uret(KOK / sys.argv[1])
