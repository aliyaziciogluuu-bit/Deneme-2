"""20-kurt çekim planı + grafik klipleri (28.12.2026). ÜCRETSİZ: PIL + ffmpeg.
Kullanım (20-kurt içinde): python3 kurgu_kur.py
  - ses/NNN.wav varsa süreleri ondan okur (yoksa harf/14,2)
  - klipler/: kullanılan her kesit için bağlantı, grafik klipleri gr_*.mp4 üretir
  - grafik/: her grafiğin son karesi PNG
  - cekimler.json'u yazar (her cümle bir çekim, alt çekimler en çok ~3,8 sn)
  - gercek_kaynaklar.json'a NPS klip künyelerini ekler
Ses tamamlanınca BİR KEZ DAHA çalıştırılır (süreler kesinleşir)."""
from pathlib import Path
import re, hashlib, json, math, multiprocessing as mp, os, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

K = pathlib.Path(__file__).parent.resolve()
KOK = K.parent
F, KL, GR = K / "footage", K / "klipler", K / "grafik"
GR.mkdir(exist_ok=True)
W, H, FPS = 1920, 1080, 30
ALTIN, BEYAZ, SOLUK, KIRMIZI, KOYU = (242, 190, 70), (244, 240, 232), (168, 178, 198), (232, 66, 54), (8, 12, 22)
ANTON = str(KOK / "fontlar" / "Anton-TR.ttf")
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
fa = lambda p: ImageFont.truetype(ANTON, p)
fi = lambda p: ImageFont.truetype(INTER, p)

sen = json.load(open(K / "senaryo.json"))
CUM = [c["yazi"] for s in sen["sahneler"] for c in s["cumleler"]]


def _sureler():
    """video.py'nin gerçek zaman çizelgesi (sahne kayıtları, sonra_bekle, bitiş kuyruğu dahil): her cümlenin çekim süresi."""
    sys.path.insert(0, str(KOK))
    import video
    c, top, _, _ = video.cizelge(K)
    out = []
    for i, x in enumerate(c):
        bas = 0.0 if i == 0 else x["bas"] - c[i - 1]["ara"] / 2
        bit = top if i == len(c) - 1 else x["bit"] + x["ara"] / 2
        out.append(bit - bas)
    return out


# ---------------- kaynak kesitleri ----------------
def V(src, t, kx=.5, ky=.5, kz=1.0, **ek):
    return dict(tur="v", src=src, t=t, kx=kx, ky=ky, kz=kz, **ek)


def M(ad, **ek):
    return dict(tur="m", src=ad, t=0, kx=.5, ky=.5, kz=1.0, **ek)


def P(ad, a=(.5, .5, 1.0), b=(.5, .5, .88), **ek):
    return dict(tur="p", src=ad, a=list(a), b=list(b), **ek)


def G(ad, bg, **ek):
    return dict(tur="g", src=ad, bg=bg, **ek)


# ---------------- çizim yardımcıları ----------------
def yeni():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def kutu(d, x0, y0, x1, y1, cizgi=ALTIN, alfa=222):
    d.rounded_rectangle([x0, y0, x1, y1], radius=22, fill=KOYU + (alfa,))
    d.rounded_rectangle([x0, y0 + 22, x0 + 9, y1 - 22], radius=4, fill=cizgi + (255,))


def orta(d, x, y, yazi, f, renk):
    d.text((x, y), yazi, font=f, fill=renk, anchor="mm")


def sigdir(d, yazi, boy, gen):
    f = fa(boy)
    while d.textlength(yazi, font=f) > gen:
        boy -= 4; f = fa(boy)
    return f


def alt_satir(varsayilan, ust_y, ust, f_ust, alt, f_alt, bosluk=16):
    """Alt satırın y'si: üst satırın en alt pikseli (çengel dahil) ile alt satırın en üst pikseli arasında boşluk kalır."""
    return max(varsayilan, ust_y + f_ust.getbbox(ust)[3] + bosluk - f_alt.getbbox(alt)[1])


def rakam(buyuk, alt, alt2="", renk=ALTIN, x=90, y=90):
    def ciz(t):
        im = yeni(); d = ImageDraw.Draw(im)
        fb, fk, f2 = fa(170), fa(56), fi(38)
        gen = max(d.textlength(buyuk, font=fb), d.textlength(alt, font=fk), d.textlength(alt2, font=f2)) + 100
        ay = alt_satir(218, 8, buyuk, fb, alt, fk)  # Ş/Ç/Ğ çengeli alt satıra girmesin
        ay2 = alt_satir(ay + 82, ay, alt, fk, alt2, f2) if alt2 else 0
        yuk = ay2 + 60 if alt2 else ay + 87
        kutu(d, x, y, x + gen, y + yuk, renk)
        d.text((x + 52, y + 8), buyuk, font=fb, fill=renk)
        d.text((x + 54, y + ay), alt, font=fk, fill=BEYAZ)
        if alt2:
            d.text((x + 54, y + ay2), alt2, font=f2, fill=SOLUK)
        return im, min(1, t / .35)
    return ciz


def serit(satirlar, renk=ALTIN, y=110, boy=86, alt="", cx=W / 2):
    """Başlık kartı (1–2 satır); cx: kartın yatay merkezi."""
    def ciz(t):
        im = yeni(); d = ImageDraw.Draw(im)
        fs = [sigdir(d, s, boy, 1600) for s in satirlar]
        gen = max([d.textlength(s, font=f) for s, f in zip(satirlar, fs)] + ([d.textlength(alt, font=fi(40))] if alt else [])) + 120
        ara = int(boy * 1.38)
        yuk = ara * len(satirlar) + 50 + (60 if alt else 0)
        kutu(d, cx - gen / 2, y, cx + gen / 2, y + yuk, renk)
        for k, (s, f) in enumerate(zip(satirlar, fs)):
            orta(d, cx, y + 25 + ara * k + ara / 2 - 4, s, f, renk if k == 0 else BEYAZ)
        if alt:
            orta(d, cx, y + yuk - 45, alt, fi(40), SOLUK)
        return im, min(1, t / .35)
    return ciz


def liste(baslik, maddeler, isaret=True, x=90, y=90, hiz=.55, t0=.3, anlar=None):
    """anlar: her maddenin belirme saniyesi (99 = bu cümlede gizli; kutu ölçüsü değişmez)."""
    def ciz(t):
        im = yeni(); d = ImageDraw.Draw(im)
        fb, fm = fa(60), fa(68)
        gen = max([d.textlength(baslik, font=fb)] + [d.textlength(m, font=fm) + 100 for m in maddeler]) + 110
        yuk = 130 + 104 * len(maddeler) + 20
        kutu(d, x, y, x + gen, y + yuk)
        d.text((x + 52, y + 24), baslik, font=fb, fill=SOLUK)
        for k, m in enumerate(maddeler):
            if t < (anlar[k] if anlar else t0 + k * hiz):
                break
            yy = y + 140 + 104 * k
            if isaret:
                d.line([(x + 56, yy + 46), (x + 76, yy + 66), (x + 112, yy + 26)], fill=ALTIN, width=11, joint="curve")
            else:
                d.ellipse([x + 66, yy + 34, x + 94, yy + 62], fill=ALTIN)
            d.text((x + 146, yy), m, font=fm, fill=BEYAZ)
        return im, min(1, t / .3)
    return ciz


def iki(sol, sol_alt, sag, sag_alt, alt="", y=500, alt_buyuk=False):
    def ciz(t):
        im = yeni(); d = ImageDraw.Draw(im)
        for k, (b, a, renk) in enumerate(((sol, sol_alt, BEYAZ), (sag, sag_alt, ALTIN))):
            if t < .1 + k * .8:
                continue
            x0 = 160 + k * 830
            kutu(d, x0, y, x0 + 770, y + 250, renk)
            orta(d, x0 + 385, y + 100, b, sigdir(d, b, 130, 700), renk)
            orta(d, x0 + 385, y + 202, a, sigdir(d, a, 46, 700), BEYAZ)
        if alt and alt_buyuk:  # KK tur 11: kutusuz ince başlık telefonda okunmuyordu
            kutu(d, 160, y - 165, 1760, y - 25, ALTIN)
            orta(d, W / 2, y - 95, alt, sigdir(d, alt, 104, 1500), ALTIN)
        elif alt:
            orta(d, W / 2, y - 44, alt, fa(52), ALTIN)
        return im, 1
    return ciz


def saat(t):
    im = yeni(); d = ImageDraw.Draw(im)
    kutu(d, 70, 70, 690, 800)
    cx, cy, r = 380, 410, 230
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(80, 92, 116), width=56)
    u = min(1, t / 1.0)
    for a0, a1 in ((-15, 30), (165, 210)):  # 24 saat çemberi: 00 üstte; şafak ≈ 05–08, akşam ≈ 17–20
        d.arc([cx - r, cy - r, cx + r, cy + r], a0, a0 + (a1 - a0) * u, fill=ALTIN, width=56)
    for s, x, y in (("00", cx, cy - 160), ("06", cx + 165, cy), ("12", cx, cy + 160), ("18", cx - 165, cy)):
        orta(d, x, y, s, fa(48), SOLUK)
    orta(d, cx, 120, "KURDUN VARDİYASI", fa(52), BEYAZ)
    orta(d, cx, 700, "ŞAFAK · AKŞAM ALACASI", fa(48), ALTIN)
    orta(d, cx, 760, "temsilî saat çemberi", fi(30), SOLUK)
    return im, min(1, t / .3)


def pati(d, cx, cy, s, renk, tirnak=True):
    d.ellipse([cx - .62 * s, cy + .10 * s, cx + .62 * s, cy + .98 * s], fill=renk)
    for dx, dy, a in ((-.70, -.28, .29), (-.27, -.82, .31), (.27, -.82, .31), (.70, -.28, .29)):
        x, y = cx + dx * s, cy + dy * s
        d.ellipse([x - a * s * .82, y - a * s * 1.15, x + a * s * .82, y + a * s * 1.15], fill=renk)
        if tirnak:
            ux, uy = x + dx * s * .12, y - a * s * 1.15
            d.polygon([(ux - .06 * s, uy - .07 * s), (ux + .06 * s, uy - .07 * s), (ux + dx * s * .05, uy - .30 * s)], fill=renk)


def iz_kart(t):
    im = yeni(); d = ImageDraw.Draw(im)
    kutu(d, 250, 60, 1670, 880)
    orta(d, W / 2, 150, "KURT İZİ Mİ · KÖPEK İZİ Mİ?", fa(92), ALTIN)
    pati(d, 660, 540, 210, BEYAZ)
    for k, m in enumerate(("DÖRT PARMAK", "TIRNAK İZİ", "UZUN-OVAL BİÇİM")):
        if t > .5 + k * .6:
            d.ellipse([1010, 376 + k * 130, 1038, 404 + k * 130], fill=ALTIN)
            d.text((1070, 345 + k * 130), m, font=fa(70), fill=BEYAZ)
    orta(d, W / 2, 815, "İri köpek de benzer iz bırakır: tek iz yetmez.", fi(42), SOLUK)
    return im, min(1, t / .3)


def olcu_kart(t):
    im = yeni(); d = ImageDraw.Draw(im)
    kutu(d, 250, 60, 1670, 880)
    pati(d, 640, 520, 230, BEYAZ)
    u = min(1, max(0, (t - .3) / .8))
    y0, y1 = 520 - 1.12 * 230 - 40, 520 + .98 * 230
    yb = y0 + (y1 - y0) * u
    d.line([(920, y0), (920, yb)], fill=ALTIN, width=10)
    for y in (y0, yb):
        d.line([(890, y), (950, y)], fill=ALTIN, width=10)
    orta(d, 1300, 360, "9–13 CM", fa(190), ALTIN)
    orta(d, 1300, 530, "YAKLAŞIK ÖN AYAK İZİ BOYU", fa(58), BEYAZ)
    orta(d, 1300, 620, "Kuzey Amerika kurtları", fi(42), SOLUK)
    orta(d, W / 2, 830, "temsilî çizim", fi(32), SOLUK)
    return im, min(1, t / .3)


def kesim(t):
    im = yeni(); d = ImageDraw.Draw(im)
    kutu(d, 330, 90, 1590, 620)
    orta(d, W / 2, 180, "ORMANDA KESİM", fa(100), ALTIN)
    for k in range(5):
        x = 500 + k * 230
        if t < .2 + k * .2:
            continue
        d.rectangle([x - 60, 390, x + 60, 520], fill=(120, 86, 58))
        d.ellipse([x - 60, 365, x + 60, 415], fill=(208, 170, 122), outline=(120, 86, 58), width=5)
        d.ellipse([x - 30, 377, x + 30, 402], outline=(150, 112, 78), width=4)
        d.line([(x - 90, 524), (x + 90, 524)], fill=SOLUK, width=5)
    orta(d, W / 2, 575, "Bolu · Düzce araştırması", fi(40), SOLUK)
    return im, min(1, t / .3)


def halka(yazi="", alt="", x=W * .5, y=H * .42, ileri=False):
    def ciz(t):
        im = yeni(); d = ImageDraw.Draw(im)
        for k in range(4):
            f = ((t + k * .45) % 1.8) / 1.8
            r = 90 + 620 * f
            d.arc([x - r, y - r, x + r, y + r], -40, 40, fill=ALTIN + (int(230 * (1 - f)),), width=14)
            if not ileri:
                d.arc([x - r, y - r, x + r, y + r], 140, 220, fill=ALTIN + (int(230 * (1 - f)),), width=14)
        if yazi:
            fb = fa(72)
            gen = max(d.textlength(yazi, font=fb), d.textlength(alt, font=fi(36))) + 110
            kutu(d, 80, 70, 80 + gen, 250 if alt else 200)
            d.text((132, 82), yazi, font=fb, fill=ALTIN)
            if alt:
                d.text((134, 188), alt, font=fi(36), fill=SOLUK)
        return im, min(1, t / .3)
    return ciz


def aile(t):
    im = yeni(); d = ImageDraw.Draw(im)
    kutu(d, 1010, 60, 1850, 620)
    def dugum(x, y, s, g):
        d.rounded_rectangle([x - g / 2, y - 52, x + g / 2, y + 52], radius=18, outline=ALTIN, width=5, fill=(20, 28, 46, 255))
        orta(d, x, y, s, fa(56), BEYAZ)
    dugum(1250, 160, "ANNE", 280); dugum(1610, 160, "BABA", 280)
    if t > .5:
        d.line([(1250, 214), (1250, 290), (1610, 290), (1610, 214)], fill=ALTIN, width=6)
        d.line([(1430, 290), (1430, 360)], fill=ALTIN, width=6)
    if t > .9:
        dugum(1430, 415, "YAVRULARI", 420)
        orta(d, 1430, 550, "kurt sürüsü = çoğunlukla aile", fi(40), SOLUK)
    return im, min(1, t / .3)


def aylar(t):
    im = yeni(); d = ImageDraw.Draw(im)
    kutu(d, 480, 70, 1440, 850)
    orta(d, 960, 150, "ULUMA SIKLIĞI", fa(80), BEYAZ)
    u = min(1, max(0, (t - .3) / 1.2))
    for x, ad, boy, renk in ((740, "MAYIS", 110, SOLUK), (1180, "ŞUBAT", 440, ALTIN)):
        d.rectangle([x - 110, 700 - boy * u, x + 110, 700], fill=renk)
        orta(d, x, 750, ad, fa(62), renk)
    if u > .95:
        orta(d, 1180, 225, "4 KAT", fa(70), ALTIN)
    orta(d, 960, 815, "Yellowstone · 11.000+ kayıt", fi(36), SOLUK)
    return im, min(1, t / .3)


def yuva(t):
    im = yeni(); d = ImageDraw.Draw(im)
    kutu(d, 330, 70, 1590, 860)
    orta(d, W / 2, 150, "YUVA: KÖKÜN YA DA KAYANIN ALTI", sigdir(d, "YUVA: KÖKÜN YA DA KAYANIN ALTI", 76, 1150), ALTIN)
    d.rectangle([420, 450, 1500, 760], fill=(92, 68, 48))
    d.rectangle([420, 430, 1500, 462], fill=(96, 128, 62))
    d.rectangle([680, 250, 760, 450], fill=(132, 96, 64))  # gövde
    for uc in ((560, 640), (650, 710), (800, 660), (900, 590)):
        d.line([(720, 440), ((720 + uc[0]) / 2, 500), uc], fill=(150, 112, 76), width=24, joint="curve")
    if t > .5:
        d.pieslice([700, 520, 1020, 840], 180, 360, fill=(18, 12, 10))
        d.rectangle([700, 680, 1020, 720], fill=(18, 12, 10))
    d.ellipse([1090, 300, 1440, 520], fill=(120, 126, 136))
    orta(d, W / 2, 815, "temsilî çizim", fi(32), SOLUK)
    return im, min(1, t / .3)


def goz(durum, ust, alt):
    def ciz(t):
        im = yeni(); d = ImageDraw.Draw(im)
        kutu(d, 330, 80, 1590, 700)
        orta(d, W / 2, 170, ust, sigdir(d, ust, 90, 1150), ALTIN)
        u = min(1, max(0, (t - .4) / 1.4))
        mavi, sari = (86, 148, 214), (224, 168, 52)
        for x in (700, 1220):
            if durum == "kapali":
                d.arc([x - 150, 260, x + 150, 440], 20, 160, fill=BEYAZ, width=18)
                for a in (-80, 0, 80):
                    d.line([(x + a, 436), (x + a * 1.2, 478)], fill=BEYAZ, width=10)
                continue
            renk = mavi if durum == "mavi" else tuple(int(mavi[i] + (sari[i] - mavi[i]) * u) for i in range(3))
            d.ellipse([x - 170, 285, x + 170, 505], fill=(30, 26, 22), outline=BEYAZ, width=8)
            d.ellipse([x - 100, 295, x + 100, 495], fill=renk)
            d.ellipse([x - 40, 355, x + 40, 435], fill=(12, 10, 8))
            d.ellipse([x - 52, 330, x - 22, 360], fill=BEYAZ)
        orta(d, W / 2, 615, alt, sigdir(d, alt, 62, 1150), BEYAZ)
        return im, min(1, t / .3)
    return ciz


def alanlar(t):
    im = yeni(); d = ImageDraw.Draw(im)
    kutu(d, 380, 60, 1540, 870)
    orta(d, W / 2, 140, "KOMŞU SÜRÜLERİN ALANLARI", fa(76), BEYAZ)
    d.ellipse([500, 240, 1100, 760], fill=ALTIN + (90,), outline=ALTIN, width=8)
    d.ellipse([820, 240, 1420, 760], fill=(90, 160, 220, 90), outline=(120, 190, 240), width=8)
    x = 640 + 120 * math.sin(t * 1.4); y = 460 + 90 * math.cos(t * 1.1)
    d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=ALTIN)
    x2 = 1280 + 90 * math.sin(t * 1.2 + 2); y2 = 520 + 100 * math.cos(t * 1.5 + 1)
    d.ellipse([x2 - 22, y2 - 22, x2 + 22, y2 + 22], fill=(120, 190, 240))
    orta(d, W / 2, 815, "üst üste binebilir · temsilî şema", fi(36), SOLUK)
    return im, min(1, t / .3)


def yavru4(t):
    im = yeni(); d = ImageDraw.Draw(im)
    kutu(d, 330, 70, 1590, 640)
    orta(d, W / 2, 155, "YUVADAN ÇIKAN 4 YAVRU", fa(80), BEYAZ)
    for k in range(4):
        solgun = k == 3 and t > 1.3
        pati(d, 600 + 240 * k, 340, 78, (78, 86, 104) if solgun else ALTIN, tirnak=False)
    if t > 1.3:
        orta(d, W / 2, 500, "YIL SONUNA ORTALAMA 3'Ü ULAŞIYOR", sigdir(d, "YIL SONUNA ORTALAMA 3'Ü ULAŞIYOR", 68, 1150), ALTIN)
    orta(d, W / 2, 590, "Yellowstone", fi(36), SOLUK)
    return im, min(1, t / .3)


def isirik(t):
    im = yeni(); d = ImageDraw.Draw(im)
    kutu(d, 300, 100, 1620, 800, KIRMIZI)
    orta(d, W / 2, 190, "ISIRIK YA DA TIRMIK OLURSA", fa(82), BEYAZ)
    # damla (su) + sabun
    d.polygon([(640, 300), (560, 440), (720, 440)], fill=(96, 170, 230))
    d.ellipse([555, 375, 725, 545], fill=(96, 170, 230))
    d.rounded_rectangle([860, 400, 1060, 520], radius=44, fill=(236, 226, 200))
    for x, y, r in ((900, 360, 24), (960, 320, 36), (1030, 365, 18)):
        d.ellipse([x - r, y - r, x + r, y + r], outline=BEYAZ, width=6)
    if t > .8:  # sağlık kuruluşu: artı
        d.rectangle([1280, 310, 1360, 550], fill=KIRMIZI); d.rectangle([1200, 390, 1440, 470], fill=KIRMIZI)
    orta(d, 810, 640, "BOL SU VE SABUN", fa(70), ALTIN)
    orta(d, 1320, 640, "SAĞLIK KURULUŞU", fa(62), ALTIN)
    return im, min(1, t / .3)


def isim(ust, alt, x=80, y=680):
    def ciz(t):
        im = yeni(); d = ImageDraw.Draw(im)
        gen = max(d.textlength(ust, font=fa(72)), d.textlength(alt, font=fi(40))) + 110
        ay = alt_satir(122, 12, ust, fa(72), alt, fi(40))
        kutu(d, x, y, x + gen, y + ay + 68)
        d.text((x + 52, y + 12), ust, font=fa(72), fill=ALTIN)
        d.text((x + 54, y + ay), alt, font=fi(40), fill=BEYAZ)
        return im, max(0, min(1, (t - .4) / .35))
    return ciz


def secim(t):
    """Seri oylaması: kartlar solda; sağ yarı bitiş ekranı için boş."""
    im = yeni(); d = ImageDraw.Draw(im)
    for k, (foto, ad, kes) in enumerate((("px", "YABAN DOMUZU MU?", None), ("coban", "ÇOBAN KÖPEĞİ Mİ?", None))):
        if t < k * .8:
            continue
        y = 60 + k * 410
        if not hasattr(secim, "f"):
            secim.f = {}
        if k not in secim.f:
            if foto == "px":
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "3", "-i", str(F / "px_domuz_b.mp4"), "-frames:v", "1", str(GR / "_domuz.png")], check=True)
                g = Image.open(GR / "_domuz.png").convert("RGB").crop((420, 320, 1420, 882))
            else:
                g = Image.open(K / "gorseller" / "kopek_kangal.jpg").convert("RGB")
                w, h = g.size
                g = g.crop((int(w * .08), int(h * .20), int(w * .92), int(h * .20 + w * .84 * .5625)))
            secim.f[k] = g.resize((640, 360), Image.LANCZOS)
        im.paste(secim.f[k], (80, y))
        d.rectangle([80, y, 720, y + 360], outline=ALTIN, width=6)
        d.rectangle([80, y + 270, 720, y + 360], fill=KOYU + (230,))
        orta(d, 400, y + 312, ad, fa(56), BEYAZ)
    return im, 1


def yukari(f, dy=40):
    """Kartı yukarı al: alt şerit altyazıya kalsın."""
    def ciz(t):
        im, a = f(t)
        yeni_ = yeni()
        yeni_.paste(im.crop((0, dy, W, H)), (0, 0))
        return yeni_, a
    return ciz


def kucult(f, o, ax=60, ay=60):
    """Kart katmanını (ax, ay) köşesine doğru küçült: kart yüze değmesin."""
    def ciz(t):
        im, a = f(t)
        yeni_ = yeni()
        yeni_.paste(im.resize((round(W * o), round(H * o)), Image.LANCZOS), (round(ax * (1 - o)), round(ay * (1 - o))))
        return yeni_, a
    return ciz


def burun_kart(t):
    """Sol üstte küçük kart: kurt sağ yarıda, yüzü açık kalır."""
    im = yeni(); d = ImageDraw.Draw(im)
    kutu(d, 60, 60, 700, 330)
    d.text((104, 70), "BİNLERCE KAT", font=fa(100), fill=ALTIN)
    d.text((106, 210), "daha güçlü burun", font=fa(52), fill=BEYAZ)
    d.text((106, 280), "insanınkine göre · tahmin", font=fi(30), fill=SOLUK)
    return im, min(1, t / .35)


def kopek_iz(t):
    """Net köpek izi: dört parmak ve taban yastığı altın halkayla (koordinatlar inat_iz_kopek_net karesine göre)."""
    im = yeni(); d = ImageDraw.Draw(im)
    halkalar = ((585, 449, 70, 95), (756, 257, 80, 105), (950, 202, 80, 105), (1140, 387, 72, 95), (862, 712, 190, 150))
    for k, (x, y, rx, ry) in enumerate(halkalar):
        u = min(1, max(0, (t - .2 - k * .25) / .25))
        if u > 0:
            d.arc([x - rx, y - ry, x + rx, y + ry], -90, -90 + 360 * u, fill=(10, 12, 18, 255), width=17)
            d.arc([x - rx + 4, y - ry + 4, x + rx - 4, y + ry - 4], -90, -90 + 360 * u, fill=ALTIN + (255,), width=9)
    return im, 1


_HARITA = {}


def harita_ic(t):
    """Sağ üstte hareketli güzergâh haritası (klipler/harita_gps_izi.mp4): zeminde yürüyen kurt büyük kalır."""
    k = min(int(t * FPS), 7 * FPS)
    if k not in _HARITA:
        b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{k / FPS:.3f}", "-i", str(KL / "harita_gps_izi.mp4"), "-frames:v", "1",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        _HARITA[k] = Image.frombytes("RGB", (W, H), b).crop((340, 30, 1890, 850)).resize((720, 381), Image.LANCZOS)
    im = yeni(); d = ImageDraw.Draw(im)
    x, y = W - 720 - 36, 36
    im.paste(_HARITA[k], (x, y))
    d.rectangle([x - 3, y - 3, x + 722, y + 383], outline=ALTIN, width=5)
    d.text((x + 16, y + 345), "temsilî güzergâh", font=fi(26), fill=BEYAZ)
    return im, 1


KOKU = ("BİR KOKUDAN", ["CİNSİYET", "NE YEDİĞİ", "NE ZAMAN GEÇTİĞİ"])
DIK = ("KURT BELİRİRSE", ["KOLLARINI SALLA", "SESİNİ YÜKSELT", "YÜZÜN DÖNÜK ÇEKİL"])
DORT = ("DÖRT İZ TEK CEVAP", ["ALACAKARANLIK", "İNSANDAN UZAK", "KOKU VE ULUMA", "GENİŞ ALAN"])


# ---------------- grafik listesi ----------------
def uyari(s1, s2="", cx=W / 2):
    return serit([s1] + ([s2] if s2 else []), KIRMIZI, y=90, boy=92, cx=cx)


def birlesik(*c):
    def ciz(t):
        taban = yeni()
        for f in c:
            im, a = f(t)
            if a < 1:
                im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
            taban.alpha_composite(im)
        return taban, 1
    return ciz


GRAFIK = {
    "gr_kanca_1600": kucult((lambda f: (lambda t: (f(t)[0], 1)))(rakam("1.600 KM", "GÖRÜNMEYEN GEZGİN", "temsilî görüntü", renk=KIRMIZI, x=70, y=70)), .83, 70, 70),
    "gr_sarikamis": isim("SARIKAMIŞ · KARS", "görüntü temsilîdir", x=1290, y=60),
    "gr_harita_ic": harita_ic,
    "gr_isim_kuzeydoga": isim("KUZEYDOĞA DERNEĞİ", "Sarıkamış'ta kurtları izliyor", y=60),
    "gr_edirne": iki("1.674 KM", "EDİRNE - KARS ARASI", "1.600 KM", "KURDUN 6 AYDA YÜRÜDÜĞÜ", alt="YAKLAŞIK", y=500),
    "gr_saat": kucult(saat, .80),
    "gr_kesim": kucult(kesim, .62, 40, 40),
    "gr_bolu": serit(["BOLU · DÜZCE"], alt="kesimin sürdüğü alanlarda kurt kaydı yok"),
    "gr_1100m": rakam("1.100 M+", "KAYITLARIN ÇOĞU", "Bolu · Düzce"),
    "gr_uzak": serit(["YOK DEĞİL", "UZAK DURUYOR"], y=90, boy=110),
    "gr_kars": kucult(liste("KARS'TA VERİCİLİ KURTLARIN BAZILARI", ["ARAÇ ÇARPMASI", "SİLAH"], isaret=False), .75),
    "gr_koku": kucult(liste(*KOKU, anlar=[.3, 2.2, 99]), .9),
    "gr_koku3": kucult(liste(*KOKU, anlar=[0, 0, .5]), .9),
    "gr_kopek_iz": kopek_iz,
    "gr_11bin": rakam("11.000+", "ULUMA KAYDI", "Yellowstone"),
    "gr_burun": burun_kart,
    "gr_tasma": isim("TASMA KAMERASI", "Alaska araştırması", x=60, y=60),
    "gr_dalga": halka(x=W * .65, y=H * .24, ileri=True),
    "gr_dalga2": halka(x=W * .70, y=H * .46, ileri=True),
    "gr_uluma1": halka("ULUMA", "haber · toprak · toplanma", x=W * .76, y=H * .44, ileri=True),
    "gr_mesafe": kucult(iki("11 KM", "ORMANDA", "16 KM", "AÇIK ALANDA", alt="ULUMA KAÇ KİLOMETREDEN DUYULUR?", y=220, alt_buyuk=True), .62, 40, 40),
    "gr_iz": yukari(iz_kart), "gr_olcu": yukari(olcu_kart),
    "gr_tek_iz": uyari("TEK İZE BAKIP KARAR VERME", "İNSAN İZİ DE VAR MI?"),
    "gr_428": rakam("428 KM²", "ORTALAMA AİLE ALANI", "Yellowstone"),
    "gr_alanlar": yukari(alanlar),
    "gr_dortiz": liste("KURDU GİZLEYEN DÖRT İZ", ["GECE", "UTANGAÇLIK", "BURUN", "MESAFE"]),
    "gr_38": isim("SARIKAMIŞ KURDU", "4 yaş · 38 kg", y=160),
    "gr_istanbul": serit(["İSTANBUL'DAN BÜYÜK", "dolaştığı alan"], y=40, boy=80),
    "gr_aile": aile,
    "gr_uluma2": kucult(halka("SINIR", "idrar izi ve uluma: aileye ait toprak", x=W * .76, y=H * .42, ileri=True), .9),
    "gr_aylar": yukari(aylar),
    "gr_yuva": yukari(yuva),
    "gr_nisan": rakam("NİSAN", "ORTASI", "Yellowstone'da yavrular çoğunlukla bu sırada doğar"),
    "gr_goz_kapali": goz("kapali", "YENİ DOĞAN YAVRU", "GÖZLERİ KAPALI"),
    "gr_12gun": rakam("12–14", "GÜN SONRA GÖZLER AÇILIYOR"),
    "gr_goz_mavi": goz("mavi", "İLK BAKIŞ", "MAVİ GÖZ"),
    "gr_goz_sari": goz("degisir", "BÜYÜDÜKÇE", "AÇIK SARI · ALTIN · KAHVERENGİ"),
    "gr_tahmin": serit(["DURDUR · TAHMİN ET", "Bir kurt bir günde kaç kilometre?"], KIRMIZI, y=80, boy=100),
    "gr_sut": rakam("5–9", "HAFTA SÜT EMİYOR"),
    "gr_4yavru": yavru4,
    "gr_uluma3": halka(),
    "gr_2yas": rakam("2 YAŞ", "SÜRÜDEN AYRILMA (ORTALAMA)", "Yellowstone · fotoğraf temsilî"),
    "gr_48": rakam("48 KM", "BİR GÜNDE (EN ÇOK)"),
    "gr_66": rakam("66 KM", "EN AZ ORTALAMA UZAKLAŞMA", "İtalya Alpleri · düz çizgide"),
    "gr_517": rakam("517 KM+", "EN UZUN YOLCULUK", "İtalya Alpleri · düz çizgide"),
    "gr_meksika": rakam("1.200 KM+", "İKİ AYDA", "Meksika kurdu · ABD · görüntü temsilî"),
    "gr_donus": serit(["KUZEYE GİTTİ", "sonra doğduğu topraklara döndü"], y=80, boy=96, alt="Meksika kurdu"),
    "gr_yas": iki("4–5 YIL", "ORTALAMA ÖMÜR", "12,5 YIL", "KAYITLI EN YAŞLI", alt="YELLOWSTONE", y=520),
    "gr_kacma": uyari("KOŞMA", "SIRTINI DÖNME", cx=1500),  # kurdun başı solda
    "gr_dik": liste(*DIK, anlar=[.3, 2.4, 99]),
    "gr_dik3": liste(*DIK, anlar=[0, 0, .6]),
    "gr_besleme": uyari("ASLA BESLEME", cx=430),  # kurdun başı sağda
    "gr_haber": serit(["TUHAF DAVRANIYORSA", "UZAKLAŞ · YETKİLİYE HABER VER"], KIRMIZI, y=80, boy=80),
    "gr_isirik": isirik,
    "gr_dortiz2a": serit(["DÖRT İZ, TEK CEVAP"], y=24),
    "gr_dortiz2b": liste(*DORT, anlar=[.2, 2.2, 99, 99], y=150),
    "gr_dortiz2c": liste(*DORT, anlar=[0, 0, 1.2, 99], y=150),
    "gr_dortiz2": liste(*DORT, anlar=[0, 0, 0, .6], y=150),
    "gr_secim": secim,
    "gr_komsu": serit(["KOMŞUNU TANI"], y=24, boy=104),
}


# ---------------- cümle → çekim ----------------
def Ft(ad, a=(.5, .5, 1.0), b=(.5, .5, .85), et="Temsilî fotoğraf", **ek):
    return P(ad, a=a, b=b, etiket=et, **ek)


# iNaturalist vahşi kurt fotoğrafları (kadraj: yüz ve bacaklar içeride)
def tasmali(pay=1.0, **k): return Ft("inat_vahsi_tasmali", (.5, .48, 1.0), (.43, .43, .85), pay=pay, **k)
def karda(pay=1.0, **k): return Ft("inat_vahsi_kar", (.52, .55, .95), (.6, .6, .62), pay=pay, **k)
def denali(pay=1.0, **k): return Ft("inat_vahsi_denali", (.52, .55, .95), (.55, .56, .72), pay=pay, **k)
def bakis(pay=1.0, **k): return Ft("inat_vahsi_bakis", (.55, .5, 1.0), (.5, .42, .76), pay=pay, **k)
def alaska(pay=1.0, et="Temsilî fotoğraf", **k): return Ft("inat_vahsi_alaska", (.48, .55, 1.0), (.55, .5, .76), et=et, pay=pay, **k)
def kiyida(pay=1.0, **k): return Ft("inat_vahsi_kiyi", (.5, .56, .9), (.47, .6, .62), pay=pay, **k)
def siyah(pay=1.0, **k): return Ft("inat_vahsi_siyah", (.46, .52, .85), (.42, .5, .62), pay=pay, **k)
def ormanda(pay=1.0, **k): return Ft("inat_vahsi_orman", (.43, .57, .72), (.4, .56, .52), pay=pay, **k)
def hint(pay=1.0, **k): return Ft("inat_vahsi_hint", (.55, .53, .95), (.56, .52, .74), pay=pay, **k)
def BG(spec):
    return spec

def yol2(pay=1.0): return Ft("inat_vahsi_yol2", (.45, .55, .95), (.4, .5, .72), pay=pay)
def cakil(pay=1.0): return Ft("inat_vahsi_cakil", (.5, .52, .9), (.48, .52, .66), pay=pay)
def kutukluk(pay=1.0): return Ft("inat_vahsi_kutukluk", (.5, .5, 1.0), (.47, .45, .72), pay=pay)
def cali(pay=1.0, et="Temsilî fotoğraf"): return Ft("inat_vahsi_cali", (.5, .56, .95), (.46, .56, .7), et=et, pay=pay)
def orman2(pay=1.0): return Ft("inat_vahsi_orman2", (.58, .55, .9), (.63, .57, .62), pay=pay)
def kutuk(pay=1.0): return Ft("inat_vahsi_kutuk", (.52, .52, .95), (.55, .5, .72), pay=pay)
def siyah_yol(pay=1.0): return Ft("inat_yeni_siyah", (.52, .6, .8), (.48, .62, .62), pay=pay)
def cayir(pay=1.0): return Ft("inat_yeni_cayir", (.48, .62, .88), (.54, .61, .74), pay=pay)
def karda_kosan(pay=1.0): return Ft("inat_yeni_kar", (.5, .55, .92), (.45, .54, .78), pay=pay)
def y_su(pay=1.0): return Ft("inat_yeni_su", (0.5, 0.55, 0.64), (0.5, 0.54, 0.55), pay=pay)
def y_bakan(pay=1.0): return Ft("inat_yeni_bakan", (0.5, 0.47, 0.92), (0.5, 0.43, 0.78), pay=pay)
def y_siyahbakan(pay=1.0): return Ft("inat_yeni_siyahbakan", (0.48, 0.55, 0.84), (0.44, 0.5, 0.66), pay=pay)
def y_suru(pay=1.0): return Ft("inat_yeni_suru", (0.52, 0.5, 0.95), (0.54, 0.5, 0.84), pay=pay)
def y_kutukte(pay=1.0): return Ft("inat_yeni_kutukte", (0.48, 0.45, 0.92), (0.46, 0.46, 0.88), pay=pay)
def y_yavrulu(pay=1.0): return Ft("inat_yeni_yavrulu", (0.5, 0.6, 0.77), (0.49, 0.63, 0.66), pay=pay)
def y_karda(pay=1.0): return Ft("inat_yeni_karda", (0.52, 0.47, 0.62), (0.5, 0.47, 0.52), pay=pay)
def y_ikili(pay=1.0): return Ft("inat_yeni_ikili", (0.47, 0.55, 0.88), (0.46, 0.56, 0.82), pay=pay)
def y_ayakta(pay=1.0): return Ft("inat_yeni_ayakta", (0.53, 0.5, 0.74), (0.55, 0.48, 0.6), pay=pay)
def y_yolda(pay=1.0): return Ft("inat_yeni_yolda", (0.42, 0.48, 0.92), (0.44, 0.47, 0.86), pay=pay)
def y_gece(pay=1.0): return Ft("inat_yeni_gece", (0.56, 0.49, 0.84), (0.62, 0.5, 0.7), pay=pay)
def y_orman(pay=1.0): return Ft("inat_yeni_orman", (0.48, 0.52, 0.76), (0.5, 0.52, 0.66), pay=pay)
def vericili(pay=1.0): return Ft("inat_yeni_verici", (.5, .46, .8), (.5, .43, .68), pay=pay)
def italya_c(pay=1.0): return Ft("inat_italya_c", (.51, .48, .78), (.52, .51, .63), pay=pay)
def kaya(pay=1.0): return Ft("inat_vahsi_kaya", (.54, .52, .95), (.55, .45, .68), pay=pay)
def yellow(pay=1.0): return Ft("inat_vahsi_yellow", (.53, .5, .8), (.53, .46, .52), pay=pay)
def kars(pay=1.0): return Ft("inat_vahsi_kars", (.55, .55, .9), (.66, .56, .55), pay=pay)


C = [
 # pay = o planın hedef süresi (sn); video.py cümle süresine oranlar. Dizin = cümle no (89).
 # 0
 [G("gr_kanca_1600", V("px_kurt_c", 25.15, 0.0, .14, 2.0), pay=2.0), G("gr_sarikamis", P("inat_vahsi_bakis", a=(.45, .42, .8), b=(.42, .38, .66)), pay=2.3)],
 # 1
 [G("gr_harita_ic", V("px_kurt_a", 8.3), etiket="Temsilî görüntü")],
 # 2
 [P("inat_vahsi_tasmali", a=(.5, .58, 1.0), b=(.45, .6, .86), etiket="Temsilî fotoğraf", pay=2.2), V("px_kurt_j", 7.4, .7, .5, 1.25, zoom=[1.0, 1.06], etiket="Temsilî görüntü", pay=2.1)],
 # 3
 [G("gr_edirne", M("harita_edirne_kars"), pay=2.8), V("px_kurt_e", 9.0, .2, .3, 1.4, etiket="Temsilî görüntü", pay=1.8)],
 # 4
 [V("px_koy_b", 6.0, zoom=[1.0, 1.08]), siyah_yol()],
 # 5
 [y_su(), y_siyahbakan()],
 # 6
 [V("px_iz_a", 2.0, zoom=[1.0, 1.12]), vericili()],
 # 7
 [P("inat_vahsi_cali", a=(.45, .56, .7), b=(.44, .56, .56), etiket="Temsilî fotoğraf", pay=2.2), karda_kosan(pay=2.6)],
 # 8
 [G("gr_saat", V("px_kurt_g", 14.0, .0, .2, 1.35)), V("px_kurt_g", 22.4, .2, .25, 1.8, zoom=[1.0, 1.06])],
 # 9
 [P("inat_vahsi_orman", a=(.37, .55, .56), b=(.37, .55, .46), etiket="Temsilî fotoğraf"), V("px_koy_c", 1.0, zoom=[1.0, 1.1])],
 # 10
 [italya_c(), P("inat_yavru_cayir", a=(.55, .53, .48), b=(.55, .53, .4), etiket="Temsilî fotoğraf")],
 # 11
 [G("gr_kesim", V("px_kurt_f", 0.3, .55, 0.0, 1.3), etiket="Temsilî görüntü")],
 # 12
 [M("harita_bolu_duzce", pay=2.3), G("gr_bolu", V("px_yol_c", 3.0), pay=2.0)],
 # 13
 [G("gr_kars", P("inat_vahsi_kars", a=(.45, .55, .62), b=(.46, .55, .52)), etiket="Temsilî fotoğraf"), V("px_yol_a", 5.0, zoom=[1.0, 1.1])],
 # 14
 [V("px_kurt_h", 2.2, .3, .25, 1.6, zoom=[1.0, 1.1])],
 # 15
 [y_siyahbakan()],
 # 16
 [V("px_beyaz_d", 9.0, .5, .5, 1.15, zoom=[1.0, 1.08], etiket="Temsilî görüntü")],
 # 17
 [G("gr_koku", V("px_kurt_j", 14.6, .65, 1.0, 1.6), pay=3.5), hint(2.2)],
 # 18
 [G("gr_koku3", V("px_kurt_c", 14.0, .0, .2, 1.6), pay=3.0), V("px_iz_c", 4.0, zoom=[1.0, 1.1], pay=1.7)],
 # 19
 [y_bakan()],
 # 20
 [G("gr_burun", V("px_kurt_d", 0.3, .5, .3, 1.2), pay=3.0), G("gr_burun", P("inat_vahsi_alaska", a=(.5, .52, 1.0), b=(.52, .48, .84)), ofs=3.0, etiket="Temsilî fotoğraf", pay=2.3)],
 # 21
 [V("px_kurt_e", 3.0, .3, .2, 1.25, etiket="Temsilî görüntü"), V("px_kar_d", 9.0, zoom=[1.0, 1.1])],
 # 22
 [G("gr_uluma1", V("px_kurt_uluma", 0.0, .8, .2, 1.25)), cayir()],
 # 23
 [y_suru(3.5), G("gr_dalga", V("px_manzara_b", 10.0), pay=3.4)],
 # 24
 [P("inat_vahsi_kaya", a=(.56, .46, .56), b=(.56, .45, .45), etiket="Temsilî fotoğraf", pay=2.1), G("gr_mesafe", V("px_kurt_f", 3.8, .1, .5, 1.2), etiket="Temsilî görüntü", pay=3.0), y_ikili(1.7)],
 # 25
 [V("px_iz_c", 0.0, .5, .5, 1.15, zoom=[1.0, 1.1], pay=2.2), V("px_kurt_d", 9.4, .5, .3, 1.3, zoom=[1.0, 1.06], etiket="Temsilî görüntü", pay=2.0)],
 # 26
 [P("inat_iz_insan", a=(.68, .56, .66), b=(.68, .59, .6), etiket="Kurt izi", pay=2.0), G("gr_olcu", P("inat_iz_insan", a=(.68, .56, .66), b=(.68, .59, .6)), pay=3.8)],
 # 27
 [G("gr_kopek_iz", P("inat_iz_kopek_net", a=(.5, .5, 1.0), b=(.5, .5, .94)), etiket="Köpek izi", pay=2.5), P("kopek_kangal", a=(.5, .46, .9), b=(.5, .42, .72), etiket="İri köpek · temsilî", pay=1.3)],
 # 28
 [V("px_iz_b", 6.0, zoom=[1.0, 1.1], etiket="Temsilî görüntü", pay=2.6), G("gr_tek_iz", V("px_iz_a", 8.0), pay=3.2)],
 # 29
 [y_suru(), V("px_kar_c", 0.5)],
 # 30
 [G("gr_428", V("px_manzara_a", 7.0)), V("px_manzara_a", 1.0, .3, .6, 1.4)],
 # 31
 [G("gr_alanlar", V("px_manzara_c", 20.0), pay=3.5), kutukluk(2.9)],
 # 32
 [G("gr_38", M("harita_gps_donus"), pay=2.4), V("px_kurt_h", 4.0, .35, .25, 1.4, etiket="Temsilî görüntü", pay=2.3)],
 # 33
 [G("gr_istanbul", M("harita_gps_alan"), pay=2.5), y_karda(2.1)],
 # 34
 [V("gercek_lamar_surusu_c", 1.0, .15, .87, 2.8, zoom=[1.0, 1.1]), V("px_kurt_j", 0.0, .6, .4, 1.25, zoom=[1.0, 1.06], etiket="Temsilî görüntü")],
 # 35
 [y_yavrulu()],
 # 36
 [P("inat_meksika_e", a=(.33, .45, .66), b=(.36, .42, .56), etiket="Temsilî fotoğraf")],
 # 37
 [P("inat_meksika_b", a=(.5, .45, 1.0), b=(.45, .4, .82), etiket="Meksika kurtları · temsilî", pay=2.8), G("gr_aile", V("px_beyaz_d", 0.3, .9, .5, 1.35), pay=3.0, etiket="Temsilî görüntü")],
 # 38
 [V("px_kurt_a", 0.3, .2, .4, 1.15, etiket="Temsilî görüntü"), P("inat_meksika_c", a=(.56, .55, .86), b=(.57, .52, .66), etiket="Temsilî fotoğraf")],
 # 39
 [y_orman(), V("px_kurt_d", 3.0, .4, .4, 1.3, zoom=[1.0, 1.06], etiket="Temsilî görüntü")],
 # 40
 [G("gr_uluma2", P("inat_vahsi_bakis", a=(.34, .48, .82), b=(.34, .44, .7)), etiket="Temsilî fotoğraf")],
 # 41
 [y_ayakta(), V("px_manzara_c", 10.0, zoom=[1.0, 1.1])],
 # 42
 [V("px_kurt_uluma", 0.4, .8, .2, 1.45, etiket="Temsilî görüntü")],
 # 43
 [G("gr_11bin", P("inat_vahsi_yellow", a=(.53, .5, .8), b=(.53, .46, .56)), etiket="Temsilî fotoğraf", pay=2.5), hint(1.6)],
 # 44
 [G("gr_aylar", V("px_kar_a", 12.0), pay=3.0), V("px_kar_d", 3.0, zoom=[1.0, 1.1], pay=1.7)],
 # 45
 [G("gr_nisan", V("px_manzara_e", 20.0), pay=2.4), y_yavrulu(2.6)],
 # 46
 [P("inat_in_a", a=(.5, .55, 1.0), b=(.55, .58, .62), etiket="Kurt yuvası · Montana"), P("inat_in_b", a=(.5, .62, 1.0), b=(.5, .66, .82), etiket="Kurt yuvası · temsilî")],
 # 47
 [V("px_beyaz_c", 0.2, .5, .5, 1.0, zoom=[1.0, 1.08], etiket="Temsilî görüntü"), V("px_beyaz_c", 3.5, .45, .4, 1.5, zoom=[1.0, 1.08], etiket="Temsilî görüntü")],
 # 48
 [V("px_beyaz_c", 5.0, .55, .5, 1.25, zoom=[1.0, 1.14], etiket="Temsilî görüntü")],
 # 49
 [karda()],
 # 50
 [G("gr_4yavru", V("px_manzara_a", 4.0)), G("gr_4yavru", V("px_manzara_b", 15.0), ofs=2.9)],
 # 51
 [P("inat_yavru_cayir", a=(.52, .5, .66), b=(.55, .52, .46), etiket="Temsilî fotoğraf"), orman2()],
 # 52
 [y_bakan(), V("px_manzara_c", 30.0)],
 # 53
 [V("gercek_lamar_surusu_c", 16.0, .15, .76, 2.5), V("px_geyik_c", 4.0, .3, .7, 1.3)],
 # 54
 [cakil(), denali()],
 # 55
 [G("gr_2yas", P("inat_vahsi_orman", a=(.33, .56, .6), b=(.34, .56, .52)), pay=3.0), V("px_yol_c", 1.0, pay=2.0)],
 # 56
 [V("px_beyaz_d", 4.0, .6, .5, 1.15, etiket="Temsilî görüntü")],
 # 57
 [V("px_kurt_a", 2.0, .15, .35, 1.7)],
 # 58
 [y_kutukte(), V("px_kar_c", 2.0, zoom=[1.0, 1.1])],
 # 59
 [siyah_yol(), italya_c()],
 # 60
 [y_orman(), V("px_koy_a", 3.0, zoom=[1.0, 1.08]), V("px_koy_d", 4.0, zoom=[1.0, 1.1])],
 # 61
 [y_ikili(), yol2()],
 # 62
 [G("gr_tahmin", V("px_koy_b", 10.0))],
 # 63
 [G("gr_48", V("px_kar_b", 18.0), pay=2.0), y_karda(1.5)],
 # 64
 [y_yolda(), P("inat_vahsi_alaska", a=(.55, .5, .85), b=(.6, .45, .62), etiket="Temsilî fotoğraf")],
 # 65
 [y_ayakta()],
 # 66
 [cakil()],
 # 67
 [M("harita_alpler", pay=2.8), Ft("inat_vahsi_kutukluk", (.5, .5, 1.0), (.47, .45, .72), pay=2.6), G("gr_66", P("inat_vahsi_kar", a=(.4, .55, .8), b=(.43, .55, .7)), etiket="Temsilî fotoğraf", pay=2.9)],
 # 68
 [G("gr_517", V("px_kar_c", 1.0))],
 # 69
 [P("inat_meksika_a", a=(.45, .55, .9), b=(.4, .52, .66), etiket="Meksika kurdu · temsilî"), G("gr_meksika", V("px_yol_b", 14.0))],
 # 70
 [G("gr_donus", V("px_yol_a", 60.0), pay=2.7), y_su(2.5)],
 # 71
 [V("px_kurt_f", 0.3, .2, .6, 1.2)],
 # 72
 [y_kutukte()],
 # 73
 [V("gercek_tasmali_kurt", 10.0, .54, .9, 2.2, zoom=[1.0, 1.12], etiket="Yellowstone · tasmalı kurt"), denali()],
 # 74
 [P("inat_meksika_e", a=(.32, .42, .62), b=(.36, .4, .5), etiket="Temsilî fotoğraf")],
 # 75
 [kutuk(), karda_kosan()],
 # 76
 [V("px_kar_a", 5.0, zoom=[1.0, 1.1]), y_yolda()],
 # 77
 [G("gr_kacma", P("inat_meksika_a", a=(.45, .55, .9), b=(.45, .55, .82)), etiket="Temsilî fotoğraf")],
 # 78
 [G("gr_dik", P("inat_vahsi_cali", a=(.38, .56, .8), b=(.38, .56, .72)), etiket="Temsilî fotoğraf", pay=2.7), G("gr_dik", V("px_iz_a", 13.0), ofs=2.7, pay=2.6)],
 # 79
 [G("gr_dik3", V("px_kurt_e", 12.0, .2, .9, 1.25), pay=2.5), G("gr_dik3", P("inat_vahsi_kiyi", a=(.33, .6, .8), b=(.33, .62, .7)), ofs=2.5, etiket="Temsilî fotoğraf", pay=2.3)],
 # 80
 [G("gr_besleme", P("inat_yeni_cayir", a=(.48, .62, .88), b=(.54, .61, .74)), etiket="Temsilî fotoğraf"), P("inat_vahsi_yol2", a=(.45, .55, .9), b=(.36, .55, .66), etiket="Temsilî görüntü")],
 # 81
 [M("harita_gps_izi", pay=2.6), kaya(2.4)],
 # 82
 [y_gece()],
 # 83
 [G("gr_dortiz2a", kars(), etiket="Temsilî fotoğraf")],
 # 84
 [G("gr_dortiz2b", V("gercek_tasmali_kurt", 11.5, .54, .9, 2.2), etiket="Yellowstone · tasmalı kurt"), G("gr_dortiz2c", V("px_kurt_c", 8.0, .0, .2, 1.6), etiket="Temsilî görüntü"), G("gr_dortiz2", V("px_manzara_b", 20.0), etiket="Temsilî görüntü")],
 # 85
 [P("inat_meksika_c", a=(.56, .52, .86), b=(.57, .47, .6), etiket="Temsilî fotoğraf", pay=2.3), V("px_kurt_h", 6.0, .35, .25, 1.4, etiket="Temsilî görüntü", pay=2.0)],
 # 86
 [P("inat_vahsi_orman2", a=(.58, .55, .86), b=(.63, .57, .55), etiket="Temsilî fotoğraf")],
 # 87
 [G("gr_secim", V("px_kar_b", 4.0)), G("gr_secim", V("px_kar_b", 10.0, .5, .5, 1.1), ofs=2.9)],
 # 88
 [G("gr_komsu", P("inat_yeni_verici", a=(.5, .36, .8), b=(.5, .33, .72)), etiket="Temsilî fotoğraf"), tasmali(), kiyida(), Ft("inat_meksika_b", a=(.5, .45, .95), b=(.42, .42, .75), et="Meksika kurtları · temsilî"), kutuk(), yellow()],
]
assert len(C) == len(CUM), (len(C), len(CUM))


# Kurguda kullanılamayacak kaynaklar (gerekçe: gorseller/kaynak_denetim.md). Biri kullanılırsa kurgu durur.
YASAK = {"inat_yavru_oyun", "inat_meksika_d", "inat_meksika_f", "inat_meksika_g", "inat_meksika_h", "inat_meksika_i",
         "inat_coban", "inat_vahsi_yol", "inat_vahsi_otlak", "inat_vahsi_siyah", "inat_italya_a", "inat_italya_b", "inat_italya_d", "inat_italya_e", "px_kurt_i",
         "px_beyaz_a", "px_beyaz_b", "px_beyaz_e", "px_beyaz_f", "px_kurt_b", "gercek_lamar_surusu_a", "gercek_tower_b"}


def yasak_denetimi(cekimler):
    """Plan kaynakları (grafik zemini ve kartın içine yapıştırılan fotoğraf dahil) yasak listede mi?"""
    hata = [f"c{i}_{j}: yasak kaynak {a}" for i, l in enumerate(C) for j, s in enumerate(l)
            for a in [s.get("bg", s)["src"]] + cekimler[i]["gorseller"][j].get("icindeki", [])
            if a.split("__")[0] in YASAK]
    kart = re.findall(r'"gorseller" / "([a-z0-9_]+)\.jpg"', Path(__file__).read_text())
    hata += [f"kart çiziminde yasak görsel {a}" for a in kart if a in YASAK]
    if hata:
        sys.exit("\n".join(hata))


# ---------------- üretim ----------------
def bag(src):
    return F / f"{src}.mp4"


def kesit_adi(s):
    ad = f"{s['src']}__{int(s['t'] * 10):03d}_{int(s['kz'] * 10)}_{int(s['kx'] * 100):02d}{int(s['ky'] * 100):02d}"
    p = KL / f"{ad}.mp4"
    if not p.is_symlink():
        p.symlink_to(f"../footage/{s['src']}.mp4")
    return ad


def arka_kareler(bg, n):
    """Grafik arka planı: n adet 1920x1080 RGB kare."""
    if bg["tur"] == "p":
        g = Image.open(K / "gorseller" / f"{bg['src']}.jpg").convert("RGB")
        dy = K / "derinlik" / f"{bg['src']}.png"  # 29.12.2026: derinlik hareketi (paralaks.py)
        der = None
        if dy.exists():
            sys.path.insert(0, str(K.parent))
            import paralaks
            der = paralaks.oku(dy)
        for i in range(n):
            p = i / max(1, n - 1)
            cx, cy, w = (a + (b - a) * p for a, b in zip(bg["a"], bg["b"]))
            gen = min(w, 1) * min(g.width, g.height * 16 / 9); yuk = gen * 9 / 16
            x0 = min(max(cx * g.width - gen / 2, 0), g.width - gen); y0 = min(max(cy * g.height - yuk / 2, 0), g.height - yuk)
            if der is not None:
                yield paralaks.kare(g, der, (x0, y0, x0 + gen, y0 + yuk), p, paralaks.yon(bg["src"]), W, H)
                continue
            yield g.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + gen, y0 + yuk))
        return
    yol = KL / f"{bg['src']}.mp4" if bg["tur"] == "m" else bag(bg["src"])
    kz = bg["kz"]
    vf = f"scale={round(W * kz)}:{round(H * kz)}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}:(iw-{W})*{bg['kx']}:(ih-{H})*{bg['ky']},fps={FPS}"
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(yol)]))
    t0 = max(0, min(bg["t"], dur - n / FPS - .1))  # kaynak yetmezse başa doğru kaydır
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(t0), "-i", str(yol), "-an", "-vf", vf, "-frames:v", str(n),
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    son = None
    for _ in range(n):
        b = p.stdout.read(W * H * 3)
        if len(b) == W * H * 3:
            son = Image.frombytes("RGB", (W, H), b)
        yield son
    p.stdout.close(); p.wait()


def grafik_uret(ad, gad, bg, uz, ofs):
    hedef = KL / f"{ad}.mp4"
    imza = hashlib.md5(json.dumps([gad, bg, round(uz, 2), ofs, IMZA], sort_keys=True).encode()).hexdigest()
    iz = GR / f"{ad}.imza"
    if hedef.exists() and iz.exists() and iz.read_text() == imza:
        return
    n = int(uz * FPS)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", str(hedef)], stdin=subprocess.PIPE)
    ciz = GRAFIK[gad]
    orta_kare = min(n - 1, int(min(4.2, uz - .1) * FPS))
    for i, arka in enumerate(arka_kareler(bg, n)):
        kat, a = ciz(ofs + i / FPS)
        if a < 1:
            kat.putalpha(kat.getchannel("A").point(lambda v: int(v * max(0, a))))
        kare = arka.copy()
        kare.paste(kat, (0, 0), kat)
        p.stdin.write(kare.tobytes())
        if i == orta_kare:
            kare.save(GR / f"{ad}.png")
    p.stdin.close()
    if p.wait():
        sys.exit("ffmpeg hatası " + ad)
    iz.write_text(imza)


IMZA = "v18"  # çizim kodu değişince artır ya da klipler/gr_*.mp4 sil


# Kurt yüzü içeren kaynaklar: iki ardışık plan da bunlardansa erime yok (çift yüz oluşuyor), düz kesme
KURT_YUZU = ("inat_vahsi_", "inat_meksika_", "inat_italya_", "inat_yeni_", "inat_yavru_", "px_kurt_", "px_beyaz_", "gercek_")


def _kurtlu(s):
    s = s["bg"] if s["tur"] == "g" else s
    return s["src"].startswith(KURT_YUZU)


def _kart_kutulari(spec, uz):
    """Grafik planında çizilen her şeyin (kart, halka) piksel maskesi: plan boyunca birleşim."""
    ciz = GRAFIK[spec["src"]]
    maske = Image.new("L", (W, H), 0)
    t = 0.0
    while t <= uz + .5:
        kat, a = ciz(spec.get("ofs", 0) + t)
        if a > 0:
            maske.paste(255, (0, 0), kat.getchannel("A").point(lambda v: 255 if v > 24 else 0))
        t += .1
    return maske


# Kartlı planların zemininde hayvanın baş kutusu (kulak + göz + burun), ekran pikseli (1920x1080), plan boyunca birleşim.
# [] = zeminde kartın örtebileceği hayvan yok. Anahtar zeminin kendisi: zemin/kadraj değişirse kutu yeniden tanımlanır.
YUZ = {
    "inat_yeni_cayir|0.48,0.62,0.88,0.54,0.61,0.74": [[1380, 30, 1720, 470]],
    "inat_yeni_verici|0.5,0.36,0.8,0.5,0.33,0.72": [[695, 235, 1285, 940]],
    "px_kurt_f|0.3,0.55,0,1.3": [[700, 470, 1190, 870]],
    "px_manzara_b|20,0.5,0.5,1": [],
    "px_kurt_c|14,0,0.2,1.6": [[760, 0, 1800, 1000]],
    "px_kurt_c|8,0,0.2,1.6": [[760, 0, 1800, 1000]],
    "px_beyaz_e|0.3,0.43,0.24,2": [[1200, 300, 1600, 700]],
    "inat_vahsi_kars|0.45,0.55,0.62,0.46,0.55,0.52": [[1080, 320, 1500, 640]],
    "px_kurt_f|3.8,0.1,0.5,1.2": [[1000, 320, 1550, 700]],
    "px_iz_a|8,0.5,0.5,1": [],
    "px_koy_b|10,0.5,0.5,1": [],
    "inat_meksika_a|0.45,0.55,0.9,0.45,0.55,0.82": [[400, 100, 900, 650]],
    "px_kurt_c|25.15,0,0.14,2": [[780, 0, 1720, 1080]],
    "inat_vahsi_bakis|0.45,0.42,0.8,0.42,0.38,0.66": [[640, 90, 1140, 520]],
    "px_kurt_a|8.3,0.5,0.5,1": [[220, 180, 720, 540]],
    "harita_edirne_kars": [],
    "px_kurt_g|14,0,0.2,1.35": [[580, 30, 1250, 800]],
    "px_kar_a|2,0.5,0.5,1": [],
    "px_yol_c|3,0.5,0.5,1": [],
    "px_yol_b|2,0.5,0.5,1": [],
    "px_kurt_j|14.6,0.65,1,1.6": [[860, 20, 1580, 900]],
    "px_kurt_f|8,0,0.2,1.25": [[720, 370, 1250, 820]],
    "px_kurt_d|0.3,0.5,0.3,1.2": [[730, 0, 1290, 800]],
    "inat_vahsi_alaska|0.5,0.52,1,0.52,0.48,0.84": [[1060, 200, 1420, 520]],
    "px_kurt_uluma|0,0.8,0.2,1.25": [[920, 300, 1440, 780]],
    "px_manzara_b|10,0.5,0.5,1": [],
    "px_manzara_b|8,0.5,0.5,1": [],
    "inat_iz_insan|0.68,0.56,0.66,0.68,0.59,0.6": [],
    "inat_iz_kopek_net|0.5,0.5,1,0.5,0.5,0.94": [],
    "px_iz_c|7,0.5,0.5,1": [],
    "px_manzara_a|7,0.5,0.5,1": [],
    "px_manzara_c|20,0.5,0.5,1": [],
    "harita_gps_donus": [],
    "harita_gps_alan": [],
    "px_beyaz_d|0.3,0.9,0.5,1.35": [[20, 170, 480, 780]],
    "inat_vahsi_bakis|0.34,0.48,0.82,0.34,0.44,0.7": [[775, 40, 1250, 560]],
    "inat_vahsi_yellow|0.53,0.5,0.8,0.53,0.46,0.56": [[770, 220, 990, 420]],
    "px_kar_a|12,0.5,0.5,1": [],
    "px_manzara_e|20,0.5,0.5,1": [],
    "px_manzara_a|4,0.5,0.5,1": [],
    "px_manzara_b|15,0.5,0.5,1": [],
    "inat_vahsi_orman|0.33,0.56,0.6,0.34,0.56,0.52": [[1000, 250, 1500, 750]],
    "px_yol_b|4,0.5,0.5,1": [],
    "px_kar_b|18,0.5,0.5,1": [],
    "inat_vahsi_kar|0.4,0.55,0.8,0.43,0.55,0.7": [[1080, 360, 1450, 700]],
    "px_kar_c|1,0.5,0.5,1": [],
    "px_yol_b|14,0.5,0.5,1": [],
    "px_yol_a|60,0.5,0.5,1": [],
    "px_kurt_e|6,1,0.9,1.25": [[450, 0, 1050, 500]],
    "inat_vahsi_cali|0.38,0.56,0.8,0.38,0.56,0.72": [[830, 290, 1130, 640]],
    "px_iz_a|13,0.5,0.5,1": [],
    "px_kurt_e|12,0.2,0.9,1.25": [[810, 0, 1370, 520]],
    "inat_vahsi_kiyi|0.33,0.6,0.8,0.33,0.62,0.7": [[1000, 260, 1200, 620]],
    "inat_meksika_h|0.5,0.5,1,0.5,0.42,0.74": [[590, 150, 1010, 640]],
    "inat_vahsi_kars|0.55,0.55,0.9,0.66,0.56,0.55": [[430, 220, 720, 560], [830, 330, 1050, 560]],
    "gercek_tasmali_kurt|11.5,0.54,0.9,2.2": [[780, 350, 1340, 620]],
    "inat_vahsi_cali|0.34,0.56,0.76,0.33,0.56,0.72": [[850, 280, 1130, 700]],
    "inat_vahsi_otlak|0.22,0.55,0.7,0.25,0.56,0.66": [[990, 270, 1250, 640]],
    "px_kar_b|4,0.5,0.5,1": [],
    "px_kar_b|10,0.5,0.5,1.1": [],
    "inat_meksika_g|0.5,0.55,0.95,0.45,0.5,0.84": [[0, 80, 460, 520], [730, 230, 1250, 850]],
}


def _zemin_anahtari(bg):
    if bg["tur"] == "p":
        return f"{bg['src']}|{','.join(f'{v:g}' for v in bg['a'] + bg['b'])}"
    if bg["tur"] == "m":
        return bg["src"]
    return f"{bg['src']}|{bg['t']:g},{bg['kx']:g},{bg['ky']:g},{bg['kz']:g}"


def kart_yuz_denetimi(duz):
    """Kart (ya da halka) hayvanın baş kutusuna 8 pikselden yakınsa kurgu durur."""
    PAY, hata = 8, []
    for i, j, s, uz in duz:
        if s["tur"] != "g":
            continue
        ad = _zemin_anahtari(s["bg"])
        if ad not in YUZ:
            hata.append(f"c{i}_{j} {s['src']}: baş kutusu tanımsız, YUZ['{ad}'] ekle")
            continue
        maske = _kart_kutulari(s, uz)
        for x0, y0, x1, y1 in YUZ[ad]:
            if maske.crop((x0 - PAY, y0 - PAY, x1 + PAY, y1 + PAY)).getbbox():
                hata.append(f"c{i}_{j} {s['src']}: kart yüz kutusuna biniyor {(x0, y0, x1, y1)}")
    if hata:
        sys.exit("\n".join(hata))


def etiket_yerlestir(duz, cekimler):
    """Etiket (Temsilî fotoğraf vb.) kartın üstüne binmesin: karttan boş ilk köşeyi seç. Erimeyle gelinen
    plandaki önceki kart da hesaba katılır. duz: [(cümle, sıra, spec, süre)], cekimler ile aynı sırada."""
    sys.path.insert(0, str(KOK))
    from video import etiket_katmani
    PAY = 16
    for k, (i, j, s, uz) in enumerate(duz):
        e = cekimler[i]["gorseller"][j]
        if not e.get("etiket"):
            continue
        maskeler = [_kart_kutulari(s, uz)] if s["tur"] == "g" else []
        if k and j == 0 and not cekimler[i].get("kesme") and duz[k - 1][2]["tur"] == "g":
            maskeler.append(_kart_kutulari(duz[k - 1][2], duz[k - 1][3]))
        if not maskeler:
            continue
        g, y = etiket_katmani(e["etiket"]).size
        adaylar = [(70, 64), (W - 70 - g, 64), (70, 790), (W - 70 - g, 790), (16, 12), (W - 16 - g, 12), (70, 660), (W - 70 - g, 660)]
        for x0, y0 in adaylar:
            if all(m.crop((x0 - PAY, max(0, y0 - PAY), x0 + g + PAY, y0 + y + PAY)).getbbox() is None for m in maskeler):
                if (x0, y0) != (70, 64):
                    e["etiket_xy"] = [x0, y0]
                break
        else:
            sys.exit(f"etiket için boş yer yok: c{i}_{j} {e['etiket']}")


def uluma_klibi():
    """px_kurt_i'nin başı havada anı (0,55–1,75 sn) 2,2x yavaşlatılmış + geri sarımlı: footage/px_kurt_uluma.mp4 (git dışı)."""
    hedef = F / "px_kurt_uluma.mp4"
    if not hedef.exists():
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(F / "px_kurt_i.mp4"), "-filter_complex",
                        "[0:v]split[a][b];[a]trim=0.55:1.75,setpts=(PTS-STARTPTS)*2.2[x];[b]trim=1.0:1.75,setpts=PTS-STARTPTS,reverse,"
                        "setpts=(PTS-STARTPTS)*2.6[y];[x][y]concat=n=2:v=1,minterpolate=fps=30:mi_mode=blend[v]",
                        "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", str(hedef)], check=True)


def net_iz():
    """inat_iz_kopek (CC BY) → yerel kontrastı artırılmış 16:9 kesit: telefonda parmak ve tırnaklar seçilsin."""
    hedef = K / "gorseller" / "inat_iz_kopek_net.jpg"
    if hedef.exists():
        return
    import numpy as np
    c = Image.open(K / "gorseller" / "inat_iz_kopek.jpg").convert("L").crop((0, 710, 1536, 1574))
    x = np.array(c, float)
    b = np.array(c.filter(ImageFilter.GaussianBlur(70)), float)
    y = np.clip(150 + (x - b) * 2.3 + (b - 128) * .3, 0, 255).astype("uint8")
    Image.fromarray(y).filter(ImageFilter.UnsharpMask(3, 110, 3)).convert("RGB").save(hedef, quality=93)


def main():
    uluma_klibi()
    net_iz()
    cekimler, istatistik, isler = [], [], []
    SURE = _sureler()
    kullanilan_gr = set()
    duz = []
    for i, liste_ in enumerate(C):
        d = SURE[i]
        paylar = [s.get("pay", 1.0) for s in liste_]
        alt = []
        for j, s in enumerate(liste_):
            uz = d * paylar[j] / sum(paylar)
            e = {}
            if s["tur"] == "g":
                ad = f"gr_{i:03d}_{j}"
                isler.append((ad, s["src"], s["bg"], uz + .5, s.get("ofs", 0)))
                kullanilan_gr.add(ad)
                e = {"klip": ad}
                if s["bg"]["tur"] == "p":
                    e["icindeki"] = [s["bg"]["src"]]
                else:
                    e["icindeki"] = [kesit_adi(s["bg"])] if s["bg"]["tur"] == "v" else []
                if s["src"] == "gr_secim":
                    e["icindeki"].append("kopek_kangal")
            elif s["tur"] == "v":
                e = {"klip": kesit_adi(s), "kx": s["kx"], "ky": s["ky"], "kz": s["kz"], "kt": [s["t"], s["t"] + 24]}
            elif s["tur"] == "m":
                e = {"klip": s["src"]}
            else:
                e = {"gorsel": s["src"], "a": s["a"], "b": s["b"]}
            for k in ("zoom", "etiket", "pay"):
                if k in s:
                    e[k] = s[k]
            alt.append(e)
            istatistik.append((i, s, uz))
            duz.append((i, j, s, uz))
        cekimler.append({"n": 1, "gorseller": alt})
        # kurt-kurt (çift yüz) ya da kart-kart (üst üste yazı) geçişinde düz kesme
        if i and (_kurtlu(C[i - 1][-1]) and _kurtlu(liste_[0]) or C[i - 1][-1]["tur"] == "g" == liste_[0]["tur"]):
            cekimler[-1]["kesme"] = True
    yasak_denetimi(cekimler)
    kart_yuz_denetimi(duz)
    etiket_yerlestir(duz, cekimler)
    with mp.get_context("fork").Pool(os.cpu_count()) as h:
        h.starmap(grafik_uret, isler, chunksize=1)
    for f in list(KL.glob("gr_*.mp4")) + list(GR.glob("gr_*")):  # eski grafikler
        if f.stem not in kullanilan_gr:
            f.unlink()
    json.dump({"not": "kurgu_kur.py üretir; elle düzenleme yerine betiği değiştir.", "cekimler": cekimler},
              open(K / "cekimler.json", "w"), ensure_ascii=False, indent=1)
    kunye()
    pafta()
    rapor(istatistik)


def pafta():
    """Harita son kareleri + her grafik türünden bir kare → grafik/pafta_grafik_N.jpg"""
    for m in KL.glob("harita_*.mp4"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.2", "-i", str(m), "-frames:v", "1", "-update", "1", str(GR / f"{m.stem}.png")], check=True)
    sec, gorulen = [], set()
    for i, l in enumerate(C):
        for j, sp in enumerate(l):
            if sp["tur"] == "g" and sp["src"] not in gorulen:
                gorulen.add(sp["src"])
                sec.append((f"c{i} {sp['src']}", GR / f"gr_{i:03d}_{j}.png"))
    sec += [(m.stem, m) for m in sorted(GR.glob("harita_*.png"))]
    for n in range(0, len(sec), 24):
        S = Image.new("RGB", (1920, 6 * 292), "white")
        d = ImageDraw.Draw(S)
        for k, (ad, yol) in enumerate(sec[n:n + 24]):
            x, y = (k % 4) * 480, (k // 4) * 292
            S.paste(Image.open(yol).convert("RGB").resize((476, 268)), (x, y))
            d.text((x + 6, y + 270), ad, fill="black", font=fi(16))
        S.save(GR / f"pafta_grafik_{n // 24 + 1}.jpg", quality=85)


def kunye():
    y = json.load(open(K / "gercek_kaynaklar.json"))
    nps = {"gercek_lamar": ("Wolves: Lamar Pack (NPS, Yellowstone)", "https://www.nps.gov/yell/learn/photosmultimedia/vl_wolfpack.htm"),
           "gercek_tower": ("Wolf, near Tower Junction (NPS, Yellowstone)", "https://www.nps.gov/yell/learn/photosmultimedia/vl_wolf.htm"),
           "gercek_tasmali": ("Collared Wolf in Sagebrush (NPS, Yellowstone)", "https://www.nps.gov/yell/learn/photosmultimedia/gray-wolf-videos.htm")}
    y = {a: b for a, b in y.items() if not a.startswith("gercek_")}
    for p in KL.glob("*.mp4"):
        for on, (b, s) in nps.items():
            if p.name.startswith(on):
                y[p.stem] = {"baslik": b, "sayfa": s, "yazar": "NPS / Neal Herbert", "lisans": "Kamu malı", "tur": "video"}
    json.dump(y, open(K / "gercek_kaynaklar.json", "w"), ensure_ascii=False, indent=1)


def rapor(ist):
    toplam = sum(u for _, _, u in ist)
    def yakin(s):
        s = s.get("bg", s) if s["tur"] == "g" else s
        if s["tur"] != "v":
            return False
        return s["src"].startswith("px_kurt_") and (s["kz"] >= 1.4 or s["src"] in ("px_kurt_g", "px_kurt_h", "px_kurt_c", "px_kurt_d", "px_kurt_j"))
    y = sum(u for _, s, u in ist if s["tur"] != "g" and yakin(s))
    src = {}
    for _, s, u in ist:
        a = s.get("bg", s)["src"]
        src[a] = src.get(a, 0) + u
    print(f"toplam ≈{toplam:.0f} sn, {len(ist)} plan, yakın plan (grafiksiz kurt yüzü) %{100 * y / toplam:.0f}")
    print("en çok kullanılan:", sorted(((k, round(100 * v / toplam, 1)) for k, v in src.items()), key=lambda x: -x[1])[:5])
    uzun = [(i, s["src"], round(u, 1)) for i, s, u in ist if u > 4.0]
    print("4 sn üstü planlar (hareketli klip/animasyon):", len(uzun), sorted(uzun, key=lambda x: -x[2])[:12])


if __name__ == "__main__":
    main()
