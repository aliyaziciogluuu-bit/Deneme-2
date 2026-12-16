"""Melo biso tarzı Shorts katmanları (17.12.2026, kanal sahibi: "Birebir bu kanalın yaptıklarını yapalim", "hepsini yap eksiksiz").

senaryo.json > "melo": {
  "altyazi": true,                       # BÜYÜK HARF, turuncu-sarı karaoke altyazı (konuşulan kelime beyaz)
  "imza": "@AvludakiKomsular",           # altyazının altında küçük kanal adı
  "ok": {"uc": [0.40, 0.47], "kuyruk": [0.78, 0.30], "sure": 2.5},   # ilk saniyelerde kırmızı ok (oranlar ekrana göre)
  "cta": [4, 5]                          # bu cümleler boyunca ABONE OL düğmesi + beğeni eli + yükselen kalpler
}
"""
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


def altyazi_katmani(kelimeler, aktif, font, kontur=10):
    """Melo altyazısı: hepsi büyük harf, turuncu-sarı geçişli, kalın siyah kontur; konuşulan kelime beyaz ve %8 büyük."""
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


def ok_ciz(kare: Image.Image, uc, kuyruk, t: float, G: int, Y: int):
    """Kırmızı kalın ok; ucu hedefe doğru 0,3 sn'de uzar, sonra hafifçe ileri geri nabız atar."""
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
    for renk, kalin, ek in (((255, 255, 255, 255), 44, 8), ((230, 20, 20, 255), 30, 0)):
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
