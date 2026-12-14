"""FAUNABLINK tarzı kapak (12.12.2026): siyah fon görsel + 1–3 kelime dar kalın KIRMIZI yazı (+ isteğe bağlı beyaz kelime)
+ kırmızı kavisli ok. ÜCRETSİZ (PIL). Yazı tipi fontlar/Anton-TR.ttf (OFL).
Kullanım: python3 kapak2.py <video> <gorsel.jpg> <cikti.jpg> "<KIRMIZI>" ["<BEYAZ>"] [--ok x,y] [--etiket x,y] [--kirp x0,y0,x1,y1]
  --etiket x,y : BEYAZ kelime yazının üstü yerine bu noktaya (ör. kişinin yanına "SEN"); ok buradan çıkar.
  --ok x,y : okun ucu (0–1 oran, 1280x720 kapak üstünde); ok yazının altından oraya kavisle iner.
  --ilk_beyaz : ilk satır beyaz (Paleoz tarzı).
  --imza "BİR AVLU BELGESELİ" : kırmızı yazının altına küçük seri etiketi (orta kelime altın, 12 Ara).
Her kapak için <cikti>_telefon.png (168x94, telefon listesindeki boy) de yazılır; gözle kontrol edilir.
"""
import math
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

KOK = pathlib.Path(__file__).parent
ANTON = str(KOK / "fontlar" / "Anton-TR.ttf")
W, H, S = 1280, 720, 3
KIRMIZI, BEYAZ = (236, 28, 28), (255, 255, 255)


def main():
    a = [x for x in sys.argv[1:]]
    ilk_beyaz = "--ilk_beyaz" in a  # Paleoz tarzı: ilk satır beyaz, sonraki kırmızı (12 Ara)
    a = [x for x in a if x != "--ilk_beyaz"]
    def sec(ad):
        if ad in a:
            i = a.index(ad); v = a[i + 1]; del a[i:i + 2]; return [float(t) for t in v.split(",")]
    ok, kirp, etiket = sec("--ok"), sec("--kirp"), sec("--etiket")
    imza = None
    if "--imza" in a:
        i = a.index("--imza"); imza = a[i + 1]; del a[i:i + 2]
    video, gorsel, cikti, kirmizi = a[0], a[1], a[2], a[3]
    beyaz = a[4] if len(a) > 4 else ""
    klasor = KOK / video
    im = Image.open(klasor / gorsel).convert("RGB")
    if kirp:
        w0, h0 = im.size
        im = im.crop((int(kirp[0] * w0), int(kirp[1] * h0), int(kirp[2] * w0), int(kirp[3] * h0)))
    # 16:9'a doldur
    oran = W / H
    w0, h0 = im.size
    if w0 / h0 > oran:
        yeni = int(h0 * oran); im = im.crop(((w0 - yeni) // 2, 0, (w0 - yeni) // 2 + yeni, h0))
    else:
        yeni = int(w0 / oran); im = im.crop((0, 0, w0, yeni))
    im = im.resize((W * S, H * S), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    x, y = 46 * S, 40 * S
    if beyaz and etiket:  # beyaz kelime (ör. SEN) kişinin yanına; ok etiketten kişiye
        fb = ImageFont.truetype(ANTON, 84 * S)
        ex, ey = etiket[0] * W * S, etiket[1] * H * S
        golge(im, (ex, ey), beyaz, fb)
        d.text((ex, ey), beyaz, font=fb, fill=BEYAZ, anchor="lt")
        etiket_alt = (ex + fb.getlength(beyaz) / 2, ey + fb.getbbox(beyaz, anchor="lt")[3] + 14 * S)
        beyaz = ""
    else:
        etiket_alt = None
    if beyaz:
        fb = ImageFont.truetype(ANTON, 96 * S)
        golge(im, (x, y), beyaz, fb)
        d.text((x, y), beyaz, font=fb, fill=BEYAZ, anchor="lt")
        y += 118 * S
    satirlar = kirmizi.split("|")  # "|" = alt satır (ör. "KAÇMALI|MISIN?")
    fk = ImageFont.truetype(ANTON, 200 * S if len(satirlar) == 1 else 170 * S)
    while max(fk.getlength(t) for t in satirlar) > W * S * 0.52 and fk.size > 80 * S:
        fk = ImageFont.truetype(ANTON, fk.size - 6 * S)
    for n, t in enumerate(satirlar):
        golge(im, (x, y), t, fk)
        d.text((x, y), t, font=fk, fill=BEYAZ if (ilk_beyaz and n == 0) else KIRMIZI, anchor="lt")
        alt = y + fk.getbbox(t, anchor="lt")[3]
        y = alt + 18 * S
    kirmizi = satirlar[-1]
    if imza:  # "BİR AVLU BELGESELİ": ikinci kelime altın
        fi = ImageFont.truetype(ANTON, 38 * S); ix = x + 4 * S; iy = (H - 78) * S if etiket else alt + 16 * S  # SEN etiketi varsa sol alta
        for j, kel in enumerate(imza.split()):
            golge(im, (ix, iy), kel, fi)
            d.text((ix, iy), kel, font=fi, fill=(240, 186, 60) if j == 1 else BEYAZ, anchor="lt")
            ix += fi.getlength(kel + " ") + 4 * S
    if ok:
        uc = (ok[0] * W * S, ok[1] * H * S)
        bas = etiket_alt or (x + fk.getlength(kirmizi) * 0.85, alt + 30 * S)  # Ç kuyruğundan uzak, sağ alttan
        kont = (bas[0], uc[1]) if abs(uc[0] - bas[0]) > 60 * S else ((bas[0] + uc[0]) / 2 + 40 * S, (bas[1] + uc[1]) / 2)
        nok = []
        for i in range(41):
            t = i / 40
            nok.append(((1 - t) ** 2 * bas[0] + 2 * (1 - t) * t * kont[0] + t * t * uc[0],
                        (1 - t) ** 2 * bas[1] + 2 * (1 - t) * t * kont[1] + t * t * uc[1]))
        d.line(nok, fill=KIRMIZI, width=9 * S, joint="curve")
        p0, p1 = nok[-5], nok[-1]
        aci = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); b = 34 * S
        d.polygon([p1, (p1[0] - b * math.cos(aci - 0.5), p1[1] - b * math.sin(aci - 0.5)),
                   (p1[0] - b * math.cos(aci + 0.5), p1[1] - b * math.sin(aci + 0.5))], fill=KIRMIZI)
    son = im.resize((W, H), Image.LANCZOS)
    hedef = klasor / cikti
    son.save(hedef, quality=92)
    son.resize((168, 94), Image.LANCZOS).save(hedef.with_name(hedef.stem + "_telefon.png"))
    print("yazıldı:", hedef)


def golge(im, xy, metin, font):
    """Yazının arkasına yumuşak siyah gölge (siyah fonda zaten okunur; görüntü üstünde ayırır)."""
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).text(xy, metin, font=font, fill=200, anchor="lt")
    m = m.filter(ImageFilter.GaussianBlur(10 * S))
    im.paste((0, 0, 0), mask=m)


if __name__ == "__main__":
    main()
