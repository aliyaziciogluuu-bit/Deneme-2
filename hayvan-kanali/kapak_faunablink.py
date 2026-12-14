"""FAUNABLINK tarzı ikinci kapak (13.12.2026): koyu fon + dekupe gerçek ayı (Pexels) + küçük gerçek yürüyüşçü (NPS, kamu malı)
+ kırmızı Anton kısa yazı + beyaz alt satır + kırmızı ok. ÜCRETSİZ, YZ görseli yok.
Kullanım: python3 kapak_faunablink.py <video> <ayi_dekupe.png> <insan_dekupe.png> <cikti.jpg> "<KIRMIZI>" "<BEYAZ>"
"""
import math, pathlib, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

KOK = pathlib.Path(__file__).parent
ANTON = str(KOK / "fontlar" / "Anton-TR.ttf")
W, H = 1280, 720
KIRMIZI, BEYAZ = (236, 28, 28), (255, 255, 255)


def kenar_isik(img, renk, r):
    """Dekupenin çevresine ince ışık (koyu fonda ayırır)."""
    a = img.split()[-1].filter(ImageFilter.MaxFilter(r * 2 + 1)).filter(ImageFilter.GaussianBlur(r))
    k = Image.new("RGBA", img.size, renk + (0,)); k.putalpha(a.point(lambda v: int(v * 0.85)))
    return k


def golge(im, xy, metin, font, anchor="lt"):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).text(xy, metin, font=font, fill=230, anchor=anchor)
    im.paste((0, 0, 0), mask=m.filter(ImageFilter.GaussianBlur(12)))


def main():
    video, ayi_p, insan_p, cikti, kirmizi, beyaz = sys.argv[1:7]
    klasor = KOK / video
    # fon: siyah, ayının arkasında koyu sıcak ışık
    im = Image.new("RGB", (W, H), (6, 6, 8))
    isik = Image.new("L", (W, H), 0)
    ImageDraw.Draw(isik).ellipse((560, -80, 1360, 760), fill=120)
    im.paste((70, 40, 22), mask=isik.filter(ImageFilter.GaussianBlur(160)))
    # ayı
    ayi = Image.open(ayi_p).convert("RGBA"); ayi = ayi.crop(ayi.getbbox())
    ah = 900; ayi = ayi.resize((int(ayi.width * ah / ayi.height), ah), Image.LANCZOS)
    ax, ay = W - ayi.width + 150, H - ah + 200
    im.paste(kenar_isik(ayi, (255, 190, 120), 3), (ax, ay), kenar_isik(ayi, (255, 190, 120), 3))
    im.paste(ayi, (ax, ay), ayi)
    # insan (küçük, ölçek için)
    ins = Image.open(insan_p).convert("RGBA"); ins = ins.crop(ins.getbbox())
    ih = 300; ins = ins.resize((int(ins.width * ih / ins.height), ih), Image.LANCZOS)
    ix, iy = 345, H - ih - 18
    zemin = Image.new("L", (W, H), 0)
    ImageDraw.Draw(zemin).ellipse((ix - 30, iy + ih - 22, ix + ins.width + 30, iy + ih + 14), fill=170)
    im.paste((0, 0, 0), mask=zemin.filter(ImageFilter.GaussianBlur(10)))
    k = kenar_isik(ins, (255, 255, 255), 3); im.paste(k, (ix, iy), k)
    im.paste(ins, (ix, iy), ins)
    d = ImageDraw.Draw(im)
    # yazı
    x, y = 44, 26
    fk = ImageFont.truetype(ANTON, 210)
    golge(im, (x, y), kirmizi, fk); d.text((x, y), kirmizi, font=fk, fill=KIRMIZI, anchor="lt")
    y = y + fk.getbbox(kirmizi, anchor="lt")[3] + 16
    fb = ImageFont.truetype(ANTON, 78)
    while fb.getlength(beyaz) > fk.getlength(kirmizi) + 10: fb = ImageFont.truetype(ANTON, fb.size - 2)
    golge(im, (x, y), beyaz, fb); d.text((x, y), beyaz, font=fb, fill=BEYAZ, anchor="lt")
    # ok: beyaz satırın sağından ayıya kavisle
    bas = (x + fb.getlength(beyaz) + 18, y + 40)
    uc = (ax + 95, ay + 420)
    kont = ((bas[0] + uc[0]) / 2, bas[1] - 60)
    nok = [((1 - t) ** 2 * bas[0] + 2 * (1 - t) * t * kont[0] + t * t * uc[0],
            (1 - t) ** 2 * bas[1] + 2 * (1 - t) * t * kont[1] + t * t * uc[1]) for t in [i / 40 for i in range(41)]]
    d.line(nok, fill=(0, 0, 0), width=16, joint="curve")
    d.line(nok, fill=KIRMIZI, width=10, joint="curve")
    p0, p1 = nok[-5], nok[-1]; a = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); b = 38
    d.polygon([p1, (p1[0] - b * math.cos(a - 0.5), p1[1] - b * math.sin(a - 0.5)),
               (p1[0] - b * math.cos(a + 0.5), p1[1] - b * math.sin(a + 0.5))], fill=KIRMIZI)
    hedef = klasor / cikti
    im.save(hedef, quality=92)
    im.resize((168, 94), Image.LANCZOS).save(hedef.with_name(hedef.stem + "_telefon.png"))
    print("yazıldı:", hedef)


if __name__ == "__main__":
    main()
