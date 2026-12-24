"""Hareketli bilgi grafikleri (25.12.2026, Gustave için; viral belgesel araştırmasından: sayaç, büyüyen çubuk/siluet, her 3–5 sn'de yeni öğe).
ÜCRETSİZ: yalnız PIL + ffmpeg. Renkler grafik_kart2.py ile aynı aile.
Kullanım: python3 grafik_anim.py <çıktı_klasörü> [boy|merdiven]
"""
import math
import pathlib
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

KOK = pathlib.Path(__file__).parent
W, H, FPS = 1920, 1080, 30
ALTIN, BEYAZ, SOLUK, KOYU, KIRMIZI = (242, 190, 70), (244, 240, 232), (120, 132, 156), (52, 62, 84), (225, 60, 50)
ANTON = str(KOK / "fontlar" / "Anton-TR.ttf")
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"


def fa(px):
    return ImageFont.truetype(ANTON, int(px))


def fi(px):
    try:
        return ImageFont.truetype(INTER, int(px))
    except OSError:
        return fa(px)


def yumusak(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def zemin():
    im = Image.new("RGB", (W, H), (10, 14, 26))
    d = ImageDraw.Draw(im)
    for y in range(0, H, 6):  # hafif dikey degrade
        c = int(10 + 14 * (1 - abs(y - H / 2) / (H / 2)))
        d.line([(0, y), (W, y)], fill=(c, c + 4, c + 18), width=6)
    for x in range(0, W, 80):  # silik ızgara
        d.line([(x, 0), (x, H)], fill=(22, 28, 44), width=1)
    for y in range(0, H, 80):
        d.line([(0, y), (W, y)], fill=(22, 28, 44), width=1)
    return im


def baslik(d, yazi, alfa=1.0):
    f = fa(64)
    w = d.textlength(yazi, font=f)
    c = tuple(int(v * alfa + 10 * (1 - alfa)) for v in BEYAZ)
    d.text(((W - w) / 2, 70), yazi, font=f, fill=c)
    d.line([((W - 90) / 2, 178), ((W + 90) / 2, 178)], fill=ALTIN, width=4)


def insan(d, x, taban, boy_px, renk):
    """Basit insan silueti (yüz yok)."""
    bas = boy_px * 0.13
    d.ellipse([x - bas / 2, taban - boy_px, x + bas / 2, taban - boy_px + bas], fill=renk)
    govde_ust = taban - boy_px + bas * 1.05
    d.rounded_rectangle([x - boy_px * 0.11, govde_ust, x + boy_px * 0.11, taban - boy_px * 0.45], radius=int(boy_px * 0.05), fill=renk)
    d.rectangle([x - boy_px * 0.1, taban - boy_px * 0.47, x - boy_px * 0.015, taban], fill=renk)
    d.rectangle([x + boy_px * 0.015, taban - boy_px * 0.47, x + boy_px * 0.1, taban], fill=renk)


def timsah(d, x0, taban, uzunluk_px, renk):
    """Yandan yumuşak timsah silueti: burun solda, kuyruk sağda (profil eğrisiyle)."""
    L = uzunluk_px
    if L < 4:
        return
    H = L * 0.075
    ust, alt = [], []
    N = 90
    for k in range(N + 1):
        u = k / N
        x = x0 + u * L
        if u < 0.16:      # burun → kafa
            yt = 0.30 + 0.45 * (u / 0.16) ** 0.8
            yb = 0.10 + 0.08 * (u / 0.16)
        elif u < 0.22:    # boyun çukuru
            yt = 0.75 - 0.08 * math.sin(math.pi * (u - 0.16) / 0.06)
            yb = 0.18
        elif u < 0.55:    # gövde
            v = (u - 0.22) / 0.33
            yt = 0.75 + 0.30 * math.sin(math.pi * v)
            yb = 0.18 + 0.10 * math.sin(math.pi * v)
        else:             # kuyruk incelir
            v = (u - 0.55) / 0.45
            yt = 0.78 * (1 - v) ** 1.3 + 0.06
            yb = 0.20 * (1 - v) + 0.02
        ust.append((x, taban - H * 0.25 - yt * H))
        alt.append((x, taban - H * 0.25 - yb * H + H * 0.05))
    d.polygon(ust + alt[::-1], fill=renk)
    # göz tümseği
    gx, gy = x0 + L * 0.13, taban - H * 0.25 - 0.78 * H
    d.ellipse([gx - H * 0.12, gy - H * 0.14, gx + H * 0.12, gy + H * 0.06], fill=renk)
    # bacaklar (kıvrık, kısa)
    for bx in (0.25, 0.50):
        x = x0 + L * bx
        y = taban - H * 0.25
        d.polygon([(x - H * 0.25, y - H * 0.1), (x + H * 0.2, y - H * 0.1), (x + H * 0.05, y + H * 0.25),
                   (x + H * 0.35, y + H * 0.25), (x + H * 0.35, y + H * 0.33), (x - H * 0.25, y + H * 0.33)], fill=renk)
    # sırt pulları
    for k in range(14):
        u = 0.24 + k * 0.035
        i = int(u * N)
        px, py = ust[i]
        d.polygon([(px - L * 0.008, py + 2), (px, py - H * 0.16), (px + L * 0.008, py + 2)], fill=renk)


def kaydet(kareler_dir, cikti):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", str(kareler_dir / "%04d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart", "-crf", "18", str(cikti)], check=True)


def boy(cikti_dir):
    """Boy kıyası: insan 1,7 m → sıradan Nil timsahı ≈4 m → Gustave 6 m'den fazla."""
    sure = 7.0
    n = int(sure * FPS)
    olcek = 230  # px / metre
    taban, x0 = 860, 200
    kd = cikti_dir / "_boy"
    kd.mkdir(parents=True, exist_ok=True)
    for i in range(n):
        t = i / FPS
        im = zemin()
        d = ImageDraw.Draw(im)
        baslik(d, "GUSTAVE NE KADAR BÜYÜK?", yumusak(t / 0.6))
        # metre cetveli
        d.line([(x0, taban + 30), (x0 + 6.6 * olcek, taban + 30)], fill=KOYU, width=3)
        for m in range(7):
            x = x0 + m * olcek
            d.line([(x, taban + 22), (x, taban + 38)], fill=SOLUK, width=3)
            d.text((x - 10, taban + 46), f"{m}", font=fi(28), fill=SOLUK)
        d.text((x0 + 6.6 * olcek + 14, taban + 40), "metre", font=fi(26), fill=SOLUK)
        # insan
        a = yumusak((t - 0.4) / 0.6)
        if a > 0:
            insan(d, x0 - 80, taban, 1.7 * olcek * a, BEYAZ)
            d.text((x0 - 140, taban - 1.7 * olcek - 60), "İNSAN · 1,7 m", font=fa(30), fill=BEYAZ)
        # sıradan timsah
        b = yumusak((t - 1.3) / 1.0)
        if b > 0:
            timsah(d, x0, taban - 300, 4.0 * olcek * b, SOLUK)
            d.text((x0 + 4.0 * olcek * b + 20, taban - 360), f"SIRADAN NİL TİMSAHI · {4.0 * b:.1f} m".replace(".", ","), font=fa(34), fill=SOLUK)
        # Gustave
        g = yumusak((t - 2.9) / 1.6)
        if g > 0:
            L = 6.0 * olcek * g
            timsah(d, x0, taban, L, ALTIN)
            d.text((x0 + 40, taban - 150 - 6.0 * olcek * 0.085), f"GUSTAVE · {6.0 * g:.1f} m".replace(".", ",") + ("+" if g > 0.99 else ""), font=fa(64), fill=ALTIN)
        if t > 5.0:
            al = yumusak((t - 5.0) / 0.5)
            yazi = "Tahmin: kesin boyu hiç ölçülmedi"
            f = fi(30)
            d.text(((W - d.textlength(yazi, font=f)) / 2, 985), yazi, font=f, fill=tuple(int(v * al) for v in SOLUK))
        im.save(kd / f"{i:04d}.png")
    kaydet(kd, cikti_dir / "gr_boy_kiyasi.mp4")
    im.save(cikti_dir / "gr_boy_kiyasi_son.png")


def merdiven(cikti_dir):
    """Sayı merdiveni: 300 (söylenti) → 17 (tek yılda, Faye) → 60 (Faye'in tahmini, belki daha az)."""
    sure = 8.0
    n = int(sure * FPS)
    kd = cikti_dir / "_merdiven"
    kd.mkdir(parents=True, exist_ok=True)
    basamak = [
        (300, "ÜÇ YÜZE YAKIN", "yaygın söylenti · hiç doğrulanmadı", 0.6, KIRMIZI),
        (17, "TEK BİR YILDA", "Patrice Faye'in yıllar önceki sözü", 2.6, ALTIN),
        (60, "YAKLAŞIK ALTMIŞ", "Faye'in sonraki tahmini · belki daha az", 4.6, BEYAZ),
    ]
    for i in range(n):
        t = i / FPS
        im = zemin()
        d = ImageDraw.Draw(im)
        baslik(d, "GUSTAVE KAÇ CAN ALDI?", yumusak(t / 0.6))
        for k, (sayi, ust, alt, t0, renk) in enumerate(basamak):
            a = yumusak((t - t0) / 1.2)
            if a <= 0:
                continue
            x = 260 + k * 520
            yuk = [560, 170, 320][k]
            y_alt = 900
            # basamak çubuğu yükselir
            ust_y = y_alt - yuk * a
            d.rounded_rectangle([x, ust_y, x + 400, y_alt], radius=14, fill=(26, 34, 56), outline=renk, width=4)
            # sayaç
            deger = int(round(sayi * a))
            f = fa(150)
            s = f"{deger}"
            d.text((x + 200 - d.textlength(s, font=f) / 2, ust_y - 200), s, font=f, fill=renk)
            f2 = fa(36)
            d.text((x + 200 - d.textlength(ust, font=f2) / 2, ust_y + 30), ust, font=f2, fill=BEYAZ)
            f3 = fi(24)
            sat = alt.split(" · ")
            for j, sa in enumerate(sat):
                d.text((x + 200 - d.textlength(sa, font=f3) / 2, ust_y + 90 + j * 34), sa, font=f3, fill=SOLUK)
            if k > 0 and a > 0.2:  # oklar
                xa = x - 110
                d.line([(xa, 620), (xa + 80, 620)], fill=SOLUK, width=5)
                d.polygon([(xa + 80, 606), (xa + 104, 620), (xa + 80, 634)], fill=SOLUK)
        if t > 6.6:
            al = yumusak((t - 6.6) / 0.6)
            yazi = "Kesin sayıyı kimse bilmiyor"
            f = fa(44)
            d.text(((W - d.textlength(yazi, font=f)) / 2, 960), yazi, font=f, fill=tuple(int(v * al) for v in ALTIN))
        im.save(kd / f"{i:04d}.png")
    kaydet(kd, cikti_dir / "gr_sayi_merdiveni.mp4")
    im.save(cikti_dir / "gr_sayi_merdiveni_son.png")


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    secim = sys.argv[2:] or ["boy", "merdiven"]
    if "boy" in secim:
        boy(out)
    if "merdiven" in secim:
        merdiven(out)
    print("bitti", out)
