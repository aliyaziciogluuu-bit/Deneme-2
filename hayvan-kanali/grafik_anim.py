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


_SU = {}


def zemin(t=0.0):
    """Bulanık gece nehri: kendi ürettiğimiz dalga dokusu (telifsiz), üstü koyu lacivert perde."""
    import numpy as np
    w, h = 384, 216
    if "xy" not in _SU:
        y, x = np.mgrid[0:h, 0:w].astype("float32")
        _SU["xy"] = (x, y)
        rng = np.random.default_rng(7)
        _SU["dalga"] = [(rng.uniform(0.02, 0.09), rng.uniform(0.04, 0.16), rng.uniform(0, 6.3), rng.uniform(0.3, 0.9)) for _ in range(7)]
    x, y = _SU["xy"]
    v = np.zeros_like(x)
    for fx, fy, ph, hz in _SU["dalga"]:
        v += np.sin(x * fx + y * fy * (1 + y / h) + ph + t * hz * 2.0)
    v = (v - v.min()) / (np.ptp(v) + 1e-6)
    ust = np.clip(1 - y / h, 0, 1)  # üstte uzak kıyı karanlığı
    parlak = (v ** 3) * (0.35 + 0.65 * (y / h))
    r = 10 + 22 * parlak + 4 * ust
    g = 22 + 60 * parlak + 6 * ust
    b = 36 + 80 * parlak + 10 * ust
    # vinyet
    cx, cy = (x - w / 2) / (w / 2), (y - h / 2) / (h / 2)
    vin = np.clip(1 - 0.55 * (cx ** 2 + cy ** 2), 0.25, 1)
    arr = np.stack([r * vin, g * vin, b * vin], -1).clip(0, 255).astype("uint8")
    im = Image.fromarray(arr, "RGB").resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
    d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([0, 0, W, H], fill=(8, 12, 24, 70))  # okunurluk perdesi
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


def timsah(im, x0, taban, uzunluk_px, renk):
    """Ayrıntılı yandan timsah: gölgeli gövde, sırt pulları (çift sıra), pul bantları, göz, burun,
    çene çizgisi, dört bacak ve pençe. Yüz/kan yok; sakin profil."""
    import numpy as np
    L = uzunluk_px
    if L < 6:
        return
    Hh = L * 0.075
    N = 140
    ust, alt = [], []
    for k in range(N + 1):
        u = k / N
        x = x0 + u * L
        if u < 0.16:
            yt = 0.28 + 0.47 * (u / 0.16) ** 0.75
            yb = 0.08 + 0.10 * (u / 0.16)
        elif u < 0.22:
            yt = 0.75 - 0.08 * math.sin(math.pi * (u - 0.16) / 0.06)
            yb = 0.18
        elif u < 0.55:
            v = (u - 0.22) / 0.33
            yt = 0.75 + 0.30 * math.sin(math.pi * v)
            yb = 0.18 + 0.10 * math.sin(math.pi * v)
        else:
            v = (u - 0.55) / 0.45
            yt = 0.78 * (1 - v) ** 1.3 + 0.06
            yb = 0.20 * (1 - v) + 0.02
        ust.append((x, taban - Hh * 0.25 - yt * Hh))
        alt.append((x, taban - Hh * 0.25 - yb * Hh + Hh * 0.05))
    koyu = tuple(int(c * 0.55) for c in renk)
    acik = tuple(min(255, int(c * 1.18 + 18)) for c in renk)
    # gövde maskesi
    maske = Image.new("L", im.size, 0)
    md = ImageDraw.Draw(maske)
    md.polygon(ust + alt[::-1], fill=255)
    # bacaklar (arka ve ön; uzak taraftakiler koyu)
    def bacak(d, bx, renk_b, kay=0.0):
        x = x0 + L * bx + kay
        y = taban - Hh * 0.25
        d.polygon([(x - Hh * 0.28, y - Hh * 0.15), (x + Hh * 0.22, y - Hh * 0.15), (x + Hh * 0.08, y + Hh * 0.22),
                   (x + Hh * 0.40, y + Hh * 0.24), (x + Hh * 0.42, y + Hh * 0.34), (x - Hh * 0.30, y + Hh * 0.34)], fill=renk_b)
        for c in range(3):  # pençeler
            cx = x + Hh * (0.18 + c * 0.1)
            d.polygon([(cx, y + Hh * 0.27), (cx + Hh * 0.12, y + Hh * 0.30), (cx, y + Hh * 0.34)], fill=renk_b)
    d = ImageDraw.Draw(im)
    for bx in (0.27, 0.52):
        bacak(d, bx, koyu, kay=Hh * 0.35)
    # gölgeli dolgu: üst açık → alt koyu
    gr = Image.new("RGB", im.size, renk)
    gd = ImageDraw.Draw(gr)
    y_ust = int(min(p[1] for p in ust)); y_alt = int(taban)
    for yy in range(y_ust, y_alt + 1, 2):
        f = (yy - y_ust) / max(1, (y_alt - y_ust))
        c = tuple(int(acik[i] * (1 - f) + koyu[i] * f) for i in range(3))
        gd.line([(0, yy), (W, yy)], fill=c, width=2)
    # pul bantları (dikey, gövdede)
    for k in range(int(0.18 * N), int(0.92 * N), 3):
        xa, ya = ust[k]; xb, yb = alt[k]
        gd.line([(xa, ya + Hh * 0.12), (xb, yb - Hh * 0.08)], fill=koyu, width=max(1, int(L / 900)))
    # yan pul sırası (noktalar)
    for k in range(int(0.22 * N), int(0.80 * N), 2):
        xa, ya = ust[k]; xb, yb = alt[k]
        my = ya + (yb - ya) * 0.45
        r = Hh * 0.05
        gd.ellipse([xa - r, my - r, xa + r, my + r], fill=koyu)
    im.paste(gr, (0, 0), maske)
    d = ImageDraw.Draw(im)
    # çene çizgisi
    cj = [ust[k] for k in range(0, int(0.17 * N))]
    cj = [(x, y + (alt[i][1] - y) * 0.55) for i, (x, y) in enumerate(cj)]
    d.line(cj, fill=koyu, width=max(2, int(L / 500)))
    # sırt pulları: çift sıra, kuyrukta tek sıra büyür
    for k in range(int(0.23 * N), int(0.93 * N), 3):
        px, py = ust[k]
        u = k / N
        boy = Hh * (0.13 if u < 0.55 else 0.18 * (1 - (u - 0.55) / 0.45) + 0.06)
        gen = L * 0.006
        d.polygon([(px - gen, py + 2), (px, py - boy), (px + gen, py + 2)], fill=renk)
        if u < 0.55:
            d.polygon([(px + gen * 1.6 - gen, py + 3), (px + gen * 1.6, py - boy * 0.7), (px + gen * 1.6 + gen, py + 3)], fill=koyu)
    # yakın bacaklar
    for bx in (0.25, 0.50):
        bacak(d, bx, renk)
    # göz ve burun tümseği
    gx, gy = x0 + L * 0.13, taban - Hh * 0.25 - 0.80 * Hh
    d.ellipse([gx - Hh * 0.13, gy - Hh * 0.15, gx + Hh * 0.13, gy + Hh * 0.07], fill=renk)
    d.ellipse([gx - Hh * 0.06, gy - Hh * 0.07, gx + Hh * 0.06, gy + Hh * 0.03], fill=(20, 20, 16))
    d.ellipse([gx - Hh * 0.02, gy - Hh * 0.05, gx + Hh * 0.01, gy - Hh * 0.02], fill=(240, 230, 200))
    nx, ny = x0 + L * 0.012, taban - Hh * 0.25 - 0.36 * Hh
    d.ellipse([nx - Hh * 0.06, ny - Hh * 0.08, nx + Hh * 0.07, ny + Hh * 0.04], fill=renk)


def ses_uret(olaylar, sure, yol, sr=48000):
    """Kendi sentezimiz (telifsiz): tik = sayaç adımı, vuh = öğe girişi, gum = sayı yerine oturdu."""
    import wave
    import numpy as np
    out = np.zeros(int(sure * sr) + sr, dtype="float32")
    rng = np.random.default_rng(3)
    tt = np.arange(int(0.012 * sr)) / sr
    tik = (np.sin(2 * np.pi * 2900 * tt) * np.exp(-tt * 420)).astype("float32") * 0.22
    n = int(0.45 * sr); tv = np.arange(n) / sr
    gur = rng.standard_normal(n).astype("float32")
    # filtreli gürültü süpürmesi (basit tek kutuplu alçak geçiren, kesim zamanla açılır)
    vuh = np.zeros(n, dtype="float32"); yv = 0.0
    for i in range(n):
        a = 0.02 + 0.25 * math.sin(math.pi * i / n)
        yv += a * (gur[i] - yv); vuh[i] = yv
    vuh *= np.sin(np.pi * tv / tv[-1]) ** 2 * 0.9
    m = int(0.5 * sr); tg = np.arange(m) / sr
    gum = (np.sin(2 * np.pi * (70 - 30 * tg) * tg) * np.exp(-tg * 7)).astype("float32") * 0.8
    sesler = {"tik": tik, "vuh": vuh, "gum": gum}
    for t, ad in olaylar:
        x = sesler[ad]; i = int(t * sr)
        out[i:i + len(x)] += x[: len(out) - i]
    out = out[: int(sure * sr)]
    out = np.clip(out / max(1.0, np.abs(out).max() / 0.9), -1, 1)
    with wave.open(str(yol), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((out * 32767).astype("<i2").tobytes())


def kaydet(kareler_dir, cikti, olaylar=None, sure=None):
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", str(kareler_dir / "%04d.png")]
    if olaylar:
        wav = kareler_dir / "ses.wav"
        ses_uret(olaylar, sure, wav)
        cmd += ["-i", str(wav), "-c:a", "aac", "-b:a", "160k", "-shortest"]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart", "-crf", "18", str(cikti)]
    subprocess.run(cmd, check=True)


def boy(cikti_dir):
    """Boy kıyası: insan 1,7 m → sıradan Nil timsahı ≈4 m → Gustave 6 m'den fazla."""
    sure = 7.0
    n = int(sure * FPS)
    olcek = 230  # px / metre
    taban, x0 = 860, 200
    kd = cikti_dir / "_boy"
    kd.mkdir(parents=True, exist_ok=True)
    olay = [(0.0, "vuh"), (0.4, "vuh"), (1.3, "vuh"), (2.9, "vuh")]
    son = {}
    for i in range(n):
        t = i / FPS
        im = zemin(t)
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
            timsah(im, x0, taban - 300, 4.0 * olcek * b, SOLUK)
            d = ImageDraw.Draw(im)
            if son.get("b") != round(4.0 * b, 1):
                son["b"] = round(4.0 * b, 1); olay.append((t, "tik"))
            d.text((x0 + 4.0 * olcek * b + 20, taban - 360), f"SIRADAN NİL TİMSAHI · {4.0 * b:.1f} m".replace(".", ","), font=fa(34), fill=SOLUK)
        # Gustave
        g = yumusak((t - 2.9) / 1.6)
        if g > 0:
            L = 6.0 * olcek * g
            if son.get("g") != round(6.0 * g, 1):
                son["g"] = round(6.0 * g, 1); olay.append((t, "tik"))
                if g > 0.99 and not son.get("gum"):
                    son["gum"] = 1; olay.append((t, "gum"))
            timsah(im, x0, taban, L, ALTIN)
            d = ImageDraw.Draw(im)
            d.text((x0 + 40, taban - 150 - 6.0 * olcek * 0.085), f"GUSTAVE · {6.0 * g:.1f} m".replace(".", ",") + ("+" if g > 0.99 else ""), font=fa(64), fill=ALTIN)
        if t > 5.0:
            al = yumusak((t - 5.0) / 0.5)
            yazi = "Tahmin: kesin boyu hiç ölçülmedi"
            f = fi(30)
            d.text(((W - d.textlength(yazi, font=f)) / 2, 985), yazi, font=f, fill=tuple(int(v * al) for v in SOLUK))
        im.save(kd / f"{i:04d}.png")
    kaydet(kd, cikti_dir / "gr_boy_kiyasi.mp4", olay, sure)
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
    olay = [(0.0, "vuh")] + [(b[3], "vuh") for b in basamak] + [(6.6, "vuh")]
    son = {}
    for i in range(n):
        t = i / FPS
        im = zemin(t)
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
            if son.get(k) != deger:
                son[k] = deger; olay.append((t, "tik"))
                if deger == sayi:
                    olay.append((t, "gum"))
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
    kaydet(kd, cikti_dir / "gr_sayi_merdiveni.mp4", olay, sure)
    im.save(cikti_dir / "gr_sayi_merdiveni_son.png")


def zaman(cikti_dir):
    """Zaman çizelgesi: çizgi soldan sağa uzar, her yılda nokta düşer; yıllar senaryoda geçenler (IOL: 2002 kafes)."""
    olaylar_ = [
        ("1987", "İLK KAYITLAR", "saldırılar not ediliyor"),
        ("2002", "KAFES", "yakalama girişimi"),
        ("2004", "BELGESEL", "televizyonda yayında"),
        ("2007", "KORKU FİLMİ", "ondan esinlendi"),
        ("2009", "YENİDEN GÖRÜLDÜ", "16 ay sessizlikten sonra"),
        ("2015", "SÖYLENTİ", "doğrulanmadı"),
        ("2019", "\"ÖLDÜRÜLDÜ\" DENDİ", "doğrulanmadı"),
    ]
    sure = 11.0
    n = int(sure * FPS)
    kd = cikti_dir / "_zaman"
    kd.mkdir(parents=True, exist_ok=True)
    x_bas, x_son, y0 = 150, 1540, 600
    adim = (x_son - x_bas) / (len(olaylar_) - 1)
    t_cizgi = 0.6
    t_adim = 1.15
    olay = [(0.0, "vuh")]
    for k in range(len(olaylar_)):
        olay.append((t_cizgi + 0.5 + k * t_adim, "gum" if k in (0, 1) else "tik"))
    olay.append((t_cizgi + 0.5 + len(olaylar_) * t_adim, "vuh"))
    for i in range(n):
        t = i / FPS
        im = zemin(t)
        d = ImageDraw.Draw(im)
        baslik(d, "GUSTAVE'IN İZİ", yumusak(t / 0.6))
        # ana çizgi uzar (son noktadan sonra "BUGÜN ?" a kadar)
        sonx = x_son + 110
        uz = yumusak((t - t_cizgi) / (t_adim * len(olaylar_) + 0.5))
        xe = x_bas + (sonx - x_bas) * uz
        if uz > 0:
            d.line([(x_bas, y0), (xe, y0)], fill=SOLUK, width=4)
        for k, (yil, ust, alt) in enumerate(olaylar_):
            ta = t_cizgi + 0.5 + k * t_adim
            a = yumusak((t - ta) / 0.45)
            if a <= 0:
                continue
            x = x_bas + k * adim
            yukari = k % 2 == 0
            renk = ALTIN if k in (0, 1) else BEYAZ
            # nokta pop
            r = 14 * (0.6 + 0.4 * a) + 8 * max(0.0, 1 - (t - ta) / 0.3) * (1 if t > ta else 0)
            d.ellipse([x - r - 4, y0 - r - 4, x + r + 4, y0 + r + 4], fill=(8, 12, 24))
            d.ellipse([x - r, y0 - r, x + r, y0 + r], fill=KIRMIZI if k == 1 else renk)
            # bağlantı çubuğu
            ly = 90 * a
            yy = y0 - 20 - ly if yukari else y0 + 20 + ly
            d.line([(x, y0 - 20 if yukari else y0 + 20), (x, yy)], fill=renk, width=3)
            c = tuple(int(v * a + 10 * (1 - a)) for v in renk)
            cs = tuple(int(v * a + 10 * (1 - a)) for v in SOLUK)
            cb = tuple(int(v * a + 10 * (1 - a)) for v in BEYAZ)
            fy, fu, fa_ = fa(72), fa(32), fi(22)
            if yukari:
                d.text((x, yy - 8), yil, font=fy, fill=c, anchor="ms")
                d.text((x, yy - 92), ust, font=fu, fill=cb, anchor="ms")
                d.text((x, yy - 136), alt, font=fa_, fill=cs, anchor="ms")
            else:
                d.text((x, yy + 8), yil, font=fy, fill=c, anchor="mt")
                d.text((x, yy + 92), ust, font=fu, fill=cb, anchor="mt")
                d.text((x, yy + 136), alt, font=fa_, fill=cs, anchor="mt")
        tb = t_cizgi + 0.5 + len(olaylar_) * t_adim
        if t > tb:
            a = yumusak((t - tb) / 0.5)
            c = tuple(int(v * a) for v in ALTIN)
            d.text((sonx + 10, y0), "BUGÜN ?", font=fa(44), fill=c, anchor="lm")
        im.save(kd / f"{i:04d}.png")
    kaydet(kd, cikti_dir / "gr_zaman_cizelgesi.mp4", olay, sure)
    im.save(cikti_dir / "gr_zaman_cizelgesi_son.png")


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    secim = sys.argv[2:] or ["boy", "merdiven"]
    if "boy" in secim:
        boy(out)
    if "merdiven" in secim:
        merdiven(out)
    if "zaman" in secim:
        zaman(out)
    print("bitti", out)
