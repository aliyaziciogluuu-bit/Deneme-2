"""Paleoz kapak kalıbı, birebir (kanal sahibi 12.12.2026: "Paleoz'un kapağındaki her ayrıntıyı yap").

Paleoz'un 17 kapağından çıkan ayrıntılar (kanal/veri/paleoz_analizi_2026-12-12.md, scratchpad hepsi16.jpg):
  1. Simsiyah fon, siyah-beyaz gravür hayvan; tek renk vurgusu kırmızı göz. Hayvan sağ ~%60'ı doldurur, kenarlardan taşar.
  2. Yazı solda, blok DİKEYDE ORTADA (üstte değil); sol boşluk ~%2,5, blok genişliği ~%40.
  3. İki satır, iki kelime: 1. satır beyaz, 2. satır kırmızı. Her satır AYNI GENİŞLİĞE ölçeklenir
     (kısa kelime büyür: "YOK ETTİĞİMİZ / DEV").
  4. Kapak yazısı başlığı tekrar etmez; soru değil, isim tamlaması ("OKYANUSUN KÂBUSU", "GÖKLERİN DEVİ").
  5. Altında küçük, harf aralıklı, yarı kalın düz yazı imza: "BİR PALEOZ BELGESELİ", orta kelime altın.
  6. Ok, daire, "SEN" yok. Yazının altında hafif koyu gölge.
Kullanım: python3 kapak_paleoz.py <video> <gorsel> <cikti.jpg> "<BEYAZ SATIR>" "<KIRMIZI SATIR>" [--imza "BİR AVLU BELGESELİ"] [--kaydir x]
"""
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

KOK = pathlib.Path(__file__).parent
ANTON = str(KOK / "fontlar" / "Anton-TR.ttf")
DUZ = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
W, H, S = 1280, 720, 3
KIRMIZI, BEYAZ, ALTIN = (234, 30, 30), (255, 255, 255), (236, 172, 52)


def golge(im, xy, metin, font, yay=8, guc=170):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).text(xy, metin, font=font, fill=guc, anchor="ls")
    im.paste((0, 0, 0), mask=m.filter(ImageFilter.GaussianBlur(yay * S)))


def main():
    a = sys.argv[1:]
    imza = "BİR AVLU BELGESELİ"
    if "--imza" in a:
        i = a.index("--imza"); imza = a[i + 1]; del a[i:i + 2]
    bosluk_px = 10
    if "--bosluk" in a:  # satırlar arası boşluk (px); Ş/Ç çengelleri alt satıra değerse artır
        i = a.index("--bosluk"); bosluk_px = int(a[i + 1]); del a[i:i + 2]
    kaydir = 0.0
    if "--kaydir" in a:  # görseli sağa kaydır (0–0,2): hayvan yazının üstüne fazla binerse
        i = a.index("--kaydir"); kaydir = float(a[i + 1]); del a[i:i + 2]
    video, gorsel, cikti, beyaz, kirmizi = a[:5]
    klasor = KOK / video
    im = Image.open(klasor / gorsel).convert("RGB")
    w0, h0 = im.size
    oran = W / H
    if w0 / h0 > oran:
        yeni = int(h0 * oran); im = im.crop(((w0 - yeni) // 2, 0, (w0 - yeni) // 2 + yeni, h0))
    else:
        yeni = int(w0 / oran); im = im.crop((0, (h0 - yeni) // 2, w0, (h0 - yeni) // 2 + yeni))
    im = im.resize((W * S, H * S), Image.LANCZOS)
    if kaydir:
        k = Image.new("RGB", im.size, (0, 0, 0)); k.paste(im, (int(kaydir * W * S), 0)); im = k
    d = ImageDraw.Draw(im)

    hedef_gen = 0.345 * W * S  # her satır bu genişliğe (Paleoz: bloklar eşit genişlikte)
    satirlar = []
    for t, renk in ((beyaz, BEYAZ), (kirmizi, KIRMIZI)):
        f = ImageFont.truetype(ANTON, 100 * S)
        f = ImageFont.truetype(ANTON, max(40 * S, min(int(100 * S * hedef_gen / f.getlength(t)), 205 * S)))
        bb = f.getbbox(t, anchor="ls")
        satirlar.append((t, renk, f, -bb[1]))  # yükseklik (taban çizgisinden üste)
    fi = ImageFont.truetype(DUZ, 25 * S)
    aralik = 2.2 * S
    bosluk = bosluk_px * S
    blok = sum(h for *_, h in satirlar) + bosluk * len(satirlar) + 44 * S
    x = 0.026 * W * S
    y = (H * S - blok) / 2 + 6 * S  # dikeyde ortada
    for t, renk, f, h in satirlar:
        y += h
        golge(im, (x, y), t, f)
        d.text((x, y), t, font=f, fill=renk, anchor="ls")
        y += bosluk
    # imza: harf aralıklı, orta kelime altın
    y += 34 * S
    ix = x + 2 * S
    kel = imza.split()
    for j, k in enumerate(kel):
        renk = ALTIN if j == 1 else BEYAZ
        for c in k:
            golge(im, (ix, y), c, fi, yay=4, guc=140)
            d.text((ix, y), c, font=fi, fill=renk, anchor="ls")
            ix += fi.getlength(c) + aralik
        ix += fi.getlength(" ") + aralik * 2
    son = im.resize((W, H), Image.LANCZOS)
    hedef = klasor / cikti
    son.save(hedef, quality=92)
    son.resize((168, 94), Image.LANCZOS).save(hedef.with_name(hedef.stem + "_telefon.png"))
    print("yazıldı:", hedef)


if __name__ == "__main__":
    main()
