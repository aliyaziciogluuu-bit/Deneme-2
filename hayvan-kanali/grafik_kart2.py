"""Bilgi kartları v2 (12.12.2026, kanal sahibi: "daha özenli, daha anlaşılır, rakip kanal gibi").
FAUNABLINK'in kare sayfalarından çıkan kurallar:
  1) Rakam çoğu zaman GERÇEK GÖRÜNTÜNÜN ÜSTÜNE yazılır (sol üst, altın, dar kalın yazı, küçük birim, altta küçük açıklama).
  2) Harita/yol kartlarında her seçeneğin SİMGESİ olur; yazılar küçük ve zarif, bol boşluk.
  3) Zemin neredeyse siyah, hafif lacivert; tek vurgu rengi altın.
ÜCRETSİZ (yalnız PIL + ffmpeg). Yazı tipi: fontlar/Anton-TR.ttf (OFL) + Inter.

Kullanım (hayvan-kanali/ içinde):
  python3 grafik_kart2.py <video> [ad ...] [--cikti klasör]
     <video>/grafikler2.json > "grafikler": [{"ad","tur",...}]
     tur "yol_ikon":  {"baslik","kaynak_ikon":"ayi","hedef":"KÖY","yollar":[["KOVAN","kovan"],["BAHÇE VE TARLA","agac"],["YAYLA SOFRASI","dag"]]}
     tur "mevsim":    {"baslik","vurgu":["İLKBAHAR","SONBAHAR"],"vurgu_yazi":"BASKIN","soluk_yazi":{"KIŞ":"kış uykusu"}}
     tur "bolum":      {"no":"I","yazi":"KOVAN"}  ("|" = alt satır)
     tur "ust_bolum":  {"no":"I","yazi":"KOVAN","uzerine":"footage/x.mp4","sure":3}  → görüntü üstüne bölüm kartı
     tur "karsilastir": {"baslik","sol","sag","sol_etiket","sag_etiket","kaynak"}  (sol ✗ soluk, sag ✓ altın)
     tur "ust_rakam": {"buyuk","birim","alt","konum":"sol"}  → saydam PNG (RGBA); "uzerine": "footage/x.mp4" verilirse
                      ffmpeg ile görüntünün üstüne basılır → klipler/<ad>.mp4 (ses yok, 30 fps, "sure" sn)
Çıktı kartlar 2560x1440 PNG → gorseller/<ad>.png; video.py normal görsel gibi okur.
Yalnız kaynakta geçen rakam yazılır.
"""
import json
import math
import pathlib
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

KOK = pathlib.Path(__file__).parent
W, H = 2560, 1440
S = 2  # çift çözünürlükte çiz, küçült (yumuşak kenar)
ALTIN, BEYAZ, SOLUK, KOYU = (242, 190, 70), (244, 240, 232), (120, 132, 156), (52, 62, 84)
ANTON = str(KOK / "fontlar" / "Anton-TR.ttf")
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"


def fa(px):
    return ImageFont.truetype(ANTON, int(px * S))


def fi(px):
    return ImageFont.truetype(INTER, int(px * S))


def P(*xy):
    return tuple(int(v * S) for v in xy)


def zemin():
    """Neredeyse siyah, ortası hafif lacivert (vinyet) + çok soluk ızgara."""
    im = Image.new("RGB", (W * S // 4, H * S // 4))
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            dx, dy = (x / im.width - 0.5) * 1.6, (y / im.height - 0.45) * 1.9
            t = max(0.0, 1 - math.hypot(dx, dy))
            px[x, y] = (int(5 + 14 * t), int(9 + 22 * t), int(16 + 38 * t))
    im = im.resize((W * S, H * S), Image.BICUBIC)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 160):
        d.line([P(x, 0), P(x, H)], fill=(20, 30, 46), width=S)
    for y in range(0, H, 160):
        d.line([P(0, y), P(W, y)], fill=(20, 30, 46), width=S)
    return im


def bitir(im):
    return im.resize((W, H), Image.LANCZOS)


def metin(d, xy, s, font, renk=BEYAZ, ankor="mm", aralik=0):
    if not aralik:
        d.text(P(*xy), s, font=font, fill=renk, anchor=ankor)
        return
    # harf aralıklı (başlıklar): toplam genişliği hesapla, ortala
    gen = sum(font.getlength(c) for c in s) + aralik * S * (len(s) - 1)
    x = xy[0] * S - (gen / 2 if ankor[0] == "m" else 0)
    for c in s:
        d.text((x, xy[1] * S), c, font=font, fill=renk, anchor="l" + ankor[1])
        x += font.getlength(c) + aralik * S


# ---------------------------------------------------------------- simgeler (merkez cx,cy; boy r)
def ikon_ayi(d, cx, cy, r, renk=(150, 98, 58)):  # boz renk (beyaz kutup ayısına benziyordu)
    for ex in (-0.62, 0.62):  # kulaklar
        d.ellipse([P(cx + ex * r - 0.3 * r, cy - 0.78 * r - 0.3 * r), P(cx + ex * r + 0.3 * r, cy - 0.78 * r + 0.3 * r)], fill=renk)
    d.ellipse([P(cx - r, cy - 0.9 * r), P(cx + r, cy + 0.85 * r)], fill=renk)  # baş
    d.ellipse([P(cx - 0.42 * r, cy + 0.02 * r), P(cx + 0.42 * r, cy + 0.62 * r)], fill=(196, 150, 104))  # burun bölgesi
    d.ellipse([P(cx - 0.17 * r, cy + 0.08 * r), P(cx + 0.17 * r, cy + 0.27 * r)], fill=(14, 20, 30))  # burun
    for ex in (-0.42, 0.42):  # gözler
        d.ellipse([P(cx + ex * r - 0.09 * r, cy - 0.28 * r), P(cx + ex * r + 0.09 * r, cy - 0.1 * r)], fill=(14, 20, 30))


def ikon_koy(d, cx, cy, r, renk=BEYAZ):
    for ox, oy, k in ((-0.75, 0.15, 0.62), (0.0, -0.05, 0.85), (0.78, 0.2, 0.55)):
        x, y, s = cx + ox * r, cy + oy * r, k * r
        d.polygon([P(x - 0.62 * s, y), P(x, y - 0.62 * s), P(x + 0.62 * s, y)], fill=renk)  # çatı
        d.rectangle([P(x - 0.48 * s, y), P(x + 0.48 * s, y + 0.7 * s)], fill=renk)  # gövde
        d.rectangle([P(x - 0.12 * s, y + 0.32 * s), P(x + 0.12 * s, y + 0.7 * s)], fill=(14, 20, 30))  # kapı


def altigen(d, cx, cy, r, renk, kalin):
    n = [P(cx + r * math.cos(math.radians(60 * i + 30)), cy + r * math.sin(math.radians(60 * i + 30))) for i in range(6)]
    d.polygon(n, outline=renk, width=int(kalin * S))


def ikon_kovan(d, cx, cy, r, renk=ALTIN):
    a = r * 0.36
    dx, dy = a * math.sqrt(3), a * 1.5
    for ox, oy in ((0, 0), (dx, 0), (-dx, 0), (dx / 2, -dy), (-dx / 2, -dy), (dx / 2, dy), (-dx / 2, dy)):
        altigen(d, cx + ox, cy + oy, a * 0.92, renk, 7)
    altigen(d, cx, cy, a * 0.55, renk, 0)
    d.regular_polygon((P(cx, cy)[0], P(cx, cy)[1], int(a * 0.55 * S)), 6, rotation=30, fill=renk)


def ikon_agac(d, cx, cy, r, renk=ALTIN):
    d.rectangle([P(cx - 0.09 * r, cy + 0.1 * r), P(cx + 0.09 * r, cy + 0.85 * r)], fill=renk)
    for ox, oy, k in ((0, -0.3, 0.55), (-0.38, 0.0, 0.4), (0.38, 0.0, 0.4)):
        d.ellipse([P(cx + ox * r - k * r, cy + oy * r - k * r), P(cx + ox * r + k * r, cy + oy * r + k * r)], fill=renk)
    for ex in (-0.75, 0.75):  # iki yanda ekin sapı
        d.line([P(cx + ex * r, cy + 0.85 * r), P(cx + ex * r, cy + 0.25 * r)], fill=renk, width=6 * S)
        for k in range(3):
            y = cy + (0.3 + 0.17 * k) * r
            d.ellipse([P(cx + ex * r - 0.1 * r, y - 0.07 * r), P(cx + ex * r + 0.1 * r, y + 0.07 * r)], fill=renk)


def ikon_dag(d, cx, cy, r, renk=ALTIN):
    d.polygon([P(cx - 1.0 * r, cy + 0.7 * r), P(cx - 0.3 * r, cy - 0.55 * r), P(cx + 0.35 * r, cy + 0.7 * r)], fill=renk)
    d.polygon([P(cx - 0.15 * r, cy + 0.7 * r), P(cx + 0.45 * r, cy - 0.25 * r), P(cx + 1.0 * r, cy + 0.7 * r)], fill=renk)
    d.polygon([P(cx - 0.3 * r, cy - 0.55 * r), P(cx - 0.47 * r, cy - 0.28 * r), P(cx - 0.13 * r, cy - 0.28 * r)], fill=BEYAZ)  # kar
    # önde küçük çadır (yayla)
    d.polygon([P(cx + 0.25 * r, cy + 0.7 * r), P(cx + 0.55 * r, cy + 0.22 * r), P(cx + 0.85 * r, cy + 0.7 * r)], fill=BEYAZ)


def ikon_ay(d, cx, cy, r, renk=SOLUK):
    d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], fill=renk)
    d.ellipse([P(cx - r + 0.45 * r, cy - r - 0.15 * r), P(cx + r + 0.45 * r, cy + r - 0.15 * r)], fill=(10, 16, 26))


def ikon_leylek(d, cx, cy, r, renk=BEYAZ):
    """Ak leylek yan görünüş: beyaz gövde, siyah kanat ucu, uzun kırmızı gaga, uzun kırmızı bacak (18-ak-leylek)."""
    kir, sy = (214, 56, 48), (24, 28, 38)
    d.line([P(cx - 0.05 * r, cy + 0.45 * r), P(cx - 0.12 * r, cy + 1.05 * r)], fill=kir, width=5 * S)  # bacak
    d.line([P(cx + 0.12 * r, cy + 0.45 * r), P(cx + 0.2 * r, cy + 1.05 * r)], fill=kir, width=5 * S)
    d.ellipse([P(cx - 0.75 * r, cy - 0.1 * r), P(cx + 0.45 * r, cy + 0.55 * r)], fill=renk)  # gövde
    d.polygon([P(cx - 0.7 * r, cy + 0.05 * r), P(cx - 0.2 * r, cy + 0.35 * r), P(cx - 1.0 * r, cy + 0.45 * r)], fill=renk)  # kuyruk
    d.polygon([P(cx - 0.55 * r, cy + 0.15 * r), P(cx + 0.2 * r, cy + 0.15 * r), P(cx - 0.1 * r, cy + 0.5 * r)], fill=sy)  # kanat ucu
    d.line([P(cx + 0.3 * r, cy + 0.05 * r), P(cx + 0.55 * r, cy - 0.6 * r)], fill=renk, width=int(0.2 * r * S))  # boyun
    d.ellipse([P(cx + 0.45 * r, cy - 0.78 * r), P(cx + 0.72 * r, cy - 0.52 * r)], fill=renk)  # baş
    d.polygon([P(cx + 0.68 * r, cy - 0.7 * r), P(cx + 1.35 * r, cy - 0.58 * r), P(cx + 0.68 * r, cy - 0.58 * r)], fill=kir)  # gaga


def ikon_gunes(d, cx, cy, r, renk=ALTIN):
    d.ellipse([P(cx - 0.45 * r, cy - 0.45 * r), P(cx + 0.45 * r, cy + 0.45 * r)], fill=renk)
    for k in range(12):
        a = math.radians(30 * k)
        d.line([P(cx + 0.65 * r * math.cos(a), cy + 0.65 * r * math.sin(a)), P(cx + 0.95 * r * math.cos(a), cy + 0.95 * r * math.sin(a))], fill=renk, width=7 * S)


def ikon_mizrak(d, cx, cy, r, renk=ALTIN):
    """Çapraz mızrak: ince sap + yaprak biçimli uç + bağ."""
    a = math.radians(-40)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    t0 = (cx - 1.0 * r * ux, cy - 1.0 * r * uy)
    t1 = (cx + 0.55 * r * ux, cy + 0.55 * r * uy)
    d.line([P(*t0), P(*t1)], fill=renk, width=int(0.1 * r * S))
    tip = (cx + 1.05 * r * ux, cy + 1.05 * r * uy)
    b = (cx + 0.5 * r * ux, cy + 0.5 * r * uy)
    d.polygon([P(*b), P(b[0] + 0.2 * r * px, b[1] + 0.2 * r * py), P(*tip), P(b[0] - 0.2 * r * px, b[1] - 0.2 * r * py)], fill=BEYAZ)


def ikon_bogaz(d, cx, cy, r, renk=ALTIN):
    """İki kara parçası, arasında dar su geçidi (boğaz)."""
    d.polygon([P(cx - 1.0 * r, cy - 0.8 * r), P(cx + 1.0 * r, cy - 0.8 * r), P(cx + 1.0 * r, cy - 0.28 * r), P(cx + 0.15 * r, cy - 0.18 * r), P(cx - 0.4 * r, cy - 0.28 * r), P(cx - 1.0 * r, cy - 0.2 * r)], fill=renk)
    d.polygon([P(cx - 1.0 * r, cy + 0.8 * r), P(cx + 1.0 * r, cy + 0.8 * r), P(cx + 1.0 * r, cy + 0.22 * r), P(cx + 0.2 * r, cy + 0.12 * r), P(cx - 0.45 * r, cy + 0.26 * r), P(cx - 1.0 * r, cy + 0.2 * r)], fill=renk)
    for k in (-0.6, 0.0, 0.6):  # su çizgileri
        d.line([P(cx + k * r - 0.15 * r, cy), P(cx + k * r + 0.15 * r, cy)], fill=(120, 150, 200), width=4 * S)


def ikon_uydu(d, cx, cy, r, renk=ALTIN):
    """Uydu: gövde + iki güneş paneli + sinyal yayları."""
    for sx in (-1, 1):
        d.rectangle([P(cx + sx * 0.28 * r - (0.0 if sx > 0 else 0.7 * r), cy - 0.2 * r), P(cx + sx * 0.28 * r + (0.7 * r if sx > 0 else 0.0), cy + 0.2 * r)], fill=renk)
    d.rounded_rectangle([P(cx - 0.28 * r, cy - 0.28 * r), P(cx + 0.28 * r, cy + 0.28 * r)], radius=6 * S, fill=BEYAZ)
    for k, rr in enumerate((0.45, 0.7)):
        d.arc([P(cx - rr * r, cy + 0.2 * r - rr * r), P(cx + rr * r, cy + 0.2 * r + rr * r)], 60, 120, fill=renk, width=5 * S)


IKON = {"ayi": ikon_ayi, "koy": ikon_koy, "kovan": ikon_kovan, "agac": ikon_agac, "dag": ikon_dag, "ay": ikon_ay, "leylek": ikon_leylek, "gunes": ikon_gunes, "mizrak": ikon_mizrak, "bogaz": ikon_bogaz, "uydu": ikon_uydu}


def egri(d, a, b, c, renk, kalin, adim=60):
    """a→b(kontrol)→c ikinci derece Bezier; noktaları döndürür."""
    nok = []
    for i in range(adim + 1):
        t = i / adim
        x = (1 - t) ** 2 * a[0] + 2 * (1 - t) * t * b[0] + t * t * c[0]
        y = (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * b[1] + t * t * c[1]
        nok.append((x, y))
    d.line([P(*p) for p in nok], fill=renk, width=int(kalin * S), joint="curve")
    return nok


def ok_ucu(d, p0, p1, renk, boy=34):
    aci = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    u = [p1, (p1[0] - boy * math.cos(aci - 0.45), p1[1] - boy * math.sin(aci - 0.45)),
         (p1[0] - boy * math.cos(aci + 0.45), p1[1] - boy * math.sin(aci + 0.45))]
    d.polygon([P(*p) for p in u], fill=renk)


# ---------------------------------------------------------------- kart türleri
def yol_ikon(a):
    im = zemin(); d = ImageDraw.Draw(im)
    YM = 680  # 12 Ara: alt yazı bandına (alt %15) girmesin diye yukarı alındı, aralık 400→320
    metin(d, (W / 2, 110), a.get("baslik", ""), fa(66), BEYAZ, aralik=6)
    d.line([P(W / 2 - 90, 172), P(W / 2 + 90, 172)], fill=ALTIN, width=5 * S)
    sol, sag = (330, YM), (2230, YM)
    # kaynak ve hedef rozetleri
    for (x, y), ik, yazi in ((sol, a.get("kaynak_ikon", "ayi"), a.get("kaynak", "")), (sag, a.get("hedef_ikon", "koy"), a.get("hedef", "KÖY"))):
        d.ellipse([P(x - 150, y - 150), P(x + 150, y + 150)], fill=(16, 26, 42), outline=(70, 84, 110), width=4 * S)
        IKON[ik](d, x, y + 8, 88)
        if yazi:
            metin(d, (x, y + 215), yazi, fa(56), BEYAZ, aralik=4)
    yollar = a["yollar"]
    ys = [YM + (i - (len(yollar) - 1) / 2) * 320 for i in range(len(yollar))]
    for (ad, ik), y in zip(yollar, ys):
        kontrol = (W / 2, y + (y - YM) * 1.0)  # eğrinin ortası tam y'de
        nok = egri(d, (sol[0] + 160, sol[1]), kontrol, (sag[0] - 175, sag[1]), ALTIN, 9)
        ok_ucu(d, nok[-4], nok[-1], ALTIN, 44)
        orta = nok[len(nok) // 2]
        cx, cy = orta[0], orta[1]
        d.ellipse([P(cx - 112, cy - 112), P(cx + 112, cy + 112)], fill=(10, 16, 26), outline=ALTIN, width=6 * S)
        IKON[ik](d, cx, cy, 70)
        metin(d, (cx, cy + 150), ad, fa(58), BEYAZ, aralik=3)
    return bitir(im)


def mevsim(a):
    im = zemin(); d = ImageDraw.Draw(im)
    metin(d, (W / 2, 190), a.get("baslik", ""), fa(70), BEYAZ, aralik=6)
    d.line([P(W / 2 - 90, 260), P(W / 2 + 90, 260)], fill=ALTIN, width=5 * S)
    adlar = ["KIŞ", "İLKBAHAR", "YAZ", "SONBAHAR"]
    vurgu = set(a.get("vurgu", []))
    x0, x1, y = 260, W - 260, 820
    gen = (x1 - x0) / 4
    for i, ad in enumerate(adlar):
        xa, xb = x0 + i * gen + 14, x0 + (i + 1) * gen - 14
        v = ad in vurgu
        d.rounded_rectangle([P(xa, y - 34), P(xb, y + 34)], radius=34 * S, fill=ALTIN if v else KOYU)
        metin(d, ((xa + xb) / 2, y + 120), ad, fa(78), ALTIN if v else SOLUK, aralik=4)
        alt = a.get("soluk_yazi", {}).get(ad)
        if alt:
            metin(d, ((xa + xb) / 2, y + 215), alt, fi(50), SOLUK)
        cx = (xa + xb) / 2
        if v:  # üstte kovan simgesi + işaret
            IKON["kovan"](d, cx, y - 250, 92)
            metin(d, (cx, y - 105), a.get("vurgu_yazi", ""), fa(52), BEYAZ, aralik=5)
        elif ad == "KIŞ":
            IKON["ay"](d, cx, y - 230, 62)
    return bitir(im)


def ust_rakam(a):
    """Görüntü üstüne basılacak saydam katman (RGBA, 1920x1080)."""
    w, h = 1920, 1080
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    # sol üstte okunurluk için yumuşak koyu degrade
    gol = Image.new("L", (w * S, h * S), 0)
    gd = ImageDraw.Draw(gol)
    gd.ellipse([-int(0.35 * w * S), -int(0.55 * h * S), int(0.75 * w * S), int(0.75 * h * S)], fill=150)
    gol = gol.filter(ImageFilter.GaussianBlur(160 * S))
    im.putalpha(gol)  # siyah, saydamlığı degrade kadar
    d = ImageDraw.Draw(im)
    x, y = 120, 110
    buyuk = fa(190)
    d.text(P(x, y), a["buyuk"], font=buyuk, fill=ALTIN + (255,), anchor="lt")
    bx = x + buyuk.getlength(a["buyuk"]) / S + 22
    if a.get("birim"):
        d.text(P(bx, y + 18), a["birim"], font=fa(74), fill=ALTIN + (255,), anchor="lt")
    if a.get("alt"):
        d.text(P(x + 4, y + 255), a["alt"], font=fa(54), fill=BEYAZ + (255,), anchor="lt")
    if a.get("alt2"):
        d.text(P(x + 4, y + 335), a["alt2"], font=fi(38), fill=(200, 204, 214, 255), anchor="lt")
    return im.resize((w, h), Image.LANCZOS)



def bolum(a):
    """Paleoz tarzı numaralı bölüm kartı: büyük altın Roma rakamı + bölüm adı + seri imzası (12 Ara)."""
    im = zemin(); d = ImageDraw.Draw(im)
    metin(d, (W / 2, 520), a["no"], fa(300), ALTIN, aralik=10)
    d.line([P(W / 2 - 140, 735), P(W / 2 + 140, 735)], fill=ALTIN, width=6 * S)
    satirlar = a["yazi"].split("|")
    y = 870 if len(satirlar) == 1 else 840
    for t in satirlar:
        metin(d, (W / 2, y), t, fa(120), BEYAZ, aralik=6)
        y += 150
    imza = a.get("imza", "BİR AVLU BELGESELİ").split()
    f = fa(44); gen = sum(f.getlength(k + " ") for k in imza) / S
    x = W / 2 - gen / 2
    for j, k in enumerate(imza):
        d.text(P(x, 1290), k, font=f, fill=ALTIN if j == 1 else SOLUK, anchor="lm")
        x += f.getlength(k + " ") / S
    return bitir(im)


def karsilastir(a):
    """"Yanlış tanınan" kartı: solda soluk ✗ (ilk akla gelen), sağda altın ✓ (kaynağa göre). Yalnız senaryodaki kaynaklı cümle yazılır (12 Ara)."""
    im = zemin(); d = ImageDraw.Draw(im)
    metin(d, (W / 2, 190), a.get("baslik", ""), fa(76), BEYAZ, aralik=6)
    d.line([P(W / 2 - 90, 262), P(W / 2 + 90, 262)], fill=ALTIN, width=5 * S)
    for i, (etiket, yazi, dogru) in enumerate(((a.get("sol_etiket", "İLK AKLA GELEN"), a["sol"], False),
                                              (a.get("sag_etiket", "KAYNAĞA GÖRE"), a["sag"], True))):
        cx = W / 2 + (-1 if i == 0 else 1) * 560
        renk = ALTIN if dogru else SOLUK
        d.rounded_rectangle([P(cx - 470, 380), P(cx + 470, 1100)], radius=40 * S,
                            fill=(14, 22, 36) if dogru else (10, 14, 22), outline=renk, width=(6 if dogru else 3) * S)
        r = 78; cy = 520
        d.ellipse([P(cx - r, cy - r), P(cx + r, cy + r)], outline=renk, width=7 * S)
        if dogru:
            d.line([P(cx - 38, cy + 2), P(cx - 8, cy + 34), P(cx + 42, cy - 30)], fill=renk, width=12 * S, joint="curve")
        else:
            d.line([P(cx - 34, cy - 34), P(cx + 34, cy + 34)], fill=renk, width=11 * S)
            d.line([P(cx - 34, cy + 34), P(cx + 34, cy - 34)], fill=renk, width=11 * S)
        metin(d, (cx, 680), etiket, fa(54), renk, aralik=5)
        y = 830 if len(yazi.split("|")) > 1 else 880
        for t in yazi.split("|"):
            metin(d, (cx, y), t, fa(92), BEYAZ if dogru else SOLUK, aralik=3)
            y += 120
    if a.get("kaynak"):
        metin(d, (W / 2, 1180), a["kaynak"], fi(40), SOLUK)
    return bitir(im)


def ust_bolum(a):
    """Bölüm kartı, gerçek görüntünün ÜSTÜNE (kanal sahibi 12 Ara: "görüntünün üstüne al").
    Saydam RGBA 1920x1080: görüntü hafif kararır (ortası daha koyu), ortada altın Roma rakamı + bölüm adı + seri imzası."""
    w, h = 1920, 1080
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    gol = Image.new("L", (w * S, h * S), 95)  # her yer hafif koyu
    ImageDraw.Draw(gol).ellipse([int(0.18 * w * S), int(0.12 * h * S), int(0.82 * w * S), int(0.92 * h * S)], fill=175)
    im.putalpha(gol.filter(ImageFilter.GaussianBlur(120 * S)))
    d = ImageDraw.Draw(im)
    def orta(y, s_, f, renk, aralik=0):
        gen = sum(f.getlength(c) for c in s_) + aralik * S * (len(s_) - 1)
        x = w * S / 2 - gen / 2
        for c in s_:
            d.text((x, y * S), c, font=f, fill=renk + (255,), anchor="lm")
            x += f.getlength(c) + aralik * S
    orta(330, a["no"], fa(230), ALTIN, 8)
    d.line([P(w / 2 - 110, 498), P(w / 2 + 110, 498)], fill=ALTIN + (255,), width=5 * S)
    satirlar = a["yazi"].split("|")
    y = 600
    for t in satirlar:
        orta(y, t, fa(104), BEYAZ, 5)
        y += 128
    imza = a.get("imza", "BİR AVLU BELGESELİ").split()
    f = fa(38); gen = sum(f.getlength(k + " ") for k in imza) / S
    x = w / 2 - gen / 2
    for j, k in enumerate(imza):
        d.text(P(x, y + 30), k, font=f, fill=(ALTIN if j == 1 else (215, 218, 226)) + (255,), anchor="lm")
        x += f.getlength(k + " ") / S
    return im.resize((w, h), Image.LANCZOS)

def _baslik(d, s, y=190):
    if s:
        metin(d, (W / 2, y), s, fa(70), BEYAZ, aralik=6)
        d.line([P(W / 2 - 90, y + 72), P(W / 2 + 90, y + 72)], fill=ALTIN, width=5 * S)


def _kaynak(d, s):
    if s:
        metin(d, (W / 2, 1180), s, fi(40), SOLUK)


def rakam(a):
    """Tam ekran rakam kartı (13 Ara): büyük altın rakam + küçük birim, altında açıklama ve kaynak."""
    im = zemin(); d = ImageDraw.Draw(im)
    _baslik(d, a.get("baslik"))
    f = fa(a.get("boy", 330)); fb = fa(110)
    gen = f.getlength(a["buyuk"]) / S + (fb.getlength(" " + a["birim"]) / S if a.get("birim") else 0)
    x = W / 2 - gen / 2
    d.text(P(x, 640), a["buyuk"], font=f, fill=ALTIN, anchor="lm")
    if a.get("birim"):
        d.text(P(x + f.getlength(a["buyuk"]) / S + 30, 690), a["birim"], font=fb, fill=ALTIN, anchor="lm")
    y = 900
    for t in a.get("alt", "").split("|"):
        if t:
            metin(d, (W / 2, y), t, fa(72), BEYAZ, aralik=4); y += 100
    _kaynak(d, a.get("kaynak"))
    return bitir(im)


def alinti(a):
    """Kaynak/alıntı kartı (13 Ara): üstte küçük altın etiket, ortada büyük beyaz yazı ("|" satır, "*" ile başlayan satır altın)."""
    im = zemin(); d = ImageDraw.Draw(im)
    satirlar = a["yazi"].split("|")
    boy = a.get("boy", 120 if len(satirlar) <= 3 else 100)
    ara = boy * 1.25
    y0 = 700 - (len(satirlar) - 1) * ara / 2
    if a.get("etiket"):
        metin(d, (W / 2, y0 - 190), a["etiket"], fa(54), ALTIN, aralik=8)
        d.line([P(W / 2 - 70, y0 - 130), P(W / 2 + 70, y0 - 130)], fill=ALTIN, width=4 * S)
    for i, t in enumerate(satirlar):
        altin = t.startswith("*")
        metin(d, (W / 2, y0 + i * ara), t.lstrip("*"), fa(boy), ALTIN if altin else BEYAZ, aralik=4)
    _kaynak(d, a.get("kaynak"))
    return bitir(im)


def liste(a):
    """Numaralı liste (13 Ara). "vurgu": kaçıncı madde altın (0'dan); "goster": ilk kaç madde görünsün (artarak açılan liste)."""
    im = zemin(); d = ImageDraw.Draw(im)
    _baslik(d, a.get("baslik"))
    ogeler = a["ogeler"][: a.get("goster", len(a["ogeler"]))]
    n = len(a["ogeler"])
    ara = min(200, 700 / max(1, n))
    y0 = 680 - (n - 1) * ara / 2
    vurgu = a.get("vurgu", -1)
    for i, t in enumerate(ogeler):
        y = y0 + i * ara
        v = i == vurgu or vurgu == -1
        renk = ALTIN if v else SOLUK
        d.ellipse([P(420 - 58, y - 58), P(420 + 58, y + 58)], outline=renk, width=6 * S)
        metin(d, (420, y + 4), str(i + 1), fa(70), renk)
        d.text(P(540, y + 4), t, font=fa(a.get("boy", 92)), fill=BEYAZ if v else SOLUK, anchor="lm")
    _kaynak(d, a.get("kaynak"))
    return bitir(im)


def ikili(a):
    """İki yan yana kutu, ikisi de doğru bilgi (✗/✓ yok) (13 Ara): gündüz/gece, boz/kara ayı."""
    im = zemin(); d = ImageDraw.Draw(im)
    _baslik(d, a.get("baslik"))
    for i, (etiket, yazi, ik) in enumerate(((a["sol_etiket"], a["sol"], a.get("sol_ikon")),
                                            (a["sag_etiket"], a["sag"], a.get("sag_ikon")))):
        cx = W / 2 + (-1 if i == 0 else 1) * 560
        d.rounded_rectangle([P(cx - 470, 380), P(cx + 470, 1100)], radius=40 * S, fill=(14, 22, 36), outline=ALTIN, width=5 * S)
        if ik == "gunes":
            d.ellipse([P(cx - 70, 450), P(cx + 70, 590)], fill=ALTIN)
        elif ik:
            IKON[ik](d, cx, 520, 75)
        metin(d, (cx, 680), etiket, fa(58), ALTIN, aralik=5)
        y = 830 if len(yazi.split("|")) > 1 else 880
        for t in yazi.split("|"):
            metin(d, (cx, y), t, fa(92), BEYAZ, aralik=3); y += 120
    _kaynak(d, a.get("kaynak"))
    return bitir(im)


def bolgeler(a):
    """Bölge kartı (13 Ara): altın kutular = ana bölgeler, soluk çerçeveli kutular = "kısmen" (harita yerine; sınır çizmiyoruz)."""
    im = zemin(); d = ImageDraw.Draw(im)
    _baslik(d, a.get("baslik"))
    sira = [(t, True) for t in a.get("altin", [])] + [(t, False) for t in a.get("soluk", [])]
    f = fa(84)
    ara = 190
    y0 = 720 - (len(sira) - 1) * ara / 2
    for i, (t, ana) in enumerate(sira):
        y = y0 + i * ara
        gen = f.getlength(t) / S + 140
        d.rounded_rectangle([P(W / 2 - gen / 2, y - 72), P(W / 2 + gen / 2, y + 72)], radius=72 * S,
                            fill=ALTIN if ana else None, outline=ALTIN if ana else SOLUK, width=5 * S)
        metin(d, (W / 2, y + 4), t, f, (12, 16, 24) if ana else SOLUK, aralik=3)
        if not ana and a.get("soluk_etiket"):
            d.text(P(W / 2 + gen / 2 + 40, y + 4), a["soluk_etiket"], font=fi(46), fill=SOLUK, anchor="lm")
    _kaynak(d, a.get("kaynak"))
    return bitir(im)


def ust_yer(a):
    """Paleoz tarzı yer/zaman bandı (13 Ara): sol üstte altın çizgi + büyük beyaz yer adı + altın tarih. Altyazıya (alt kenar) değmez."""
    w, h = 1920, 1080
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    gol = Image.new("L", (w * S, h * S), 0)
    ImageDraw.Draw(gol).ellipse([-int(0.30 * w * S), -int(0.45 * h * S), int(0.60 * w * S), int(0.45 * h * S)], fill=140)
    im.putalpha(gol.filter(ImageFilter.GaussianBlur(140 * S)))
    d = ImageDraw.Draw(im)
    x, y = 110, 96
    d.line([P(x, y), P(x + 90, y)], fill=ALTIN + (255,), width=5 * S)
    d.text(P(x, y + 26), a["yer"], font=fa(64), fill=BEYAZ + (255,), anchor="lt")
    if a.get("alt"):
        d.text(P(x + 2, y + 128), a["alt"], font=fa(42), fill=ALTIN + (255,), anchor="lt")
    return im.resize((w, h), Image.LANCZOS)


TURLER = {"yol_ikon": yol_ikon, "mevsim": mevsim, "ust_rakam": ust_rakam, "bolum": bolum, "karsilastir": karsilastir,
          "ust_bolum": ust_bolum, "rakam": rakam, "alinti": alinti, "liste": liste, "ikili": ikili, "bolgeler": bolgeler, "ust_yer": ust_yer}


def sayac_kareleri(g, klasor_tmp, giris, fps=30, sure_say=0.9):
    """13 Ara (FAUNABLINK birebir: rakam sayarak büyür): "sayac": true olan ust_rakam için
    rakamlar 0'dan hedefe sayan saydam PNG dizisi yazar. Döner: (desen, kare sayısı)."""
    import re as _re
    klasor_tmp.mkdir(parents=True, exist_ok=True)
    n_bos = int(round(giris * fps))
    n_say = int(round(sure_say * fps))
    bos = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    k = 0
    for _ in range(n_bos):
        bos.save(klasor_tmp / f"k{k:04d}.png"); k += 1
    for i in range(n_say + 1):
        p = i / n_say
        e = 1 - (1 - p) ** 3  # yavaşlayarak dur
        def _say(m):  # "1.000" gibi binlik noktalı sayıları tek sayı say, sonucu yine noktalı yaz
            ham = m.group(); n = int(ham.replace(".", "")); v = int(round(n * e))
            return f"{v:,}".replace(",", ".") if "." in ham else str(v)
        yazi = _re.sub(r"\d{1,3}(?:\.\d{3})+|\d+", _say, g["buyuk"])
        im = ust_rakam(dict(g, buyuk=yazi))
        a = min(1.0, (i / fps) / 0.35)  # ilk 0,35 sn yumuşak beliriş
        if a < 1:
            im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
        im.save(klasor_tmp / f"k{k:04d}.png"); k += 1
    return str(klasor_tmp / "k%04d.png"), k


def bas(klasor, g, png):
    """ust_rakam katmanını footage üstüne basar → klipler/<ad>.mp4"""
    kaynak = klasor / g["uzerine"]
    hedef = klasor / "klipler" / f"{g['ad']}.mp4"
    hedef.parent.mkdir(exist_ok=True)
    sure = str(g.get("sure", 6))
    giris = g.get("giris", 0.4)  # yazı 0,4 sn'de yumuşak belirir
    if g.get("sayac") and g["tur"] == "ust_rakam":
        import tempfile
        tmp = pathlib.Path(tempfile.mkdtemp(prefix="sayac_"))
        desen, _ = sayac_kareleri(g, tmp, giris)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(kaynak), "-framerate", "30", "-i", desen, "-t", sure,
                        "-filter_complex",
                        f"[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30[v];"
                        f"[1:v]format=rgba,tpad=stop_mode=clone:stop_duration=60[y];[v][y]overlay=0:0:shortest=1,format=yuv420p",
                        "-an", "-c:v", "libx264", "-crf", "18", "-preset", "medium", str(hedef)], check=True)
        for f in tmp.glob("*.png"):
            f.unlink()
        tmp.rmdir()
        print("basıldı (sayaçlı):", hedef)
        return
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(kaynak), "-loop", "1", "-i", str(png), "-t", sure,
                    "-filter_complex",
                    f"[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30[v];"
                    f"[1:v]format=rgba,fade=t=in:st={giris}:d=0.35:alpha=1[y];[v][y]overlay=0:0:shortest=1,format=yuv420p",
                    "-an", "-c:v", "libx264", "-crf", "18", "-preset", "medium", str(hedef)], check=True)
    print("basıldı:", hedef)


def main():
    arg = [x for x in sys.argv[1:] if not x.startswith("--")]
    klasor = KOK / arg[0]
    cikti = pathlib.Path(sys.argv[sys.argv.index("--cikti") + 1]) if "--cikti" in sys.argv else klasor / "gorseller"
    if "--cikti" in sys.argv:
        arg = [x for x in arg if x != str(cikti)]
    cikti.mkdir(parents=True, exist_ok=True)
    for g in json.loads((klasor / "grafikler2.json").read_text(encoding="utf-8"))["grafikler"]:
        if len(arg) > 1 and g["ad"] not in arg[1:]:
            continue
        ust = g["tur"] in ("ust_rakam", "ust_bolum", "ust_yer")  # saydam katman → görüntü üstüne basılır
        png = cikti / (f"_{g['ad']}_katman.png" if ust else f"{g['ad']}.png")
        TURLER[g["tur"]](g).save(png)
        print("yazıldı:", png)
        if ust and g.get("uzerine") and (klasor / g["uzerine"]).exists():
            bas(klasor, g, png)


if __name__ == "__main__":
    main()
