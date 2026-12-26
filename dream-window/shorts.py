"""Bir sahneden dikey (1080x1920) YouTube Shorts videosu üretir.

Kadraj sahnenin bir ucundan diğerine yavaşça kayar ve başladığı yere döner; görüntü döngüsüyle
birlikte video başa kusursuz bağlanır (Shorts otomatik tekrar oynar).

Kullanım:  python shorts.py 03-christmas-cabin            # sahne.json'daki "shorts" ayarıyla shorts.mp4
           python shorts.py 03-christmas-cabin shorts2    # "shorts2" ayarıyla shorts2.mp4 (ikinci tur)
Ayarlar sahne.json içindeki "shorts" bölümündedir:
  "bas", "son": kadraj merkezinin başlangıç ve dönüş noktası (kaynak görseldeki x pikseli)
  "baslik", "alt": üstte duran yazılar;  "tur": kaç görüntü döngüsü sürsün (2 = 48 sn)
  "sure": kısa Shorts için saniye (ör. 12); verilirse "tur" yerine geçer ve video bu sürede kusursuz döner
  "yakin": yakınlaştırma (1 = tam yükseklik, 1.5 = sahnenin üçte ikisi; eski Shorts'lardan farklı bir kadraj için)
  "y", "y_son": kadraj merkezinin dikey konumu ve dönüş noktası (kaynak görseldeki y pikseli; yalnızca yakin > 1 iken)
  "ses_tohum": sesin düzeni (aynı sahnenin diğer Shorts'larından farklı olsun diye 0'dan farklı bir sayı)
Yakın planlarda net görüntü için:  python shorts.py <sahne> shorts3 --4k   (sahne 4K görselden çizilir)
"""
import pathlib
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import uret

SG, SY = 1080, 1920


def yazi_katmani(baslik: str, alt: str):
    kat = Image.new("RGBA", (SG, SY), (0, 0, 0, 0))
    golge = Image.new("RGBA", (SG, SY), (0, 0, 0, 0))
    buyuk = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", 84)
    while buyuk.getlength(baslik) > SG - 120:
        buyuk = buyuk.font_variant(size=buyuk.size - 4)
    kucuk = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 44)
    for katman, r1, r2 in ((golge, (0, 0, 0, 230), (0, 0, 0, 230)), (kat, (255, 244, 220, 255), (244, 206, 106, 255))):
        ciz = ImageDraw.Draw(katman)
        ciz.text((SG / 2, 300), baslik, font=buyuk, fill=r1, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, r1[3]))
        ciz.text((SG / 2, 392), alt, font=kucuk, fill=r2, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, r2[3]))
    golge = golge.filter(ImageFilter.GaussianBlur(12))
    golge.alpha_composite(golge)
    golge.alpha_composite(kat)
    dizi = np.asarray(golge).astype(np.float32) / 255
    return dizi[..., 2::-1].copy() * 255, dizi[..., 3:4].copy()


def main():
    klasor = uret.KOK / sys.argv[1]
    anahtar = sys.argv[2] if len(sys.argv) > 2 else "shorts"
    import json
    ayar = json.loads((klasor / "sahne.json").read_text(encoding="utf-8"))[anahtar]
    if "sure" in ayar:                                        # kısa Shorts (ör. 12 sn): bütün hareketler bu sürede kusursuz başa döner
        uret.T = uret.DONGU = int(ayar["sure"])
    else:
        uret.DONGU = int(ayar.get("tur", 2)) * uret.T         # Shorts boyunca hiçbir hareket tekrar etmesin (ateş, kar, kuzey ışıkları)
    sahne = uret.Sahne(klasor)
    a = sahne.ayar[anahtar]
    kare_sayisi = uret.DONGU * uret.FPS
    z = float(a.get("yakin", 1.0))
    yuk = uret.Y / z                                          # kadrajın yüksekliği (karedeki piksel)
    gen = yuk * SG / SY                                       # dikey kadrajın genişliği
    bas, son = (min(max(sahne.o(v)[0], gen / 2), uret.G - gen / 2) for v in (a["bas"], a["son"]))
    y_bas = sahne.o(a["y"])[0] if "y" in a else uret.Y / 2
    y_son = sahne.o(a["y_son"])[0] if "y_son" in a else y_bas
    y_bas, y_son = (min(max(v, yuk / 2), uret.Y - yuk / 2) for v in (y_bas, y_son))
    renk, saydam = yazi_katmani(a["baslik"], a["alt"])

    gecici = klasor / f"_{anahtar}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{SG}x{SY}", "-r", str(uret.FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p", str(gecici)], stdin=subprocess.PIPE)
    for n in range(kare_sayisi):
        kare = sahne.kare(n)
        yol = (1 - np.cos(2 * np.pi * n / kare_sayisi)) / 2                              # git ve yumuşakça geri dön
        x0 = bas + (son - bas) * yol - gen / 2
        y0 = y_bas + (y_son - y_bas) * yol - yuk / 2
        m = np.float32([[SG / gen, 0, -x0 * SG / gen], [0, SY / yuk, -y0 * SY / yuk]])  # piksel altı kaydırma: hareket titremez
        dikey = cv2.warpAffine(kare, m, (SG, SY), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        dikey += 0.35 * (dikey - cv2.GaussianBlur(dikey, (0, 0), 2.0))                  # büyütmenin yumuşattığı ayrıntıyı biraz keskinleştir
        dikey = dikey * (1 - saydam) + renk * saydam
        ff.stdin.write(np.clip(dikey + 0.5, 0, 255).astype(np.uint8).tobytes())
    ff.stdin.close()
    assert ff.wait() == 0

    ses = klasor / f"_{anahtar}.m4a"
    uret.ses_kur(klasor, ses, kare_sayisi / uret.FPS, giris=0.6, cikis=0.8, hedef=-16.0,
                 tohum_ek=int(a.get("ses_tohum", 0)))   # Shorts telefonda izlenir: bütün Shorts aynı ve biraz daha yüksek
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(gecici), "-i", str(ses), "-c:v", "copy",
                    "-af", "alimiter=limit=0.89:level=disabled", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", "-movflags", "+faststart", str(klasor / f"{anahtar}.mp4")], check=True)
    gecici.unlink()
    ses.unlink()
    print(f"Hazır: {klasor / (anahtar + '.mp4')} ({kare_sayisi / uret.FPS:.0f} sn)")


if __name__ == "__main__":
    main()
