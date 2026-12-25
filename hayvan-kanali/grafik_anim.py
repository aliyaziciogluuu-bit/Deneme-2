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


def ikon(d, ad, cx, cy, r, renk):
    """Kart içi basit simgeler (fotoğraf gelene kadar). Yüz/kan yok."""
    w = max(2, int(r / 9))
    if ad == "defter":
        d.rounded_rectangle([cx - r * 0.6, cy - r * 0.75, cx + r * 0.6, cy + r * 0.75], radius=6, outline=renk, width=w)
        for k in range(4):
            yy = cy - r * 0.4 + k * r * 0.27
            d.line([(cx - r * 0.38, yy), (cx + r * 0.38, yy)], fill=renk, width=w)
    elif ad == "kafes":
        d.rectangle([cx - r * 0.85, cy - r * 0.55, cx + r * 0.85, cy + r * 0.6], outline=renk, width=w)
        for k in range(1, 6):
            xx = cx - r * 0.85 + k * r * 1.7 / 6
            d.line([(xx, cy - r * 0.55), (xx, cy + r * 0.6)], fill=renk, width=w)
        d.line([(cx - r, cy + r * 0.75), (cx + r, cy + r * 0.75)], fill=(110, 170, 220), width=w)
    elif ad == "tv":
        d.rounded_rectangle([cx - r * 0.85, cy - r * 0.55, cx + r * 0.85, cy + r * 0.55], radius=8, outline=renk, width=w)
        d.line([(cx - r * 0.3, cy - r * 0.95), (cx, cy - r * 0.55), (cx + r * 0.3, cy - r * 0.95)], fill=renk, width=w)
        d.polygon([(cx - r * 0.2, cy - r * 0.25), (cx + r * 0.3, cy), (cx - r * 0.2, cy + r * 0.25)], fill=renk)
    elif ad == "film":
        d.rectangle([cx - r * 0.9, cy - r * 0.5, cx + r * 0.9, cy + r * 0.5], outline=renk, width=w)
        for k in range(6):
            xx = cx - r * 0.75 + k * r * 0.3
            d.rectangle([xx, cy - r * 0.42, xx + r * 0.12, cy - r * 0.3], fill=renk)
            d.rectangle([xx, cy + r * 0.3, xx + r * 0.12, cy + r * 0.42], fill=renk)
    elif ad == "goz":
        d.ellipse([cx - r * 0.85, cy - r * 0.42, cx + r * 0.85, cy + r * 0.42], outline=renk, width=w)
        d.ellipse([cx - r * 0.12, cy - r * 0.38, cx + r * 0.12, cy + r * 0.38], fill=renk)  # timsah dikey göz bebeği
        d.line([(cx - r, cy + r * 0.75), (cx + r, cy + r * 0.75)], fill=(110, 170, 220), width=w)
    elif ad == "soru":
        d.text((cx, cy), "?", font=fa(r * 1.6), fill=renk, anchor="mm")


def zaman(cikti_dir, fotolar=None):
    """Zaman çizelgesi: çizgi soldan sağa uzar; her yılda nokta + fotoğraf kartı (foto yoksa simge).
    fotolar: {"2002": "yol.jpg", ...} — Veo/gerçek kareler gelince kartın içine konur."""
    fotolar = fotolar or {}
    olaylar_ = [
        ("1987", "İLK KAYITLAR", "saldırılar not ediliyor", "defter"),
        ("2002", "KAFES", "yakalama girişimi", "kafes"),
        ("2004", "BELGESEL", "televizyonda yayında", "tv"),
        ("2007", "KORKU FİLMİ", "ondan esinlendi", "film"),
        ("2009", "YENİDEN GÖRÜLDÜ", "16 ay sessizlikten sonra", "goz"),
        ("2015", "SÖYLENTİ", "doğrulanmadı", "soru"),
        ("2019", "\"ÖLDÜRÜLDÜ\" DENDİ", "doğrulanmadı", "soru"),
    ]
    sure = 11.0
    n = int(sure * FPS)
    kd = cikti_dir / "_zaman"
    kd.mkdir(parents=True, exist_ok=True)
    x_bas, x_son, y0 = 150, 1540, 600
    adim = (x_son - x_bas) / (len(olaylar_) - 1)
    t_cizgi, t_adim = 0.6, 1.15
    olay = [(0.0, "vuh")]
    for k in range(len(olaylar_)):
        olay.append((t_cizgi + 0.5 + k * t_adim, "gum" if k in (0, 1) else "tik"))
    olay.append((t_cizgi + 0.5 + len(olaylar_) * t_adim, "vuh"))
    kw, kh = 170, 112
    for i in range(n):
        t = i / FPS
        im = zemin(t)
        d = ImageDraw.Draw(im)
        baslik(d, "GUSTAVE'IN İZİ", yumusak(t / 0.6))
        sonx = x_son + 110
        uz = yumusak((t - t_cizgi) / (t_adim * len(olaylar_) + 0.5))
        if uz > 0:
            d.line([(x_bas, y0), (x_bas + (sonx - x_bas) * uz, y0)], fill=SOLUK, width=4)
        for k, (yil, ust, alt, ik) in enumerate(olaylar_):
            ta = t_cizgi + 0.5 + k * t_adim
            a = yumusak((t - ta) / 0.45)
            if a <= 0:
                continue
            x = x_bas + k * adim
            yuk = k % 2 == 0
            renk = ALTIN if k in (0, 1) else BEYAZ
            r = 14 * (0.6 + 0.4 * a) + 8 * max(0.0, 1 - (t - ta) / 0.3)
            d.ellipse([x - r - 4, y0 - r - 4, x + r + 4, y0 + r + 4], fill=(8, 12, 24))
            d.ellipse([x - r, y0 - r, x + r, y0 + r], fill=KIRMIZI if k == 1 else renk)
            sg = 1 if not yuk else -1
            d.line([(x, y0 + sg * 20), (x, y0 + sg * 58)], fill=renk, width=3)
            # kart (aşağıdan/yukarıdan kayarak, gölgeli "fotoğraf" çerçevesi)
            kay = (1 - a) * 30 * sg
            ky0 = (y0 + 60 + kay) if not yuk else (y0 - 60 - kh + kay)
            kart = Image.new("RGBA", (kw + 24, kh + 24), (0, 0, 0, 0))
            kdr = ImageDraw.Draw(kart)
            kdr.rounded_rectangle([12, 14, kw + 12, kh + 14], radius=8, fill=(0, 0, 0, int(120 * a)))
            kart = kart.filter(ImageFilter.GaussianBlur(5))
            kdr = ImageDraw.Draw(kart)
            kdr.rounded_rectangle([8, 8, kw + 8, kh + 8], radius=8, fill=(26, 34, 56, int(255 * a)), outline=renk + (int(255 * a),), width=3)
            if yil in fotolar:
                f = Image.open(fotolar[yil]).convert("RGB")
                f = f.resize((kw - 12, kh - 12)) if True else f
                m = Image.new("L", f.size, int(255 * a))
                kart.paste(f, (14, 14), m)
            else:
                ikon(kdr, ik, kw / 2 + 8, kh / 2 + 8, 40, tuple(int(v * a) for v in renk) + (int(255 * a),))
            im.paste(kart, (int(x - kw / 2 - 8), int(ky0 - 8)), kart)
            d = ImageDraw.Draw(im)
            c = tuple(int(v * a + 10 * (1 - a)) for v in renk)
            cs = tuple(int(v * a + 10 * (1 - a)) for v in SOLUK)
            cb = tuple(int(v * a + 10 * (1 - a)) for v in BEYAZ)
            fy, fu, fa_ = fa(66), fa(30), fi(21)
            if yuk:
                yb = y0 - 60 - kh - 12
                d.text((x, yb), yil, font=fy, fill=c, anchor="ms")
                d.text((x, yb - 78), ust, font=fu, fill=cb, anchor="ms")
                d.text((x, yb - 118), alt, font=fa_, fill=cs, anchor="ms")
            else:
                yb = y0 + 60 + kh + 12
                d.text((x, yb), yil, font=fy, fill=c, anchor="mt")
                d.text((x, yb + 78), ust, font=fu, fill=cb, anchor="mt")
                d.text((x, yb + 118), alt, font=fa_, fill=cs, anchor="mt")
        tb = t_cizgi + 0.5 + len(olaylar_) * t_adim
        if t > tb:
            a = yumusak((t - tb) / 0.5)
            d.text((sonx + 10, y0), "BUGÜN ?", font=fa(44), fill=tuple(int(v * a) for v in ALTIN), anchor="lm")
        im.save(kd / f"{i:04d}.png")
    kaydet(kd, cikti_dir / "gr_zaman_cizelgesi.mp4", olay, sure)
    im.save(cikti_dir / "gr_zaman_cizelgesi_son.png")


def kantar(cikti_dir):
    """Kadranlı kantar: ibre önce iri bir erkeğe (750 kg'a kadar, c81), sonra Gustave'a (900+ kg tahmini, c83)."""
    sure = 7.0
    n = int(sure * FPS)
    kd = cikti_dir / "_kantar"
    kd.mkdir(parents=True, exist_ok=True)
    cx, cy, R = 960, 640, 330
    def aci(kg):  # 0 kg = -210°, 1000 kg = +30° (240° yay)
        return math.radians(-210 + 240 * kg / 1000)
    olay = [(0.0, "vuh"), (0.8, "vuh"), (3.0, "vuh")]
    son = {}
    for i in range(n):
        t = i / FPS
        im = zemin(t)
        d = ImageDraw.Draw(im)
        baslik(d, "GUSTAVE NE KADAR AĞIR?", yumusak(t / 0.6))
        a0 = yumusak((t - 0.3) / 0.5)
        if a0 > 0:
            d.ellipse([cx - R - 18, cy - R - 18, cx + R + 18, cy + R + 18], fill=(18, 24, 40), outline=tuple(int(v * a0) for v in SOLUK), width=4)
            for kg in range(0, 1001, 50):
                an = aci(kg)
                uzun = kg % 250 == 0
                r1 = R - (40 if uzun else 20)
                d.line([(cx + math.cos(an) * r1, cy + math.sin(an) * r1), (cx + math.cos(an) * (R - 4), cy + math.sin(an) * (R - 4))],
                       fill=(BEYAZ if uzun else SOLUK), width=4 if uzun else 2)
                if uzun:
                    d.text((cx + math.cos(an) * (R - 80), cy + math.sin(an) * (R - 80)), str(kg), font=fi(28), fill=SOLUK, anchor="mm")
            # 900+ bölgesi altın yay
            d.arc([cx - R + 6, cy - R + 6, cx + R - 6, cy + R - 6], math.degrees(aci(900)), math.degrees(aci(1000)), fill=ALTIN, width=10)
            d.text((cx, cy + R * 0.55), "kg", font=fi(30), fill=SOLUK, anchor="mm")
        # ibre değeri
        if t < 0.8:
            kg = 0.0
        elif t < 2.6:
            kg = 750 * yumusak((t - 0.8) / 1.4)
        elif t < 3.0:
            kg = 750.0
        else:
            u = (t - 3.0) / 1.6
            kg = 750 + 160 * yumusak(u) + (12 * math.sin(u * 14) * math.exp(-u * 3) if u > 0.6 else 0)
        an = aci(kg)
        renk = SOLUK if t < 3.0 else ALTIN
        d.line([(cx - math.cos(an) * 40, cy - math.sin(an) * 40), (cx + math.cos(an) * (R - 50), cy + math.sin(an) * (R - 50))], fill=renk, width=10)
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=renk)
        deger = int(round(kg / 10) * 10)
        if son.get("d") != deger:
            son["d"] = deger; olay.append((t, "tik"))
        # büyük sayaç
        yazi = "900+" if t > 4.4 else f"{deger}"
        d.text((cx, cy + R * 0.25), yazi, font=fa(110), fill=renk, anchor="mm")
        if 1.4 < t:
            al = yumusak((t - 1.4) / 0.4)
            d.text((300, 520), "İRİ BİR ERKEK", font=fa(40), fill=tuple(int(v * al) for v in SOLUK), anchor="mm")
            d.text((300, 570), "750 kg'a kadar", font=fi(28), fill=tuple(int(v * al) for v in SOLUK), anchor="mm")
        if t > 4.4:
            if not son.get("gum"):
                son["gum"] = 1; olay.append((t, "gum"))
            al = yumusak((t - 4.4) / 0.4)
            d.text((1620, 520), "GUSTAVE", font=fa(64), fill=tuple(int(v * al) for v in ALTIN), anchor="mm")
            d.text((1620, 580), "900 kg'ın üstü", font=fi(30), fill=tuple(int(v * al) for v in BEYAZ), anchor="mm")
            d.text((cx, 1035), "Tahmin: hiç tartılmadı", font=fi(28), fill=tuple(int(v * al) for v in SOLUK), anchor="mm")
        im.save(kd / f"{i:04d}.png")
    kaydet(kd, cikti_dir / "gr_kantar.mp4", olay, sure)
    im.save(cikti_dir / "gr_kantar_son.png")


def ust_kart(cikti_dir, buyuk, alt, ad, uzerine=None, sure=4.0, konum="sol"):
    """Görüntü üstüne rakam kartı: sol üstte altın büyük yazı sayaçla/kayarak gelir, altında beyaz açıklama.
    uzerine: arka plan klibi (yoksa nehir zemini)."""
    n = int(sure * FPS)
    kd = cikti_dir / f"_{ad}"
    kd.mkdir(parents=True, exist_ok=True)
    kare = None
    if uzerine:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(uzerine), "-t", str(sure), "-vf",
                        f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}", str(kd / "a%04d.png")], check=True)
    import re
    sayi = re.search(r"\d+", buyuk)
    if re.fullmatch(r"(19|20)\d\d", buyuk.strip()):  # 25.12 KK: yıl sayılmaz (ara karede 1491, 1929 görünüyordu)
        sayi = None
    olay = [(0.2, "vuh")]
    son = {}
    for i in range(n):
        t = i / FPS
        if uzerine and (kd / f"a{i + 1:04d}.png").exists():
            im = Image.open(kd / f"a{i + 1:04d}.png").convert("RGB")
        else:
            im = zemin(t)
        # okunurluk için sol üst köşe gölgesi
        g = Image.new("L", (W, H), 0)
        ImageDraw.Draw(g).rectangle([0, 0, W * 0.55, H * 0.42], fill=150)
        g = g.filter(ImageFilter.GaussianBlur(120))
        im = Image.composite(Image.new("RGB", (W, H), (4, 6, 12)), im, g)
        d = ImageDraw.Draw(im)
        a = yumusak((t - 0.2) / 0.5)
        if a > 0:
            yazi = buyuk
            if sayi:
                v = int(int(sayi.group()) * yumusak((t - 0.2) / 0.9))
                yazi = buyuk[: sayi.start()] + str(v) + buyuk[sayi.end():]
                if son.get("v") != v:
                    son["v"] = v; olay.append((t, "tik"))
                if v == int(sayi.group()) and not son.get("g"):
                    son["g"] = 1; olay.append((t, "gum"))
            x = 110 - 60 * (1 - a)
            d.rectangle([x - 30, 130, x - 22, 372], fill=ALTIN)
            d.text((x, 120), yazi, font=fa(150), fill=tuple(int(v * a) for v in ALTIN))
            a2 = yumusak((t - 0.7) / 0.5)
            d.text((x + 4, 332), alt, font=fi(40), fill=tuple(int(v * a2) for v in BEYAZ))
        im.save(kd / f"{i:04d}.png")
    kaydet(kd, cikti_dir / f"gr_{ad}.mp4", olay, sure)
    im.save(cikti_dir / f"gr_{ad}_son.png")

def dunya(cikti_dir, doku, gecis=None, hedef=(29.9, -3.4), sure=5.0):
    """Dünya dönüşü: uydu dokusu (NASA Blue Marble, kamu malı) dikey küre üstünde döner, Afrika'ya yaklaşır,
    Burundi'de kırmızı nokta belirir; gecis verilirse (harita_afrika_burundi.mp4) son 0,6 sn'de ona karışır."""
    import numpy as np
    tex = np.asarray(Image.open(doku).convert("RGB")).astype("float32")
    th, tw = tex.shape[:2]
    n = int(sure * FPS)
    kd = cikti_dir / "_dunya"
    kd.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(11)
    yildiz = Image.new("RGB", (W, H), (3, 5, 10))
    yd = ImageDraw.Draw(yildiz)
    for _ in range(500):
        x, y, b = rng.integers(0, W), rng.integers(0, H), int(rng.integers(60, 200))
        yd.point((int(x), int(y)), fill=(b, b, b + 20))
    ys, xs = np.mgrid[0:H, 0:W].astype("float32")
    gecis_kare = None
    if gecis:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(gecis), "-frames:v", "1", str(kd / "gecis.png")], check=True)
        gecis_kare = Image.open(kd / "gecis.png").convert("RGB").resize((W, H))
    lon_h, lat_h = hedef
    for i in range(n):
        t = i / FPS
        u = yumusak(t / (sure * 0.82))
        lon0 = math.radians(-60 + (lon_h + 60) * u)
        lat0 = math.radians(20 + (lat_h - 20) * u)
        R = 380 * math.exp(math.log(1000 / 380) * u)
        X = (xs - W / 2) / R
        Y = -(ys - H / 2) / R
        rho2 = X * X + Y * Y
        ic = rho2 <= 1
        Z = np.sqrt(np.clip(1 - rho2, 0, 1))
        lat = np.arcsin(np.clip(Y * math.cos(lat0) + Z * math.sin(lat0), -1, 1))
        lon = lon0 + np.arctan2(X, Z * math.cos(lat0) - Y * math.sin(lat0))
        tx = ((lon / (2 * math.pi) + 0.5) % 1.0) * (tw - 1)
        ty = (0.5 - lat / math.pi) * (th - 1)
        renk = tex[ty.astype(int).clip(0, th - 1), tx.astype(int).clip(0, tw - 1)]
        isik = (0.55 + 0.45 * Z)[..., None]
        renk = renk * isik * np.array([0.92, 0.97, 1.05])
        arr = np.asarray(yildiz).astype("float32").copy()
        arr[ic] = renk[ic]
        # atmosfer halesi
        kenar = np.clip(1 - np.abs(np.sqrt(rho2) - 1) * R / 18, 0, 1)
        arr += kenar[..., None] * np.array([40, 90, 160]) * 0.6
        im = Image.fromarray(arr.clip(0, 255).astype("uint8"))
        d = ImageDraw.Draw(im)
        # hedefte kırmızı nokta (son %35'te)
        if u > 0.65:
            a = (u - 0.65) / 0.35
            dl = math.radians(lon_h) - lon0
            la = math.radians(lat_h)
            px = W / 2 + R * math.cos(la) * math.sin(dl)
            py = H / 2 - R * (math.cos(lat0) * math.sin(la) - math.sin(lat0) * math.cos(la) * math.cos(dl))
            r = 6 + 6 * a
            f = (t * 1.4) % 1
            d.ellipse([px - r - 30 * f, py - r - 30 * f, px + r + 30 * f, py + r + 30 * f], outline=KIRMIZI, width=3)
            d.ellipse([px - r - 3, py - r - 3, px + r + 3, py + r + 3], fill=BEYAZ)
            d.ellipse([px - r, py - r, px + r, py + r], fill=KIRMIZI)
        if gecis_kare is not None and t > sure - 0.6:
            im = Image.blend(im, gecis_kare, yumusak((t - (sure - 0.6)) / 0.6))
        im.save(kd / f"{i:04d}.png")
    kaydet(kd, cikti_dir / "gr_dunya.mp4", [(0.0, "vuh"), (sure * 0.82 * 0.7, "gum")], sure)
    im.save(cikti_dir / "gr_dunya_son.png")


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
    if "dunya" in secim:
        dunya(out, KOK / "harita_veri" / "blue_marble_4096.jpg", gecis=KOK / "21-gustave-timsah" / "klipler" / "harita_afrika_burundi.mp4")
    if "kantar" in secim:
        kantar(out)
    if "kartlar" in secim:
        ust_kart(out, "3", "KURŞUN İZİ GÖRÜLDÜ", "ust_kursun")
        ust_kart(out, "60", "YAŞ CİVARINDA OLDUĞU TAHMİN EDİLİYORDU", "ust_yas")
    print("bitti", out)
