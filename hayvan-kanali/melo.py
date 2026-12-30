"""Melo biso tarzı Shorts katmanları (17.12.2026, kanal sahibi: "Birebir bu kanalın yaptıklarını yapalim", "hepsini yap eksiksiz").

senaryo.json > "melo": {
  "altyazi": true,                       # BÜYÜK HARF, turuncu-sarı karaoke altyazı (konuşulan kelime beyaz)
  "imza": "@AvludakiKomsular",           # altyazının altında küçük kanal adı
  "ok": {"uc": [0.40, 0.47], "kuyruk": [0.78, 0.30], "sure": 2.5},   # ilk saniyelerde kırmızı ok (oranlar ekrana göre)
  "cta": [4, 5]                          # bu cümleler boyunca ABONE OL düğmesi + beğeni eli + yükselen kalpler
}
"""
import pathlib
import math
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
TURUNCU, SARI = (255, 160, 20), (255, 214, 40)


def buyuk_harf(metin: str) -> str:
    return metin.replace("i", "İ").replace("ı", "I").upper()


def emoji(karakter: str, boy: int) -> Image.Image:
    f = ImageFont.truetype(EMOJI, 109)
    kat = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
    ImageDraw.Draw(kat).text((0, 0), karakter, font=f, embedded_color=True)
    kat = kat.crop(kat.getbbox())
    o = boy / max(kat.size)
    return kat.resize((max(int(kat.width * o), 1), max(int(kat.height * o), 1)), Image.LANCZOS)


def altyazi_katmani(kelimeler, aktif, font, kontur=10, beyaz=False, renk=(255, 214, 40)):
    """Melo altyazısı: hepsi büyük harf, turuncu-sarı geçişli, kalın siyah kontur; konuşulan kelime beyaz ve %8 büyük."""
    beyaz_stil = beyaz
    kelimeler = [buyuk_harf(k) for k in kelimeler]
    buyuk = ImageFont.truetype(font.path, int(font.size * 1.08))
    aralik = font.getlength(" ")
    boy = [(buyuk if i == aktif else font).getlength(k) for i, k in enumerate(kelimeler)]
    gen = int(sum(boy) + aralik * (len(kelimeler) - 1)) + 60
    yuk = int(font.size * 1.6) + 30
    golge = Image.new("RGBA", (gen, yuk), (0, 0, 0, 0))
    yazi = Image.new("RGBA", (gen, yuk), (0, 0, 0, 0))
    maske = Image.new("L", (gen, yuk), 0)
    beyaz = Image.new("L", (gen, yuk), 0)
    x = 30
    for i, (k, b) in enumerate(zip(kelimeler, boy)):
        f = buyuk if i == aktif else font
        y = 15 - (f.size - font.size) // 2
        ImageDraw.Draw(golge).text((x + 6, y + 6), k, font=f, fill=(0, 0, 0, 190), stroke_width=kontur, stroke_fill=(0, 0, 0, 190))
        ImageDraw.Draw(yazi).text((x, y), k, font=f, fill=(0, 0, 0, 255), stroke_width=kontur, stroke_fill=(0, 0, 0, 255))
        ImageDraw.Draw(beyaz if i == aktif else maske).text((x, y), k, font=f, fill=255)
        x += b + aralik
    # dikey turuncu → sarı geçiş
    gecis = Image.new("RGBA", (1, yuk))
    for yy in range(yuk):
        p = yy / max(yuk - 1, 1)
        gecis.putpixel((0, yy), tuple(int(SARI[j] + (TURUNCU[j] - SARI[j]) * p) for j in range(3)) + (255,))
    gecis = gecis.resize((gen, yuk))
    if beyaz_stil:  # 18 Ara Melo 2.0: kelimeler beyaz, yalnız konuşulan kelime renkli (52 Melo karesi)
        yazi.paste(Image.new("RGBA", (gen, yuk), (255, 255, 255, 255)), (0, 0), maske)
        yazi.paste(Image.new("RGBA", (gen, yuk), tuple(renk) + (255,)), (0, 0), beyaz)
    else:
        yazi.paste(gecis, (0, 0), maske)
        yazi.paste(Image.new("RGBA", (gen, yuk), (255, 255, 255, 255)), (0, 0), beyaz)
    golge = golge.filter(ImageFilter.GaussianBlur(5))
    golge.alpha_composite(yazi)
    return golge


def imza_katmani(metin: str, font_yolu: str) -> Image.Image:
    f = ImageFont.truetype(font_yolu, 40)
    gen, yuk = int(f.getlength(metin)) + 40, 70
    kat = Image.new("RGBA", (gen, yuk), (0, 0, 0, 0))
    ImageDraw.Draw(kat).text((20, 12), metin, font=f, fill=(255, 255, 255, 170), stroke_width=3, stroke_fill=(0, 0, 0, 140))
    return kat


OK_RENK = {"kirmizi": (230, 20, 20, 255), "sari": (255, 210, 0, 255)}


def ok_ciz(kare: Image.Image, uc, kuyruk, t: float, G: int, Y: int, renk: str = "kirmizi"):
    """Kalın ok (kırmızı ya da sarı, 22.12 Melo izlemesi: sarı ok); ucu hedefe doğru 0,3 sn'de uzar, sonra hafifçe ileri geri nabız atar."""
    ux, uy = uc[0] * G, uc[1] * Y
    kx, ky = kuyruk[0] * G, kuyruk[1] * Y
    aci = math.atan2(uy - ky, ux - kx)
    uz = math.hypot(ux - kx, uy - ky) * min(t / 0.3, 1.0)
    nabiz = 14 * math.sin(t * 9) if t > 0.3 else 0
    ux, uy = kx + math.cos(aci) * (uz + nabiz), ky + math.sin(aci) * (uz + nabiz)
    kat = Image.new("RGBA", kare.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(kat)
    bas = 70
    gx, gy = ux - math.cos(aci) * bas, uy - math.sin(aci) * bas
    dik = (-math.sin(aci), math.cos(aci))
    uc_ucgen = [(ux, uy), (gx + dik[0] * 52, gy + dik[1] * 52), (gx - dik[0] * 52, gy - dik[1] * 52)]
    ic = OK_RENK.get(renk, OK_RENK["kirmizi"])
    for renk, kalin, ek in (((255, 255, 255, 255), 44, 8), (ic, 30, 0)):
        d.line([(kx, ky), (gx, gy)], fill=renk, width=kalin)
        u = uc_ucgen
        if ek:
            buyut = [(ux + (x - ux) * 1.25 + math.cos(aci) * ek, uy + (y - uy) * 1.25 + math.sin(aci) * ek) for x, y in u]
            d.polygon(buyut, fill=renk)
        else:
            d.polygon(u, fill=renk)
    kare.paste(kat, (0, 0), kat)


class Cta:
    """Cümleler boyunca: üstte kırmızı ABONE OL düğmesi (zıplayarak girer), yanında 👍, alttan yükselen ❤️'ler."""

    def __init__(self, bas: float, bit: float, font_yolu: str, G: int, Y: int):
        self.bas, self.bit, self.G, self.Y = bas, bit, G, Y
        fa = ImageFont.truetype(font_yolu, 64)
        gen = int(fa.getlength("ABONE OL")) + 170
        self.dugme = Image.new("RGBA", (gen + 16, 150), (0, 0, 0, 0))
        d = ImageDraw.Draw(self.dugme)
        d.rounded_rectangle((8, 16, gen + 8, 140), radius=62, fill=(0, 0, 0, 110))
        d.rounded_rectangle((2, 6, gen + 2, 130), radius=62, fill=(222, 24, 32, 250))
        d.polygon([(52, 38), (52, 98), (102, 68)], fill=(255, 255, 255, 255))
        d.text((124, 68), "ABONE OL", font=fa, fill=(255, 255, 255, 255), anchor="lm")
        self.el = emoji("👍", 150)
        self.kalp = emoji("❤️", 110)
        rnd = random.Random(7)
        self.kalpler = [(rnd.uniform(0, bit - bas - 1.0), rnd.choice((rnd.uniform(0.07, 0.22), rnd.uniform(0.78, 0.93))), rnd.uniform(0.6, 1.1), rnd.uniform(-1, 1))
                        for _ in range(int((bit - bas) * 4))]

    def ciz(self, kare: Image.Image, t: float):
        if not (self.bas <= t < self.bit):
            return
        s = t - self.bas
        cik = min((self.bit - t) / 0.3, 1.0)
        # yükselen kalpler (altyazının üstünde kalır, 0,58'e kadar)
        for b, x, o, sal in self.kalpler:
            if b <= s < b + 1.6:
                p = (s - b) / 1.6
                k = self.kalp.resize((int(self.kalp.width * o), int(self.kalp.height * o)))
                a = min(p / 0.15, 1.0) * min((1 - p) / 0.3, 1.0) * cik
                if a < 1:
                    k.putalpha(k.getchannel("A").point(lambda v: int(v * max(a, 0))))
                xx = int(x * self.G + sal * 40 * math.sin(p * 6)) - k.width // 2
                yy = int(self.Y * (0.56 - 0.40 * p))
                kare.paste(k, (xx, yy), k)
        # düğme + el: zıplayarak girer, el 0,8 sn'de bir "basar"
        p = min(s / 0.3, 1.0)
        olcek = (0.4 + 0.7 * p) if p < 1 else 1.0 + 0.05 * math.sin(s * 6)
        dg = self.dugme.resize((int(self.dugme.width * olcek), int(self.dugme.height * olcek)))
        el = self.el.resize((int(self.el.width * olcek), int(self.el.height * olcek)))
        if cik < 1:
            for k in (dg, el):
                k.putalpha(k.getchannel("A").point(lambda v: int(v * max(cik, 0))))
        toplam = dg.width + 20 + el.width
        x0 = (self.G - toplam) // 2
        y0 = int(self.Y * 0.20)
        kare.paste(dg, (x0, y0 - dg.height // 2), dg)
        bas_el = 18 * max(0.0, math.sin(s * math.pi / 0.8)) if s > 0.3 else 0
        kare.paste(el, (x0 + dg.width + 20, int(y0 - el.height // 2 + bas_el)), el)


# ---- 18.12.2026 Melo 2.0 (15 Melo Shorts incelemesi): şaka ikonları ve sonda tek beğeni şakası
# senaryo.json > "melo" > "ok": {"uc": [x,y], "kuyruk": [x,y], "sure": 2.2, "renk": "kirmizi" | "sari"}
# senaryo.json > "melo" > "ikonlar": [{"cumle": 4, "tur": "yukleniyor" | "zzz" | "daire" (boy = çap px) | "emoji", "e": "😂", "xy": [x, y] ya da [[x,y],...],
#                                       "ofs": 0.2, "sure": 2.0, "boy": 120}]   (cumle: 0'dan sayılır, ofs/sure sn)
#                   "son": {"cumle": 6, "tur": "begeni_gulen" | "pati"}      (son cümlede 👍 → 😂 ya da el + pati)

def _pop(s: float, sure: float) -> float:
    """0 → 1,15 → 1 zıplayarak giriş, son 0,2 sn'de küçülerek çıkış."""
    if s < 0.18:
        o = 1.15 * s / 0.18
    elif s < 0.3:
        o = 1.15 - 0.15 * (s - 0.18) / 0.12
    else:
        o = 1.0
    if sure - s < 0.2:
        o *= max((sure - s) / 0.2, 0.0)
    return o


def _yapistir(kare, kat, cx, cy, olcek, aci=0.0):
    if olcek <= 0.02:
        return
    k = kat.resize((max(int(kat.width * olcek), 1), max(int(kat.height * olcek), 1)), Image.LANCZOS)
    if aci:
        k = k.rotate(aci, resample=Image.BICUBIC, expand=True)
    kare.paste(k, (int(cx - k.width / 2), int(cy - k.height / 2)), k)


def yukleniyor_ciz(kare, cx, cy, boy, t):
    """Donup kalan hayvanın üstünde dönen gri 'yükleniyor' halkası (8 nokta)."""
    kat = Image.new("RGBA", (boy, boy), (0, 0, 0, 0))
    d = ImageDraw.Draw(kat)
    d.ellipse((0, 0, boy - 1, boy - 1), fill=(0, 0, 0, 90))
    r, nr = boy * 0.32, boy * 0.085
    adim = int(t * 10) % 8
    for i in range(8):
        a = 2 * math.pi * i / 8
        x, y = boy / 2 + r * math.cos(a), boy / 2 + r * math.sin(a)
        p = ((i - adim) % 8) / 8
        ton = int(255 - 150 * p)
        d.ellipse((x - nr, y - nr, x + nr, y + nr), fill=(ton, ton, ton, 255))
    kare.paste(kat, (int(cx - boy / 2), int(cy - boy / 2)), kat)


def yazi_katmani(metin: str, boy: int) -> Image.Image:
    """27.12 (Studio m2b önerisi, kanal sahibi onayı): en duygusal anda kısa, sade ekran yazısı (koyu hap üstünde beyaz).
    Emoji karakterleri renkli emoji yazı tipiyle ayrıca çizilir (Baloo emojiyi kutu gösterir)."""
    yol = pathlib.Path(__file__).resolve().parent / "fonts" / "Baloo2-ExtraBold.ttf"
    f = ImageFont.truetype(str(yol), boy)
    sari = metin.startswith("§")  # 30.12: çözümün adı sarı etiketle, siyah konturla; zemin yok
    metin = metin.lstrip("§")
    parca, i = [], 0
    while i < len(metin):  # emoji (ve ardından gelen U+FE0F) tek parça
        ch = metin[i]
        if ord(ch) >= 0x2190 and ch not in "çğıöşüÇĞİÖŞÜ":
            j = i + 1
            while j < len(metin) and ord(metin[j]) in (0xFE0F, 0x200D):
                j += 1
            parca.append(("e", metin[i:j])); i = j
        else:
            if parca and parca[-1][0] == "t":
                parca[-1] = ("t", parca[-1][1] + ch)
            else:
                parca.append(("t", ch))
            i += 1
    eb = int(boy * 1.05)
    gen = sum(int(f.getlength(t)) if k == "t" else eb + 4 for k, t in parca) + boy
    yuk = int(boy * 1.55)
    kat = Image.new("RGBA", (gen, yuk), (0, 0, 0, 0))
    d = ImageDraw.Draw(kat)
    if not sari:
        d.rounded_rectangle((0, 0, gen - 1, yuk - 1), radius=yuk // 2, fill=(0, 0, 0, 150))
    x = boy // 2
    for k, t in parca:
        if k == "t":
            if sari:
                d.text((x, int(boy * 0.12)), t, font=f, fill=(255, 214, 10, 255), stroke_width=max(5, boy // 9), stroke_fill=(20, 14, 10, 255))
            else:
                d.text((x, int(boy * 0.12)), t, font=f, fill=(255, 255, 255, 255))
            x += int(f.getlength(t))
        else:
            em = emoji(t, eb)
            kat.paste(em, (x + 2, (yuk - em.height) // 2), em)
            x += eb + 4
    return kat

def zzz_ciz(kare, cx, cy, boy, t):
    """18 Ara (Melo 2.0): uyuyan/donup kalan hayvanın üstünde sırayla yükselen beyaz 'Z' harfleri."""
    yol = pathlib.Path(__file__).resolve().parent / "fonts" / "Baloo2-ExtraBold.ttf"
    for i in range(3):
        s = (t * 0.9 + i / 3) % 1.0  # her harf 1,1 sn'de yükselip kaybolur
        b = int(boy * (0.45 + 0.35 * i / 2) * (0.7 + 0.3 * s))
        f = ImageFont.truetype(str(yol), max(b, 8))
        kat = Image.new("RGBA", (b * 2, b * 2), (0, 0, 0, 0))
        ImageDraw.Draw(kat).text((b // 2, b // 4), "Z", font=f, fill=(255, 255, 255, int(255 * min(1, (1 - s) * 2.5))),
                                 stroke_width=max(3, b // 14), stroke_fill=(0, 0, 0, int(220 * min(1, (1 - s) * 2.5))))
        x = cx + boy * (0.1 + 0.32 * i) + 10 * math.sin(t * 3 + i)
        y = cy - boy * (0.25 + 0.3 * i) - boy * 0.5 * s
        kare.paste(kat, (int(x - b), int(y - b)), kat)


def daire_ciz(kare, cx, cy, boy, t):
    """22.12 (Melo izlemesi): olayı/yüzü işaret eden kırmızı odak halkası; 0,25 sn'de çizilir, sonra hafif nabız atar."""
    r = boy / 2 * (1 + 0.04 * math.sin(t * 8))
    yay = 360 * min(t / 0.25, 1.0)
    kat = Image.new("RGBA", kare.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(kat)
    kutu = (cx - r, cy - r, cx + r, cy + r)
    d.arc(kutu, -90, -90 + yay, fill=(255, 255, 255, 255), width=22)
    d.arc(kutu, -90, -90 + yay, fill=(230, 20, 20, 255), width=13)
    kare.paste(kat, (0, 0), kat)


def begeni_ikonu(boy: int) -> Image.Image:
    kat = Image.new("RGBA", (boy, boy), (0, 0, 0, 0))
    d = ImageDraw.Draw(kat)
    d.ellipse((6, 10, boy - 2, boy - 2), fill=(0, 0, 0, 110))
    d.ellipse((0, 0, boy - 8, boy - 8), fill=(255, 255, 255, 255))
    el = emoji("👍", int(boy * 0.58))
    kat.paste(el, (int((boy - 8 - el.width) / 2), int((boy - 8 - el.height) / 2)), el)
    return kat


def pati_ikonu(boy: int) -> Image.Image:
    kat = Image.new("RGBA", (boy, boy), (0, 0, 0, 0))
    g = Image.new("L", (boy, boy), 0)
    d = ImageDraw.Draw(g)
    b = boy
    d.ellipse((b * 0.24, b * 0.45, b * 0.76, b * 0.90), fill=255)
    for x, y in ((0.10, 0.30), (0.30, 0.10), (0.56, 0.10), (0.76, 0.30)):
        d.ellipse((b * x, b * y, b * (x + 0.16), b * (y + 0.22)), fill=255)
    golge = Image.new("RGBA", (boy, boy), (0, 0, 0, 0))
    golge.putalpha(g.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.6)))
    beyaz = Image.new("RGBA", (boy, boy), (255, 255, 255, 255))
    beyaz.putalpha(g)
    kat.alpha_composite(golge, (0, 0))
    kat.alpha_composite(beyaz)
    return kat


class Ikonlar:
    def __init__(self, liste, son, cumleler, G, Y):
        self.G, self.Y, self.ogeler = G, Y, []
        self.emojiler = {}
        for o in liste or []:
            c = cumleler[o["cumle"]]
            bas = c["bas"] + float(o.get("ofs", 0.2))
            bit = min(bas + float(o.get("sure", 2.0)), c["bit"] + 0.4)
            xy = o["xy"] if isinstance(o["xy"][0], list) else [o["xy"]]
            self.ogeler.append((bas, bit, o.get("tur", "emoji"), o.get("e", "😂"), xy, int(o.get("boy", 140))))
        self.son = None
        if son:
            c = cumleler[son["cumle"]]
            self.son = (c["bas"] + 0.1, c["bit"] + 0.6, son.get("tur", "begeni_gulen"))
            self.son_xy = son.get("xy", [0.5, 0.38])  # 25.12: kalp hayvanın üstüne binmesin
            self.begeni, self.gulen = begeni_ikonu(300), emoji("😂", 330)
            self.el, self.pati = emoji("👆", 170), (emoji("❤️", 280) if son.get("tur") == "kalp" else pati_ikonu(260))  # 25.12: kuğu vb. için kalp

    def _emoji(self, e, boy):
        if (e, boy) not in self.emojiler:
            self.emojiler[(e, boy)] = emoji(e, boy)
        return self.emojiler[(e, boy)]

    def ciz(self, kare, t):
        for bas, bit, tur, e, xy, boy in self.ogeler:
            if not (bas <= t < bit):
                continue
            s, sure = t - bas, bit - bas
            o = _pop(s, sure)
            if tur == "yazi" and bas <= 0.01 and s < sure - 0.25:
                o = 1.0  # 27.12 kanca doktoru: 0. karedeki kanca yazısı büyüyerek girmez, ilk karede tam boyutta okunur
            for x, y in xy:
                if tur == "yukleniyor":
                    yukleniyor_ciz(kare, x * self.G, y * self.Y, max(int(boy * o), 4), s)
                elif tur == "zzz":
                    zzz_ciz(kare, x * self.G, y * self.Y, max(int(boy * o), 8), s)
                elif tur == "yazi":  # 27.12: e alanı metindir
                    if (e, boy, "y") not in self.emojiler:
                        self.emojiler[(e, boy, "y")] = yazi_katmani(e, boy)
                    _yapistir(kare, self.emojiler[(e, boy, "y")], x * self.G, y * self.Y, o)
                elif tur == "daire":
                    if o > 0.05:
                        daire_ciz(kare, x * self.G, y * self.Y, boy, s)
                else:
                    sal = 6 * math.sin(s * 7)
                    _yapistir(kare, self._emoji(e, boy), x * self.G, y * self.Y, o, sal)
        if self.son and self.son[0] <= t < self.son[1]:
            bas, bit, tur = self.son
            s, sure = t - bas, bit - bas
            cx, cy = self.G * self.son_xy[0], self.Y * self.son_xy[1]
            if tur == "begeni_gulen":
                yari = sure * 0.42
                if s < yari:  # 👍 zıplayarak girer, sonra dönerek küçülür
                    o = _pop(s, 99) * (1 - max(s - (yari - 0.25), 0) / 0.25 * 0.9)
                    _yapistir(kare, self.begeni, cx, cy, o, -360 * max(s - (yari - 0.25), 0) / 0.25)
                else:  # 😂 dönerek büyür, sonra sallanır
                    s2 = s - yari
                    o = _pop(s2, sure - yari)
                    aci = 360 * (1 - min(s2 / 0.3, 1.0)) + 8 * math.sin(s2 * 8)
                    _yapistir(kare, self.gulen, cx, cy, o, aci)
            elif tur == "kalp":  # 26.12: kalp yalnız; dokunan el 'çift tıkla' çağrısı gibi okunur (ders: sonda çağrı yok)
                _yapistir(kare, self.pati, cx, cy, _pop(s, sure))
            else:  # el ekrana iki kez dokunur, sonra beyaz pati çıkar
                if s < 0.9:
                    bas_el = 22 * max(0.0, math.sin(s * math.pi / 0.3))
                    _yapistir(kare, self.el, cx + 40, cy + 120 + bas_el, 1.0)
                else:
                    s2 = s - 0.9
                    _yapistir(kare, self.pati, cx, cy, _pop(s2, sure - 0.9))
