"""Grafik kartları (FAUNABLINK/Kongo tarzı): koyu lacivert zemin, sade çizim, büyük altın rakam. ÜCRETSİZ (yalnız PIL).

Kullanım (hayvan-kanali/ içinde):
  python3 grafik_kart.py 16-kangal-kurt            # <video>/grafikler.json içindeki tüm kartları gorseller/<ad>.png yapar
  python3 grafik_kart.py 16-kangal-kurt agil_yol   # yalnız adı verileni
  python3 grafik_kart.py 16-kangal-kurt --cikti /tmp/x   # gorseller/ yerine başka klasöre (deneme)

Çıktı 2560x1440 PNG; video.py normal görsel gibi okur (cekimler.json'da "gorsel": "<ad>", a/b ile yavaş yakınlaşma).
Türler (grafikler.json > "grafikler": [{"ad":..., "tur":..., ...}]):
  kart    {"bos": true}                                 düz lacivert zemin (bölüm kartları: üstüne cekimler.json "baslik" yazılır)
  rakam   {"ust","buyuk","alt"}                         büyük altın rakam
  nokta   {"ust","satirlar":[{"toplam","altin","buyuk","alt"}]}   nokta sayacı (toplam nokta, altın nokta)
  aralik  {"ust","min","max","buyuk","alt"}             0-100 ölçeğinde altın aralık çubuğu
  zaman   {"ust","noktalar":[["Hitit dönemi","alt yazı"],...]}   zaman çizgisi (yıl yazılmaz, yalnız verilen metin)
  egri    {"ust","a":[..],"b":[..],"a_ad","b_ad"}       iki eğri (başarı düzleşmesi); veriler 0-1 arası serbest
  harita_ok {"kapali":["AĞIL","AÇIK MERA"],"acik":"GERİDE KALAN","soru"}   üç oklu "yol" kartı
            ("acik": [..] liste olursa hepsi altın/açık; "hedef": sağdaki noktaların altına yazı)
  liste   {"ust","maddeler":[...]}                      maddeli kart (ör. bilmediklerimiz)
  harita  {"ust","arka":"gorseller/_harita_xxx.png","ters":false,"noktalar":[[x,y,"ad"],...]}  Commons boş harita + altın noktalar (x,y 0-1)
Yalnız kaynakta geçen rakam yazılır; rakamı kart üretmek için uydurma.
"""
import json
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont, ImageOps

KOK = pathlib.Path(__file__).parent
W, H = 2560, 1440
LAC, LAC2 = (10, 22, 48), (18, 38, 78)
ALTIN, BEYAZ, SOLUK = (244, 196, 82), (240, 236, 226), (96, 112, 150)
KALIN = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
YARI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"


def f(boyut, kalin=True):
    return ImageFont.truetype(KALIN if kalin else YARI, boyut)


def zemin():
    im = Image.new("RGB", (W, H), LAC)
    d = ImageDraw.Draw(im)
    for y in range(H):  # üstten alta çok hafif degrade
        o = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(LAC[i] * (1 - o) + LAC2[i] * o) for i in range(3)))
    return im


def yaz(d, xy, metin, font, renk=BEYAZ, ankor="mm"):
    d.text(xy, metin, font=font, fill=renk, anchor=ankor)


def sigdir(d, metin, font_boyut, genislik, kalin=True):
    fo = f(font_boyut, kalin)
    while fo.getlength(metin) > genislik and fo.size > 40:
        fo = f(fo.size - 6, kalin)
    return fo


def ust_baslik(d, ust):
    if ust:
        yaz(d, (W // 2, 170), ust, sigdir(d, ust, 78, W - 300, False), SOLUK)


def nokta_izgara(d, x0, y0, toplam, altin, boy):
    """toplam noktayı 10 sütunlu ızgarada çizer; ilk 'altin' nokta altın, kalanı soluk."""
    sut = toplam if toplam <= 10 else (10 if toplam <= 100 else 20)
    sat = -(-toplam // sut)
    adim = min(boy / sat, 150)
    r = adim * 0.34
    gen = adim * (sut - 1)
    for i in range(toplam):
        cx, cy = x0 - gen / 2 + (i % sut) * adim, y0 + (i // sut) * adim
        renk = ALTIN if i < altin else (52, 70, 112)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=renk)


def kart(a):
    return zemin()


def rakam(a):
    im = zemin(); d = ImageDraw.Draw(im)
    ust_baslik(d, a.get("ust"))
    yaz(d, (W // 2, H // 2 - 20), a["buyuk"], sigdir(d, a["buyuk"], 520, W - 360), ALTIN)
    if a.get("alt"):
        yaz(d, (W // 2, H // 2 + 330), a["alt"], sigdir(d, a["alt"], 80, W - 400, False), BEYAZ)
    return im


def nokta(a):
    im = zemin(); d = ImageDraw.Draw(im)
    ust_baslik(d, a.get("ust"))
    s = a["satirlar"]
    kol = W // len(s)
    for k, x in enumerate(s):
        cx = kol * k + kol // 2
        nokta_izgara(d, cx, 330, x["toplam"], x["altin"], 560 if x["toplam"] <= 100 else 600)
        yaz(d, (cx, 1010), x["buyuk"], f(230), ALTIN)
        yaz(d, (cx, 1230), x.get("alt", ""), sigdir(d, x.get("alt", ""), 62, kol - 120, False), BEYAZ)
    return im


def aralik(a):
    im = zemin(); d = ImageDraw.Draw(im)
    ust_baslik(d, a.get("ust"))
    x0, x1, y = 360, W - 360, 700
    d.rounded_rectangle((x0, y - 36, x1, y + 36), 36, fill=(52, 70, 112))
    lo, hi = x0 + (x1 - x0) * a["min"] / 100, x0 + (x1 - x0) * a["max"] / 100
    d.rounded_rectangle((lo, y - 36, hi, y + 36), 36, fill=ALTIN)
    yaz(d, (W // 2, 420), a["buyuk"], f(300), ALTIN)
    yaz(d, (W // 2, 1000), a.get("alt", ""), sigdir(d, a.get("alt", ""), 70, W - 400, False), BEYAZ)
    return im


def zaman(a):
    im = zemin(); d = ImageDraw.Draw(im)
    ust_baslik(d, a.get("ust"))
    n = a["noktalar"]
    x0, x1, y = 400, W - 400, 720
    d.line([(x0, y), (x1, y)], fill=SOLUK, width=10)
    for i, (ad, alt) in enumerate(n):
        x = x0 + (x1 - x0) * i / (len(n) - 1)
        d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=ALTIN)
        yaz(d, (x, y - 140), ad, sigdir(d, ad, 90, 640), BEYAZ)
        if alt:
            yaz(d, (x, y + 130), alt, sigdir(d, alt, 54, 640, False), SOLUK)
    return im


def egri(a):
    im = zemin(); d = ImageDraw.Draw(im)
    ust_baslik(d, a.get("ust"))
    x0, y0, x1, y1 = 360, 1240, W - 360, 560
    d.line([(x0, y0), (x1, y0)], fill=SOLUK, width=6)
    d.line([(x0, y0), (x0, y1)], fill=SOLUK, width=6)
    for veri, renk, ad, dy in ((a["a"], ALTIN, a.get("a_ad", ""), 0), (a["b"], BEYAZ, a.get("b_ad", ""), 90)):
        pts = [(x0 + (x1 - x0) * i / (len(veri) - 1), y0 + (y1 - y0) * v) for i, v in enumerate(veri)]
        d.line(pts, fill=renk, width=14, joint="curve")
        yaz(d, (x0 + 60, 360 + dy), ad, f(64, False), renk, "lm")
    return im


def harita_ok(a):
    im = zemin(); d = ImageDraw.Draw(im)
    yaz(d, (W // 2, 150), a.get("soru", ""), sigdir(d, a.get("soru", ""), 74, W - 300, False), BEYAZ)
    for k in range(9):  # sürü simgesi: sağda noktalar kümesi
        cx, cy = 2020 + (k % 3) * 90, 620 + (k // 3) * 90
        d.ellipse((cx - 34, cy - 34, cx + 34, cy + 34), fill=BEYAZ)
    d.ellipse((220, 640, 330, 750), fill=(150, 160, 175))  # kurt: yalın gri daire (simge)
    acik = a["acik"] if isinstance(a["acik"], list) else [a["acik"]]  # 12.12: liste verilirse hepsi açık yol (boz ayı)
    yollar = [(x, False) for x in a.get("kapali", [])] + [(x, True) for x in acik]
    if a.get("kaynak"):
        yaz(d, (275, 820), a["kaynak"], f(56), BEYAZ)
    if a.get("hedef"):
        yaz(d, (2110, 930), a["hedef"], f(56), BEYAZ)
    for i, (ad, acik) in enumerate(yollar):
        y = 430 + i * 290
        renk = ALTIN if acik else (70, 84, 120)
        d.line([(350, 695), (700, y), (1750, y), (1950, 700)], fill=renk, width=16 if acik else 10, joint="curve")
        d.polygon([(1950, 700), (1900, 665), (1895, 735)], fill=renk)
        yaz(d, (1225, y - 56), ad, f(76), ALTIN if acik else (120, 134, 170))
        if not acik:  # kapalı yol: çarpı işareti
            d.line([(1170, y + 8), (1280, y + 70)], fill=(120, 134, 170), width=12)
            d.line([(1170, y + 70), (1280, y + 8)], fill=(120, 134, 170), width=12)
    return im


def liste(a):
    im = zemin(); d = ImageDraw.Draw(im)
    ust_baslik(d, a.get("ust"))
    for i, m in enumerate(a["maddeler"]):
        y = 520 + i * 250
        d.ellipse((330, y - 30, 390, y + 30), fill=ALTIN)
        yaz(d, (460, y), m, sigdir(d, m, 92, W - 800), BEYAZ, "lm")
    return im


def harita(a):
    im = zemin(); d = ImageDraw.Draw(im)
    ust_baslik(d, a.get("ust"))
    arka = Image.open(KOK / a["_klasor"] / a["arka"]).convert("L")
    if a.get("ters"):
        arka = ImageOps.invert(arka)
    arka = ImageOps.autocontrast(arka)
    arka.thumbnail((W - 300, H - 360))
    renk = ImageOps.colorize(arka, black=LAC, white=(70, 96, 150))
    ox, oy = (W - renk.width) // 2, 300 + (H - 360 - renk.height) // 2
    im.paste(renk, (ox, oy), mask=arka)  # 12 Ara: maske ile; haritanın siyah zemini kart üstünde kutu gibi görünmesin
    for x, y, ad in a.get("noktalar", []):
        cx, cy = ox + x * renk.width, oy + y * renk.height
        d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=ALTIN, outline=BEYAZ, width=6)
        yaz(d, (cx + 44, cy), ad, f(64), BEYAZ, "lm")
    return im


TURLER = {k: v for k, v in globals().items() if k in ("kart", "rakam", "nokta", "aralik", "zaman", "egri", "harita_ok", "liste", "harita")}


def main():
    arg = [x for x in sys.argv[1:] if not x.startswith("--")]
    klasor = KOK / arg[0]
    cikti = pathlib.Path(sys.argv[sys.argv.index("--cikti") + 1]) if "--cikti" in sys.argv else klasor / "gorseller"
    if "--cikti" in sys.argv:
        arg = [x for x in arg if x != str(cikti)]
    cikti.mkdir(parents=True, exist_ok=True)
    for g in json.loads((klasor / "grafikler.json").read_text(encoding="utf-8"))["grafikler"]:
        if len(arg) > 1 and g["ad"] not in arg[1:]:
            continue
        g = dict(g, _klasor=arg[0])
        TURLER[g["tur"]](g).save(cikti / f"{g['ad']}.png")
        print("yazıldı:", cikti / f"{g['ad']}.png")


if __name__ == "__main__":
    main()
